# Review of "Amorphous selenium-alloyed TeOx thin-film solar cells"

| | |
|---|---|
| Paper | arXiv:2610.38643v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports evaporated, air-annealed Se-alloyed TeOx absorbers and solar cells, with a best efficiency of 1.87% and a chemical explanation for why 9 h of annealing helps. A working photovoltaic effect is shown, with Voc about 0.50 V, Jsc about 8.0-8.6 mA cm-2 and photocurrent from 300 to 1000 nm. The headline efficiency is not: the J-V curve plotted next to "FF = 0.44, PCE = 1.87%" gives FF 0.26 and 1.12% (I-1). The quoted gap narrowing from 1.09 to 0.98 eV disappears when both films are fitted over the same window (I-2). The chemical mechanism rests on surface-only spectra and on recombination diagnostics that partly disagree with their own plots. The first of these matters most because it changes the main device number.

**In plain language.** The authors made a new kind of thin-film solar cell and showed that it produces electricity. The graph of its electrical output indicates an efficiency of about 1.1%, not the 1.87% stated. Some of the explanations for why longer heating helps are not yet backed by the data shown.

## 2. What the paper establishes

- The recipe gives X-ray amorphous films (A-01, A-05) and a 9 h anneal gives the smoothest one imaged (A-02).
- The analysed surface is mainly Te4+ (B-01).
- Longer annealing shifts the absorption spectrum to the blue (C-02), and the Se films have a wider nominal gap than the TeOx film (C-05).
- The 9 h cell has Voc 0.50 V and Jsc about 8.5 mA cm-2 (D-03); photocurrent covers 300-1000 nm (D-10); the EQE integral agrees with Jsc within 6-13% (D-11).
- 10 wt% Se gives the best of the cells shown (D-07).
- Outside work supports that Se alloying regulates carriers in TeOx transistors (F-02).

Done well: the EQE curves reproduce their integrated current under a standard spectrum, XPS areas and binding energies are tabulated, and thickness, anneal time and Se content were each varied, with failed devices reported.

## 3. Main problems

### 3.1 Critical

#### I-1: Efficiency and fill factor do not follow from the plotted J-V curves (D-04, D-02, D-05, D-06)

The red curve of Figs. 3c and 3d was read from the vector drawing: Jsc 8.56 mA cm-2, Voc 0.504 V, maximum power 1.12 mW cm-2 at 0.259 V. That is FF 0.26 and PCE 1.12%, not 0.44 and 1.87%. The curve is nearly straight, which by itself implies FF near 0.25. The 1.5 h curve gives FF 0.27 and 0.40%, not 0.35 and 0.52%. The improvement is then 2.8-fold rather than "approximately fourfold", and FF does not improve with annealing. The 60 nm, 3 wt% and 20 wt% curves agree with their printed FF of 0.24-0.25. Resolution: the raw sweeps of the two cells, or corrected values.

#### I-2: The gap narrowing depends on unequal fit windows (C-04, C-03, C-08)

In Fig. 2b the dashed fit for 1.5 h is drawn at higher energy than for 9 h. Over common windows the two curves give 0.97/0.97, 1.00/1.00 and 1.12/1.09 eV (1.5 h/9 h). Normalised absorbance has an arbitrary height, so fitting both curves at equal height rather than equal energy is what separates them. The narrowing from 1.09 to 0.98 eV, and the inference that the change sits in the valence band, therefore do not stand. The single value 0.98 eV also depends on the window and on assuming a direct transition for an amorphous film. Resolution: a stated, common fit procedure on absolute absorption.

### 3.2 Major

#### I-3: Te0 suppression and the role of Se (B-04, B-06)

XPS sees only the top few nanometres, and 0.4% is atomic percent of all elements (about 1.2% of Te). The same surface reads as TeO2 (O/Te4+ about 2) although the films have gaps near 1 eV, so the absorber interior is probably not what was measured (inference). Bulk-sensitive work on similar films found about 40% metallic Te [C-001]. No matched Se-free series isolates Se.

#### I-4: Se redistribution is not shown (B-07, B-08)

Surface Se falls from about 5.3 to 4.6 at.%, which Se loss would also produce. The statement that the 1.5 h film varies more with angle is not established by Tables S2 and S3: the ranges are 0.8 and 0.7 at.%, one rounding step apart, and both about 15% of the mean.

#### I-5: The valence-band shift is at the resolution of the measurement (C-07)

The fitted thresholds differ by 0.09 eV with 0.1 eV data steps, one film each and no uncertainty.

#### I-6: Recombination and transport diagnostics (E-01, E-02, E-03, E-04)

The plotted Voc-intensity points give about 1.94 and 1.84 kT/q, not 2.20 and 1.72. The Jsc-intensity slopes read 0.91-0.93 and 0.97, and Jsc at full intensity is the same for both devices although J-V and EQE differ by about 1.5. The TPV ordering holds, but its bias is unstated. The impedance data have no circuit model, the stated bias is unusable, and the "9 h, 80 nm" arc of Fig. S10a matches the 1.5 h arc of Fig. S10b.

#### I-7: Attribution of the improvement to chemical state (E-05, E-06, E-07)

Annealing changes roughness, Se content, spectrum and binding energies together, so the cause is open. The absorber shows photovoltaic action at about 1.1% with one device per condition and no stability data.

## 4. Minor and cosmetic points

- No optical micrographs are shown, although the text discusses them (A-03).
- "Denser" and pinhole-free are not quantified, and reference [26] does not address film morphology (A-04).
- Te0 percentages are of all atoms (B-02); the cause of the 1.5 h maximum is open (B-03); all XPS angles are near-surface, with two angle conventions used (B-05).
- DFT results are not reported (B-09).
- The TeOx film, not the Se films, absorbs furthest into the near-infrared (C-01).
- PESA values need uncertainties (C-06).
- Thickness was optimised only at 1.5 h, with two working thicknesses (D-01).
- The 3 wt% Jsc and PCE in Table S7 (6.5, 0.31%) differ from the plotted curve (4.3, 0.22%) (D-08); the Se-necessity inference is untested (D-09).
- Te0 is described as limiting hole transport, although metallic Te also carries holes in such films (F-01); reference [16] does not support the sentence citing it (F-03).

## 6. References

[22] supports the Se carrier effect (it carries a correction that does not touch the points used) and indicates much more metallic Te in similar films. [21] supports Se trap suppression (abstract only). [20] supports band tuning in crystalline Se-Te only. [16] reports oxidation on annealing, not the reduction it is cited for (abstract). [26] does not address annealed-film morphology. [31] could not be read beyond its abstract.

## 7. Methods

Sound: EQE and its integral; XRD for absence of crystallinity; variation of three processing variables. Gaps: efficiency not reproducible from curves; no statistics; surface-only chemistry; inconsistent gap fitting; diagnostics without matched conditions or models; no data statement.

## 8. What would settle the open questions

1. Raw J-V sweeps of the Fig. 3 cells, both directions, with mask area and device statistics (smallest set for I-1).
2. Refit of both Tauc plots over one window from absolute absorption (smallest set for I-2).
3. Depth-resolved or bulk-sensitive Te and Se spectroscopy at 1.5 and 9 h, with Se-free controls.
4. Raw light-intensity data with fit ranges; TPV with charge extraction at matched carrier density; EIS with a circuit fit.
5. Replicate PESA.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: amorphous films from the recipe | established |
| A-02: smoothest after 9 h | established |
| B-04: Te0 suppressed to 0.4% | established in part |
| B-06: Se alloying controls defect chemistry | established in part |
| B-07: annealing redistributes Se | established in part |
| C-03: gap 0.98 eV | established in part |
| C-04: gap narrows 1.09 to 0.98 eV | contradicted |
| C-07: valence-band edge shifts | established in part |
| D-03: Voc 0.50 V, Jsc 8.50 mA cm-2 | established |
| D-04: FF 0.44, PCE 1.87% | contradicted |
| D-10: photocurrent 300-1000 nm | established |
| E-06: chemical-state control improves performance | established in part |
| E-07: viable absorber | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Amorphous films from the stated recipe | 1 | Supported | none | Medium |
| A-02 | Roughness falls with longer anneal | 1 | Supported | none | Medium |
| A-03 | Optical micrographs show homogeneity | 1 | Unsupported | Minor | High |
| A-04 | SEM shows a denser 9 h film | 1 | Partially Supported | Minor | Medium |
| A-05 | No crystallisation explains the changes | 1 | Supported | none | Medium |
| B-01 | Films are oxide-dominated at the surface | 1 | Supported | none | Medium |
| B-02 | Te0 in the TeOx reference | 1 | Partially Supported | Minor | High |
| B-03 | Short anneal leaves more Te0 | 2 | Partially Supported | Minor | Medium |
| B-04 | Te0 suppressed to 0.4% | 2 | Partially Supported | Major | Medium |
| B-05 | Te0 suppression is not a surface effect | 2 | Partially Supported | Minor | High |
| B-06 | Se alloying controls the defect chemistry | 2 | Partially Supported | Major | Medium |
| B-07 | Annealing redistributes Se | 2 | Partially Supported | Major | Medium |
| B-08 | Se varies more with angle at 1.5 h | 1 | Unsupported | Major | High |
| B-09 | DFT places Se in O-poor regions | 2 | Unsupported | Minor | High |
| C-01 | Se extends absorption into the NIR | 1 | Contradicted | Minor | High |
| C-02 | Longer anneal shifts absorption blue | 1 | Supported | none | High |
| C-03 | Optical gap of 0.98 eV | 2 | Partially Supported | Major | High |
| C-04 | Annealing narrows the gap by 0.11 eV | 2 | Contradicted | Critical | High |
| C-05 | Se films have a wider gap than TeOx | 2 | Supported | none | Medium |
| C-06 | PESA valence-band values | 1 | Partially Supported | Minor | Medium |
| C-07 | Annealing shifts the valence-band edge | 2 | Partially Supported | Major | Medium |
| C-08 | Gap change is a valence-band effect | 2 | Unsupported | Major | High |
| D-01 | 80 nm is the best thickness | 1 | Partially Supported | Minor | High |
| D-02 | Parameters of the 1.5 h cell | 1 | Contradicted | Major | High |
| D-03 | Voc and Jsc of the 9 h cell | 2 | Supported | none | High |
| D-04 | Fill factor 0.44 and efficiency 1.87% | 2 | Contradicted | Critical | High |
| D-05 | Fourfold gain over 1.5 h | 2 | Contradicted | Major | High |
| D-06 | Voc, Jsc and FF all improve | 2 | Partially Supported | Major | High |
| D-07 | 10 wt% Se is the best of those tried | 1 | Supported | none | Medium |
| D-08 | Parameters of the 3 wt% cell | 1 | Contradicted | Minor | High |
| D-09 | Se needed for defect suppression | 2 | Unsupported | Minor | Medium |
| D-10 | Photocurrent from 300 to 1000 nm | 1 | Supported | none | High |
| D-11 | EQE integral agrees with Jsc | 1 | Supported | none | Medium |
| E-01 | TPV lifetime lengthens | 2 | Partially Supported | Major | Medium |
| E-02 | Jsc-intensity slope rises | 2 | Partially Supported | Major | Medium |
| E-03 | Voc-intensity slope falls | 2 | Contradicted | Major | High |
| E-04 | Impedance shows better transport | 2 | Unsupported | Major | Medium |
| E-05 | Smoothness and low Te0 raise collection | 2 | Unsupported | Major | Medium |
| E-06 | Chemical-state control improves performance | 2 | Partially Supported | Major | Medium |
| E-07 | TeOx:Se is a viable absorber | 2 | Partially Supported | Major | Medium |
| F-01 | Te0 traps limit hole transport | 1 | Partially Supported | Minor | Medium |
| F-02 | Se alloying regulates carriers | 1 | Supported | none | Medium |
| F-03 | Conversion to Te suboxide at modest temperature | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Selenium-alloyed tellurium oxide for amorphous p-channel transistors, Nature 6 | full_text | confirmed |
| C-002 | Publisher Correction notice to Liu et al., Nature (2025) | full_text | confirmed |
| C-003 | Wan et al., High-performance optoelectronic devices based on p-type selenium-alloyed tellu | abstract | confirmed |
| C-004 | Hadar et al., Nonlinear Band Gap Tunability in Selenium-Tellurium Alloys and Its Utilizati | abstract | confirmed |
| C-005 | Chandra, Mahesha, Shetty, Annealing-induced phase transformation in vapor deposited tellur | abstract | confirmed |
| C-006 | Alderman et al., Short-Range Disorder in TeO2 Melt and Glass, J. Phys. Chem. Lett. 11, 427 | full_text | confirmed |
| C-007 | Kumar and Mansingh, Annealing-induced structural changes in tellurium dioxide thin films,  | abstract | confirmed |
| C-008 | Xu et al., Progress in the Stability of Small Molecule Acceptor-Based Organic Solar Cells, | abstract | confirmed |
| C-009 | Kiermasch et al., Revisiting lifetimes from transient electrical characterization of thin  | abstract | confirmed |
| C-010 | von Hauff, Impedance Spectroscopy for Emerging Photovoltaics, J. Phys. Chem. C 123, 11329  | abstract | confirmed |
| C-011 | Major et al., Practical guide for curve fitting in x-ray photoelectron spectroscopy, J. Va | abstract | confirmed |
| C-012 | Koster et al., Light intensity dependence of open-circuit voltage of polymer:fullerene sol | abstract | confirmed |
| C-013 | ASTM G173-03 reference spectra (file ASTMG173.csv distributed with pvlib 0.16.2) | full_text | confirmed |
| C-014 | Zimmermann et al., Erroneous efficiency reports harm organic solar cell research, Nat. Pho | metadata | unverified |
| C-015 | Makula, Pacia, Macyk, How To Correctly Determine the Band Gap Energy of Modified Semicondu | metadata | unverified |

## Appendix C: Limits of this review

- Curve values were read from the PDF's vector drawings or embedded images, not from raw data.
- No DFT results, optical micrographs or raw data were available.
- References [16], [20], [21], [31] and several checklist benchmarks were read only as abstracts or records; some publisher and repository hosts are blocked in this session.
- The statement that amorphous semiconductors are not described by a direct edge rests partly on recollection.
- No human has checked this draft.
