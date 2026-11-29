# Supporting Lean results

Using the release-pinned Lean 4.30.0 toolchain, run `lean -DwarningAsError=true CostBound.lean` in this directory. The file imports the standard library only. Its final lines print the axioms used in the three results. [Expected output](../receipts/lean-axioms.txt)

`RunnerCertificate.dualBound` proves the weighted lower bound for any finite list of selected group charges satisfying the coverage and reduced-cost hypotheses. `costThresholds` checks both exact numerical comparisons. `radiusNumerators` checks the strict numerator inequalities for the radius comparisons. The actual finite partitions, incidence counts, and weights are checked by the Python replays. The upper bound on the circle has a separate proof in the manuscript.
