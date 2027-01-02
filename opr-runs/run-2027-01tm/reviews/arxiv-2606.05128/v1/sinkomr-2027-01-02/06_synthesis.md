# Review of "Quantum Hall effect in vacancy-engineered β-Ag2Te"

| | |
|---|---|
| Paper | arXiv:2606.05128v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification: | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that depositing Te on MBE-grown β-Ag2Te films tunes the electron density over about two decades and into p-type, and that the low-density films show a ν = 1 quantum Hall state. Those two results stand on the data shown. The claim that Landau-level energies collapse onto the massless Dirac law does not (D-03): the four dotted curves in Fig. 4(f) grow as about B^0.7, not √B, and correspond to a Fermi velocity that rises from 3.2 to 4.8×10^5 m/s with energy, while the data points are placed using each film's own velocity. The paper's Fig. 4(b) likewise gives a cyclotron mass growing as n^0.2, not n^0.5. The odd filling sequence still supports two Dirac-like surface channels, but not a massless linear dispersion. Surface-dominated, high-mobility films are shown in a narrow Te-cap window.

**In plain language.** The films show a clean quantum Hall effect, a real and useful result. The paper also says its electrons behave exactly like massless particles. The graph offered for this uses guide curves that do not follow the stated formula, and other data in the paper show the simple massless rule does not hold.

## 2. What the paper establishes

- A room-temperature Te deposition changes lattice spacing (A-02) and electron density across a large series grown by one recipe, reversing the Hall sign at high dose, without a gate (B-01, B-02).
- Films at 11–12 min show a fully developed ν = 1 state with Ryx = h/e² and Rxx zero at plot resolution (C-01, C-02); the QHE weakens at 13 min and is gone at 15 min (C-09).
- The 11–12 min films are high-mobility films with dominant surface transport, as the abstract says (E-01).
- The 8-min film analysis (m = 0.061 m0, τq = 96 fs) is internally consistent (C-04, C-06); oscillations follow the perpendicular field (C-07).
- Odd filling values support two decoupled surface channels (D-10).
- Also supported: A-03, A-05, B-08, D-07, E-04 (literature values not checked).

The size of the film series, and showing all of it in Figs. 1, 2(e) and 4, is a strength: it is what made the checks below possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The Dirac Landau-level collapse is not shown (D-03, D-04)

Eq. (1) is E_N = v_F √(2eℏNB). Read from the PDF's vector paths and fitted over 1–14 T, the four curves labelled N = 1–4 follow E ∝ B^0.66, 0.73, 0.74 and 0.75. Each point on any of them satisfies Eq. (1) only with v_F = 3.2×10^5 m/s at 25 meV, 3.9 at 50 meV and 4.8 at 90 meV. At N = 4 the drawn curve is at 36 meV at 2 T and 94 meV at 7 T, against 41 and 77 meV for a constant 4.0×10^5 m/s. Neither text nor caption says v_F varies.

The points are placed with E = 2ℏeB_F/m_eff from the same film, and a plateau ν sits near B = 2B_F/ν. That gives E² ≈ ℏe v_F² ν B for any band, so the "collapse" with film-specific velocities tests the ν assignment, not the dispersion (νB/2B_F averages 1.07–1.18, up to 1.47). The points themselves, one ν at a time, grow as B^0.72 to B^0.89; with any single v_F from 3.5 to 4.3×10^5 m/s fewer than half fall between their assigned curves.

Resolution: redraw with one v_F and show the residuals, or state v_F(E) and withdraw the √(BN) conclusion.

### 3.2 Major

#### I-2: A massless linear dispersion is not established (D-02, D-05)

Fig. 4(b) gives m_eff ∝ n^(0.19 ± 0.01): the mass doubles where √n requires a factor of 5.4 (the √n test is the usual one, [C-002]). Plotted against B_F, which leaves out non-oscillating carriers, the exponent is still only about 0.23. The per-film v_F runs from 3.0 to 5.7×10^5 m/s. What survives: two Dirac-like channels whose effective velocity rises with density. A fan-diagram intercept, and m² against n with a tested zero intercept, would settle it.

#### I-3: The defect mechanism and generality are inferred, not measured (A-04, E-02)

No composition or defect measurement appears in the main text; Notes S1 and S2, cited for it, were not available. Charge transfer to residual Te or microstructural change are not excluded. The claim of a versatile, stoichiometry-driven route rests on one material on one substrate.

## 4. Minor and cosmetic points

- A-01: 21–29° window cannot show the film is single phase.
- A-06: "half the thinnest previously measured" cannot be checked without the supplement of [45] (Cannot Evaluate).
- B-03: Ryx is not "strictly linear" at 8–11 min over the plotted range.
- B-04: low-density power law not defined.
- B-05: the paper's cited review [C-001] gives density-independent conductivity for short-range disorder (µ ∝ 1/n) and constant µ for screened charged impurities; n^-0.5 is neither alone, and [48] [C-006] does not supply it.
- B-06: the low-density points do not define µ ∝ n, and it is not shown to follow from puddle transport.
- B-07: the self-regulation mechanism rests on Note S2, not supplied (Cannot Evaluate).
- D-01: B_F is roughly linear in n only below about 4×10^12 cm^-2 and flat near 50 T above it.
- D-06: "negligible" bulk conduction at lowest density is shown to about 20 % (six ν = 1 points, 0.80–1.12); state the plateau-field rule. Elsewhere 2eB_F/h is 40–85 % of the Hall density (below 4×10^12 cm^-2).
- E-03: the abstract of [32] reports quantum Hall plateau steps of e²/h [C-005]; say what was not quantized there (Cannot Evaluate).
- C-03: about 30 % of the 8-min film's Hall density is outside the oscillating pocket.
- C-05: v_F should be 4.3×10^5 m/s, not 4.0×10^5; 65 meV follows from 4.3.
- C-08: the 5-min plateau is about 7 % below h/5e².
- D-08: the Dirac point's position in the gap is not established.
- D-09: τq saturates below about 10^12 cm^-2.
- E-05: "rarely achieved" has no stated basis.
- E-06: run-to-run spread up to about two at fixed cap time.
- Cosmetic: guide lines called solid are dashed; tie lines called dashed are dotted; Fig. 2(e) legend shows a triangle for [8] where a square is plotted; [30] duplicates [36]; [53] lacks a year; ν = 1 is absent from Fig. 4(f).

## 6. References

[5] supports its use. [49] does not support the n^-0.5 attribution, and [48] (searched) states no such law. [32] could not be judged for the quantization statement (abstract only). [45] (preprint) gives a 29 nm film; its thickness series was not read. References [6–9], whose data points E-04 compares with, were checked as records only (unverified [C-007] [C-008] [C-009] [C-010]); background references were not checked.

## 7. Methods

Growth gives reproducible trends over many films; composition is not measured. Quantum Hall traces are clear; fit ranges, geometry factors, plateau-field rule and uncertainties are missing. The LK analysis of the 8-min film is consistent. The Fig. 4 analysis builds energies from the quantities it is meant to test. No data statement.

## 8. What would settle the open questions

1. (Smallest set for the Critical finding) Fig. 4(f) with one v_F, and the residuals.
2. m² against n (or B_F) with uncertainties, and Landau-fan intercepts.
3. A gated device, measuring m(n) and the ν = 1 state on one film.
4. Composition depth profiles against cap time.
5. Two-channel fits giving the bulk fraction against cap time.
6. A per-film data table and the supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Te step suppresses donor defects | established in part |
| B-01: gate-free tuning through neutrality | established |
| C-01: fully developed ν = 1 state | established |
| C-02: dissipationless QHE of Dirac surface states | established |
| D-03: collapse onto Dirac Landau levels | contradicted |
| D-05: evidence for massless Dirac dispersion | established in part |
| E-01: high-mobility, surface-dominated films | established |
| E-02: versatile gate-free route | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-phase films | 1 | Partially Supported | Minor | High |
| A-02 | Lattice dilation | 1 | Supported | none | High |
| A-03 | Te moves composition off Te-deficiency | 1 | Supported | none | Medium |
| A-04 | Te step removes donor defects | 2 | Partially Supported | Major | Medium |
| A-05 | Film thickness 13–15 nm | 1 | Supported | none | Medium |
| A-06 | Half the thinnest previously measured | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Gate-free tuning through neutrality | 2 | Supported | none | High |
| B-02 | One series tuned by cap time only | 1 | Supported | none | High |
| B-03 | Hall response becomes linear | 1 | Partially Supported | Minor | High |
| B-04 | Mobility maximum and power-law branches | 1 | Partially Supported | Minor | Medium |
| B-05 | n^-0.5 as short-range Dirac exponent | 2 | Contradicted | Minor | High |
| B-06 | µ ∝ n as puddle signature | 2 | Unsupported | Minor | Medium |
| B-07 | Self-regulating mechanism | 2 | Cannot Evaluate | Minor | Medium |
| B-08 | p-type films lack oscillations | 1 | Supported | none | Medium |
| C-01 | Fully developed ν = 1 state | 2 | Supported | none | High |
| C-02 | Dissipationless QHE of Dirac surface states | 2 | Supported | none | Medium |
| C-03 | Single SdH frequency | 1 | Partially Supported | Minor | High |
| C-04 | Cyclotron mass 0.061 m0 | 1 | Supported | none | Medium |
| C-05 | v_F and Fermi energy of the 8-min film | 1 | Contradicted | Minor | High |
| C-06 | Quantum lifetime and short-range disorder | 1 | Supported | none | Medium |
| C-07 | Two-dimensional Fermi surface | 1 | Supported | none | Medium |
| C-08 | Quantized Hall response for 5–11 min | 1 | Partially Supported | Minor | High |
| C-09 | QHE weakens at 13 min and is gone at 15 min | 1 | Supported | none | High |
| D-01 | B_F linear in n2D | 2 | Partially Supported | Minor | High |
| D-02 | √n scaling of mass and Fermi energy | 2 | Contradicted | Major | High |
| D-03 | Collapse onto Dirac Landau levels | 2 | Contradicted | Critical | High |
| D-04 | ν = 3, 5, 7 between levels as two surfaces require | 2 | Partially Supported | Major | High |
| D-05 | Massless Dirac dispersion of both surfaces | 2 | Partially Supported | Major | Medium |
| D-06 | Surface carriers only at lowest density | 2 | Partially Supported | Minor | Medium |
| D-07 | Bulk channel at higher density | 1 | Supported | none | High |
| D-08 | Threshold for Fermi level in the gap | 2 | Unsupported | Minor | Medium |
| D-09 | Quantum lifetime trend | 1 | Partially Supported | Minor | High |
| D-10 | Odd filling sequence and decoupled surfaces | 2 | Supported | none | Medium |
| E-01 | High mobility films with dominant surface transport | 2 | Supported | none | Medium |
| E-02 | Versatile gate-free route | 2 | Partially Supported | Major | Medium |
| E-03 | Prior work could not fully quantize | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | Competitive with optimized TI films | 2 | Supported | none | Low |
| E-05 | Rarely achieved combination | 2 | Unsupported | Minor | Low |
| E-06 | Precise control of chemical potential | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Das Sarma et al., RMP 83, 407 (preprint) | full_text | confirmed |
| C-002 | Novoselov et al., Nature 438, 197 (preprint) | full_text | confirmed |
| C-003 | Yoshimi et al., Nat. Commun. 6, 6627 (preprint) | full_text | confirmed |
| C-004 | Takegawa et al., APL 128, 151903 (preprint) | full_text | confirmed |
| C-005 | Leng et al., Nano Lett. 23, 9026 | abstract | confirmed |
| C-006 | Hwang, Adam, Das Sarma, PRL 98, 186806 (preprint) | full_text | confirmed |
| C-007 | Koirala et al., Nano Lett. 15, 8245 | metadata | unverified |
| C-008 | Moon et al., Nano Lett. 18, 820 | metadata | unverified |
| C-009 | Salehi et al., Adv. Mater. 31, 1901091 | metadata | unverified |
| C-010 | Yoshimi et al., PRL 134, 176602 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Notes S1–S12 were not in the arXiv files; A-04, B-07 and others might be answered there.
- [32] was read as an abstract only; publisher closed, no open copy found by OpenAlex or arXiv title search; publisher page and supporting information returned 403.
- [45], [48], [49], [5] and the Novoselov benchmark were read as preprints; [48] and [49] by searching for the relevant passages.
- Most references were not opened, including the bulk defect-chemistry papers and gap values; citation verification is therefore partial.
- Figure values come from the PDF's vector paths or 600 dpi crops; no raw data are available.
