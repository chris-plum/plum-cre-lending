---
name: lender-credit
description: "Analyzes U.S. commercial real estate loans from the lender's side. Use when screening or sizing a loan request, reviewing a sponsor, guarantor or appraisal, writing a credit memo, doing an annual review or risk rating, testing covenants or a watchlist, working out a problem loan, or stress testing a CRE loan portfolio."
license: Apache-2.0
compatibility: Works with any agent that supports Agent Skills. The calculator needs Python 3.9+ and permission to run a local command.
---

# CRE Lender and Credit

Eight skills for lenders, credit staff and portfolio managers. For a borrower or owner facing a maturity or refinance, use the `capital-markets` skill if it is installed.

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
| [Loan Request Screening and Sizing](references/loan-request-screening-and-sizing.md) | User needs an incoming loan request screened for product and policy fit, sized under every applicable test, and a pursue / pursue with structure / decline verdict |
| [Sponsor and Guarantor Analyst](references/sponsor-and-guarantor-analyst.md) | User needs sponsor or guarantor financial analysis, verified liquidity and net worth, global cash flow and global DSCR, or guaranty structure |
| [Appraisal and Valuation Reviewer](references/appraisal-and-valuation-reviewer.md) | User needs a CRE appraisal or evaluation reviewed for regulatory compliance and analytical reasonableness, or an accept / condition / reject decision |
| [Credit Memo Writer](references/credit-memo-writer.md) | User needs a CRE credit approval memorandum an approval authority, loan review, and an examiner can all read in the same order |
| [Annual Loan Review and Risk Rating](references/annual-loan-review-and-risk-rating.md) | User needs the periodic review of an existing CRE loan, refreshed ratios and appraisal-age testing, and a confirmed or changed risk rating |
| [Covenant Compliance and Watchlist Monitor](references/covenant-compliance-and-watchlist-monitor.md) | User needs covenant and reporting-obligation testing, or a watchlist placement, retention, or removal recommendation |
| [Problem Loan and Modification Analyst](references/problem-loan-and-modification-analyst.md) | User needs a deteriorating loan classified, the source of impairment named, or resolution paths compared with a lender action plan |
| [CRE Portfolio Concentration and Stress Tester](references/cre-portfolio-concentration-and-stress-tester.md) | User needs loan-book segmentation, supervisory concentration screening, sensitivity/scenario stress testing, or a board or ALCO-ready report |

## Calculator

`scripts/cre_calc.py` is in the same folder as this file. It needs Python 3.9 or later and no packages. Run it by its full path, using the folder this file was loaded from:

```bash
python3 /path/to/lender-credit/scripts/cre_calc.py example COMMAND     # print a sample input
python3 /path/to/lender-credit/scripts/cre_calc.py COMMAND input.json  # run it
```

On Windows, use `python` or `py -3` if `python3` is not found. Save input files in the user's working folder, not in this one.

Print the example first to get the field names. Its figures are made up, so replace every value and delete any field the user has no figure for. Rates and ratios are decimals, so 5.75% is `0.0575`. The calculator rejects unknown fields and never fills in a lender threshold.

If you cannot run commands here, say so and give the user the input file and the command to run. Do not work the results out yourself.

| Command | Result |
|---|---|
| `noi` | Income waterfall to NOI and NCF |
| `metrics` | DSCR, debt yield, LTV, break-evens for one loan |
| `size` | Supportable proceeds under every test, and which test controls |
| `stress` | Ratios and covenant breach points under named shocks |
| `npv` | Workout paths ranked by present value |
| `global-dscr` | Borrower and guarantor cash flow over all obligations |
| `concentration` | CRE concentration screens and LTV exception baskets |
| `value` | Income value at a range of cap rates, on the buyer's property taxes |

## Shared Files

Read only the ones the task needs.

- [Metric Definitions](shared/metric-definitions.md) - how every ratio, gap and value is defined
- [Lender Criteria](shared/lender-criteria.md) - published program limits, appraisal thresholds, guaranty rules, CMBS watchlist codes
- [Lender Credit Policy Benchmarks](shared/lender-credit-policy-benchmarks.md) - what a CRE credit policy covers, structure by lender type, exceptions
- [Regulatory Risk Rating and Classification](shared/regulatory-risk-rating-and-classification.md) - risk ratings, classification, nonaccrual, workouts
- [Credit Memo and Appraisal Review Standards](shared/credit-memo-and-appraisal-review-standards.md) - memo content and valuation review
- [CRE Concentration and Stress Testing](shared/cre-concentration-and-stress-testing.md) - concentration screens and stress methods
- [Property Tax Reassessment](shared/property-tax-reassessment.md) - what a sale does to the tax bill
- [Market Data](shared/market-data.md) - dated market snapshot

<!--
SPDX-License-Identifier: Apache-2.0
Modified by Plum, December 2026.

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
Author: Avi Hacker, J.D. Organization: The AI Consulting Network. Homepage: https://www.theaiconsultingnetwork.com
Source: https://github.com/ahacker-1/cre-agent-skills
-->
