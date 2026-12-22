# Review of "Current-voltage characteristics and resistive switching in epitaxial La0.67Sr0.33MnO3/SrMnO3/La0.67Sr0.33MnO3 multilayer"

| | |
|---|---|
| Paper | arXiv:2609.31175v1 |
| Notices on the paper | none found on the arXiv page or in a Crossref update query for the journal DOI 10.1021/acsaelm.5c01046; the publisher page was not read |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports I-V curves of LSMO/SMO/LSMO trilayers on STO, LAO and Si. It shows convincingly that the Si-based sample has asymmetric, hysteretic, repeatable current steps while the two oxide-substrate samples have smooth curves. It does not establish the quantitative and explanatory claims built on this: the plotted resistance ratio is about 2.5 rather than 10, the Si sample shows no epitaxial film reflections, the XRD peaks labelled SMO match where substrate K-alpha-2 lines would fall for an unfiltered Cu source, and no measurement supports the trap-band or strain explanation.

**In plain language.** One stack of thin films on silicon changes its resistance abruptly when voltage is swept, and the same recipe on two other supports does not. The change is smaller than stated, it does not appear to stay once the voltage is removed, and the experiments do not show why it happens.

## 2. What the paper establishes

- Smooth, nearly symmetric I-V curves on STO and LAO, with lower current on LAO (B-01, B-02).
- Asymmetric hysteretic switching in the Si-based sample, on both polarities at the widest sweep, over 21 cycles, with a crossing anomaly at positive bias (B-04, B-05, B-10; B-09 in part).
- La, Sr and mixed-valence Mn at the surface (A-12).
- On STO and LAO, predominantly (00l)-oriented films (A-02, in part).
Sweeping at three voltage ranges and overlaying cycles are useful, well-presented checks.

## 3. Main problems

### 3.1 Critical

#### I-1: The film on Si is not shown to be epitaxial (A-03, A-08)

Fig. 1c has no film reflection near 23 or 47 deg, where the STO and LAO films give strong lines. The weak 33 deg feature falls where a forbidden Si reflection is known to appear [C-004] (or could be film of another orientation). The quoted parameters (5.43, 5.41 A) and equal strains of +0.73% cannot both follow from each other. This is the sample that switches. Resolved by grazing-incidence XRD and cross-sectional TEM.

#### I-2: The plotted resistances give a ratio of about 2.5, not 10 (B-06)

Fig. 5: HRS 13.4-16.5 Mohm, LRS 4.7-7.7 Mohm; per-cycle ratio 2.1-2.9. Fig. 4b gives 2.2 at -3.5 V. Elsewhere the branches differ by roughly 4-5 (Fig. 6a near 1 V; inset of Fig. 3a), still short of 10. Two distinct states are shown (B-04), but not the stated ratio. Resolved by stating the read voltage and replotting.

#### I-3: Disorder and trap bands are asserted, not measured (C-05, C-06)

No measurement probes traps or interfaces, Fig. 7 is schematic, and no control removes the SMO layer or the Si interface. Switching at the Si/LSMO interface or its oxide, or through the substrate, is not excluded (these are hypotheses, not findings).

#### I-4: Attribution to substrate strain and substrate choice (D-02, D-01)

One sample per substrate. Substrate changes conductivity, surface oxide and film crystallinity together with strain. LAO, the most strained case claimed, does not switch. Resolved by replicate growths and controls on insulating and conducting Si.

### 3.2 Major

#### I-5: XRD does not identify a separate SMO reflection (A-05, A-06)

In all three insets the peak labelled SMO sits at the substrate Cu K-alpha-2 offset (0.12, 0.22, 0.20 deg calculated; 0.13, 0.22, 0.21 read) at about half height, and the quoted SMO/substrate ratios equal the K-alpha wavelength ratio. Assumption: an unmonochromated Cu source, which the paper does not state.

#### I-6: Strain values do not follow from the quoted parameters (A-07)

The quoted parameters give +0.77/-0.26% (STO) and +0.53/-0.26% (LAO), not -1.2/-0.77 and +1.8/+3.77%.

#### I-7: Theta-2theta data do not show in-plane epitaxy on STO and LAO (A-02)

Only out-of-plane orientation is shown. Resolved by phi scans or reciprocal-space maps.

#### I-8: Raman peaks are not shown to come from the films (A-10, A-11)

303 and 434 cm-1 are listed as second-order Si modes [C-002]; from recollection (unverified) the others also match silicon. No substrate reference is shown, and no hexagonal SMO mode is assigned.

#### I-9: Conduction mechanisms are not identified by the fits (C-02, C-04)

Power-law and Schottky forms are fitted over short ranges without temperature or thickness data. Schottky slopes imply eps_r of about 7 to 29 between branches (d = 70 nm, 300 K, uniform field), against the usual requirement eps_r close to n^2 [C-003].

#### I-10: No stored state is shown for memory use (D-03)

The device falls back to the high-resistance state before zero bias (Figs. 3, 4), so the data show volatile hysteresis. No retention test.

## 4. Minor and cosmetic points

- A-01: Thicknesses are nominal from shot calibration; none is measured on these films.
- A-04: Roughness type (RMS or Ra) and analysed area are not stated; images show particles.
- A-09: The 45 deg and 0 deg schematics fit a cell near 5.46 A, not the pseudo-cubic values quoted beside them; no in-plane relationship is measured.
- A-13: Fit-model dependent value with no uncertainty.
- A-14: Photoelectrons from below 25 nm of LSMO cannot reach the detector in measurable number.
- B-03: No fit or test is shown for the STO or LAO data; strain explanation for LAO is also untested.
- B-07: Steps in Fig. 4a span about 3.4 to 4.6 V.
- B-08: The step in Fig. 4b is about 0.27 microamps.
- B-09: 21 cycles on one device; LRS varies by a factor 1.6 with a downward drift.
- B-11: Ref 47 reports a window above 14; the plotted ratio here is about 2.5.
- B-12: No electrode area is given and no scaling is measured.
- C-01: Exponents describe short segments without uncertainties; 1.2-3.4 V is left unfitted.
- C-03: One exponent over a factor 1.5 in voltage cannot identify trap-free SCLC.
- C-07: Field distribution is neither measured nor modelled.
- C-08: This differs from the trapping model the paper then applies, in which carriers move in a band and are trapped.
- C-09: Ref 29 is a paper on magnetic dots; ref 27 supports the hexagonal structure.
- D-04: Offered as a possibility with no measurement.
- Text: "rapture", "Ohomic", "Volatge" (Fig. 2a axis); ref. 46 repeats ref. 28.

## 6. References

Ref. 27 supports the hexagonal structure of SrMnO3 [C-005]. Ref. 29, cited for the same statement, is by its title a study of magnetic dots and was not read [C-012]. Ref. 47 reports a window above 14 [C-009]; the abstract of ref. 46 states no ratio [C-010]. Ref. 52 supports an exponential trap distribution in SCLC [C-011]. Ref. 60 was not read [C-013].

## 7. Methods

XRD: full-range log scans are shown, but there are no in-plane data, optics are not stated and the K-alpha-2 lines appear to be assigned to SMO. Raman: no silicon reference. XPS: the excess Mn4+ cannot come from below 25 nm of LSMO [C-001]. Devices: area, contacts, compliance, sweep rate and number of junctions are not stated, and there are no controls. Fits: no temperature or thickness dependence. No data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1-4):
1. Replot Fig. 5 with a stated read voltage and ratio.
2. Grazing-incidence XRD and cross-sectional TEM of the Si sample.
3. Controls: LSMO/Si and contact structures without SMO, and Si of different conductivity.
4. Replicate growths, several junctions, area and thickness series.

Further:
5. Monochromated XRD with reciprocal-space maps and phi scans.
6. Retention and pulsed endurance.
7. Temperature-dependent I-V.
8. Raman with a bare-Si reference.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Epitaxy on STO and LAO | established in part |
| A-03: Epitaxy on Si | contradicted |
| B-01: Smooth I-V on oxide substrates | established |
| B-04: Asymmetric hysteretic switching on Si | established |
| B-06: HRS/LRS ratio of about 10 | contradicted |
| C-02: Ohmic and SCLC mechanisms | established in part |
| C-04: Schottky conduction at high field | established in part |
| C-05: Disorder and trap bands | not established |
| D-01: Substrate controls switching | established in part |
| D-02: Importance of lattice strain | not established |
| D-03: Memory and memristive potential | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Layer thicknesses | 1 | Partially Supported | Minor | Medium |
| A-02 | Epitaxy on STO and LAO | 2 | Partially Supported | Major | High |
| A-03 | Epitaxy on Si | 2 | Contradicted | Critical | High |
| A-04 | Surface roughness | 1 | Partially Supported | Minor | Medium |
| A-05 | SMO reflections in XRD | 2 | Contradicted | Major | Medium |
| A-06 | Lattice parameters on STO and LAO | 2 | Unsupported | Major | Medium |
| A-07 | Strain on STO and LAO | 2 | Contradicted | Major | High |
| A-08 | Lattice parameters and strain on Si | 2 | Contradicted | Major | High |
| A-09 | In-plane orientation relationships | 2 | Partially Supported | Minor | Medium |
| A-10 | Raman peaks assigned to the films | 2 | Contradicted | Major | Medium |
| A-11 | SMO hexagonal from Raman | 2 | Unsupported | Major | High |
| A-12 | Cation valences from XPS | 1 | Supported | none | Medium |
| A-13 | Mn3+/Mn4+ ratio | 1 | Partially Supported | Minor | Medium |
| A-14 | Excess Mn4+ from buried SMO | 1 | Contradicted | Minor | High |
| B-01 | Smooth I-V on oxide substrates | 1 | Supported | none | High |
| B-02 | Current level STO vs LAO | 1 | Supported | none | High |
| B-03 | Origin of oxide-substrate nonlinearity | 2 | Unsupported | Minor | High |
| B-04 | Asymmetric hysteretic switching on Si | 2 | Supported | none | High |
| B-05 | Switching on both polarities | 1 | Supported | none | High |
| B-06 | HRS/LRS ratio of about 10 | 2 | Contradicted | Critical | High |
| B-07 | Switching voltage window | 1 | Contradicted | Minor | High |
| B-08 | Size of the current step | 1 | Contradicted | Minor | High |
| B-09 | Cycle-to-cycle consistency | 2 | Partially Supported | Minor | High |
| B-10 | Anomaly at positive bias | 1 | Supported | none | High |
| B-11 | Comparison with other RS devices | 1 | Partially Supported | Minor | Medium |
| B-12 | Low current suits scaling | 2 | Unsupported | Minor | High |
| C-01 | Power-law exponents | 1 | Partially Supported | Minor | Medium |
| C-02 | Ohmic and SCLC mechanisms | 2 | Partially Supported | Major | Medium |
| C-03 | Trap-free SCLC after switching | 2 | Unsupported | Minor | High |
| C-04 | Schottky conduction at high field | 2 | Partially Supported | Major | Medium |
| C-05 | Disorder and trap bands | 2 | Unsupported | Critical | High |
| C-06 | Fermi-level matching at switching | 2 | Unsupported | Major | Medium |
| C-07 | Origin of polarity asymmetry | 2 | Unsupported | Minor | High |
| C-08 | Trap-limited SCLC without conduction band | 1 | Unsupported | Minor | Low |
| C-09 | SMO structure and Neel temperature citation | 1 | Partially Supported | Cosmetic | Medium |
| D-01 | Substrate controls switching | 2 | Partially Supported | Major | High |
| D-02 | Importance of lattice strain | 2 | Unsupported | Critical | High |
| D-03 | Memory and memristive potential | 2 | Partially Supported | Major | High |
| D-04 | Why oxide substrates show no switching | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tanaka et al., Electronic Structure of Strained Manganite Thin Films with Room Temperature Ferromagnetism Investigated by Hard X-ray Photoemission Spectroscopy, arXiv:cond-mat/0410223 (2004) | full_text | confirmed |
| C-002 | Cartoceti et al., Multiwavelength Raman investigation of mono- and few-layer MoS2 grown by Pulsed Laser Deposition on SiO2, arXiv:2607.13211 (2026) | full_text | confirmed |
| C-003 | Shuai et al., Nonvolatile bipolar resistive switching in Au/BiFeO3/Pt, arXiv:1105.3827 (2011) | full_text | confirmed |
| C-004 | Zaumseil, High-resolution characterization of the forbidden Si 200 and Si 222 reflections, J. Appl. Cryst. (2015) | full_text | confirmed |
| C-005 | Hemberger et al., Structural, magnetic, and electrical properties of single-crystalline La1-xSrxMnO3 (0.4 < x < 0.85), Phys. Rev. B 66, 094410 (2002) | full_text | confirmed |
| C-006 | Lanza et al., Recommended Methods to Study Resistive Switching Devices, Adv. Electron. Mater. (2019) | abstract | confirmed |
| C-007 | Pradhan et al., Integration of epitaxial colossal magnetoresistive films onto Si(100) using SrTiO3 as a template layer, Appl. Phys. Lett. 86 (2005) | abstract | confirmed |
| C-008 | Kamba et al., Strong spin-phonon coupling in infrared and Raman spectra of SrMnO3, arXiv:1402.2165 (2014) | full_text | confirmed |
| C-009 | Jammalamadaka et al., Resistive switching in ultra-thin La0.7Sr0.3MnO3/SrRuO3 superlattices, Appl. Phys. Lett. 105 (2014) | abstract | confirmed |
| C-010 | Lee et al., A fast, high-endurance and scalable non-volatile memory device made from asymmetric Ta2O5-x/TaO2-x bilayer structures, Nature Materials (2011) | abstract | confirmed |
| C-011 | Mark and Helfrich, Space-charge-limited currents in organic crystals, J. Appl. Phys. 33, 205 (1962) | abstract | confirmed |
| C-012 | Ulrichs et al., Parametric excitation of eigenmodes in microscopic magnetic dots, Phys. Rev. B 84, 094401 (2011) | metadata | unverified |
| C-013 | Søndenå et al., Electronic structure and magnetic properties of cubic and hexagonal SrMnO3, Phys. Rev. B 74, 144102 (2006) | metadata | unverified |

## Appendix C: Limits of this review

The publisher version (ACS) was not read (HTTP 403), so the findings apply to arXiv v1 only. No raw data were available. Values were read from figures. Several hosts were unreachable, so some sources were read only as abstracts or not at all, and most background references were not checked. Silicon Raman assignments beyond 303, 434 and 520 cm-1 are unverified recollection. The K-alpha-2 finding assumes an unmonochromated Cu K-alpha source. No supplementary material exists on arXiv.
