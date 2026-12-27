# Review of "Direct Validation of Superconductivity through Contact-Free Detection of Persistent Supercurrents Using Room-Temperature Quantum Magnetometry"

| | |
|---|---|
| Paper | arXiv:2609.02995, v1 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper field-cools known cuprate superconductors in liquid nitrogen, moves them by hand into a shielded optically pumped magnetometer, and watches the field as they warm. Abrupt steps of 17 pT to 5.6 nT appear, one polarity reversal is shown, and a ferrite rod recovers the signal at 2 cm. These observations are credible and consistent with loss of trapped flux. The step is not yet a demonstrated validation test: no cooled blank or non-superconducting control is measured, no temperature is recorded, and in the YBCO traces part of the signal remains after the step and grows with cooling field, contrary to the statement that it returns to background. By their scale bars the two YBCO chips are longer than the "sub-100 µm" stated.

**In plain language.** A magnet-cooled superconductor keeps a little magnetism that disappears when it warms, and the paper shows a room-temperature sensor can see this. It does not yet show that the same kind of jump could not come from something else. The samples are also somewhat bigger than described.

## 2. What the paper establishes

- A commercial zero-field magnetometer resolves steps of tens of pT inside its shield (A-01, A-03).
- Field-cooled YBCO chips and a REBCO tape piece give abrupt, repeatable steps on warming (Figs. 3-6), with no contacts or pickup coils (G-01).
- Step size rises with cooling field and levels off above about 15 mT (C-02, C-03).
- A 15 mm ferrite rod restores the step at 21 mm to about its short-range size, and the signal is detected from centimetre distance (E-02, E-03).

Raw time traces are shown with repeats, and the sensor geometry is drawn with distances.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Part of the signal does not disappear at the step (B-03)

The text says the field returned to a background comparable to the bare stick. In Fig. 3b the level after the step is 174-195 pT from the pre-insertion level, against about 75 pT for the stick. In Fig. 4 the offset is roughly 30-50 pT at 3.4 mT and 180-285 pT at 530 mT (±10 pT reading), as large as or larger than the step at the two higher fields. The paper's own traces therefore contradict the statement. Reading the levels as merely of the same order as the stick's does not remove the excess, about 100-120 pT of a 290 pT step. A surviving superconducting fraction, magnetic material on the sample or holder, or a variable stick background could all produce it. Withdrawing the sample after the step and measuring a cooled blank would separate these.

#### I-2: Superconducting origin is not isolated from alternatives (B-01, B-02, B-04, B-05)

Only known superconductors were measured. The exclusion of magnetism rests on one polarity reversal (different field magnitudes, 0.2 and 0.1 mT) and on the argument that a ferromagnet magnetizes spontaneously. Magnetic remanence set during field cooling also follows the applied field, and no zero-field YBCO run is described (Fig. 4f plots 0 pT at 0 mT without a trace). An abrupt loss just after leaving liquid nitrogen would need an ordering temperature between 77 K and room temperature, which is unlikely for a clean chip but untested. Hirsch and Marsiglio (C-005), who propose trapped flux as a test, argue that a non-decaying trapped moment does establish superconductivity; here persistence is followed for seconds. They also note that not all superconductors trap flux, so a null would not exclude it.

#### I-3: No temperature is measured (B-07)

All traces are against time. No Tc is reported, so the statement that the method identifies the transition temperature, and the abstract's "temperature-dependent magnetic field", are not shown.

#### I-4: Sample size is overstated (F-01, F-02)

The scale bars give chips of about 280 × 130 µm (Fig. 3a) and 135 × 65 µm (Fig. 4a). Signals from the smaller chip are shown at short range; the 2 cm ferrite measurement used the larger one. The statement that samples smaller than 100 µm can be detected from 2 cm is therefore not shown, although the small chip's short-range steps (54-170 pT) and the rod's performance make it plausible. Thickness is not given.

#### I-5: Attribution to the Earth's field is not tested (D-03)

Three traces show a 20 pT step with no applied magnet. The size fits an order-of-magnitude scaling of the 4 mT result (about 70 pT), but the field at the cooling position was not measured, nulled or reversed, and the laboratory contains NdFeB magnets.

#### I-6: Screening and high-pressure claims are not demonstrated (G-02, G-03)

Each run is one hand-handled sample. No batch, false-positive rate or pressure cell was tested. Signal size may not be the obstacle: a trapped moment of order 1.6e-8 A m^2 reported for an H3S sample (C-004) would give about 550 pT at 18 mm, though that is a saturated value at 30 K after cooling in a higher field than used here. Cell remanence, cooling, magnetization and transfer remain open.

## 4. Minor and cosmetic points

- The OPM gives field steps, not absolute fields; baselines are arbitrary (A-04).
- Ranking the readout above resistance and Meissner tests is not shown; a verified trapped moment is nonetheless good evidence (G-07; [19] read in abstract only).
- Coil check: 122 pT measured against 163 pT calculated, 25% low (A-02).
- The collapse is plausibly at Tc but unmeasured (B-06).
- Linear low-field rise rests on three points (C-01).
- 5.56 nT exceeds the ±5 nT range quoted for this sensor family (D-01); "more than an order of magnitude" is 8.8 against the largest YBCO value (D-02).
- The "first observation" of ambient-field-induced supercurrent is contradicted by earlier imaging of flux trapped on cooling in fields comparable to the Earth's (D-04, C-003).
- Text gives 6 mm where the figure and caption give about 10 mm; the dipole prediction is 71 pT against 90 pT measured (E-01).
- Longer rods, type-I loops and lower-Tc precision work are untested (E-04, G-04, G-05); the "new paradigm" sentence is not testable (G-08).
- SQUIDs have given quantitative trapped moments on microscopic DAC samples (G-06).
- Fig. 1c caption says Tc < 77 K; it should evidently read above 77 K. The 0 mT point and error bars in Fig. 4f are undefined.

## 6. References

Supported in part: [13] (a different cuprate), [20], [21] (its 2025 author correction concerns flux creep), [29] (micrometre stand-off). Does not support: [14], a photoluminescence study cited for DAC constraints and laser damage. Read in abstract only and not settled: [19], [26], [27], [28]. References [15] and [17] are retracted and labelled so in the paper's list; they are cited as examples of controversy.

## 7. Methods

Sound: blank insertion, coil check, repeated raw traces, clear geometry drawings. Gaps: no cooled blank or magnetic control, no thermometry, undescribed sensor settings and step extraction, undefined error bars, cooling field not measured, data on request only.

## 8. What would settle the open questions

1. Field-cool stick, tape and foam alone, and a non-superconducting magnetic control, at both polarities (I-1, I-2).
2. Record temperature during warm-up and compare the step temperature with an independent Tc (I-3).
3. Withdraw the sample after the step and compare with the pre-insertion level (I-1).
4. Cool the tape in nulled and reversed ambient fields (I-5).
5. Measure a crystal below 100 µm at 2 cm with the rod (I-4).
6. Measure a loaded and an empty pressure cell (I-6).

Items 1-3 are the smallest set that addresses the main doubt. There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: one-step validation by remnant supercurrents | established in part |
| B-02: transition identified by collapse and reversal | established in part |
| D-03: Earth-field supercurrents detected | established in part |
| E-03: centimetre-scale detection with ferrite | established |
| F-01: detection from sub-100 µm YBCO | established in part |
| G-01: no contacts, coils or integrated sensors | established |
| G-02: scalable high-throughput screening | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Background noise | 1 | Supported | none | High |
| A-02 | Coil test of accuracy | 1 | Partially Supported | Minor | High |
| A-03 | Stick background | 1 | Supported | none | High |
| A-04 | Absolute field | 2 | Partially Supported | Minor | High |
| B-01 | One-step validation | 2 | Partially Supported | Major | Medium |
| B-02 | Transition signature | 2 | Partially Supported | Major | Medium |
| B-03 | Return to background | 1 | Contradicted | Major | High |
| B-04 | Excluding spurious origins | 2 | Unsupported | Major | High |
| B-05 | Ferromagnet exclusion | 2 | Unsupported | Major | High |
| B-06 | Cause of the collapse | 1 | Partially Supported | Minor | Medium |
| B-07 | Identifying Tc | 2 | Unsupported | Major | High |
| C-01 | Linear at low field | 1 | Partially Supported | Minor | Medium |
| C-02 | Saturation | 1 | Supported | none | Medium |
| C-03 | Trend reproducible | 1 | Supported | none | Medium |
| D-01 | REBCO signal size | 1 | Partially Supported | Minor | Medium |
| D-02 | Order of magnitude | 1 | Partially Supported | Minor | High |
| D-03 | Earth-field supercurrents | 2 | Partially Supported | Major | Medium |
| D-04 | First observation | 3 | Contradicted | Minor | High |
| E-01 | Dipole decay | 1 | Partially Supported | Minor | High |
| E-02 | Ferrite restores signal | 1 | Supported | none | Medium |
| E-03 | Centimetre-scale detection | 1 | Supported | none | High |
| E-04 | Longer rods | 1 | Unsupported | Minor | High |
| F-01 | Sub-100 µm samples | 2 | Partially Supported | Major | High |
| F-02 | Small samples at 2 cm | 2 | Unsupported | Major | High |
| G-01 | No contacts or coils | 1 | Supported | none | High |
| G-02 | High-throughput screening | 2 | Partially Supported | Major | High |
| G-03 | Diamond anvil cells | 3 | Unsupported | Major | High |
| G-04 | Type-I superconductors | 2 | Unsupported | Minor | Medium |
| G-05 | Lower-Tc extension | 2 | Unsupported | Minor | High |
| G-06 | SQUID limitation | 2 | Partially Supported | Minor | Medium |
| G-07 | More compelling validation | 2 | Partially Supported | Minor | Medium |
| G-08 | New paradigm | 3 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Zhao, R. Mammei and D. Fujimoto, QuSpin Zero-Field Magnetometer Characterization for the TUCAN Experiment, arXiv:2408.02941 (2024) | full_text | confirmed |
| C-002 | W. Evans et al., Quantum magnetic imaging of current density in lithium-ion batteries, arXiv:2512.01125 (2025) | full_text | confirmed |
| C-003 | R. T. Kapur et al., Elimination of Flux Trapping in Superconducting Circuits in Ambient Magnetic Fields, arXiv:2606.27415 (2026) | full_text | confirmed |
| C-004 | V. S. Minkov et al., Magnetic flux trapping in hydrogen-rich high-temperature superconductors, Nat. Phys. 19, 1293 (2023) | full_text | confirmed |
| C-005 | J. E. Hirsch and F. Marsiglio, Flux trapping in superconducting hydrides under high pressure, Physica C 589, 1353916 (2021) | full_text | confirmed |
| C-006 | J. E. Hirsch and F. Marsiglio, Further analysis of flux trapping experiments on hydrides under high pressure, Physica C 620, 1354500 (2024) | abstract | confirmed |
| C-007 | L. Z. Deng et al., Ambient-pressure 151-K superconductivity in HgBa2Ca2Cu3O8+δ via pressure quench, Proc. Natl. Acad. Sci. USA 123, e2536178123 (2026) | full_text | confirmed |
| C-008 | S. Y. Dai et al., Theory and experiments of pressure-tunable broadband light emission from self-trapped excitons in metal halide crystals, Mater. Today Phys. 30, 100926 (2023) | full_text | confirmed |
| C-009 | Y. J. Kim et al., Magnetic microscopic imaging with an optically pumped magnetometer and flux guides, Appl. Phys. Lett. 110, 043702 (2017) | full_text | confirmed |
| C-010 | L. Yao and S. J. Xu, Long-range, high-resolution magnetic imaging of nanoparticles, Angew. Chem. Int. Ed. 48, 5679 (2009) | abstract | confirmed |
| C-011 | K. A. Müller, M. Takashige and J. G. Bednorz, Flux trapping and superconductive glass state in La2CuO4-y:Ba, Phys. Rev. Lett. 58, 1143 (1987) | abstract | confirmed |
| C-012 | C. Z. Qin et al., Symmetry-breaking thermomagnetic dynamics of ferrofluid, Proc. Natl. Acad. Sci. USA 123, e2536008123 (2026) | abstract | confirmed |
| C-013 | V. S. Minkov et al., Author Correction: Magnetic flux trapping in hydrogen-rich high-temperature superconductors, Nat. Phys. (2025) | full_text | confirmed |

## Appendix C: Limits of this review

No supplementary material or raw data exist or were supplied. Values from figures are readings from the images. Sources [19], [26], [27], [28] were read in abstract only; the manufacturer's sensor specification page was blocked, so the dynamic range rests on a third-party paper about an earlier generation (C-002) and a Gen-3 linearity study (C-001). Reference [7] was not record-checked (rate limit) and [5] has no DOI. Prior work on optically pumped magnetometry of trapped flux was searched only briefly; none was found, which does not show there is none.
