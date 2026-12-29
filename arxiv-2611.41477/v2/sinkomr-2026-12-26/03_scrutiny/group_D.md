# Group D

### D-01: magnetic feedback cooling shown

**Check.** Figs. 4 and 6 show the resonance broadening and losing area as G rises, with coil C driven from SQUID A; the zero-gain spectra (Fig. 3) are the high-pressure control. Cross-talk into the in-loop coil is measured small (A-02).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Broadening and area reduction with gain are directly visible.

### D-02: pressure step

**Check.** Table I: 1.2e-1 / 7e-4 = 171, about two orders of magnitude, matching the damping ratio 0.17/8.4e-4 = 202.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Sec. IV C
- **Would settle it:** Write two orders of magnitude.
- **Summary:** Table I gives a factor 171, not 1000.

### D-03: Q at low pressure

**Check.** 130.47/8.4e-4 = 1.55e5; from App. A, 5.20e-3 s^-1 gives Γ0/2π = 8.28e-4 Hz and Q = 1.58e5. Both round to 1.6e5. The fit in Fig. 10 covers only a 27% amplitude decay.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ringdown value and frequency reproduce it.

### D-04: ringdown uncertainty

**Check.** Sec. IV C quotes (8.4 ± 0.3)e-4 Hz, a 3.6% uncertainty; App. A says much lower than 1%. The central values also differ by 1.4% (8.28e-4 from 5.20e-3 s^-1). No effect on conclusions.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. IV C against App. A 1
- **Would settle it:** One consistent value and uncertainty.
- **Summary:** Main text gives 3.6%, appendix says much lower than 1%.

### D-05: in-loop squashing

**Check.** Fig. 6a at G = 200: the spectrum dips to about 5e-12 V^2/Hz against a floor near 1e-11, data and curve agree.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Dip below the floor is visible in the data.

### D-06: what dual detection establishes

**Claim (verbatim).** "A dual detection scheme is employed, enabling independent monitoring of the Brownian motion and revealing effects such as squashing and cross-talk." (Sec. VII)

**Internal evidence.** Detector B is outside the loop: its resonance peak falls by orders of magnitude with gain and shows no dip below its floor while A does (Figs. 4, 6), so it monitors the motion and shows that the dip in A is an in-loop effect; the asymmetry in B shows the cross-talk. That is what the sentence says. It does not say that B yields a temperature; none is extracted, and at G = 100 and 200 the B data depart from the fitted model. Those two points are judged under E-03 and D-07 and are not counted again here (B also picks up the feedback signal through coil C, so it is independent of the loop but not free of it, as Sec. III C states).

**Literature.** Cold-damping work reads the temperature from an out-of-loop detector [C-011].

**Alternatives.** The B excess could be extra motion, unmodelled electrical cross-talk, or a second noise path; the paper tests none.

**Standard practice.** Integrate the out-of-loop spectrum, after removing measured cross-talk, and compare with the in-loop inference (P-10).

**Strongest reading.** As written: a second channel outside the loop monitors the motion and shows squashing and cross-talk. It does not give an independent measure of the cooled temperature (note, P-10).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4, 6, Sec. VI A; C-011
- **Would settle it:** (to go further) T_eff from detector B alone at each gain.
- **Summary:** B, outside the loop, monitors the motion and shows squashing and cross-talk; it yields no temperature.

### D-07: the model accounts for all features of the spectra

**Claim (verbatim).** "The full theory allows us to reach a comprehensive understanding of all features of the spectra under feedback-cooling" (Sec. VI A)

**Internal evidence.** Detector A follows the curves at both pressures, within the scatter. Detector B at low pressure does not at high gain (Fig. 6b, 300 dpi crop): at G = 200, 126 Hz the data are about 6.7e-11 against a curve of about 3.3e-11 V^2/Hz (factor about 2, about 2.4 near 125 Hz), the data stay above the curve from 125 to 129 Hz and fall below it above 132 Hz; at G = 100 the peak is about 2.3e-10 against 1.7e-10. These departures are many error bars and systematic.

**Literature.** None needed.

**Alternatives.** An η fitted per data set cannot produce this shape, so the cross-talk transfer function (Eq. 8) may be incomplete (phase or delay, coil-to-coil path not sharing the SR560 response), the loop may have extra phase at high gain, or there is motion not in the model. The paper does not discuss the mismatch.

**Standard practice.** Residuals or a goodness-of-fit statistic for each data set (P-5, P-9).

**Strongest reading.** The model describes the in-loop spectra at both pressures and the out-of-loop spectra at high pressure and at low gain; not the out-of-loop spectra at G = 100-200 at low pressure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6b
- **Would settle it:** measured coil-C to SQUID-B transfer function in amplitude and phase, then a refit of B at G = 100 and 200 with no free cross-talk.
- **Summary:** Out-of-loop data at G = 100 and 200 depart systematically from the fits, by up to a factor of about 2.

### D-08: gain ratio between pressures confirms consistency

**Claim (verbatim).** "Within statistical uncertainty, this ratio coincides with the ratio between the damping coefficient at high pressure and that at low pressure. This confirms the internal consistency of the analysis" (Sec. IV C)

**Internal evidence.** Calculation from Figs. 5 and 7: slope ratios are A: 25.4/0.132 = 192; B: about 19/0.147 = 130 (reading uncertainty about ±15% for B). The damping ratio is 0.17/8.4e-4 = 202 (± about 7%). A agrees; B does not. Second, Eq. (5) with κ0 proportional to a_A (the loop takes V_A = a_A θ) predicts g_lo/g_hi = (Γ_hi/Γ_lo) × (a_A,lo/a_A,hi) × (coil-C coupling ratio). Under the paper's own rotation explanation (D-10) a_A,lo/a_A,hi = (3.03 × 4.2/8.0)^0.5 = 1.26, and coil C, parallel to coil B, scales as cos θ0 (ratio 0.96), so the prediction is 202 × 1.26 × 0.96 ≈ 244, not about 200. A slope ratio of 192 would instead fit a smaller change of a_A, with T near 10-13 K depending on how coil C changed. Point by point (A, Figs. 5, 7) the ratio runs from about 160 to 215, so this is an indication, not a measurement.

**Literature.** None needed.

**Alternatives.** The loop or actuator gain changed between the two runs; a_A changed and the coil-C coupling changed in the opposite sense; or the low-pressure g fits are biased. The paper does not mention the a_A factor.

**Standard practice.** Propagate the claimed calibration change into the predicted gain ratio and compare (P-12).

**Strongest reading.** For detector A the gain scales roughly as 1/Γ0; this is not a consistency check of the calibration used for T, and for B the ratio does not match.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 5, 7, 8, Eq. (5), App. B
- **Would settle it:** the fitted slopes with uncertainties at both pressures and the measured electronic loop gain in both runs.
- **Summary:** Detector B's gain ratio is about 130, not 200; A's agrees with damping but not with the claimed a_A change.

### D-09: frequency shift confirmed by calibration change

**Check.** f0 rises by 0.29 Hz (0.2%). A change of the calibration products shows that something differs between runs, but does not show that the trapping field changed or that it caused the shift; "confirmed" is stronger than the evidence. The paper calls the first statement only "possible".

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Repeat the pressure cycle and track f0 against c_A/c_B.
- **Summary:** A changed calibration product does not test the proposed cause.

### D-10: a 6 degree rotation of the equilibrium angle

**Claim (verbatim).** "from Fig. 8 we can infer that the ratio of the signals in the two channels is changed. We can estimate the angle … finding θ̃0 ≈ 26 deg, revealing a 6 deg shift." (Sec. IV C 1)

**Internal evidence.** c_A and c_B fix only a_A^2 T and a_B^2 T. Their ratio changed by 3.03/1.75 = 1.73, which is well shown (Fig. 8). The angle follows from that ratio: T and any coupling or gain factor common to both channels cancel (Eq. B3). It does assume that nothing other than θ0 changed the two channels unequally (a_A = a sin θ0, a_B = a cos θ0, as at high pressure, C-02). Calculation: arctan(0.371 × 1.316) = 26.0 deg; App. B prints 26.3 ± 1.4, within the error. The gain ratio of D-08 does not show the implied rise of a_A. The paper itself calls the coupling change "compatible with a change of the equilibrium orientation" and says the mechanism is not fully understood (Sec. VI A).

**Literature.** None needed.

**Alternatives.** A change of levitation height or lateral position, or a tilt of the magnet's axis out of plane, can change the two couplings unequally and also their overall size. A change of one SQUID chain's transfer factor would do the same but is less likely for fixed electronics. No measurement excludes the geometric ones.

**Standard practice.** Recalibrate at low pressure with a known drive (coil C injection or a coil of known coupling) (P-11).

**Strongest reading.** The ratio of the two channel responses changed by a factor of about 1.3 in amplitude, which corresponds to a 6 deg rotation if orientation is the only thing that changed; that it is a rotation is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8, App. B
- **Would settle it:** independent calibration of both channels at low pressure.
- **Summary:** The channel ratio changed; reading this as a 6 degree rotation assumes nothing else changed, which is untested.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-10
- Registry changes made in this phase: none
