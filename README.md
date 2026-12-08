# Year Of Books

A free, open source AI skill from **[Solarium](https://trysolarium.com/?utm_source=github&utm_medium=readme&utm_campaign=year_of_books)** that turns a year of business statements into books.

Give your AI every business bank account, credit card and payment processor statement for the year. It reads them, cleans them up, and hands back:

- **One clean CSV** with every line of the year, categorized to a Canadian chart of accounts with CRA GIFI codes or a US one with IRS Schedule C lines, and sales tax split out if you want it.
- **A short year in review** in the chat: what came in, what went out, your top categories and vendors, sales tax paid and collected, and the months worth a second look.

It works in Claude, ChatGPT and other AI apps. No Solarium account needed.

**[Download the skill](https://github.com/Love-Maple/Solarium-Books/releases/latest)** &nbsp;|&nbsp; **[Try Solarium free](https://admin.trysolarium.com/signup?utm_source=github&utm_medium=readme&utm_campaign=year_of_books)** &nbsp;|&nbsp; **[Bookkeeping guides](https://trysolarium.com/resources/?utm_source=github&utm_medium=readme&utm_campaign=year_of_books)**

<p align="center">
  <img src="docs/images/review-and-confirm-transactions-1.png" alt="A year of books in Solarium's Review Inbox, each line categorized and ready to approve" width="820">
</p>

## What It Does

1. **Helps you export** every statement for the year, as CSV or PDF, with tips for RBC, TD, Scotiabank, BMO, CIBC, National Bank, Desjardins, ATB, US banks, Amex, Stripe, Square, Shopify and PayPal.
2. **Reads every file** you upload, puts every amount on the same sign, and removes the duplicates that overlapping exports create.
3. **Marks transfers and card payments** between your own accounts instead of dropping them, so every account's balance still ties to its statements.
4. **Cleans vendor names and categorizes** each line to [a Canadian chart of accounts](skills/year-of-books/references/categories.md) with GIFI codes or [a US one](skills/year-of-books/references/categories-us.md) with Schedule C lines. In Canada it can split out GST/HST, PST or QST on each line. In the US it can split out the state sales tax collected on each sale.
5. **Shows your year in review** and checks anything it is unsure about with you first.
6. **Builds one CSV** in [a fixed format](CSV_CONTRACT.md) you can give your accountant or import into Solarium.

## Use It In Claude

### Claude.ai Or Claude Desktop

1. Build the zip with `scripts/build_zip.sh`, or download `year-of-books.zip` from the [latest release](https://github.com/Love-Maple/Solarium-Books/releases/latest). It holds the `year-of-books` folder.
2. Open **Customize**, then **Skills**. Click **+**, then **Create skill**, then **Upload a skill**, and choose the zip.
3. Start a chat and say something like "Help me do my books for 2026 from my bank statements."

On Team and Enterprise plans, an owner may need to turn on code execution and skills first.

Source, checked 2026-11-20: https://support.claude.com/en/articles/12512198-how-to-create-custom-skills

### Claude Code

Copy the skill folder into your skills directory:

```bash
# For You, In Every Project
cp -r skills/year-of-books ~/.claude/skills/

# For One Project
cp -r skills/year-of-books .claude/skills/
```

Then ask Claude for your year of books and point it at the folder with your statements.

## Use It In ChatGPT

ChatGPT does not read skill folders, so there is a paste-in version:

1. Open [`chatgpt/year-of-books-prompt.md`](chatgpt/year-of-books-prompt.md) and copy everything inside the box.
2. Paste it into a new chat and send it.
3. Answer its questions and upload your statements when it asks.

Turn on file uploads and data analysis so it can read CSV and PDF files.

## Use It In Other AI Apps

Any app that supports the open [Agent Skills](https://agentskills.io/specification) format can load `skills/year-of-books` as it is. For an app that does not, paste the ChatGPT prompt, or paste the body of `SKILL.md` into its custom instructions and attach the files in `references`.

## Privacy

Your statements go to the AI provider you choose, like Anthropic or OpenAI, under that provider's own terms. They do not go to Solarium. Nothing reaches Solarium unless you import the final CSV into Solarium yourself.

If you paste text instead of uploading files, delete full account and card numbers first. The last 4 digits are enough.

## What's In Here

| Path | What It Is |
|---|---|
| [`skills/year-of-books/SKILL.md`](skills/year-of-books/SKILL.md) | The skill |
| [`skills/year-of-books/references/`](skills/year-of-books/references) | Categories, export tips, the CSV contract and the recap format |
| [`chatgpt/year-of-books-prompt.md`](chatgpt/year-of-books-prompt.md) | The same flow as one paste-in prompt |
| [`CSV_CONTRACT.md`](CSV_CONTRACT.md) | The output format, column by column, with worked examples |
| [`examples/`](examples) | Made-up sample statements and the CSV they should produce |
| [`scripts/validate_csv.py`](scripts/validate_csv.py) | Checks a CSV against the contract. Python 3, no installs |
| [`scripts/test_validate_csv.py`](scripts/test_validate_csv.py) | Plants mistakes in the examples and checks the validator catches each one |
| [`scripts/build_zip.sh`](scripts/build_zip.sh) | Packages the skill as a zip for Claude |

## Check A File

```bash
python3 scripts/validate_csv.py examples/solarium-year-of-books-2026.csv
python3 scripts/validate_csv.py examples/us/solarium-year-of-books-2026.csv --country US
```

It checks the columns, dates, signed amounts, categories, types and tax, and that every transfer and card payment nets to zero when both accounts are in the file. `--country` is `CA` by default. Add `--strict` to fail on warnings too. `python3 scripts/test_validate_csv.py` runs the validator's own tests.

## Examples

`examples/input` holds five made-up statement exports for a made-up Ontario design studio: an RBC chequing and savings account, two overlapping Amex exports and a Stripe balance export. `examples/solarium-year-of-books-2026.csv` is what the skill should produce from them. It shows a Costco charge with HST, software, an exempt insurance premium, Stripe sales, fees and payouts, transfers, card payments, a refund, a GST/HST payment to the CRA, a laptop on Equipment and an owner's draw.

`examples/us/solarium-year-of-books-2026.csv` is the same idea for a made-up Michigan design studio, with no input files: a Chase checking, savings and card account and Stripe. It shows design work with no sales tax, print sales with Michigan and New York sales tax, a customer refund, Stripe fees and payouts, a transfer, card payments, a refund from a vendor, a payment to Michigan for the sales tax collected and an owner draw.

All business names, people and numbers in both examples are invented.

## Bring It Into Solarium

The CSV is yours to keep or hand to your accountant. If you want your books to keep themselves from here, import it into [Solarium](https://trysolarium.com/?utm_source=github&utm_medium=readme&utm_campaign=year_of_books) and start with this year already in.

1. **[Sign up free](https://admin.trysolarium.com/signup?utm_source=github&utm_medium=readme&utm_campaign=year_of_books)** and set up your business. It takes about 5 minutes ([Get Started With Solarium](https://trysolarium.com/resources/how-to/get-started-with-solarium/)).
2. **Upload the CSV** on the Import page, or hand it to your AI with Solarium connected. Solarium shows a preview first, then brings the year in when you say go.
3. **Approve the year** in the Review Inbox, one line at a time or all at once ([Review And Confirm Transactions](https://trysolarium.com/resources/how-to/review-and-confirm-transactions/)).
4. **Check it against your statements** so every account ties ([Check A Statement Against Your Books](https://trysolarium.com/resources/how-to/check-a-statement-against-your-books/)).
5. **Keep it current** with bank feeds and receipts by email or text ([Connect Your Bank](https://trysolarium.com/resources/how-to/connect-your-bank/)).

<p align="center">
  <img src="docs/images/check-a-statement-against-your-books-1.png" alt="Checking a card statement against the books in Solarium" width="820">
</p>

Solarium reads Canadian and US files. QuickBooks is optional. Importing the same file twice changes nothing, and a bank feed you connect later is matched to these lines instead of bringing the year in twice.

### Use It With Your AI

Connect Solarium to Claude or ChatGPT and ask questions about your books, or have it categorize and fix things for you.

- [Connect Solarium To Claude](https://trysolarium.com/resources/how-to/connect-solarium-to-claude/)
- [Connect Solarium To ChatGPT](https://trysolarium.com/resources/how-to/connect-solarium-to-chatgpt/)

<p align="center">
  <img src="docs/images/connect-solarium-to-claude-1.png" alt="Solarium connected to Claude" width="640">
</p>

## Guides

Plain-English guides from Solarium, each with sources:

- [Bookkeeping how-to guides](https://trysolarium.com/resources/how-to/): every step in Solarium, with screenshots
- [Canada tax handbook](https://trysolarium.com/resources/handbook/): GST/HST, GIFI, deductions, payroll and year-end
- [GST/HST Explained](https://trysolarium.com/resources/handbook/gst-hst-explained/) and [Filing A GST/HST Return](https://trysolarium.com/resources/handbook/filing-a-gst-hst-return/)
- [GIFI Explained](https://trysolarium.com/resources/handbook/gifi-explained/): the codes your categories map to
- [What A Receipt Needs](https://trysolarium.com/resources/handbook/what-a-receipt-needs/) and [The Six-Year Record Rule](https://trysolarium.com/resources/handbook/six-year-record-rule/)
- [Prepare Your GST/HST Return In Solarium](https://trysolarium.com/resources/how-to/prepare-your-gst-hst-return/)
- [Move Your Books From Wave](https://trysolarium.com/resources/how-to/move-your-books-from-wave/)

Questions? Visit [trysolarium.com](https://trysolarium.com/?utm_source=github&utm_medium=readme&utm_campaign=year_of_books).

## Contributing

Issues and pull requests are welcome. If you change a tax rate or a rule, include the CRA, IRS or state page you checked and the date. Keep both category lists in step with Solarium's starter charts of accounts, since the import maps one to one.

## Disclaimer

Not tax, accounting or legal advice. Read the [disclaimer](DISCLAIMER.md).

## License

[MIT](LICENSE)
