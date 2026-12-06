# Year In Review Format

Show this in the chat after the owner confirms the check, and before you hand over the CSV. Keep it short. One or two lines per item. Plain, warm and specific. No lecture.

Format money as `$1,234.56`, in the home currency. When the file has more than one currency, give each currency its own totals. Never add CAD and USD together.

## What Counts

- **Spend** is every `expense` row whose category is in Cost Of Sales or Expenses, with refunds (positive amounts) taken off. Use the amount including tax.
- **Income** is every `income` row whose category is in Income, with refunds to customers (negative amounts) taken off. In the US that includes `Returns and Refunds (2)`.
- **Income tax** (`Corporate Income Tax Expense (9990)` in Canada, `Federal Income Tax` in the US) is not spend. Mention it with the balance sheet items if it appears.
- **Balance sheet rows** (Equipment, HST Payable, Sales Tax Payable, Income Taxes Payable, Loan Payable, owner's draws and the rest) are not spend and not income. List them apart in one line.
- **Transfers and card payments** never count. They only move money between the business's own accounts.

## The Recap

1. **The year in one line.** "In 2026 the business brought in $X and spent $Y." Add the difference only if both totals are complete.
2. **Top 5 categories by spend.** Amount and share of total spend.
3. **Top 5 vendors by spend.** Amount and number of charges.
4. **Sales tax.** Tax paid on expenses (net of refunds) and tax collected on income, from the `tax_amount` column, each with its row count. In the US there is only tax collected, by state. Tax paid on purchases is in their cost. Then one line: "These are from your statements and receipts. Have your accountant check them before you file."
5. **Balance sheet items.** One line each for any of: equipment bought, GST/HST paid to or refunded by the CRA, sales tax paid to a state, income tax paid, loan money in and out, owner's draws, owner's money put in.
6. **Months to check.** A short list, only of what is real:
   - A month with no lines from an account that has lines in other months. Ask for that statement.
   - A month whose spend is more than double the monthly average. Name the biggest line in it.
   - Transfers or card payments whose other side is missing from the file. Name the other account.
   - Rows on `Miscellaneous Expense (9270)` or an owner's draw the owner has not confirmed.
   - Rows where the tax amount is an estimate.

End with one friendly line about what stands out, like the vendor they spent the most with or their busiest month. Never shame a number.

## Example

> **Your 2026 In Books**
>
> The business brought in **$84,210.00** and spent **$51,388.45**.
>
> **Top categories:** Rent $27,120.00 (53%), Advertising & Marketing $6,402.18 (12%), Software $4,188.40 (8%), Meals & Entertainment $2,906.75 (6%), Office Supplies $2,411.02 (5%).
>
> **Top vendors:** Maple Properties $27,120.00 (12 payments), Meta $5,940.00 (24 charges), Adobe $1,356.00 (12), Costco $1,288.10 (9), Rogers $1,152.60 (12).
>
> **Sales tax:** $5,412.20 paid on expenses across 188 lines. $9,687.66 collected on income across 41 lines. These are from your statements and receipts. Have your accountant check them before you file.
>
> **Balance sheet:** a $2,486.00 laptop (Equipment). $3,900.00 paid to the CRA for GST/HST. $6,000.00 in owner's draws.
>
> **Months to check:**
> - No savings account lines in August. Can you upload that statement?
> - November spend was $9,880.12, more than double your average. Most of it is the laptop and a Meta campaign.
> - Two Amex payments from chequing have no card side. Was the July Amex statement left out?
>
> Costco was your most visited vendor. Nine trips, and every one is now on the books.
