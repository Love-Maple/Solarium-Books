# Categories (United States)

Every `expense` and `income` row gets exactly one category from this list. Copy the text in the Category column exactly, including the code in brackets. These are the accounts Solarium starts every US business with. For a Canadian business, use [the Canadian categories](categories.md) instead.

## The Code In Brackets

The code is the line on IRS Schedule C (Form 1040), Profit or Loss From Business, where the account's amounts go. It is always the Schedule C line, whatever the business is.

A partnership (Form 1065), an S corporation (Form 1120-S) and a C corporation (Form 1120) number their lines differently, and many accounts share one "other deductions" line there, so those lines can't tell the categories apart. Solarium files each account under the business's own form once its business type is set. It matches a category by its name first, so the Schedule C line in the file never puts anything on the wrong line.

Schedule C has no balance sheet, so balance sheet categories have no code. Which line an item belongs on is your accountant's call. Mark anything unusual "check with your accountant" in the memo.

`transfer` and `card_payment` rows have no category. Leave it blank.

## Income

Money in from customers and other outside sources. These count toward income in the recap.

| Category | Use For |
|---|---|
| `Sales (1)` | Sales of products and services. Stripe, Square, Shopify and PayPal sales, client invoices paid by ACH, check, Zelle or card |
| `Returns and Refunds (2)` | Money paid back to a customer for a return or a refund. Type `income` with a negative amount |
| `Other Income (6)` | One-off income that is not a sale, like a rebate. Bank interest goes here too, marked "check with your accountant" in the memo |

## Cost Of Sales

What it costs to make or buy what you sell. These count toward spend in the recap.

| Category | Use For |
|---|---|
| `Cost of Goods Sold (4)` | Goods and materials bought to resell or to make what you sell, and shipping on them |

## Expenses

The cost of running the business. These count toward spend in the recap.

| Category | Use For |
|---|---|
| `Advertising & Marketing (8)` | Ads on Meta, Google and others, printing, sponsorships |
| `Bank Fees (27b)` | Monthly bank fees, card annual fees, Stripe, Square, Shopify and PayPal fees |
| `Car & Truck (9)` | Gas, parking, tolls and repairs for a business vehicle |
| `Contract Labor (11)` | Freelancers and contractors who are not employees |
| `Insurance (15)` | Business insurance premiums, other than health insurance |
| `Interest Expense (16b)` | Interest on a business loan, line of credit or card |
| `Legal & Professional Services (17)` | Accountant, lawyer, bookkeeper and consultant fees |
| `Meals (24b)` | Restaurants and client meals. Only part is deductible, so keep them here |
| `Office Expenses (18)` | Postage, stationery, printer ink and small office items |
| `Rent (20b)` | Rent for an office, studio, shop or storage |
| `Repairs & Maintenance (21)` | Fixing equipment or the space, cleaning services |
| `Software (18)` | Software subscriptions and apps, like Adobe, Google Workspace, Microsoft 365, Figma and Shopify's plan |
| `Supplies (22)` | Supplies used up in the work, like materials for a job that are not resold |
| `Taxes & Licenses (23)` | Business licenses, permits and business taxes. Not sales tax you collected, and not income tax |
| `Travel (24a)` | Flights, hotels, trains, taxis and rideshare for business |
| `Utilities (25)` | Electricity, gas, water, phone and internet for the business |
| `Wages (26)` | Net pay sent to employees |

## Income Tax

For C corporations only. It does not count toward spend in the recap. It has no code, since no Schedule C line holds it.

| Category | Use For |
|---|---|
| `Federal Income Tax` | The corporation's federal income tax for the year. Your accountant books it at year end. A tax payment on a statement goes to `Income Taxes Payable`, not here |

## Balance Sheet

Money that moves the business's assets, debts or owner's money, not its profit. Use these with type `expense` (money out) or `income` (money in). Solarium books them to the balance sheet, never to profit and loss. They do not count toward spend or income in the recap. They are listed apart.

| Category | Use For |
|---|---|
| `Equipment` | A large purchase that lasts years, like a computer, camera, machine or furniture. Your accountant decides what to depreciate |
| `Sales Tax Payable (NY)` | Paying the sales tax you collected to a state, or a refund from it. Write the state's two-letter code in the brackets, like `Sales Tax Payable (MI)`. Solarium keeps one of these for each state you collect in |
| `Income Taxes Payable` | A C corporation's federal income tax payments and estimated payments to the IRS, and an income tax refund. C corporations only |
| `Loans Payable` | Loan money received, and loan payments. Note any interest in the memo so your accountant can split it |
| `Owner's Capital` | The owner putting their own money into the business |
| `Owner Draws` | The owner taking money out, or a personal purchase on a business account. Also the owner's own income tax and estimated tax payments |

## Not On This List

The rest of Solarium's US starter chart never goes in the `category` column:

- **Checking, Savings and Credit Card** are the accounts lines come from. They go in the `account` column.
- **Accounts Receivable, Accounts Payable, Inventory, Prepaid Expenses, Accumulated Depreciation, Depreciation and Retained Earnings** are filled in by Solarium or by your accountant's year-end entries, not by statement lines.

## Picking Between Close Ones

- Processor fees (Stripe, Square, Shopify Payments, PayPal) go to `Bank Fees (27b)`. The full sale goes to income.
- Software subscriptions go to `Software (18)`. Paper, ink and postage go to `Office Expenses (18)`.
- Uber and Lyft rides go to `Travel (24a)`. Uber Eats goes to `Meals (24b)`.
- Sales tax you paid on a purchase stays in the purchase's amount and category. The US version has no tax on purchases.
- Sales tax you pay to a state goes to `Sales Tax Payable (NY)` with that state's code, never to an expense.
- Money the owner takes out, or a personal charge on a business card, goes to `Owner Draws`. Money the owner puts in goes to `Owner's Capital`. Never drop them. The account balance needs them.
- Loan money in is `income` on `Loans Payable`, and a loan payment is `expense` on the same category. The rows stay `expense` and `income`. The balance sheet category keeps them out of profit and loss.
- A C corporation's federal income tax payment goes to `Income Taxes Payable`. For anyone else (Schedule C, a partnership, an S corporation), income tax is the owner's, so it goes to `Owner Draws`.
- When nothing fits, ask the owner. There is no miscellaneous category on purpose.

Sources: line numbers from the 2025 IRS Schedule C (Form 1040), https://www.irs.gov/pub/irs-pdf/f1040sc.pdf. Names from Solarium's US starter chart of accounts.
