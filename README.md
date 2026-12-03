# Year Of Books

A free, open source AI skill from [Solarium](https://trysolarium.com) that turns a year of business statements into books.

Give your AI every business bank account, credit card and payment processor statement for the year. It reads them, cleans them up, and hands back:

- **One clean CSV** with every line of the year, categorized to a Canadian chart of accounts with CRA GIFI codes, and sales tax split out if you want it.
- **A short year in review** in the chat: what came in, what went out, your top categories and vendors, sales tax paid and collected, and the months worth a second look.

It works in Claude, ChatGPT and other AI apps. No Solarium account needed.

## What It Does

1. **Helps you export** every statement for the year, as CSV or PDF, with tips for RBC, TD, Scotiabank, BMO, CIBC, National Bank, Desjardins, ATB, Amex, Stripe, Square, Shopify and PayPal.
2. **Reads every file** you upload, puts every amount on the same sign, and removes the duplicates that overlapping exports create.
3. **Marks transfers and card payments** between your own accounts instead of dropping them, so every account's balance still ties to its statements.
4. **Cleans vendor names and categorizes** each line to [a chart of accounts](skills/year-of-books/references/categories.md) with GIFI codes. For Canadian businesses it can split out GST/HST, PST or QST on each line.
5. **Shows your year in review** and checks anything it is unsure about with you first.
6. **Builds one CSV** in [a fixed format](CSV_CONTRACT.md) you can give your accountant or import into Solarium.

## Use It In Claude

### Claude.ai Or Claude Desktop

1. Build the zip with `scripts/build_zip.sh`, or download it from the latest release. It holds the `year-of-books` folder.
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
| [`scripts/build_zip.sh`](scripts/build_zip.sh) | Packages the skill as a zip for Claude |

## Check A File

```bash
python3 scripts/validate_csv.py examples/solarium-year-of-books-2026.csv
```

It checks the columns, dates, signed amounts, categories, types and tax, and that every transfer and card payment nets to zero when both accounts are in the file. Add `--strict` to fail on warnings too.

## Examples

`examples/input` holds five made-up statement exports for a made-up Ontario design studio: an RBC chequing and savings account, two overlapping Amex exports and a Stripe balance export. `examples/solarium-year-of-books-2026.csv` is what the skill should produce from them. It shows a Costco charge with HST, Stripe sales, fees and payouts, transfers, card payments, a refund, a GST/HST payment to the CRA, a laptop on Equipment and an owner's draw. All names and numbers are invented.

## Bring It To Solarium

The CSV is yours to keep or hand to your accountant. If you want your books to keep themselves from here, import it into [Solarium](https://trysolarium.com) and start with this year already in. Your bank feeds and receipts keep it current after that. QuickBooks is optional.

## Contributing

Issues and pull requests are welcome. If you change a tax rate or a rule, include the CRA page you checked and the date. Keep the category list in step with Solarium's starter chart of accounts, since the import maps one to one.

## Disclaimer

Not tax, accounting or legal advice. Read the [disclaimer](DISCLAIMER.md).

## License

[MIT](LICENSE)
