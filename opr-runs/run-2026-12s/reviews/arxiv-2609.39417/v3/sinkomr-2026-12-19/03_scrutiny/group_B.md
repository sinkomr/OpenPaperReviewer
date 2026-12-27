# Group B: Electrostatics, filling and field calibration

### B-01: ν and D are linear in V_Probe and V_PG

**Check.** Standard dual-gate electrostatics: n = (C_p V_Probe + C_b V_PG)/e and D ∝ (C_p V_Probe − C_b V_PG) hold for a layer whose chemical potential changes little. An estimate (calculation): filling ν = 0 to 1 moves the Fermi level by at most about 10 meV (a quarter of the band) against an electrostatic range of about 0.29 V × 2 (Δn = 2 C_p ΔV/e), so the linear approximation is good to about 2–3%, except for a jump of the chemical potential across a gap, which the paper acknowledges (p. 3, S4). The derivation is in the unavailable Supplemental Sec. S3, but the claim is routine.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Linear mapping is standard and good to a few percent away from gaps; offsets at gaps are acknowledged by the paper.

### B-02: d0 ≈ 2 nm and ε = 3.3

**Check.** These are inputs, stated without uncertainty or an AFM image; ε = 3.3 has no source in the main text. Sensitivity (calculation, a = 0.316 nm; C_p = ε0 ε/d0 = 14.6 mF/m² at the stated values, i.e. 9.1×10^12 cm⁻² per V): the density per volt scales as ε/d0, so ±0.3 nm in d0 gives about ±15% and ε between 2 and 3.3 gives −40% to 0%. The abstract of [34] says screening in 3–5-layer h-BN is up to 60% weaker than bulk (the ε it implies is not stated there) [C-003]. A consistency check on these inputs (B-03) agrees with the moiré density to 2% at the stated values, so the stated inputs are at least consistent with the device. The missing uncertainty is a caveat to the D scale and to ν away from ν = 1 (B-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The inputs are plausible and reproduce the moiré density in device 1 to 2–3%, though no uncertainty or source is given.

### B-03: The ν–D transformation of raw maps

**Claim (verbatim).** "This electrostatic transformation allows us to display raw dI/dVProbe (VProbe, VPG) signals as dI/dVProbe (ν, D) maps." (p. 3)

**Internal evidence.** The transformation uses k = 13.3 and 6.5, read from gate-map slopes "parallel to the conduction-band edge or the ν = 1 feature". Using the ν = 1 feature to set a slope is a circular element, but the absolute scale can be checked independently, and I did so (calculation, device 1). Fig. 3b gives ν = 0 at V_Probe ≈ 0.363 V (current onset) and the ν = 1 minimum at ≈ 0.650 V (±0.005 V). Along the constant-D trajectory both gates contribute equally, so Δn = 2 C_p ΔV/e = 2 × 14.6×10^-3 F/m² × 0.287 V / 1.602×10^-19 C = 5.2×10^12 cm⁻². The moiré density for 56.1° (θ = 3.9° from 60°, λ = a/(2 sin(θ/2)) = 4.64 nm, A = (√3/2)λ² = 18.7 nm²) is 1/A = 5.36×10^12 cm⁻². The ratio is 0.98 (re-read in Phase 7: onset 0.360 V, minimum 0.649 V, ΔV = 0.289 V, 5.3×10^12 cm⁻²). On the paper's printed ν axis (ticks at ν = 0 and ν = 1: 0.356 and 0.660 V) ΔV = 0.304 V gives 5.5×10^12 cm⁻², ratio 1.03, and the minimum itself sits at printed ν ≈ 0.96. Uncertainty: d0 ±15%, the angle (±0.1° gives ±5%), and ε unknown below 3.3 (ε = 2 would give 0.59). So the ν = 1 assignment in device 1 is consistent with one electron per moiré cell, if ε is near 3.3. The same check for device 2 is not possible from the printed material (no V_Probe axis). Limits: ν = 0 is set at the current onset (a band edge that may shift with D and bias), the fractional positions come from linear interpolation, and the bias-induced offset of minima from equilibrium centres (S4) is not quantified in the main text. In Fig. 4c the ν = 1 feature sits exactly on the dashed line at 1.00, which suggests per-device normalisation.

**Literature.** [20] scales n0 with angle in the same way (2.85×10^12 cm⁻² at 57.15°); 5.36 against 2.85 is the expected ratio (3.9/2.85)² = 1.87 [C-001].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. 3b (V_Probe at ν = 0 and 1), Fig. 4c; C-001
- **Would settle it:** the V_Probe calibration of device 2, ν-offset analysis of Supplemental Sec. S4, and a field-dependence check of ν = 1.
- **Summary:** The ν scale of device 1 agrees with the moiré density to 2–3% by my check; device 2, and the offsets that move minima away from equilibrium fillings, are not shown, so fractional positions are approximate.

### B-04: Reported D values

**Claim (verbatim).** "reported as D ≈ −101.6 mV/nm" (Fig. 3 caption)

**Check.** D is derived from d0, ε and k, which carry about ±20% together (B-02), and D = 0 is not defined (a work-function or doping offset between the probe FLG and bottom FLG would shift it). Four significant figures are therefore not meaningful, and the thresholds "D < −75 mV/nm" (abstract) and "−67 and −154 mV/nm" (Fig. 4) carry the same ±20% plus an unknown offset. This affects how sharply "for D < −75 mV/nm" can be stated, not the existence of the features.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 caption, p. 3
- **Would settle it:** the definition of D = 0 and an uncertainty on D from d0, ε, k.
- **Summary:** D values are quoted to four digits without an uncertainty or zero reference; they are good to roughly 20% at best.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
