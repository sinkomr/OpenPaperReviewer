# Checklist and reference triage

## A. Checklist

Core cards (all seven apply). Dropped sub-item: expectation protection (C-CONTROLS 2) is folded into P-6 because spectra are fitted, not scored.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Does each quantity carry an uncertainty covering reproducibility, not only the fit? | C-UNCERTAINTY | g_ROA, Δω, frequencies |
| P-3 | Is frequency and polarization calibration described? | C-UNCERTAINTY | Sec. II B, S1 |
| P-4 | Is there a null where the effect should be absent? | C-CONTROLS | E-mode splitting, {110}, LL/RR |
| P-5 | Are ordinary alternatives (optics bias, calibration drift, depolarization, heating) excluded by measurement? | C-CONTROLS | Figs. 2, 3, S2, S3 |
| P-6 | Are fitting and baseline choices stated and the results robust to them? | C-PROCESSING | Table III, g_ROA |
| P-7 | Do conclusions match results in scope? | C-EVIDENCE | abstract, conclusions |
| P-8 | Do values and statements agree between text, tables, figures and supplement? | C-CONSISTENCY | all |
| P-9 | Are independent repeats, spots or samples stated? | C-STATISTICS | Table III, g_ROA |
| P-10 | Polarization purity: are forbidden-channel intensities small or accounted for? | ad hoc (circular Raman) | S2, Fig. 3 |
| P-11 | Is a chirality-odd effect checked by reversing handedness or propagation direction? | ad hoc (chiral phonons) | Sec. III C |
| P-12 | Are splittings far below the linewidth supported by an internal zero-splitting reference? | ad hoc (Raman) | Table III |
| P-13 | Is the calculation compared with experiment at the experimental photon energies? | ad hoc (resonant Raman theory) | Figs. 5, 6 |

Benchmarks for the ad hoc items: P-10 unverified judgement; P-11 Ishito et al., arXiv:2212.02720 (handedness assignment from splitting) [C-009]; P-12 unverified judgement; P-13 Suganuma et al., arXiv:2603.21756 (calculations at several photon energies against experiment) [C-006].

Technique with ad hoc items: circularly polarized Raman spectroscopy with resonant first-principles theory.

## B. References

Record checks: the reference list's 51 DOI or arXiv links (from the PDF's hyperlinks) were looked up with `verify_citations.py`; all resolve. Notices: one publisher correction (doi:10.1038/s41567-022-01915-2) [C-010] on Ref. 20 (Ishito et al., Nat. Phys. 19, 35), restoring symbols missing from Methods equations; no claim leans on the corrected equations. Books and non-DOI items not checked.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 48 Tsunetsugu, Kusunose | theoretical basis for T splitting, E non-splitting | IV | matches | none | high |
| 9 Watanabe et al. 2025 | Stokes/anti-Stokes parity; odd/even parity | III B, IV | matches | none | high |
| 10 Watanabe et al. 2026 | resonant origin, mirror criterion | IV | matches | none | high |
| 25 Xu et al. | n, κ at 785 nm (sets q) | III C, S1 | matches | none | high |
| 53 Miao et al. | spin-1 node observed; precision comparison | IV | matches | none | medium |
| 52 Zhang et al. | spin-1 nodes predicted | IV | matches | none | medium |
| 8 Suganuma et al. | octupolar analysis analogue | IV | matches | none | medium |
| 44 Racu et al. | previous frequencies | Table II | matches | none | medium |

Background, low priority (all resolve): [1]–[7], [11]–[24], [26]–[31], [33]–[43], [45]–[47], [49]–[51], [54]–[56].

Incomplete citations: Ref. 8 is given as "Phys. Rev. B (2026)" with no volume or article number; no placeholder citations.

Uncited work: none that a reader would specifically expect was found by a web search for circular-Raman studies of B20 compounds.
