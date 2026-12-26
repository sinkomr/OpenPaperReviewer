# Review of "Nanometer-scale operando electric field mapping in oxide junctions by correlative STEM-EBIC and 4D-STEM"

| | |
|---|---|
| Paper | arXiv:2609.34087, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines 4D-STEM and STEM-EBIC on a biased La0.67Sr0.33MnO3/Nb:SrTiO3 lamella and reports a bias-dependent field with a nonlinear decay in Nb:SrTiO3 and an extended penetration into the manganite. The junction survives fabrication, the integrated potential drop follows the applied bias with nearly the expected slope, and the long nonlinear tail stands up to the alternatives tried here. The penetration into LSMO is not established. The stated 6-8° specimen tilt, if it inclines the interface, projects it over about 20 nm. The forward model omits this, and in a reviewer fit at zero bias it can by itself reproduce the LSMO-side signal. Quantitative accuracy and resolution are weaker than worded, and no field profile carries an uncertainty.

**In plain language.** The authors looked inside a tiny working electronic junction with an electron microscope to map its electric field. The overall picture and its change with voltage are convincing. The claim that the field reaches into the metal side may be a blur caused by viewing the boundary at a slight angle. The error bars needed to judge the fine detail are missing.

## 2. What the paper establishes

- The lamella is a working rectifying junction (A-02), with a coherent interface where imaged (A-01).
- The CoM deflection lies along the junction normal and changes with bias (B-01); precession and vacuum references are used (B-04).
- EBIC evolves with bias as expected, with a short, bias-independent collection length and a depletion width that grows in reverse bias (C-01, C-02, C-04).
- EBIC adds an inactive-thickness estimate and a width constraint that 4D-STEM lacks (D-05). The 30 nm value agrees with an independent Nb:SrTiO3 study [C-006].
- The integrated potential follows bias: a free fit to Fig. 6b gives slope -0.94 ± 0.03 against -1 (reviewer calculation), a good internal check on the overall calibration.
- The forward-bias reference is near flat band: EBIC nearly vanishes where the CoMx profiles saturate (B-03).
- The field decays nonlinearly in Nb:SrTiO3 (E-01), and the paper correctly says doping variation cannot be excluded (E-06).

## 3. Main problems

### 3.1 Critical

#### I-1: Field penetration into LSMO is not established (E-02, E-03, B-02)

Section 4.5 states a 6-8° tilt "in the horizonal direction relative to the junction". The forward model convolves only a probe function. If the interface is inclined, projection over t·tanθ ≈ 18-24 nm (t ≈ 170 nm, assumed) spreads it by about ±10 nm, the size of the reported penetration. In a reviewer fit to the Fig. 6c data, a field that is exactly zero in LSMO, convolved with a 21 nm projection and a 3 nm Gaussian, reproduces the profile with rms 5.6 kV/cm against a 249 kV/cm peak (27 without the projection, or 10-15 with a 5-6 nm Gaussian). The fit needs about 690 kV/cm at the interface before broadening, which the authors could question. Separately, a bias-dependent signal of about 30-60 kV/cm persists 15-60 nm into LSMO (Fig. 6a, 6d), where screening is estimated at 0.3 nm [C-003], so the subtraction leaves non-junction terms. The proposed dead-layer explanation is at most about 3 nm [C-005] against a fitted onset near -11 nm. This finding rests on reading the tilt as inclining the interface; if the authors tilted purely about the interface normal, the projection argument falls away and the background and size arguments remain. Resolution: state the tilt axis, repeat edge-on or include the projection in the kernel, and show field-free regions at every bias.

### 3.2 Major

#### I-2: Quantitative accuracy and resolution are overstated (D-01, D-02, F-02)

No E(x) has an uncertainty, the thickness step used is not stated (EELS alone is ±10%), and the probe is about 10 nm with possible further projection broadening. The bias-slope test supports the integrated scale to roughly 10%, not the local shape.

#### I-3: The reconstruction does not test the proposed physics (E-04, E-05, E-07)

The fit is a free polynomial with linear ramps; no permittivity appears in it. With literature Nb:SrTiO3 ε(E) constants [C-001] and uniform doping (assumed), the field has similar peak values but only mild curvature, so field-dependent permittivity alone is not shown to give the tail. "Non-classical" is not demonstrated: field-dependent ε, doping profiles and Debye smearing (about 5 nm) are classical electrostatics.

## 4. Minor and cosmetic points

- A-05: the quoted Rs = 3.4 MΩ contradicts Fig. 2c, where dV/dI ≈ 1.4 MΩ between +1.23 and +1.50 V (±15%, Aeff = 3.2 µm²); a series diode cannot fall below Rs. Rs, the area or the curve needs correcting; no headline result rests on the value.
- A-03, A-06: bulk and lamella fit parameters depend on supplementary figures not supplied.
- A-04: literature barriers span about 0.6-1.2 eV; no cited depletion width was found.
- D-03: Vbi ±0.04 V omits thickness uncertainty; about ±0.1 V is more realistic.
- D-04: t_inactive ±5 nm understates the extrapolation error; Fig. 5c and 5d amplitudes differ by 0.1-0.2 nA.
- D-07: text says 0.03 V at +0.8 V; Fig. 6b shows about 0.10 V.
- F-03: the Pt/STO device is only in Fig. SI8.
- C-03 (cosmetic): refs. 42 and 43 are silicon, not a similar oxide system.
- Depletion width at 0 V appears as 52 nm (Table 1), 57 nm (p.12) and about 55 nm (Fig. 4f).

## 6. References

Ref. 39 supports the thickness method and diffusion length. Ref. 48 supports field-dependent permittivity (abstract only). Ref. 45 supports a thin dead layer, not a 10 nm penetration. Refs. 31 and 32 support barrier values only in part. Ref. 43 is a silicon study. Ref. 41's method was checked from its abstract; ref. 35 could only be read as an abstract.

## 7. Methods

Sound: rectification check, precession and vacuum references, simultaneous fit across reverse biases, described EBIC smoothing, thickness-series calibration. Gaps: tilt and projection in the kernel; far-field zero control; propagated uncertainties; consistency of the diode fit; physics-based modelling; one lamella; no supplement, data or code.

## 8. What would settle the open questions

1. State the tilt axis and re-measure with the interface edge-on, or include the measured projection kernel. (Smallest set for the Critical finding, with item 2.)
2. Show CoM against bias in field-free LSMO, NSTO and vacuum.
3. Give E(x) with an uncertainty budget and the thickness step used.
4. Fit Poisson models with εr(E) and ND(x) and compare residuals.
5. Show raw I-V with the Cheung fit and area.
6. Measure a second lamella.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: junction survives integration | established |
| B-03: EBIC sets the near-zero-field condition | established |
| D-01: quantitative bias-dependent field | established in part |
| D-02: nanometre-scale resolution | established in part |
| D-05: EBIC addresses 4D-STEM limitations | established |
| E-01: nonlinear decay in depletion region | established |
| E-02: penetration into LSMO | not established |
| E-05: signatures of non-classical electrostatics | established in part |
| F-01: first such reconstruction | established |
| F-02: quantitative nanoscale mapping enabled | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Interface quality | 1 | Supported | none | High |
| A-02 | Junction survives fabrication | 1 | Supported | none | High |
| A-03 | Bulk junction quality | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Barrier and width agree with literature | 1 | Partially Supported | Minor | Medium |
| A-05 | Lamella series resistance | 1 | Contradicted | Minor | High |
| A-06 | Lamella barrier and ideality | 1 | Cannot Evaluate | Minor | Medium |
| A-07 | Origin of leakage | 1 | Supported | none | Medium |
| B-01 | CoM shift is along the junction normal | 1 | Supported | none | High |
| B-02 | Reference subtraction leaves only the field | 2 | Partially Supported | Major | High |
| B-03 | EBIC gives a near-zero-field reference | 2 | Supported | none | Medium |
| B-04 | Stage precession used against diffraction contrast | 1 | Supported | none | High |
| C-01 | Bias evolution of EBIC | 1 | Supported | none | High |
| C-02 | Diffusion length is bias independent | 1 | Supported | none | Medium |
| C-03 | Agreement with similar oxide studies | 1 | Partially Supported | Cosmetic | High |
| C-04 | Depletion width from EBIC | 1 | Supported | none | Medium |
| D-01 | Bias-dependent field reconstructed quantitatively | 2 | Partially Supported | Major | Medium |
| D-02 | Nanometre-scale resolution | 2 | Partially Supported | Major | Medium |
| D-03 | Built-in potential agrees with barrier | 2 | Partially Supported | Minor | Medium |
| D-04 | Inactive thickness from EBIC extrapolation | 2 | Partially Supported | Minor | Medium |
| D-05 | EBIC supplies thickness and width constraints | 2 | Supported | none | Medium |
| D-06 | Series resistance negligible in reverse bias | 1 | Supported | none | High |
| D-07 | Junction voltage under forward bias | 1 | Contradicted | Minor | High |
| E-01 | Nonlinear decay in the depletion region | 2 | Supported | none | Medium |
| E-02 | Field penetrates into LSMO | 3 | Unsupported | Critical | Medium |
| E-03 | Dead layer explains penetration | 2 | Unsupported | Major | Medium |
| E-04 | Reconstructed field from forward model | 2 | Partially Supported | Major | Medium |
| E-05 | Direct evidence of non-classical electrostatics | 3 | Partially Supported | Major | Medium |
| E-06 | Doping variation not excluded | 1 | Supported | none | High |
| E-07 | Permittivity and interfacial layer describe the junction | 2 | Unsupported | Major | Medium |
| E-08 | Consistency with indirect studies | 1 | Supported | none | Medium |
| F-01 | First reconstruction in an oxide Schottky junction | 2 | Supported | none | Low |
| F-02 | Approach enables quantitative nanoscale mapping | 2 | Partially Supported | Major | Medium |
| F-03 | Other substrates | 1 | Cannot Evaluate | Minor | High |
| F-04 | Suited to oxides with short diffusion lengths | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Susaki, Y. Kozuka, Y. Tateyama, H. Hwang, Temperature-dependent polarity reversal in Au∕ Nb: Sr Ti O 3 Scho | full_text | confirmed |
| C-002 | R. Van der Berg, P. Blom, J. Cillessen, R. Wolf, Field dependent permittivity in metal‐ semiconducting SrTiO3  | abstract | confirmed |
| C-003 | Y. Hikita, M. Nishikawa, T. Yajima, H. Y. Hwang, Termination control of the interface dipole in La 0.7 Sr 0.3  | full_text | confirmed |
| C-004 | M. Minohara, Y. Furukawa, R. Yasuhara, H. Kumigashira, M. Oshima, Orientation dependence of the Schottky barri | full_text | confirmed |
| C-005 | M. Huijben, L. Martin, Y.-H. Chu, M. Holcomb, P. Yu, G. Rijnders, D. H. Blank, R. Ramesh, Critical thickness a | full_text | confirmed |
| C-006 | T. Meyer, C. Flathmann, D. A. Ehrlich, P. Paap-Peretzki, J. Lindner, C. Jooß, M. Seibt, Quantitative models fo | full_text | confirmed |
| C-007 | S. Schneider, S. Beckert, R. Hammer, M. König, G. Moldovan, D. Pohl, STEM EBIC as a Quantitative Probe of Semi | full_text | confirmed |
| C-008 | E. Moynihan, Y. Xie, D. Cooper, G. Moldovan, R. Beanland, A. Sanchez, In‐Operando 4D‐STEM and STEM‐EBIC Imagin | abstract | confirmed |
| C-009 | V. K. Ong, O. Kurniawan, G. Moldovan, C. J. Humphreys, A method of accurately determining the positions of the | abstract | confirmed |
| C-010 | S. Cheung, N. Cheung, Extraction of Schottky diode parameters from forward current‐ voltage characteristics. A | abstract | confirmed |
| C-011 | D. Cooper, L. Bruas, M. Bryan, V. Boureau, Measuring electrical properties in semiconductor devices by pixelat | abstract | confirmed |
| C-012 | V. S. Chejarla, S. Ahmed, J. Belz, J. Scheunert, A. Beyer, K. Volz, Measuring Spatially‐ Resolved Potential Dr | abstract | confirmed |
| C-013 | S. Hirose, H. Okushi, S. Ueda, H. Yoshikawa, Y. Adachi, A. Ando, T. Ohsawa, H. Haneda, N. Ohashi, Electric fie | abstract | confirmed |
| C-014 | T. Yamamoto, S. Suzuki, K. Kawaguchi, K. Takahashi, Temperature Dependence of the Ideality Factor of Ba1-x K x | abstract | confirmed |
| C-015 | K. Rana, S. Parui, T. Banerjee, Probing electron transport across a LSMO/Nb: STO heterointerface at the nanosc | abstract | confirmed |
| C-016 | A. P. Conlan, G. Moldovan, L. Bruas, E. Monroy, D. Cooper, Electron beam induced current microscopy of silicon | abstract | confirmed |
| C-017 | R. Peng, H. Xu, M. Xia, J. Zhao, X. Xie, D. Xu, B. Xie, D. Feng, Tuning the dead-layer behavior of La0. 67Sr0. | full_text | confirmed |
| C-018 | X. Li, I. Lindfors-Vrejoiu, M. Ziese, A. Gloter, P. A. van Aken, Impact of interfacial coupling of oxygen octa | abstract | confirmed |
| C-019 | T. Shimizu, H. Okushi, Intrinsic electrical properties of Au/SrTiO 3 Schottky junctions. Journal of applied ph | abstract | confirmed |
| C-020 | A. Ohtomo, H. Y. Hwang, Corrigendum: A high-mobility electron gas at the LaAlO3/SrTiO3 heterointerface, Nature (2006) (notice on ref. 1) | full_text | confirmed |

## Appendix C: Limits of this review

- Figs. SI1-SI12 were not supplied or found.
- No raw data. Plot values were digitized by eye from rendered panels.
- Sources read only as abstracts are marked in Appendix B; refs. 35, 48 and 41 full texts were not reached.
- The tilt geometry is inferred from one sentence of Sec. 4.5.
- The reviewer fits use a top-hat projection and Gaussian probe, not the authors' probe function.
- Priority (F-01) was checked by two web searches only.
