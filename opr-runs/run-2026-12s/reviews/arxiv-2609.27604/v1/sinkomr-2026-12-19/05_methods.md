# Phase 5: Methods deep-dive

## Topic 1: Thermometry and the temperature gradient

**What the paper does.** IR thermography of an ink-coated surface (1.5 µm pixels), one-dimensional heat-diffusion fits (Eq. 3) and junction averaging; the Si conductivity measured by TDTR as 138 ± 11 W/mK (pp. 3, 8; Figs. 2c–f, 4b).

**What standard practice requires.** A stated calibration and uncertainty for the temperature and for each derived gradient, and an argument that the measured surface profile is the gradient in the layer where the effect arises [JCGM 100, via checklist C-UNCERTAINTY].

**Assessment.** Gap (minor). The profile itself is well resolved and ∝ I_DC² as it should be (Fig. 2f; 0.33 ± 0.02 K/µm at 13 mA against 0.19 K/µm at 10 mA, ratio 1.7 against 1.69). The calibration uncertainty, the ink thickness and the fit quality are not given; Fig. 4b shows visible misfit in the wings at 20 mA. Every quantity that uses ⟨dT/dx⟩ inherits that uncertainty; the conclusions use it only in ratios (Fig. 4c) and an order-of-magnitude estimate, so a 20 to 30% error does not change them.

**Claims affected.** A-03, E-04, E-05, E-06.

**What would close it.** The calibration uncertainty of the thermography, and a comparison of the measured profile with a finite-element model.

## Topic 2: Voltage extraction, background subtraction and averaging

**What the paper does.** Voltage between two Ni electrodes against H, averaged over +I_DC and −I_DC and over repeated runs; "a constant background voltage has been subtracted"; ΔV is the difference of plateau means over −60 to −20 mT and +20 to +60 mT (p. 8; Figs. 3a, 6).

**What standard practice requires.** A stated procedure for each processing step, the raw traces for the headline signal, and robustness to window choice [JCGM 100; C-PROCESSING].

**Assessment.** Mixed. For the thermal signal the plateaus are flat (Fig. 3a), so the step does not depend on the window choice; the ±I_DC average removes components odd in current; and the I_DC² dependence in Fig. 3b is clean. For the OHE signal the traces are not flat at ±60 mT (Fig. 6, lower panels), the step read at the marked levels is 0.35 to 0.39 µV against the quoted 500 nV, and the large odd-in-current background (about 40 µV at 1 mA) sits under it. At 10 mA the odd-in-current part would be of order 3 to 5 µV if it scales with current, several times the 0.68 µV thermal step, so the thermal signal relies on an exact ±I_DC average (Q-9). No raw ±I_DC traces and no noise level are shown.

**Claims affected.** B-01, B-05, E-02, E-03.

**What would close it.** Raw traces at +I_DC and −I_DC, the noise floor, and the step defined by a fixed procedure with an uncertainty.

## Topic 3: Controls for Ni-intrinsic thermoelectric signals

**What the paper does.** Cr/Ni as the control for Ti/Ni (Fig. 4); the anomalous Nernst voltage from an out-of-plane gradient measured with H ∥ x and a voltage along y (Fig. 5a,b); the in-plane-gradient contribution measured with H ∥ z and converted (Supplementary Note 2); Ti/Ni81Fe19 (Fig. 5c,d).

**What standard practice requires.** Controls that change one thing at a time, and a Ni-only control (Ni on a non-orbital underlayer or on SiO2) heated by the same power, as Liu and Zhu [C-003] show that Ni single layers give a self-induced signal of their own in spin-torque ferromagnetic resonance (a different measurement from a dc thermal voltage) and treat an anomalous Nernst voltage from a vertical gradient as an artefact to be tested for, which they exclude in their devices.

**Assessment.** Partly sound. The direct field-geometry measurements are well chosen, and the vertical-gradient channel is bounded by Fig. 5b (the numerical bound is not stated). Cr and NiFe change the underlayer and the ferromagnet but also change the stack's interface, resistivity and heating at a given gradient; no Ni-only control is shown. The in-plane-gradient estimate (60 nV) is in a supplement that was not supplied.

**Claims affected.** C-02, C-04, C-05, D-06, F-02.

**What would close it.** A Ni-only control under matched heating, and the numerical bound with its noise level.

## Topic 4: The calibration against the orbital Hall effect, and the size of the signal

**What the paper does.** Measures a signal odd in current in the same device (Fig. 6), subtracts an anomalous Hall estimate, and assumes the same conversion factor ξ for the orbital Hall and Nernst signals (p. 6). It uses that calibration only to bound the thermoelectric term (E-04).

**What standard practice requires.** Using a calibration for the quantity it can predict: here, the thermal term as well. With ξ common, ΔV_ONE/ΔV_OHE = α_ONE ⟨dT/dx⟩ / (σ_OHE E).

**Assessment.** Gap (major). Calculation, with units at each step (the paper's own α^T and S, E inferred as I R / l):

- E = I R / l = (1 × 10⁻³ A)(19 Ω)/(10 × 10⁻⁶ m) = 1.9 × 10³ V/m.
- ⟨dT/dx⟩ = 0.19 K/µm = 1.9 × 10⁵ K/m at 10 mA.
- σ_OHE(Ti) = 3800 (ħ/e)(Ω cm)⁻¹ = 3.8 × 10⁵ (ħ/e) S/m [C-004]; Fig. 2b of [C-001] gives 4.5 × 10⁵ (± 0.5 × 10⁵), for hcp.
- Thermal term: α^T ⟨dT/dx⟩ = 0.730 × 1.9 × 10⁵ = 1.4 × 10⁵ (ħ/e) A/m²; Hall term at 1 mA: σ_OHE E = 3.8 × 10⁵ × 1.9 × 10³ = 7.2 × 10⁸ (ħ/e) A/m²; ratio 1.9 × 10⁻⁴.
- Predicted thermal step at 10 mA: 1.9 × 10⁻⁴ × ΔV_OHE. With the paper's ΔV_OHE = 2 × 320 nV = 640 nV: 0.12 nV. Observed: 680 nV. Observed/predicted = 5.5 × 10³ (1.1 × 10⁴ if ΔV_OHE = 320 nV; 5.5 × 10³ to 1.0 × 10⁴ over the range of net OHE steps 0.18 to 0.32 µV with the 2× convention, the lower end following from the Fig. 6 reading of E-02).
- Thermoelectric term for comparison: S σ_OHE = 7.6 × 10⁻⁶ × 3.8 × 10⁵ = 2.9 (ħ/e) A K⁻¹ m⁻¹, against α^T = 0.730; α^T/(Sσ_OHE) = 0.25. The paper's 0.4 nV (0.49 nV recomputed) is the thermoelectric step, so the thermal step is about 0.12 nV.
- Through Mott: α^T/(S σ_OHE) = [π² k_B² T/(3 e S)] (∂σ/∂E)/σ = 0.96 eV × (∂ ln σ/∂E). The observed 680/0.4 = 1.7 × 10³ needs ∂ ln σ/∂E = 1.8 × 10³ eV⁻¹, i.e. σ_OHE varying by its own size within 0.6 meV, against 25.9 meV for k_B T at 300 K (where the Mott expansion is itself valid only for variations on scales of order k_B T or larger) and about 4 eV implied by the paper's α^T.

Sensitivity of the gap (observed/predicted thermal step) to the inputs, the paper's convention for ΔV_OHE kept:

| σ_OHE(Ti) relative to 3.8 × 10⁵ S/m | 1 | 0.3 | 0.1 | 0.03 | 0.01 |
|---|---|---|---|---|---|
| Observed / predicted | 5.5 × 10³ | 1.7 × 10³ | 5.5 × 10² | 1.7 × 10² | 55 |

Gap scales linearly with σ_OHE, with 1/α^T and with E and with the ratio ΔV_OHE/⟨dT/dx⟩ (a ten times smaller E than inferred would still leave a gap of 550); it is independent of S. The 3800 of [C-004] is the source's calculated conventional orbital Hall conductivity of fcc Ti; the same source gives 200 after crystal-field relaxation and a fitted 36 ± 7 (all (ħ/e)(Ω cm)⁻¹), which with α^T unchanged would give gaps of about 290 and 52, and with α^T scaled alongside, 5.5 × 10³. Thermal equals thermoelectric at σ_OHE = α^T/S = 960 (ħ/e)(Ω cm)⁻¹. It stays above 50 across two decades of σ_OHE. The model stops being valid if ξ differs between the two signals (the paper's assumption excludes it) or if the paper's own calculation for its fcc Ti differs from the numbers above by more than about 10³.

For scale, Bose et al. [C-005] report a Pt spin-Nernst spin current density of about 10⁸ A/m² at 8 K/µm, 1.3 × 10⁷ A m⁻² per K/µm; the orbital current the Ti signal needs at 0.19 K/µm (7.7 × 10⁸ (ħ/e) A m⁻²) is 4 × 10⁹ per K/µm, about 300 times that (different quantities and detectors; order of magnitude only).

**Claims affected.** E-05, E-06, F-01, F-04.

**What would close it.** The authors' own σ_OHE(Ti) and α^T from Supplementary Note 1, the predicted ΔV_ONE at 10 mA stated next to the measured one, and a test that ξ is equal for the two signals.

## Topic 5: Calculations and the crystal structure

**What the paper does.** Cites calculations for the intrinsic spin and orbital Nernst conductivities (ref. 30 and its own Supplementary Note 1) and states the Ti layer is fcc (111) (p. 9; Supplementary Note 4).

**What standard practice requires.** The calculation done for the structure measured, with the inputs (E_F position, rigid-band assumption, smearing) stated.

**Assessment.** Cannot assess in full: the supplements are missing. Ref. 30 [C-001] uses hcp Ti; Choi et al. [C-004] computed fcc Ti (σ_OH = 3800 (ħ/e)(Ω cm)⁻¹), which is within 20% of the hcp value read from [C-001] (4.5 × 10³), so the structure does not change the size estimate of Topic 4.

**Claims affected.** A-04, A-05, D-07, E-05, E-06.

**What would close it.** The supplements, and a statement of the structure used.

## Topic 6: Replication, uncertainty and statistics

**What the paper does.** One device of each type; averaging over repeated measurements; no error bars or uncertainties on ΔV, ⟨dT/dx⟩, ΔV_OHE, or on any ratio (Figs. 3b, 4c, 5d have no error bars).

**What standard practice requires.** Stated uncertainties on headline quantities and replication on independent devices for a first observation [C-UNCERTAINTY; C-STATISTICS].

**Assessment.** Gap (minor for the existence of the signal, which is clear against the noise in Fig. 3a; major for the ratios the argument uses). Fig. 5d (NiFe/Ni = 0.34 to 0.38) and Fig. 4c (Cr/Ti = 0.28 ± 0.04, from the lines drawn by the authors) are ratios between single devices without uncertainty. The scatter of the points about the fit lines in Figs. 3b, 4c and 5d is small, as expected for averaged data.

**Claims affected.** B-01, D-01, C-01, E-06.

**What would close it.** Several devices of each type and a stated uncertainty on each ratio.

## Topic 7: Symmetry tests of the mechanism

**What the paper does.** Field direction (y against x), current parity (±I_DC), current dependence and material substitution. It does not vary the relative magnetization of the two Ni wires, heat one junction only, reverse the stacking, or compare the sign of the signal with the calculation.

**What standard practice requires.** A test that changes the sign or the magnitude of the predicted signal in a way the alternatives do not (checklist P-27, P-28 [judgement]).

**Assessment.** Gap (major): the mechanism picture (D-09) predicts that the signal vanishes for antiparallel magnetizations of the two Ni wires and for one-junction heating; none of this is shown. Every thermal effect scales as I_DC², so the current dependence does not discriminate.

**Claims affected.** D-09, F-01, F-02.

**What would close it.** Wires with different coercive fields measured through the switching sequence, and a one-sided heater.

## Topic 8: Availability of data and code

**What the paper does.** States that data are in the paper and the Supplementary Information and that source data are provided (p. 9).

**What standard practice requires.** A repository or archive with an identifier, and the analysis described well enough to repeat [C-AVAILABILITY].

**Assessment.** Gap: no supplement and no source data were supplied with the preprint, four supplementary notes that carry evidence for claims are missing, and there is no code statement.

**Claims affected.** A-04, C-04, D-10, D-11.

**What would close it.** The supplementary notes and the source data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis detail | departs | Topic 2; A-03 |
| P-3 | Uncertainty on headline quantities | departs | Topic 6; B-05, E-02 |
| P-4 | Uncertainty propagated | departs | E-03, C-04 |
| P-5 | Calibration described | not enough detail to tell | Topic 1; A-03 |
| P-6 | Controls where the effect should be absent | complies | B-04, C-01, E-01 (H ∥ x, I_DC = 0, Cr/Ni) |
| P-7 | Randomization, blinding, fixed plan | not applicable | none (no such design in this type of measurement; not stated) |
| P-8 | Alternatives tested by measurement | departs | Topic 3, Topic 7; C-05, D-09 |
| P-9 | Processing steps described | departs | Topic 2; E-02 |
| P-10 | Unprocessed data shown or available | departs | Topic 2; B-02 |
| P-11 | Robustness to processing choices | complies | B-01 (flat plateaus) for ΔV; departs for E-02 |
| P-12 | Tier-3 claims matched by evidence | departs | F-01 to F-04 |
| P-13 | Independent lines of evidence | departs | D-09, F-01 (the ONE attribution has one signal type) |
| P-14 | Conclusions matched to results | departs | F-03, F-04, E-06 |
| P-15 | Values beyond established limits | departs | E-05 (size against the calibrated prediction; not discussed by the paper) |
| P-16 | Same samples and values everywhere | complies | B-05 (680 nV in Figs. 3b, 4c, 5d and text); three bilayer types in every list |
| P-17 | Derived numbers recomputable | complies in part | E-03 (arithmetic right), E-04 (0.49 against 0.4 nV), C-04 not recomputable |
| P-18 | Figures show what the text says | departs | C-01 ("negligible" at equal current; 0.28 at equal gradient), E-02 (0.35 to 0.39 µV against 500 nV) |
| P-19 | Separate measurements show different data | complies | B-02, E-01 (no repeated traces seen) |
| P-20 | Number of devices stated | departs | Topic 6 |
| P-21 | Effect sizes with uncertainties | departs | Topic 6; D-01 |
| P-22 | Analysis choices disclosed | departs | Topic 2; A-03 |
| P-23 | Scatter fits the measurement | complies | B-03, B-05 |
| P-24 | Measured ONE size compared with calibrated prediction | departs | Topic 4; E-05 |
| P-25 | Ni-only or stack-matched control | departs | C-02, Topic 3 |
| P-26 | FM dependence separates orbital from spin and detector properties | departs | D-02, D-06 |
| P-27 | Sign and two-electrode symmetry tested | departs | Topic 7; D-09 |
| P-28 | In-plane, out-of-plane gradient and total rise separated | departs | Topic 7; B-01, D-09 |

## Effect on verdicts

No verdict changed.
