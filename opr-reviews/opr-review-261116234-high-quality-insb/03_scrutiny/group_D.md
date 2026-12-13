# Group D: Electrical and quantum transport

Passages re-read: pp. 8 (device methods), 15-16; Fig. 5 (viewed at 250 dpi). Reference [36] read in full before the verdicts (ref_36.md).

### D-01: Electron mobility near 19 000 cm²/Vs

**Claim (verbatim).** "Transport measurement reveals an electron mobility near 19 000 cm²/Vs." (Abstract)

**Internal evidence.** One device (device A, ~1 μm channel, Fig. 5a), one gate sweep from negative to positive (Fig. 5b), dc bias 10 mV, two-terminal, below 50 mK. The model G = (Rs + L²/(μC(VBG − Vth)))⁻¹ is fitted with Rs, Vth and μ free and C fixed at 2.44×10⁻¹⁷ F from a finite-element calculation on the measured cross-section (Fig. 5c); a filter resistance of ~3.5 kΩ is subtracted first. The inset gives μ = 1.9×10⁴ cm²/Vs, Rs = 2.2 kΩ. Shown and consistent between abstract, text (p. 15, p. 17) and figure. Not given: uncertainty on μ (P-3), the effect of the uncertainty in C (μ ∝ 1/C, P-4, P-57), the fitting range (P-46), parameter correlations between μ and Rs (P-55), residuals (the data run above the fit at 12-20 V and below it at 6-10 V, Fig. 5b; P-56), a reverse sweep or hysteresis (P-48), gate leakage (P-49), and the number of devices measured (P-59). Additional mobility data are said to be in S6, which was not supplied.

**Literature.** The extraction follows [36] ([C-001]), which uses the same model with "the mobility µ, the interface resistances Rs, and the threshold voltage Vth" as free parameters, restricts the fit range, and takes into account that quantum confinement "reduces the classical capacitance by ∼ 20%". [36] also finds sweep-direction dependence: forward-sweep mobility exceeds reverse (µf = 3.1 versus µr = 1.9 ×10⁴ cm²/Vs for 2 μm devices). The value here is from the forward direction only, so it is the direction that gives the higher value in [36].

**Alternatives.** Contact resistance that varies with gate voltage would bias μ (P-47); [36] tested its constant-Rs assumption, this paper does not. Quantum capacitance correction (~20% in [36]) and capacitance screening by the contacts change C and hence μ in proportion.

**Standard practice.** Field-effect mobility from several devices with mean and spread, both sweep directions, and the capacitance uncertainty carried through ([C-001]; P-46, P-48, P-58, P-59).

**Strongest reading.** One device, in the forward sweep, gives a field-effect mobility of about 1.9×10⁴ cm²/Vs by the established method of [36], with an uncertainty of at least the ~20-30% that the capacitance alone carries; how typical this value is of the material is not shown in the main text.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b, p. 15; C-001
- **Would settle it:** Mobilities of all measured devices (forward and reverse sweeps) with mean and spread, and the fitted-parameter uncertainties (S6).

### D-02: Capacitance 2.44×10⁻¹⁷ F by finite elements

**Claim (verbatim).** "Based on Figure 5c, we estimate C = 2.44 × 10-17 F using a finite element method following Ref. [36]." (p. 15)

**Internal evidence.** The geometry is taken from a cross-section of the measured device (Fig. 5c), which is good practice. The FEM model, the dielectric constants, contact screening and any quantum correction are not described. A wire-over-plane estimate with r ≈ 65 nm, h = 365 nm, arccosh(h/r) ≈ 2.41 gives C/L ≈ 5.7×10⁻¹¹ F/m with an effective permittivity of 2.45 (wire on SiO₂, vacuum above), i.e. ~5.7×10⁻¹⁷ F for 1 μm without contact screening; the stated value is ~2.3× lower. Contact screening reduces C strongly at ~1 μm contact spacing ([C-001]: contacts "lead to a non-linear C(L) at small contact spacing"), so the stated value is plausible but cannot be reproduced from what is given. The inset in Fig. 5b gives 2.4×10⁻¹⁷ F, consistent after rounding.

**Literature.** Method of [C-001].

**Strongest reading.** A capacitance of this order follows from the geometry; the exact value depends on model details not stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c; C-001

### D-03: "not the highest but decent"

**Check.** [36] reports average mobilities of ~2.5×10⁴ cm²/Vs over ~15 MOVPE InSb devices at 4.2 K, and forward-sweep means of 2.4×10⁴ cm²/Vs for 1 μm spacing ([C-001]); stemless Au-catalysed InSb wires reach an average of 4.4×10⁴ cm²/Vs ([C-005], abstract). A single-device forward value of 1.9×10⁴ cm²/Vs is below these and within a factor ~2, so the comparison as worded is fair. It is not on equal terms in temperature (4.2 K versus <50 mK) or device count (P-51, P-64).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-04: Surface oxide as a major disorder source

**Claim (verbatim).** "The EDS map in Figure 5d highlights the surface oxides of the nanowire, which can be a major disorder source." (p. 16)

**Internal evidence.** Fig. 5d shows an O-rich shell around the wire cross-section, establishing a surface oxide. Whether it limits mobility is not tested (no passivated or capped control, no ageing study, P-63).

**Literature.** [C-001] concludes that mobility in its InSb wires "is currently limited by adsorption of molecules to the nanowire surface and/or the substrate", which makes the surface a plausible disorder source, but that is a different mechanism (adsorbates) and system.

**Alternatives.** The ~4% As (C-06), residual Ga, or the SiO₂ substrate could limit mobility as much or more.

**Strongest reading.** A native oxide shell is present; its role in limiting mobility is a hypothesis.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d; C-001
- **Would settle it:** Mobility of capped or passivated wires from the same growth compared with uncapped ones.

### D-05: Plateaus at 0.5, 1.0 and 1.5 ×2e²/h at 4.15 T

**Claim (verbatim).** "The lower panel shows a line cut at 4.15 T, where the 0.5, 1.0, and 1.5 plateaus (in units of 2e2/h) can be revealed. A contact resistance of 1 kΩ is assumed and subtracted from this device." (p. 16)

**Internal evidence.** In Fig. 5f the 0.5 plateau is clear and extends over ~1 V of gate voltage and, in the colour map, from ~2 T to 6 T; features at 1.0 and 1.5 are short shoulders. At B = 0 no plateau is visible. The 1 kΩ is "assumed", not determined (P-52). Sensitivity: at 0.5 × 2e²/h the device resistance is 25.8 kΩ, so a ±1 kΩ error moves the plateau by ~4%; at 1.5 × 2e²/h (8.6 kΩ) by ~12%. The first plateau's value is robust; the alignment of the 1.0 and 1.5 features depends on the assumed value. Only the processed trace is shown (P-10).

**Alternatives.** Resonances or Fabry-Pérot features can mimic short shoulders; the robustness of the 0.5 plateau across field argues against that for the first plateau.

**Strongest reading.** A clear spin-resolved first plateau at ~0.5 × 2e²/h at fields above ~2 T, and weaker shoulders near 1.0 and 1.5 whose positions depend on an assumed series resistance.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f, p. 16
- **Would settle it:** Bias spectroscopy (dG/dV versus V and VBG) at 4 T, which fixes the series resistance from the plateau diamonds independently.

### D-06: (Quasi-)ballistic transport at finite field

**Claim (verbatim).** "Ballistic transport can be achieved in a short-channel device (~320 nm long) at finite magnetic fields, evidenced by the observation of quantized plateaus." (p. 17)

**Internal evidence.** One device (device B, ~320 nm). Plateaus develop only at finite field (D-05). The abstract's wording is "quasi-ballistic". An estimate of the mean free path from device A: at VBG = 20 V, N = C·V/e ≈ 2.44×10⁻¹⁷ × 20 / 1.6×10⁻¹⁹ ≈ 3.0×10³ electrons per μm; over a hexagonal cross-section of ~1.5×10⁻¹⁰ cm² this is n ≈ 2×10¹⁷ cm⁻³, k_F = (3π²n)^(1/3) ≈ 1.8×10⁸ m⁻¹, and l = ħk_Fμ/e ≈ 0.23 μm, shorter than the 320 nm channel. So the zero-field transport is expected to be quasi-ballistic, and the field-induced plateaus fit suppressed backscattering, as the paper says (p. 16). The S6 additional data were not supplied.

**Literature.** Field-induced plateaus in InSb wires above ~4 T were observed earlier, while zero-field quantization required improved contacts and hBN dielectrics ([C-002]: "quantized conductance in InSb nanowires has only been observed at high magnetic fields (> 4 T), where electron backscattering is strongly suppressed"). The result here is at that earlier level.

**Alternatives.** Plateau-like shoulders from resonances (see D-05); not excluded for the higher plateaus without bias spectroscopy.

**Standard practice.** Bias spectroscopy, zero-field data, and more than one device (P-52, P-59, P-13).

**Strongest reading.** One 320 nm device shows a field-induced first conductance plateau consistent with quasi-ballistic few-mode transport at high field; ballistic transport at zero field is not shown, consistent with the abstract's "quasi-ballistic" but not with the unqualified "Ballistic transport" of the conclusions.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f; Fig. 5b (for the mean-free-path estimate); C-002
- **Would settle it:** Bias spectroscopy and zero-field conductance of several short devices (S6).

### D-07: g-factor ~25

**Claim (verbatim).** "Based on the size of this 0.5 plateau and its evolution in B, we extracted a Landé g-factor of ~ 25." (p. 16)

**Internal evidence.** The plateau width is in gate voltage; converting it to a Zeeman energy needs a lever arm, which normally comes from bias spectroscopy. No lever arm, procedure, fit or uncertainty is given (P-2, P-3, AH-3).

**Literature.** [C-002] extracts g₁ = 39 ± 1 for MOVPE InSb wires from bias spectroscopy ("A linear fit to E1↓ − E1↑ fixed at the origin gives the g-factor of the first sub-band g1 = 39 ± 1"); quantum dots in MBE InSb wires gave level-dependent values "in a range of 18-48" ([C-004]). A value of ~25 is within the range reported for confined InSb but cannot be checked; the ~4% As (C-06) could also lower it.

**Strongest reading.** A g-factor of order 20-40 is plausible; ~25 is not derivable from what is shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 16, Fig. 5f; C-002; C-004
- **Would settle it:** Bias spectroscopy at several fields giving the lever arm and the Zeeman splitting versus B, with a fitted g and uncertainty.

### D-08: Quantum dot and Kondo effects (Fig. S5)

**Claim (verbatim).** "In Figure S5, we also show a short channel device where quantum dot forms, resulting in Kondo effects." (p. 16)

**Internal evidence.** The only evidence is Fig. S5, which was not supplied (no ancillary files on arXiv; the journal SI page was not reachable). Nothing in the main text shows Coulomb diamonds or a zero-bias Kondo peak.

**Standard practice.** Stability diagrams with charging energy and lever arm (P-53); for Kondo, a zero-bias peak in odd-occupancy valleys with its temperature and field dependence (Zeeman splitting).

**Strongest reading.** Nothing can be said from the material available.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p. 16; Fig. S5 not supplied
- **Would settle it:** Fig. S5 with stability diagrams, and zero-bias peaks versus temperature and magnetic field.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06, D-08 (E-07, E-09)
- Registry changes made in this phase: none
