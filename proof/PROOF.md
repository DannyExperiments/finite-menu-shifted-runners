# Why the published 71-runner search family needs 72 runners

**Result, 29 November 2026.** No choice of 71 runners in Munim's search family r72 covers the circle strictly at radius 1/72. The minimum is exactly 72. The same minimum holds in a larger family that permits speeds with prime factor 7. The unrestricted 71-runner existence problem remains open in the public record checked for this run. [Original finite search](https://github.com/munimtechnologies/shifted-lonely-runner/blob/v0.29.0/PREREG_rules_r.md) · [Published UNKNOWN at N=72](https://github.com/munimtechnologies/shifted-lonely-runner/blob/v0.29.0/RESULTS_rules_r.md)

## Which arrangements the proof covers

Every runner has a distinct positive integer velocity v and a starting position s modulo one. It covers time t if the distance from vt+s to the nearest integer is strictly less than 1/72.

Begin with speeds 2,4,…,144 at starting position zero. Choose a prime set P, either {2,3,5} or {2,3,5,7}. An integer is P-smooth when its prime divisors belong to P, including 1 by convention. Keep every even base speed fixed unless it is a P-smooth multiple of four. Each remaining base speed and each odd P-smooth speed at most 145 is optional and can be used once. Its allowed phase is q/4+b/146 modulo one, with q in {0,1,2,3} and integer b from −4 through 4.

| Allowed prime factors | Mandatory runners | Optional speeds | Witness times | Cases in the proof | Minimum |
|---|---:|---:|---:|---:|---:|
| 2, 3, 5 | 52 | 32 | 709 | 101 | 72 |
| 2, 3, 5, 7 | 47 | 43 | 2,080 | 239 | 72 |

The two tables of witnesses give independently checkable versions of one result. In each row, an optional speed has 37 choices including absence. Earlier public finite negatives used smaller families. The published project also reports the 405 and 2025 two-ladder tiers at N=72 as undecided. Their permitted odd speeds divide 405 or 2025 and are at most 145, and their permitted phases are a subset of r72. They are included in the first row. [Ladder code](https://github.com/munimtechnologies/shifted-lonely-runner/blob/v0.29.0/top_g.py) · [Ladder experiment](https://github.com/munimtechnologies/shifted-lonely-runner/blob/v0.29.0/RESULTS_rules_w.md) · [Prior-work audit](../audits/PRIORITY.md)

## The lower bound

Each certificate supplies rational witness times missed by every mandatory runner. A valid cover must hit them all. A branching tree divides the optional choices into disjoint and exhaustive cases. Each leaf assigns nonnegative rational weights to some witness times. For an optional choice j, let h(j) be the total weight of the times it hits. For a cover that uses k optional runners, the chosen h values sum to at least the total witness weight W. Consequently k is at least W plus the sum over speeds of their smallest permitted reduced cost. Selecting j has reduced cost 1−h(j), and absence has cost zero wherever it is allowed.

In the first certificate every leaf gives a bound of at least 622859/32768, strictly above the available 19 slots. In the second every leaf gives at least 1573011/65536, strictly above the available 24. The verifier reconstructs the speed and phase lists, checks every incidence with integers, checks the partition, and recalculates every weighted bound. A numerical optimizer proposed weights during discovery. Checking this proof requires only integer arithmetic.

## Why 72 suffices

Take every even base speed at phase zero. For any t, the 73 points 0,2t,4t,…,144t modulo one include a coincident pair or a cyclic gap of length at most 1/73. Subtract the two endpoint indices. The resulting speed is one of 2,4,…,144 and its distance to the origin is at most 1/73, strictly below 1/72. At t=1/146 the bound 1/73 is attained.

## Certificate details

I generated smooth speeds from products of bounded prime powers. For each rational witness a/b and each allowed phase s/292, the modular numerator r=(292va+sb) modulo 292b gives a strict hit exactly if 72·min(r,292b−r)<292b. Every witness is missed by every fixed runner, including equalities at the threshold.

I checked each terminal rectangle is nonempty and within the full product, each pair of rectangles is disjoint in some coordinate, and the sum of their cardinalities equals the full product. The proof partitions the entire 37-choice-per-speed assignment space, including forced presences and permitted absences. Let W denote the total witness weight in a rectangle and h_j the total weight hit by a selected option j. A cover would have Σh_j≥W, even if several runners hit the same witness. Hence its total selected cost is at least W plus the sum of the minima of cost−h in the individual groups. Absence costs and covers zero; presence costs D=65536. I also maximized the hit mass attainable with the global cardinality limit by taking the forced-present group maxima and the highest remaining available group maxima. Even with double-counted hits, that sum is less than W on every feasible-budget rectangle.

| Measure | 5-smooth | 7-smooth |
|---|---:|---:|
| Mandatory runners | 52 | 47 |
| Optional groups | 32 | 43 |
| Distinct witness times | 709 | 2,080 |
| Disjoint rectangles | 101 | 239 |
| Assignment-space volume | 37³² | 37⁴³ |
| Weakest dual lower bound for optional runners | 622859/32768 | 1573011/65536 |
| Optional slots available at 71 runners | 19 | 24 |
| Smallest positive shortfall at that slot limit | 267/32768 | 157/65536 |
| Witnesses equal to the strict boundary for at least one mandatory runner | 154 | 316 |
| Optional option–witness equalities | 555 | 1,774 |

Thus at least 20 or 25 optional runners are needed alongside the fixed runners. Each bound adds to 72. Removing a rectangle, dropping its weights, and replacing a witness with a time hit by mandatory runners all caused the independently written checker to reject.

[Check both files](../verification/replay.sh) · [Archived receipts](../receipts)
