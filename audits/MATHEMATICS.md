# Mathematical audit of the r72 and expanded speed menus

**Verdict.** High confidence that the minimum number of runners for a strict cover of the whole circle at radius 1/72 is 72 in both specified finite menus. The 5-smooth version answers the preregistered r72 search target. The 7-smooth version is an enlargement with the same phase grid. The result gives a certified exclusion for these search families. Arbitrary speeds and phases remain outside its scope.

## The upstream comparison

I inspected the preregistration and the actual rules pinned at commit 3d5ed38edff36719dfd6da8ff4a2c0c1aaafef8e. The r72 tier has N=72, gain g=1, P={2,3,5}. Its base is 2,4,…,144 at zero phase. Of the even speeds only smooth multiples of four or the smooth top speed 2N can be changed. Since 144 is already a multiple of four these are exactly the 20 stated even optional speeds. The 12 eligible additions are the odd smooth integers up to and including 145, with 1 permitted. The legal phases are the four quarter-turn centers plus half-steps from −2 to 2 in units 1/73. The 36 shifts q/4+b/146 are distinct modulo one. Each group additionally permits absence. For an editable even speed the unchanged case is the single zero-phase choice. Deletions minus additions at least one means at most 71 runners in total. The r72 tier was reported UNKNOWN; this is an externally defined finite computational target and should be described that way.

The search uses the smaller closed radius 128/(128·72+1)=128/9217. A hit there always gives a hit at strict distance <1/72, because 128·72=9216<9217. Therefore the open exclusion implies the original closed exclusion. The phase menu is the same at N=72 but the numerical tests need not be equivalent. In the 5-smooth witness set they give the same incidences. In the 7-smooth witness set they differ on exactly two optional incidences. The transfer only needs the one-way inclusion. [Preregistration](https://github.com/munimtechnologies/shifted-lonely-runner/blob/3d5ed38edff36719dfd6da8ff4a2c0c1aaafef8e/PREREG_rules_r.md) · [Inherited phase grid and test](https://github.com/munimtechnologies/shifted-lonely-runner/blob/3d5ed38edff36719dfd6da8ff4a2c0c1aaafef8e/PREREG_rules_q.md) · [Pools](https://github.com/munimtechnologies/shifted-lonely-runner/blob/3d5ed38edff36719dfd6da8ff4a2c0c1aaafef8e/top_o.py#L205-L216) · [Gain condition](https://github.com/munimtechnologies/shifted-lonely-runner/blob/3d5ed38edff36719dfd6da8ff4a2c0c1aaafef8e/top_p.py#L39-L76)

## Independent exact replay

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

Thus at least 20 or 25 optional runners are needed alongside the fixed runners. Each bound adds to 72. Removing a rectangle, dropping its weights, and replacing a witness with a time hit by mandatory runners all caused the independently written checker to reject. [Replay source](../verification/independent_bounds.py) · [Exact output](../receipts/independent.txt)

## Matching upper bound

Choose all 72 original even speeds at phase zero, permitted in both families. For every real t, a coincident pair among 0,2t,…,144t modulo one gives distance zero for a nonzero difference speed. If all 73 points are distinct their cyclic gaps sum to one. Some gap is at most 1/73, so the corresponding nonzero difference speed has distance at most 1/73<1/72. This also covers the smaller closed radius 128/9217 since 9217<128·73. At t=1/146 the 73 points are equally spaced and the best distance among the 72 nonzero speeds is exactly 1/73. This proves sharpness for the specified baseline placement, distinct from the cardinality minimum established by the certificates.

## Formal scope

Lean checks the abstract weighted lower bound over any list of groupwise costs and loads, both exact numerical budget separations, and the numerator comparison for the radius implication. The rectangle verification, rational incidences, and cyclic gap argument are checked separately; this is a supporting formalization, not a Lean proof of the full optimum. Run `lean -DwarningAsError=true CostBound.lean` in formalization/. [Lean source](../formalization/CostBound.lean) · [Axiom receipt](../receipts/lean-axioms.txt)
