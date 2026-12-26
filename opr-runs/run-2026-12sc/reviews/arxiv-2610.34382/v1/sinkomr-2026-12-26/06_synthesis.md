# Review of "Nodeless d-wave pairing in monolayer FeSe revealed by intra-unit-cell Josephson interferometry"

| | |
|---|---|
| Paper | arXiv:2610.34382, v1 |
| Notices on the paper | none found on the arXiv listing (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps the Josephson signal of a superconducting Nb tip over monolayer FeSe on SrTiO3 and finds maxima on Fe–Fe bonds and near-zero lines along the Fe–Se directions. That observation is clearly visible in the field shown, and a d-wave calculation reproduces the positions, as symmetry requires. The reading that the zeros come from opposite-sign pair amplitudes is plausible and favoured. It is not yet isolated from tunnelling effects, and the identification of nodeless d-wave pairing does not address published results that point the other way. The most important reason is that the maps are shown at one junction setpoint, with tip and reproducibility tests either absent or in a supplement that was not available.

**In plain language.** The authors used an extremely fine superconducting needle to see how easily electron pairs hop between the needle and a one-atom-thick superconductor, point by point inside each repeating cell. They see a striking crisscross pattern of places where the hopping vanishes. A particular kind of pairing, called d-wave, would produce exactly such a pattern. Other explanations have not all been ruled out by measurement.

## 2. What the paper establishes

- A Josephson-like zero-bias peak with negative dips, and outer peaks near the tip gap, both growing as 1/RN² (A-03, A-04, A-05, A-06).
- In the field shown, a periodic g0 pattern with maxima on Fe–Fe bonds and values near zero along Fe–Se directions, with the spectra at specific sites to match (B-01, B-02, B-04). The lattice registry is consistent with the topography.
- A much flatter g0 map on NbSe2 (B-05) and a calculation that agrees (C-03).
- Established theory that d-wave pairing can stay fully gapped here (C-01), a correct mirror-symmetry argument for the zeros (C-04), and agreement of positions between calculation and map (C-02).
- The full gap of about 10 and 15 meV agrees with published work (A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Tunnelling effects are not separated from the pair amplitude by measurement (B-06, D-01)

All FeSe maps shown are at one setpoint (−30 mV, 80 nA). The signal goes as the square of the junction transparency near the pair energy, which may differ across the cell from the transparency at −30 mV. The NbSe2 control (Fig. 2g–i) differs in material, corrugation (topography colour range 43 against 84 pm) and setpoint, so it excludes a pattern that the tip would impose on any surface, not effects particular to FeSe, including a tip-apex orbital that couples to Fe states. Lines of zeros are hard to produce by transparency alone, and the outer peaks show tunnelling persists at Fe and Se sites, which is why the interpretation is favoured rather than rejected. A related open point: those outer peaks involve the same local pair amplitude in a point-like model, yet stay at 10–41 nS where g0 is near zero.

What would resolve it: the same field at several setpoint biases and junction resistances (as was done for a different Josephson problem [C-011]), a second tip, and maps normalized by a locally measured RN.

#### I-2: "Nodeless d-wave" goes further than the data and leaves contrary evidence unaddressed (D-02)

- Quasiparticle interference and nonmagnetic adatoms on the same material were read as plain s-wave and against nodeless d-wave [C-001]. The paper cites that work for gap values and as part of an unresolved question, not for this result. Later impurity and edge studies support sign change [C-009], [C-010].
- ARPES gap maxima do not follow a single cos kx − cos ky term [C-002].
- The cited registry work proposes a parity-breaking mixed pair state [C-004].
- The measured bond maxima alternate by a factor near two in g0 (Fig. 2f), which the calculation does not show. The paper allows tip effects or symmetry breaking. If it is intrinsic, a toy two-pocket estimate (speculative) gives an s-like part of about 14–19% of the d-like part. It predicts g0 of about 4–7 nS on Fe sites, only marginally compatible with Fig. 2f (1–5 nS) and less so with the Fe spectrum in Fig. 2e (0–2 nS).
- The mirror argument in the main text shows that the A1g candidates force no zeros. Excluding accidental near-zeros in them rests on Supplementary Fig. 5 (not available).

What is supported: a pattern consistent with, and favouring, a dominantly dx²−y² amplitude in a fully gapped film.

#### I-3: The method is not benchmarked against a known answer (D-05)

The probe is demonstrated on a system whose pairing is disputed, with one conventional control. A measurement on a known sign-changing superconductor, and the tests of I-1, would be needed to call it established.

## 4. Minor and cosmetic points

- The calculation plots |IJ| while the measured g0 goes as |IJ|²; peak heights also differ (C-06).
- STM and ARPES are said to be unable to distinguish relative phases; STM impurity and interference methods can, as the paper's own ref. 31 shows (D-03).
- Reproducibility (B-03), tip gap (A-02) and competing calculations (C-05) are only in the unavailable supplement.
- No line-shape fit, IC, lock-in amplitude, sample or tip counts, or map processing are given.
- The dips are about 0.22–0.28 of the peak, against 0.125 for the simple thermal-fluctuation form (A-06).

## 5. Concerns raised at intake

None; standard review.

## 6. References

- Ref. 27 [C-001] supports the gap values; its contrary conclusion on symmetry is not discussed.
- Ref. 30 [C-002] supports calling the symmetry open; it bears against a single-harmonic gap.
- Ref. 40 [C-003] supports a nodeless d-wave state, not the single-orbital model as such.
- Ref. 41 [C-004] supports the registry.
- Ref. 15 [C-005] supports the calculation method and the symmetry argument.
- Ref. 31 [C-006] is related-material background and contradicts the statement in D-03.
- Ref. 42 [C-007] supports the Andreev assignment in part (abstract only).
- Ref. 13 [C-008] supports the Josephson signature.

Refs. 43 and 44, cited for the scaling laws, were not opened.

## 7. Methods

Josephson identification by bias position and 1/RN² scaling is sound, and the NbSe2 comparison is a useful first control. Gaps: one mapping setpoint, no description of map processing, no counts of tips or fields, amplitude rather than squared amplitude in the model comparison, a single-orbital model, and supplement and data not posted.

## 8. What would settle the open questions

1. Setpoint-bias and RN series of g0 maps on one FeSe field (smallest set, with item 2).
2. Maps with several independent tips and films, including the bond anisotropy and its rotation or not with the sample.
3. |IJ|² calculations with Fe orbitals, for d, s and mixed states, against the same data.
4. The same protocol on a known d-wave surface.
5. Posting of the supplement and raw grids.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: zero-bias peak with dips | established |
| A-06: phase-diffusive Josephson and Andreev | established |
| B-01: bond maxima, zero lines along Fe–Se | established |
| B-06: pattern intrinsic to FeSe | established in part |
| C-02: calculation reproduces positions | established |
| D-01: zeros from opposite-sign interference | established in part |
| D-02: nodeless d-wave identified | established in part |
| D-05: phase-sensitive probe established | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | full gap, ∼10 and ∼15 meV | 1 | Supported | none | Medium |
| A-02 | tip gap ∼1.4 meV | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | zero-bias peak and dips | 1 | Supported | none | High |
| A-04 | Andreev peaks | 1 | Supported | none | Medium |
| A-05 | 1/RN² scaling | 1 | Supported | none | High |
| A-06 | phase-diffusive Josephson | 1 | Supported | none | Medium |
| B-01 | nodal lines and bond maxima | 2 | Supported | none | Medium |
| B-02 | suppression at Fe and Se | 2 | Supported | none | High |
| B-03 | reproducibility | 2 | Cannot Evaluate | Minor | High |
| B-04 | Andreev map modulation | 2 | Supported | none | High |
| B-05 | NbSe2 weak variation | 1 | Supported | none | High |
| B-06 | intrinsic to FeSe | 2 | Partially Supported | Major | Medium |
| C-01 | d-wave nodeless in theory | 1 | Supported | none | High |
| C-02 | calculation reproduces positions | 2 | Supported | none | High |
| C-03 | NbSe2 calculation | 1 | Supported | none | Medium |
| C-04 | mirror argument | 1 | Supported | none | High |
| C-05 | s states have no nodal lines | 2 | Cannot Evaluate | Minor | High |
| C-06 | profile resemblance | 2 | Partially Supported | Minor | High |
| D-01 | opposite-sign interference | 3 | Partially Supported | Major | Medium |
| D-02 | nodeless d-wave fingerprint | 3 | Partially Supported | Major | Medium |
| D-03 | STM/ARPES cannot see phase | 1 | Contradicted | Minor | Medium |
| D-04 | intra-unit-cell extension | 2 | Supported | none | Medium |
| D-05 | established probe | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fan et al. 2015 | full_text | confirmed |
| C-002 | Zhang et al. 2016 | full_text | confirmed |
| C-003 | Agterberg et al. 2017 | full_text | confirmed |
| C-004 | Ding et al. 2026 | full_text | confirmed |
| C-005 | Choubey and Hirschfeld 2024 | full_text | confirmed |
| C-006 | Du et al. 2018 | full_text | confirmed |
| C-007 | Ternes et al. 2006 | abstract | confirmed |
| C-008 | Naaman et al. 2001 | full_text | confirmed |
| C-009 | Zhang, Ge, Weinert, Li 2020 | full_text | confirmed |
| C-010 | Ge et al. 2019 | full_text | confirmed |
| C-011 | Randeria et al. 2016 | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplementary Information (Figs. 1–5, Sections S1–S4, Tables 1–2) was not available.
- Sources were read as arXiv versions; published versions were not opened. Ref. 42 was read as an abstract only. Several passages were read selectively rather than in full.
- Refs. 43, 44 and most background references were not opened, and no finding relies on them; ad hoc items P-22 and P-23 rest on unverified judgement.
- No raw data were available. Values read from plots carry a few per cent reading uncertainty.
- The toy estimate of s admixture is a hypothesis with stated assumptions, not a fit.
