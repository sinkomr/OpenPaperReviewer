# Review of "Tuning Superconductivity by Isovalent Antimony Substitution in PrFeAs(O,F)"

| | |
|---|---|
| Paper | arXiv:2607.03712v1 (journal reference on the listing: Physica B 740 (2026) 419025; published version not opened) |
| Notices on the paper | none found (arXiv listing and Crossref, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies polycrystalline PrFeAs1−xSbxO0.7F0.3 and reports that Tc falls slowly to x ≈ 0.3 and quickly beyond, with higher critical fields and vortex activation energies at moderate Sb and low Jc. The Tc trend, the rise in residual resistivity and the large drop in Jc stand. The 200–350 T fields are orbital-only extrapolations far above the Pauli limit. Two quantitative slips need correcting although the comparisons drawn from them largely survive: the activation energies are base-10 slopes (low by ln 10), and the critical-field slopes set a 0–9 T parent fit against low-field slopes for the Sb samples. The most important reason for caution is that the interpretive statements about homogeneity, pinning and an electronically tuned regime are not separated from granularity, second phases and an unverified Sb content.

**In plain language.** Swapping some arsenic for antimony makes this superconductor work up to a somewhat lower temperature, much lower when more than about 30 % is swapped. Some of the numbers computed from the measurements need to be redone. The explanations offered may be right but have not been tested.

## 2. What the paper establishes

- Tc onset falls from about 48 to 44 K up to x = 0.3 and then rapidly (C-01, C-02); zero-resistance and magnetic data agree on the direction.
- Residual resistivity rises and RRR falls strongly at high x (C-08, C-09).
- The parent Raman modes and near-linear resistivity to x = 0.3 (B-01, C-05); a single-step ZFC transition in Sb samples (E-01).
- Resistive activation energies of x = 0.15 and 0.3 exceed the parent's by about 1.2–1.4 times (D-09, D-11); paramagnetic effects should be large (D-06).
- Jc is about twenty times lower in the Sb samples (E-05).
- The Hc2 slope steepens with x when all samples are fitted over the same window (D-01).

Sound practice: full ρ(T,H) curves on equal axes, a shown Rietveld refinement, open reporting of impurity phases, and low-power multi-spot Raman.

## 3. Main problems

### 3.1 Critical

No Critical finding.

### 3.2 Major

#### I-1: The 200–350 T fields are orbital-limit extrapolations (D-03)

The data stop at 9 T and in the Sb samples Tc moves by less than 1 K at the 90 % criterion. The Pauli limit is about 81–88 T; with the Maki parameters implied (3.4 to about 6) a paramagnetically limited WHH estimate would be roughly 55–60 T. The body notes that one-band WHH is limited here; the abstract presents the numbers as enhanced Hc2. What stands: the low-field 90 % line steepens with Sb.

#### I-2: Homogeneity, weak links and pinning are not separated from granularity (C-12, E-03, E-04, D-10, E-06)

Sb samples show narrower resistive transitions, a single ZFC step and a larger resistive activation energy, but carry about twenty times less Jc than the parent. The paper reads the first set as improved intergranular coupling (pp. 13, 15) and the Jc loss as degraded connectivity (p. 15). Decoupled grains alone would give a single ZFC step. The ΔT comparison rests on one parent from another study whose 6 K width is above the roughly 3.5 K that study quotes for neighbouring F contents [C-001]. Resolution: absolute and AC susceptibility, microstructure, and a same-batch parent.

#### I-3: Sb incorporation and lattice expansion are established only partly (A-03, A-04, A-05)

c is 8.592, 8.597, 8.595, 8.595 Å for x = 0 to 0.2, unchanged within the bars; it rises only from 0.3. At x = 0.6 the paper reports about 26 % Fe–Sb phases, so not all Sb is in the 1111 lattice, and the EDX agreement offered against this is in a supplement not available. The low-x regime may therefore contain less Sb than nominal. Resolution: composition of the 1111 grains.

#### I-4: The causes named in the abstract and the crossover are not isolated (C-03, F-05)

Above x ≈ 0.3 residual resistivity rises and Tc falls; this is shown. Disorder, pnictogen height, actual Sb and F content and second phases all change together. No measurement shows that the low-x state is "electronically tuned".

#### I-5: Raman and DFT support less than stated (B-04, B-03, B-05)

The measured pnictogen-mode softening is under 2 cm⁻¹ to x = 0.3 and about 8 cm⁻¹ at x = 0.6, the latter a weak component in a multiphase sample. The large drop is a calculation for the unmade end member PrFeSbO, for which no computational method is given. Lattice expansion comes from XRD.

## 4. Minor and cosmetic points

- D-08: Activation energies are a factor ln 10 too small. Fig. 5a,b plot log10(ρ/ρ50K) against 1/T, and Fig. 5c equals those base-10 slopes (checked twice: 369 K against 370 K at 4 T, 283 K against 285 K at 6 T, x = 0.15). The paper's formula needs the natural logarithm, so U0 is about 2.30 times larger. The parent values from [28] carry the same factor [C-001], so the ratios (D-09) and exponents survive. Refit with ln ρ.
- D-02: The stated fall of the irreversibility slope from −1.3 to −0.9 and −1.1 T/K compares a 0–9 T fit for the parent with about 0–3 T slopes for the Sb samples. Fitted alike: −1.30, −1.41, −1.61 (0–9 T) or −1.05, −0.92, −1.08 (0–3 T). The pinning conclusion rests on U0, not on these slopes.
- D-01: The same mismatch affects Hc2: over 0–9 T about −6.2, −11, −20 T/K; over 0–3 T about −4.0, −6.7, −14 T/K. The increase with x holds, and is larger at x = 0.15 than the text says. State one window.
- D-04: Residual resistivity does rise at x = 0.3, but no mean free path links it to the larger extrapolated Hc2.
- F-03: Suppression at high Sb agrees with the cited studies, but [11] also reports Tc rising from 38 to 43 K at x = 0.1 in CeO0.9F0.1FeAs, and [12] notes that Sb raised Tc in La and Ce systems [C-002, C-003].
- A-01: Shown up to x = 0.6; x = 0.8 and 1.0 are only in the missing supplement and are described as heavily impure.
- A-02: The Rietveld fractions are in a supplementary table that was not available.
- A-06: The inset rises clearly only above x = 0.2.
- A-07: The cited source gives 3.978(68) and 8.607(193) Å, and this paper’s own Fig. 1c plots c ≈ 8.592 Å at x = 0.
- B-02: The Fe mode softens steadily; the As mode is flat to x = 0.15 and the Pr mode is not monotonic.
- B-06: No calculation or experiment separates the two effects, and the measured shifts are far below the end-member interpolation.
- B-07: The Fe mode shifts where c does not change (x ≤ 0.2), and only one composition lies above 0.3.
- C-04: These are tangent-construction values of two-stage curves; resistivity departs from normal several kelvin higher.
- C-06: At 300 K x = 0.15 and 0.3 are almost twice the parent value and higher than x = 0.4.
- C-07: The x = 0.8 and 1.0 data are only in the supplement.
- C-10: RRR at 0.15 is below the parent’s, and its residual and room-temperature resistivities are not lower.
- C-11: The plotted widths are as stated, but the 6 K starting point is one sample from another study and the trend is not monotonic.
- C-13: The preprint of [12] reports no transition widths; the published version was not opened.
- D-05: The arithmetic is right for the stated Hc2, but the values inherit its orbital-only, window-dependent character.
- D-07: The curves bend: slopes change by 10–35 % between windows, and no fitting window is given.
- D-12: A larger η means U0 falls faster with field; it does not by itself measure stronger pinning.
- E-02: x = 0.3 agrees; for 0.4 and 0.6 the onsets visible in Fig. 6a are near 29 and 22 K.
- F-01: No systematic literature search was made to test priority.
- F-02: The cited NMR study uses F-doped samples that already superconduct and attributes the Tc changes to spin fluctuations.
- F-04: No pnictogen height, bond angle or electronic-structure result is given, and the lattice hardly changes up to x = 0.2.
- F-06: The preprint of the Sm study reports no Raman and no vortex-dynamics measurements.
- Legends and captions write the formula as PrFeSbxAs1−x, PrFeAsxSb1−x, F0.7O0.3 and PrFe1−xSxAsO; these should be one consistent formula.

## 6. References

[28] supports the parent values except the lattice uncertainties [C-001]. [29] supports the Mn contrast [C-006]. [12] supports the Sm Tc and lattice comparison, not the width, phonon or vortex comparisons in its preprint [C-002]. [11] agrees on suppression at high Sb but reports a Tc increase at low Sb [C-003]. [25] does not show induction of superconductivity by P in undoped LaFeAsO [C-004]. [33] is a P/As theory applied to Sb [C-005]. Two-band behaviour of La-1111 is from [C-007]. The other references were not checked.

## 7. Methods

- Samples: XRD is shown and impurities are reported; grain-level composition is missing.
- In-field analysis: raw curves are good; fit windows (which differ between parent and Sb samples) and the logarithm base need correction.
- Magnetization: adequate for the Jc drop, not for homogeneity.
- Raman is well described; DFT has no methods.
- One pellet per composition and a parent from another study.
- Supplement and data are not posted.

## 8. What would settle the open questions

No finding is Critical. Most decisive first:

1. Composition of the 1111 grains at every x (I-3, I-4).
2. A same-batch parent with replicates, absolute and AC susceptibility, microstructure (I-2).
3. Pulsed-field data, or label the fields as orbital one-band estimates (I-1).
4. DFT methods, spectra at x = 0.4 (I-5).
5. Refit U0 with ln ρ, and Hc2 and Hirr with one stated window, publishing the tables (D-01, D-02, D-08).
6. Discuss the Ce and La Sb results (F-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: Abstract: Raman and DFT | established in part |
| C-01: Tc to x = 0.3 | established |
| C-02: Rapid suppression above 0.3 | established |
| C-03: Cause of suppression | established in part |
| D-03: Hc2 of 200–350 T | established in part |
| D-09: Higher activation energy | established |
| D-10: Stronger pinning | established in part |
| E-04: More homogeneous response | established in part |
| E-06: Jc and connectivity | established in part |
| F-05: Crossover | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Majority phase | 1 | Partially Supported | Minor | High |
| A-02 | Phase fractions | 1 | Cannot Evaluate | Minor | High |
| A-03 | Sb enters the lattice up to 0.6 | 2 | Partially Supported | Major | Medium |
| A-04 | EDX agreement | 2 | Cannot Evaluate | Major | High |
| A-05 | c-axis expansion | 1 | Partially Supported | Major | High |
| A-06 | Volume monotonic | 1 | Partially Supported | Minor | Medium |
| A-07 | Parent lattice constants | 1 | Contradicted | Minor | High |
| B-01 | Parent Raman modes | 1 | Supported | none | High |
| B-02 | Softening to x = 0.3 | 1 | Partially Supported | Minor | High |
| B-03 | Enhanced pnictogen softening above 0.3 | 2 | Partially Supported | Major | Medium |
| B-04 | Abstract: Raman and DFT | 2 | Partially Supported | Major | Medium |
| B-05 | DFT frequencies | 2 | Cannot Evaluate | Major | High |
| B-06 | Size and mass effects | 2 | Unsupported | Minor | Medium |
| B-07 | Two regimes | 2 | Unsupported | Minor | High |
| B-08 | Luminescence above 0.6 | 1 | Supported | none | Low |
| C-01 | Tc to x = 0.3 | 2 | Supported | none | High |
| C-02 | Rapid suppression above 0.3 | 2 | Supported | none | High |
| C-03 | Cause of suppression | 2 | Partially Supported | Major | Medium |
| C-04 | Tc at 0.4 and 0.6 | 1 | Partially Supported | Minor | Medium |
| C-05 | Linear resistivity to 0.3 | 1 | Supported | none | Medium |
| C-06 | Room-temperature resistivity trend | 1 | Contradicted | Minor | High |
| C-07 | No superconductivity above 0.6 | 1 | Cannot Evaluate | Minor | High |
| C-08 | Residual resistivity | 1 | Supported | none | Medium |
| C-09 | RRR drop | 1 | Supported | none | Medium |
| C-10 | RRR at 0.15 | 1 | Unsupported | Minor | High |
| C-11 | Width narrows | 1 | Partially Supported | Minor | Medium |
| C-12 | Width means homogeneity | 2 | Unsupported | Major | Medium |
| C-13 | Sm width comparison | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | Upper critical field slopes | 2 | Partially Supported | Minor | Medium |
| D-02 | Irreversibility slopes | 2 | Contradicted | Minor | High |
| D-03 | Hc2 of 200–350 T | 2 | Partially Supported | Major | High |
| D-04 | Dirty-limit interpretation | 2 | Unsupported | Minor | Medium |
| D-05 | Coherence lengths | 1 | Partially Supported | Minor | High |
| D-06 | Maki parameter | 1 | Supported | none | Medium |
| D-07 | TAFF linearity | 1 | Partially Supported | Minor | Medium |
| D-08 | Activation energy values | 2 | Contradicted | Minor | High |
| D-09 | Higher activation energy | 2 | Supported | none | Medium |
| D-10 | Stronger pinning | 2 | Partially Supported | Major | Medium |
| D-11 | x = 0.3 against 0.15 | 1 | Supported | none | High |
| D-12 | Field exponent and pinning | 2 | Unsupported | Minor | Medium |
| E-01 | ZFC transition shape | 1 | Supported | none | Medium |
| E-02 | Magnetic Tc values | 1 | Partially Supported | Minor | Medium |
| E-03 | Weak-link improvement | 2 | Unsupported | Major | Medium |
| E-04 | More homogeneous response | 2 | Partially Supported | Major | Medium |
| E-05 | Low Jc | 1 | Supported | none | High |
| E-06 | Jc and connectivity | 2 | Partially Supported | Major | Medium |
| F-01 | Novelty | 1 | Cannot Evaluate | Minor | Low |
| F-02 | P substitution in LaFeAsO | 1 | Unsupported | Minor | High |
| F-03 | Consistent with Sb-1111 literature | 2 | Partially Supported | Minor | Medium |
| F-04 | Electronic structure near optimum | 2 | Unsupported | Minor | Medium |
| F-05 | Crossover | 2 | Partially Supported | Major | Medium |
| F-06 | Sm comparison | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | arXiv:2602.07481 | full_text | confirmed |
| C-002 | arXiv:2311.13908 | full_text | confirmed |
| C-003 | doi:10.1088/0953-2048/24/12/125008 | abstract | confirmed |
| C-004 | arXiv:1402.5220 | full_text | confirmed |
| C-005 | arXiv:1501.06303 | full_text | confirmed |
| C-006 | arXiv:2604.21684 | full_text | confirmed |
| C-007 | arXiv:0804.0485 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1–S5 and Table ST1 were not available (A-02, A-04, C-07).
- The published version of the paper was not opened.
- [12], [28], [29] were read as preprints; [11] as an abstract only.
- Values from figures were digitised from the embedded raster images; slopes carry reading uncertainties of roughly 10 %, more for low-field chords, which also use 0 T points read from Fig. 4a,b and from Fig. 5a of [28].
- DFT could not be assessed. Novelty (F-01) was not tested. References not listed above were not checked.
