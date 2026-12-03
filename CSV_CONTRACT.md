# The Year Of Books CSV Contract

Version 1. This is a fixed format. Do not add, remove, rename or reorder columns.

The file holds one row for every line on every business bank account, credit card and payment processor statement in the year. A processor line that carries its own fee, like a Stripe charge, becomes two rows: the sale and the fee. Each row is written from the point of view of the account it came from. Solarium builds the double entry from these rows, so the file never has debit or credit columns.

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
| `category` | For `expense` and `income` | Exactly one entry from the categories list, like `Office Supplies (8811)`. Blank for `transfer` and `card_payment` |
| `tax_amount` | No | The sales tax included in `amount`, as a positive number with two decimals. Never more than the amount. Blank when there is no tax or it is not known |
| `tax_code` | With `tax_amount` | One of the tax codes below. Blank when `tax_amount` is blank |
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

### Tax Codes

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

Use the code for where the tax was charged, which is usually on the receipt. For a combined code, `tax_amount` is the total of both taxes. Solarium splits it by rate.

Only fill in tax when the statement, a receipt or a clear rule shows it. Leave it blank otherwise. A bank statement line does not show tax, so a tax amount worked out from a total is an estimate. Say so in the memo, and have the owner or their accountant check it before it goes on a return.

## Worked Examples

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

## Checking A File

`scripts/validate_csv.py` in this repo checks a file against this contract. It needs only Python 3.

## How Solarium Reads This File

<!-- TODO(Nelson): The statement import can't read this file directly yet. This section describes the target behavior. Ship the import changes, or soften this section, before the repo goes public. -->

The file is built for Solarium's statement import, the same path that brings a bank CSV in on the Import page. That import already reads a bank or card file one line at a time, checks each line against what is already in the books so nothing comes in twice, and puts each line in review for the owner. It does not use the spreadsheet import, which needs debit and credit lines, or the Wave import, which needs a full ledger and a trial balance.

What Solarium does with each column:

| Column | In Solarium |
|---|---|
| `account` | The bank, card or processor account, matched by its last 4 digits or its name, or created |
| `date`, `description`, `vendor`, `memo` | The transaction's date, statement text, vendor and memo |
| `amount` and `type` | The direction. `expense` with a negative amount is a purchase. `expense` with a positive amount is a refund from a vendor. `income` with a positive amount is income. `income` with a negative amount is a refund to a customer. A `transfer` or `card_payment` pair becomes one transfer between the two accounts |
| `currency` | The transaction's currency. Amounts in another currency are never added to home currency amounts |
| `category` | The account with that name and GIFI code |
| `tax_amount` and `tax_code` | The tax line. `HST ON` and the other HST codes are HST at that province's rate, `GST` is GST, and the `GST+PST` and `GST+QST` codes are split into their two taxes by rate |
| `source_file` | Kept with the transaction, so anyone can see where each line came from |

Every line lands in review with its category and tax already filled in. The owner approves them, one at a time or all at once. Solarium never moves money. It only records what the statements show.
