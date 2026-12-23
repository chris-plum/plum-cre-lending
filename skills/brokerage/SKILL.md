---
name: brokerage
description: "Supports U.S. seller-side commercial property sales. Use when starting a listing, preparing a broker opinion of value, listing proposal, teaser or offering memorandum, running a buyer process or data room, comparing offers, preparing a negotiation brief, or tracking a deal from signed contract to closing. Not for placing debt."
license: Apache-2.0
compatibility: Works with any agent that supports Agent Skills. The calculator needs Python 3.9+ and permission to run a local command.
---

# CRE Investment Sales Brokerage

Eight skills for brokers selling commercial property. They cover investment sales only. Placing a loan for a borrower is not covered here; the `capital-markets` skill, if installed, helps with sizing and lender packages.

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
| [Assignment Intake Manager](references/assignment-intake-manager.md) | User is beginning a seller-side investment sales assignment and needs a structured kickoff |
| [Broker Opinion of Value Builder](references/broker-opinion-of-value-builder.md) | User needs a broker pricing opinion or BOV-style listing valuation package |
| [Listing Proposal Builder](references/listing-proposal-builder.md) | User needs a seller-facing listing proposal or process recommendation |
| [Offering Memorandum and Teaser Writer](references/offering-memorandum-and-teaser-writer.md) | User needs buyer-facing marketing copy, a teaser, or OM structure |
| [Buyer Process and Data Room Manager](references/buyer-process-and-data-room-manager.md) | User needs confidentiality, qualification, buyer access, or data-room process control |
| [Call for Offers and Bid Leveling Analyst](references/call-for-offers-and-bid-leveling-analyst.md) | User needs offer comparison, bid leveling, or BAFO guidance |
| [Deal Term Negotiation Brief Builder](references/deal-term-negotiation-brief-builder.md) | User needs a seller-side negotiation brief for LOI or purchase terms |
| [PSA to Close Transaction Coordinator](references/psa-to-close-transaction-coordinator.md) | User needs seller-side transaction coordination from signed deal through closing |

## Calculator

`scripts/cre_calc.py` is in the same folder as this file. It needs Python 3.9 or later and no packages. Run it by its full path, using the folder this file was loaded from:

```bash
python3 /path/to/brokerage/scripts/cre_calc.py example COMMAND     # print a sample input
python3 /path/to/brokerage/scripts/cre_calc.py COMMAND input.json  # run it
```

On Windows, use `python` or `py -3` if `python3` is not found. Save input files in the user's working folder, not in this one.

Print the example first to get the field names. Its figures are made up, so replace every value and delete any field the user has no figure for. Rates and ratios are decimals, so 5.75% is `0.0575`. The calculator rejects unknown fields and never fills in a lender threshold.

If you cannot run commands here, say so and give the user the input file and the command to run. Do not work the results out yourself.

| Command | Result |
|---|---|
| `noi` | Income waterfall to NOI and NCF |
| `value` | Income value at a range of cap rates, on the buyer's property taxes |
| `size` | Supportable proceeds under every test, and which test controls |
| `bids` | Offers ranked by price net of credits |

## Shared Files

Read only the ones the task needs.

- [Metric Definitions](shared/metric-definitions.md) - how every ratio, gap and value is defined
- [Brokerage Investment Sales Process](shared/brokerage-investment-sales-process.md) - the process from intake to closing
- [Broker Opinion of Value Guidance](shared/broker-opinion-of-value-guidance.md) - pricing methods, and how a broker opinion differs from an appraisal
- [Marketing Confidentiality and Buyer Process](shared/marketing-confidentiality-and-buyer-process.md) - teasers, confidentiality, buyer checks, data room
- [Offer Negotiation and Closing Playbook](shared/offer-negotiation-and-closing-playbook.md) - comparing offers, best and final, closing
- [Property Tax Reassessment](shared/property-tax-reassessment.md) - pricing on the buyer's tax bill
- [Market Data](shared/market-data.md) - dated market snapshot

<!--
SPDX-License-Identifier: Apache-2.0
Modified by Plum, December 2026.

Built and maintained by [The AI Consulting Network](https://www.theaiconsultingnetwork.com/?utm_source=github&utm_medium=skill-file&utm_campaign=cre-agent-skills), the commercial real estate AI consulting practice of Avi Hacker, J.D., and part of [CRE Agent Skills](https://github.com/ahacker-1/cre-agent-skills), an open-source library of AI skills for commercial real estate.

Copyright 2026 Avi Hacker, J.D. / The AI Consulting Network. Licensed under the [Apache License 2.0](https://github.com/ahacker-1/cre-agent-skills/blob/main/LICENSE). This attribution notice must be retained in all copies, redistributions, and derivative works of this file.
Author: Avi Hacker, J.D. Organization: The AI Consulting Network. Homepage: https://www.theaiconsultingnetwork.com
Source: https://github.com/ahacker-1/cre-agent-skills
-->
