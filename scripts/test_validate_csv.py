#!/usr/bin/env python3
"""Planted-Error Tests For validate_csv.py: Each Example Passes, Each Planted Mistake Fails.

Usage:
    python3 scripts/test_validate_csv.py

Standard Library Only.
"""

import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPEC = importlib.util.spec_from_file_location("validate_csv", ROOT / "scripts" / "validate_csv.py")
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)

CA_EXAMPLE = ROOT / "examples" / "solarium-year-of-books-2026.csv"
US_EXAMPLE = ROOT / "examples" / "us" / "solarium-year-of-books-2026.csv"
HEADER = ",".join(validator.HEADER)

# One Plain Canadian Expense And One Plain US Sale To Plant Mistakes In
CA_ROW = "2026-03-02,STAPLES #123,Staples,-45.20,CAD,Amex Business Gold 1009,Office Supplies (8811),5.20,HST ON,expense,,amex.csv"
US_ROW = "2026-03-02,Invoice 9 (Client),Client,106.00,USD,Stripe USD,Sales (1),6.00,MI,income,,stripe.csv"


def run(text: str, country: str = "CA"):
    """Validate CSV Text As A File. Returns The Report."""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "file.csv"
        path.write_text(text, encoding="utf-8")
        categories = validator.load_categories(validator.find_categories_file(None, country))
        report, _ = validator.validate(path, categories, country)
        return report


def one(row: str, country: str = "CA"):
    return run(f"{HEADER}\n{row}\n", country)


def swap(base: str, **changes) -> str:
    """The Base Row With Some Columns Replaced."""
    fields = dict(zip(validator.HEADER, base.split(",")))
    fields.update(changes)
    return ",".join(fields[name] for name in validator.HEADER)


class CanadaTests(unittest.TestCase):
    def assertPasses(self, report):
        self.assertEqual(report.errors, [])

    def assertFails(self, report, words: str):
        self.assertTrue(any(words in e for e in report.errors), report.errors)

    def test_example_passes(self):
        self.assertPasses(run(CA_EXAMPLE.read_text(encoding="utf-8")))

    def test_plain_row_passes(self):
        self.assertPasses(one(CA_ROW))

    # The Original Planted Errors

    def test_wrong_header(self):
        self.assertFails(run("date,amount\n2026-01-01,1.00\n"), "header must be exactly")

    def test_amount_with_separator(self):
        self.assertFails(one(swap(CA_ROW, amount='"-1,045.20"')), "must look like")

    def test_zero_amount(self):
        self.assertFails(one(swap(CA_ROW, amount="0.00", tax_amount="", tax_code="")), "amount is zero")

    def test_bad_date(self):
        self.assertFails(one(swap(CA_ROW, date="03/02/2026")), "is not YYYY-MM-DD")

    def test_bad_type(self):
        self.assertFails(one(swap(CA_ROW, type="Expense")), "type 'Expense'")

    def test_unknown_category(self):
        self.assertFails(one(swap(CA_ROW, category="Office Stuff (8811)")), "not in the CA categories list")

    def test_wrong_code(self):
        self.assertFails(one(swap(CA_ROW, category="Office Supplies (9999)")), "not in the CA categories list")

    def test_transfer_without_its_pair(self):
        text = CA_EXAMPLE.read_text(encoding="utf-8")
        lines = [line for line in text.splitlines() if "TRANSFER FROM 4821" not in line]
        self.assertFails(run("\n".join(lines) + "\n"), "has no matching row")

    def test_tax_more_than_amount(self):
        self.assertFails(one(swap(CA_ROW, tax_amount="50.00")), "is more than the amount")

    def test_tax_without_code(self):
        self.assertFails(one(swap(CA_ROW, tax_code="")), "go together")

    def test_zero_tax_on_taxed_code(self):
        self.assertFails(one(swap(CA_ROW, tax_amount="0.00")), "Leave it blank instead")

    def test_unknown_tax_code(self):
        self.assertFails(one(swap(CA_ROW, tax_code="HST QC")), "tax_code 'HST QC'")

    def test_state_code_in_canada(self):
        self.assertFails(one(swap(CA_ROW, tax_code="NY")), "tax_code 'NY'")

    # ZERO RATED And EXEMPT

    def test_zero_rated_blank_passes(self):
        self.assertPasses(one(swap(CA_ROW, tax_amount="", tax_code="ZERO RATED")))

    def test_exempt_zero_passes(self):
        self.assertPasses(one(swap(CA_ROW, tax_amount="0.00", tax_code="EXEMPT")))

    def test_exempt_on_income_passes(self):
        row = swap(CA_ROW, amount="500.00", category="Service Revenue (8000)", tax_amount="", tax_code="EXEMPT")
        self.assertPasses(one(swap(row, type="income")))

    def test_exempt_with_tax_fails(self):
        self.assertFails(one(swap(CA_ROW, tax_code="EXEMPT")), "has no tax")

    def test_zero_rated_with_tax_fails(self):
        self.assertFails(one(swap(CA_ROW, tax_amount="1.00", tax_code="ZERO RATED")), "has no tax")

    def test_untaxed_code_on_transfer_fails(self):
        row = swap(CA_ROW, category="", tax_amount="", tax_code="EXEMPT", type="transfer", vendor="RBC 1234")
        self.assertFails(one(row), "can't carry a tax_code")

    # The New Chart Accounts

    def test_new_categories_pass(self):
        for category in ("Software (9150)", "Income Taxes Payable (2680)", "Corporate Income Tax Expense (9990)"):
            with self.subTest(category=category):
                self.assertPasses(one(swap(CA_ROW, category=category, tax_amount="", tax_code="")))


class UnitedStatesTests(unittest.TestCase):
    def assertPasses(self, report):
        self.assertEqual(report.errors, [])

    def assertFails(self, report, words: str):
        self.assertTrue(any(words in e for e in report.errors), report.errors)

    def test_example_passes(self):
        self.assertPasses(run(US_EXAMPLE.read_text(encoding="utf-8"), "US"))

    def test_canadian_example_fails_in_us_mode(self):
        self.assertFails(run(CA_EXAMPLE.read_text(encoding="utf-8"), "US"), "not in the US categories list")

    def test_us_example_fails_in_canada_mode(self):
        self.assertFails(run(US_EXAMPLE.read_text(encoding="utf-8"), "CA"), "not in the CA categories list")

    def test_plain_sale_passes(self):
        self.assertPasses(one(US_ROW, "US"))

    def test_refund_to_customer_passes(self):
        row = swap(US_ROW, amount="-53.00", category="Returns and Refunds (2)", tax_amount="3.00")
        self.assertPasses(one(row, "US"))

    def test_tax_on_purchase_fails(self):
        row = swap(US_ROW, amount="-106.00", category="Supplies (22)", type="expense")
        self.assertFails(one(row, "US"), "has no tax")

    def test_canadian_code_fails(self):
        self.assertFails(one(swap(US_ROW, tax_code="HST ON"), "US"), "two-letter code")

    def test_unknown_state_fails(self):
        self.assertFails(one(swap(US_ROW, tax_code="ZZ"), "US"), "two-letter code")

    def test_untaxed_codes_fail(self):
        self.assertFails(one(swap(US_ROW, tax_amount="", tax_code="EXEMPT"), "US"), "two-letter code")

    def test_tax_not_less_than_amount_fails(self):
        self.assertFails(one(swap(US_ROW, tax_amount="106.00"), "US"), "not less than the amount")

    def test_canadian_category_fails(self):
        self.assertFails(one(swap(US_ROW, category="Sales Revenue (8000)"), "US"), "not in the US categories list")

    def test_sales_tax_payable_by_state(self):
        base = swap(US_ROW, amount="-24.00", tax_amount="", tax_code="", type="expense")
        self.assertPasses(one(swap(base, category="Sales Tax Payable (NY)"), "US"))
        self.assertPasses(one(swap(base, category="Sales Tax Payable (MI)"), "US"))
        self.assertFails(one(swap(base, category="Sales Tax Payable (ZZ)"), "US"), "not in the US categories list")

    def test_chart_categories_pass(self):
        base = swap(US_ROW, amount="-100.00", tax_amount="", tax_code="", type="expense")
        for category in ("Software (18)", "Car & Truck (9)", "Federal Income Tax", "Income Taxes Payable", "Owner Draws"):
            with self.subTest(category=category):
                self.assertPasses(one(swap(base, category=category), "US"))


if __name__ == "__main__":
    unittest.main(verbosity=1)
