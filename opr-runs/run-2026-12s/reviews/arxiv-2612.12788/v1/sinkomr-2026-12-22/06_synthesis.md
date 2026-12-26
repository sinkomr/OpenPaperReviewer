# Review of "High-Field Odd-Parity Superconductivity in the Locally Noncentrosymmetric Superconductor CeRh2As2"

| | |
|---|---|
| Paper | arXiv:2612.12788v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 75As NMR on CeRh2As2 up to 10 T with the field along c. The superconducting Knight-shift reduction is clear at 1.2 and 4.5 T, smaller at 6 T and absent at 8 and 10 T. The authors read this as an even-to-odd parity transition, with the two parities coexisting between about 4 and 7 T because of antiferromagnetism. The data support a change in spin response somewhere between 6 and 8 T that fits an odd-parity state at high field. They do not show a change at the SC1-SC2 boundary near 4 T, where the reduction is the same on both sides. The high-field null is visible in the raw 8 T data, but it rests on one temperature series and one 10 T point, both from a second setup used only above 7 T.

**In plain language.** The material has two superconducting states as the magnetic field is raised. The paper uses a nuclear probe of the electrons' spins to tell them apart. It does see the spin signal change at high field, but not where the two states change over, so the interpretation is promising rather than settled.

## 2. What the paper establishes

- Superconductivity with a transition near 4 T between two phases, and Phase I signatures in ac susceptibility (A-01, A-02).
- Static antiferromagnetic order at 4.5 T and none at 8 T, with an internal field near 25 mT at low field (B-01, B-02, B-03).
- A Knight-shift reduction below TSC at 1.2 and 4.5 T, unchanged across H* within error (C-02, C-05).
- A Pauli-field estimate that reproduces (about 3.9 T), supporting a singlet-like SC1 and excluding a conventional singlet for SC2 (D-02, D-03, D-04).
- No Knight-shift reduction below TSC at 8 T: K(As1) is flat there in Fig. 2F (C-03).
- Negligible diamagnetic shift, a sound argument that the internal field does not move the As(1) line downward, and heating tests at three fields (C-08, C-09; part of C-11).
- Consistency of a near-zero high-field shift with the odd-parity prediction of the cited theory (D-01, D-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The change in spin susceptibility is not at the parity transition and is not yet definitive (D-05, D-13)

Delta K is -0.078±0.027% at 1.2 T and -0.072±0.024% at 4.5 T, on opposite sides of H* (Fig. 3B), so the data do not distinguish SC1 from SC2. The near-zero values start at 8 T, where the magnetic order has ended and the experiment has moved to setup 2 (misalignment 7.3 deg against 1.6 deg). An earlier study by the same authors (ref. 17) concluded from data to 5 T that both phases are spin-singlet [C-002]. "Definitive" is stronger than one temperature series at 8 T and one point at 10 T allow. A same-setup scan of Delta K from 4 to 10 T with stated subtractions would resolve this.

#### I-2: Coexistence, and its link to antiferromagnetism, are one reading among several (D-07, D-08)

At 4.5 T the reduction is as large as in SC1, so no odd-parity fraction is measured there, and 6 T is only 1.5 sigma from zero. Coexistence theories [C-006, C-007] show it is possible, not that it occurs here. The paper states that early-stage crystals had no antiferromagnetism above 4 T, and the earlier measurements on them (ref. 17) saw a reduction at 4.5 T [C-002]; this counts against the antiferromagnetic origin of the mixing. A comparison of crystals with and without the order, measured the same way, would test it.

#### I-3: The magnetic order is not shown to originate from Phase I (B-05)

The end of the antiferromagnetic order is bracketed only between 6 and 8 T (Fig. 3A). Its agreement with a Phase I field near 7 T supports a link, not an origin.

## 4. Minor and cosmetic points

- B-04: "about 7 T" is interpolated; no H_int point between 6 and 8 T.
- B-10: ref. 23 argues that field-induced quantum critical points are not the source of the non-Fermi-liquid behaviour [C-004]; it does not support one near 4.5 T, and three fields cannot locate one.
- B-09: no Curie-Weiss fit; at 8 T the 1/T2 maximum is above TSC.
- B-08: field-induced slowing is not tested without zero-field 1/T2.
- B-06: homogeneity is documented elsewhere and its effect is inferred.
- C-04: show the 10 T spectra and K(T).
- C-06: 4.5 and 6 T do not differ significantly.
- C-07: the Volovik square-root form is only marginally excluded at 8 T.
- C-10: the onset argument does not exclude a magnetic contribution. Broadening from T0 reflects fluctuations; static order sets in at TN, which ref. 19 places at essentially TSC [C-003]. The line-position argument (C-09) stands without it.
- C-11: no heating test at 6 or 10 T.
- D-10: "not anticipated by existing theory" conflicts with refs. 33 and 34 cited later.
- A-04, A-05: overlap with literature T0 is limited to low field; only one field sweep is shown.
- E-02: data reach 10 T of about 13 T.
- A-03, E-01: could not be evaluated.
- Notes on supported claims: the normal-state slopes in Eq. (1) are not given and the 8 T error bar appears not to include their uncertainty (C-03); ref. 17's values differ partly because it subtracted no normal-state trend, which is worth stating (D-09) [C-002].
- The fit at 4.5 T places the split As(2) centroid about 0.07 MHz below its normal position, far more than its hyperfine coupling suggests (methods Topic 4).
- Cosmetic: p. S3 lists "As(1)" twice for two NQR frequencies; "early-state sample" on p. 8; the dimensional conversion to volume susceptibility is omitted in the HP formula; "Materials and methods" appears as reference 26.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

References 2, 4, 17, 18, 19, 31, 32, 33 and 34 support the uses checked, as read in arXiv versions. Reference 23 does not support the quantum-critical-point suggestion. References 12, 16, 21, 24, 27 and 28 were not opened (unverified); 24 supplies the hyperfine couplings used in D-02 and D-04 [C-015], and 27 and 28 underlie the paper's Volovik comparison [C-016, C-017].

## 7. Methods

Sound: two-site NMR with field calibration, immersion cooling, explicit RF-heating tests and a diamagnetic estimate. Gaps: unstated normal-state slopes and uncertainty definitions; setup change at the field where the effect appears; no heating test at 6 or 10 T; an unexplained As(2) centroid in the three-Gaussian fit; data not yet released.

## 8. What would settle the open questions

1. Delta K at 4, 5, 6, 7 and 8 T in one setup with stated slopes (with item 2, this resolves the main issues).
2. 6 T or 8 T measured in both setups.
3. K(T) above 0.8 K at 8 and 10 T, with 10 T spectra and heating test.
4. Crystals with and without antiferromagnetism compared at 4.5-6 T.
5. Fit parameters and residuals for the split spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-05: susceptibility distinguishes even low-field and odd high-field states | established in part |
| D-03: SC1 is even-parity singlet-like | established |
| C-02: extra reduction at 1.2 and 4.5 T | established |
| C-03: no reduction at 8 T | established |
| D-07: region of coexisting components | established in part |
| D-08: coexistence likely tied to AFM | established in part |
| D-13: definitive evidence for a parity transition | established in part |
| B-05: AFM originates from phase I | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SC transition at 4 T | 1 | Supported | none | High |
| A-02 | T0 kink in susceptibility | 1 | Supported | none | Medium |
| A-03 | No earlier T0 signature; sample quality | 2 | Cannot Evaluate | Minor | Low |
| A-04 | Agreement with specific-heat T0 | 2 | Partially Supported | Minor | Medium |
| A-05 | Phase I persists to 7 T | 2 | Partially Supported | Minor | Medium |
| B-01 | Internal field 25 mT along c | 2 | Supported | none | Medium |
| B-02 | AFM persists at 4.5 T | 2 | Supported | none | High |
| B-03 | No AFM at 8 T | 1 | Supported | none | Medium |
| B-04 | AFM critical field about 7 T | 2 | Partially Supported | Minor | High |
| B-05 | AFM originates from phase I | 3 | Partially Supported | Major | Medium |
| B-06 | Sample homogeneity explains robustness | 2 | Partially Supported | Minor | Medium |
| B-07 | 1/T2 tracks phase I at 1.2 T | 2 | Supported | none | Medium |
| B-08 | Fluctuations slowed by field | 2 | Partially Supported | Minor | Medium |
| B-09 | Curie-Weiss-like divergence | 2 | Partially Supported | Minor | Medium |
| B-10 | Quantum critical point near 4.5 T | 3 | Unsupported | Minor | Medium |
| B-11 | AFM fluctuations from As(2) | 2 | Supported | none | Medium |
| C-01 | Normal-state K decreases on cooling | 1 | Supported | none | Medium |
| C-02 | Reduction at 1.2 and 4.5 T | 2 | Supported | none | Medium |
| C-03 | No reduction at 8 T | 2 | Supported | none | Medium |
| C-04 | No reduction at 10 T | 2 | Partially Supported | Minor | Medium |
| C-05 | No anomaly across H* | 2 | Supported | none | High |
| C-06 | Progressive suppression above H* | 2 | Partially Supported | Minor | High |
| C-07 | Differs from Volovik effect | 2 | Partially Supported | Minor | Medium |
| C-08 | Diamagnetic shift negligible | 1 | Supported | none | High |
| C-09 | Internal field does not cause shift | 2 | Supported | none | Medium |
| C-10 | Separate onsets exclude AFM origin | 2 | Unsupported | Minor | High |
| C-11 | RF power preserves superconductivity | 1 | Partially Supported | Minor | Medium |
| C-12 | Misalignment angles | 1 | Supported | none | Medium |
| D-01 | Maruyama susceptibility prediction | 1 | Supported | none | High |
| D-02 | Pauli estimate in SC1 | 2 | Supported | none | Medium |
| D-03 | SC1 is even-parity singlet-like | 2 | Supported | none | Medium |
| D-04 | SC2 not conventional singlet | 2 | Supported | none | High |
| D-05 | Parity of the two states | 3 | Partially Supported | Major | High |
| D-06 | 8 T consistent with odd parity | 2 | Supported | none | Medium |
| D-07 | Coexisting even and odd components | 3 | Partially Supported | Major | High |
| D-08 | Coexistence tied to AFM | 3 | Partially Supported | Major | Medium |
| D-09 | Trends match earlier results | 2 | Supported | none | Medium |
| D-10 | Not anticipated by theory | 2 | Partially Supported | Minor | High |
| D-11 | d-vector rotation needs unusual texture | 2 | Supported | none | Medium |
| D-12 | Coexistence proposed by theory | 1 | Supported | none | Medium |
| D-13 | Definitive evidence | 3 | Partially Supported | Major | High |
| E-01 | Only known example | 2 | Cannot Evaluate | Minor | Low |
| E-02 | Full high-field regime accessed | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | ref. 2, arXiv:1111.4293 | full_text | confirmed |
| C-002 | ref. 17, arXiv:2304.10032 | full_text | confirmed |
| C-003 | ref. 19, arXiv:2607.18686 | full_text | confirmed |
| C-004 | ref. 23, arXiv:2409.11894 | full_text | confirmed |
| C-005 | ref. 31, arXiv:2106.02698 | full_text | corrected |
| C-006 | ref. 33, arXiv:2405.13507 | full_text | confirmed |
| C-007 | ref. 34, arXiv:2506.08097 | full_text | confirmed |
| C-008 | ref. 4, arXiv:2101.09522 | full_text | confirmed |
| C-009 | ref. 10, arXiv:2301.09151 | full_text | confirmed |
| C-010 | ref. 32, arXiv:2510.24289 | full_text | confirmed |
| C-011 | ref. 18, arXiv:2412.10148 | full_text | confirmed |
| C-012 | ref. 12 | none | unverified |
| C-013 | ref. 16 | none | unverified |
| C-014 | ref. 21 | none | unverified |
| C-015 | ref. 24 | none | unverified |
| C-016 | ref. 27 | none | unverified |
| C-017 | ref. 28 | none | unverified |

## Appendix C: Limits of this review

- Sources were read as arXiv versions, and only the passages that bear on their use; published versions were not opened. The published version of ref. 17 was blocked by the network policy, so its values may differ in print.
- Refs. 12, 16, 21, 24, 27 and 28 were not opened, and other background references were not checked. The hyperfine couplings (ref. 24) and Hc (ref. 4; not found in its arXiv text) are taken as the paper gives them.
- Values read from figures carry reading uncertainties of about 0.001% in K and 0.01 MHz in peak position.
- No raw data are available.
