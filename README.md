# plum-cre-lending

Commercial real estate skills for Claude Code, backed by a tested loan calculator. It covers lending and credit, debt maturities and refinancing, and property sales in the United States.

- **The math is code.** Loan sizing, refinance gaps, stress tests, returns and offer comparisons run in a Python calculator with its own tests.
- **Rules have sources.** Program limits and regulatory thresholds link to the page they came from, with the date they were checked.
- **Gaps are shown.** A missing input or an unrun test is reported. Nothing is filled in with a guess.

## Install

```
/plugin marketplace add chris-plum/plum-cre-lending
/plugin install plum-cre-lending@plum-cre-lending
```

The calculator needs Python 3.9 or later and nothing else.

## What's inside

| Skill | For | Covers |
|---|---|---|
| [lender-credit](skills/lender-credit/SKILL.md) | Lenders and credit staff | Loan sizing, sponsor and appraisal review, credit memos, annual reviews, covenants, problem loans, portfolio stress tests |
| [capital-markets](skills/capital-markets/SKILL.md) | Owners and their advisers | Maturity diagnosis, refinance gap, extensions and workouts, rescue capital, term sheets, CMBS servicing, lender packages, recapitalization memos |
| [brokerage](skills/brokerage/SKILL.md) | Investment sales brokers | Intake, broker opinion of value, listing proposals, offering memoranda, buyer process, bid comparison, negotiation, closing |

Each one holds eight task guides. Ask for the task in plain words, for example:

- "Size this refinance request against our policy. T-12 and rent roll attached."
- "Our loan matures in seven months. What's the gap?"
- "Compare these four offers net of credits."

The brokerage skill covers property sales. It does not cover placing debt for a borrower.

## The calculator

`scripts/cre_calc.py` does the arithmetic so the model doesn't have to. It takes and returns JSON.

```bash
python3 scripts/cre_calc.py --help
python3 scripts/cre_calc.py example refi-gap > deal.json
python3 scripts/cre_calc.py refi-gap deal.json
```

It rejects misspelled fields and rates typed as percents. It has no built-in lender thresholds: a test without one is listed as not run, and the result is marked provisional.

Run the tests with:

```bash
python3 -m unittest discover -s scripts/tests
```

## Keeping it current

Rules and market figures were checked on December 23, 2026. Two files hold everything that dates: [lender-criteria.md](shared/lender-criteria.md) and [market-data.md](shared/market-data.md). [source-status.md](shared/source-status.md) lists what still needs confirming.

## Limits

This is decision support for professionals. It is not legal, tax, accounting, appraisal, investment or financing advice, and it does not replace a lender's policy, a licensed appraiser or counsel. Check every figure against its source before relying on it.

## License

Apache License 2.0. See [LICENSE](LICENSE), and [NOTICE](NOTICE) for copyright and third-party notices.
