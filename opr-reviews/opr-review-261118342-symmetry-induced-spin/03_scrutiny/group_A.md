# Group A: Sample, device and data processing

### A-01: Heterostructure and growth

**Check.** SI A gives the full layer stack (80 nm Hg0.3Cd0.7Te / 70 nm HgTe / 80 nm Hg0.3Cd0.7Te, 15 nm HfOx, Ti/Au) and Fig. S1 the Hall bar. Thickness is nominal; no X-ray or strain characterisation is shown (P-26), and the main text says "virtual CdTe substrate [24]" while SI A says "thick CdTe buffer layer". Neither gap affects the claim as a statement of what was grown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Quantization below 1 T

**Check.** Fig. 1(c) shows Rxy steps at h/νe² with ν = 7–14 at 0.75 T and Fig. 1(b) shows Rxx minima of a few hundred ohms, not zero. The plateaus are visible, which is what the claim says; "high quality" is supported in part by the stated mobility (A-03).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Mobility

**Claim (verbatim).** "The carrier mobility is µ ≈ 600 × 10³ cm² V⁻¹ s⁻¹ in the n-type regime (total carrier density n ≳ 1 × 10¹¹ cm⁻²)." (SI A, p. 11)

**Internal evidence.** Stated as the result of single-carrier Drude fits; no data, field range or density at which the fit was made are shown, and the paper notes the values "contain contributions from all carriers". The value is plausible given visible quantization at 0.75 T (µB ≈ 45 ≫ 1).

**Literature.** Comparable mobilities are reported for MBE HgTe 3D TI layers [C-005]; not needed for the verdict.

**Alternatives.** A single-carrier Drude fit in a multi-carrier regime gives an effective value; the paper says so.

**Standard practice.** A characterisation number; the fit data would normally be shown (P-18). Optional for the paper's argument.

**Strongest reading.** An approximate, effective mobility of order 10⁵–10⁶ cm²/Vs.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI A; Fig. 1(c)

### A-04: Axis scaling and the gate-action ratio

**Claim (verbatim).** "the axes have been scaled such that a given distance on the horizontal and vertical axis corresponds to the same change in carrier density ... with Atg /Abg ∼ 38." (p. 2)

**Internal evidence.** SI C defines the procedure: P and Q estimated by eye, then the Vbg coordinates of P and Q adjusted to minimise the reflection asymmetry of σxy (Eq. 10), reducing rms(Δσxy) from 0.342 to 0.094 e²/h (Fig. S5). Recomputed: (7.6 − 1.0)/(0.185 − 0.012) = 38.2, matching "≈ 38". SI C also says earlier "Atg/Abg ≈ 40"; the initial estimate gives (7.4 − 1.25)/0.173 = 35.5, so "≈ 40" matches neither value (P-3). The Vtg coordinates of P and Q are fixed by eye and not optimised; no uncertainty is given for the ratio (P-18).

**Literature.** Not applicable.

**Alternatives.** Because the scaling is chosen to make the map symmetric about P–Q, the symmetry in Fig. 2(a) is partly built in by the optimisation (see B-04).

**Standard practice.** The procedure is described in enough detail to repeat (P-12) and the unscaled data are shown (Figs. S2, S3), which is good practice (P-13).

**Strongest reading.** The scaling procedure is as stated and gives Atg/Abg ≈ 38; the "≈ 40" in SI C is an inconsistent figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI C, Fig. S5

### A-05: Density calibration along P–Q

**Claim (verbatim).** "The fitted value is a = (1.86 ± 0.03) × 10¹¹ cm⁻² and P and Q correspond to a total density nP = (1.06 ± 0.02) × 10¹¹ cm⁻² and nQ = (2.92 ± 0.02) × 10¹¹ cm⁻²" (SI C, p. 12)

**Internal evidence.** Recomputed: 1.86 × 0.57 = 1.06 and 1.86 × 1.57 = 2.92, as stated; eB/h at 0.75 T = 0.181 × 10¹¹ cm⁻², as stated. The fit is constrained to pass through YCNP, but in Fig. S6 the measured σxy·eB/h curve lies near 1.2 × 10¹¹ cm⁻² at P, above the fitted line (1.06), and Fig. 2(b) shows Rxy ≈ 3.9 kΩ at P (ν ≈ 6.6, n ≈ 1.2 × 10¹¹ cm⁻²). Between CNP and P the trajectory crosses regions III/IV, where linearity of density in Y is not guaranteed. The quoted ±0.02 for nP comes from the fit and does not cover this ~0.1 × 10¹¹ cm⁻² offset.

**Literature.** Not applicable.

**Alternatives.** Non-linear gate response between CNP and P (charging of massive states, quantum capacitance) would produce exactly this offset.

**Standard practice.** Calibration is described (P-19); the residual at P is visible in the figure but not discussed.

**Strongest reading.** The calibration is accurate for the fitted range (Y ≈ 0.1–1, ν = 7.5–15.5); nP is underestimated by about 0.1 × 10¹¹ cm⁻² compared with the Hall value at P.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI C; Fig. S6; Fig. 2(b)
- **Would settle it:** a fit without the YCNP constraint, or the Hall density read directly at P.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04 (B-04, B-05), A-05 (D-03)
- Registry changes made in this phase: none
