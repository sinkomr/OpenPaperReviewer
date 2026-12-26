# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: four-probe resistance in a DAC (items P-13 to P-17), synchrotron powder XRD with volume-based composition estimates (P-18 to P-21), DFT estimates (no items: supporting only).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | data statement |
| P-2 | Is analysis and calculation described well enough to repeat? | C-AVAILABILITY | onsets, fits, DFT |
| P-3 | Do reported quantities carry stated uncertainties? | C-UNCERTAINTY | Tc, Hc2, volumes, H content |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | H content, Hc2 |
| P-5 | Are pressure and thermometry calibrated? | C-UNCERTAINTY | 267 GPa, hysteresis |
| P-6 | Is there a control in which the effect is absent or different? | C-CONTROLS | binary La–H |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | phase assignment, lower step |
| P-8 | Are processing steps described and unprocessed data shown? | C-PROCESSING | maps, refinement, dR/dT |
| P-9 | Are values the same wherever they appear? | C-CONSISTENCY | Tc, days, pressures, electrodes |
| P-10 | Can quoted numbers be recomputed from inputs? | C-CONSISTENCY | H content, volumes, Hc2 |
| P-11 | How many independent samples carry each headline result? | C-STATISTICS | one La–Sc–H cell |
| P-12 | Is the evidence proportionate to tier-3 claims? | C-EVIDENCE | 272 K, enhancement |
| P-13 | Is zero resistance reached and shown? | ad hoc [B1] | Fig. 1 |
| P-14 | Does a magnetic field suppress each transition? | ad hoc [B1] | Fig. 1c, S7 |
| P-15 | Is there a further independent test (isotope or magnetic response)? | ad hoc [B1], [B2] | 272 K |
| P-16 | Is the onset criterion defined and applied uniformly, with sweep-direction lag treated? | ad hoc [B1] (unverified judgement for the lag part) | Tc values |
| P-17 | Are contact configurations defined so that path-to-region statements can be checked? | ad hoc (unverified judgement) | Fig. 3 |
| P-18 | Are refinement statistics interpretable? | ad hoc [B3] | Table S2 |
| P-19 | Are all reflections indexed or the residual phases stated? | ad hoc (unverified judgement) | Fig. 2a, S8 |
| P-20 | Is the H content estimate tested against H-content variability known for La hydrides? | ad hoc [B4] | cubic phase |
| P-21 | Is composition of the metal sublattice determined independently of volume? | ad hoc (unverified judgement) | cubic phase |

Core items dropped: blinding and randomization (not applicable to a physical measurement of this kind); significance tests (none are used).

Benchmarks: [B1] Drozdov et al., arXiv:1812.01561 (zero resistance, isotope effect, field suppression). [B2] Minkov et al., Nat. Commun. 13, 3194 (2022) (magnetic evidence; abstract opened in Phase 7; the record carries later correction and addendum notices). [B3] Toby, Powder Diffraction 21, 67 (2006), doi:10.1154/1.2179804 (abstract). [B4] Laniel et al., arXiv:2208.10418.

## Part B: Reference triage

Record checks by scripts/verify_citations.py (DOI/arXiv). No notice was reported for any checked record.

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [23] Song et al. | sole experimental precedent for LaSc2H24; volume benchmark | p3, p6, p8 | matches (a Nature version, doi:10.1038/s41586-026-11438-y, is dated 16 December 2026) | high |
| [25] Semenok et al. | precedent for cubic La–Sc–H; lattice-volume statement | p3, p6–7 | matches | high |
| [9] Drozdov et al. | binary Tc and Hc2 benchmark | p2, p4 | matches | high |
| [29] Sun et al. | binary Hc2 benchmark; Tc decay interpretation | p4, p7 | matches | high |
| [21] He et al. | structure model and theory | p2, p5, p6, p8 | matches | high |
| [26] Semenok et al. | failed reproduction; upper bound 270–280 K | p3, p5, p8 | matches | high |
| [42] Minkov et al. | stability comparison | p7 | matches | medium |
| [35] Laniel et al. | hydrogen variability | p6 | matches | medium |
| [24] Wang et al. | predicted cubic La2ScH36-x | p3 | record found (doi:10.1021/jacs.6c05374) | medium |
| [48], [49], [30–33] | pressure scales, atomic volumes | p6, p16 | [48] matches; others not checked | medium |

Background, low priority: [1], [8], [10], [16], [34], [36], [39] match ([39] by Crossref title search, doi:10.1038/s41467-025-66262-1); [2]–[7], [11]–[15], [17]–[20], [22], [27], [28], [37], [38], [40], [41], [43]–[47] not checked.

Incomplete or placeholder citations: none seen. Figure cross-references are wrong in places (see Minor points).

Relevant work not cited: none that a claim depends on. The published version of [23] appeared after the PDF date.
