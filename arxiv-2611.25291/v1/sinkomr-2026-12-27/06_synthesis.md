# Review of "Canted antiferromagnetism and spin-flop transition in honeycomb α-Na2PrO3 revealed by angle-dependent torque magnetometry up to 35 T"

| | |
|---|---|
| Paper | arXiv:2611.25291v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports angle-dependent torque on untwinned α-Na2PrO3 crystals up to 4 T, and field and temperature sweeps up to 35 T. The low-field observations are clear and well controlled: below T_N = 4.6 K a moment along ±a appears, switches as the field component along a changes sign, and a small mean-field model reproduces the angle dependence. Two interpretations are weaker than the data. First, the weak ferromagnetism is assigned to Dzyaloshinskii–Moriya (DM) coupling, but a site-staggered off-diagonal g term, allowed by the same symmetry, gives numerically almost the same torque with no DM at all. Second, the high-field anomaly is attributed to proximity to a spin-flop, which one orientation does not establish, the step is seen only on upsweeps that start on a different branch from the downsweeps, as a domain reversal would also give, and the paper's own model at finite temperature puts the H∥c* transition at about twice the observed field at 3 K. These two points limit what is known about the Hamiltonian and the high-field phase diagram.

**In plain language.** Twisting forces on tiny crystals show that this magnet develops a weak net magnetization at low temperature, in a definite direction. The microscopic cause the authors favour is possible but not the only one. Something clearly happens at high magnetic field, but the measurements do not yet show what.

## 2. What the paper establishes

- Untwinned crystals without visible stacking faults (A-01), and a consistent torque sign convention (A-02).
- χa and χb exceed χc* in the paramagnetic state (B-01); the amplitude rises sharply at 4.6 K (B-02).
- Jumps and hysteresis below T_N, absent above it, in ac* and ab (B-03), with linear and quadratic field parts (B-04); a small bc* step consistent with misalignment (B-06, B-05).
- A spontaneous moment along ±a with two domains (C-01), in a canted structure with moments near c*, consistent with earlier probes (C-02, C-03).
- The XXZ+DM model reproduces the main features (D-01). I rebuilt it independently and recovered the Fig. 8 amplitudes, the 24 T spin-flop field and the bc* phase boundary (D-06); the JΓ+D equivalence is correct (D-05).
- A strong hysteretic anomaly near c* that moves with temperature (E-01).
- Earlier reports of weak ferromagnetism (F-01) and the symmetry contrast with related honeycombs (F-02; checked from general crystallography, not against the cited structure papers).

Good practice shown: measurements above T_N as a control, both rotation senses, raw cantilever signal at high field, and an explicit model of the axis misalignment.

## 3. Main problems

### 3.2 Major

#### I-1: DM interaction is not singled out as the source of the weak ferromagnetism (D-02)

Both Pr sites lie on two-fold axes along b, so each may have its own g_xz. A difference between them gives a net moment along a from a collinear antiferromagnet. With D = 0 and g_xz = ±0.023 (about 3% of g_z), the calculated 4 T torque peaks are 6.49, 2.66 and 4.49 ×10⁻³ meV/rad/site in ac*, ab and bc*, against 6.48, 2.67 and 4.50 with D = 0.05 meV and equal g tensors; the jumps agree to within 7% (`reviewer_model.py.txt gstagger`, my calculation). The value of g_xz was chosen to give the same net moment. The full angular curves at 1 and 4 T differ by no more than 3% of the peak, both at T = 0 and at the reduced temperature of the data, 0.98 T_N (`gfinite`). The paper considers g_xz only as a small perturbation on top of DM (p. 15). The DM-dependent phase boundary (D-06) is correct for the model but conditional on this assignment. Single-crystal spin waves or a site-resolved g tensor would separate the two.

#### I-2: The high-field anomaly is not yet identified as a spin-flop (E-02)

![Fig. 11(a–d) of the paper](figures/fig11_a-d.png)

*Compare the sharp steps (a, b), the four consecutive sweeps (c), where only the two upsweeps have a step, and the three points that fix the dash-dotted curve (d). From Fig. 11 of MacFarquharson et al., arXiv:2611.25291v1; cropped to panels (a–d) and resized.*

The paper words the identification cautiously ("proximity to") and calls the hysteresis unexplained. Its evidence is one orientation, within a few degrees of c* in the ac* plane, where its model gives only a crossover, and the data do not yet single out a spin-flop.

- At 3.7 K the two downsweeps have no step (Fig. 11c). The upsweeps start on branches that differ from the downsweep branch and join it above about 20 T. The paper's own low-field picture, pinned domains that reverse under the field component along a and are pinned more strongly on cooling, could give such a loop and an anomaly field that rises on cooling. A spin-flop that erases the domain memory could give the loop too, so the loop does not separate the two.
- In finite-temperature mean field with Table II, the H∥c* transition is at 24 T at T = 0, 33 T at 0.66–0.81 T_N (3.0–3.7 K) and 25 T at 0.91 T_N (4.2 K); the anomaly is at 17.5, 14 and 12 T (`reviewer_model.py.txt spinflop`).
- With the field tilted up to 5°, the domain that opposes the a-component of the field has no abrupt switch below about 31 T at 0.66–0.81 T_N. Its torque does turn over smoothly, and at 5° tilt changes sign at 17.5, 15.5 and 11 T at the three temperatures, close to the anomaly fields. So the model can give a non-monotonic curve in this range, but not the sharp step (`metastable`).
- The model's equilibrium torque keeps one sign to 45 T, whereas the measured downsweep changes sign near 25 T.

Mean field this close to T_N is crude, and falling spin-flop fields are known elsewhere [C-006], so none of this rules out a spin reorientation. It does mean the identification is a proposal. The title's "revealed" is stronger than that. A series of tilt angles, to both sides of c* and at lower temperature, would separate a domain reversal (switching field strongly angle dependent) from a spin-flop.

## 4. Minor and cosmetic points

- D-03: D = 0.05 meV was fitted with a T = 0 model to data at 0.98 T_N. The same model at that reduced temperature gives an ac*/ab bandwidth ratio of 4.5 against 2.47 measured; D ≈ 0.10 meV restores it. Treat D and the 1.2° canting as uncertain by about a factor of two or more.
- D-04: the model moment 0.39 µB exceeds the µSR bound of 0.22 µB in Ref. [16] [C-002], which is not mentioned; the g values are tuned to an assumed spin-flop field.
- E-03: the 24 T zero-temperature value is an arbitrary extrapolation; agreement of the model with it is by construction.
- E-04: the high-field crossover reading depends on E-02.
- A-03: the thermometer offset (0.1–0.7 K) is measured only at 4.2 K, while uncertainties of 0.01 K are quoted.
- C-04: integrated relaxation calorimetry does not by itself show a continuous transition.
- C-05: the rejected ferrimagnet calculation is not shown.
- D-07: Ref. [22] keeps a first-order spin-flop at small tilt when κ > 0 [C-003]; the paper's statement holds for the degenerate pure XXZ case.
- Fig. 8 caption says 4.5 K; panel (f) is labelled 2.0 K and shows only two fields. At 4.5 K the bc* data have a step that the aligned calculation lacks (explained in App. B).
- F-01: citing Ref. [12] beside [16, 17] for the weak ferromagnetism would help.

## 6. References

Refs. [16], [17] and [22] were read as preprints: each supports its use in part (see `04_references/`). The β-polymorph comparison is supported by Ref. [10] [C-005]. Records of 25 references matched; Ref. [3] differs only in how the first author's name is indexed; Ref. [20] was not checked.

## 7. Methods

Sample characterization and low-field protocol are sound (Topics 1, 2). The model is reproducible but fitted at the wrong temperature and not tested against degenerate alternatives (Topic 3). High-field evidence is one orientation and one probe (Topic 4). No data or code statement; few uncertainties (Topic 5).

## 8. What would settle the open questions

1. Anomaly field and hysteresis versus tilt angle on both sides of c*, up and down sweeps, zero-field and field cooled, to below 1 K (E-02, E-03).
2. Single-crystal inelastic neutron scattering or a site-resolved g tensor (D-02, D-04).
3. Finite-temperature refit, or low-temperature angle scans, for D (D-03).
4. Absolute magnetization along a, b, c* to fix the spontaneous moment and g (C-01, D-04).
5. Thermometer calibration at a second temperature (A-03).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: jumps and hysteresis below T_N | established |
| C-01: switching between two domains with moment along ±a | established |
| C-02: canted antiferromagnet, moments near c* | established |
| D-01: minimal model reproduces torque | established |
| D-02: DM causes the canting | established in part |
| D-06: DM stabilizes a phase boundary (model) | established |
| E-01: strong hysteretic anomaly | established |
| E-02: anomaly is due to the spin-flop | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Untwinned, fault-free crystals | 1 | Supported | none | High |
| A-02 | Torque sign determination | 1 | Supported | none | Medium |
| A-03 | Thermometer correction | 1 | Partially Supported | Minor | Medium |
| B-01 | Paramagnetic anisotropy | 1 | Supported | none | High |
| B-02 | Upturn at T_N | 1 | Supported | none | High |
| B-03 | Jumps and hysteresis below T_N | 2 | Supported | none | High |
| B-04 | Two field scalings | 1 | Supported | none | Medium |
| B-05 | g anisotropy in ab plane | 1 | Supported | none | Medium |
| B-06 | bc* step from misalignment | 2 | Supported | none | Medium |
| C-01 | Spontaneous moment along a, two domains | 2 | Supported | none | High |
| C-02 | Canted AFM, moments near c* | 2 | Supported | none | Medium |
| C-03 | Single irrep | 1 | Supported | none | High |
| C-04 | Calorimetry implies continuity | 1 | Partially Supported | Minor | Medium |
| C-05 | Ferrimagnet discounted | 1 | Cannot Evaluate | Minor | Low |
| D-01 | Mean field reproduces torque | 2 | Supported | none | High |
| D-02 | DM causes the weak ferromagnetism | 2 | Partially Supported | Major | High |
| D-03 | Value of D | 2 | Partially Supported | Minor | Medium |
| D-04 | g tensor opposite to Ref. 16 | 2 | Partially Supported | Minor | Medium |
| D-05 | JΓ+D indistinguishable | 1 | Supported | none | High |
| D-06 | DM stabilizes a phase boundary line | 2 | Supported | none | Medium |
| D-07 | Pure XXZ spin-flop behaviour | 1 | Partially Supported | Minor | High |
| E-01 | Strong high-field anomaly | 2 | Supported | none | High |
| E-02 | Anomaly is the spin-flop | 2 | Partially Supported | Major | Medium |
| E-03 | Zero-temperature extrapolation | 2 | Unsupported | Minor | High |
| E-04 | Temperature-sweep crossover | 2 | Partially Supported | Minor | Medium |
| F-01 | Prior weak ferromagnetism | 1 | Supported | none | Medium |
| F-02 | DM excluded on b bonds elsewhere | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Daum et al. 2021 | full_text | confirmed |
| C-002 | Onuorah et al. 2024 | full_text | confirmed |
| C-003 | Bogdanov et al. 2007 | full_text | confirmed |
| C-004 | Okuma et al. 2024 (synthesis) | full_text | confirmed |
| C-005 | Okuma et al. 2024 (β polymorph) | full_text | confirmed |
| C-006 | Zhang et al. 2015 | full_text | confirmed |

## Appendix C: Limits of this review

- All outside sources were read as arXiv preprints; published versions and their supplements were not opened. Their other references were checked at record level only; Refs. [4], [25], [26] were not read, so F-02 rests on general crystallography.
- Every outside source listed was opened. F-02 rests on general crystallography, not on an opened source, and carries Low confidence.
- The reviewer calculations are classical mean field with the paper's averaged exchange; they omit fluctuations, which matter near T_N, and take data temperatures as fractions of T_N. They do not model domain walls or pinning.
- Values read from plots carry the stated reading errors. Raw data were not available.
