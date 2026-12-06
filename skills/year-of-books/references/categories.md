# Categories (Canada)

Every `expense` and `income` row gets exactly one category from this list. Copy the text in the Category column exactly, including the code in brackets. These are the accounts Solarium starts every Canadian business with, written as "Name (code)", so the file maps one to one when you import it. For a US business, use [the US categories](categories-us.md) instead.

The code in brackets is the CRA GIFI code Solarium files the account under (CRA RC4088, General Index of Financial Information). Which GIFI line an item belongs on is your accountant's call. Mark anything unusual "check with your accountant" in the memo.

`transfer` and `card_payment` rows have no category. Leave it blank.

## Income

Money in from customers and other outside sources. These count toward income in the recap.

| Category | Use For |
|---|---|
| `Sales Revenue (8000)` | Sales of products. Shopify, Square and Stripe sales of goods |
| `Service Revenue (8000)` | Fees for services, client invoices paid by e-transfer, cheque or card |
| `Other Income (8230)` | One-off income that is not a sale, like a grant or a rebate |
| `Interest Income (8090)` | Interest the bank pays on a business account |

## Cost Of Sales

What it costs to make or buy what you sell. These count toward spend in the recap.

| Category | Use For |
|---|---|
| `Cost of Goods Sold (8450)` | Goods bought to resell, when no line below fits better |
| `Ingredients (8320)` | Food and raw materials that go into what you sell |
| `Packaging & Supplies (8320)` | Boxes, bags, labels and supplies that leave with the product |
| `Freight & Shipping (8457)` | Shipping and duty on goods coming in, and shipping orders out |

## Expenses

The cost of running the business. These count toward spend in the recap.

| Category | Use For |
|---|---|
| `Advertising & Marketing (8520)` | Ads on Meta, Google and others, printing, sponsorships |
| `Bank Fees & Charges (8715)` | Monthly bank fees, card annual fees, Stripe, Square, Shopify and PayPal fees |
| `Dues & Subscriptions (8760)` | Memberships, professional dues, licences, business registrations. Not software |
| `Insurance (8690)` | Business insurance premiums |
| `Interest Expense (8710)` | Interest on a business loan, line of credit or card |
| `Meals & Entertainment (8523)` | Restaurants and client meals. Only part is deductible, so keep them here |
| `Office Supplies (8811)` | Stationery, printer ink, small office items, a Costco run for the office |
| `Professional Fees (8860)` | Accountant, lawyer, bookkeeper and consultant fees |
| `Rent (8910)` | Rent for an office, studio, shop or storage |
| `Repairs & Maintenance (8960)` | Fixing equipment or the space, cleaning services |
| `Software (9150)` | Software subscriptions and apps, like Adobe, Google Workspace, Microsoft 365, Canva and Shopify's plan |
| `Telephone & Internet (9225)` | Phone plans and internet |
| `Travel (9200)` | Flights, hotels, trains, taxis and rideshare for business |
| `Utilities (9220)` | Hydro, gas, water for the business space |
| `Vehicle Expenses (9281)` | Gas, parking, car washes and repairs for a business vehicle |
| `Wages & Salaries (9060)` | Net pay sent to employees |
| `Miscellaneous Expense (9270)` | Only what fits nowhere else. Keep it small and say why in the memo |

## Income Tax

For corporations only. It does not count toward spend in the recap.

| Category | Use For |
|---|---|
| `Corporate Income Tax Expense (9990)` | The corporation's income tax for the year. Your accountant books it at year end. A tax payment on a statement goes to `Income Taxes Payable (2680)`, not here |

## Balance Sheet

Money that moves the business's assets, debts or owner's money, not its profit. Use these with type `expense` (money out) or `income` (money in). Solarium books them to the balance sheet, never to profit and loss. They do not count toward spend or income in the recap. They are listed apart.

| Category | Use For |
|---|---|
| `Equipment (1740)` | A large purchase that lasts years, like a computer, camera or machine. Your accountant decides what to depreciate |
| `Furniture & Fixtures (1787)` | Desks, chairs, shelving, fixtures |
| `Vehicles (1742)` | Buying a business vehicle |
| `HST Payable (2680)` | Paying GST/HST to the CRA, or a GST/HST refund from the CRA. Used for GST-only provinces too |
| `Income Taxes Payable (2680)` | A corporation's income tax instalments and payments to the CRA, and an income tax refund. Corporations only |
| `Payroll Liabilities (2627)` | Paying payroll source deductions to the CRA |
| `Loan Payable (2700)` | Loan money received, and loan payments. Note any interest in the memo so your accountant can split it |
| `Owner's Equity (3500)` | The owner putting their own money into the business |
| `Owner's Draw` | The owner taking money out, or a personal purchase on a business account. It has no GIFI code until your business type is set, so it has no code here |

## Not On This List

The rest of Solarium's starter chart never goes in the `category` column:

- **Cash, Chequing Account, Savings Account, Petty Cash and Credit Card** are the accounts lines come from. They go in the `account` column.
- **Accounts Receivable, Accounts Payable, Inventory, Prepaid Expenses, GST/HST Receivable, Accumulated Depreciation, Depreciation Expense and Retained Earnings** are filled in by Solarium or by your accountant's year-end entries, not by statement lines.

## Picking Between Close Ones

- A Costco run is usually `Office Supplies (8811)`. If it was stock to resell, use `Cost of Goods Sold (8450)`. If it was food for the team, use `Meals & Entertainment (8523)`.
- Processor fees (Stripe, Square, Shopify Payments, PayPal) go to `Bank Fees & Charges (8715)`. The full sale goes to income.
- Software subscriptions go to `Software (9150)`. Memberships and licences that are not software go to `Dues & Subscriptions (8760)`.
- Uber and Lyft rides go to `Travel (9200)`. Uber Eats goes to `Meals & Entertainment (8523)`.
- Money the owner takes out, or a personal charge on a business card, goes to `Owner's Draw`. Money the owner puts in goes to `Owner's Equity (3500)`. Never drop them. The account balance needs them.
- Loan money in is `income` on `Loan Payable (2700)`, and a loan payment is `expense` on the same category. The rows stay `expense` and `income`. The balance sheet category keeps them out of profit and loss.
- A GST/HST payment to the CRA goes to `HST Payable (2680)`, never to an expense.
- A corporation's income tax instalment or payment goes to `Income Taxes Payable (2680)`, never to an expense. A sole proprietor's income tax is personal, so it goes to `Owner's Draw`.
- When nothing fits, ask the owner before using `Miscellaneous Expense (9270)`.

Sources: GIFI codes from CRA RC4088, General Index of Financial Information, https://www.canada.ca/en/revenue-agency/services/forms-publications/publications/rc4088/general-index-financial-information-gifi.html. Names and codes from Solarium's Canadian starter chart of accounts.
