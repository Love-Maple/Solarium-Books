#!/usr/bin/env python3
"""Validate A Year Of Books CSV Against The Contract.

Usage:
    python3 scripts/validate_csv.py solarium-year-of-books-2026.csv
    python3 scripts/validate_csv.py FILE --categories path/to/categories.md
    python3 scripts/validate_csv.py FILE --strict      # Warnings Fail Too

Standard Library Only. Exit Code 0 When The File Passes, 1 When It Has Errors, 2 When It Can't Be Read.
"""

import argparse
import csv
import re
import sys
from collections import Counter, defaultdict
from datetime import date, timedelta
from decimal import Decimal
from pathlib import Path

HEADER = [
    "date",
    "description",
    "vendor",
    "amount",
    "currency",
    "account",
    "category",
    "tax_amount",
    "tax_code",
    "type",
    "memo",
    "source_file",
]
TYPES = {"expense", "income", "transfer", "card_payment"}
PAIRED_TYPES = {"transfer", "card_payment"}
PAIR_WINDOW = timedelta(days=5)

# Combined Rate Per Tax Code, As (First Day In Effect, Rate) Oldest First. Matches The Contract's Tax Code Table.
TAX_RATES = {
    "HST ON": [(date.min, Decimal("0.13"))],
    "HST NB": [(date.min, Decimal("0.15"))],
    "HST NL": [(date.min, Decimal("0.15"))],
    "HST NS": [(date.min, Decimal("0.15")), (date(2025, 4, 1), Decimal("0.14"))],
    "HST PE": [(date.min, Decimal("0.15"))],
    "GST": [(date.min, Decimal("0.05"))],
    "GST+PST BC": [(date.min, Decimal("0.12"))],
    "GST+PST SK": [(date.min, Decimal("0.11"))],
    "GST+PST MB": [(date.min, Decimal("0.12"))],
    "GST+QST": [(date.min, Decimal("0.14975"))],
}

DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
AMOUNT_RE = re.compile(r"^-?\d+\.\d{2}$")
TAX_RE = re.compile(r"^\d+\.\d{2}$")
CURRENCY_RE = re.compile(r"^[A-Z]{3}$")
CATEGORY_ROW_RE = re.compile(r"^\|\s*`([^`]+)`\s*\|")
SECTION_RE = re.compile(r"^##\s+(.+?)\s*$")

# Which Sections Of categories.md Are Income, Spend And Balance Sheet
INCOME_SECTIONS = {"Income"}
SPEND_SECTIONS = {"Cost Of Sales", "Expenses"}


def find_categories_file(given: str | None) -> Path:
    """The Categories File: The One Given, Else Next To The Skill In This Repo Or Inside The Skill Zip."""
    if given:
        return Path(given)
    here = Path(__file__).resolve().parent
    for candidate in (
        here.parent / "skills" / "year-of-books" / "references" / "categories.md",
        here.parent / "references" / "categories.md",
    ):
        if candidate.exists():
            return candidate
    raise FileNotFoundError("Couldn't find categories.md. Pass it with --categories.")


def load_categories(path: Path) -> dict[str, str]:
    """Map Each Category To Its Section ("Income", "Expenses", "Balance Sheet" ...)."""
    categories: dict[str, str] = {}
    section = ""
    for line in path.read_text(encoding="utf-8").splitlines():
        heading = SECTION_RE.match(line)
        if heading:
            section = heading.group(1)
            continue
        row = CATEGORY_ROW_RE.match(line)
        if row and section:
            categories[row.group(1)] = section
    if not categories:
        raise ValueError(f"No categories found in {path}.")
    return categories


def rate_on(code: str, day: date) -> Decimal:
    rate = TAX_RATES[code][0][1]
    for start, value in TAX_RATES[code]:
        if day >= start:
            rate = value
    return rate


def money(value: Decimal) -> str:
    return f"{value:,.2f}"


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.notes: list[str] = []

    def error(self, line: int, message: str) -> None:
        self.errors.append(f"Line {line}: {message}")

    def warn(self, line: int, message: str) -> None:
        self.warnings.append(f"Line {line}: {message}" if line else message)


def validate(path: Path, categories: dict[str, str]) -> tuple[Report, list[dict]]:
    report = Report()
    with path.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.reader(f)
        try:
            header = next(reader)
        except StopIteration:
            report.error(1, "The file is empty.")
            return report, []
        if header != HEADER:
            report.error(1, f"The header must be exactly: {','.join(HEADER)}")
            return report, []
        raw_rows = list(enumerate(reader, start=2))

    rows: list[dict] = []
    for line, fields in raw_rows:
        if not any(field.strip() for field in fields):
            report.error(line, "Blank line.")
            continue
        if len(fields) != len(HEADER):
            report.error(line, f"Has {len(fields)} fields, needs {len(HEADER)}.")
            continue
        row = dict(zip(HEADER, fields))
        row["_line"] = line
        if check_row(row, line, categories, report):
            rows.append(row)

    check_order(rows, report)
    check_duplicates(rows, report)
    check_pairs(rows, report)
    check_span(rows, report)
    return report, rows


def check_row(row: dict, line: int, categories: dict[str, str], report: Report) -> bool:
    """Per-Row Checks. Returns True When The Row Parsed Well Enough For The Cross-Row Checks."""
    ok = True

    for column in ("description", "vendor", "account", "source_file"):
        if not row[column].strip():
            report.error(line, f"{column} is empty.")

    # Date
    day = None
    if not DATE_RE.match(row["date"]):
        report.error(line, f"date {row['date']!r} is not YYYY-MM-DD.")
        ok = False
    else:
        try:
            day = date.fromisoformat(row["date"])
        except ValueError:
            report.error(line, f"date {row['date']!r} is not a real date.")
            ok = False
    row["_date"] = day

    # Amount: Signed, Two Decimals, No Symbols, Never Zero
    amount = None
    if not AMOUNT_RE.match(row["amount"]):
        report.error(line, f"amount {row['amount']!r} must look like -12.34 or 12.34 (two decimals, no symbols).")
        ok = False
    else:
        amount = Decimal(row["amount"])
        if amount == 0:
            report.error(line, "amount is zero.")
            ok = False
    row["_amount"] = amount

    if not CURRENCY_RE.match(row["currency"]):
        report.error(line, f"currency {row['currency']!r} must be a three-letter code like CAD.")

    # Type
    kind = row["type"]
    if kind not in TYPES:
        report.error(line, f"type {kind!r} must be one of {', '.join(sorted(TYPES))}.")
        ok = False

    # Category
    category = row["category"]
    if kind in PAIRED_TYPES:
        if category:
            report.error(line, f"A {kind} row has no category. Found {category!r}.")
        if row["vendor"] and row["vendor"] == row["account"]:
            report.error(line, f"A {kind} row's vendor must be the other account, not {row['account']!r} itself.")
    elif kind in TYPES:
        if not category:
            report.error(line, f"An {kind} row needs a category.")
        elif category not in categories:
            report.error(line, f"category {category!r} is not in the categories list.")
        else:
            section = categories[category]
            if kind == "income" and section in SPEND_SECTIONS:
                report.warn(line, f"income row on spend category {category!r}. A refund from a vendor is an expense row.")
            if kind == "expense" and section in INCOME_SECTIONS:
                report.warn(line, f"expense row on income category {category!r}. A refund to a customer is an income row.")
    row["_section"] = categories.get(category, "")

    # Tax
    tax_amount, tax_code = row["tax_amount"], row["tax_code"]
    if tax_amount or tax_code:
        if kind in PAIRED_TYPES:
            report.error(line, f"A {kind} row can't carry tax.")
        if not tax_amount or not tax_code:
            report.error(line, "tax_amount and tax_code go together. Fill in both or neither.")
        if tax_code and tax_code not in TAX_RATES:
            report.error(line, f"tax_code {tax_code!r} must be one of {', '.join(TAX_RATES)}.")
        if tax_amount:
            if not TAX_RE.match(tax_amount):
                report.error(line, f"tax_amount {tax_amount!r} must be positive with two decimals, like 13.00.")
            else:
                tax = Decimal(tax_amount)
                if tax == 0:
                    report.error(line, "tax_amount is 0.00. Leave it blank instead.")
                elif amount is not None and tax > abs(amount):
                    report.error(line, f"tax_amount {tax_amount} is more than the amount {row['amount']}.")
                elif amount is not None and day and tax_code in TAX_RATES:
                    rate = rate_on(tax_code, day)
                    most = (abs(amount) * rate / (1 + rate)).quantize(Decimal("0.01"))
                    if tax > most + Decimal("0.01"):
                        report.warn(
                            line,
                            f"tax_amount {tax_amount} is more than {tax_code} at {(rate * 100).normalize():f}% could be on "
                            f"{row['amount']} (at most {most}).",
                        )
    return ok


def check_order(rows: list[dict], report: Report) -> None:
    dated = [r for r in rows if r["_date"]]
    for before, after in zip(dated, dated[1:]):
        if after["_date"] < before["_date"]:
            report.warn(after["_line"], "Rows are not sorted by date, oldest first.")
            return


def check_duplicates(rows: list[dict], report: Report) -> None:
    """The Same Line From Two Different Files Is Likely An Overlapping Export Kept Twice."""
    seen: dict[tuple, dict] = {}
    for row in rows:
        key = (row["account"], row["date"], row["amount"], row["description"].strip().lower())
        first = seen.get(key)
        if first and first["source_file"] != row["source_file"]:
            report.warn(
                row["_line"],
                f"Looks like line {first['_line']} again, from another file ({row['source_file']}). "
                "Overlapping exports should keep one copy.",
            )
        seen.setdefault(key, row)


def check_pairs(rows: list[dict], report: Report) -> None:
    """Transfers And Card Payments Net To Zero Across Accounts When Both Accounts Are In The File."""
    accounts = {r["account"] for r in rows}
    paired = [r for r in rows if r["type"] in PAIRED_TYPES and r["_date"] and r["_amount"] is not None]
    used: set[int] = set()
    by_side = defaultdict(list)
    for row in paired:
        by_side[(row["account"], row["vendor"], row["currency"], row["type"])].append(row)

    one_sided = Counter()
    for row in paired:
        if row["_line"] in used:
            continue
        if row["vendor"] not in accounts:
            one_sided[row["vendor"]] += 1
            continue
        candidates = [
            other
            for other in by_side[(row["vendor"], row["account"], row["currency"], row["type"])]
            if other["_line"] not in used
            and other["_line"] != row["_line"]
            and other["_amount"] == -row["_amount"]
            and abs(other["_date"] - row["_date"]) <= PAIR_WINDOW
        ]
        if not candidates:
            report.error(
                row["_line"],
                f"{row['type']} of {row['amount']} {row['currency']} has no matching row on {row['vendor']!r} "
                f"(equal and opposite, same type, within {PAIR_WINDOW.days} days).",
            )
            used.add(row["_line"])
            continue
        match = min(candidates, key=lambda other: abs(other["_date"] - row["_date"]))
        used.update({row["_line"], match["_line"]})

    for account, count in sorted(one_sided.items()):
        report.notes.append(f"{count} transfer or card payment row(s) to {account!r}, which has no rows in this file.")


def check_span(rows: list[dict], report: Report) -> None:
    days = [r["_date"] for r in rows if r["_date"]]
    if days and max(days) - min(days) > timedelta(days=366):
        report.warn(0, f"The file runs from {min(days)} to {max(days)}, more than one year.")


def summarize(rows: list[dict], report: Report) -> list[str]:
    lines = []
    if not rows:
        return lines
    days = [r["_date"] for r in rows if r["_date"]]
    lines.append(f"Rows: {len(rows)}, from {min(days)} to {max(days)}")
    for account, count in sorted(Counter(r["account"] for r in rows).items()):
        lines.append(f"  {account}: {count}")
    lines.append("By type: " + ", ".join(f"{t} {n}" for t, n in sorted(Counter(r["type"] for r in rows).items())))
    for currency in sorted({r["currency"] for r in rows}):
        mine = [r for r in rows if r["currency"] == currency and r["_amount"] is not None]
        income = sum((r["_amount"] for r in mine if r["type"] == "income" and r["_section"] in INCOME_SECTIONS), Decimal())
        spend = -sum((r["_amount"] for r in mine if r["type"] == "expense" and r["_section"] in SPEND_SECTIONS), Decimal())
        paid = sum(
            (Decimal(r["tax_amount"]) * (-1 if r["_amount"] > 0 else 1))
            for r in mine
            if r["type"] == "expense" and TAX_RE.match(r["tax_amount"] or "")
        )
        collected = sum(
            (Decimal(r["tax_amount"]) * (1 if r["_amount"] > 0 else -1))
            for r in mine
            if r["type"] == "income" and TAX_RE.match(r["tax_amount"] or "")
        )
        lines.append(
            f"{currency}: income {money(income)}, spend {money(spend)}, "
            f"tax paid {money(paid)}, tax collected {money(collected)}"
        )
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate a Year Of Books CSV against the contract.")
    parser.add_argument("csv_file")
    parser.add_argument("--categories", help="Path to categories.md (found next to the skill by default).")
    parser.add_argument("--strict", action="store_true", help="Fail on warnings too.")
    args = parser.parse_args()

    try:
        categories = load_categories(find_categories_file(args.categories))
        report, rows = validate(Path(args.csv_file), categories)
    except (OSError, ValueError, UnicodeDecodeError) as e:
        print(f"Can't read the file: {e}", file=sys.stderr)
        return 2

    for line in summarize(rows, report):
        print(line)
    for title, items in (("Errors", report.errors), ("Warnings", report.warnings), ("Notes", report.notes)):
        if items:
            print(f"\n{title} ({len(items)}):")
            for item in items:
                print(f"  {item}")

    failed = bool(report.errors) or (args.strict and bool(report.warnings))
    print("\nFAIL" if failed else "\nPASS")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
