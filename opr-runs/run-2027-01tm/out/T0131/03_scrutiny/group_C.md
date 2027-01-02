# Phase 3: Group C: Temperature, thickness and surface condition

### C-01: Room-temperature signal

**Claim (verbatim).** "These surface-switchable R2 signals persist up to room temperature" (Introduction, p. 2)

**Internal evidence.** Fig. 2d inset: about ±1 mΩ at 300 K, opposite slopes, visibly odd in B over ±7 T; one device, current not stated.

**Literature.** Not a literature claim.

**Alternatives.** Whether the signal is intrinsic is judged under B-03 and E-01.

**Standard practice.** A second device and a current-scaling check at 300 K (P-12).

**Strongest reading.** A side-dependent, field-odd 2ω signal is present at 300 K in D6.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The Fig. 2d inset shows opposite-slope R2ω(B) at 300 K for D6.

### C-02: Topologically protected response

**Claim (verbatim).** "By revealing a surface-switchable, room-temperature nonlinear response that is topologically protected, this work introduces a new functionality in Weyl semimetals." (Abstract, p. 1)

**Internal evidence.** Persistence to 300 K and in milled devices is the evidence. γ′ falls by about two orders of magnitude from 2 to 300 K (Fig. 2d), so the signal is not temperature-insensitive. No disorder series isolates protection.

**Literature.** Backscattering suppression in ref. 36 is a topological-insulator surface; the paper itself notes Weyl surface states can scatter into the bulk (p. 6).

**Alternatives.** Thermal and interface mechanisms also survive disorder and room temperature.

**Standard practice.** A controlled disorder or surface-treatment series (P-7).

**Strongest reading.** A surface-dependent nonlinear response exists from 5 to 300 K in FIB devices; protection by topology is a hypothesis.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d, Fig. 3, p. 6
- **Would settle it:** Vary the sidewall damage (milling energy) and compare R2ω.
- **Summary:** A side-dependent response at room temperature is shown; topological protection is not tested and the thickness data invoked for it scatter fivefold.

### C-03: Rs2ω thickness independent

**Claim (verbatim).** "the corresponding nonlinear second-harmonic sheet resistance Rs2 remained nearly constant across all the measured thickness down to 0.45 m" (p. 5)

**Internal evidence.** Read from Fig. 3 (±0.3 Ω µm² A⁻¹ T⁻¹): below 1 µm, 1.5, 3.2, 4.4, 1.6, 2.1, 2.5, 3.1 (mean 2.6); above 4 µm, 8.0, 7.6, 6.0, 4.0, 5.2, 8.1, 5.5, 6.1 (mean 6.3). The band drawn spans a factor of 5.3.

**Literature.** Not a literature claim.

**Alternatives.** Device-to-device scatter plus a downward trend toward thin samples.

**Standard practice.** Uncertainties per point and a fit of the trend (P-11).

**Strongest reading.** Rs2ω/JB is of order 1–10 in all devices and does not grow in proportion to thickness; it is not constant.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Error bars and repeated devices at fixed thickness.
- **Summary:** Fig. 3 shows values from 1.5 to 8, with thin devices averaging about 2.6 and devices above 4 µm about 6.3.

### C-04: 2D coefficient sample independent

**Claim (verbatim).** "which becomes consistent and sample-independent only when normalized using a two-dimensional, rather than three-dimensional, model (Extended Data Fig.6)." (p. 5)

**Internal evidence.** ED Fig. 6b: 7–250 (10⁻⁶ m A⁻¹ T⁻¹) overall, 40–250 above 1 µm. By definition the 3D coefficient equals the 2D one times thickness (up to a constant), so the contrast between panels is the thickness factor itself. Recomputing 2R_s/(ρJB) from Fig. 3 gives about twice the plotted values (for 7.3 µm: 2×7.6e-12/3.1e-8 = 4.9e-4 against 2.5e-4 plotted; for 0.45 µm: 2×1.5e-12/2.2e-7 = 1.4e-5 against 7e-6), so ED Fig. 6b appears to omit the caption's factor 2. ED Fig. 6a also has a point near 5.8 µm where no device of that thickness is listed (6b has 4.7 µm), with values (about 1,800) that the 4.7 µm device does not give. At 1.8 µm, 6a shows about 60 where 6b and the thickness imply about 190, or 380 with the factor 2.

**Literature.** Not a literature claim.

**Alternatives.** A surface-plus-bulk or thickness-dependent mechanism.

**Standard practice.** Same devices and formula in both panels (P-3).

**Strongest reading.** The 2D normalization varies less with thickness than the 3D one above 1 µm, but is not sample independent.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: ED Fig. 6; Fig. 3
- **Would settle it:** Replot ED Fig. 6 with consistent data, formula and uncertainties.
- **Summary:** The 2D coefficient in ED Fig. 6b runs from about 7 to 250, a factor of about 35, and about 6 even above 1 µm.

### C-05: Thin-device drop is an artefact of damage

**Claim (verbatim).** "gradually decreases with thickness for devices thinner than 1 μm due to an overestimation of 1 caused by FIB-induced surface damage." (Methods, p. 15)

**Internal evidence.** ρ rises by a factor of 3–6 below 1 µm, but γ′2D falls by more than that between the thickest and thinnest devices (up to ≈ 35), and Rs2ω/JB, which does not divide by ρ, is also lower in thin devices.

**Literature.** Damage depth of about 20 nm [C-008] is small against 0.45 µm; how it would triple ρ is not shown.

**Alternatives.** A genuine thickness dependence of the 2ω response.

**Standard practice.** A parallel-channel model (P-15).

**Strongest reading.** Thin devices have higher ρ; why γ′2D drops is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; ED Fig. 6; C-008
- **Would settle it:** Model or measure the damaged-layer conduction.
- **Summary:** Rs2ω itself is lower in thin devices on average, and no correction or damage model shows the drop comes from ρ alone.

### C-06: TEM confirms amorphous layer

**Claim (verbatim).** "The existence of FIB-induced amorphous layer is directly confirmed by transmission electron microscopy on FIB devices fabricated under the same processing conditions46." (Methods, p. 14)

**Internal evidence.** No TEM of TaAs is shown.

**Literature.** Ref. 46 reports STEM of an amorphous NbGe shell on FIB-cut NbGe2 [C-009]. Bachmann et al. show an amorphous layer on ion-sputtered NbAs/TaAs [C-008].

**Alternatives.** None needed.

**Standard practice.** Characterize the material studied (P-15).

**Strongest reading.** FIB damage layers are expected; ref. 46 shows one in a different compound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-009; C-008
- **Would settle it:** TEM of a TaAs sidewall.
- **Summary:** Ref. 46 images a 10–15 nm amorphous layer on NbGe2 devices, not on TaAs.

### C-07: Sign independent of Hall sign

**Check.** ED Fig. 4b (D1, top) shows this directly. What it implies is judged under B-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ED Fig. 4b shows R2ω/B positive at all temperatures while R_H changes sign.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
