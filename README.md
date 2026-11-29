# Seventy-two runners are necessary and sufficient in two finite shifted-runner families

[![Repository verification](https://github.com/DannyExperiments/finite-menu-shifted-runners/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/finite-menu-shifted-runners/actions/workflows/verify.yml)
[![Exact certificate replay](https://github.com/DannyExperiments/finite-menu-shifted-runners/actions/workflows/replay.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/finite-menu-shifted-runners/actions/workflows/replay.yml)
[![Partial Lean check](https://github.com/DannyExperiments/finite-menu-shifted-runners/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/finite-menu-shifted-runners/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/finite-menu-shifted-runners/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/finite-menu-shifted-runners/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24640984-blue)](https://doi.org/10.5281/zenodo.24640984)

Can 71 runners from the published r72 menu cover every time on the circle, if a runner covers a time whenever its distance from the origin is strictly below 1/72? **The exact minimum is 72.** This also holds when prime factor 7 is admitted alongside 2, 3 and 5. The result settles a preregistered finite search target. The unrestricted question with arbitrary speeds and shifts remains open in the sources reviewed.

[Paper (PDF)](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Full proof](proof/PROOF.md) · [Original search](https://github.com/munimtechnologies/shifted-lonely-runner/blob/v0.29.0/PREREG_rules_r.md) · [Source status](https://github.com/munimtechnologies/shifted-lonely-runner/blob/v0.29.0/RESULTS_rules_r.md)

## Explore the proof in 3D

![The positions of 72 even runners and witness times that escape the mandatory runners](figures/guide.gif)

The first view moves all even speeds around the same circle. Some runner always meets the small orange arc. The second takes witness times directly from the certificate. At each one, all 52 mandatory runners miss the open arc. An optional runner must pay for each such time, and a single runner can pay for several. [Download the interactive clock](https://raw.githubusercontent.com/DannyExperiments/finite-menu-shifted-runners/main/figures/explore.html) · [Figure guide](figures/README.md)

## What the certificates establish

| Prime factors allowed in variable speeds | Mandatory runners | Optional speeds | Witness times | Disjoint cases | Minimum |
|---|---:|---:|---:|---:|---:|
| 2, 3, 5 | 52 | 32 | 709 | 101 | 72 |
| 2, 3, 5, 7 | 47 | 43 | 2,080 | 239 | 72 |

Each optional speed admits 36 phases and absence. On each case, an exact weighted count of the witness times demands strictly more than the 19 or 24 optional slots available with 71 runners. For the matching upper bound, all 72 even speeds at zero phase work. Among the 73 points 0, 2t, …, 144t some pair has circular distance at most 1/73.

## Verification and citation

Run `bash verification/replay.sh` with standard Python 3. The exact replay checks the original tree certificates and independent rectangle and budget bounds. Lean checks the abstract weighted inequality and arithmetic used to convert the certificate bounds into the integer minimum. [Reproduction instructions](REPRODUCIBILITY.md) · [Lean scope](formalization/README.md) · [Evidence matrix](CLAIMS_EVIDENCE_MATRIX.md) · [Prior work](audits/PRIORITY.md)

Internally reviewed, not peer reviewed. Prepared by DannyExperiments. [Version DOI](https://doi.org/10.5281/zenodo.24640984) · [Citation metadata](CITATION.cff) · [AI disclosure](AI_DISCLOSURE.md)
