# Phase 3: Group C, Hall response and carriers

### C-01: Nonlinear Hall signal of A2

**Check.** Fig. 3a shows A2 curving from +0.7 µΩ cm near 0.5 T to -6.8 µΩ cm at 5 T, which one carrier type cannot give. Wu et al. also fit two carriers in PrAlSi [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Curvature and sign change are plain in Fig. 3a.

### C-02: Slope signs at 2 K

**Check.** Digitized 2-5 T slopes are about +0.41 (A1), -0.20 (A3) and -0.09 µΩ cm/T (A4), and Fig. 3c-f carry the signs up to 20 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Signs confirmed from Fig. 3a.

### C-03: A4 sign above TC

**Claim (verbatim).** "A3 retains a negative slope above TC, whereas A4 switches to a positive slope" (§3, p. 10)

**Internal evidence.** Fig. 3f shows A4 as electron-type (ne) at 16, 18 and 20 K, all above its TC of 15.6 K. No figure shows a positive slope at higher temperature; the Supplemental 'Hall analysis' was not supplied. The following inference that A4 approaches compensation rests on this. The legend of Fig. 3f also labels the mobility µh beside ne.

**Literature.** No source is cited.

**Alternatives.** A sign change above 20 K, not plotted.

**Standard practice.** Show the Hall data above 20 K (P-9).

**Strongest reading.** A4 is electron-type up to at least 20 K.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f, p. 29
- **Would settle it:** A4 ρyx(H) above 20 K.
- **Summary:** The data that would show the sign change are not in the paper.

### C-04: A2 two-band parameters

**Claim (verbatim).** "Fitting yields ne ~ 3.3×1020 cm-3, nh ~0.9×1019 cm-3, μe ~ 742 cm2 V-1 s-1, and a remarkably high hole mobility μh ~ 4538 cm2 V-1 s-1 at 2 K" (§3, p. 11, Eqs. 1-3)

**Internal evidence.** With these values the model gives ρ(0) = 21.9 µΩ cm and ρyx OHE(5 T) ≈ -7.6 µΩ cm, matching Fig. 2c and Fig. 3a. The same two-band model gives ρxx(5 T) = [σ0 + e(ne µh + nh µe)µe µh B²] / [σ0² + e²(ne - nh)² µe² µh² B²] ≈ 25.9 µΩ cm, an MR of about 18 %. The measured MR is about 110 % (Fig. 2d). The fit curve, its uncertainties and the way ρAHE was separated are not shown.

**Literature.** Wu et al. fit Hall and magnetoresistivity together for PrAlSi and obtained a nearly compensated ne ≈ 5×10^19, nh ≈ 4×10^19 cm^-3 [C-006]; Lyu et al. found hole carriers in the majority [C-005]. Neither matches A2's ne/nh ≈ 37, which may reflect sample differences.

**Alternatives.** A third carrier band, field-dependent mobility or an extrinsic linear MR; any of these changes the fitted densities and mobilities.

**Standard practice.** Simultaneous fit of σxx and σxy with residuals and parameter errors (P-14).

**Strongest reading.** One two-carrier parameter set reproduces ρyx(H) and ρ(0) of A2 but not its MR.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Fig. 3a,d; C-006
- **Would settle it:** A joint σxx(B), σxy(B) fit of A2.
- **Summary:** Parameters fit ρyx but predict one sixth of the measured MR.

### C-05: A2 high mobility, multi-carrier

**Claim (verbatim).** "The intermediate composition PrAl0.90Si0.94 (Al/Si ~0.96) exhibits high carrier mobility, multi-carrier transport" (Abstract)

**Internal evidence.** Three independent features of A2 agree: lowest ρ0, MR of about 110 % (µB of order 1 at 5 T, so µ of order 10³ cm²/Vs), and a strongly nonlinear Hall curve. The exact mobilities are model dependent (C-04), but 'high' relative to A1, A3 and A4 does not depend on them.

**Literature.** Large MR and multi-carrier Hall response are reported for PrAlSi by Lyu et al. and Wu et al. [C-005, C-006].

**Alternatives.** Linear MR from inhomogeneity can mimic high mobility; the nonlinear Hall signal and low ρ0 argue for real multi-band transport.

**Standard practice.** Quantum oscillations on A2 would give an independent mobility (optional).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** MR, ρ0 and Hall curvature agree.

### C-06: Single-carrier n and µ

**Claim (verbatim).** "ne ~ 3.2×1021 cm-3, μe ~ 25 cm2 V-1 s-1 for electron-dominated A3, and ne ~ 4.6×1021 cm-3, μe ~ 7.7 cm2 V-1 s-1 for electron-dominated A4" (§3, p. 11, Fig. 3e,f)

**Internal evidence.** Recomputed from Fig. 3a with n = 1/(e|R0|): A1 slope +0.41 µΩ cm/T gives 1.5×10^21 cm^-3 (matches); A3 slope -0.20 gives 3.2×10^21 (matches). A4 slope, digitized at 2, 3, 4 and 5 T (4.71, 4.63, 4.53, 4.44 µΩ cm), is -0.092 ± 0.01, giving n ≈ 6.8×10^21 cm^-3 and µ = 1/(neρ) ≈ 5.3 cm²/Vs with ρ = 175 µΩ cm. The quoted 4.6×10^21 would need a slope of -0.136, a drop of 0.6 µΩ cm from 0.5 to 5 T against about 0.45 seen. A small slope on a 4.9 µΩ cm anomalous step is also sensitive to any field dependence of the AHE.

**Literature.** No outside source is needed.

**Alternatives.** A different fit window or data set for the A4 slope.

**Standard practice.** Quoted fit ranges and errors (P-2).

**Strongest reading.** A3 and A4 have electron densities of order 10^21 cm^-3 and mobilities below 30 cm²/Vs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3f, p. 29; §3, p. 11
- **Would settle it:** The A4 ρyx(H) data and fit window.
- **Summary:** A1 and A3 recompute; the A4 density differs by about 1.5 from its own Hall curve.

### C-07: Carrier type changes with composition

**Claim (verbatim).** "Deviating from the intermediate composition suppresses mobility and reverses carrier type from hole-like to electron-like" (Abstract)

**Internal evidence.** Across the series the dominant Hall sign is positive in A1 and negative in A2 (high field), A3 and A4, and mobility is lower in A1, A3 and A4 than in A2. The sentence compresses this: the reversal is between the two ends, not on leaving A2 in either direction, and A2 is itself electron-dominated (ne/nh ≈ 37).

**Literature.** Yang et al. report Si-driven Fermi-surface change in PrAlGe1-xSix [C-003].

**Alternatives.** Crystal-to-crystal variation within a batch could produce some of the differences; one crystal per composition is shown (P-11).

**Standard practice.** Repeat crystals (optional for the sign, needed for the magnitudes).

**Strongest reading.** The four crystals show a hole-to-electron change of Hall sign from A1 to A3/A4, with A2 the most mobile.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hall slopes show the sign change for these four crystals.

### C-08: Shift out of the ARPES multi-pocket region

**Claim (verbatim).** "Al/Si-ratio tuning shifts the Fermi level away from the multi-pocket crossing region observed in ARPES" (§3, p. 10)

**Internal evidence.** The evidence is that A1, A3 and A4 show linear high-field Hall curves. A linear ρyx up to 5 T also results from several bands with µB much less than 1, which holds here (µB < 0.07), so it does not show that only one band is present. No spectroscopy was done on these crystals, as p. 16 acknowledges by proposing it. The text cites [37], the Supplemental Material, for ARPES.

**Literature.** Lou et al. measured ARPES on one PrAlSi composition and report several pockets [C-007]; they do not address composition. Wang et al. report a band shift of about 25 meV across TC [C-011]; that does not measure a composition-driven shift.

**Alternatives.** Low mobility linearizes a multi-band Hall response.

**Standard practice.** ARPES or quantum oscillations across the series.

**Strongest reading.** A1, A3 and A4 have Hall curves that one effective carrier describes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 10, 16; C-007; C-011
- **Would settle it:** ARPES on A1-A4.
- **Summary:** A linear low-mobility Hall curve does not show a single band or locate the Fermi level.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
