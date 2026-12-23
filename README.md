# plum-cre-lending

Commercial real estate skills for AI agents, backed by a tested loan calculator. It covers lending and credit, debt maturities and refinancing, and property sales in the United States.

- **Works with any agent.** The skills are plain Markdown in the open [Agent Skills](https://agentskills.io) format, plus one Python script. Nothing is tied to a model or vendor.
- **The math is code.** Loan sizing, refinance gaps, stress tests, returns and offer comparisons run in a Python calculator with its own tests.
- **Rules have sources.** Program limits and regulatory thresholds link to the page they came from, with the date they were checked.
- **Gaps are shown.** A missing input or an unrun test is reported. Nothing is filled in with a guess.

## Install

### Any agent

With Node.js installed, run this in your project folder:

```bash
npx skills add chris-plum/plum-cre-lending
```

It asks which agents to install for. Add `-g` to install for every project.

### By hand

Download this repo and copy the folders inside `skills/` to where your agent looks. Each folder is complete on its own, so you can take one or all three.

| Agent | Project folder | All projects |
|---|---|---|
| Cursor, Codex, Goose | `.agents/skills/` | `~/.agents/skills/` |
| Kimi Code | `.agents/skills/` or `.kimi-code/skills/` | `~/.agents/skills/` or `~/.kimi-code/skills/` |
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` |
| Cline | `.cline/skills/` | `~/.cline/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Anything else that reads `SKILL.md` | Check its docs. `.agents/skills/` is the usual place | |

For Cline, copy by hand. Its docs do not list the `.agents/skills/` folder that the installer uses.

These paths were checked in December 2026 and can change between versions.

### Agents without skill support

Keep this repo in your project and tell the agent: "Read `skills/lender-credit/SKILL.md` and follow it." Use `capital-markets` or `brokerage` in place of `lender-credit` as needed. The agent must be able to read files. It also needs to run a local command to use the calculator.

### As a Claude Code plugin

```
/plugin marketplace add chris-plum/plum-cre-lending
/plugin install plum-cre-lending@plum-cre-lending
```

### Requirements

The calculator needs Python 3.9 or later and no packages.

## What's inside

| Skill | For | Covers |
|---|---|---|
| [lender-credit](skills/lender-credit/SKILL.md) | Lenders and credit staff | Loan sizing, sponsor and appraisal review, credit memos, annual reviews, covenants, problem loans, portfolio stress tests |
| [capital-markets](skills/capital-markets/SKILL.md) | Owners and their advisers | Maturity diagnosis, refinance gap, extensions and workouts, rescue capital, term sheets, CMBS servicing, lender packages, recapitalization memos |
| [brokerage](skills/brokerage/SKILL.md) | Investment sales brokers | Intake, broker opinion of value, listing proposals, offering memoranda, buyer process, bid comparison, negotiation, closing |

Each one holds eight task guides. Ask for the task in plain words. Most agents pick the skill themselves; if yours doesn't, name it ("use the lender-credit skill"). For example:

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

## Keeping it current

Rules and market figures were checked on December 23, 2026. Two files hold everything that dates: [lender-criteria.md](shared/lender-criteria.md) and [market-data.md](shared/market-data.md). [source-status.md](shared/source-status.md) lists what still needs confirming.

## Editing

Each skill folder carries its own copy of the shared files and the calculator, so it works when installed alone. Edit the originals in `shared/` and `scripts/`, then update the copies and run the tests:

```bash
python3 scripts/sync.py
python3 -m unittest discover -s scripts/tests
```

## Limits

This is decision support for professionals. It is not legal, tax, accounting, appraisal, investment or financing advice, and it does not replace a lender's policy, a licensed appraiser or counsel. Check every figure against its source before relying on it.

## License

Apache License 2.0. See [LICENSE](LICENSE), and [NOTICE](NOTICE) for copyright and third-party notices.
