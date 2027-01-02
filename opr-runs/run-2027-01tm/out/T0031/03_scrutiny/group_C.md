# Group C: Transport

### C-01: Expected conductivity and resistivity

**Check.** ρ = 1/σ: 1/(100 S/cm) = 10 mΩ·cm and 1/(500 S/cm) = 2 mΩ·cm. The printed 0.2–1.0 mΩ·cm is a factor of 10 low (P-7).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** Correct the conversion.
- **Summary:** 100–500 S/cm is 2–10 mΩ·cm, ten times larger.

### C-02: Transport shows metallic edge channels

**Claim (verbatim).** "Two- and four- probe, electron transport measurements are consistent with metallic conduction channels along the edges of the Sb2Te3 spiral." (Sec. 1, p. 2; Figs. 6–9)

**Internal evidence.** Fig. 6: 0.4–1.9 nA at 2 V (R ≈ 1–5 GΩ). Fig. 9, four-probe: slopes of about 5.6 and 0.75 nS (0.18 and 1.3 GΩ). One edge channel, e²/h = 38.7 µS, is about 7×10³ to 2×10⁵ times larger. The paper's own bulk expectation (ρ = 2–10 mΩ·cm) for L = 2 µm, w = 1 µm, t = 10 nm (assumed geometry) is R = ρL/(wt) = 4–20 kΩ. Inelastic scattering at 293 K raises an edge channel's resistance: with an assumed 10 nm scattering length over 2 µm, R ≈ (h/e²)(1 + L/l) ≈ 5 MΩ, still far below the measured values.

**Literature.** No cited work reports edge transport of this magnitude.

**Alternatives.** Contact or interface barriers, resist or PVP residue under contacts, oxide, substrate leakage, percolative surface or bulk conduction. Four-probe voltage leads at GΩ sample impedance also need verification. None is excluded.

**Standard practice.** P-3, P-8.

**Strongest reading.** "Consistent with" is a weak claim: current passes through non-linear devices, and edge channels in series with large barriers cannot be ruled out. The data are equally consistent with none.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 6 and 9; p. 8
- **Would settle it:** Length-dependent and non-local measurements with temperature dependence and a flat-plate control, showing ohmic contacts.
- **Summary:** Currents are nanoamps at volts; no edge contribution is isolated.

### C-03: Smooth symmetric IV through the gap

**Claim (verbatim).** "through the bandgap of the material, we observe a smooth and symmetric curve with little trace of an energy gap as expected if the current flows through metallic edge states." (Sec. 2.3, p. 11, Fig. 6)

**Internal evidence.** The claim concerns −0.5 to 0.5 V, and the paper notes a slight asymmetry from rectification. There the Fig. 6 traces are smooth and finite, roughly 0.1 nA or less at ±0.5 V except near 0.15 nA, with the two sides differing by up to about a factor of 2 (T1T4). The slope is lowest near zero bias and rises at higher bias.

**Literature.** Not needed.

**Alternatives.** Back-to-back barriers or leakage give the same shape. At 293 K and GΩ resistance, a finite smooth conductance does not require a metallic channel.

**Standard practice.** P-7.

**Strongest reading.** No hard gap is visible in the traces; this does not show that metallic edge states carry the current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Linear-response conductance near zero bias with temperature dependence and a trivial-insulator or flat-plate control.
- **Summary:** Smooth finite low-bias current does not show metallic edge states.

### C-04: Two current-path families differ

**Claim (verbatim).** "Of the two groups of curves T3T2- T3T4 seem similar and T1T4-T2T5 are similar." (Sec. 2.3, p. 11, Fig. 6)

**Internal evidence.** T1T4 and T2T5 are similar. T3T2 carries +1.03 nA at +2 V and T3T4 +0.38 nA; T3T2 is nearly odd-symmetric and shows no strong breakover. The path-dependence argument rests on this grouping.

**Literature.** Not needed.

**Alternatives.** Contact-to-contact barrier variation would explain all differences.

**Standard practice.** Swap source and drain; replicate (P-8).

**Strongest reading.** One pair of configurations is alike; no path-specific signature is established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Would settle it:** Repeated sweeps on several devices with a quantitative comparison.
- **Summary:** The T1T4/T2T5 pair match; T3T2 and T3T4 differ by 2.7 at +2 V.

### C-05: Only four current patterns allowed

**Claim (verbatim).** "There only four patterns of current flow through the system allowed by conservation of charge and by the helicity of the current paths." (Fig. 5 caption, p. 10)

**Internal evidence.** Four branches with two in and two out give C(4,2) = 6 patterns, and three-in/one-out patterns also conserve charge if magnitudes differ. No helicity constraint is written down.

**Literature.** Kirchhoff's current law fixes only the sum.

**Alternatives.** Not applicable.

**Standard practice.** Write the constraint.

**Strongest reading.** Fig. 5 shows four chosen patterns.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-05
- **Basis:** paper: Fig. 5
- **Would settle it:** State the helicity rule and derive which of the six charge-conserving patterns it removes.
- **Summary:** Charge conservation allows six two-in, two-out patterns; the rule is not stated.

### C-06: Transconductance shows p-type material

**Check.** In Fig. 7 I_d decreases toward V_g = +100 V, as for hole conduction, despite large hysteresis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** Drain current falls at large positive gate voltage.

### C-07: Jump in transconductance at 0.75–1.0 V

**Check.** In the lower panel 0.75 and 1.0 V are values of V_sd; g_m rises from about 0.037 to 0.072 nS along the dashed curve. The visible outlier is at 1.5 V. The text also defines transconductance as I_d/V_sd, which is a conductance (P-7).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** Identify the feature and correct the axis.
- **Summary:** The 0.75–1.0 axis is source–drain voltage and shows no clear jump.

### C-08: Barriers set by chemistry, not work function

**Claim (verbatim).** "we can say that the barrier heights of these systems is influenced more by the chemical interactions of the contact metals with the Sb2Te3 than the workfunction differences." (Sec. 2.3, p. 14, Fig. 8)

**Internal evidence.** Fig. 8 has one curve per metal; no barrier is fitted and no interface is examined. The Ti layer is given as 10 nm and as 5 nm (p. 12).

**Literature.** Ref. 33, cited with ref. 34 for Pt and Pd being unlikely to form compounds, is by its abstract a thickness-dependent resistance study of Bi2Te3 and Sb2Te3 films (C-010). Ref. 34 could not be read.

**Alternatives.** Device-to-device variation; residue; geometry.

**Standard practice.** P-8.

**Strongest reading.** The three devices differ in IV shape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; C-010
- **Would settle it:** Several devices per metal with extracted barrier heights and interface microscopy.
- **Summary:** One trace per metal and no barrier height extracted.

### C-09: Four-probe IV has two slopes

**Check.** Slopes are about 5.4 nS (positive side) and 0.75 nS (negative side), with a transition near +0.15 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 9
- **Summary:** The curve has slopes differing about sevenfold.

### C-10: Intercept offset is capacitive

**Check.** A displacement current I = C dV/dt changes sign with sweep direction and scales with rate; neither is shown. Other offsets (amplifier, trapped charge, photovoltage) would look the same in one sweep (P-5).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 9; no sweep rate or reverse sweep
- **Would settle it:** Forward and reverse sweeps at two rates.
- **Summary:** No sweep-rate test is shown.

### C-11: Flux locks injection direction into the edge channel

**Check.** The paper labels it speculation. Estimate: a loop of radius 0.5 µm carrying 4 nA has B = μ0 I/2r ≈ 5 nT, and μ_B B ≈ 3×10⁻¹³ eV, against kT = 25 meV at 293 K (P-4).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 14, stated as speculation
- **Would settle it:** Reverse source and drain and test whether the high-conductance side reverses.
- **Summary:** Offered as speculation; field from nanoamps is negligible.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 6 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-05
- Registry changes made in this phase: none
