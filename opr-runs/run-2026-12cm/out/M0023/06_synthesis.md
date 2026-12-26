# Review of "Nucleation-Layer-Free Polycrystalline Diamond Membranes for High-Quality Heterointegration"

| | |
|---|---|
| Paper | arXiv:2612.39621, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper flips released boron-doped polycrystalline diamond membranes, plasma-etches the nucleation face, and compares structure, contact behaviour and Si/diamond junctions. The structural result holds: with etching, the exposed grains grow to the size seen on the growth face and the Raman sp² signature falls. The junctions on 5-min-etched membranes carry more current at negative bias and show much less capacitance dispersion. The main weakness is the reading of that dispersion as interface traps. Series resistance of the size indicated by the paper's own two-terminal curves can produce the unetched dispersion, and the 15-fold trap-density ratio quoted in the introduction and Fig. 8 does not follow from the plotted capacitances through the paper's own equation.

**In plain language.** Diamond films have a messy first layer where they started growing. Grinding it away with a plasma leaves a surface with bigger crystals, and that part is well shown. Electrical devices built on it behave differently. The paper's explanation, that far fewer electrical traps sit at the joint, has not yet been shown.

## 2. What the paper establishes

- A released membrane can be flipped and etched from the nucleation side before bonding, so the bonded surface is chosen after growth (A-01, F-03).
- Exposed grain size rises with etch time and at 5 min is close to the growth face; histograms of about 100 grains per surface reproduce the quoted means (B-01, B-02, B-03, B-04, B-05).
- Thickness falls nearly linearly, about 0.16 µm/min (A-05).
- The relative Raman G-band weight falls with etching (C-01, C-02, C-03), with a matching fall in PL slope (C-04).
- No XRD broadening or evident strain after etching (A-02, A-03).
- Sheet resistance is similar before and after 5 min (D-01).
- Etched-surface junctions pass more current at negative bias, are more symmetric, and show far less capacitance dispersion (E-01, E-04, E-09).
- The nucleation region is a known limit on integration, mainly thermal (F-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The capacitance dispersion is not shown to measure interface traps (E-05, E-06, E-07)

**Arithmetic (calculated for this review).** Eq. (1) makes Dit proportional to C(10 kHz) − C(1 MHz) at fixed area. Fig. 8c gives 3.79 pF unetched and 0.07–0.09 pF etched, a ratio near 47 (about 34–76 with ±0.03 pF on the small difference), not 15. A ratio of 15 needs an etched difference of 0.25 pF. The factor appears in the introduction, the results and the Fig. 8 caption. Different junction areas or a different averaging rule could reconcile this; neither is stated. The etched difference is smaller than the plotted error bars, so the value 2×10¹⁰ cm⁻² eV⁻¹ is not resolved from zero.

**Series resistance.** Cp = C/[1+(2πfRsC)²] with C = 5.09 pF gives 1.30 pF at 1 MHz for Rs ≈ 53 kΩ, with no traps at all. Fig. 8b shows unetched two-terminal resistances of order 10⁵ Ω or more at low bias, against about 4×10³ Ω etched, where the same formula gives a negligible change. A pure 10⁵ Ω resistor would predict 0.45 pF at 1 MHz, below the 1.30 pF measured, so this is a plausibility check and not a fit. The unetched 1 MHz capacitance is also below the etched one (1.30 against 1.92 pF). This does not prove the dispersion is a series-resistance artefact: the contacts are non-ohmic, and the 10 kHz capacitances also differ between groups (5.1 against 2.0 pF). It means the data cannot separate the two. The paper states that series resistance "may also contribute" and calls the values comparative, but the conclusion reads them as a lower trap density.

**To resolve:** junction areas and per-device capacitances; C–f and G–f with series resistance extracted; TLM on the device contact stack.

#### I-2: The electrical gains are not yet tied to removal of the nucleation layer, or shown to be high quality (D-02, F-04)

The contact-resistance halving (21 to 11 Ω) comes from one TLM set on one membrane per condition, without fits or uncertainties. The group's earlier paper reports 6.27 Ω for an unetched bottom surface [C-001]; its contact recipe was not found in the text read, so this is context, not a control. The etched sample also differs from the control by O₂/CF₄ plasma exposure, which can change surface termination and damage independently of depth. No interface imaging or roughness is reported, so "high-quality" heterointegration is a prospect rather than a result.

**To resolve:** replicate TLM and junctions on several membranes; a plasma-only control; interface cross-sections.

## 4. Minor and cosmetic points

- A-04: the 188 eV boron feature in Fig. 2b is not distinguishable from noise by eye, and no fit is given.
- C-05: the formula for α is not stated. The earlier paper's formula, α = 2.302(1−T−R)/d [C-001], could not give values as large as those plotted here.
- C-06: Figure S2 was not available.
- D-03, D-04: the mechanisms offered for the contact-resistance differences are untested.
- E-03: the two-terminal curves agree with TLM in direction only. The unetched pair shows 10⁵ Ω or more against TLM values of tens of ohms, and the device electrodes (Au, 250 °C) are not the TLM electrodes (Ti/Au, 650 °C).
- E-08: the trapping mechanism for the negative-bias current is hedged and untested; plasma-induced surface changes are not excluded.
- E-02: the thick traces differ by a few hundred times at −4 V, not a clear three orders; devices range from about ten to a few thousand.
- F-02: the novelty statement could be checked for one of its two sources only.
- A-06: the 5-min thickness is about 2.48 µm in Fig. 4b; "approximately 2.4" should read 2.5.
- Fig. 4b: error bars are undefined and the dashed growth-face line sits near 1200 nm, not 1175. Fig. 4a's axis says "Fraction" but shows counts. Bias polarity in Fig. 8a is undefined.
- Reference [23] is listed with S. Liu as first author; the record gives H. Yang [C-008].

## 6. References

[4] supports the statements it is cited for, and its earlier contact resistances bear on D-02 [C-001]. [33] supports Eq. (1) as a formula; its correction concerns acknowledgements only [C-002, C-003]. [31] attributes the dispersion in its own junctions to interface states, which does not establish the cause in these [C-004]. [9] supports the description of prior etching work [C-005]. [10] could not be read [C-006]. Only the abstract of [16] was read, which does not show the depth trend cited [C-007]. [8], [26], [27], [28], [30] and [32] were not opened [C-013 to C-018].

## 7. Methods

Grain statistics, a multi-time etch series, identical TLM anneals and two reference faces are sound. Gaps: series resistance and area in the C–V analysis; no plasma-only control; unstated sample numbers, fits and processing steps; different contact stacks for TLM and devices; supplement and raw data not available.

## 8. What would settle the open questions

1. C–f and G–f on both junction groups, series resistance removed, with areas and per-device values. (Smallest set for I-1.)
2. TLM with the device electrodes and anneal.
3. A plasma-exposed, barely etched control.
4. Several membranes per condition with TLM fits and junction statistics.
5. Cross-sectional microscopy and AFM of the bonding surfaces and interfaces.
6. The α formula, Tauc windows and Figures S1–S3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: etching removes the fine-grained layer | established |
| B-01: larger grain sections exposed | established |
| B-02: 5-min grain size near growth face | established |
| C-01: less sp² contribution | established |
| D-01: sheet resistance comparable | established |
| D-02: contact resistance nearly halved | established in part |
| E-01: more current at negative bias | established |
| E-04: weaker capacitance dispersion | established |
| E-07: substantially lower trap density | established in part |
| F-03: nucleation decoupled from interface formation | established |
| F-04: route to high-quality heterointegration | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Flip-and-etch removes the fine-grained layer | 2 | Supported |  | Medium |
| A-02 | Crystallinity retained | 1 | Supported |  | Medium |
| A-03 | Small out-of-plane strain | 1 | Supported |  | Medium |
| A-04 | Boron at the etched surface | 1 | Unsupported | Minor | Medium |
| A-05 | Linear thinning | 1 | Supported |  | High |
| A-06 | Thickness after 5 min | 1 | Partially Supported | Cosmetic | High |
| B-01 | Larger grain sections exposed | 1 | Supported |  | High |
| B-02 | Grain size at 5 min | 1 | Supported |  | Medium |
| B-03 | Onset of saturation | 1 | Supported |  | Medium |
| B-04 | Less faceting | 1 | Supported |  | High |
| B-05 | Disordered portion removed first | 1 | Supported |  | Medium |
| C-01 | Less sp² carbon | 1 | Supported |  | Medium |
| C-02 | 44% lower ratio | 1 | Supported |  | High |
| C-03 | First 2 min dominate | 1 | Supported |  | Medium |
| C-04 | PL slope and disorder | 1 | Supported |  | Medium |
| C-05 | Tauc intercept 3.60 eV | 1 | Partially Supported | Minor | Medium |
| C-06 | O 1s energy-loss onset | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | Sheet resistance comparable | 1 | Supported |  | Medium |
| D-02 | Contact resistance nearly halved | 2 | Partially Supported | Major | Medium |
| D-03 | Faceting raises top contact resistance | 1 | Unsupported | Minor | Low |
| D-04 | Removing poorly conducting regions aids injection | 2 | Unsupported | Minor | Medium |
| E-01 | More current at negative bias | 2 | Supported |  | Medium |
| E-02 | Three orders of magnitude | 2 | Partially Supported | Minor | Medium |
| E-03 | Two-terminal curves agree with TLM | 2 | Partially Supported | Minor | Medium |
| E-04 | Weaker capacitance dispersion | 2 | Supported |  | High |
| E-05 | Dispersion indicates fewer interface states | 2 | Partially Supported | Major | Medium |
| E-06 | 15-fold Dit reduction | 2 | Contradicted | Major | Medium |
| E-07 | Substantially lower interface trap density | 2 | Partially Supported | Major | Medium |
| E-08 | Less trapping explains negative-bias current | 2 | Unsupported | Minor | Medium |
| E-09 | More symmetric I–V | 1 | Supported |  | High |
| F-01 | Nucleation layer limits integration | 1 | Supported |  | Medium |
| F-02 | Novelty against prior etching work | 1 | Cannot Evaluate | Minor | Medium |
| F-03 | Nucleation decoupled from interface formation | 1 | Supported |  | High |
| F-04 | Route to high-quality heterointegration | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Wang et al., Mechanical and Electrical Properties of Free-Standing Polycrystal Diamond Membranes, Advanced Science 12, e03986 (2025) | full_text | confirmed |
| C-002 | I. Lungu et al., DC current–voltage and impedance spectroscopy characterization of nCdS/pZnTe HJ, Scientific Reports 14, 12955 (2024) | full_text | confirmed |
| C-003 | I. Lungu et al., Author Correction: DC current–voltage and impedance spectroscopy characterization of nCdS/pZnTe HJ, Scientific Reports 14, 16115 (2024) | full_text | confirmed |
| C-004 | S. Nishida et al., Correlation between the electrical properties of p-Si/n-4H-SiC junctions and concentrations of acceptors in Si, Jpn. J. Appl. Phys. 54, 030210 (2015) | full_text | confirmed |
| C-005 | Y. Lv et al., Mitigating the Thermal Bottleneck in Polycrystalline Diamond Films by Gradient ICP Etching of the Nucleation Layer, Materials 19, 759 (2026) | full_text | confirmed |
| C-006 | J. Anaya et al., Control of the in-plane thermal conductivity of ultra-thin nanocrystalline diamond films through the grain and grain boundary properties, Acta Materialia 103, 141 (2016) | metadata | unverified |
| C-007 | E. I. de Obaldía et al., Study of Atomic Hydrogen Concentration in Grain Boundaries of Polycrystalline Diamond Thin Films, Applied Sciences 11, 3990 (2021) | abstract | confirmed |
| C-008 | H. Yang et al., Transfer Printed Nanomembranes for Heterogeneously Integrated Membrane Photonics, Photonics 2, 1081 (2015) | abstract | confirmed |
| C-009 | G. K. Reeves and H. B. Harrison, Obtaining the specific contact resistance from transmission line model measurements, IEEE Electron Device Letters 3, 111 (1982) | abstract | confirmed |
| C-010 | R. Castagné and A. Vapaille, Description of the SiO2–Si interface properties by means of very low frequency MOS capacitance measurements, Surface Science 28, 157 (1971) | metadata | removed |
| C-011 | A. C. Ferrari and J. Robertson, Interpretation of Raman spectra of disordered and amorphous carbon, Physical Review B 61, 14095 (2000) | abstract | corrected |
| C-012 | J. Klein et al., Limitations of the Tauc Plot Method, Advanced Functional Materials 33, 2304523 (2023) | abstract | confirmed |
| C-013 | M. Tsigkourakos, T. Hantschel, D. K. Simon, et al., “On the Local Conductivity of Individual Diamond Seeds and Their Impact on the Interfacial Resistance of Boron-Doped Diamond Films,” Carbon 79 (2014): 103–112. | metadata | unverified |
| C-014 | P. W. May, W. J. Ludlow, M. Hannaway, P. J. Heard, J. A. Smith, and K. N. Rosser, “Raman and Conductivity Studies of Boron-Doped Microcrystalline Diamond, Facetted Nanocrystalline Diamond and Cauliflower Diamond Films,” Diamond and Related Materials 17, no. 2 (2008): 105–117. | metadata | unverified |
| C-015 | P. Zhang, Y. Y. Lau, R. M. Gilgenbach, Analysis of Current Crowding in Thin Film Contacts from Exact Field Solution, Journal of Physics D: Applied Physics 48, 475501 (2015) | metadata | unverified |
| C-016 | Y. Tang and D. M. Aslam, “Formation of Low-Resistance Contact between Titanium and Lightly Doped Polycrystalline Diamond Using Highly Doped Interlayer,” Diamond and Related Materials 15, nos. 11– 12 (2006): 1958–1961. | metadata | unverified |
| C-017 | Y. Uehigashi, S. Ohmagari, H. Umezawa, H. Yamada, J. Liang, and N. Shigekawa, “Fabrication of p⁺Si/p-Diamond Heterojunction Diodes and Effects of Thermal Annealing on Their Electrical Properties,” Diamond and Related Materials 120 (2021): 108665. | metadata | unverified |
| C-018 | S. J. Cho, D. Liu, A. Hardy et al., Fabrication of AlGaAs/GaAs/Diamond Heterojunctions for Diamond-Collector HBTs, AIP Advances 10, 125226 (2020) | metadata | unverified |

## Appendix C: Limits of this review

- Figures S1–S3 were not supplied; no published version was found.
- Values read from figures carry the stated reading uncertainties; no raw data were available.
- [10] was not read; a 1971 paper on the capacitance method could not be opened and was dropped [C-010]; [16] and several checklist sources were read as abstracts only.
- [8], [26], [27], [28], [30], [32] and other background references were checked as records only.
- The series-resistance analysis is a one-resistor model, not a fit to the devices.
