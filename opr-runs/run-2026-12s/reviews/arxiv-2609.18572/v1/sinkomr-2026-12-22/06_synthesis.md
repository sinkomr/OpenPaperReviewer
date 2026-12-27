# Review of "Layer-Dependent Vibrational and Optical Properties of Mo0.58W0.42Se2 Alloy"

| | |
|---|---|
| Paper | arXiv:2609.18572v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. Phase 7 was done in a fresh context. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures Raman, PL and reflectance contrast on exfoliated Mo0.58W0.42Se2 flakes labelled 1L to 9L. The main spectroscopic trends stand: a shear mode that follows the linear-chain model, the direct-to-indirect crossover, nearly constant A and B resonances and strongly redshifting C and D. The weaknesses are in the numbers and checks around them: parent-compound values in Table I are not in the cited sources, the AFM heights do not match the layer numbers, the DFT comparison for combination modes uses measured values, and Ks and µ⊥ are quoted more firmly than the data allow. The most important single item is Table I, because a reader would reuse those values.

**In plain language.** The authors shone light on very thin flakes of a mixed material and tracked how the signals change with thickness. The broad patterns are convincing. Several supporting numbers and comparisons need to be corrected before they are relied on.

## 2. What the paper establishes

- The shear mode is absent in 1L, appears from 2L on two branches, and follows the linear-chain model (C-03, C-04). The branch ratios also confirm the 2L-7L assignments (calculation in A-02).
- A1g blueshifts by about 2.4 cm-1 from 1L to 9L (C-01).
- Direct emission in 1L and a red-shifting indirect band from 2L, 1.46 to 1.21 eV (D-01, D-03, D-04).
- Four reflectance resonances; A and B nearly constant, C and D redshift by about 300-370 meV; RC and PL agree on A (E-01 to E-06).
- Composition x about 0.58 (A-01); first-order Raman modes agree with DFT (B-05, B-06, B-09); Ks between the parent values (C-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Table I parent values are not in the cited sources (F-01)

Table I is the paper's comparison with MoSe2 and WSe2. Its A and B energies cite a study of dark excitons in monolayer WSe2 [C-002], which contains no MoSe2 values and gives none of the four numbers; the two A values equal bulk-crystal fits in [C-003]. Its "monolayer" C and D values cite a study of bulk crystals [C-003] whose band-nesting energies are different (2.139 and 2.260 eV for Cκ, against 2.52 and 2.45 listed), and its MoSe2 E0 is 1.194 eV against 1.164 listed. The alloy's own measurements are unaffected. **Resolve:** give correct sources, temperature and thickness for every parent value.

#### I-2: The AFM data do not verify the layer numbers (A-02, A-03)

The measured steps grow by 1.09 nm per assigned layer (1.48 to 9.47 nm for 1L-8L), against 0.65-0.70 nm per layer from the paper's own lattice constant and layer thickness (calculation from SI Fig. S0.2). The shear-mode pattern independently supports 1L-7L, so most labels probably hold; 8L and 9L are nominal, and 9L has no AFM, although the Methods say thicknesses were determined by AFM. **Resolve:** calibrate the AFM scale or model the optical contrast.

#### I-3: The DFT agreement for combination modes is not a test (B-03, B-04)

Five "calculated" energies in Table II equal sums of measured energies (for example 2E2g = 588 = 2×294). Using the DFT fundamentals instead gives misses of up to 19 cm-1, not the stated maximum of 9. One row is also arithmetically wrong (541 − 551 printed as −1). First-order assignments survive. **Resolve:** recompute the column from DFT alone, with q-points.

#### I-4: The count of thirteen peaks (B-01)

No distinct peak is visible at the A1g+E2g2 label (551 cm-1) in any trace of Fig. 2. E1g, B2g2, A1g+ZA and A1g+LA are weak bumps in some thinner flakes and do not show in the 9L trace, for which Table II gives energies. About twelve features can be seen. **Resolve:** fitted positions and widths, with the flake used for each.

#### I-5: The force constant and its uncertainty (C-05)

Digitising Fig. 3d gives Ks = 2.88e19 (Stokes), 2.99e19 (anti-Stokes), 2.94e19 N m-3 (mean); the plotted fit line is 2.94e19. The quoted 2.996±0.015 is about 2 % higher than the plotted line, and the uncertainty omits the 0.2-0.8 cm-1 Stokes to anti-Stokes offset and the rounding of µ. The linear-chain description itself holds. **Resolve:** joint fit with a zero offset.

#### I-6: µ⊥ and the confinement model (D-05, D-06)

The N^-2 curve misses points by up to 23 meV systematically, and µ⊥ moves from 0.58 to 0.88 m0 with the fit range or the assumed layer thickness. It is an effective fit parameter, not a measured mass. **Resolve:** residuals, uncertainties and a band-structure comparison.

#### I-7: Reach of the fingerprint claims (C-02, F-03)

One flake per thickness of one composition; A1g steps beyond 3L are smaller than the error bars and both Raman modes saturate. The data support a reference set for Mo0.58W0.42Se2 that resolves about 1L-6L, not a validated method for MoxW1−xSe2. **Resolve:** repeat flakes, a second composition, stated identification accuracy.

## 4. Minor and cosmetic points

- B-02: The sharp 317 cm-1 line (3L-9L) is far narrower than an E1g+LA two-phonon band should be. It is more likely a WSe2-like multilayer mode (Ref. [21] shows one near 308 cm-1 in WSe2 [C-005]); an instrumental line is not excluded.
- B-07: D6 is not a subgroup of the D3h or D3d parent groups and finite 2H stacks have no six-fold operation.
- B-08: An ordered x = 0.5 cell is a reasonable guide to energies but cannot represent the two-mode behaviour reported for in-plane modes.
- C-07: Sharp for 2L to about 5-7L; saturates for thicker flakes.
- D-02: The plot multiplier is 3.6e6, but excitation power differs by 100 times and no power or time normalisation is stated.
- D-07: The plotted points and dashed curve correspond to E0 of about 1.209-1.210 eV with the same α.
- D-08: Only the abstract of the source was reached; it does not give the number.
- F-02: True for the entries that can be trusted, such as 1L A1g and the shear mode; the optical-row comparisons rest on doubtful parent values.
- F-04: No link follows the sentence.
- Page 3 swaps the E1g and A1g labels against the DFT values 247, 172 and 285 cm-1 (cosmetic).
- The text refers to "Table S1"; the SI prints Table II. SI Fig. S0.3 is captioned Mo0.58W0.42Se2 although Mo0.5W0.5Se2 was calculated.
- Ref. [23] is dated 2015; the record says 2016. The 2L MoSe2 shear mode is 18 cm-1 in the text and 19 in Table I.

## 6. References

[56] and [17] support their use. [15] supports it in part (abstract only). [62] does not support the values attributed to it. [63] does not support the C, D or MoSe2 E0 entries. [23] supports 18, not 19 cm-1. [65] was reached only as an abstract, which does not give 1.198 eV. [21], [51], [55], [64] were not used to decide any Major finding.

## 7. Methods

Sound: two-sided low-frequency Raman with a clear two-branch pattern; PL and RC on the same flakes; EDX mapping. Gaps: AFM scale, instrument-line control, uncertainty propagation, description of energy extraction, one flake per thickness, missing data link.

## 8. What would settle the open questions

No Critical findings. In order of weight:
1. Correct Table I sources and values.
2. AFM height calibration, or optical-contrast modelling of all flakes.
3. DFT-only combination energies.
4. Fitted positions for all thirteen peaks, and substrate and polarised spectra for the 317 cm-1 line.
5. A joint Stokes and anti-Stokes fit with offset and propagated µ.
6. Residuals and sensitivity for the confinement fit.
7. Repeat flakes and the missing data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Flakes of 1L to 9L | established in part |
| B-01: Thirteen Raman peaks identified | established in part |
| B-04: DFT enables first- and second-order assignment | established in part |
| C-04: Shear mode follows linear-chain model | established |
| C-05: Ks = (2.996±0.015)e19 | established in part |
| D-01: Direct-to-indirect crossover | established |
| D-05: Confinement model quantitatively reproduces data | established in part |
| D-06: µ⊥ = 0.75 m0 | established in part |
| E-01: Four resonances A-D | established |
| E-02: A and B nearly thickness independent | established |
| E-03: C and D redshift strongly | established |
| F-03: Reliable framework for MoxW1-xSe2 alloys | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition x = 0.58 | 1 | Supported |  | Medium |
| A-02 | Flakes of 1L to 9L | 1 | Partially Supported | Major | Medium |
| A-03 | AFM verifies the layer numbers | 2 | Contradicted | Major | High |
| B-01 | Thirteen Raman peaks identified | 1 | Partially Supported | Major | Medium |
| B-02 | 317 cm-1 line is E1g+LA | 2 | Contradicted | Minor | Medium |
| B-03 | DFT agrees within 9 cm-1 | 2 | Contradicted | Major | High |
| B-04 | DFT enables first- and second-order assignment | 2 | Partially Supported | Major | Medium |
| B-05 | First-order modes agree with DFT | 1 | Supported |  | Medium |
| B-06 | 348 cm-1 is B2g2 | 1 | Supported |  | Medium |
| B-07 | Alloy multilayers have D6 symmetry | 1 | Contradicted | Minor | High |
| B-08 | Ordered model captures the alloy spectrum | 1 | Partially Supported | Minor | Medium |
| B-09 | Resonance activates finite-q phonons | 1 | Supported |  | Medium |
| C-01 | A1g blueshifts 244.5 to 247 cm-1 | 1 | Supported |  | High |
| C-02 | A1g is a reliable layer fingerprint | 2 | Partially Supported | Major | High |
| C-03 | Shear mode absent in 1L, branches as described | 1 | Supported |  | High |
| C-04 | Shear mode follows linear-chain model | 1 | Supported |  | High |
| C-05 | Ks = (2.996±0.015)e19 | 2 | Partially Supported | Major | High |
| C-06 | Ks lies between the parents | 1 | Supported |  | High |
| C-07 | Shear modes fingerprint layer number | 1 | Partially Supported | Minor | High |
| D-01 | Direct-to-indirect crossover | 1 | Supported |  | High |
| D-02 | PL falls six orders of magnitude | 1 | Partially Supported | Minor | Medium |
| D-03 | 1L lines are A exciton and trion | 1 | Supported |  | Medium |
| D-04 | Indirect emission 1.46 to 1.21 eV | 1 | Supported |  | High |
| D-05 | Confinement model quantitatively reproduces data | 2 | Partially Supported | Major | Medium |
| D-06 | µ⊥ = 0.75 m0 | 2 | Partially Supported | Major | High |
| D-07 | E0 = 1.203 eV | 1 | Contradicted | Minor | Medium |
| D-08 | E0 agrees with bulk value of 1.198 eV | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Four resonances A-D | 1 | Supported |  | Medium |
| E-02 | A and B nearly thickness independent | 1 | Supported |  | High |
| E-03 | C and D redshift strongly | 1 | Supported |  | Medium |
| E-04 | C and D band assignment | 1 | Supported |  | High |
| E-05 | RC A matches PL A for 1L and 2L | 1 | Supported |  | High |
| E-06 | Band-nesting states more sensitive to coupling | 1 | Supported |  | Medium |
| F-01 | Table I gives parent values as reported in sources | 2 | Contradicted | Major | High |
| F-02 | Alloy values are intermediate | 1 | Partially Supported | Minor | Medium |
| F-03 | Reliable framework for MoxW1-xSe2 alloys | 2 | Partially Supported | Major | High |
| F-04 | Data are publicly available | 1 | Unsupported | Minor | High |
| F-05 | Shear mode not previously studied in MoWSe2 | 2 | Supported |  | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Sriv, K. Kim, H. Cheong, Low-Frequency Raman Spectroscopy of Few-Layer 2H-SnS2, Scientific Reports 8, 10194 (2018) | full_text | confirmed |
| C-002 | E. Liu et al., Multipath optical recombination of intervalley dark excitons and trions in monolayer WSe2, Phys. Rev. Lett. 124, 196802 (2020) | full_text | confirmed |
| C-003 | J. Kopaczek et al., Temperature Dependence of the Indirect Gap and the Direct Optical Transitions at the High-Symmetry Point of the Brillouin Zone and Band Nesting in MoS2, MoSe2, MoTe2, WS2, and WSe2 Crystals, J. Phys. Chem. C 126, 5665 (2022) | full_text | confirmed |
| C-004 | J. Kopaczek et al., Experimental and Theoretical Studies of the Electronic Band Structure of Bulk and Atomically Thin Mo1-xWxSe2 Alloys, ACS Omega 6, 19893 (2021) | full_text | confirmed |
| C-005 | W. Zhao et al., Lattice dynamics in mono- and few-layer sheets of WS2 and WSe2, Nanoscale 5, 9677 (2013) | full_text | confirmed |
| C-006 | M. O'Brien et al., Mapping of Low-Frequency Raman Modes in CVD-Grown Transition Metal Dichalcogenides, Scientific Reports 6, 19476 (2016) | full_text | confirmed |
| C-007 | M. Zhang et al., Two-Dimensional Molybdenum Tungsten Diselenide Alloys: Photoluminescence, Raman Scattering, and Electrical Transport, ACS Nano 8, 7130 (2014) | abstract | confirmed |
| C-008 | K. K. Kam, C. L. Chang, D. W. Lynch, Fundamental absorption edges and indirect band gaps in W1-xMoxSe2, J. Phys. C 17, 4031 (1984) | abstract | confirmed |
| C-009 | X. Zhang, Characterization of Layer Number of Two-Dimensional Transition Metal Diselenide Semiconducting Devices Using Si-Peak Analysis, Advances in Materials Science and Engineering 2019, 7865698 (2019) | abstract | confirmed |
| C-010 | C. Li et al., Coherent phonons in van der Waals MoSe2/WSe2 heterobilayers, Nano Letters 23, 8186 (2023) | metadata | unverified |
| C-011 | S. Tongay et al., Two-dimensional semiconductor alloys: monolayer Mo1-xWxSe2, Appl. Phys. Lett. 104, 012101 (2014) | metadata | unverified |
| C-012 | M. R. Molas et al., Nanoscale 9, 13128 (2017) (paper's Ref. [60]) | none | unverified |
| C-013 | J. Yang, J.-U. Lee, H. Cheong, FlatChem 3 (2017) (paper's Ref. [58]) | none | unverified |
| C-014 | K. Olkowska-Pucko et al., Phys. Rev. Lett. 136, 076901 (2026) (paper's Ref. [61]) | none | unverified |
| C-015 | K. Kim et al., ACS Nano 10 (2016) (paper's Ref. [40]) | none | unverified |
| C-016 | J. Xiao et al., Nano-Micro Letters 10 (2018) (paper's Ref. [81]) | none | unverified |
| C-017 | M. S. Diware et al., Current Applied Physics 17, 1329 (2017) (paper's Ref. [82]) | none | unverified |
| C-018 | Y. Sha et al., Applied Surface Science 411, 182 (2017) (paper's Ref. [83]) | none | unverified |

## Appendix C: Limits of this review

- [65] value of 1.198 eV not checked (D-08).
- [40], [55], [58], [60], [61], [64] and [81-83] of the paper are named in the scrutiny but were not opened; no verdict rests on them. [51] full text refused by the publisher. [63] and [17] were read as truncated pages through a fetcher.
- Most background references were not opened.
- Values are read from figures; no raw data are available. No correction or retraction notice was found on the sources checked.
