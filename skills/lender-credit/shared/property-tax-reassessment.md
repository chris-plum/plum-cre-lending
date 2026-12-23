# Property Tax Reassessment

Checked 2026-12-23. A buyer's property tax bill can be much higher than the seller's. Pricing or sizing on the seller's bill overstates income, value and proceeds. Settle this question before using any trailing tax figure in a purchase, a sale or an acquisition loan.

## How to handle it

1. Find the current assessed value, the tax rate, any exemption or cap, and the date the last assessment took effect.
2. Establish what a sale does in that state and county. Use the table below as a start, then confirm with the assessor or a local tax adviser.
3. Run the calculator's `value` command. Use `tax_share_of_price` where the sale resets the assessment, or `buyer_property_tax` where the bill can be estimated in dollars.
4. For a loan, put the buyer's expected tax bill into underwritten operating expenses and state the year it takes effect.
5. For a refinance with no change of ownership, use the current bill plus any scheduled increase.

`tax_share_of_price` is the tax rate multiplied by the assessment ratio. A 2.5% rate on an assessment of 50% of market value is 0.0125. If assessors in that county usually set values below the sale price, use the evidence and cite it.

## State notes

| State | What a sale does | Source |
|---|---|---|
| California | A change in ownership resets the assessment to market value, for commercial property too. Otherwise growth is limited to inflation or 2%, whichever is lower. Some leases of 35 years or more count as a change in ownership | [Board of Equalization](https://www.boe.ca.gov/proptaxes/faqs/changeinownership.htm) |
| Florida | The 10% annual cap on non-homestead property ends on a change of ownership or control, including a transfer of more than 50% of the owning entity. Value resets on the following January 1. The cap does not apply to school taxes. An improvement adding 25% or more to value can also reset it | Florida Statutes 193.1554 and 193.1555 |
| Oregon | **A sale is not listed among the events that reset the assessment.** Assessed value is the lower of market value and a maximum assessed value that generally grows 3% a year. The buyer usually keeps the seller's assessed value, commercial property included. This is a reading of the statute, so confirm it locally | [ORS 308.146](https://www.oregonlegislature.gov/bills_laws/ors/ors308.html) |
| South Carolina | A transfer resets value as of December 31 of the transfer year. Commercial and rental property is assessed at 6%, owner-occupied homes at 4%. A buyer may claim a 25% exemption on 6% property, not below the current taxable value, by notifying the assessor before January 31 | [Title 12, Chapter 43](https://www.scstatehouse.gov/code/t12c043.php) and [Chapter 37](https://www.scstatehouse.gov/code/t12c037.php) |
| Texas | Property is appraised at market value each January 1, so a sale matters less than in California. The 20% annual limit on non-homestead property up to $5,320,000 (2026) does not pass to a new owner straight away and **expires December 31, 2026**. No extension was found. The next Legislature convenes January 12, 2027, so check again | [Texas Comptroller](https://comptroller.texas.gov/taxes/property-tax/valuing-property.php) |

Every other state: unverified here. Research it for the property's county.

## Wording for a deliverable

> Property tax is underwritten at $[amount], based on [method and source]. The seller's current bill is $[amount]. The difference is worth about $[amount] of value at a [rate]% cap rate.
