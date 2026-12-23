# Rescue Capital Comparator

Compare preferred equity, mezzanine debt, JV equity, bridge debt, note purchase, discounted payoff, and sale alternatives.

---

## When to Use This Skill

Use this skill when a CRE asset has a refinance gap, maturity shortfall, operating deficit, capex need, or broken capital stack that may require new third-party capital.

---

## What You'll Need to Provide

- Current capital stack and ownership structure
- Existing loan payoff, maturity, and consent requirements
- Refinance gap or capital need
- Current and stabilized NOI
- Business plan, capex, leasing, and exit assumptions
- Sponsor contribution and desired control economics
- Indicative terms from rescue capital providers, if available

---

## Mission

Rank the viable rescue-capital alternatives by certainty, cost, control, dilution, consent risk, and exit feasibility.

---

## Strategy

### Step 1: Define the Capital Need

Break the need into:

- loan paydown
- reserve requirement
- capex
- TI/LC or lease-up funding
- operating deficit
- transaction costs
- contingency

Take the total gap from [Refinance Proceeds Gap Analyzer](refinance-proceeds-gap-analyzer.md), then add needs that arise after closing. Do not count a closing reserve again under capex or TI/LC.

### Step 2: Identify Viable Capital Sources

Screen:

- sponsor equity
- third-party common equity
- preferred equity
- mezzanine debt
- bridge or stretch senior debt
- note purchase
- discounted payoff capital
- sale

### Step 3: Compare Economics

For each source, identify:

- amount
- rate, preferred return, or target return
- current pay vs accrual
- fees
- minimum multiple
- redemption date
- upside participation
- dilution
- control rights

Build each provider's cash flows, with money in as one sign and every fee, current payment, accrued return and exit cost as the other, and run the calculator's `irr` command. If a minimum multiple applies, use the larger exit payment. Compare at two or more exit dates, because fees and minimum multiples make short holds expensive.

A note purchase is made by a new lender and a discounted payoff is an agreement with the existing one. Compare them as paths. Neither is a source of cash for the borrower.

### Step 4: Compare Execution Risk

Score:

- time to close
- senior-lender consent
- intercreditor or recognition agreement
- appraisal or valuation dependency
- legal complexity
- sponsor alignment
- exit path

### Step 5: Recommend Capital Strategy

Rank alternatives and state:

- best overall path
- fastest path
- least dilutive path
- highest certainty path
- paths to reject

---

## Output Format

```markdown
# Rescue Capital Comparator
## Property:
## Capital Need:
## Recommended Path:

### Capital Need Breakdown
| Need | Amount |
|---|---:|

### Alternative Comparison
| Alternative | Amount | All-in Cost (IRR) and Exit Date | Consent Risk | Control / Dilution | Exit Feasibility | Verdict |
|---|---:|---|---|---|---|---|

### Preferred Path
- Structure:
- Key terms:
- Required consents:
- Sponsor impact:
- Exit plan:

### Paths to Reject
- ...

### Sensitivities
- ...

### Confidence Level
HIGH | MEDIUM | LOW
```

---

## Quality Checks

- Separates paydown need from operating and capex need
- Scores consent and intercreditor risk
- Flags sponsor dilution and control changes
- Includes exit feasibility
- Does not recommend preferred equity or mezzanine without senior-lender consent analysis

---

## Red Flags & Dealbreakers

- Rescue capital has no realistic repayment or redemption path
- Control triggers are likely to be tripped immediately
- New money only delays default
- Sponsor dilution removes execution incentive
- Required senior-lender consent is unlikely
- Total cost of capital consumes remaining asset value

---

## When Data is Missing

- If term sheets are missing, compare structures qualitatively
- If senior-loan consent rights are unknown, mark subordinate capital as conditional
- If valuation is missing, stress outcomes under low-value case
- If sponsor preferences are unknown, show control and dilution consequences clearly

---

## Confidence Scoring

| Level | Criteria |
|---|---|
| HIGH | Capital need, existing documents, value, business plan, sponsor preferences, and indicative terms are available |
| MEDIUM | Need and business plan are available, but capital terms or consent rights are incomplete |
| LOW | High-level gap only; no term sheets or consent details |

---

## Related Knowledge Bases

- [Rescue Capital and Preferred Equity](../../../shared/rescue-capital-and-pref-equity.md)
- [Capital Markets Benchmarks](../../../shared/capital-markets-benchmarks.md)
- [Workout and Extension Structures](../../../shared/workout-and-extension-structures.md)
- [Working Rules](../../../shared/working-rules.md)
- [Metric Definitions](../../../shared/metric-definitions.md)

<!--
SPDX-License-Identifier: Apache-2.0
Modified by Plum, December 2026.

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
Author: Avi Hacker, J.D. Organization: The AI Consulting Network. Homepage: https://www.theaiconsultingnetwork.com
Source: https://github.com/ahacker-1/cre-agent-skills
-->
