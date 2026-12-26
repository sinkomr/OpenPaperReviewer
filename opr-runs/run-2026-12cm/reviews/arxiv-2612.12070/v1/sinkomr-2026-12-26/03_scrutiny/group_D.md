# Group D

### D-01: sharp peaks at ν=1, 2

**Check.** Fig. 4a,b show no sharp peak at ν=0 (small undulations only) and narrow MIM-Im peaks at ν=1 and 2; D3 shows the same pattern (Fig. S1d). Consistent with the prior report [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; Fig. S1d; C-005
- **Summary:** Visible in maps and line cuts, and in a second device.

### D-02: broad feature

**Check.** Fig. 4a,b show a few-hundred-nm feature at partial fillings with a double structure slightly above integers; D3 shows the broad feature (Fig. S1d).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Directly visible in Fig. 4.

### D-03: frequency collapse

**Claim (verbatim).** "all MIM-Im traces collapse onto a single curve, exhibiting a pronounced peak with a full width at half maximum (FWHM) of 90 nm" (III, p. 8)

**Internal evidence.** Fig. 5a: six frequencies overlap in shape and height within noise; FWHM about 90 nm read at half height.

**Literature.** No outside source needed.

**Alternatives.** MIM gain depends on frequency, so volts must have been rescaled; the caption says only "normalized to the substrate level". The rule fixes whether equal heights are a result.

**Standard practice.** The scaling factors should be given (P-8).

**Strongest reading.** Peak shape, width and peak-to-bulk ratio are independent of f over 0.41–4.91 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** State the per-frequency gain and offset.
- **Summary:** Shape and width collapse; height collapse depends on an unstated scaling.

### D-04: weak field dependence

**Check.** Fig. 5b: peak above bulk falls from about 0.38 to 0.31 V from 4 to 8 T and width narrows slightly (tapping 10 nm).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Summary:** Read from Fig. 5b.

### D-05: dissipationless edge channel

**Claim (verbatim).** "the sharp edge peak at 𝜈 = 2 arises from a compressible and dissipationless edge channel" (I, p. 2)

**Internal evidence.** MIM-Re shows no edge feature at ν=2 at any frequency or field (noise about ±0.02 V against a 0.3 V Im peak). A compressible strip in an incompressible bulk reproduces an Im-only peak (Fig. 6d).

**Literature.** Narrow edge channels at the magnetic-length scale are reported by STM (Refs. 50, 51, not opened).

**Alternatives.** A static dielectric edge effect would also give Im without Re; its ν dependence (peaks only near edge-state plateaus, none at ν=0) argues against it.

**Standard practice.** Adequate.

**Strongest reading.** As written, with dissipation below the Re noise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 5, Fig. 6a–d
- **Summary:** Re is at noise while Im peaks, across frequency and field.

### D-06: width set by geometry

**Claim (verbatim).** "For the dissipationless QH edge, the peak width is set by the tip-sample geometry rather than by edge magnetoplasmons." (Abstract)

**Internal evidence.** Fig. 5a: width independent of f over a factor of 12. FEA with a 10 nm strip and static 10 nm gap gives 100 nm against 90 nm (Fig. 6d). Tip apex 80 nm, top hBN 20 nm.

**Literature.** Ref. 31 sets the width by the EMP length 1/k_ω, up to microns [C-004]. Earlier MIM on similar graphene found widths shrinking from about 600 to 160 nm with a sharper, closer tip [C-005], which supports geometry.

**Alternatives.** An EMP-length width should depend on frequency and sample size; no dependence is seen. A wider compressible strip below about 90 nm is not excluded, but the claim concerns what sets the width.

**Standard practice.** Variation of tip size or height on this device and a demodulated simulation would strengthen it (P-13, P-14); neither is needed for the qualitative claim.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a, Fig. 6d; C-004; C-005
- **Summary:** Frequency independence, geometry estimate, FEA and earlier tip-dependence agree.

### D-07: EMP frequency estimate

**Claim (verbatim).** "the unscreened model gives a first EMP frequency of approximately 30 GHz at 𝜈 = 2 and 𝑞𝑦 = 2𝜋/𝐿 (SM, Sec. S8), well above the frequencies in Fig. 5(a)" (III, p. 10)

**Internal evidence.** The 30 GHz follows from the unscreened formula (recomputed: 29.8 GHz, ε = 3.5ε0, L = 100 µm, l_B = 9.1 nm). The graphite gate is 30 nm below, far closer than 1/q = 16 µm. Replacing ln(1/q l_B) = 7.5 by ln(2d/l_B) = 1.9 gives about 8 GHz (order of magnitude only; drift velocity raises it).

**Literature.** Measured graphene EMPs at ν=2 give 1.6 GHz for a 1000 µm perimeter [C-008], about 16 GHz if scaled to 100 µm, for a structure without a nearby gate.

**Alternatives.** The S8 text notes that the gate can lower the frequency.

**Standard practice.** A gated estimate would be expected (P-15).

**Strongest reading.** The measured range lies below the fundamental, supported empirically by the absent f dependence and Re signal, but possibly by less than a factor of two rather than six.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: S8; C-008
- **Would settle it:** Estimate f_EMP with the gate, or measure it.
- **Summary:** The margin from resonance is overstated; screening by the gate is left out of the number.

## Group D summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
