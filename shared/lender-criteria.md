# Lender Criteria

Checked 2026-12-23. This is the one place in the plugin for lender minimums. It holds only criteria a lender or regulator publishes. A criterion with no published source has no number here: get it from the lender.

**How to use it:** take the program row, confirm the term sheet is still current, and enter the limits in the calculator's `tests` block. State the source beside each threshold in the deliverable.

## Published program limits

| Program | Minimum DSCR | Maximum LTV | Other published terms | Source and status |
|---|---|---|---|---|
| Freddie Mac Optigo conventional fixed-rate | 1.25x amortizing, every term | Amortizing or partial interest-only: 75% for terms of 5 to under 7 years, 80% for 7 years and longer. Full-term interest-only: 65% for 7 years or less, 70% for longer | DSCR on interest-only loans uses the amortizing payment. 30-year maximum amortization. $10 million minimum loan. Partial interest-only needs at least 2 years of amortization and a combined maturity LTV of 70% or less. Refinance test waived at 1.40x and 60% LTV. Actual/360 standard, 30/360 available. No minimum debt yield published | [Product sheet, April 2026](https://mf.freddiemac.com/docs/product/fixed_rate.pdf). Read directly |
| Fannie Mae conventional fixed-rate | 1.25x | 80% | Amortization up to 30 years | [Term sheet](https://multifamily.fanniemae.com/media/document/pdf/fixed-rate-mortgage-loans-term-sheet). **Seen only in search excerpts, and its date is unconfirmed. Confirm before use** |
| HUD 221(d)(4) and 223(f), market rate | 1.15x | 87% | 7% vacancy | [Mortgagee Letter 2025-03](https://www.hud.gov/sites/dfiles/OCHCO/documents/2025-03hsgml.pdf), January 8, 2025. Read directly |
| HUD 221(d)(4) and 223(f), affordable | 1.11x | 90% | 5% vacancy. Applies to tax-credit projects with a rent advantage | Same letter |
| HUD 221(d)(4) and 223(f), 90% or more rental assistance | 1.11x | 90% | 3% vacancy | Same letter |

HUD notes: the loan is the lowest of the amount requested, the statutory limits, the DSCR amount and the loan-ratio amount. The letter left cash-out limits unchanged, and it does not cover Section 232 or Risk Share loans.

## Published exit tests

| Program | Test | Source |
|---|---|---|
| Fannie Mae | Reversion cap rate at least 2.0 points above the initial cap rate, and a refinance rate at least 2.00 points above the gross note rate, measured against Tier 2 DSCR and LTV. This is guidance to lenders | [Multifamily Guide, Part II, Chapter 2, Section 204](https://mfguide.fanniemae.com/node/6346?section=7546) |
| Freddie Mac | Refinance test not required at an amortizing DSCR of 1.40x or more and LTV of 60% or less | Product sheet above |

## Supervisory LTV limits for banks and thrifts

These are ceilings on origination LTV, not targets. Meeting one is not evidence that a loan is sound.

| Loan category | Limit |
|---|---|
| Raw land | 65% |
| Land development | 75% |
| Construction: commercial, multifamily, other nonresidential | 80% |
| Construction: one- to four-family residential | 85% |
| Improved property | 85% |

Loans above the limits should not exceed 100% of total capital in aggregate. Within that amount, loans on property other than one- to four-family homes should not exceed 30%. Source: [12 CFR 34, Subpart D, Appendix A](https://www.law.cornell.edu/cfr/text/12/appendix-A_to_subpart_D_of_part_34).

## Appraisal thresholds

| Lender | Appraisal not required | State-certified appraiser required | Source |
|---|---|---|---|
| Banks and thrifts | Commercial real estate transaction of $500,000 or less. Business loan of $1,000,000 or less that does not rely mainly on real estate sale or rental income. Existing loan where **either** no new money is advanced beyond reasonable closing costs **or** there has been no obvious and material change that threatens the collateral. An evaluation is still needed in each case | Any transaction of $1,000,000 or more. Commercial real estate transaction of **more than** $500,000 | [12 CFR 34.43](https://www.law.cornell.edu/cfr/text/12/34.43) |
| Federally insured credit unions | Below $1,000,000 for commercial real estate, with a written estimate of market value from someone independent of loan production | $1,000,000 or more | [12 CFR 722.3](https://www.law.cornell.edu/cfr/text/12/722.3) |

12 CFR 34 applies to national banks and federal savings associations. The Federal Reserve and FDIC have parallel rules for the banks they supervise. The transaction amount is the loan amount, not the property value.

## Guaranty and ownership rules

| Rule | Requirement | Source |
|---|---|---|
| Credit union commercial loans | Without a full personal guarantee from the controlling principals, the file must document mitigating factors | [12 CFR 723.5](https://www.law.cornell.edu/cfr/text/12/723.5) |
| SBA 7(a) and 504 | Every individual owning 20% or more, directly or indirectly, gives an unlimited full guaranty. If nobody owns 20%, at least one owner must. Personal financial statements dated within 90 days, interim business statements within 120 days | [SOP 50 10 8.1](https://www.sba.gov/document/sop-50-10-lender-development-company-loan-programs), effective October 1, 2026 |
| Beneficial ownership | Each individual owning 25% or more, plus one person with control | [31 CFR 1010.230](https://www.law.cornell.edu/cfr/text/31/1010.230) |
| Beneficial ownership, repeat customers | FinCEN order FIN-2026-R001 (February 13, 2026) lets covered institutions stop re-verifying owners at each new account when the customer confirms earlier information is current. Using it is optional | [Law firm summary](https://www.mayerbrown.com/en/insights/publications/2026/02/more-is-not-always-better-fincen-grants-risk-based-relief-from-repeat-beneficial-ownership-verification-requirements). The order itself was not read |
| HVCRE exclusion | Borrower contributes at least 15% of the as-completed appraised value before advances, other than a nominal sum to secure the lien, and leaves it in until reclassification | [12 U.S.C. 1831bb](https://www.law.cornell.edu/uscode/text/12/1831bb) |

## CMBS watchlist tests

From the CREFC [Watchlist Implementation Guideline](https://css.crefc.org/crefcdocs/IRP8.4/9_9_Watchlist_Implementation_Guideline_8.0.doc). These put a loan on a servicer's watchlist. They are not loan covenants or origination limits. The document shows no publication date, and its body refers to version 7.1, so confirm the servicer's current version.

| Code | Trigger |
|---|---|
| 1E | Fixed-rate: NCF DSCR below 1.10x, or below 1.20x for healthcare and lodging |
| 1F (informational) | Fixed-rate: NCF DSCR below 75% of the underwritten figure, where the current DSCR is also below 1.40x |
| 1G | Floating-rate: DSCR below 1.00x and below 90% of the in-place NOI at underwriting. Uses NOI |
| 4A | Occupancy decline, excluding lodging. Fixed-rate: more than 20% below underwriting. Floating-rate: 10% of in-place tenants. Multifamily also when occupancy is below 80% |
| 4C | One tenant above 30% expiring within 12 months on loans of $30 million or more, or within 6 months on smaller loans |
| 4D | Top three tenants expiring within 6 months, each at least 5% of rentable area and together more than 30% |
| 5A | Maturity or anticipated repayment date in under 90 days, excluding fully amortizing loans |

## Lenders with no published minimum

| Lender | What to ask for |
|---|---|
| Bank or credit union | Written policy minimums for DSCR, debt yield, LTV and LTC by property type; the income definition; recourse and deposit requirements |
| Life company | Current quote: LTV, DSCR, term, minimum loan size, property and market criteria |
| CMBS | Current quote: debt yield and DSCR floors on NCF, LTV cap, reserves, cash management triggers |
| Debt fund or bridge lender | Current quote: as-is and as-stabilized LTV, LTC, in-place and exit debt yield, extension tests, rate cap, completion or carry guaranties |

If the user has no figures, size the loan at a range the user chooses and present proceeds by test. Do not fill the gap with a remembered market norm.
