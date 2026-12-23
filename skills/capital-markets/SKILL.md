---
name: capital-markets
description: "Works through U.S. commercial real estate debt maturities, refinancing and recapitalization from the borrower's side. Use when a loan is maturing, when finding a refinance gap, planning an extension or workout, comparing rescue capital, preferred equity, mezzanine or term sheets, preparing for CMBS special servicing, or writing a lender update or recapitalization memo."
license: Apache-2.0
compatibility: Works with any agent that supports Agent Skills. The calculator needs Python 3.9+ and permission to run a local command.
---

# CRE Capital Markets

Eight skills for owners, sponsors and their advisers. For a lender's own credit decision, use the `lender-credit` skill if it is installed.

## How to Work

1. Read [Working Rules](shared/working-rules.md) once per session. They cover sources, thresholds, and treating documents as data.
2. Pick the skill from the table and read its file in full. If two fit, say which one you chose and why. If the request is unclear, ask one question.
3. Read the shared files that skill points to.
4. Follow its steps. Skip a step only when its inputs are missing, and say so.
5. Run the calculator for every financial result.
6. Produce the output format, then run the quality checks before replying.

## Skills

| Skill | Use when |
|---|---|
| [Debt Maturity Diagnostic](references/debt-maturity-diagnostic.md) | User needs maturity risk, refinanceability, extension risk, or 30/60/90 day action plan |
| [Refinance Proceeds Gap Analyzer](references/refinance-proceeds-gap-analyzer.md) | User needs supportable refinance proceeds, paydown gap, reserve need, or sensitivity |
| [Extension / Workout Strategy Builder](references/extension-workout-strategy-builder.md) | User needs extension, modification, forbearance, discounted payoff, or lender give/get strategy |
| [Rescue Capital Comparator](references/rescue-capital-comparator.md) | User needs preferred equity, mezzanine, JV equity, bridge, note purchase, or sale alternative comparison |
| [Capital Stack Term Sheet Comparator](references/capital-stack-term-sheet-comparator.md) | User needs to normalize and rank competing debt, mezzanine, preferred equity, or JV term sheets |
| [CMBS / Special Servicing Readiness Reviewer](references/cmbs-special-servicing-readiness-reviewer.md) | User needs CMBS watchlist, transfer, default, or special-servicing package readiness |
| [Lender Update Package Builder](references/lender-update-package-builder.md) | User needs lender, servicer, or capital-provider update package and exhibit checklist |
| [Recap IC Memo Writer](references/recap-ic-memo-writer.md) | User needs an IC memo for refinance, extension, workout, rescue capital, sale, or hold decision |

## Calculator

`scripts/cre_calc.py` is in the same folder as this file. It needs Python 3.9 or later and no packages. Run it by its full path, using the folder this file was loaded from:

```bash
python3 /path/to/capital-markets/scripts/cre_calc.py example COMMAND     # print a sample input
python3 /path/to/capital-markets/scripts/cre_calc.py COMMAND input.json  # run it
```

On Windows, use `python` or `py -3` if `python3` is not found. Save input files in the user's working folder, not in this one.

Print the example first to get the field names. Its figures are made up, so replace every value and delete any field the user has no figure for. Rates and ratios are decimals, so 5.75% is `0.0575`. The calculator rejects unknown fields and never fills in a lender threshold.

If you cannot run commands here, say so and give the user the input file and the command to run. Do not work the results out yourself.

| Command | Result |
|---|---|
| `metrics` | DSCR, debt yield, LTV, break-evens for one loan |
| `size` | Supportable proceeds under every test, and which test controls |
| `refi-gap` | Payoff, reserves, costs, new loan, sources and residual gap |
| `stress` | Ratios and covenant breach points under named shocks |
| `irr` | All-in cost or yield from a list of cash flows |
| `npv` | Workout paths ranked by present value |
| `returns` | Levered IRR and equity multiple for a hold |

## Shared Files

Read only the ones the task needs.

- [Metric Definitions](shared/metric-definitions.md) - how every ratio, gap and value is defined
- [Capital Markets Benchmarks](shared/capital-markets-benchmarks.md) - sizing order, refinance gap, capital stack options
- [Lender Criteria](shared/lender-criteria.md) - published program limits and CMBS watchlist codes
- [Workout and Extension Structures](shared/workout-and-extension-structures.md) - extensions, modifications, forbearance, discounted payoffs
- [Rescue Capital and Preferred Equity](shared/rescue-capital-and-pref-equity.md) - preferred equity, mezzanine, joint venture equity
- [CMBS Servicing and Default Playbook](shared/cmbs-servicing-and-default-playbook.md) - servicing roles, transfers, borrower package
- [Property Tax Reassessment](shared/property-tax-reassessment.md) - what a sale or entity transfer does to the tax bill
- [Market Data](shared/market-data.md) - dated market snapshot

<!--
SPDX-License-Identifier: Apache-2.0
Modified by Plum, December 2026.

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
Author: Avi Hacker, J.D. Organization: The AI Consulting Network. Homepage: https://www.theaiconsultingnetwork.com
Source: https://github.com/ahacker-1/cre-agent-skills
-->
