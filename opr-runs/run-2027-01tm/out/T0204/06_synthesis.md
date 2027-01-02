# Review of "Higher odd-order nonlinear Hall effect in magnetic topological insulator Mn(Bi1-xSbx)2Te4"

| | |
|---|---|
| Paper | arXiv:2604.21293v1 |
| Notices on the paper | none found on the arXiv page or on the published version's page (doi:10.1038/s41467-026-73418-0) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The review is of the v1 preprint. The paper has since been published; the supplement of the published version was used where v1 points to supplementary material (see Appendix C).

## 1. Summary

The paper reports third- to eleventh-harmonic transverse voltages in exfoliated Mn(Bi0.7Sb0.3)2Te4 flakes, twofold in the angle between current and leads, present below about 20 K, falling off roughly geometrically with order, and seen in one even-layer flake too. It calls them higher odd-order nonlinear Hall effects and proposes Berry curvature multipoles as their origin. The harmonic voltages are real sample-circuit signals: a series resistor shows none and they do not depend on frequency from 17 to 137 Hz. Their identity and origin are not established. The plotted traces grow roughly as I² (third harmonic) and I³ (fifth) instead of I³ and I⁵; Joule heating is argued away but not measured; and the proposed model, as written, cannot produce the sign change with angle that is the largest feature of the data. No measurement under reversed magnetization, which would separate a Berry curvature term from heating and from resistance mixing, is shown.

**In plain language.** Sending an alternating current through a thin magnetic crystal produces weak voltages at multiples of the driving frequency, and those voltages are measured convincingly. The paper attributes them to a quantum-geometric property of the electrons. The data shown do not rule out more ordinary causes, such as the sample warming and cooling with the current, and do not follow the expected dependence on current.

## 2. What the paper establishes

- Transverse voltages at odd harmonics up to the eleventh appear in the 5SL flake S1 (B-01, B-05), and the second harmonic is about 5% of the third in that device at the one angle shown (B-06).
- At 5 µA the third harmonic reaches 25 µV, with fifth and seventh about 3.5 and 0.7 µV (B-04, D-04).
- Their dependence on lead angle is twofold (C-01), with opposite leads overlapping (C-02, expected for any odd harmonic) and linear first-harmonic voltages (C-03).
- At fixed current, amplitude falls roughly geometrically with order (D-06).
- The device has a hysteretic anomalous Hall effect and can be gated to a resistance maximum (A-03, A-04).
- The symmetry arguments used in the model for equal surface masses and vanishing even orders are sound (F-02, F-03), and the context statements are supported (G-01, G-03, G-04, G-05).

Done well: a series-resistor control and a frequency sweep exclude the source, the lock-in and capacitive coupling as the origin; twelve lead directions are measured; the trends are repeated in a second 5SL device.

## 3. Main problems

### 3.1 Critical

#### I-1: The proposed Berry curvature mechanism cannot account for the data as presented (F-01)

The model is an isotropic two-surface Dirac Hamiltonian. For isotropic resistivity the third-order transverse voltage has the form (Qxx+Qyy) + (Qxx−Qyy) cos 2θ + 2Qxy sin 2θ [C-001]; isotropy gives Qxx = Qyy and Qxy = 0, leaving a constant. An anisotropic linear resistivity does not help: for a symmetric 2×2 tensor ρ and the 90° rotation J, ρJρ = (det ρ)J, so the Hall-type voltage varies in size with θ but keeps one sign (neglecting the antisymmetric part of ρ, about 3% here). The measured third harmonic is +19 µV at 30° and −25 µV at 120°. A fit of Fig. 2d gives −3.3 + 22.7 cos 2(θ − 35°) µV (largest residual 1.25 µV), so the angle-dependent part is seven times the constant part. No voltage magnitude is computed, the current powers do not match (I-2), and no reversal with magnetization is shown.

What would resolve it: V3ω after field training to each magnetization direction, the odd part compared with a calculated voltage that uses the device's own resistivity, scattering time and geometry.

#### I-2: The current dependence is not (2n+1)th power (B-02)

Reading Fig. 2a, V3ω at 2.5 µA is 0.18–0.26 of its value at 5 µA; I³ gives 0.125 and I² gives 0.25. Log–log slopes are mostly 1.9–2.6 for 3ω and about 3 for 5ω. The supplementary fits of I⁹ and I¹¹ (Fig. 2) and of I³, I⁵ and I⁷ in the 6SL device (Fig. 17) also depart visibly from the data. The low-current fits in the thin flake S3 (Fig. 12) come closer, so what survives is superlinear growth that steepens with order, which is not the claimed power law. The readings are from plots, but the discrepancy is far larger than the reading error.

![Third-harmonic transverse voltage against current with I² and I³ curves overlaid](figures/fig2a_power_law.png)

*Magenta: I²; black: I³, each scaled to meet a trace at 5 µA. The data follow the magenta curves. From Fig. 2a of Li et al., arXiv:2604.21293v1; CC BY 4.0; cropped, enlarged and overlaid with power-law curves.*

What would resolve it: log–log plots of the raw data with fitted exponents, down to a current range where each slope is constant.

### 3.2 Major

#### I-3: Heating and resistance mixing are not excluded, so the Hall identification is open (B-03, E-01, D-09)

The four heating arguments in Supplementary Note 3 (no particular periodicity, no sign change at neutrality, no dependence on the data sampling interval, linear d.c. I–V) do not test heating: a temperature-driven change of an anisotropic resistance has the anisotropy's periodicity, the temperature follows the 46 Hz power oscillation far faster than the 1–20 s sampling interval, and a 1% nonlinearity is invisible in an I–V plot. Estimate: for R(t) = R0[1 + αΔT(t)] with ΔT(t) = ΔT̄(1 − cos 2ωt), V3ω/V1ω = |α|ΔT̄/2. The measured 18.5 µV against 2.0 mV needs |α|ΔT̄ ≈ 0.019, that is ΔT̄ ≈ 0.9–1.6 K for |α| = 0.012–0.02 K⁻¹ read from Fig. 1c, with about 62 nW dissipated in the sample. Weak heating with constant α would give I³, so heating would also have to saturate over the sweep to explain I-2. Whether the flake warms that much cannot be told from the paper; the estimate also assumes the transverse voltage has the temperature coefficient of Rxx. The first harmonic is itself twofold (Supplementary Fig. 5), and the third-harmonic extrema lie within about 15° of where mixing of that anisotropy would put them. The even-layer result (D-09) rests on the same identification.

What would resolve it: the longitudinal third harmonic at each angle (the same assumption predicts about 120 µV, so the test is sharp), differential resistance against d.c. current compared with Rxx(T), and the parity under reversed magnetization.

#### I-4: Disappearance "below the Néel temperature" is a fade below visibility (D-02)

In Fig. 3b |V3ω| falls smoothly from about 28 µV at 1.8 K to 3 µV at 10 K and is not resolved above about 20 K; the apparent onsets of the fifth and seventh harmonics are lower, as expected for a detection limit. Nothing happens at TN. Agreement with a model whose signal vanishes with the magnetic mass therefore does not select that model (F-05, Minor).

What would resolve it: V3ω(T) at higher currents on a flake with its own measured TN.

#### I-5: Sb doping does not supply a C2z axis (F-06)

MnBi2−xSbxTe4 is reported as R-3m over the whole composition range [C-005], and MnBi2Te4 flakes show threefold second-harmonic patterns [C-012] and isotropic resistance [C-003]. Random substitution keeps the average threefold axis, just as the paper argues it keeps average inversion, and a threefold axis forbids the twofold term [C-001]. The anisotropy therefore points to strain, non-uniformity or contact geometry in the device, or to something not yet identified.

What would resolve it: polarized second-harmonic generation or diffraction on the measured flake, and the angle sweep on an undoped flake.

#### I-6: The gate dependence and its match to the model are weaker than stated (D-01, F-04, F-07)

The harmonics peak near the resistance maximum in the two 5SL devices S1 and S2, but in the 6SL maps they are largest in a band displaced from the resistance ridge, and S3 shows no clear peak (D-01). The calculated multipoles vanish for |Ef| below about 10 meV, while Fig. 3a has its maximum at neutrality (F-04). The proposed cure, a shift of about a meV between the two surfaces, does not fill a gap of about 20 meV in the paper's own curves; it would need a shift or broadening of about that size, and none is calculated (F-07).

What would resolve it: the summed two-surface response with stated shift and broadening, overlaid on the data with Vtg converted to energy.

## 4. Minor and cosmetic points

- A-01: the Fermi level "in the gap" at x = 0.3 holds for bulk crystals; the cited work says thin devices shift.
- A-02: Fig. 1c does not itself locate TN ≈ 24 K.
- B-06: the second harmonic (about 0.8 µV) is small beside the third but not beside the seventh and ninth.
- C-04: none of the three works cited for Sb-induced twofold symmetry shows it.
- D-03: the onset temperatures are detection limits with no stated threshold.
- D-05: the generation efficiencies hold only at 5 µA, since the assumed powers do not hold.
- D-07: a geometric fall with order is not by itself unusual.
- D-08: "all behaviours reproduced" holds for S2; S3 shows no clear gate peak and a different angle shape.
- F-05: vanishing above TN is consistent with the model but does not select it.
- F-08: the even-layer model's result figures were not recovered, so it could not be evaluated.
- G-02: zero-field harmonics are shown; that they are a Hall effect is not.
- No error bars or repeat traces are given for any quoted amplitude.
- At 5 K, Fig. 3b gives about −13.7 µV where Figs. 2a and 3c give about −18.5 µV for the same angle and current.
- The signals are called nonlinear Hall voltages throughout, while the first-harmonic transverse voltage at 330° is mostly resistance anisotropy or mixing, not Hall (about 0.4 kΩ against 0.07 kΩ).

## 5. Concerns raised at intake

None: standard review; the intake question was not asked because the run is automated.

## 6. References

- Support their use: Li et al. [C-002] (third-order transport in MnBi2Te4), Gao et al. [C-003], Wang et al. on MnBi2Te4 [C-012] and on Sb-doped MnBi4Te7 [C-013].
- Support in part: Zhang et al. [C-001] (gives the order-to-multipole relation, and also the symmetry constraint that tells against a twofold signal in this model); Chen et al. [C-004] (topology yes, Fermi level in the gap only for bulk); Yang et al. [C-010].
- Do not support: the three works cited for a doping-induced twofold symmetry [C-007] [C-008] [C-009].
- Also used for structure, Néel temperature and context: Yan et al. [C-005], Jiang et al. [C-006], He et al. [C-011].
- The paper's own comparison work [C-002] separates the Hall third harmonic by its parity in magnetic field; the paper does not apply that test.

## 7. Methods

- Lock-in harmonics: sound controls for source, lock-in and capacitance; no fitted exponents and no phase information.
- Heating and other artefacts: the main gap (I-3).
- Angle dependence: thorough in lead angle on one device; no lattice orientation or structural symmetry measurement, no longitudinal harmonic.
- Gate and temperature dependence: no common neutrality calibration across devices; onsets are noise-limited.
- Devices: four flakes, with S3 and S4 differing from S1 in some trends.
- Theory: qualitative; no magnitude, no anisotropy, no broadening.

## 8. What would settle the open questions

The first two are the smallest set that would resolve the Critical finding on the mechanism (I-1); item 4 addresses the one on the current dependence (I-2).

1. V3ω and V5ω after training to opposite magnetization, split into even and odd parts.
2. A calculation of the transverse voltage, including the anisotropy needed to produce the sign change, compared in size and angle with the odd part.
3. Longitudinal third harmonic and differential resistance against d.c. current, compared with Rxx(T) (heating).
4. Log–log current dependence with fitted exponents.
5. Lattice orientation and symmetry of the measured flake; an undoped control.
6. Temperature dependence at several currents with TN measured on the same flake.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: higher odd-order nonlinear Hall effect observed | established in part |
| B-02: voltages follow I^(2n+1) | contradicted |
| C-01: twofold angular dependence | established |
| D-02: exists only below the Néel temperature | established in part |
| D-01: maximum near charge neutrality | established in part |
| D-06: exponential decay with order | established |
| D-09: odd and even layers, comparable magnitudes | established in part |
| E-01: artefacts excluded | established in part |
| F-01: Berry curvature multipole origin | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fermi level in gap at x = 0.3 | 1 | Partially Supported | Minor | Medium |
| A-02 | TN about 24 K | 1 | Partially Supported | Minor | Medium |
| A-03 | Anomalous Hall effect | 1 | Supported | none | High |
| A-04 | Gate reaches neutrality | 1 | Supported | none | Medium |
| B-01 | 5th and 7th harmonics seen | 2 | Supported | none | High |
| B-02 | Power law I^(2n+1) | 3 | Contradicted | Critical | High |
| B-03 | Higher-order Hall effect observed | 3 | Partially Supported | Major | Medium |
| B-04 | Maximum amplitudes | 1 | Supported | none | High |
| B-05 | 9th and 11th harmonics | 2 | Supported | none | High |
| B-06 | Second harmonic small | 2 | Partially Supported | Minor | High |
| C-01 | Twofold angle dependence | 2 | Supported | none | High |
| C-02 | Reversed leads overlap | 1 | Supported | none | High |
| C-03 | First harmonics linear | 1 | Supported | none | High |
| C-04 | Twofold from Sb doping | 2 | Unsupported | Minor | High |
| D-01 | Maximum near neutrality | 2 | Partially Supported | Major | Medium |
| D-02 | Only below TN | 2 | Partially Supported | Major | High |
| D-03 | Onset temperatures | 1 | Partially Supported | Minor | High |
| D-04 | Values at 1.8 K | 1 | Supported | none | High |
| D-05 | Generation efficiencies | 1 | Partially Supported | Minor | High |
| D-06 | Exponential decay with order | 2 | Supported | none | Medium |
| D-07 | Differs from nonlinear optics | 2 | Unsupported | Minor | Medium |
| D-08 | Reproduced in other devices | 2 | Partially Supported | Minor | Medium |
| D-09 | Odd and even layers | 3 | Partially Supported | Major | Medium |
| E-01 | Artefacts excluded | 2 | Partially Supported | Major | High |
| F-01 | Berry multipole origin | 3 | Unsupported | Critical | High |
| F-02 | Equal surface masses | 1 | Supported | none | High |
| F-03 | Even orders vanish | 1 | Supported | none | High |
| F-04 | Model peaks match data | 2 | Partially Supported | Major | High |
| F-05 | Vanishing above TN matches model | 2 | Partially Supported | Minor | High |
| F-06 | Average C2z from doping | 3 | Contradicted | Major | High |
| F-07 | Offset surfaces give signal at neutrality | 2 | Unsupported | Major | High |
| F-08 | Even-layer model | 2 | Cannot Evaluate | Minor | High |
| G-01 | Experiments scarce | 1 | Supported | none | Medium |
| G-02 | No external field needed | 2 | Partially Supported | Minor | High |
| G-03 | No prior Sb-MBT calculation | 1 | Supported | none | Medium |
| G-04 | Earlier MnBi2Te4 work | 1 | Supported | none | Medium |
| G-05 | Sb-MnBi4Te7 second order | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., Phys. Rev. B 107, 115142, doi:10.1103/PhysRevB.107.115142 (read as arXiv:2012.15628v2) | full_text | confirmed |
| C-002 | Li et al., Nat. Commun. 15, 7779, doi:10.1038/s41467-024-52206-8 (arXiv:2307.12313v2) | full_text | corrected |
| C-003 | Gao et al., Science 381, 181, doi:10.1126/science.adf1506 (arXiv:2306.09575v2) | full_text | corrected |
| C-004 | Chen et al., Nat. Commun. 10, 4469, doi:10.1038/s41467-019-12485-y (arXiv:1903.09934v4) | full_text | confirmed |
| C-005 | Yan et al., Phys. Rev. B 100, 104409, doi:10.1103/PhysRevB.100.104409 (arXiv:1905.00400v2) | full_text | confirmed |
| C-006 | Jiang et al., Phys. Rev. B 103, 205111, doi:10.1103/PhysRevB.103.205111 (arXiv:2011.11798v1) | full_text | confirmed |
| C-007 | Guan et al., Phys. Rev. Materials 6, 054203, doi:10.1103/PhysRevMaterials.6.054203 (arXiv:2205.02412v1) | full_text | confirmed |
| C-008 | Li et al., ACS Appl. Mater. Interfaces 16, 11043, doi:10.1021/acsami.3c18319 (arXiv:2401.17808v1) | full_text | confirmed |
| C-009 | Chen et al., Nat. Commun. 15, 2605, doi:10.1038/s41467-024-46821-8 (arXiv:2310.09989v2) | full_text | confirmed |
| C-010 | Yang et al., Phys. Rev. X 11, 011003 (arXiv:2006.07216v1) | full_text | confirmed |
| C-011 | He et al., arXiv:2503.03147v1 | full_text | confirmed |
| C-012 | Wang et al., Nature 621, 487, doi:10.1038/s41586-023-06363-3 (arXiv:2306.09285v2) | full_text | confirmed |
| C-013 | Wang et al., Appl. Phys. Lett. 124, 153102, doi:10.1063/5.0202692 (arXiv:2404.06005v1) | full_text | confirmed |

## Appendix C: Limits of this review

- v1 came with no supplementary files. The supplement of the published version (doi:10.1038/s41467-026-73418-0) was read from the Europe PMC archive, whose download broke off: Notes 1–7, Figs. 1–21 and part of the caption of Fig. 22 were recovered; Figs. 22–24 were not. Mathematics in its text did not render, so equations and table values in it were not read. It may differ from what v1 referred to.
- The published article text was not reviewed, and the peer review file was not opened.
- Values quoted from figures were read from plots; no numerical data were available.
- References were read as arXiv preprints, not as published versions; the Critical finding rests on the preprint of [C-001] and the F-06 finding on preprints of [C-005], [C-012] and [C-003].
- The literature search for earlier higher-order measurements was not exhaustive.
- No calculation of the paper's model was rerun.
