# Review of "Angular Interplay between Superconducting Ordering and Nonreciprocity Revealed by Angle-Resolved Spectroscopy in Nickelates"

| | |
|---|---|
| Paper | arXiv:2612.05291, version v2 |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Six outside sources that the review mentions only as context were checked at the level of their bibliographic record and are marked unverified; no verdict rests on them. The paper's Supplemental Material was not available, and several claims are judged Cannot Evaluate for that reason.

## 1. Summary

The paper reports a rectified d.c. voltage and a second-harmonic voltage at zero applied field in uncapped Sm0.75Eu0.20Ca0.05NiO2 microdevices (Tc,onset 23.5 K), confined to the superconducting regime, and maps the rectified voltage against the direction and amplitude of a synthesised in-plane current at 2 K. It reads two current windows with twofold and fourfold angular envelopes, matches them to a twofold BKT temperature and a fourfold pulsed critical current measured on the same device, and concludes that the two windows are shaped by phase coherence and by pairing robustness. What holds: the devices superconduct (A-02), the zero-applied-field nonreciprocal signals are confined to the superconducting regime (B-02, B-04), the angular patterns and their symmetry matches are visible in the figures (D-01, D-03, D-05, D-07), and the current-vector switching of the output is reproducible (F-01, F-02). What does not hold as written: the mechanism assignments (D-04, D-08, D-09) and the order-parameter framework (F-05). The single most important reason is that every reported principal axis lies along the contact directions of the eight-terminal disc, and the vector-current geometry alone predicts a fourfold critical current with maxima at 45° (up to a factor √2, about 1.3 observed) and a twofold term from any difference between the contact pairs; the main text shows no reference device or rotated layout to exclude this, and all data come from one device.

**In plain language.** The authors made tiny disc-shaped devices from a nickel-oxide superconductor and found that, when cooled, they let current through more easily in one direction than the other, without any magnet. By steering the current around the disc, they found the effect changes with direction in two different patterns at low and high current, and they argue these patterns reveal two different ingredients of superconductivity. The measurements look real and the switching works, but the same patterns could come from the shape and wiring of the device itself, and the paper does not yet show a test that rules this out.

## 2. What the paper establishes

- **Superconducting microdevices without a capping layer** (A-02): Fig. 1(c) shows a clear transition with onset near 23.5 K and zero resistance below about 10–11 K, along several directions. The growth and reduction conditions are given in enough detail to repeat (Methods A; Topic 6).
- **Nonreciprocal signals at zero applied field, confined to the superconducting regime** (B-02, B-04, B-05): the second harmonic appears only within the transition and peaks at 14 K; the rectified voltage forms current windows that move to lower current as temperature rises. The normal-state null is a useful built-in control (P-7).
- **A reproducible angle–current rectification map** (C-03, and the observations within C-02 and C-04): the map has a strongly anisotropic band with visible twofold and fourfold components.
- **Matching angular symmetries** (D-01, D-03, D-05, D-07): the temperature at which the I–V exponent reaches 3 is about 14.4 K along 0° and 11.0 K along 90° (twofold), the pulsed switching current is about 0.83 mA at 0° and 1.06 mA at 45° (fourfold), and the low- and high-current rectification regimes share these symmetries and axes.
- **Reconfigurable rectification** (F-01, F-02): alternating the current direction between 90° and 180° switches the output between about −6 mV and 0 at 650 μA and between 0 and about +5 mV at 850 μA, reproducibly over some twenty cycles each.
- **Correct supporting numbers and statements** (B-01, A-04, F-03, E-03, E-06): Eq. (1) is correct; the cited demultiplexer has 14 JoFETs for 8 outputs; the paper states plainly that its data do not identify the underlying symmetry-breaking order.

## 3. Main problems

### 3.1 Critical

**F-05: the order-parameter framework.** The abstract's closing claim, that the findings "support an order-parameter framework that organizes diverse mechanisms of superconducting nonreciprocity", has no testable content in the paper: the framework appears only as the schematics of Fig. 1(a,b), with no model, equation or prediction. Under the rubric a statement that cannot be tested is not established. Its experimental basis is D-09, which stands only in a narrower form (Section 3.2). Resolution: state the framework as a model with predictions (for example, how each window's anisotropy should scale with Js and |Δ|) and test them against the angle- and temperature-resolved data.

### 3.2 Major

**Geometric and single-device confound for the mechanism assignments (C-01, C-04, D-04, D-08, D-09, E-02).** In the eight-terminal disc (Fig. 2a; Methods B), ϕ = 0° and 90° put the whole current through one contact pair and ϕ = 45° splits it equally (I0/√2 per pair). Any threshold set where current enters the disc, for example by current crowding, which reduces the measured critical current at sharp turns [C-002], then gives a fourfold Ic(ϕ) with maxima at 45° and a ratio of up to √2 ≈ 1.41; the measured ratio is about 1.3 (D-05). Any difference between the two pairs gives a twofold term with axes at 0°/90°. These are exactly the symmetries and axes reported for TBKT(ϕ), Ic(ϕ) and both rectification windows (Figs. 3b–e). The paper's statement that the axes "do not follow the electrode geometry" (E-02) is not supported by anything in the main text: every axis lies on a contact direction, and the crystal orientation relative to the contacts is not stated. All d.c. benchmarks were taken "on the same sample" (Methods C), so device-specific geometry or inhomogeneity cannot be separated from the material. In addition, the high-current window must follow Ic(ϕ) for any rectifier, since it is bounded by the two polarities' critical currents (C-05, D-07), so that match shows nothing about what sets Ic. The earlier work [22] [C-005] used gold and ring-shaped reference devices for exactly this purpose and found a stiffness axis off the lattice axes; no such control is shown here. Resolution: the same measurements on an isotropic reference superconductor patterned into the identical disc, and on a second device with the contacts rotated relative to the crystal axes.

**Phase stiffness from a direction-dependent BKT temperature (D-02, D-04).** The α = 3 temperature varies by about 3 K with current direction (D-01). In a homogeneous film the BKT transition is a single transition of the whole film, so a direction-dependent TBKT is not by itself a direction-dependent stiffness (reviewer's reasoning from standard BKT theory). Inhomogeneity and finite size produce resistive tails and shift the current scale of the nonlinearity [C-001]. The α = 3 temperature along 0° (≈ 14.4 K) also lies where Fig. 1(c) still shows about 10–15 % of the normal-state resistance. The I–V curves and α(T) are not shown and no uncertainties are given. Resolution: the α(T) data with uncertainties, and a direction-resolved stiffness measurement (kinetic inductance along 0° and 90°).

**Two windows and their envelopes (C-02, C-04).** The division of the rectification band into two windows rests on dashed curves drawn on Fig. 2(c) with no stated rule; the text concedes that at some angles only one broadened window is seen, and the two regimes overlap in current (about 600–950 μA and 700–1000 μA). The symmetries are named without harmonic fits or amplitudes, and the polar plots' radial axes start at 600–700 μA or 10 K, which makes modest anisotropies look large. Resolution: switching currents extracted by a stated rule and fitted to cos 2ϕ and cos 4ϕ terms with uncertainties, plotted from zero, together with the transverse channel as in [C-004].

**"Zero-field" and "intrinsic" (B-06, E-01, E-05).** Zero field means zero applied field. The residual field of the magnet is not stated, although the same runs swept to 8–12 T, and diode effects in ordinary films appear with fields "as small as 1 Oe" or from the fringing field of a magnetic layer [C-003]; the paper itself mentions intrinsic magnetism of this compound. The exclusion of trapped flux, heating, fabrication, contact and strain effects is placed in Supplementary Section S5, which was not available, so the intrinsic claim cannot be evaluated. Resolution: Section S5, field-symmetric data around zero field after demagnetising the magnet, and a second device.

**Depairing identification (D-06).** Ic is called the depairing current, but device dimensions, pulse width and duty cycle are not given, so the current density cannot be compared with a depairing estimate; current crowding, edge vortex entry and heating all give a sharp dV/dI maximum below depairing [C-002]. Resolution: dimensions, current density versus a GL depairing estimate, and Ic versus pulse width.

**Vector-current method (C-01).** The synthesis recipe is clear, but the current distribution, the phase lock at mA currents, the voltage-contact assignment and the device dimensions are not shown in the main text (Section S4 not available), so ϕ is the nominal, not the local, current direction.

## 4. Minor and cosmetic points

- B-03 (Contradicted): Fig. 1(d) shows the 4 T and 12 T signals at 2 K (about −0.08 and −0.13 mV) larger in magnitude than the 0 T peak (about −0.07 mV), opposite to "progressively suppressed".
- B-07: Eq. (1) predicts |V2ω| = |Vd.c.|, but the figures give about 0.07 mV versus 5 mV, a factor of about 70, with different frequencies (17.777 Hz versus 10 kHz) and no rms/amplitude convention stated.
- C-03: the relation Vd.c.(ϕ+π) = −Vd.c.(ϕ) is guaranteed by the reconstruction V∥ = Vx sinϕ + Vy cosϕ and is a consistency check, not a test.
- C-05: the step-like windows indicate switching between two polarity-dependent thresholds (half-wave switching implies R ≈ π·5 mV/0.85 mA ≈ 18 Ω in the resistive half-cycle); a "fluctuation" origin is not shown.
- C-06, C-07: two thresholds at some angles, and a signal that arises near the critical current rather than "deep in the zero-resistance state".
- F-04: the demultiplexer proposal is not demonstrated; the output is a dissipative voltage (about 4 μW per node by the reviewer's estimate) at 2 K, unlike the ±2 μA, 50 mK supercurrent demultiplexer it is compared with [C-006].
- A-01: "maximally preserves superconductivity" has no comparison behind it in the main text.
- A-03, P-3: the composition is written Sm0.95−xCa0.05EuxNiO2 throughout but x = 0.20 in Methods; "~10 nm" (text) versus "~9 nm" precursor (Methods); no structural data in the main text.
- Fig. 1(e) legend lists six temperatures but about five windows are visible; the 20 K and 30 K colours are hard to tell apart (B-05).
- "Continuously rotating" current: in practice a fixed-direction a.c. current stepped in 10° increments.
- No uncertainties on Tc, TBKT, Ic or the rectified voltages (Topic 7).

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [22] Xu et al. [C-005]: Supports in part. Same method and α = 3 criterion, different compound and substrate; it adopts rather than tests the identification of a direction-dependent TBKT with a direction-dependent stiffness, and it used reference devices this paper does not show.
- [23] Zhang et al. [C-004]: Supports. Angle-resolved nonreciprocity constrains symmetry axes; it fits harmonics in both channels, a practice not followed here.
- [59] Hou et al. [C-003]: Could not access its use (cited only in the missing Supplemental Material); read in full, it shows extrinsic diode effects in ordinary films at fields of order 1 Oe, which defines what the zero-field and intrinsic claims must exclude.
- [48] Paghi et al. [C-006]: Supports the hardware counts in F-03.
- [26] Chow et al. [C-007] (abstract): supports A-04.
- Record checks of 65 references found no mismatch and no retraction; corrections are attached to [31] and [32], which no judged claim uses. Refs. [52]–[66] are cited only in the unavailable Supplemental Material.

## 7. Methods

- Topic 1, vector-current scheme and geometry: gap (no current-distribution analysis, dimensions or reference device).
- Topic 2, rectification and second-harmonic detection: normal-state null shown (sound); magnitudes of the two readouts not reconciled, conventions and residual field not stated (gap).
- Topic 3, BKT analysis: gap (no α(T) data or uncertainties; tension with R(T)).
- Topic 4, angular analysis and presentation: gap (undescribed window separation, no harmonic fits, suppressed radial origins).
- Topic 5, critical current and heating: gap (no pulse parameters, no dimensions; about 4 μW dissipation in the rectifying state).
- Topic 6, samples: growth conditions sound and complete; structural, compositional and strain data not in the main text.
- Topic 7, replication and uncertainties: gap (one device, no uncertainties).
- Topic 8, availability: gap (Supplemental Material not posted; data on request).

## 8. What would settle the open questions

1. **(Resolves the main Major findings and the basis of F-05)** The same rectification map, TBKT(ϕ) and Ic(ϕ) measured on an isotropic reference superconductor (for example NbN) patterned into the identical eight-terminal disc, and on a second nickelate device with its contacts rotated relative to the crystal axes. If the reference shows a fourfold Ic with a ratio near 1.3–1.4 at 45°, the fourfold pattern is geometric; if the nickelate axes rotate with the crystal, they are material.
2. **(Resolves F-05)** A stated model of the proposed framework with quantitative predictions tested against the data.
3. The Supplemental Material, in particular Sec. S5 (extrinsic mechanisms), Sec. S4 (current distribution), Figs. S17 and S22.
4. Vd.c. and V2ω versus small perpendicular fields of both signs around zero after demagnetising the magnet, with the residual field stated.
5. The α(T) curves with uncertainties for 0° and 90°, R(T) at low current along the same directions, and a direction-resolved stiffness measurement.
6. Window boundaries extracted by a stated rule, fitted with cos 2ϕ and cos 4ϕ terms with uncertainties; the transverse channel.
7. Device dimensions, Ic versus pulse width, and the window boundaries versus a.c. frequency.
8. V2ω and Vd.c. compared at the same frequency, current and temperature.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: devices retain a superconducting transition, Tc,onset = 23.5 K | established |
| B-06: zero-field superconducting nonreciprocity in capping-free devices | established in part |
| E-01: the nonreciprocity is intrinsic | not established (evidence in missing Sec. S5) |
| C-02: two distinct anisotropic rectification windows | established in part |
| C-04: twofold low-current and fourfold high-current envelopes | established in part |
| D-04: low-current envelope tracks phase stiffness | established in part |
| D-08: high-current envelope tracks pairing robustness | established in part |
| D-09: direct correspondence between nonreciprocity, phase coherence and pairing amplitude | established in part |
| F-02: current-vector programming gives reconfigurable field-free rectification | established |
| F-05: findings support an order-parameter framework | not established |

## Appendix A: Verdict for every claim

Counts: 16 Supported, 13 Partially Supported, 3 Unsupported, 1 Contradicted, 5 Cannot Evaluate (38 claims).

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Capping-free cryogenic process "maximally preserves" superconductivity | 2 | Partially Supported | Minor | Medium |
| A-02 | Devices retain a superconducting transition, Tc,onset = 23.5 K | 1 | Supported | none | High |
| A-03 | ~10-nm epitaxial films on LSAT | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Tc approaching 40 K reported in Sm-based films [26] | 1 | Supported | none | High |
| B-01 | Eq. (1) | 1 | Supported | none | High |
| B-02 | Zero-field V2ω absent in normal state, peaks at 14 K, vanishes at zero resistance | 2 | Supported | none | Medium |
| B-03 | With field, the V2ω peak shifts down and is "progressively suppressed" | 1 | Contradicted | Minor | Medium |
| B-04 | Vd.c. defines a rectification window in the dissipative range | 1 | Supported | none | High |
| B-05 | Window shifts to lower current with temperature | 1 | Supported | none | Medium |
| B-06 | Signals absent outside the superconducting regime, "establishing zero-field superconducting nonreciprocity" | 2 | Partially Supported | Major | Medium |
| B-07 | Figs. 1(d) and 1(e) are views of the same nonreciprocal regime | 2 | Partially Supported | Minor | Medium |
| C-01 | Vector-current synthesis yields a meaningful two-dimensional map | 2 | Partially Supported | Major | Medium |
| C-02 | Two distinct rectification windows | 2 | Partially Supported | Major | Medium |
| C-03 | Vd.c.(ϕ+π) = −Vd.c.(ϕ) | 1 | Supported | none | High |
| C-04 | Twofold low-current and fourfold high-current envelopes | 2 | Partially Supported | Major | Medium |
| C-05 | The window reflects the range where superconducting fluctuations are active | 2 | Partially Supported | Minor | Medium |
| C-06 | At least two distinct nonreciprocal thresholds | 2 | Partially Supported | Minor | Medium |
| C-07 | Map extends "deep in the zero-resistance state" | 1 | Partially Supported | Minor | High |
| D-01 | TBKT(ϕ) is twofold with maxima at 0°/180° | 2 | Supported | none | Medium |
| D-02 | The nonlinear I–V probes the phase stiffness | 2 | Partially Supported | Major | Medium |
| D-03 | Low-current rectification has the same twofold symmetry and axis as TBKT(ϕ) | 2 | Supported | none | Medium |
| D-04 | The match supports a phase-coherence origin of the low-current window | 2 | Partially Supported | Major | Medium |
| D-05 | Ic(ϕ) is fourfold with maxima near 45° | 2 | Supported | none | Medium |
| D-06 | Ic is the depairing critical current | 2 | Cannot Evaluate | Major | Medium |
| D-07 | High-current rectification reproduces the symmetry and axes of Ic(ϕ) | 2 | Supported | none | Medium |
| D-08 | The high-current anisotropy follows the angular variation of pairing stability | 2 | Partially Supported | Major | Medium |
| D-09 | Direct correspondence between nonreciprocity, phase coherence and pairing amplitude | 3 | Partially Supported | Major | Medium |
| E-01 | The zero-field nonreciprocity is intrinsic | 2 | Cannot Evaluate | Major | Medium |
| E-02 | Principal axes do not follow the electrode geometry | 2 | Unsupported | Major | Medium |
| E-03 | Polarity reversals cannot come from a fixed contact asymmetry | 1 | Supported | none | Medium |
| E-04 | Rectification and second harmonic show consistent evolution (Fig. S17) | 2 | Cannot Evaluate | Minor | Medium |
| E-05 | Extrinsic explanations are difficult to reconcile with the data (Sec. S5) | 2 | Cannot Evaluate | Major | Medium |
| E-06 | The observations do not uniquely identify the symmetry-breaking order | 1 | Supported | none | High |
| F-01 | Reversible switching of the rectified output by current direction and amplitude | 2 | Supported | none | High |
| F-02 | Current-vector programming gives reconfigurable field-free rectification | 2 | Supported | none | Medium |
| F-03 | Hardware count of the demultiplexer in [48] | 1 | Supported | none | High |
| F-04 | A single anisotropic rectifying node could replace much of a switching network | 2 | Unsupported | Minor | Medium |
| F-05 | The findings support an order-parameter framework for nonreciprocity | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Benfatto, Castellani and Giamarchi, PRB 80, 214506 (2009) | full_text | confirmed |
| C-002 | Clem and Berggren, PRB 84, 174510 (2011) | full_text | confirmed |
| C-003 | Hou et al., PRL 131, 027001 (2023) [ref. 59] | full_text | confirmed |
| C-004 | Zhang et al., Nat. Mater. 23, 356 (2024) [ref. 23] | full_text | confirmed |
| C-005 | Xu et al., Nat. Commun. 16, 6780 (2025) [ref. 22] | full_text | confirmed |
| C-006 | Paghi et al., Nat. Commun. 16, 8442 (2025) [ref. 48] | full_text | confirmed |
| C-007 | Chow, Luo and Ariando, Nature 642, 58 (2025) [ref. 26] | abstract | confirmed |
| C-008 | Wakatsuki et al., Sci. Adv. 3, e1602390 (2017) [ref. 10] | metadata | unverified |
| C-009 | Lyu et al., Nat. Commun. 12, 2703 (2021) [ref. 33] | metadata | unverified |
| C-010 | Villegas et al., Science 302, 1188 (2003) [ref. 41] | metadata | unverified |
| C-011 | Wang, Lee and Goodge, Annu. Rev. Condens. Matter Phys. 15, 305 (2024) [ref. 36] | metadata | unverified |
| C-012 | Grutter et al., PRB 114, 194505 (2026) [ref. 50] | metadata | unverified |
| C-013 | Wakatsuki and Nagaosa, PRL 121, 026601 (2018) [ref. 55] | metadata | unverified |

The unverified sources are mentioned only as context (what the paper cites, or the usual expectation); no verdict rests on them.

## Appendix C: Limits of this review

- The Supplemental Material (Figs. S2, S4, S7–S17, S21, S22; Secs. S4, S5; Refs. [52]–[66] as used there) was not supplied and is not on arXiv. Claims A-03, D-06, E-01, E-04 and E-05 are Cannot Evaluate for this reason, and the alternatives in Section 3.2 may be addressed there.
- Values read from figures (TBKT, Ic, V2ω, Vd.c., resistance ratios) are the reviewer's readings of rasterised plots and carry an uncertainty of a few per cent of full scale; the polar-plot readings assume the radial origin printed on each axis.
- The point that a homogeneous film has a single BKT transition is the reviewer's reasoning from standard theory; no source for it was opened in this run.
- Six outside sources were checked only at the record level (Appendix B).
- The run was automated; no human checked the review. No sub-agents were used.
- The raw data are available only on request and were not examined.
