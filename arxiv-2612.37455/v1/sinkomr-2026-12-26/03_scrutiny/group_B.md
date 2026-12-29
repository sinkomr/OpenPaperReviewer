# Phase 3: Group B, 100 BL device

### B-01: Quantized plateaus

**Claim (verbatim).** "Hall plateaus are indicated from h/5e2 to h/2e2 and fit experimentally within ~1% which is the accuracy level determined by the current" (Sec. III A, p. 8)

**Internal evidence.** Plateaus at h/5e2 to h/2e2 are clear; the raw ν = 2 value is within about 1% of 12906 Ω.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** None that changes the verdict beyond what is described above.

**Standard practice.** Checklist items P-7. (Items: P-7.)

**Strongest reading.** Plateaus at h/5e2 to h/2e2 are clear; the raw ν = 2 value is within about 1% of 12906 Ω.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-017
- **Summary:** Plateaus at h/5e2 to h/2e2 are clear; the raw ν = 2 value is within about 1% of 12906 Ω.

### B-02: Dissipationless states

**Check.** ρxx falls to the noise floor around 16.5, 20.7 and 27.7 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** ρxx falls to the noise floor around 16.5, 20.7 and 27.7 T.

### B-03: Quantum-well 2DEG, single valley

**Check.** Consecutive plateaus ν = 2–5 at N = 2.0e12 cm^-2 are consistent with no further degeneracy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b, Table I
- **Summary:** Consecutive plateaus ν = 2–5 at N = 2.0e12 cm^-2 are consistent with no further degeneracy.

### B-04: Carrier densities

**Claim (verbatim).** "The compensated electron density, N−P is 1.23±0.04×1012 cm-2 from Eq. (1) in the semimetallic-low field region." (Sec. III A, p. 8)

**Internal evidence.** 1/(e·506 Ω/T) = 1.23e16 m^-2; 522 Ω/T (Fig. 2b and text) gives 1.20e16 m^-2. Eq. (1) is the HIGH-field two-carrier limit (μB ≫ 1 for both carriers), not a low-field similar-mobility limit (at low field with equal mobilities the magnitude is (N−P)/[e(N+P)^2]). Here ρxy/ρxx ≈ 19 at 5 T, giving μB of order 40 for equal mobilities, so the high-field limit plausibly applies.

**Literature.** Ref. 27 reports μe = 20000 and μh = 5000 cm^2/Vs in a Bi nanowire (factor 4) [C-008].

**Alternatives.** A third carrier or substrate conduction below 1 T.

**Standard practice.** A two-band fit of ρxx(B) and ρxy(B) with uncertainties. (Items: P-2, P-7.)

**Strongest reading.** N−P ≈ 1.2e12 cm^-2, with about 3% difference between the two quoted slopes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 2b; C-008; C-017
- **Would settle it:** Two-band fit to both tensor components.
- **Summary:** The value follows from 506 Ω/T, but Fig. 2b quotes 522 Ω/T and the stated basis for Eq. (1) is wrong.

### B-05: Semimetal-to-semiconductor transition

**Claim (verbatim).** "With applied magnetic fields along [111] perpendicular to the plane of the device, this transition is at 15 T and is defined in the (100 BL) quantum well system when ρxx goes to 0 with quantized Hall plateaus" (Sec. IV A, p. 11)

**Internal evidence.** The low-field slope (506 Ω/T) exceeds 1/(eN) = 314 Ω/T and ρxy stays above the 314 Ω/T line below about 15 T, which supports an extra opposite-sign carrier. The defining criterion (ρxx = 0 and plateaus) is the onset of resolved quantum Hall states, which also depends on disorder broadening. The second argument, a departure from a linear fan diagram near 15 T, fails (B-06). The low-field excess is also not reproduced in the deposited 27.3° pair (29Nov05, 29Nov03): antisymmetrized, the 1–5 T slope is about 110 Ω/T per perpendicular field (12 nA from the file list; contacts not documented).

**Literature.** Cited: [20], [21]; see reference files.

**Alternatives.** Onset of resolved integer quantum Hall states in a 2D electron gas with a parallel hole channel that freezes out gradually; no temperature or gate dependence separates this from a band-edge crossing.

**Standard practice.** A two-band fit versus field, or activation gaps, would locate the hole depopulation (P-4). (Items: P-4, P-6.)

**Strongest reading.** A parallel hole population that matters at low field no longer does above roughly 15 T.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b,d; C-017
- **Would settle it:** Two-band or mobility-spectrum analysis and temperature dependence through 10–20 T.
- **Summary:** A second carrier contributes at low field and not above about 15 T; a band-edge transition at a definite field is not demonstrated.

### B-06: Fan-diagram deviation marks the transition

**Claim (verbatim).** "The deviation from linearity is at the semimetal-to-semiconductor transition, 1/B ~ 0.067 T -1" (Fig. 2 caption, p. 23)

**Internal evidence.** Fig. 2d plots the 10.3 T and 8.3 T minima as ν = 7 and 8. With F = 82.4 T, F/B = 8.0 and 9.9: they are ν = 8 and 10, the odd minima being unresolved. Fit of 1/B (read ±0.001 T^-1) with the paper indices: slope 59 ± 5 T, intercept 1.2 ± 0.35, large residuals. With indices 3,4,5,6,8,10: slope 83 ± 2 T, intercept −0.08 ± 0.13, a straight line through the origin.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Unresolved spin splitting at low field, the ordinary behaviour of SdH oscillations, explains the missing odd indices.

**Standard practice.** Index by F/B with spin-resolution loss taken into account (P-10). (Items: P-5, P-10.)

**Strongest reading.** The 100 BL oscillations keep one frequency down to about 8 T.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a,d; C-017
- **Would settle it:** Refit Fig. 2d with indices 8 and 10.
- **Summary:** The points off the line are minima at 8 and 10 times filling that were indexed 7 and 8; with even indices the 100 BL data are linear.

### B-07: Peaks between plateaus

**Claim (verbatim).** "The peaks in ρxy between quantized plateaus at half integer filling factors are due to mixing of ρxy signals through parallel conducting states in the bulk." (Sec. III A, p. 8)

**Internal evidence.** The peaks sit exactly at the ρxx peaks and vanish where ρxx = 0, as admixture of the longitudinal voltage would.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Contact geometry misalignment with no bulk channel; the paper itself invokes geometry for the 4 BL device.

**Standard practice.** Checklist items P-4, P-11. (Items: P-4, P-11.)

**Strongest reading.** Single-polarity ρxy contains a ρxx admixture.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,b
- **Would settle it:** Antisymmetrize ±B.
- **Summary:** Admixture of ρxx is evident; that it runs through parallel bulk states is not shown.

### B-08: Plateau at ν = 6 on rotation

**Claim (verbatim).** "In-situ rotation of the 100 BL device shows a clear quantum Hall plateau developing at ν = 6, with the plateau at ν = 7 in the semimetallic regime absent." (Sec. III B, p. 10)

**Internal evidence.** Fig. 4 shows only ρxx, but the deposit holds the Hall channel. In the rotated sweeps at 27.3–33.4° (12 nA, from the file list) ρxy has a step near B_perp = 12–13 T at 0.81–0.84 of the ν = 5 plateau of the same sweep (5/6 = 0.83). The ρxx dip there falls from 124 Ω at 0° (10 nA) to about 50 Ω at 27.3° and 18 Ω at 33.4°. No step for ν = 7 appears.

**Literature.** No outside source is needed for this verdict.

**Alternatives.** Single-polarity ρxy can contain a ρxx admixture; it is small where ρxx is small, and the step repeats across several sweeps.

**Standard practice.** Show ρxy against angle in the paper. (Items: P-5.)

**Strongest reading.** A ν = 6 plateau develops on rotation, as the paper says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-017
- **Summary:** The deposited rotated sweeps show a ρxy step near ν = 6, at 0.81–0.84 of the ν = 5 value, that Fig. 4 does not display.

## Group B summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05
- Registry changes made in this phase: none
