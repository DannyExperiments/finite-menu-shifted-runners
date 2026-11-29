# Reproduce the result

Run `bash verification/replay.sh` from the repository root with Python 3.9 or later. This compares all three independent outputs to the deposited receipts. The replay requires only the standard library. Each verifier reconstructs the velocities and rational phases. Run with assertions enabled, as in the script.

1. `verify_tree.py` checks both recursive partition trees and all integer reduced-cost bounds.
2. `verify_rectangles.py` checks disjointness and total volume of the terminal boxes, recomputes hits and group minima, and compares both threshold fractions.
3. `independent_bounds.py` checks the rectangles and also bounds how much total witness weight the limited number of optional slots could hit.

The proof includes the elementary upper bound. See [formalization](formalization/README.md) for the exact Lean claims and [manuscript build](paper/BUILD.md) for TeX. To verify file integrity on Linux, run `sha256sum -c SHA256SUMS.txt`; on macOS use `shasum -a 256 -c SHA256SUMS.txt`.
