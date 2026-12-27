# Review of "Angular Interplay between Superconducting Ordering and Nonreciprocity Revealed by Angle-Resolved Spectroscopy in Nickelates"

| | |
|---|---|
| Paper | arXiv:2612.05291v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports zero-field rectification in an infinite-layer Sm-Ca-Eu nickelate disc, maps it against current direction and amplitude, and links a low-current band to phase stiffness and a high-current band to pairing. A nonzero, strongly angle-dependent rectified voltage below the transition, and switching of it by the drive direction, are shown in one device. The link to phase coherence and pairing is not established: it rests on a resemblance of angular patterns, the low-current pattern has comparable twofold and fourfold parts, the two curves coincide over most angles, and a rectification band must sit near the switching current whatever causes it. Several statements also disagree with the plotted data, among them the field dependence of the second-harmonic signal and the agreement of the two readouts.

**In plain language.** The device passes alternating current unevenly in some directions and current ranges, without any applied magnetic field. The paper reads two different properties of the superconductor from the shape of this pattern. The data shown do not yet support that reading, and ordinary causes have not been ruled out by measurement.

## 2. What the paper establishes

- The device goes superconducting, with onset near 23.5 K (A-02).
- A rectified voltage exists at zero field in current intervals that move to lower current as temperature rises (B-07), and no d.c. signal is seen at 30 K (B-05, in part).
- The high-current curve is mainly fourfold (C-03), the pulsed switching current is mainly fourfold (D-04), and the two agree in symmetry and axes (E-02).
- The α = 3 temperature is twofold (D-01).
- The drive direction and amplitude select the sign and presence of the voltage repeatably (F-01). The sign reversal under φ → φ+π follows from the definitions (C-04).
- The vector-current sweep with two synchronized sources is a practical way to cover many directions on one device.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The two readouts do not agree (B-04, B-01)

At 14 K and 250 µA, Fig. 1e gives about 5 mV rectified voltage and Fig. 1d about 0.07 mV second harmonic, although Methods B says the two were compared at these settings. Eq. (1) predicts equal peak amplitudes; a threshold-type response predicts a ratio of order one. So the two readouts do not corroborate each other. A different frequency or a detection-phase error could explain the gap; neither is discussed. The narrower statement that holds is that a zero-field rectified voltage and a weak 2ω signal appear below the transition in one device. A simultaneous same-frequency measurement would settle it.

#### I-2: The rectification windows are not explained or tied to dissipation (B-06)

The windows are flat-bottomed with near-vertical edges and nearly the same depth from 2 to 20 K, although at 20 K the resistance is about 0.8 of its 30 K value. A time-averaged static or simply hysteretic I-V under a sine drive does not return abruptly to zero above a window (C-004 shows peaked shapes). This is the review's derivation, not a demonstration that the data are wrong. Measured ±I d.c. I-V curves and the voltage they predict would settle it.

#### I-3: Two windows and their symmetries (C-01, C-02, C-06)

A second band is resolved only within roughly 35° of 90° and 270°; elsewhere the dashed curves coincide. From the low-current curve the review finds a twofold term of about +98 µA and a fourfold term of about -88 µA (±15 µA readings), so it is not predominantly twofold. Two bands in those ranges do show two current thresholds there, but not two processes. Stated boundary criteria and Fourier weights at all 36 angles would settle it.

#### I-4: The stiffness and pairing benchmarks are not established as such (D-02, D-03)

No I-V curves are shown. At the quoted TBKT the resistance in Fig. 1c is still 4-16% of its 30 K value (probe current not stated). The switching current is called the depairing current without device dimensions, a current density, temperature scaling or pulse parameters. A preprint on the same composition by overlapping authors, not cited here (C-001), reports these d.c. quantities and tests temperature scaling on its own data.

#### I-5: The link between nonreciprocity, phase coherence and pairing (E-01, E-03, E-04, E-09)

TBKT falls steadily from 0° to 90°, whereas the low-current curve rises to a maximum near 45° before falling; only the twofold axis is shared. A rectification band lies at the switching current for any mechanism, so resemblance to switching-current anisotropy is expected and does not identify what causes the asymmetry. No measurement discriminates vortex unbinding, and no testable framework is given. The narrower statement: the angular positions of the bands resemble two pulsed d.c. patterns. Following both envelopes and both benchmarks with temperature and field would test more.

#### I-6: Pulsed critical current shows no polarity difference (E-05)

Theory allows unequal depairing thresholds (C-010, C-011), but Fig. 3d gives Ic equal at φ and φ+180° within about 3 µA, while thresholds able to make the observed bands would differ by about 100 µA. All four quadrants also mirror one another. The preprint plots the even average of Ic+ and Ic- (C-001); if this figure does too, it is not stated, and reporting Ic+ and Ic- would settle it. If instead the values are unaveraged, the pulsed data do not show the proposed mechanism.

#### I-7: Extrinsic causes are not excluded in the main text (E-07, E-08)

The argument that a fixed contact or geometric asymmetry cannot give the polarity reversal does not hold for reversal with direction: by Methods B the drive at φ+π is the drive at φ shifted by half a period, so the projected voltage reverses for any fixed asymmetry. Edge asymmetry and remanent flux give zero-field diode effects in ordinary films (C-006), and this compound family carries a net magnetization (C-005). The controls cited in Sec. S5 were not available, so the overall exclusion cannot be judged. Contact exchange, a second device and field training would address this.

## 4. Minor and cosmetic points

- The 2ω peak is said to be suppressed by field, but Fig. 1d shows the magnitude growing, to about 0.13 mV at 12 T against 0.07 mV at zero field (B-03). No conclusion rests on it.
- The vortex-unbinding mechanism is an untested possibility, worded as "may" (E-04).
- The demultiplexer is a proposal: no signal is routed to separate outputs (F-02).
- The capping-free process is called maximally preserving; the comparison is only in the unsupplied Fig. S2 (A-01).
- Data are at 10° steps and no isotropic control shows the direction accuracy of the current synthesis (A-03).
- The 2ω signal persists into the zero-resistance range and has a small normal-state offset (B-02, B-05).
- Temperature and field evolution of the bands is only in the supplement (C-05); consistency of the two signals likewise (E-06).
- Films are ~10 nm in one place and grown as ~9 nm precursor in another.
- The arXiv listing abstract says "Eu-doped nickelate" where the PDF gives the formula.
- Ref. [40] still has a placeholder address.
- The novelty statement on nickelates (A-04) found no counter-example in a limited search.

## 6. References

[22], [23] and [33] support their use (C-002 read as preprint). [50] supports magnetization in the compound family, not its state in this device. All looked-up records match. A closely related preprint is not cited (C-001). Refs. [8], [14] and [48] were read at abstract level (C-010 to C-012).

## 7. Methods

Sound: synchronized vector drive as a way to sweep direction; repeatability of switching. Gaps: one device with no stated dimensions; no I-V curves; no contact-exchange or isotropic control; 2ω and d.c. taken at different frequencies; unstated envelope criterion; no uncertainties; data on request only.

## 8. What would settle the open questions

Smallest set for the central claims (there are no Critical findings; these address the Major ones):

1. ±I d.c. I-V at all angles, with Ic+ and Ic- and the rectified voltage they predict.
2. A second device and contact permutation.
3. Simultaneous Vd.c. and 2ω at one frequency, at ±B.

Then: α(T) and low-current R(T) at matched current; Ic(T), pulse-width dependence and device dimensions; envelope criteria with harmonic weights; temperature and field tracking of both envelopes against both benchmarks.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: two readouts establish intrinsic zero-field nonreciprocity | established in part |
| C-01: two distinct anisotropic windows | established in part |
| C-02: low-current envelope twofold | established in part |
| C-03: high-current envelope fourfold | established |
| E-01: low-current band matches TBKT | established in part |
| E-02: high-current band matches Ic symmetry | established |
| E-03: correspondence with phase coherence and pairing | established in part |
| E-09: order-parameter framework | established in part |
| F-01: current vector selects polarity and window | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Capping-free process maximally preserves superconductivity | 2 | Cannot Evaluate | Minor | High |
| A-02 | Superconducting transition | 1 | Supported | none | High |
| A-03 | Vector-current synthesis | 2 | Partially Supported | Minor | Medium |
| A-04 | Zero-field nonreciprocity in nickelates unexplored | 2 | Supported | none | Low |
| B-01 | Two readouts establish intrinsic zero-field nonreciprocity | 2 | Partially Supported | Major | Medium |
| B-02 | Temperature dependence of the 2ω signal | 1 | Partially Supported | Minor | Medium |
| B-03 | Field suppresses the 2ω peak | 1 | Contradicted | Minor | High |
| B-04 | The two readouts probe the same response | 2 | Contradicted | Major | Medium |
| B-05 | Signals vanish outside the superconducting regime | 1 | Partially Supported | Minor | Medium |
| B-06 | Window bounded by dissipation onset and loss of superconductivity | 2 | Unsupported | Major | Medium |
| B-07 | Window moves down with temperature | 1 | Supported | none | High |
| C-01 | Two distinct anisotropic windows | 2 | Partially Supported | Major | High |
| C-02 | Low-current envelope is predominantly twofold | 2 | Partially Supported | Major | Medium |
| C-03 | High-current envelope is mainly fourfold | 2 | Supported | none | Medium |
| C-04 | Polarity reverses under φ → φ+π | 1 | Supported | none | High |
| C-05 | Boundaries evolve with temperature and field | 1 | Cannot Evaluate | Minor | High |
| C-06 | Two windows reveal two thresholds and processes | 2 | Partially Supported | Major | Medium |
| D-01 | Angle dependence of the α = 3 temperature | 2 | Supported | none | Medium |
| D-02 | α = 3 temperature taken as the BKT transition | 2 | Unsupported | Major | Medium |
| D-03 | dV/dI maximum is the depairing current | 2 | Unsupported | Major | Medium |
| D-04 | Fourfold anisotropy of Ic | 2 | Supported | none | High |
| E-01 | Low-current rectification matches TBKT symmetry and axis | 3 | Partially Supported | Major | Medium |
| E-02 | High-current rectification matches Ic symmetry and axes | 3 | Supported | none | Medium |
| E-03 | Direct correspondence with phase coherence and pairing | 3 | Partially Supported | Major | Medium |
| E-04 | Low-current band from asymmetric vortex unbinding | 3 | Unsupported | Minor | Medium |
| E-05 | High-current band from nonreciprocal depairing | 3 | Partially Supported | Major | Medium |
| E-06 | Both signals confined to the transition with consistent evolution | 2 | Partially Supported | Minor | Medium |
| E-07 | Polarity reversal cannot come from fixed contact asymmetry | 2 | Contradicted | Major | Medium |
| E-08 | Extrinsic explanations are hard to reconcile | 3 | Cannot Evaluate | Major | Medium |
| E-09 | Order-parameter framework | 3 | Partially Supported | Major | Medium |
| F-01 | Current vector selects polarity and band | 2 | Supported | none | Medium |
| F-02 | One node could replace a switching network | 3 | Unsupported | Minor | High |
| F-03 | Higher-temperature operation | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al., arXiv:2611.40196 | full text | confirmed |
| C-002 | Xu et al., Nat. Commun. 16, 6780 (read as arXiv:2502.14633) | full text | confirmed |
| C-003 | Zhang et al., Nat. Mater. 23, 356 (read as arXiv:2209.12964) | full text | confirmed |
| C-004 | Lyu et al., Nat. Commun. 12, 2703 | full text | confirmed |
| C-005 | Grutter et al., PRB 114, 194505 (read as arXiv:2512.18005) | full text | confirmed |
| C-006 | Hou et al., PRL 131, 027001 (read as arXiv:2205.09276) | full text | confirmed |
| C-007 | La0.8Sr0.2NiO2 superlattice nonreciprocity, Commun. Phys. (2026) | abstract | confirmed |
| C-008 | Nelson and Kosterlitz, PRL 39, 1201 | abstract | confirmed |
| C-009 | Gutfreund et al., Nat. Commun. 14, 1630 | full text | confirmed |
| C-010 | Yuan and Fu, PNAS 119 (read as arXiv:2106.01909) | abstract | confirmed |
| C-011 | Daido et al., PRL 128, 037001 (read as arXiv:2106.03326) | abstract | confirmed |
| C-012 | Paghi et al., Nat. Commun. 16, 8442 | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary material (Figs. S2-S22, Secs. S4, S5) was not available.
- Values read from figures carry the stated reading uncertainties; the Fourier weights rest on hand-read guide curves at four independent angles.
- No raw data. Device dimensions, pulse parameters and R(T) probe current are not stated.
- C-007, C-008 and C-010 to C-012 were read at abstract level only.
- The search for earlier nickelate work was limited.
