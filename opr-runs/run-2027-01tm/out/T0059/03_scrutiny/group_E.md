## Group E: torque efficiencies

### E-01: ξ_FMR from Eq. 4.1

**Claim (verbatim).** "To further distinguish between bulk and interface charge-spin conversion, we used Eq. 4.1 to calculate the parameter 𝜉𝐹𝑀𝑅" (p. 11)

**Internal evidence.** Eq. 4.1 converts V_S/V_A into an efficiency by taking V_A to be the Oersted torque of the current in the MoTe2 layer of thickness t_NM. By the estimate in D-02, MoTe2 carries of order 0.1% of the current, so the Oersted field from it cannot be the reference that sets V_A, and multiplying by t_NM has no basis.

**Literature.** The lineshape method calibrates spin current against the Oersted field of the charge current in the non-magnetic layer [C-009].

**Alternatives.** If the MoTe2 in the devices, above all the thick films, were far more conductive than the 3 nm film measured, the share would rise (about 11% at 20 nm for ρ = 10⁻⁵ Ω·m). No device resistance is given.

**Standard practice.** Establish the current split, or use a linewidth-modulation or second-harmonic method with a calibrated current (P-16).

**Strongest reading.** The authors' reply is that Eq. 4.1 is the standard lineshape method [C-009] and holds for any current share if the MoTe2 Oersted field is the only out-of-plane drive. At a share near 0.02% at 3 nm that condition is not plausible without a test. V_S/V_A is then a lineshape ratio of unknown calibration.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Eq. 4.1, App. A resistivity; C-009; C-014
- **Would settle it:** Measured current split, or a torque measurement that does not use the Oersted field of the MoTe2 current.
- **Summary:** The method's reference field is that of the MoTe2 current, which is negligible on the paper's resistivity.

### E-02: ξ_FMR independent of MoTe2 thickness

**Claim (verbatim).** "In the MoTe2/Py heterostructures, 𝜉𝐹𝑀𝑅 remains nearly independent of the MoTe2 thickness, fluctuating around an average value." (p. 11)

**Internal evidence.** Fig. 7a points lie at 0.27–0.46. Applying Eq. 4.1 to the amplitudes printed in Figs. 5c and 6 (45°) does not reproduce them. With μ0M_s = 0.8 T, t_FM = 7 nm, H_r ≈ 0.49 kOe and 4πM_eff ≈ 8.0 kOe (from the Kittel relation at 6 GHz, γ/2π = 2.94 GHz/kOe assumed):

ξ = (V_S/V_A) × (e/ħ) μ0M_s t_FM t_NM × √(1 + 4πM_eff/H_r) = (V_S/V_A) × 0.0354 × t_NM[nm].

| t (nm) | V_S, V_A (µV) | ξ recomputed | Fig. 7a |
|---|---|---|---|
| 2 | 1.51, 0.757 | 0.14 | 0.27 ± 0.09 |
| 4 | 0.644, 0.444 | 0.21 | 0.33 ± 0.05 |
| 8 | 1.17, 0.678 | 0.49 | 0.46 ± 0.05 |
| 10 | 0.552, 0.501 | 0.39 | 0.46 ± 0.05 |
| 15 | 1.38, 2.00 | 0.37 | 0.30 ± 0.08 |
| 20 | 0.843, 2.76 | 0.22 | 0.30 ± 0.09 |

At 20 nm the two printed V_S values are evidently exchanged between the panels (0.081 under 45°, −0.843 under 225°): a two-Lorentzian fit to the drawn curves gives |V_S/V_A| = 0.30 at 45° and 0.03 at 225°. The value that belongs to 45° is used here. Fits to the other drawn curves agree with the printed ratios.

The recomputed ξ rises 3.4-fold from 2 to 8 nm and then falls by more than half by 20 nm. These ratios do not depend on μ0M_s or t_FM, and hardly on H_r.

**Literature.** Formula as in [C-009].

**Alternatives.** Fig. 7a may use other devices or angle-fit amplitudes; the paper says it uses the fitted amplitudes at 45°.

**Standard practice.** A table of amplitudes and derived ξ per device (P-3).

**Strongest reading.** The authors' reply is that the plotted points lie at 0.27–0.46 with no trend, and that the recomputed series has no monotonic trend either. But it varies far more than the plotted one, and rises over 2–8 nm, the range where the Pt rise is read as bulk behaviour. Without the t_NM factor of Eq. 4.1, which presumes the calibration of E-01, V_S/V_A itself changes from about 2 to 0.3.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Figs. 5c, 6, 7a, Eq. 4.1
- **Would settle it:** The V_S, V_A, H_r and M_eff behind every point of Fig. 7a.
- **Summary:** The printed amplitudes give ξ rising 3.4-fold from 2 to 8 nm, not the flat series plotted.

### E-03: Pt rises and saturates at the spin diffusion length

**Claim (verbatim).** "the Pt/Py samples exhibit the expected asymptotic increase with Pt thickness, followed by saturation at the spin diffusion length, characteristic of a bulk spin Hall effect." (p. 11)

**Internal evidence.** The points plotted ×2 rise from 0.02 at 2 nm to 0.24 at 8 nm, so Pt reaches about 0.12. The rise saturates near 8 nm, several times the 1.1 nm found by SP-FMR (Fig. 3b); the fit model and its length are not given. Fig. 7b (Py(t)/Pt(8), Pt on top, the reverse of the Fig. 7a order) gives ξ ≈ 0.033 at t_Py = 6 nm and extrapolates to 0.032 at 7 nm, against 0.12 for Pt(8)/Py(7) in Fig. 7a.

**Literature.** Not needed.

**Alternatives.** Stack order or an interface-dependent loss below a few nm.

**Standard practice.** Stated model and consistent values (P-18).

**Strongest reading.** Pt ξ_FMR rises with thickness up to about 8 nm. That rise, which is what the comparison with MoTe2 uses, is shown in Fig. 7a; the unexplained length and size need a caveat.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 7a, 7b
- **Would settle it:** The Fig. 7a model, its λ, and the Pt values for both stack orders.
- **Summary:** The Pt rise is shown, but its length and size differ from the paper's other Pt data.

### E-04: MoTe2 behaviour contrasts with Pt

**Claim (verbatim).** "This behavior contrasts with the characteristic thickness dependence observed in Pt heterostructures" (Abstract)

**Internal evidence.** In SP-FMR the MoTe2 series starts at 3 nm (B-05). Over the same range the Pt series is also nearly flat: 237, 254, 259 nA at 4, 6, 8 nm and 222 nA at 2 nm (Fig. 3b), a spread smaller than that of the MoTe2 devices (184–233 nA). The visible contrast comes from Pt points at 0 and 1 nm, which have no MoTe2 counterpart. In ST-FMR the contrast rests on Fig. 7a (E-02, E-03).

**Literature.** Not needed.

**Alternatives.** MoTe2 with a bulk length of 1 nm or less would give the same data.

**Standard practice.** Matched thickness ranges reaching below the length being excluded (P-6).

**Strongest reading.** Pt shows a measurable rise at small thickness; whether MoTe2 does is untested below 3 nm in SP-FMR.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-02
- **Basis:** paper: Figs. 3a, 3b, 7a
- **Would settle it:** MoTe2 SP-FMR at 0.5, 1 and 2 nm with continuity checked.
- **Summary:** Over the thicknesses studied for MoTe2, Pt is just as flat in SP-FMR.

### E-05: Pt/Py ξ_DL = 0.022 agrees with literature

**Claim (verbatim).** "Fig. 7(b) shows the linear fit for obtained for the Py(t)/Pt(8) heterostructure, yielding 𝜉𝐷𝐿 = 0.022, good agreement with previously reported values for Pt/Py." (p. 12)

**Internal evidence.** The drawn line has slope ≈ −61 nm and intercept ≈ 40.4, giving 0.025, close to the stated 0.022.

**Literature.** The paper cites two sources for the agreement. Its ref. [61] reports ξ_DL = 0.022 ± 0.003 for Py(t)/Pt(8) with t = 3–6 nm, the same value and thicknesses [C-014], so it is not clearly an independent check. The other, [59], reports J_S/J_C = 0.056 ± 0.005 for Pt(6)/Py(4) and estimates θ_SH = 0.076 [C-009], two to three times larger.

**Alternatives.** Pt/Py values depend on Pt resistivity, thickness and interface.

**Standard practice.** Reproducing a known system is the check of the chain (P-18).

**Strongest reading.** The value agrees with one cited source and lies below the other. It is a setup check; no comparison between MoTe2 and Pt uses its size.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7b; C-009; C-014
- **Would settle it:** An independent Pt/Py benchmark with matched Pt resistivity.
- **Summary:** The value matches ref. 61 but is two to three times below the other cited benchmark.

### E-06: ξ_DL = 0.13 for MoTe2 at 45°

**Claim (verbatim).** "Fig. 7(c) shows the linear fit for obtained for the MoTe2(3)/Py(t) heterostructure for 𝜙 = 45º, yielding 𝜉𝐷𝐿 = 0.13" (p. 12)

**Internal evidence.** The line and intercept (≈ 7.4) give 0.134. But at t_Py = 7 nm the measured point is 1/ξ = 6.0, ξ ≈ 0.17, while Fig. 7a gives 0.38 ± 0.05 for nominally the same MoTe2(3)/Py(7) at 45°, a factor 2.3. The method inherits E-01.

**Literature.** Not needed.

**Alternatives.** Different devices; if so the device spread exceeds every quoted error bar.

**Standard practice.** One value per stack, with uncertainty (P-2, P-13).

**Strongest reading.** The Fig. 7c points extrapolate to 0.13 under Eq. 4.1's assumptions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Figs. 7a, 7c
- **Would settle it:** Reconciling the two MoTe2(3)/Py(7) values with a calibrated current.
- **Summary:** The same stack is 0.17 in Fig. 7c and 0.38 in Fig. 7a, and the calibration assumption fails.

### E-07: ξ_DL = 0.39 at 225°

**Claim (verbatim).** "the analysis at 𝜙 = 225° gives a substantially larger value of 𝜉𝐷𝐿 = 0.39" (p. 12)

**Internal evidence.** No 225° fit, data points or uncertainty are shown. For MoTe2(3)/Py(7) the Fig. 8b curves give |V_S| equal at 45° and 225° and |V_A| larger near 225°, so ξ_FMR there should be lower, not three times higher (the Fig. 7c devices may differ). Inherits E-01.

**Literature.** Not needed.

**Alternatives.** A different device set.

**Standard practice.** Show the fit (P-13).

**Strongest reading.** None beyond an assertion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: p. 12, Fig. 8b
- **Would settle it:** The 225° plot of 1/ξ against 1/t_Py with amplitudes.
- **Summary:** The largest value is stated without any data and runs against the 3 nm angular data.

### E-08: angular dependence of ξ_DL from extra damping-like torques

**Claim (verbatim).** "The strong angular dependence of 𝜉𝐷𝐿 reflects the presence of additional non-conventional damping-like torque components arising from the reduced symmetry of the MoTe 2 interface." (p. 12)

**Internal evidence.** ξ_DL is built from V_S, and the V_S fit of the 3 nm device (Fig. 8b) has no 45°/225° difference. An out-of-plane damping-like torque would enter V_A, not V_S (D-05).

**Literature.** [C-006] [C-007].

**Alternatives.** Noise or device differences in the two fits.

**Standard practice.** P-17.

**Strongest reading.** Two analyses give different numbers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-07, D-05
- **Basis:** paper: Fig. 8b; C-006
- **Would settle it:** V_S(φ) for the Fig. 7c devices with the fitted terms.
- **Summary:** The proposed torque would not appear in V_S, and the shown V_S has no such asymmetry.

### E-09: 0.39 close to 0.35 from switching

**Check.** [31] reports ξ_SH ≈ 0.35 from current-induced switching without external field, on its thinnest device, a 66.1 nm crystalline 1T′-MoTe2 flake with Py [C-008]. The number is quoted correctly; the sample (66 nm single crystal against 3 nm sputtered film) and quantity differ, and "optimized" is not in the source's wording for it. The closeness carries no weight, and 0.39 itself is unsupported (E-07).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-07
- **Basis:** paper: p. 12; C-008
- **Would settle it:** A comparison at matched material and thickness.
- **Summary:** The 0.35 is correctly quoted but refers to a very different sample.

### E-10: comparable to or exceeding heavy metals and crystalline TMDs

**Claim (verbatim).** "sputtered MoTe2 can generate highly efficient spin-orbit torques comparable to or exceeding those reported for conventional heavy metals and high-quality crystalline TMD systems." (Conclusions, p. 14)

**Internal evidence.** Rests on 0.13–0.39, which rest on E-01, E-06 and E-07.

**Literature.** Large values for MoTe2 have been reported by other methods [C-008] [C-011]; these show the material can be efficient, not that these films are.

**Alternatives.** An uncalibrated V_S/V_A ratio.

**Standard practice.** Calibrated efficiency and spin Hall conductivity (P-9).

**Strongest reading.** Torque-like signals are present.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-06, E-07
- **Basis:** paper: Fig. 7, App. A
- **Would settle it:** Efficiency and conductivity per unit field with the current split measured.
- **Summary:** The values compared are not calibrated.

### E-11: agreement with single-crystal and polycrystalline MoTe2

**Check.** Added in this phase. Of refs 31, 33, 34 cited, [33] studies WTe2, not MoTe2 [C-006]; [34] is single-crystal β-MoTe2 and reports torque conductivities [C-012]; [31] is a crystalline flake [C-008]. None reports polycrystalline MoTe2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-006; C-012; C-008
- **Would settle it:** Citing sources that report ξ for polycrystalline MoTe2.
- **Summary:** The cited works include WTe2 and no polycrystalline MoTe2.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: added E-11
