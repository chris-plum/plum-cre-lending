# Instructions for agents

## Using the skills

For a commercial real estate task, read the matching file and follow it:

- `skills/lender-credit/SKILL.md`: a lender's view of a loan, sponsor, appraisal, covenant or portfolio
- `skills/capital-markets/SKILL.md`: a borrower's maturity, refinance gap, workout, term sheets or recapitalization
- `skills/brokerage/SKILL.md`: selling a property, from listing to closing

Run the calculator for every financial result. Do not work figures out yourself.

## Changing this repo

- `shared/` and `scripts/cre_calc.py` are the originals. The copies in `skills/*/shared/` and `skills/*/scripts/` are generated, so never edit them.
- After any change, run `python3 scripts/sync.py`, then `python3 -m unittest discover -s scripts/tests`.
- Keep the skills neutral. Do not use one agent's variables, tool names or commands in `skills/` or `shared/`.
- A skill may link only to files inside its own folder.
- Every rule, threshold and market figure needs a source and a date. List anything unconfirmed in `shared/source-status.md`.
- Keep the notice comment at the end of each file, and keep `NOTICE` and `LICENSE`.
- This repo is public. Never commit client, borrower or deal data.
