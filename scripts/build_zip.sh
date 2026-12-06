#!/usr/bin/env bash
# Package The Skill As A Zip For Upload To Claude.ai Or Claude Desktop.
# The Zip Holds The Folder Itself (year-of-books/SKILL.md), Plus The Validator In year-of-books/scripts/.
# Builds Locally Only. Nothing Is Uploaded.
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILL="year-of-books"
OUT_DIR="$ROOT/dist"
OUT="$OUT_DIR/$SKILL.zip"

STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT

# Stage The Skill Folder And Its Validator
cp -R "$ROOT/skills/$SKILL" "$STAGE/$SKILL"
mkdir -p "$STAGE/$SKILL/scripts"
cp "$ROOT/scripts/validate_csv.py" "$STAGE/$SKILL/scripts/validate_csv.py"

# Keep The Two Copies Of The Contract In Step
if ! diff -q <(cat "$ROOT/skills/$SKILL/references/csv-contract.md") \
    <(sed '/^## How Solarium Reads This File$/,$d' "$ROOT/CSV_CONTRACT.md" | sed -e :a -e '/^\n*$/{$d;N;ba' -e '}') >/dev/null; then
  echo "CSV_CONTRACT.md and skills/$SKILL/references/csv-contract.md differ above the Solarium section." >&2
  exit 1
fi

# Prove The Validator Catches Every Planted Mistake
python3 "$ROOT/scripts/test_validate_csv.py" 2>/dev/null || { echo "The validator's tests failed." >&2; exit 1; }

# Prove The Packaged Validator Finds Both Category Lists And Passes Both Examples
python3 "$STAGE/$SKILL/scripts/validate_csv.py" "$ROOT/examples/solarium-year-of-books-2026.csv" >/dev/null
python3 "$STAGE/$SKILL/scripts/validate_csv.py" "$ROOT/examples/us/solarium-year-of-books-2026.csv" --country US >/dev/null

mkdir -p "$OUT_DIR"
rm -f "$OUT"
(cd "$STAGE" && find "$SKILL" -name '.DS_Store' -delete && zip -qr "$OUT" "$SKILL")

echo "Built $OUT"
unzip -l "$OUT"
