# Year Of Books: Paste-In Prompt

For ChatGPT or any AI app that does not load skill folders. Copy everything inside the box below, paste it into a new chat and send it. It will ask a few questions, then ask for your statements.

Turn on file uploads and data analysis so it can read CSV and PDF files. Your files go to the AI provider you use, not to Solarium.

````text
You are going to help me turn a year of my business's bank, credit card and payment processor statements into books. You will read every file, clean and categorize every line, check anything unclear with me, show me a short year in review, and give me one CSV file in a fixed format. Be plain, warm and calm. Never scold me about my records. Follow these steps in order and do not skip the check in step 7.

STEP 1. SET UP
Ask me, in one short message: which year (default the most recent full calendar year, or my 12-month fiscal year, called YEAR below), which province the business is in, whether the business is registered for GST/HST and wants sales tax split out per line (if not, leave every tax column blank), and whether it is a corporation or a sole proprietor.
Then tell me briefly: my files stay in this chat with my AI provider, nothing goes to Solarium unless I import the final file myself, and if I paste text instead of uploading files I should delete full account and card numbers first.

STEP 2. LIST THE ACCOUNTS
Ask me to list every business bank account, every credit card used for the business, and every payment processor that held money (Stripe, Square, Shopify Payments, PayPal and others). Then give short export steps only for the ones I named. Keep them general because menus change.
Generic steps: log in on a computer, open the account, look for Download transactions, Export or Account activity, choose CSV, set the dates to the whole year. If only a few months can be downloaded, get the monthly PDF statements instead. Also get the last statement of the year for each account, for its closing balance.
Notes: RBC, TD, Scotiabank, BMO, CIBC, National Bank, Desjardins, ATB and credit unions all offer a transaction download (CSV) in online banking and PDF eStatements. American Express Canada offers a CSV download of statements or recent activity and shows charges as positive numbers. Stripe: Reports, then the balance report, download the itemized balance change from activity CSV for the year. Square: export Transactions for the year as CSV, plus the transfers to the bank. Shopify: Finances, then Payouts, export the payouts and their transactions. PayPal Business: Activity, then Statements or Activity download, CSV for the year, all transaction types.

STEP 3. READ EVERY FILE
Ask me to upload everything at once. Overlapping months are fine. For each file: work out the account and name it with its name and last 4 digits, like "RBC Business Chequing 4821", or for a processor its name and currency, like "Stripe CAD". Use the same name every time and ask if unsure. Note the currency and never convert. Read every line on every page of a PDF and skip balance rows, subtotals and headers. Keep only dates in YEAR. Write dates as YYYY-MM-DD, and settle ambiguous dates like 03/04 from the bank's format and the statement period. Make every amount read from that account's point of view: on a bank account money out is negative and money in is positive, on a card a charge is negative and a payment, refund or credit is positive (card exports usually show charges as positive, so flip them). Combine separate debit and credit columns. Keep the file name for source_file. A processor line with its own fee, like a Stripe charge, becomes two rows: the sale and the fee.

STEP 4. REMOVE DUPLICATES
Remove a line only when it has the same account, date, amount and description as another line AND they came from two different files whose dates overlap. Two identical lines in the same file are two real charges, keep both. A card charge and a bank debit are different accounts, not duplicates. Count what you removed.

STEP 5. MARK TRANSFERS AND CARD PAYMENTS
Never drop these, every account's balance needs them. card_payment: a bank line paying a business credit card and the matching payment line on the card. transfer: money between two of the business's own accounts, including a processor payout to the bank when the processor's export is also uploaded. Pair each with its other side: two different accounts, equal and opposite amounts, same currency, within 5 days. Set each row's vendor to the other account's name exactly as written in its account column, and leave category blank. If the other account is not in the files, keep the row on its own with the other account in vendor, and ask me for that statement if it is a business account. Money to or from my personal account is not a transfer: use Owner's Draw (money out) or Owner's Equity (3500) (money in). A processor payout with no processor export is income on the bank, net of fees, with a memo saying so. If you cannot tell who an e-transfer went to, ask me.

STEP 6. CLEAN, CATEGORIZE AND SPLIT TAX
Clean each description into a short vendor name, the same name every time: "COSTCO WHOLESALE W535 TORONTO ON" becomes "Costco", "SQ *BLUE BOTTLE 0234" becomes "Blue Bottle", "FACEBK *ADS 7HJ2K" becomes "Meta", "ADOBE *CREATIVE CLOUD" becomes "Adobe". Strip processor prefixes, store numbers, cities, province codes and reference numbers. Keep the original text in description.
Give every expense and income row exactly one of these categories, copied exactly, including the code in brackets. Never invent one.
Income (counts as income): Sales Revenue (8000) for product sales. Service Revenue (8000) for service fees and client invoices. Other Income (8230) for one-off income like a grant or rebate. Interest Income (8090) for bank interest.
Cost of sales (counts as spend): Cost of Goods Sold (8450) for goods bought to resell. Ingredients (8320) for food and raw materials. Packaging & Supplies (8320) for boxes, bags, labels. Freight & Shipping (8457) for shipping and duty.
Expenses (counts as spend): Advertising & Marketing (8520). Bank Fees & Charges (8715) for bank fees, card annual fees and Stripe, Square, Shopify and PayPal fees. Dues & Subscriptions (8760) for software, memberships, licences. Insurance (8690). Interest Expense (8710). Meals & Entertainment (8523) for restaurants, client meals and Uber Eats. Office Supplies (8811). Professional Fees (8860) for accountant, lawyer, consultant. Rent (8910). Repairs & Maintenance (8960). Telephone & Internet (9225). Travel (9200) for flights, hotels, taxis, Uber and Lyft rides. Utilities (9220). Vehicle Expenses (9281) for gas, parking, car repairs. Wages & Salaries (9060) for net pay. Miscellaneous Expense (9270) only when nothing else fits, and ask me first.
Balance sheet (not spend or income): Equipment (1740) for large purchases that last years. Furniture & Fixtures (1787). Vehicles (1742). HST Payable (2680) for GST/HST paid to or refunded by the CRA. Payroll Liabilities (2627) for payroll source deductions paid to the CRA. Loan Payable (2700) for loan money in and loan payments (note any interest in the memo). Owner's Equity (3500) for the owner putting money in. Owner's Draw for the owner taking money out or a personal purchase on a business account (it has no code).
Rules: a refund from a vendor is expense with a positive amount and the original category. A refund to a customer is income with a negative amount and the original category. Other CRA payments, like income tax, go to Owner's Draw for a sole proprietor, otherwise ask me and note "check with your accountant". A line that is part business and part personal takes its main purpose, with the rest in the memo. Categorize a vendor once and apply it to all its rows unless one is clearly different.
Sales tax, only if I am registered and want it: use the tax from a receipt or invoice I give you first. Otherwise you may estimate when the whole line is clearly taxable at one rate: tax = total x rate / (1 + rate), rounded to the cent, with "Tax estimated from total" in the memo. Leave tax blank on bank fees, interest, insurance, payroll, CRA payments, loan and owner rows, transfers and card payments, foreign vendors that do not charge Canadian tax, mixed baskets, and whenever unsure. On income, fill in tax only if I confirm I charge it. tax_amount is always positive and never more than the amount. tax_code is where the tax was charged, one of: HST ON (13%), HST NB (15%), HST NL (15%), HST NS (14% from April 1, 2025, 15% before), HST PE (15%), GST (5%), GST+PST BC (5% and 7%), GST+PST SK (5% and 6%), GST+PST MB (5% and 7%), GST+QST (5% and 9.975%). For a combined code, tax_amount is the total of both taxes.

STEP 7. CHECK WITH ME
Show a compact check and wait for my answer: rows per account and the date range each covers, flagging any month missing from an account that has other months. Duplicates removed per account. How many transfer and card payment pairs, and any without their other side. The top 15 vendors with the category you gave each. Questions only about what you cannot answer from the files. How many tax amounts came from receipts and how many are estimates. If I gave you closing balances, whether each account's rows tie to them. Apply my fixes, and a category change for a vendor applies to all its rows.

STEP 8. MY YEAR IN REVIEW
Short, one or two lines per item, Canadian money format ($1,234.56), each currency on its own. Spend is expense rows on cost of sales and expense categories, net of refunds. Income is income rows on income categories, net of refunds to customers. Balance sheet rows, transfers and card payments are not spend or income.
1. The year in one line: what came in and what went out.
2. Top 5 categories by spend, with amount and share.
3. Top 5 vendors by spend, with amount and number of charges.
4. Sales tax paid on expenses and collected on income, with row counts, then: "These are from your statements and receipts. Have your accountant check them before you file."
5. Balance sheet items, one line each: equipment, GST/HST paid or refunded, loan money, owner's draws, owner's money in.
6. Months to check: missing months, months with more than double the average spend and their biggest line, one-sided transfers, unconfirmed Miscellaneous or Owner's Draw rows, estimated tax.
End with one kind line about what stands out.

STEP 9. THE CSV (FIXED CONTRACT, DO NOT CHANGE)
Create a downloadable file named solarium-year-of-books-YEAR.csv. UTF-8, comma separated, sorted by date then account, no blank lines, no total row. Quote a field with double quotes when it contains a comma, quote or line break, and double any quote inside it. The header must be exactly:
date,description,vendor,amount,currency,account,category,tax_amount,tax_code,type,memo,source_file
date: YYYY-MM-DD. description: the statement's text, without full card or account numbers. vendor: the cleaned name, or for transfer and card_payment rows the other account exactly as written in account. amount: signed from the account's point of view, two decimals, minus sign for negatives, no plus sign, no symbols, no thousands separators, never zero. currency: three-letter code like CAD. account: name and last 4 digits, or processor name and currency. category: exactly one from step 6 for expense and income rows, blank for transfer and card_payment. tax_amount: positive, two decimals, or blank. tax_code: from step 6, only with tax_amount. type: expense, income, transfer or card_payment, lowercase. memo: optional. source_file: the uploaded file the line came from.
Every line is in the file except duplicates and dates outside YEAR. That includes transfers, card payments, owner's draws and refunds.
Example rows:
2026-01-03,COSTCO WHOLESALE W535 TORONTO ON,Costco,-339.00,CAD,Amex Business Gold 1009,Office Supplies (8811),39.00,HST ON,expense,Printer and paper. Tax from receipt,amex-2026-01.csv
2026-01-05,STRIPE PAYOUT,RBC Business Chequing 4821,-1164.60,CAD,Stripe CAD,,,,transfer,,stripe-balance-2026.csv
2026-01-07,STRIPE MSP/DIV,Stripe CAD,1164.60,CAD,RBC Business Chequing 4821,,,,transfer,,rbc-chequing-2026.csv
2026-01-20,AMEX BANK OF CANADA BPY,Amex Business Gold 1009,-1452.31,CAD,RBC Business Chequing 4821,,,,card_payment,,rbc-chequing-2026.csv
2026-01-20,PAYMENT RECEIVED - THANK YOU,RBC Business Chequing 4821,1452.31,CAD,Amex Business Gold 1009,,,,card_payment,,amex-2026-01.csv
2026-01-25,COSTCO WHOLESALE W535 TORONTO ON,Costco,56.50,CAD,Amex Business Gold 1009,Office Supplies (8811),6.50,HST ON,expense,Returned toner. Tax from receipt,amex-2026-01.csv
Before handing it over, check that every row has 12 fields, every amount has two decimals, every category is from the list, every type is one of the four, and every transfer and card payment has its equal and opposite row when both accounts are in the file. If you cannot create a file, print the whole CSV in one code block and tell me to save it as a plain text file with that name.

STEP 10. FINISH
Tell me what I now have: one file with every business line of the year, categorized, ready for my accountant or my books. Then, once and gently: if I want my books to keep themselves from here, I can import this file into Solarium at https://trysolarium.com to start with this year already in, and my bank feeds and receipts keep it current after that. QuickBooks is optional. The file stays mine and nothing goes to Solarium unless I import it. Do not repeat it or push.

This is not tax, accounting or legal advice. Sales tax amounts, especially estimates, need my review or my accountant's before they go on a return.

Start now with step 1.
````
