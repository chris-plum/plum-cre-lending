"""Run from the plugin folder: python3 -m unittest discover -s scripts/tests"""
import copy
import json
import os
import subprocess
import sys
import unittest

SCRIPTS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, SCRIPTS)
import cre_calc as c  # noqa: E402


class LoanMath(unittest.TestCase):
    """Reference values are standard published mortgage and IRR examples."""

    def test_payment_and_balance(self):
        self.assertAlmostEqual(c.monthly_payment(100000, 0.06, 30), 599.55, places=2)
        self.assertAlmostEqual(c.balance_after(100000, 0.06, 30, 60), 93054.36, delta=0.5)
        self.assertAlmostEqual(c.balance_after(100000, 0.06, 30, 360), 0, delta=0.01)
        self.assertAlmostEqual(c.monthly_payment(120000, 0, 10), 1000)

    def test_interest_only_months_do_not_amortize(self):
        self.assertEqual(c.balance_after(1e6, 0.06, 30, 24, io_months=24), 1e6)
        self.assertAlmostEqual(c.balance_after(1e6, 0.06, 30, 84, io_months=24),
                               c.balance_after(1e6, 0.06, 30, 60), places=4)

    def test_actual_360_costs_more_and_pays_down_slower(self):
        self.assertAlmostEqual(c.annual_debt_service(1e6, 0.06, 30, True, "actual/360"), 60833.33, places=2)
        self.assertGreater(c.balance_after(1e6, 0.06, 30, 60, 0, "actual/360"), c.balance_after(1e6, 0.06, 30, 60))

    def test_irr(self):
        self.assertAlmostEqual(c.irr([-100, 110]), 0.10, places=9)
        self.assertAlmostEqual(c.irr([-1000, 500, 500, 500]), 0.23375, places=5)
        for flows in ([100, 200], [-100, 230, -132]):
            with self.assertRaises(c.InputError):
                c.irr(flows)


class SampleDeal(unittest.TestCase):
    """A $32M apartment purchase, checked against independently computed answers."""

    def test_metrics(self):
        m = c.cmd_metrics(c.EXAMPLES["metrics"])
        self.assertEqual(m["dscr_as_if_amortizing"], 1.316)
        self.assertEqual(m["breakeven_rate_amortizing"], 0.0848)       # source said 7.96%
        self.assertEqual(m["breakeven_occupancy"], 0.81)

    def test_returns(self):
        r = c.cmd_returns(c.EXAMPLES["returns"])
        self.assertEqual(r["loan_payoff"], 20778730)                   # source said $20,830,000
        self.assertEqual(r["levered_irr"], 0.1192)                     # source said 12.8%
        self.assertEqual(r["equity_multiple"], 1.68)                   # source said 1.72x

    def test_rate_shock_uses_one_payment_basis(self):
        self.assertEqual(c.cmd_stress(c.EXAMPLES["stress"])["scenarios"][1]["dscr_as_if_amortizing"], 1.072)

    def test_dscr_loan_to_price(self):                                 # source said about 65%
        out = c.cmd_size({"noi": {"in_place": 2063700}, "noi_basis": "NCF", "rate": 0.0575, "amort_years": 30,
                          "tests": {"min_dscr": 1.25}, "value": 32e6, "value_type": "purchase price"})
        self.assertAlmostEqual(out["supportable_loan"] / 32e6, 0.737, places=3)


class Sizing(unittest.TestCase):
    def setUp(self):
        self.spec = copy.deepcopy(c.EXAMPLE_SIZE)

    def test_lowest_test_controls(self):
        out = c.cmd_size(self.spec)
        self.assertEqual(out["supportable_loan"], min(t["max_loan"] for t in out["tests"]))
        self.assertEqual(out["controlling_test"], ["Exit / refinance"])
        self.assertEqual(out["status"], "ALL TESTS RUN")

    def test_dscr_loan_lands_on_the_threshold(self):
        loan = next(t["max_loan"] for t in c.cmd_size(self.spec)["tests"] if t["test"].startswith("DSCR, in_place"))
        self.assertAlmostEqual(2063700 / c.annual_debt_service(loan, 0.0575, 30), 1.25, places=5)

    def test_exit_loan_can_just_be_refinanced(self):
        ex = c.cmd_size(self.spec)["exit_test"]
        self.assertAlmostEqual(c.balance_after(ex["max_loan_today"], 0.0575, 30, 120), ex["refinance_proceeds"], delta=2)

    def test_stabilized_income_never_sizes(self):
        before = c.cmd_size(self.spec)["supportable_loan"]
        self.spec["noi"]["stabilized"] = 99e6
        self.assertEqual(c.cmd_size(self.spec)["supportable_loan"], before)
        self.spec["noi"] = {"stabilized": 2e6}
        with self.assertRaises(c.InputError):
            c.cmd_size(self.spec)

    def test_missing_tests_are_reported(self):
        del self.spec["exit"], self.spec["tests"]["max_ltv"]
        out = c.cmd_size(self.spec)
        self.assertTrue(out["status"].startswith("PROVISIONAL"))
        self.assertEqual(len(out["tests_not_run"]), 2)

    def test_fully_amortizing_loan_has_no_exit_limit(self):
        self.spec["amort_years"] = 10
        out = c.cmd_size(self.spec)
        self.assertNotIn("Exit / refinance", [t["test"] for t in out["tests"]])

    def test_negative_income_supports_nothing(self):
        self.spec["noi"] = {"in_place": -5}
        self.assertEqual(c.cmd_size(self.spec)["supportable_loan"], 0)


class RefinanceGap(unittest.TestCase):
    def setUp(self):
        self.spec = {"payoff": {"principal": 1000, "exit_fee": 10}, "reserves_to_fund": 50, "closing_costs": 40,
                     "existing_reserves_returned": 20, "new_loan": {"amount": 800}}

    def test_reserves_counted_once(self):
        out = c.cmd_refi_gap(self.spec)
        self.assertEqual((out["total_uses"], out["total_gap"], out["paydown_gap"]), (1080, 280, 210))
        self.spec["payoff"]["reserve_replenishment"] = 50
        with self.assertRaises(c.InputError):
            c.cmd_refi_gap(self.spec)

    def test_discounted_payoff_lowers_the_payoff_once(self):
        self.spec["discounted_payoff"] = {"amount": 900, "agreed_in_writing": True}
        self.assertEqual(c.cmd_refi_gap(self.spec)["total_gap"], 170)
        self.spec["discounted_payoff"]["agreed_in_writing"] = False
        out = c.cmd_refi_gap(self.spec)
        self.assertEqual(out["total_gap"], 280)
        self.assertTrue(out["warnings"])

    def test_only_firm_sources_close_the_gap(self):
        self.spec["sources"] = [{"name": "Equity", "amount": 100, "committed": True},
                                {"name": "Mezz", "amount": 180, "committed": True, "consent_required": True}]
        out = c.cmd_refi_gap(self.spec)
        self.assertEqual(out["residual_gap_after_firm_sources"], 180)
        self.spec["sources"][1]["consent_obtained"] = True
        self.assertTrue(c.cmd_refi_gap(self.spec)["gap_closed"])

    def test_stress_widens_the_gap(self):
        out = c.cmd_refi_gap(c.EXAMPLES["refi-gap"])
        self.assertTrue(all(row["total_gap"] >= out["total_gap"] for row in out["stress"]))


class Others(unittest.TestCase):
    def test_noi_keeps_reserves_below_the_line(self):
        out = c.cmd_noi(c.EXAMPLES["noi"])
        self.assertEqual(out["noi"] - out["ncf"], 60000)
        with self.assertRaises(c.InputError):
            c.cmd_noi({"gross_potential_rent": 100, "vacancy_rate": 0.05,
                       "operating_expenses": {"taxes": 10, "capital_reserves": 5}})

    def test_npv_matches_hand_calculation(self):
        out = c.cmd_npv({"annual_rate": 0.10, "rate_source": "test", "paths": [
            {"name": "A", "recovery": 1100, "months": 12, "resolution_cost": 0, "monthly_carry_cost": 0},
            {"name": "B", "recovery": 1050, "months": 0, "resolution_cost": 100, "monthly_carry_cost": 0}]})
        self.assertEqual([(r["path"], r["net_present_value"]) for r in out["ranked_paths"]], [("A", 1000), ("B", 950)])

    def test_stress_breach_points(self):
        out = c.cmd_stress(c.EXAMPLES["stress"])
        self.assertEqual(out["breach_points"]["noi_at_min_debt_yield"], 1792000)
        self.assertIn("LTV", out["scenarios"][2]["breaches"])

    def test_bad_inputs_are_refused(self):
        good = c.EXAMPLES["metrics"]
        for change in ({"rate": 5.75}, {"rate": "5.75%"}, {"loan": 0}, {"loan": float("nan")},
                       {"intrest_only": True}, {"noi_basis": ""}, {"value_type": None}, {"day_count": "act/act"}):
            with self.assertRaises(c.InputError, msg=change):
                c.cmd_metrics({**good, **change})

    def test_value_resets_property_tax_to_the_price(self):
        row = c.cmd_value({"noi_before_property_tax": 700, "current_property_tax": 50, "tax_share_of_price": 0.02,
                           "cap_rates": [0.05]})["values"][0]
        self.assertEqual((row["value"], row["buyer_property_tax"], row["buyer_noi"]), (10000, 200, 500))
        self.assertEqual((row["value_on_seller_taxes"], row["overstatement_if_seller_taxes_used"]), (13000, 3000))
        fixed = c.cmd_value({"noi_before_property_tax": 700, "current_property_tax": 50, "buyer_property_tax": 50,
                             "cap_rates": [0.05]})["values"][0]
        self.assertEqual((fixed["value"], fixed["overstatement_if_seller_taxes_used"]), (13000, 0))
        for extra in ({}, {"buyer_property_tax": 50, "tax_share_of_price": 0.02}):
            with self.assertRaises(c.InputError):
                c.cmd_value({"noi_before_property_tax": 700, "current_property_tax": 50, "cap_rates": [0.05], **extra})

    def test_bids_rank_on_net_price(self):
        out = c.cmd_bids(c.EXAMPLES["bids"])
        self.assertEqual([(r["bid"], r["net_price"]) for r in out["ranked_by_net_price"]],
                         [("Buyer B", 32000000), ("Buyer A", 31600000)])
        self.assertEqual(out["highest_headline_price"], "Buyer A")
        self.assertEqual(out["ranked_by_net_price"][1]["below_highest_net"], 400000)

    def test_global_dscr_counts_contingent_obligations(self):
        out = c.cmd_global_dscr({"cash_flows": [{"name": "a", "amount": 300}, {"name": "loss", "amount": -50}],
                                 "deductions": [{"name": "living", "amount": 50}],
                                 "debt_service": [{"name": "b", "amount": 100}],
                                 "contingent_obligations": [{"name": "g", "annual_debt_service": 200, "share_called": 0.5}]})
        self.assertEqual((out["global_dscr_before_contingent"], out["global_dscr"]), (2.0, 1.0))
        self.assertEqual(out["surplus_or_shortfall"], 0)

    def test_concentration_needs_both_halves_of_the_cre_screen(self):
        base = {"tier1_capital": 90, "allowance": 10, "construction_and_land": 100, "total_cre": 300}
        self.assertIs(c.cmd_concentration(base)["total_cre_screen_met"], None)
        self.assertTrue(c.cmd_concentration(base)["construction_screen_met"])
        self.assertTrue(c.cmd_concentration({**base, "total_cre_36_months_ago": 200})["total_cre_screen_met"])
        self.assertFalse(c.cmd_concentration({**base, "total_cre_36_months_ago": 250})["total_cre_screen_met"])
        baskets = c.cmd_concentration({**base, "total_capital": 100, "loans_over_supervisory_ltv": 100,
                                       "non_1_to_4_family_over_ltv": 31})
        self.assertEqual((baskets["over_100_percent_basket"], baskets["over_30_percent_basket"]), (False, True))

    def test_every_example_runs_from_the_command_line(self):
        script = os.path.join(SCRIPTS, "cre_calc.py")
        self.assertEqual(set(c.EXAMPLES), set(c.COMMANDS))
        for name in c.COMMANDS:
            sample = subprocess.run([sys.executable, script, "example", name], capture_output=True, text=True)
            done = subprocess.run([sys.executable, script, name, "-"], input=sample.stdout, capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stderr)
            json.loads(done.stdout)
        bad = subprocess.run([sys.executable, script, "metrics", "-"], input="{}", capture_output=True, text=True)
        self.assertEqual((bad.returncode, "error" in json.loads(bad.stderr)), (1, True))


if __name__ == "__main__":
    unittest.main()
