# Metric Definitions

These are the definitions `scripts/cre_calc.py` uses. A loan agreement or lender policy may define a term differently. Where it does, use the document's definition for the compliance test and say that it differs.

## Income

| Term | Definition |
|---|---|
| Gross potential rent (GPR) | Rent if every unit or suite were occupied at contract or market rent, with the basis stated |
| Gross potential income | GPR plus other income |
| Effective gross income (EGI) | GPR less vacancy, credit loss and concessions, plus other income |
| Net operating income (NOI) | EGI less operating expenses, before replacement reserves, capital costs, leasing costs and debt service |
| Net cash flow (NCF) | NOI less replacement reserves. Many lenders also deduct tenant improvements and leasing commissions; include them where the lender does and say so |
| Expense ratio | Operating expenses divided by EGI |

Vacancy and credit loss are applied to GPR only. If other income also falls with vacancy, lower the `other_income` input.

## Debt

| Term | Definition |
|---|---|
| Annual debt service | Twelve level monthly payments, or the interest-only amount |
| DSCR | Income divided by annual debt service. State whether the income is NOI or NCF |
| DSCR, as if amortizing | The same income over the amortizing payment, whether or not the loan is interest-only |
| Debt yield | Income divided by loan amount |
| Debt constant | Annual debt service divided by loan amount |
| LTV | Loan divided by value, with the value type stated (as-is, as-completed, as-stabilized, purchase price, indicative) |
| LTC | Loan divided by total project cost |
| Break-even occupancy | Operating expenses plus debt service, divided by gross potential income |
| Break-even rate | The interest rate at which DSCR falls to 1.00x |
| Day count | 30/360 by default. `actual/360` charges 365 days of interest on a 360-day year, spread evenly over the months, so results can differ slightly from a servicer's schedule |

## Sizing

The supportable loan is the lowest amount allowed by any test that applies: DSCR as if amortizing, debt yield, LTV, LTC, loan per unit or square foot, the exit test, and any program maximum.

- DSCR and debt yield are run on both in-place and underwritten income.
- Stabilized income is shown for information and never sets the loan amount.
- **Exit test:** value at maturity is income at maturity divided by the exit cap rate. The refinance loan is the lowest amount allowed by the refinance LTV, DSCR and debt yield limits. The test finds the largest loan today whose maturity balance is no more than that refinance loan.

## Refinance gap

| Line | Definition |
|---|---|
| Contractual payoff | Principal, accrued and default interest, exit fee, prepayment premium, lender legal and servicer costs |
| Payoff used | The contractual payoff, or a discounted payoff once the lender has agreed to it in writing |
| Total uses | Payoff used, plus reserves to fund at closing, plus closing costs, less existing reserves returned |
| Paydown gap | Payoff used less the new loan |
| **Total gap** | Total uses less the new loan. This is the number the borrower must fund |
| Residual gap | Total gap less firm sources |

Three rules prevent the common errors:

- **Reserves are counted once.** They are a use at closing and never part of the payoff.
- **A discount is not a source.** A discounted payoff lowers the payoff, and only when agreed in writing. A discount on a note purchase belongs to the note buyer.
- **A source is firm only when committed**, with any required senior-lender consent in hand.

## Value

- Direct capitalization: value equals the buyer's NOI divided by the cap rate.
- Where a sale resets the property tax assessment, the buyer's tax bill depends on the price. The calculator solves both together: value equals NOI before property tax, divided by the cap rate plus property tax as a share of price. See [Property Tax Reassessment](property-tax-reassessment.md).

## Returns and present value

| Term | Definition |
|---|---|
| Levered IRR | Annual rate at which equity in and equity cash flows out have zero present value. Exit value uses the income of the year after sale |
| Equity multiple | Total cash returned to equity divided by equity invested |
| All-in cost of capital | IRR of what the provider funds and what it is repaid, including fees, exit costs and accrued return |
| Net present value of a workout path | Recovery less resolution cost, discounted from the month received, plus monthly income less carrying cost over the holding period |

In a workout comparison, do not add foregone interest to carrying cost. Discounting already charges for time, so adding it would count delay twice.

## Lender-only measures

| Term | Definition |
|---|---|
| Global DSCR | Recurring cash flow of the borrower and guarantor together, after personal expenses and taxes, divided by all their debt service, including the share of contingent obligations assumed to be called |
| CRE concentration ratios | Construction and land loans, and total CRE loans, each divided by tier 1 capital plus the credit loss allowance for loans and leases |
