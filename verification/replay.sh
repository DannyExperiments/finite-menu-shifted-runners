#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
actual=$(mktemp -d)
trap 'rm -rf "$actual"' EXIT
python3 -IB verification/verify_tree.py certificates/certificate.json > "$actual/tree"
python3 -IB verification/verify_tree.py certificates/seven-smooth.json --primes 2357 >> "$actual/tree"
diff -u receipts/tree.txt "$actual/tree"
python3 -IB verification/verify_rectangles.py > "$actual/rectangles"
diff -u receipts/rectangles.txt "$actual/rectangles"
python3 -IB verification/independent_bounds.py certificates > "$actual/independent"
diff -u receipts/independent.txt "$actual/independent"
cat "$actual/tree" "$actual/rectangles"
