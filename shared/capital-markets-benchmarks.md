# Capital Markets Benchmarks

Reference guide for sizing CRE debt, diagnosing refinance gaps, and comparing lender or capital-stack alternatives.

---

## Core Debt Metrics

Definitions for LTV, LTC, DSCR, debt yield, debt constant, break-even occupancy and the refinance gap are in [Metric Definitions](metric-definitions.md). The calculator uses the same definitions.

Use in-place, trailing and stabilized income separately. Never size a refinance on stabilized income unless the lender's structure pays for getting there, through future funding or an earnout, and the lender has confirmed it.

---

## Sizing Hierarchy

For any refinance, recap, acquisition debt, or rescue-capital analysis, calculate supportable proceeds under each test and use the lowest credible result as the controlling proceeds estimate.

1. DSCR proceeds
2. Debt-yield proceeds
3. LTV proceeds
4. LTC proceeds, if acquisition, capex, or redevelopment
5. Loan-per-unit, loan-per-key, or loan-per-square-foot sanity check
6. Sponsor liquidity and reserve requirement
7. Lender appetite and property-type overlay

The controlling test should be named explicitly. If multiple tests bind, show all.

---

## Where Thresholds Come From

This file gives no screening ranges by property type, because no reliable published source for them was found. Get each threshold in this order:

1. Use a live quote or term sheet first, and record its source and date.
2. For agency and HUD multifamily, use [Lender Criteria](lender-criteria.md).
3. For banks, life companies, CMBS and debt funds, ask the lender. No published minimum exists.
4. With no thresholds at all, size at a range the user picks and show proceeds by test.

Averages in [Market Data](market-data.md) describe closed loans. Use them to check whether a quote looks unusual, never to size a loan.

---

## Refinance Gap Waterfall

Run the calculator's `refi-gap` command, which follows this order:

1. Contractual payoff: principal, accrued interest, default interest, exit fee, yield maintenance or prepayment premium, and the lender's legal and servicer costs. **Reserves do not belong here.**
2. Discounted payoff, only if the lender has agreed to it in writing. It replaces the contractual payoff.
3. Reserves to fund at closing: taxes, insurance, capital work, TI/LC, debt service, operating deficits
4. Closing costs and lender deposits, less any existing reserves returned
5. Supportable new senior loan from the sizing hierarchy
6. **Total gap** = payoff + reserves + closing costs - returned reserves - new loan
7. Firm sources: sponsor equity, new JV equity, preferred equity, mezzanine debt, sale of another asset. A source is firm once committed, with any senior-lender consent in hand.
8. Residual gap after firm sources

Report the paydown gap (payoff less new loan) beside the total gap, each under its own name. Do not present a refinance as solved if the paydown is covered and the reserves are not.

A discount on a note purchase is not a source of funds. The note buyer pays cash for the note, and the borrower's payoff does not change until the note holder agrees to change it.

---

## Capital Stack Alternatives

| Alternative | Best Fit | Key Constraint |
|---|---|---|
| Senior refinance | Stabilized or near-stabilized asset | DSCR, debt yield, LTV, rollover |
| Senior extension | Sound asset with near-term timing issue | Lender consent, paydown, fees, maturity tests |
| Bridge debt | Transitional asset with credible takeout | Interest reserve, capex/leasing budget, exit |
| Mezzanine debt | Strong senior lender consent path and equity value | Intercreditor agreement, remedies, current-pay burden |
| Preferred equity | Need capital behind senior debt with flexible economics | Governance rights, dilution, redemption, recognition agreement |
| Common JV equity | Large gap or reset basis | Sponsor dilution and control |
| Note sale / discounted payoff | Lender wants exit and borrower has capital | Price discovery, release terms, tax effects |
| Asset sale | Refinance not viable or ownership cannot fund gap | Timing, value, broker process, lender cooperation |

---

## Required Inputs Checklist

- Existing loan payoff letter or loan statement
- Maturity date and extension options
- Interest rate, amortization, IO period, reserves, covenants, fees
- Current NOI, T-12, budget, and rent roll
- In-place and stabilized pro forma
- Current valuation support or broker opinion
- Leasing, capex, and carry budget
- Sponsor liquidity and willingness to contribute
- Lender type and servicing path
- Property type, market, tenancy, and risk narrative

---

## Red Flags

- Maturity is inside 180 days and no lender package is ready
- Existing payoff exceeds supportable proceeds and sponsor cannot fund paydown
- Refinance depends only on lower rates without NOI or value improvement
- DSCR, debt yield, and LTV all fail
- Major rollover occurs before or soon after proposed new maturity
- Existing lender requires paydown, reserves, or recourse the borrower has not modeled
- Rescue capital solves maturity but leaves no credible exit
- Proposed capital source requires consent that has not been confirmed

---

## Use With Skills

- Debt Maturity Diagnostic
- Refinance Proceeds Gap Analyzer
- Capital Stack Term Sheet Comparator
- Rescue Capital Comparator
- Recap IC Memo Writer

<!--
SPDX-License-Identifier: Apache-2.0
Modified by Plum, December 2026.

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
-->
