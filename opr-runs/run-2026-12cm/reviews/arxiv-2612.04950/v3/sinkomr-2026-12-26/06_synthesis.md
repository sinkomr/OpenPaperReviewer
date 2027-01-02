# Review of "Spin-state engineering of ambient superoxide centers in cobalt acetylacetonate matrices"

| | |
|---|---|
| Paper | arXiv:2612.04950v3 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that two simple preparations, a cobalt(II) acetylacetonate paste with 3 % H2O2 and Co(acac)3 hand-ground with zinc, give solids holding a Co(III)-bound superoxide radical that survives in air at room temperature for nearly a year. The spectra show S = 1/2 signals, and the ground product has a clear multiline pattern consistent with coupling to cobalt. The identification as superoxide is not established: no experiment varies or labels the oxygen, no product is characterized, and no control is run. The fitted g and 59Co values are broadly compatible with reported Co(III)-superoxo species but do not single one out. Variable-temperature and long-term results are asserted without data, and the comparison of intensity between routes has no numbers.

**In plain language.** The authors made two powders that give a magnetic-resonance signal, which shows that they contain unpaired electrons. The paper does not show that these electrons sit on an oxygen molecule held by cobalt, which is its main point. It also says the signal lasts for almost a year, but does not show those measurements.

## 2. What the paper establishes

- Both preparations give solids with an EPR signal at 295 K. The wet product shows a narrow line and weak broader structure at 2 mW (B-01).
- The ground product lacks the narrow line and shows a multiline pattern with spacings of 15 to 20 G, consistent with one 59Co nucleus, though not all eight lines are resolved (C-01, C-02).
- Raising the power from 2 to 20 mW changes the weight of the broad structure relative to the narrow line by a factor of about 1.4 to 1.7 (B-03).
- A powder model with the printed parameters reproduces the plotted simulation and the overall envelope of the experiment (C-04). Printing the full parameter set made this check possible.
- The recipes, reagent purities and main spectrometer settings are stated clearly.
- The description of Co(acac)3 as a low-spin, coordinatively saturated complex is standard (E-02).

## 3. Main problems

### 3.1 Critical

#### I-1: The species is not shown to be Co(III)-superoxide (E-01, F-02)

The assignment rests on X-band powder spectra. No preparation excludes O2, no 17O labelling or vibrational evidence of an O–O unit is given, and neither solid is characterized. In the authors' favour, g values near 2.0 and a small 59Co coupling are described as distinctive of Co(III)-superoxo species [C-002], and the fitted mean coupling (about 30 MHz) is in the range given for end-on ones (below 45 MHz) [C-001]. That makes the assignment plausible, not shown. Ligand radicals, other cobalt-coupled species, surface species on Zn or ZnO and reagent impurities are not tested. Preparations under N2 and under 17O2 would decide it.

#### I-2: Neither formation mechanism is tested (A-03, E-03)

For the wet route, only the final dried solid is measured; nothing follows the reaction or shows that heating traps an intermediate. Eq. (1) ends in Co(acac)3 without a source for its third ligand. For the ground route, neither Co(II) nor Zn(acac)2 nor any consumption of reagent is detected, no Zn-free grinding is reported, and Zn is used in twofold excess over Eq. (2).

#### I-3: The higher intensity and the "blueprint" have no quantitative basis (C-03, F-01)

No double integral, spin count, mass or gain is given, and Figs. 1 and 3 have no intensity axis, so "higher integrated intensity" and "high-density" cannot be checked. Spins per gram for both routes would resolve this.

### 3.2 Major

#### I-4: The temperature and one-year results are not shown (D-01, D-02, D-04)

Invariance of g and A from 295 to 30 K is "data not shown", and no long-term spectra or intensities appear. These carry the rigid-limit and stability claims in the abstract and conclusions. They may well be correct; they cannot be judged.

#### I-5: The octet is less resolved than described (B-04, C-01, C-02)

In the 20 mW trace of Fig. 1 the narrow line is still about 12 to 30 times larger than the broad features, so the cobalt signal does not dominate. Two of the eight marked positions, 3452 and 3467 G, show no visible line, and the marked spacings run from 15 to 23 G. In Fig. 3 about seven maxima are visible, with a gap between 3520 and 3562 G (only a shoulder near 3535 G). The narrow line is absent from the ground product, but purity beyond that is not tested.

![Fig. 1 of the paper, lower part](figures/fig1_power.png)

*Compare the dots at the two lowest fields with the lower trace, and the size of the central line with everything else. From Fig. 1 of Harris et al., arXiv:2612.04950v3; cropped, with no other change.*

#### I-6: The simulation does not pin down the parameters or the species (C-04, C-05)

A first-order calculation from the printed parameters matches the plotted simulation to 2.5 % rms of peak to peak and the experiment to 7.6 %. Setting Axx = Azz = 10 MHz in place of 20 improves the latter to 5.7 %. The fit uses a gzz strain of 0.05 (about 88 G), far more than the whole g anisotropy, so g values quoted to four decimals are not determined at that level. No uncertainties are given. A second microwave frequency and a fit with residuals and error estimates are needed.

#### I-7: The host, the coordination argument and the cryogenic premise (A-01, A-04, B-06)

The solid is called a Co(acac)3 lattice without any phase identification; in the wet route the ligand supplied allows at most two thirds of the cobalt to become Co(acac)3, and the H2O2 can oxidise at most 12 % of it. Saturation behaviour at two powers cannot show inner-sphere coordination. The premise that Co(III)-superoxo species have been observable only at 77 K or below conflicts with a 2024 report of a mononuclear side-on Co(III)-superoxide stable at room temperature with room-temperature EPR [C-001]. The paper proposes an end-on adduct, and no stable end-on example was opened.

#### I-8: Most of the explanation for the dry route's advantage is untested (D-06)

The dry product, made without H2O2, lacks the narrow line of the wet product. No g-strain is fitted and no T1 measured for the wet product, so the elimination of "solvent-induced g-strain" and "fast spin-lattice relaxation pathways" is not shown. Matched simulations of both spectra and pulsed T1 would test it.

## 4. Minor and cosmetic points

- A-02: the H2O2 used can release at most about 0.044 mmol O2; "O2-supersaturated" is not measured.
- B-02, B-05: the hydroxyl-radical origin of the narrow line and the relaxation mechanism are asserted.
- C-06: the in-plane g-strains have no effect on the fit, so no structural conclusion follows.
- D-03 (not evaluable): broadening on cooling is not shown; "librational averaging" sits uneasily with a "strictly" rigid centre.
- D-05, E-04 to E-07: the phonon explanation, driving force, diluent role, geometry and barriers are not measured or computed.
- Fig. 2 has no energy values; its O2-dissociation branch starts at the barrier before binding, not at the adduct.
- The Fig. 3 caption calls the orange simulation "red".
- The arXiv listing abstract is worded differently from the PDF abstract.

## 6. References

No paper reference could be read in full. Refs. [7] and [8], the support for the cryogenic restriction, were reached only as records [C-004, C-005]. Ref. [2] was read as an abstract, which concerns spin coherence of a vanadyl complex and not radical recombination; it could not be judged in full [C-003]. All records with identifiers matched. The review brings in two sources on Co(III)-superoxo species [C-001, C-002].

## 7. Methods

Recipes and spectrometer settings are reported clearly, and the simulation parameters are complete. Gaps: product identification; blanks and O2 controls; only two powers; no spin quantitation or field standard; no fit residuals or uncertainties; temperature and time data not shown; one preparation per route shown; data only on request.

## 8. What would settle the open questions

The first three form the smallest set that would resolve the Critical findings.

1. Both preparations under N2 and under 17O2, with a Zn-free and a peroxide-free control.
2. Characterization of both solids (XRD, IR including the O–O region, elemental analysis).
3. Spins per gram for both routes against a standard.
4. Q-band or higher-field spectra with a global fit and uncertainties.
5. The temperature series and intensity against storage time.
6. A power series and pulsed T1.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: ambient-stable superoxide centres by two routes | not established |
| A-03: intermediate captured by thermal crystallization | not established |
| A-04: capture within a Co(acac)3 lattice | established in part |
| E-03: Zn reduces Co(acac)3 to O2-binding Co(II) | not established |
| C-01: 59Co octet resolved | established in part |
| B-04: power filtering exposes the octet | established in part |
| C-02: no secondary defects, standalone spectrum | established in part |
| C-03: higher integrated intensity | not established |
| D-06: defects, g-strain and fast relaxation eliminated | established in part |
| C-04: simulation confirms the species | established in part |
| D-01: g and A invariant 295–30 K | not established |
| D-02: static rigid limit at 295 K | not established |
| D-04: no decay over nearly a year | not established |
| F-01: blueprint for high-density centres | not established |
| F-02: cryogenic barrier overcome | not established |

For D-01, D-02 and D-04 "not established" means the data are not shown, not that they disagree.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Co(III)-O-O only at ≤77 K | 1 | Contradicted | Major | Medium |
| A-02 | O2 supersaturation | 1 | Unsupported | Minor | High |
| A-03 | intermediate captured by heating | 2 | Unsupported | Critical | High |
| A-04 | Co(acac)3 host | 2 | Partially Supported | Major | High |
| B-01 | composite signal | 1 | Supported |  | High |
| B-02 | HO• defect | 2 | Unsupported | Minor | High |
| B-03 | selective attenuation | 1 | Partially Supported | Minor | Medium |
| B-04 | octet exposed | 1 | Partially Supported | Major | High |
| B-05 | SOC resists saturation | 2 | Unsupported | Minor | Medium |
| B-06 | inner-sphere confirmed | 2 | Unsupported | Major | High |
| C-01 | 59Co octet resolved | 1 | Partially Supported | Major | Medium |
| C-02 | pristine spectrum | 1 | Partially Supported | Major | Medium |
| C-03 | higher intensity | 2 | Unsupported | Critical | High |
| C-04 | simulation confirms species | 2 | Partially Supported | Major | Medium |
| C-05 | g and A values | 2 | Unsupported | Major | Medium |
| C-06 | strain shows confinement | 2 | Unsupported | Minor | Medium |
| D-01 | g, A invariant | 2 | Cannot Evaluate | Major | High |
| D-02 | static rigid limit | 2 | Cannot Evaluate | Major | High |
| D-03 | broadening on cooling | 2 | Cannot Evaluate | Minor | High |
| D-04 | no decay for a year | 2 | Cannot Evaluate | Major | High |
| D-05 | phonon damping | 2 | Unsupported | Minor | Medium |
| D-06 | g-strain, T1 eliminated | 2 | Partially Supported | Major | High |
| E-01 | superoxide trapped | 2 | Unsupported | Critical | Medium |
| E-02 | Co(acac)3 inert | 1 | Supported |  | Medium |
| E-03 | Zn reduction to Co(II) | 2 | Unsupported | Critical | High |
| E-04 | redox driving force | 1 | Unsupported | Minor | Low |
| E-05 | Zn(acac)2 diluent | 2 | Unsupported | Minor | High |
| E-06 | end-on geometry | 2 | Unsupported | Minor | Medium |
| E-07 | matrix barriers | 2 | Unsupported | Minor | High |
| F-01 | blueprint | 2 | Unsupported | Critical | High |
| F-02 | cryogenic barrier overcome | 2 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Schneider et al., J. Am. Chem. Soc. 146, 23998 (2024) | full_text | confirmed |
| C-002 | Kumar et al., J. Am. Chem. Soc. 141, 10984 (2019) | full_text | confirmed |
| C-003 | Atzori et al., J. Am. Chem. Soc. 138, 2154 (2016) | abstract | confirmed |
| C-004 | Jones et al., Chem. Rev. 79, 139 (1979) | metadata | unverified |
| C-005 | Smith and Pilbrow, Coord. Chem. Rev. 39, 295 (1981) | metadata | unverified |
| C-006 | Pilbrow, Transition Ion EPR (1990) | none | unverified |
| C-007 | Stoll and Schweiger, J. Magn. Reson. 178, 42 (2006) | metadata | unverified |

## Appendix C: Limits of this review

- Refs. [7], [8], [9] and [12] were not read; ref. [2] only as an abstract (its repository copies are on hosts this session cannot reach).
- EasySpin's documentation could not be opened, so the simulation check uses the reviewer's own conventions; its agreement with the plotted curve supports them.
- Spectra were digitized from the figure images; there are no intensity axes or raw data.
- Variable-temperature and long-term data are not available.
- C-001 and C-002 were read through a page-fetching helper whose own model the tool does not report; quotations are as that helper returned them.
- The literature search on Co(III)-superoxo EPR values was not exhaustive; two examples are used.
