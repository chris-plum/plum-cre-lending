# Refinance Proceeds Gap Analyzer

Quantify the gap between existing payoff and supportable refinance proceeds.

---

## When to Use This Skill

Use this skill when an owner needs to know how much equity, rescue capital, sale proceeds, or lender concession is required to refinance or pay off an existing CRE loan.

---

## What You'll Need to Provide

- Existing loan payoff or current balance
- Maturity date, default interest, prepayment premium, exit fees, and lender legal costs if known
- Current and stabilized NOI
- Proposed refinance terms or market terms
- Current valuation, cap rate, appraisal, or BOV
- Required reserves and closing costs
- Sponsor contribution and available capital sources

---

## Mission

Calculate supportable new proceeds under DSCR, debt yield, LTV, and reserve constraints, then reconcile the proceeds gap to realistic funding sources.

---

## Strategy

### Step 1: Build the All-In Payoff

Include:

- principal balance
- accrued interest
- default interest, if applicable
- exit fees
- prepayment or yield maintenance
- lender legal and servicer costs

Leave reserves out of the payoff. They are counted once, in Step 3. If the lender has agreed in writing to a discounted payoff, enter it as `discounted_payoff`; an unsigned proposal does not lower the payoff. If a discount has been discussed but not signed, report the gap on the full payoff as the answer and show the discounted gap beside it, labeled as not agreed. Ask what the discount applies to if that is unclear.

### Step 2: Calculate Supportable New Loan Proceeds

Estimate proceeds from:

- DSCR
- debt yield
- LTV
- LTC, if new capital plan is part of the refinance
- lender maximum loan size
- property-type and tenant-risk overlay

Put the terms in the calculator's `new_loan.size` block. Test DSCR as if amortizing, even for an interest-only quote. The calculator tests both in-place and underwritten income and uses the lowest result. State the value type: as-is, as-completed, as-stabilized, purchase price or indicative. Take each threshold from the quote or from [Lender Criteria](../../../shared/lender-criteria.md), and name its source.

Include the exit test when the user can give the term, income at maturity, exit cap rate and refinance terms. If not, leave out the `exit` block, report the result as PROVISIONAL, and ask for those inputs. Do not make them up.

### Step 3: Calculate Total Gap

Run the calculator's `refi-gap` command. It uses:

`total_gap = payoff + reserves_to_fund + closing_costs - existing_reserves_returned - new_loan`

Report `paydown_gap` (payoff less new loan) and `total_gap` separately. Proceeds are in excess only after reserves and costs are funded.

### Step 4: Map Funding Sources

Compare:

- sponsor equity
- new common JV equity
- preferred equity
- mezzanine debt
- bridge / stretch senior debt
- proceeds from selling another asset

Mark each source committed or not, and whether senior-lender consent is needed and in hand. Only firm sources reduce the residual gap. A discounted payoff changes the payoff in Step 1, and a note purchase is a separate transaction, so neither is listed as a source.

### Step 5: Stress the Gap

Show sensitivity to:

- NOI down 5% and 10%
- interest rate up 50 bps and 100 bps
- cap rate up 25 bps and 50 bps
- income down 10%, rate up 100 bps and cap rate up 50 bps together
- a larger reserve requirement

`refi-gap` returns the first seven rows (each size of each shock, plus the combined case). For the reserve case, raise `reserves_to_fund` and run it again.

---

## Output Format

```markdown
# Refinance Proceeds Gap Analyzer
## Property:
## Existing Loan:
## Proposed Refinance:

### All-In Payoff
| Component | Amount |
|---|---:|
| Principal | |
| Accrued / default interest | |
| Fees / premium | |
| Legal / servicer costs | |
| Total payoff | |

### Supportable Proceeds
| Test | Max Loan | Constraint |
|---|---:|---|
| DSCR | | |
| Debt yield | | |
| LTV | | |
| LTC / budget | | |
| Exit / refinance | | |
| Recommended supportable proceeds | | |

### Gap
| Item | Amount |
|---|---:|
| Payoff | |
| Reserves to fund at closing | |
| Closing costs | |
| Less: existing reserves returned | |
| Less: supportable new loan | |
| **Total gap** | |
| Paydown gap (payoff less new loan) | |
| Firm sources | |
| Residual gap | |

### Funding Source Options
| Source | Amount | Pros | Risks |
|---|---:|---|---|

### Sensitivity
| Scenario | Supportable Proceeds | Gap |
|---|---:|---:|

### Recommendation
- ...

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Shows all-in payoff rather than principal only
- Counts reserves once, outside the payoff
- Uses lowest credible proceeds test
- Separates paydown gap from reserve/cost gap
- Includes sensitivity
- Does not call a gap solved unless source, amount, consent, and timing are identified

---

## Red Flags & Dealbreakers

- Payoff exceeds supportable loan by more than available sponsor capital
- Required reserves are excluded from the funding plan
- A discounted payoff or note discount is treated as a source of cash
- Preferred equity or mezzanine is assumed without senior-lender consent
- Stabilized NOI is used before stabilization is funded
- Sensitivity turns a "solved" gap back into an unsolved gap

---

## When Data is Missing

- If payoff is missing, show principal-only and estimated all-in ranges
- If rate terms are missing, run `refi-gap` at two or three rates the user chooses and show the results side by side
- If the loan matures within 12 months, say how much time is left and offer the [Debt Maturity Diagnostic](debt-maturity-diagnostic.md)
- If value is missing, show DSCR and debt-yield proceeds and mark LTV incomplete
- If capital-source terms are missing, show a source matrix rather than a recommendation

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Payoff, NOI, value, proposed debt terms, costs, reserves, and funding sources are available |
| MEDIUM | Core debt and NOI data are available, but payoff details or funding-source terms are incomplete |
| LOW | Only rough balance, maturity, and property income are available |

---

## Related Knowledge Bases

- [Capital Markets Benchmarks](../../../shared/capital-markets-benchmarks.md)
- [Rescue Capital and Preferred Equity](../../../shared/rescue-capital-and-pref-equity.md)
- [Metric Definitions](../../../shared/metric-definitions.md)
- [Working Rules](../../../shared/working-rules.md)

<!--
SPDX-License-Identifier: Apache-2.0
Modified by Plum, December 2026.

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
Author: Avi Hacker, J.D. Organization: The AI Consulting Network. Homepage: https://www.theaiconsultingnetwork.com
Source: https://github.com/ahacker-1/cre-agent-skills
-->
