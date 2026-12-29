# Group B: Relaxation and resonator loss

### B-01: low-power T1

**Check.** 42 µs (Al) and 48 µs (Nb) at 0.1 nW, within the no-light range of Table I. Fig. 2a has no zero-power point, so 'no excess' rests on Table I.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the stated dark values.

### B-02: Al relaxation rise

**Check.** 1/T1 rises from 0.024 to 0.68 µs⁻¹ between 0.1 and 10 nW, and the Al resonator loses Q over the same range. Pulsed data (Fig. 9a) agree in trend.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Large monotonic effect.

### B-03: Al reference against Ref. [30]

**Claim (verbatim).** "closely matching the behavior reported in Ref. [30]." (p.3)

**Internal evidence.** No numbers or overlay are given. The Al device's own data: δf = −82 kHz with T1 = 14.5 µs at 1 nW (from 42 µs); δf = −227 kHz with 5.4 µs at 3.2 nW; −625 kHz with 1.5 µs at 10 nW.

**Literature.** Ref. [30] used 1200 nm light and normalized power, so absolute powers cannot be compared [C-001]. Its strongly gap-engineered qubits can be compared through their own frequency shift: read from its Fig. 4b,c, T1 (about 60–100 µs for most) is unchanged at shifts near −100 to −200 kHz and is still of order 7 µs near −600 kHz. The paper's Al qubit has lost a factor 3 in T1 at −82 kHz and a factor 28 at −625 kHz. Ref. [30]'s qubits sit at 6.3–6.6 GHz, so a given shift in kHz is a fractional shift about 20 % smaller there, which does not close a gap of this size.

**Alternatives.** Smaller δ∆ (A-07), different film and geometry, or incomplete gap engineering could each make this device degrade earlier. Nothing in the paper tests which.

**Standard practice.** A benchmark device is compared through an internal quasiparticle probe (P-10).

**Strongest reading.** The Al qubit shows the same qualitative features (a relaxation onset and negative shifts), not the same robustness.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 2a, 2d
- **Would settle it:** Plot T1 against δf/f for the Al device beside Ref. [30] data, or measure a 15 nm / 100 nm device in the same box.
- **Summary:** At equal frequency shift the Al device loses far more T1 than the cited strongly gap-engineered qubits.

### B-04: Nb relaxation below 10 nW

**Claim (verbatim).** "the Nb transmon shows no measurable increase in Γ for Po ≤ 10 nW." (p.3)

**Internal evidence.** Fig. 2a (marker positions taken from the PDF) gives T1 = 47.7, 41.1, 40.0, 36.1, 35.3 µs at 0.1, 0.32, 1, 3.2, 10 nW, falling at every step. The three-series spread at 10 nW (33.6–37.1 µs) does not overlap that at 0.1 nW (41.2–52.8) or 0.32 nW (38.4–45.1). Γ rises from 0.021 to 0.028 µs⁻¹: +35 %, ΔΓ ≈ 0.007 µs⁻¹.

**Literature.** None needed.

**Alternatives.** Day-to-day TLS drift is what the three-series bars sample; heating or drift with measurement order is not addressed.

**Standard practice.** A statement of no change is normally given as an upper limit (P-2).

**Strongest reading.** The excess relaxation up to 10 nW is small: about 1 % of the Al device's ΔΓ at the same power (0.65 µs⁻¹).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Report Γ(Po) − Γ(0) with a measured zero-power point and uncertainties.
- **Summary:** Fig. 2a itself shows a resolved 35 % rise in relaxation rate up to 10 nW.

### B-05: Nb high-power collapse

**Check.** 11 µs at 32 nW and 0.9 µs at 100 nW. The disappearance above 100 nW is reported without a trace.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Sharp rise is plotted.

### B-06: tenfold higher optical power

**Claim (verbatim).** "we demonstrate that the niobium device withstands more than an order of magnitude higher near-infrared optical power before excess relaxation appears." (Abstract)

**Internal evidence.** Fig. 2a. At equal excess rate, Al reaches ΔΓ ≈ 0.007 µs⁻¹ near 0.3 nW and Nb near 3–10 nW (10–30×); ΔΓ ≈ 0.07 µs⁻¹ near 1.4 and 32 nW (about 20×). At ΔΓ ≈ 0.65 µs⁻¹ the ratio falls to about 8×. The onset is not defined in the paper, and B-04 shows Nb is not flat below 10 nW.

**Literature.** Not needed for a comparison of the two devices.

**Alternatives.** Different light delivery to two separate boxes (calibration to each fibre tip is not described per box); the 1 GHz frequency difference (B-07). The resonators on Al and Nb chips show the same ordering (B-08, B-10), which argues against delivery alone. App. I shows packaging can move thresholds by 100×, so identity of the two boxes matters.

**Standard practice.** One device per design, no swap of boxes or fibres (P-8). These limit generality, not the measured contrast.

**Strongest reading.** For these two devices in these mountings, the power needed for a given small excess rate is about 10–30× higher for the Nb chip. This matches the claim.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The two measured devices differ by roughly 10–30× in power at equal small excess rate.

### B-07: role of frequency difference

**Check.** Both qubits are at least 4.5 GHz below the estimated δ∆/h. Ref. [30] shows its strongly gap-engineered qubits, spread over 6.3–6.6 GHz, behaving alike [C-001]; that span is narrower than the 1 GHz here. With thermalized quasiparticles at 50–100 mK, 1 GHz changes exp(−(δ∆−hf)/kT) by 1.6–2.6×, well below 10–30×.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A 1 GHz margin change is unlikely to give a tenfold onset difference.

### B-08: Al resonator loss

**Check.** Q = 1.78, 1.56, 0.68, 0.18 ×10⁶ at 0.1–100 nW. Photon number and fit procedure are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Monotonic over four powers.

### B-09: Nb resonator power range

**Check.** Fig. 2b ends at 100 nW. Nothing in the paper shows the Nb resonator above that, a factor 100 short of the stated range.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Show the data to 10 µW or correct the unit.
- **Summary:** No data are shown above 100 nW.

### B-10: Nb resonator Q rise

**Check.** 3.40/2.82 = 1.21 relative to 0.1 nW; the zero-power value itself is not plotted and no error is given. The wording is tentative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plotted ratio agrees.

## Group B summary

- Verdicts: 7 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06, B-08
- Registry changes made in this phase: none
