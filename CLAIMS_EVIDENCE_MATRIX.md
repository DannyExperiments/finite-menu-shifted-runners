# Claims and evidence

| Claim | Status | Evidence |
|---|---|---|
| Both finite menus have strict covering minimum 72 | Computational theorem, internally reviewed | [Full proof](proof/PROOF.md), [certificates](certificates), [three replays](verification/replay.sh) |
| The original r72 closed test also excludes configurations of size at most 71 | Proved, internally reviewed | The closed radius 128/9217 is strictly below 1/72. [Prior comparison](audits/PRIORITY.md) |
| The even unshifted placement works at every time | Proved, internally reviewed | Smallest cyclic gap in [paper](paper/main.pdf) |
| A weighted witness bound and integer threshold comparisons | Partial Lean verification | [Lean](formalization/CostBound.lean), [axioms](receipts/lean-axioms.txt) |
| Unrestricted shifted-runner existence at 71 | Open in sources checked | The finite certificates require the stated menus. |
