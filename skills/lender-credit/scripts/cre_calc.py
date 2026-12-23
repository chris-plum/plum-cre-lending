#!/usr/bin/env python3
"""Loan math for the plum-cre-lending skills. Standard library only, Python 3.9+.

    python3 cre_calc.py COMMAND input.json     run a calculation
    python3 cre_calc.py COMMAND -              read the input from stdin
    python3 cre_calc.py example COMMAND        print a sample input
    python3 cre_calc.py --help                 list the commands

Input and output are JSON. Rates and ratios are decimals (0.0575, not 5.75).
Nothing here supplies a lender threshold: a test with no threshold is reported
as not run. Definitions are in shared/metric-definitions.md.
"""
import json
import math
import sys

DAY_COUNTS = ("30/360", "actual/360")


class InputError(ValueError):
    """The input is missing, contradictory, or outside a plausible range."""


# ---------------------------------------------------------------- input checks

def number(data, key, where, required=True, default=None, low=None, high=None):
    value = data.get(key)
    if value is None:
        if required:
            raise InputError("%s: '%s' is required" % (where, key))
        return default
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise InputError("%s: '%s' must be a number, got %r" % (where, key, value))
    if low is not None and value < low:
        raise InputError("%s: '%s' is %s; the minimum is %s" % (where, key, value, low))
    if high is not None and value > high:
        raise InputError("%s: '%s' is %s; the maximum is %s (rates and ratios are decimals, "
                         "so 5.75%% is 0.0575)" % (where, key, value, high))
    return value


def positive(data, key, where, required=True, default=None, high=None):
    value = number(data, key, where, required, default, low=0, high=high)
    if value == 0:
        raise InputError("%s: '%s' must be greater than zero" % (where, key))
    return value


def rate_of(data, key, where, required=True, default=None):
    return number(data, key, where, required, default, low=0, high=0.30)


def allow_only(data, keys, where):
    """A misspelled key would otherwise be ignored and silently change the answer."""
    if not isinstance(data, dict):
        raise InputError("%s: expected an object" % where)
    unknown = sorted(set(data) - set(keys))
    if unknown:
        raise InputError("%s: unknown field(s) %s. Allowed: %s"
                         % (where, ", ".join(unknown), ", ".join(sorted(keys))))


def flag(data, key, where, default=False):
    value = data.get(key, default)
    if not isinstance(value, bool):
        raise InputError("%s: '%s' must be true or false" % (where, key))
    return value


def money(value):
    return None if value is None else int(round(value))


def ratio(value, places=4):
    return None if value is None else round(value, places)


# ------------------------------------------------------------------- loan math

def monthly_payment(loan, rate, amort_years):
    """Level payment that fully repays the loan over amort_years."""
    n = int(round(amort_years * 12))
    if rate == 0:
        return loan / n
    r = rate / 12
    return loan * r / (1 - (1 + r) ** -n)


def interest_factor(day_count):
    """Actual/360 accrues 365 days of interest on a 360-day year, spread evenly."""
    if day_count not in DAY_COUNTS:
        raise InputError("day_count must be one of %s" % ", ".join(DAY_COUNTS))
    return 365.0 / 360.0 if day_count == "actual/360" else 1.0


def annual_debt_service(loan, rate, amort_years, interest_only=False, day_count="30/360"):
    if interest_only:
        return loan * rate * interest_factor(day_count)
    return 12 * monthly_payment(loan, rate, amort_years)


def balance_after(loan, rate, amort_years, months, io_months=0, day_count="30/360"):
    """Balance after `months` payments, the first `io_months` of them interest-only."""
    payment = monthly_payment(loan, rate, amort_years)
    accrual = rate / 12 * interest_factor(day_count)
    balance = loan
    for month in range(1, int(months) + 1):
        if month > io_months:
            balance = max(0.0, balance + balance * accrual - payment)
    return balance


def loan_from_debt_service(annual, rate, amort_years):
    return annual / (12 * monthly_payment(1.0, rate, amort_years))


def npv(rate, flows):
    return sum(f / (1 + rate) ** t for t, f in enumerate(flows))


def irr(flows):
    """Rate per period where NPV is zero. Refuses flows with no root or several."""
    signs = [f > 0 for f in flows if f != 0]
    changes = sum(1 for a, b in zip(signs, signs[1:]) if a != b)
    if changes == 0:
        raise InputError("irr: the cash flows need at least one inflow and one outflow")
    if changes > 1:
        raise InputError("irr: the cash flows change sign %d times, so more than one rate can "
                         "solve them; compare NPV at a stated rate instead" % changes)
    low, high = -0.9999, 1.0
    while npv(low, flows) * npv(high, flows) > 0:
        high *= 2
        if high > 1e6:
            raise InputError("irr: no rate found")
    for _ in range(300):
        mid = (low + high) / 2
        if npv(low, flows) * npv(mid, flows) <= 0:
            high = mid
        else:
            low = mid
    return (low + high) / 2


# -------------------------------------------------------------------- commands

def cmd_noi(data):
    where = "noi"
    allow_only(data, ["gross_potential_rent", "other_income", "vacancy_rate", "credit_loss_rate",
                      "concessions", "operating_expenses", "replacement_reserves", "units"], where)
    gpr = positive(data, "gross_potential_rent", where)
    other = number(data, "other_income", where, False, 0, low=0)
    vacancy = gpr * number(data, "vacancy_rate", where, low=0, high=1)
    credit = gpr * number(data, "credit_loss_rate", where, False, 0, low=0, high=1)
    concessions = number(data, "concessions", where, False, 0, low=0)
    expenses = data.get("operating_expenses")
    if isinstance(expenses, dict):
        reserve_lines = [k for k in expenses if "reserve" in k.lower()]
        if reserve_lines:
            raise InputError("noi: move %s out of operating_expenses into replacement_reserves; "
                             "NOI is measured before reserves" % ", ".join(reserve_lines))
        opex = sum(number(expenses, k, "noi.operating_expenses", low=0) for k in expenses)
    else:
        opex = number(data, "operating_expenses", where, low=0)
    reserves = number(data, "replacement_reserves", where, False, 0, low=0)
    egi = gpr - vacancy - credit - concessions + other
    result = {
        "gross_potential_income": money(gpr + other),
        "effective_gross_income": money(egi),
        "operating_expenses": money(opex),
        "noi": money(egi - opex),
        "replacement_reserves": money(reserves),
        "ncf": money(egi - opex - reserves),
        "expense_ratio": ratio(opex / egi) if egi > 0 else None,
        "basis": "Vacancy and credit loss are applied to gross potential rent. NOI is before "
                 "replacement reserves; NCF is after them.",
    }
    if data.get("units") is not None:
        result["noi_per_unit"] = money((egi - opex) / positive(data, "units", where))
    if egi - opex <= 0:
        result["warnings"] = ["NOI is zero or negative: income-based value and DSCR sizing do not apply"]
    return result


def cmd_metrics(data):
    where = "metrics"
    allow_only(data, ["noi", "noi_basis", "loan", "rate", "amort_years", "interest_only", "value",
                      "value_type", "cost", "operating_expenses", "gross_potential_income",
                      "day_count"], where)
    noi = number(data, "noi", where)
    basis = data.get("noi_basis")
    if not basis:
        raise InputError("metrics: 'noi_basis' is required (for example 'T12 in-place NCF')")
    loan = positive(data, "loan", where)
    rate = rate_of(data, "rate", where)
    amort = positive(data, "amort_years", where, high=40)
    io = flag(data, "interest_only", where)
    day_count = data.get("day_count", "30/360")
    actual = annual_debt_service(loan, rate, amort, io, day_count)
    amortizing = annual_debt_service(loan, rate, amort, False, day_count)
    result = {
        "noi_basis": basis,
        "annual_debt_service": money(actual),
        "annual_debt_service_as_if_amortizing": money(amortizing),
        "dscr_actual": ratio(noi / actual, 3) if actual else None,
        "dscr_as_if_amortizing": ratio(noi / amortizing, 3),
        "debt_yield": ratio(noi / loan),
        "debt_constant": ratio(actual / loan, 5),
        "breakeven_rate_interest_only": ratio(noi / loan / interest_factor(day_count)) if noi > 0 else None,
        "breakeven_rate_amortizing": breakeven_rate(noi, loan, amort),
    }
    value = positive(data, "value", where, False)
    if value:
        if not data.get("value_type"):
            raise InputError("metrics: 'value_type' is required with 'value' (as-is, as-completed, "
                             "as-stabilized, purchase price, or indicative)")
        result.update(ltv=ratio(loan / value), value_type=data["value_type"], cap_rate=ratio(noi / value))
    cost = positive(data, "cost", where, False)
    if cost:
        result["ltc"] = ratio(loan / cost)
    gpi = positive(data, "gross_potential_income", where, False)
    opex = number(data, "operating_expenses", where, False, low=0)
    if gpi and opex is not None:
        result["breakeven_occupancy"] = ratio((opex + actual) / gpi)
    return result


def breakeven_rate(noi, loan, amort_years):
    """Rate at which an amortizing payment equals NOI; None if even 0% does not cover."""
    if noi <= 0 or noi < 12 * monthly_payment(loan, 0, amort_years):
        return None
    low, high = 0.0, 2.0
    for _ in range(100):
        mid = (low + high) / 2
        if 12 * monthly_payment(loan, mid, amort_years) < noi:
            low = mid
        else:
            high = mid
    return ratio(low)


SIZE_KEYS = ["noi", "noi_basis", "value", "value_type", "cost", "requested_loan", "rate", "amort_years",
             "tests", "units_or_sf", "exit", "program_max_loan", "day_count"]


def cmd_size(data):
    where = "size"
    allow_only(data, SIZE_KEYS, where)
    cases = data.get("noi")
    if not isinstance(cases, dict):
        raise InputError("size: 'noi' must be an object with in_place, underwritten and/or stabilized")
    allow_only(cases, ["in_place", "underwritten", "stabilized"], "size.noi")
    noi = {k: number(cases, k, "size.noi") for k in cases if cases[k] is not None}
    sizing_cases = {k: v for k, v in noi.items() if k != "stabilized"}
    if not sizing_cases:
        raise InputError("size: give noi.in_place or noi.underwritten; stabilized NOI never sizes the loan")
    basis = data.get("noi_basis")
    if basis not in ("NOI", "NCF"):
        raise InputError("size: 'noi_basis' must be 'NOI' (before reserves) or 'NCF' (after reserves)")
    rate = rate_of(data, "rate", where)
    amort = positive(data, "amort_years", where, high=40)
    day_count = data.get("day_count", "30/360")
    interest_factor(day_count)
    tests = data.get("tests") or {}
    allow_only(tests, ["min_dscr", "min_debt_yield", "max_ltv", "max_ltc", "max_loan_per_unit_or_sf"],
               "size.tests")
    min_dscr = positive(tests, "min_dscr", "size.tests", False, high=5)
    min_dy = positive(tests, "min_debt_yield", "size.tests", False, high=0.5)
    max_ltv = positive(tests, "max_ltv", "size.tests", False, high=1)
    max_ltc = positive(tests, "max_ltc", "size.tests", False, high=1)
    max_basis = positive(tests, "max_loan_per_unit_or_sf", "size.tests", False)
    value = positive(data, "value", where, False)
    cost = positive(data, "cost", where, False)
    units = positive(data, "units_or_sf", where, False)
    requested = positive(data, "requested_loan", where, False)
    program = positive(data, "program_max_loan", where, False)
    if value and not data.get("value_type"):
        raise InputError("size: 'value_type' is required with 'value' (as-is, as-completed, as-stabilized, "
                         "purchase price, or indicative)")

    results, not_run, warnings = [], [], []

    def add(test, threshold, proceeds):
        results.append({"test": test, "threshold": threshold, "max_loan": int(math.floor(max(0.0, proceeds) + 1e-6))})

    for case, amount in sizing_cases.items():
        if min_dscr:
            add("DSCR, %s, as-if amortizing" % case, min_dscr,
                loan_from_debt_service(max(0, amount) / min_dscr, rate, amort))
        if min_dy:
            add("Debt yield, %s" % case, min_dy, max(0, amount) / min_dy)
        if amount <= 0:
            warnings.append("%s %s is zero or negative: it supports no debt" % (case, basis))
    for name, threshold, base, missing in (
            ("LTV", max_ltv, value, "value"), ("LTC", max_ltc, cost, "cost"),
            ("Loan per unit or SF", max_basis, units, "units_or_sf")):
        if threshold and base:
            add(name, threshold, threshold * base)
        elif threshold or base:
            not_run.append("%s: missing %s" % (name, missing if threshold else "threshold"))
        elif name == "LTV":
            not_run.append("LTV: missing value and threshold")
    if not min_dscr:
        not_run.append("DSCR: missing threshold")
    if not min_dy:
        not_run.append("Debt yield: missing threshold")
    if program:
        add("Program or lender maximum", None, program)
    exit_detail = None
    if data.get("exit") is not None:
        exit_detail = exit_test(data["exit"], rate, amort, day_count)
        if exit_detail["max_loan_today"] is None:
            warnings.append("The loan fully repays by maturity, so the exit test does not limit proceeds")
        else:
            add("Exit / refinance", None, exit_detail["max_loan_today"])
    else:
        not_run.append("Exit / refinance: no exit assumptions")
    if not results:
        raise InputError("size: no test could run; supply at least one threshold with its input")

    supportable = min(r["max_loan"] for r in results)
    for r in results:
        r["controls"] = r["max_loan"] == supportable
    output = {
        "noi_basis": basis,
        "tests": sorted(results, key=lambda r: r["max_loan"]),
        "supportable_loan": supportable,
        "controlling_test": [r["test"] for r in results if r["controls"]],
        "tests_not_run": not_run,
        "status": "PROVISIONAL: some tests were not run" if not_run else "ALL TESTS RUN",
    }
    if value:
        output["value_type"] = data["value_type"]
        output["ltv_at_supportable_loan"] = ratio(supportable / value)
    if exit_detail:
        output["exit_test"] = exit_detail
    if requested:
        gap = requested - supportable
        output["requested_loan"] = money(requested)
        output["shortfall_vs_request"] = max(0, money(gap))
        output["shortfall_pct_of_request"] = ratio(max(0, gap) / requested)
    if "in_place" not in noi:
        warnings.append("In-place income was not supplied, so in-place coverage is untested")
    if "stabilized" in noi:
        shown = {}
        if min_dscr:
            shown["dscr_proceeds"] = int(loan_from_debt_service(max(0, noi["stabilized"]) / min_dscr, rate, amort))
        if min_dy:
            shown["debt_yield_proceeds"] = int(max(0, noi["stabilized"]) / min_dy)
        output["stabilized_for_information_only"] = shown
    if warnings:
        output["warnings"] = warnings
    return output


def exit_test(data, rate, amort, day_count):
    """Largest loan today whose maturity balance can be refinanced on stressed terms."""
    where = "size.exit"
    allow_only(data, ["term_years", "io_years", "noi_at_maturity", "cap_rate", "refi_rate",
                      "refi_amort_years", "refi_max_ltv", "refi_min_dscr", "refi_min_debt_yield"], where)
    term = positive(data, "term_years", where, high=40)
    io_years = number(data, "io_years", where, False, 0, low=0, high=term)
    noi = number(data, "noi_at_maturity", where)
    cap = rate_of(data, "cap_rate", where)
    if cap == 0:
        raise InputError("size.exit: 'cap_rate' must be greater than zero")
    refi_rate = rate_of(data, "refi_rate", where)
    refi_amort = positive(data, "refi_amort_years", where, high=40)
    ltv = positive(data, "refi_max_ltv", where, high=1)
    dscr = positive(data, "refi_min_dscr", where, high=5)
    debt_yield = positive(data, "refi_min_debt_yield", where, False, high=0.5)
    income = max(0, noi)
    proceeds = {"LTV": ltv * income / cap,
                "DSCR": loan_from_debt_service(income / dscr, refi_rate, refi_amort)}
    if debt_yield:
        proceeds["Debt yield"] = income / debt_yield
    refinance = min(proceeds.values())
    factor = balance_after(1.0, rate, amort, round(term * 12), round(io_years * 12), day_count)
    return {
        "value_at_maturity": money(income / cap),
        "refinance_proceeds": money(refinance),
        "refinance_controlled_by": min(proceeds, key=proceeds.get),
        "balance_remaining_at_maturity": ratio(factor),
        "max_loan_today": int(refinance / factor) if factor > 1e-6 else None,
    }


PAYOFF = ["principal", "accrued_interest", "default_interest", "exit_fee", "prepayment_premium",
          "lender_legal_and_servicer_costs"]


def cmd_refi_gap(data):
    where = "refi-gap"
    allow_only(data, ["payoff", "discounted_payoff", "reserves_to_fund", "closing_costs",
                      "existing_reserves_returned", "new_loan", "sources", "stress"], where)
    payoff = data.get("payoff")
    if isinstance(payoff, dict) and any("reserve" in k.lower() for k in payoff):
        raise InputError("refi-gap.payoff: put reserves in reserves_to_fund only; listing them in the "
                         "payoff as well counts them twice")
    allow_only(payoff, PAYOFF, "refi-gap.payoff")
    positive(payoff, "principal", "refi-gap.payoff")
    contractual = sum(number(payoff, k, "refi-gap.payoff", False, 0, low=0) for k in PAYOFF)
    settled, dpo = contractual, data.get("discounted_payoff")
    warnings = []
    if dpo is not None:
        allow_only(dpo, ["amount", "agreed_in_writing"], "refi-gap.discounted_payoff")
        amount = positive(dpo, "amount", "refi-gap.discounted_payoff")
        if amount >= contractual:
            raise InputError("refi-gap: the discounted payoff is not below the contractual payoff")
        if flag(dpo, "agreed_in_writing", "refi-gap.discounted_payoff"):
            settled = amount
        else:
            warnings.append("The discounted payoff is not agreed in writing, so the full payoff is used. "
                            "If agreed, the gap falls by %d" % money(contractual - amount))
    reserves = number(data, "reserves_to_fund", where, low=0)
    costs = number(data, "closing_costs", where, low=0)
    returned = number(data, "existing_reserves_returned", where, False, 0, low=0)
    need = settled + reserves + costs - returned

    spec = data.get("new_loan")
    if not isinstance(spec, dict) or set(spec) not in ({"amount"}, {"size"}):
        raise InputError("refi-gap: 'new_loan' must be {\"amount\": n} or {\"size\": {...size input...}}")
    sizing = None
    if "size" in spec:
        sizing = cmd_size(spec["size"])
        loan = sizing["supportable_loan"]
        if sizing["tests_not_run"]:
            warnings.append("New loan is provisional; tests not run: " + "; ".join(sizing["tests_not_run"]))
    else:
        loan = number(spec, "amount", "refi-gap.new_loan", low=0)

    gap = need - loan
    committed = uncommitted = 0
    listed = data.get("sources") or []
    if not isinstance(listed, list):
        raise InputError("refi-gap: 'sources' must be a list")
    for s in listed:
        allow_only(s, ["name", "amount", "committed", "consent_required", "consent_obtained"], "refi-gap.sources")
        amount = positive(s, "amount", "refi-gap.sources")
        name = s.get("name") or "unnamed source"
        blocked = (flag(s, "consent_required", "refi-gap.sources")
                   and not flag(s, "consent_obtained", "refi-gap.sources"))
        if flag(s, "committed", "refi-gap.sources") and not blocked:
            committed += amount
        else:
            uncommitted += amount
            warnings.append("%s is not counted as firm: %s"
                            % (name, "consent not obtained" if blocked else "not committed"))
    result = {
        "contractual_payoff": money(contractual),
        "payoff_used": money(settled),
        "reserves_to_fund": money(reserves),
        "closing_costs": money(costs),
        "existing_reserves_returned": money(returned),
        "total_uses": money(need),
        "new_loan": money(loan),
        "paydown_gap": money(max(0, settled - loan)),
        "total_gap": money(max(0, gap)),
        "excess_proceeds": money(max(0, -gap)),
        "firm_sources": money(committed),
        "sources_not_firm": money(uncommitted),
        "residual_gap_after_firm_sources": money(max(0, gap - committed)),
        "gap_closed": gap - committed <= 0,
    }
    if sizing:
        result["sizing"] = sizing
        if data.get("stress", True):
            result["stress"] = gap_stress(spec["size"], need)
    if warnings:
        result["warnings"] = warnings
    return result


def shocked(spec, noi_change=0.0, rate_change=0.0, cap_change=0.0):
    """Copy of a sizing input after a shock.

    An income shock lowers value in step (cap rate held). A cap-rate shock reprices value from
    the cap rate implied by the sizing income. Both flow through to the exit test.
    """
    out = json.loads(json.dumps(spec))
    for k in out["noi"]:
        if out["noi"][k] is not None:
            out["noi"][k] *= 1 + noi_change
    out["rate"] += rate_change
    if out.get("value"):
        base = spec["noi"].get("in_place") or spec["noi"].get("underwritten")
        cap = base / spec["value"] if base else 0
        if cap > 0:
            out["value"] = spec["value"] * (1 + noi_change) * cap / (cap + cap_change)
    if out.get("exit"):
        out["exit"]["noi_at_maturity"] *= 1 + noi_change
        out["exit"]["refi_rate"] += rate_change
        out["exit"]["cap_rate"] += cap_change
    return out


GAP_SHOCKS = [("Income down 5%", dict(noi_change=-0.05)), ("Income down 10%", dict(noi_change=-0.10)),
              ("Rate up 50 bps", dict(rate_change=0.005)), ("Rate up 100 bps", dict(rate_change=0.01)),
              ("Cap rate up 25 bps", dict(cap_change=0.0025)), ("Cap rate up 50 bps", dict(cap_change=0.005)),
              ("Income down 10%, rate up 100 bps, cap rate up 50 bps",
               dict(noi_change=-0.10, rate_change=0.01, cap_change=0.005))]


def gap_stress(spec, need):
    rows = []
    for name, shock in GAP_SHOCKS:
        sized = cmd_size(shocked(spec, **shock))
        rows.append({"scenario": name, "supportable_loan": sized["supportable_loan"],
                     "total_gap": money(max(0, need - sized["supportable_loan"])),
                     "controlling_test": sized["controlling_test"]})
    return rows


def cmd_stress(data):
    where = "stress"
    allow_only(data, ["noi", "noi_basis", "loan", "rate", "amort_years", "interest_only", "value",
                      "value_type", "shocks", "floors", "day_count"], where)
    shocks = data.get("shocks")
    if not isinstance(shocks, list) or not shocks:
        raise InputError("stress: 'shocks' must be a list; each shock needs a name and a source")
    floors = data.get("floors") or {}
    allow_only(floors, ["min_dscr", "min_debt_yield", "max_ltv"], "stress.floors")
    noi = number(data, "noi", where)
    loan = positive(data, "loan", where)
    rate = rate_of(data, "rate", where)
    amort = positive(data, "amort_years", where, high=40)
    value = positive(data, "value", where, False)
    if value and not data.get("value_type"):
        raise InputError("stress: 'value_type' is required with 'value'")
    if not data.get("noi_basis"):
        raise InputError("stress: 'noi_basis' is required")
    io = flag(data, "interest_only", where)
    day_count = data.get("day_count", "30/360")
    rows = []
    for s in [{"name": "Base", "source": "as submitted"}] + shocks:
        allow_only(s, ["name", "source", "noi_change", "rate_change", "cap_change", "value_change"], "stress.shocks")
        if not s.get("name") or not s.get("source"):
            raise InputError("stress: every shock needs a 'name' and a 'source' for its severity")
        dn = number(s, "noi_change", "stress.shocks", False, 0, low=-1, high=1)
        dr = number(s, "rate_change", "stress.shocks", False, 0, low=-0.2, high=0.2)
        dc = number(s, "cap_change", "stress.shocks", False, 0, low=-0.05, high=0.2)
        dv = number(s, "value_change", "stress.shocks", False, None, low=-1, high=1)
        if rate + dr < 0:
            raise InputError("stress: '%s' takes the rate below zero" % s["name"])
        income = noi * (1 + dn)
        actual = annual_debt_service(loan, rate + dr, amort, io, day_count)
        amortizing = annual_debt_service(loan, rate + dr, amort)
        row = {"scenario": s["name"], "source": s["source"], "noi": money(income),
               "dscr_actual": ratio(income / actual, 3) if actual else None,
               "dscr_as_if_amortizing": ratio(income / amortizing, 3), "debt_yield": ratio(income / loan)}
        new_value = None
        if value:
            if dv is not None:
                if dn or dc:
                    row["value_note"] = "value_change was given directly, so it replaces the income and cap-rate effect"
                new_value = value * (1 + dv)
            elif noi > 0:
                cap = noi / value
                new_value = value * (1 + dn) * cap / (cap + dc)
            if new_value and new_value > 0:
                row.update(value=money(new_value), ltv=ratio(loan / new_value))
        breaches = []
        if floors.get("min_dscr") and income / amortizing < floors["min_dscr"]:
            breaches.append("DSCR (as-if amortizing)")
        if floors.get("min_debt_yield") and income / loan < floors["min_debt_yield"]:
            breaches.append("debt yield")
        if floors.get("max_ltv") and new_value is not None and (new_value <= 0 or loan / new_value > floors["max_ltv"]):
            breaches.append("LTV")
        row["breaches"] = breaches
        rows.append(row)
    result = {"noi_basis": data["noi_basis"], "scenarios": rows}
    breach = {}
    if floors.get("min_dscr"):
        breach["noi_at_min_dscr_as_if_amortizing"] = money(floors["min_dscr"] * annual_debt_service(loan, rate, amort))
    if floors.get("min_debt_yield"):
        breach["noi_at_min_debt_yield"] = money(floors["min_debt_yield"] * loan)
    if floors.get("max_ltv") and value:
        breach["value_at_max_ltv"] = money(loan / floors["max_ltv"])
    if breach:
        result["breach_points"] = breach
    return result


def cmd_returns(data):
    where = "returns"
    allow_only(data, ["equity", "loan", "rate", "amort_years", "io_years", "year1_noi", "noi_growth", "hold_years",
                      "exit_cap_rate", "selling_cost_rate", "day_count"], where)
    equity = positive(data, "equity", where)
    loan = positive(data, "loan", where)
    rate = rate_of(data, "rate", where)
    amort = positive(data, "amort_years", where, high=40)
    io_years = number(data, "io_years", where, False, 0, low=0, high=40)
    if io_years != int(io_years):
        raise InputError("returns: 'io_years' must be a whole number")
    noi = number(data, "year1_noi", where)
    growth = number(data, "noi_growth", where, low=-0.5, high=0.5)
    hold = positive(data, "hold_years", where, high=30)
    if hold != int(hold):
        raise InputError("returns: 'hold_years' must be a whole number")
    cap = positive(data, "exit_cap_rate", where, high=0.3)
    selling = number(data, "selling_cost_rate", where, low=0, high=0.2)
    day_count = data.get("day_count", "30/360")
    flows, years = [-equity], []
    for y in range(1, int(hold) + 1):
        income = noi * (1 + growth) ** (y - 1)
        service = annual_debt_service(loan, rate, amort, y <= io_years, day_count)
        years.append({"year": y, "noi": money(income), "debt_service": money(service),
                      "cash_flow": money(income - service)})
        flows.append(income - service)
    price = noi * (1 + growth) ** hold / cap
    payoff = balance_after(loan, rate, amort, hold * 12, io_years * 12, day_count)
    net = price * (1 - selling) - payoff
    operating = sum(flows[1:])
    flows[-1] += net
    warnings = []
    try:
        levered = ratio(irr(flows))
    except InputError as problem:
        levered = None
        warnings.append(str(problem))
    result = {"years": years, "sale_price": money(price), "sale_price_basis": "forward NOI / exit cap rate",
              "loan_payoff": money(payoff), "net_sale_proceeds": money(net), "levered_irr": levered,
              "equity_multiple": ratio((operating + net) / equity, 3),
              "year1_cash_on_cash": ratio(years[0]["cash_flow"] / equity)}
    if warnings:
        result["warnings"] = warnings
    return result


def cmd_irr(data):
    where = "irr"
    allow_only(data, ["flows", "periods_per_year"], where)
    flows = flow_list(data, where)
    per_year = positive(data, "periods_per_year", where, high=365)
    r = irr(flows)
    return {"rate_per_period": ratio(r, 6), "annual_effective_rate": ratio((1 + r) ** per_year - 1),
            "annual_nominal_rate": ratio(r * per_year),
            "total_in": money(sum(f for f in flows if f > 0)), "total_out": money(-sum(f for f in flows if f < 0))}


def flow_list(data, where):
    flows = data.get("flows")
    if not isinstance(flows, list) or len(flows) < 2:
        raise InputError("%s: 'flows' must be a list of at least two amounts, starting at time zero" % where)
    return [number({"flow": f}, "flow", where) for f in flows]


def cmd_npv(data):
    where = "npv"
    allow_only(data, ["annual_rate", "rate_source", "paths"], where)
    annual = rate_of(data, "annual_rate", where)
    if not data.get("rate_source"):
        raise InputError("npv: 'rate_source' is required: say where the discount rate came from")
    paths = data.get("paths")
    if not isinstance(paths, list) or not paths:
        raise InputError("npv: 'paths' must be a list")
    monthly = (1 + annual) ** (1 / 12) - 1
    rows = []
    for p in paths:
        allow_only(p, ["name", "recovery", "months", "resolution_cost", "monthly_carry_cost", "interim_monthly_income"],
                   "npv.paths")
        if not p.get("name"):
            raise InputError("npv: every path needs a 'name'")
        months = number(p, "months", "npv.paths", low=0, high=600)
        if months != int(months):
            raise InputError("npv: 'months' must be a whole number")
        recovery = number(p, "recovery", "npv.paths", low=0)
        cost = number(p, "resolution_cost", "npv.paths", low=0)
        net_month = (number(p, "interim_monthly_income", "npv.paths", False, 0, low=0)
                     - number(p, "monthly_carry_cost", "npv.paths", low=0))
        pv = (recovery - cost) / (1 + monthly) ** months
        pv += sum(net_month / (1 + monthly) ** m for m in range(1, int(months) + 1))
        rows.append({"path": p["name"], "months": int(months), "gross_recovery": money(recovery),
                     "undiscounted_net": money(recovery - cost + net_month * months), "net_present_value": money(pv)})
    rows.sort(key=lambda r: -r["net_present_value"])
    return {"annual_rate": annual, "rate_source": data["rate_source"], "ranked_paths": rows,
            "basis": "Recovery and resolution cost fall in the final month; carry falls monthly. The discounting "
                     "already prices the time value of money, so leave foregone interest out of monthly_carry_cost."}


def rows_of(data, key, where):
    rows = data.get(key)
    if not isinstance(rows, list) or not rows:
        raise InputError("%s: '%s' must be a list with at least one entry" % (where, key))
    return rows


def named(row, where):
    if not isinstance(row, dict) or not row.get("name"):
        raise InputError("%s: every entry needs a 'name'" % where)
    return row["name"]


def cmd_value(data):
    """Direct capitalization, with property tax either fixed or reset to the sale price."""
    where = "value"
    allow_only(data, ["noi_before_property_tax", "current_property_tax", "buyer_property_tax",
                      "tax_share_of_price", "cap_rates", "units_or_sf"], where)
    before_tax = positive(data, "noi_before_property_tax", where)
    current = number(data, "current_property_tax", where, low=0)
    fixed = number(data, "buyer_property_tax", where, False, low=0)
    share = number(data, "tax_share_of_price", where, False, low=0, high=0.10)
    if (fixed is None) == (share is None):
        raise InputError("value: give exactly one of 'buyer_property_tax' (a dollar estimate of the buyer's bill) or "
                         "'tax_share_of_price' (tax rate times assessment ratio, where a sale resets the assessment). "
                         "If a sale does not change the bill, repeat current_property_tax as buyer_property_tax")
    size = positive(data, "units_or_sf", where, False)
    rows = []
    for cap in rows_of(data, "cap_rates", where):
        cap = positive({"cap_rate": cap}, "cap_rate", where, high=0.30)
        if share is None:
            tax = fixed
            value = (before_tax - tax) / cap
        else:
            value = before_tax / (cap + share)
            tax = value * share
        if value <= 0:
            raise InputError("value: the buyer's property tax leaves no income to capitalize")
        on_current = (before_tax - current) / cap
        row = {"cap_rate": cap, "buyer_property_tax": money(tax), "buyer_noi": money(before_tax - tax),
               "value": money(value), "value_on_seller_taxes": money(on_current),
               "overstatement_if_seller_taxes_used": money(on_current - value)}
        if size:
            row["value_per_unit_or_sf"] = round(value / size, 2)
        rows.append(row)
    return {"values": rows, "basis": "Direct capitalization of one year of income. This is a pricing indication, "
                                     "not an appraisal."}


def cmd_bids(data):
    where = "bids"
    allow_only(data, ["bids"], where)
    rows = []
    for bid in rows_of(data, "bids", where):
        name = named(bid, where)
        allow_only(bid, ["name", "price", "credits", "seller_paid_costs", "deposit", "deposit_hard_at_signing",
                         "diligence_days", "closing_days"], where)
        price = positive(bid, "price", where)
        off = (number(bid, "credits", where, False, 0, low=0)
               + number(bid, "seller_paid_costs", where, False, 0, low=0))
        deposit = number(bid, "deposit", where, False, low=0, high=price)
        hard = number(bid, "deposit_hard_at_signing", where, False, low=0, high=price)
        if hard is not None and (deposit is None or hard > deposit):
            raise InputError("bids: '%s' has more deposit at risk at signing than deposit" % name)
        rows.append({"bid": name, "price": money(price), "deductions": money(off), "net_price": money(price - off),
                     "deposit_share_of_price": ratio(deposit / price) if deposit is not None else None,
                     "hard_at_signing_share_of_price": ratio(hard / price) if hard is not None else None,
                     "diligence_days": number(bid, "diligence_days", where, False, low=0),
                     "closing_days": number(bid, "closing_days", where, False, low=0)})
    rows.sort(key=lambda r: -r["net_price"])
    for row in rows:
        row["below_highest_net"] = rows[0]["net_price"] - row["net_price"]
    return {"ranked_by_net_price": rows,
            "highest_headline_price": max(rows, key=lambda r: r["price"])["bid"],
            "basis": "Net price is price less credits and buyer costs the seller pays. It does not score certainty "
                     "of closing; a null means the bid did not state the term."}


def cmd_global_dscr(data):
    where = "global-dscr"
    allow_only(data, ["cash_flows", "deductions", "debt_service", "contingent_obligations"], where)

    def lines(key, required=True):
        if not required and data.get(key) is None:
            return []
        out = []
        for row in rows_of(data, key, where):
            allow_only(row, ["name", "amount"], where + "." + key)
            out.append(number(row, "amount", "%s.%s '%s'" % (where, key, named(row, where)),
                              low=None if key == "cash_flows" else 0))
        return out
    cash = sum(lines("cash_flows")) - sum(lines("deductions", False))
    direct = sum(lines("debt_service"))
    contingent = 0
    for row in data.get("contingent_obligations") or []:
        name = named(row, where)
        allow_only(row, ["name", "annual_debt_service", "share_called"], where + ".contingent_obligations")
        contingent += (number(row, "annual_debt_service", "contingent '%s'" % name, low=0)
                       * number(row, "share_called", "contingent '%s'" % name, low=0, high=1))
    if direct <= 0:
        raise InputError("global-dscr: total debt service must be greater than zero")
    return {"cash_flow_available": money(cash), "direct_debt_service": money(direct),
            "contingent_debt_service_called": money(contingent),
            "global_dscr_before_contingent": ratio(cash / direct, 3),
            "global_dscr": ratio(cash / (direct + contingent), 3),
            "surplus_or_shortfall": money(cash - direct - contingent)}


def cmd_concentration(data):
    where = "concentration"
    allow_only(data, ["tier1_capital", "allowance", "construction_and_land", "total_cre", "total_cre_36_months_ago",
                      "total_capital", "loans_over_supervisory_ltv", "non_1_to_4_family_over_ltv"], where)
    base = positive(data, "tier1_capital", where) + number(data, "allowance", where, low=0)
    adc = number(data, "construction_and_land", where, low=0)
    cre = number(data, "total_cre", where, low=0)
    if adc > cre:
        raise InputError("concentration: construction_and_land is part of total_cre, so it cannot be larger")
    prior = positive(data, "total_cre_36_months_ago", where, False)
    growth = cre / prior - 1 if prior else None
    result = {"denominator_tier1_plus_allowance": money(base), "construction_ratio": ratio(adc / base),
              "construction_screen_met": adc / base >= 1.0, "total_cre_ratio": ratio(cre / base),
              "cre_growth_36_months": ratio(growth),
              "total_cre_screen_met": (False if cre / base < 3.0 else None if growth is None else growth >= 0.5),
              "basis": "2006 interagency screens: construction at 100% or more; total CRE at 300% or more together with "
                       "50% or more growth over 36 months. They prompt review and are not limits. null means the "
                       "growth history is missing."}
    over = number(data, "loans_over_supervisory_ltv", where, False, low=0)
    over_non = number(data, "non_1_to_4_family_over_ltv", where, False, low=0)
    if over is not None or over_non is not None:
        capital = positive(data, "total_capital", where)
        if over is not None and over_non is not None and over_non > over:
            raise InputError("concentration: non_1_to_4_family_over_ltv is part of loans_over_supervisory_ltv")
        if over is not None:
            result["ltv_exceptions_to_total_capital"] = ratio(over / capital)
            result["over_100_percent_basket"] = over > capital
        if over_non is not None:
            result["non_1_to_4_family_exceptions_to_total_capital"] = ratio(over_non / capital)
            result["over_30_percent_basket"] = over_non / capital > 0.30
    return result


COMMANDS = {
    "noi": (cmd_noi, "Income waterfall to NOI and NCF"),
    "metrics": (cmd_metrics, "DSCR, debt yield, LTV, break-evens for one loan"),
    "size": (cmd_size, "Supportable proceeds under every test, and which test controls"),
    "refi-gap": (cmd_refi_gap, "Payoff, reserves, costs, new loan, sources and residual gap"),
    "stress": (cmd_stress, "Ratios and covenant breach points under named shocks"),
    "returns": (cmd_returns, "Levered IRR and equity multiple for a hold"),
    "irr": (cmd_irr, "All-in cost or yield from a list of cash flows"),
    "npv": (cmd_npv, "Workout paths ranked by present value"),
    "value": (cmd_value, "Income value at a range of cap rates, on the buyer's property taxes"),
    "bids": (cmd_bids, "Offers ranked by price net of credits"),
    "global-dscr": (cmd_global_dscr, "Borrower and guarantor cash flow over all obligations"),
    "concentration": (cmd_concentration, "CRE concentration screens and LTV exception baskets"),
}

EXAMPLE_SIZE = {
    "noi": {"in_place": 2063700, "underwritten": 2010000, "stabilized": 2350000}, "noi_basis": "NCF",
    "value": 32000000, "value_type": "purchase price", "requested_loan": 22400000, "rate": 0.0575, "amort_years": 30,
    "tests": {"min_dscr": 1.25, "min_debt_yield": 0.09, "max_ltv": 0.70},
    "exit": {"term_years": 10, "io_years": 0, "noi_at_maturity": 2200000, "cap_rate": 0.0845, "refi_rate": 0.0775,
             "refi_amort_years": 30, "refi_max_ltv": 0.70, "refi_min_dscr": 1.25}}

EXAMPLES = {
    "noi": {"gross_potential_rent": 3840000, "other_income": 180000, "vacancy_rate": 0.05, "credit_loss_rate": 0.02,
            "operating_expenses": 1627500, "replacement_reserves": 60000, "units": 200},
    "metrics": {"noi": 2063700, "noi_basis": "T12 in-place NCF", "loan": 22400000, "rate": 0.0575, "amort_years": 30,
                "interest_only": False, "value": 32000000, "value_type": "purchase price",
                "operating_expenses": 1687500, "gross_potential_income": 4020000},
    "size": EXAMPLE_SIZE,
    "refi-gap": {"payoff": {"principal": 24000000, "accrued_interest": 115000, "exit_fee": 120000},
                 "reserves_to_fund": 650000, "closing_costs": 420000, "existing_reserves_returned": 150000,
                 "new_loan": {"size": EXAMPLE_SIZE},
                 "sources": [{"name": "Sponsor equity", "amount": 1500000, "committed": True},
                             {"name": "Preferred equity", "amount": 3000000, "committed": True,
                              "consent_required": True, "consent_obtained": False}]},
    "stress": {"noi": 2063700, "noi_basis": "T12 in-place NCF", "loan": 22400000, "rate": 0.0575, "amort_years": 30,
               "value": 32000000, "value_type": "purchase price",
               "floors": {"min_dscr": 1.20, "min_debt_yield": 0.08, "max_ltv": 0.75},
               "shocks": [{"name": "Rate +200 bps", "source": "credit policy", "rate_change": 0.02},
                          {"name": "Income -10%, cap rate +100 bps", "source": "credit policy",
                           "noi_change": -0.10, "cap_change": 0.01}]},
    "returns": {"equity": 9600000, "loan": 22400000, "rate": 0.0575, "amort_years": 30, "year1_noi": 2063700,
                "noi_growth": 0.025, "hold_years": 5, "exit_cap_rate": 0.0675, "selling_cost_rate": 0.02},
    "irr": {"flows": [-9800000, 850000, 850000, 10950000], "periods_per_year": 1},
    "npv": {"annual_rate": 0.09, "rate_source": "institution workout policy", "paths": [
        {"name": "Discounted payoff", "recovery": 17500000, "months": 2, "resolution_cost": 150000,
         "monthly_carry_cost": 0},
        {"name": "Foreclosure and sale", "recovery": 20000000, "months": 20, "resolution_cost": 1400000,
         "monthly_carry_cost": 40000, "interim_monthly_income": 60000}]},
    "value": {"noi_before_property_tax": 2500000, "current_property_tax": 310000, "tax_share_of_price": 0.0125,
              "cap_rates": [0.055, 0.0575, 0.06], "units_or_sf": 200},
    "bids": {"bids": [
        {"name": "Buyer A", "price": 32500000, "credits": 900000, "deposit": 325000, "deposit_hard_at_signing": 0,
         "diligence_days": 45, "closing_days": 75},
        {"name": "Buyer B", "price": 32000000, "credits": 0, "deposit": 640000, "deposit_hard_at_signing": 320000,
         "diligence_days": 21, "closing_days": 45}]},
    "global-dscr": {"cash_flows": [{"name": "Subject property NCF", "amount": 2063700},
                                   {"name": "Other real estate, recurring", "amount": 900000}],
                    "deductions": [{"name": "Living expenses and taxes", "amount": 400000}],
                    "debt_service": [{"name": "Subject loan", "amount": 1568636},
                                     {"name": "Other real estate loans", "amount": 620000}],
                    "contingent_obligations": [{"name": "Guaranty to another bank", "annual_debt_service": 500000,
                                                "share_called": 0.25}]},
    "concentration": {"tier1_capital": 180000000, "allowance": 20000000, "construction_and_land": 150000000,
                      "total_cre": 640000000, "total_cre_36_months_ago": 400000000, "total_capital": 205000000,
                      "loans_over_supervisory_ltv": 70000000, "non_1_to_4_family_over_ltv": 50000000},
}


def main(argv):
    if len(argv) == 2 and argv[0] == "example" and argv[1] in EXAMPLES:
        print(json.dumps(EXAMPLES[argv[1]], indent=2))
        return 0
    if len(argv) != 2 or argv[0] not in COMMANDS:
        print(__doc__)
        print("Commands:")
        for name, (_, text) in COMMANDS.items():
            print("  %-13s %s" % (name, text))
        return 0 if argv and argv[0] in ("-h", "--help") else 2
    try:
        if argv[1] == "-":
            data = json.load(sys.stdin)
        else:
            with open(argv[1], encoding="utf-8") as handle:
                data = json.load(handle)
        result = COMMANDS[argv[0]][0](data)
    except (InputError, OSError, json.JSONDecodeError) as problem:
        print(json.dumps({"error": str(problem)}, indent=2), file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
