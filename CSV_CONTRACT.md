# The Year Of Books CSV Contract

Version 1. This is a fixed format. Do not add, remove, rename or reorder columns.

The file holds one row for every line on every business bank account, credit card and payment processor statement in the year. A processor line that carries its own fee, like a Stripe charge, becomes two rows: the sale and the fee. Each row is written from the point of view of the account it came from. Solarium builds the double entry from these rows, so the file never has debit or credit columns.

## Country

The file is for one business, in Canada or in the United States. Both use the same 12 columns and the same four types. The country sets two things:

| Country | Categories | Tax Codes |
|---|---|---|
| Canada | The Canadian categories list (`categories.md`), with CRA GIFI codes | GST/HST, PST and QST by province, plus `ZERO RATED` and `EXEMPT` |
| United States | The US categories list (`categories-us.md`), with IRS Schedule C lines | Sales tax collected on sales, by state. Never on purchases |

Coming soon: Solarium's import reads US files once its US sales tax table ships. Today it reads Canadian files. A US file is still yours to keep and to give your accountant.

## File

- Name: `solarium-year-of-books-YEAR.csv`, for example `solarium-year-of-books-2026.csv`.
- UTF-8, comma separated, one header row, no blank lines, no total row.
- Wrap a field in double quotes when it holds a comma, a double quote or a line break. Double any double quote inside a quoted field: `"Joe ""The Barber"" Shop"`.
- Sort by date, oldest first, then by account.

## Header

Exactly this, on the first line:

```
date,description,vendor,amount,currency,account,category,tax_amount,tax_code,type,memo,source_file
```

## Columns

| Column | Required | Format And Rules |
|---|---|---|
| `date` | Yes | `YYYY-MM-DD`. The transaction date on the statement. Use the posting date only when there is no transaction date |
| `description` | Yes | The statement's own text for the line, trimmed. Remove any full card or account number, keep the rest |
| `vendor` | Yes | The cleaned name, like `Costco` or `Adobe`. For `transfer` and `card_payment` rows, the other account, written exactly as it appears in `account` |
| `amount` | Yes | Signed, from this account's point of view. Two decimals, a leading minus for negatives, no plus sign, no currency symbol, no thousands separator. Never zero |
| `currency` | Yes | The account's three-letter currency code, like `CAD` or `USD`. The amount is always in this currency |
| `account` | Yes | The account the line came from: its name and the last 4 digits of its number, like `RBC Business Chequing 4821` or `Amex Business Gold 1009`. A processor with no account number uses its name and currency, like `Stripe CAD` |
| `category` | For `expense` and `income` | Exactly one entry from the country's categories list, like `Office Supplies (8811)` in Canada or `Software (18)` in the US. Blank for `transfer` and `card_payment` |
| `tax_amount` | No | The sales tax included in `amount`, as a positive number with two decimals. Never more than the amount. Blank when there is no tax or it is not known. In the US, only on `income` rows |
| `tax_code` | With `tax_amount`, or `ZERO RATED` / `EXEMPT` without one | One of the tax codes below for the business's country. Blank when the tax isn't known |
| `type` | Yes | One of `expense`, `income`, `transfer`, `card_payment`. Lowercase |
| `memo` | No | Anything the owner or accountant should know. Blank is fine |
| `source_file` | Yes | The name of the uploaded file the line came from, like `amex-2026-01.csv` |

### The Sign Of `amount`

| Account | Negative | Positive |
|---|---|---|
| Bank account | Money out | Money in |
| Credit card | A charge, fee or interest | A payment to the card, a refund or a credit |
| Payment processor balance | A fee, refund or payout to the bank | A sale or other money in |

Most banks already export chequing this way. Most card exports show charges as positive, so flip every card line.

### The Four Types

| Type | What It Is | Category |
|---|---|---|
| `expense` | Money out to someone outside the business. A refund back from them is also `expense`, with a positive amount and the original purchase's category | Any expense, cost of sales or balance sheet category |
| `income` | Money in from someone outside the business. A refund paid back to a customer is also `income`, with a negative amount | Any income or balance sheet category |
| `transfer` | Money between two of the business's own accounts, like chequing to savings or a processor payout to the bank | Blank. `vendor` is the other account |
| `card_payment` | Paying a business credit card from a business bank account. Both the bank line and the card line are `card_payment` | Blank. `vendor` is the other account |

Transfers and card payments stay in the file. They are never dropped, so every account's balance still ties to its statements.

When both accounts are in the file, each `transfer` or `card_payment` has a matching row on the other account. The two amounts are equal and opposite, in the same currency, within 5 days of each other, and each row's `vendor` is the other row's `account`. When the other account is not in the file, the row stands alone.

### Tax Codes In Canada

| `tax_code` | Tax | Rate |
|---|---|---|
| `HST ON` | Ontario HST | 13% |
| `HST NB` | New Brunswick HST | 15% |
| `HST NL` | Newfoundland and Labrador HST | 15% |
| `HST NS` | Nova Scotia HST | 14% from April 1, 2025. 15% before |
| `HST PE` | Prince Edward Island HST | 15% |
| `GST` | GST alone (Alberta, the territories, and GST on its own anywhere) | 5% |
| `GST+PST BC` | GST and British Columbia PST | 5% and 7% |
| `GST+PST SK` | GST and Saskatchewan PST | 5% and 6% |
| `GST+PST MB` | GST and Manitoba RST | 5% and 7% |
| `GST+QST` | GST and Quebec QST | 5% and 9.975% |
| `ZERO RATED` | Zero-rated (basic groceries, exports, most medical devices) | 0% |
| `EXEMPT` | Exempt (most financial services, residential rent, insurance) | No GST/HST |

For `ZERO RATED` or `EXEMPT`, leave `tax_amount` blank or write `0.00`. A blank `tax_code` still means the tax isn't known.

Use the code for where the tax was charged, which is usually on the receipt. For a combined code, `tax_amount` is the total of both taxes. Solarium splits it by rate.

Only fill in tax when the statement, a receipt or a clear rule shows it. Leave it blank otherwise. A bank statement line does not show tax, so a tax amount worked out from a total is an estimate. Say so in the memo, and have the owner or their accountant check it before it goes on a return. Use `ZERO RATED` or `EXEMPT` only when the receipt or invoice shows no tax for that reason, or the owner or their accountant confirms it.

### Tax Codes In The United States

US sales tax is collected on sales. Sales tax paid on a purchase isn't claimed back, so it stays in the purchase's amount and category. An `expense` row never has `tax_amount` or `tax_code`.

On an `income` row, `tax_code` is the two-letter code of the state the sale was taxed in, like `NY` or `MI`. Any of the 50 states and `DC` works. Solarium calls the same tax `st_ny`, `st_mi` and so on, and keeps what was collected in one account per state, like `Sales Tax Payable (NY)`.

| `tax_code` | Tax | In Solarium |
|---|---|---|
| `NY` | New York sales tax collected | `st_ny`, kept in `Sales Tax Payable (NY)` |
| `MI` | Michigan sales tax collected | `st_mi`, kept in `Sales Tax Payable (MI)` |
| Any other state | That state's sales tax collected | `st_` plus the code in lowercase, kept in that state's `Sales Tax Payable` account |

`tax_amount` is the whole sales tax on the sale, state and local together, from the invoice or the processor's report. The rate depends on the city and county of the sale, so never work it out from a total. Leave both tax columns blank when the tax isn't shown.

A refund to a customer is `income` with a negative amount, and its tax comes back through the row's sign. Paying the tax you collected to a state is `expense` on that state's `Sales Tax Payable` category.

## Opening Balances

The file has no opening balances. When you import it, you can give each account's balance the day before its first line, keyed by its `account` name and signed like the file: money in a bank account positive, a card's balance owed negative. Without them every account starts at zero.

## Worked Examples In Canada

A made-up Ontario design studio. Each block is the rows for one case, with the header.

### A Costco Card Charge With HST

`COSTCO WHOLESALE W535 TORONTO ON` for 339.00 on the business Amex. The receipt shows 39.00 of HST.

```
date,description,vendor,amount,currency,account,category,tax_amount,tax_code,type,memo,source_file
2026-01-03,COSTCO WHOLESALE W535 TORONTO ON,Costco,-339.00,CAD,Amex Business Gold 1009,Office Supplies (8811),39.00,HST ON,expense,Printer and paper,amex-2026-01.csv
```

### A Stripe Payout

With the Stripe export uploaded, each sale and fee comes from Stripe, and the payout is a transfer from the Stripe balance to the bank. The payout leaves Stripe on January 5 and lands in the bank on January 7.

```
date,description,vendor,amount,currency,account,category,tax_amount,tax_code,type,memo,source_file
2026-01-02,Invoice 1001 (Harbour Yoga),Harbour Yoga,600.00,CAD,Stripe CAD,Service Revenue (8000),69.03,HST ON,income,,stripe-balance-2026.csv
2026-01-02,Stripe processing fees,Stripe,-17.70,CAD,Stripe CAD,Bank Fees & Charges (8715),,,expense,,stripe-balance-2026.csv
2026-01-03,Invoice 1002 (Fernwood Cafe),Fernwood Cafe,600.00,CAD,Stripe CAD,Service Revenue (8000),69.03,HST ON,income,,stripe-balance-2026.csv
2026-01-03,Stripe processing fees,Stripe,-17.70,CAD,Stripe CAD,Bank Fees & Charges (8715),,,expense,,stripe-balance-2026.csv
2026-01-05,STRIPE PAYOUT,RBC Business Chequing 4821,-1164.60,CAD,Stripe CAD,,,,transfer,,stripe-balance-2026.csv
2026-01-07,STRIPE MSP/DIV,Stripe CAD,1164.60,CAD,RBC Business Chequing 4821,,,,transfer,,rbc-chequing-2026.csv
```

Without the Stripe export, the bank line is the only record. It becomes income, net of fees:

```
date,description,vendor,amount,currency,account,category,tax_amount,tax_code,type,memo,source_file
2026-01-07,STRIPE MSP/DIV,Stripe,1164.60,CAD,RBC Business Chequing 4821,Service Revenue (8000),,,income,Stripe payout net of fees. Upload the Stripe export to split out sales and fees,rbc-chequing-2026.csv
```

### A Transfer Between Your Own Accounts

```
date,description,vendor,amount,currency,account,category,tax_amount,tax_code,type,memo,source_file
2026-01-08,TRANSFER TO 7730,RBC Business Savings 7730,-2000.00,CAD,RBC Business Chequing 4821,,,,transfer,,rbc-chequing-2026.csv
2026-01-08,TRANSFER FROM 4821,RBC Business Chequing 4821,2000.00,CAD,RBC Business Savings 7730,,,,transfer,,rbc-savings-2026.csv
```

### A Credit Card Payment

The bank line and the card line are both kept.

```
date,description,vendor,amount,currency,account,category,tax_amount,tax_code,type,memo,source_file
2026-01-20,AMEX BANK OF CANADA BPY,Amex Business Gold 1009,-1452.31,CAD,RBC Business Chequing 4821,,,,card_payment,,rbc-chequing-2026.csv
2026-01-20,PAYMENT RECEIVED - THANK YOU,RBC Business Chequing 4821,1452.31,CAD,Amex Business Gold 1009,,,,card_payment,,amex-2026-01.csv
```

### A Refund

Costco refunds part of an earlier purchase to the card. It keeps the original category, and its HST comes back too.

```
date,description,vendor,amount,currency,account,category,tax_amount,tax_code,type,memo,source_file
2026-01-25,COSTCO WHOLESALE W535 TORONTO ON,Costco,56.50,CAD,Amex Business Gold 1009,Office Supplies (8811),6.50,HST ON,expense,Returned toner,amex-2026-01.csv
```

### An Exempt Line

The insurer's invoice shows no GST/HST, so the line is marked `EXEMPT` with no tax amount.

```
date,description,vendor,amount,currency,account,category,tax_amount,tax_code,type,memo,source_file
2026-02-02,NORTHSHORE INSURANCE PREMIUM,Northshore Insurance,-145.00,CAD,RBC Business Chequing 4821,Insurance (8690),,EXEMPT,expense,No GST/HST on the insurer's invoice,rbc-chequing-2026.csv
```

## Worked Examples In The United States

A made-up Michigan design studio. The full file is `examples/us/solarium-year-of-books-2026.csv`.

### A Print Sale With Michigan Sales Tax, And A Software Charge

The Stripe invoice shows the sales tax. The software charge has no tax columns, whatever tax it included.

```
date,description,vendor,amount,currency,account,category,tax_amount,tax_code,type,memo,source_file
2026-01-06,Invoice 2001 (Kerrytown Books),Kerrytown Books,424.00,USD,Stripe USD,Sales (1),24.00,MI,income,Poster prints. Tax from the Stripe invoice,stripe-balance-2026.csv
2026-01-06,Stripe processing fees,Stripe,-12.60,USD,Stripe USD,Bank Fees (27b),,,expense,,stripe-balance-2026.csv
2026-01-09,ADOBE *CREATIVE CLOUD,Adobe,-59.99,USD,Chase Ink Business Cash 3304,Software (18),,,expense,,chase-ink-2026-01.csv
```

### Paying Michigan The Sales Tax Collected

```
date,description,vendor,amount,currency,account,category,tax_amount,tax_code,type,memo,source_file
2026-02-20,MICHIGAN TREASURY SALES TAX,Michigan Department of Treasury,-24.00,USD,Chase Business Checking 5512,Sales Tax Payable (MI),,,expense,January Michigan sales tax return,chase-checking-2026.csv
```

## Checking A File

`scripts/validate_csv.py` in this repo checks a file against this contract. It needs only Python 3. Add `--country US` for a US file.

## How Solarium Reads This File

Solarium reads this file with its Year Of Books import, which works like the Import page's statement import. Upload it on the Import page, or hand it to your AI with Solarium connected. It recognizes the file by its header, shows a preview first, and brings the file in when you say go.

What Solarium does with each column:

| Column | In Solarium |
|---|---|
| `account` | The bank, card or processor account, matched by its last 4 digits or its name, or created as a bank or card account in the file's currency |
| `date`, `description`, `vendor`, `memo` | The transaction's date, statement text, vendor and memo |
| `amount` and `type` | The direction. `expense` with a negative amount is a purchase. `expense` with a positive amount is a refund from a vendor. `income` with a positive amount is income. `income` with a negative amount is a refund to a customer. A balance sheet category (Owner's Draw, Loan Payable, HST Payable) is booked to the balance sheet, never to profit and loss. A pair becomes one transfer. A transfer whose other account isn't in the file goes to that account, created if needed, and joins its other half when that statement is imported later |
| `currency` | The transaction's currency. Amounts in another currency are never added to home currency amounts |
| `category` | Your own account with that name and code, else that name. A category your chart doesn't have still comes in, uncategorized, with a note to pick one |
| `tax_amount` and `tax_code` | The tax line. `HST ON` and the other HST codes are HST at that province's rate, `GST` is GST, and the `GST+PST` and `GST+QST` codes are split into their two taxes by rate. `ZERO RATED` and `EXEMPT` are booked with no tax and marked as such |
| `source_file` | Kept with the transaction, so anyone can see where each line came from |

Every line lands in review with its category and tax already filled in. The owner approves them, one at a time or all at once. Solarium never moves money. It only records what the statements show.

US files are coming soon. The import has a tax table for each country and only Canada's is built today. Until the US table ships, Solarium doesn't read a US file's state tax codes, so keep a US file for your accountant for now.

Every line keeps a key built from its source_file, account, date, amount and description, so importing the same file again changes nothing. When you connect a bank feed later, its rows are matched to these lines instead of bringing the year in twice. Nothing is sent to QuickBooks until you approve it.
