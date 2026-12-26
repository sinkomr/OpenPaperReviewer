# Group B scrutiny

### B-01: Suppression by locking to a pump

**Claim (verbatim).** "we demonstrate the suppression of resonance-frequency fluctuations by locking a noisy nonlinear superconducting microwave cavity to a strong pump tone." (Abstract)

**Internal evidence.** Fig. 2a shows the jittering low-power resonance giving way to a smooth branch; Fig. 3b,c show a steady mode. From the vector points of Fig. 3 the standard deviation falls from 23.17 to 0.297 MHz.

**Literature.** Consistent with the mode structure of a driven Kerr cavity [C-001].

**Alternatives.** A change in conditions between the two records could affect the baseline (Fig. 3a mean 6.725 GHz against a stated 6.76 GHz), but the smooth branch in Fig. 2a appears within one sweep.

**Standard practice.** No pump-on unlocked control (P-7); not needed for the qualitative claim.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a-c; Fig. 3a-c
- **Summary:** The pumped mode is visibly and quantitatively far steadier than the bare resonance.

### B-02: Bifurcation above -20 dBm

**Check.** Fig. 2a shows the lower branch well developed above about -20 dBm, with switching columns just below; Fig. 11's curve follows it [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 11
- **Summary:** The branch is visible and follows Eq. 9; its onset is gradual from about -26 to -20 dBm.

### B-03: Linewidth of the locked resonance

**Claim (verbatim).** "A Lorentzian fit (black dashed line) to the locked dressed cavity resonance provides a linewidth of κs /2π = 7.6 MHz, unperturbed by the bare cavity fluctuations." (Fig. 2c caption; Sec. III; Sec. V)

**Internal evidence.** SM Sec. VIII fits the 500 fast traces to get the cavity's unperturbed linewidth, kappa_tot/2pi of about 15 MHz. Fig. 2c gives 7.6 MHz. The factor of two is not discussed. The simulation of Fig. 12 uses 7.6 MHz (this review reproduces Fig. 12e with that value).

**Literature.** In the linearized theory the signal and idler modes have the cavity linewidth when the root of Eq. 9 is real [C-001], so the two numbers should agree.

**Alternatives.** (a) The 15 MHz traces are motion-broadened, so 7.6 MHz is the true value; (b) the peak with gain and interference is narrower or asymmetric and a magnitude Lorentzian does not measure kappa (the Fig. 3b raster has a sharp upper edge); (c) power-dependent loss saturation. The paper excludes none.

**Standard practice.** No error bar and no complex-response fit with gain (P-23, P-18).

**Strongest reading.** The locked peak has a fitted width of 7.6 MHz. That this is the unperturbed cavity linewidth is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; SM Sec. VIII; C-001
- **Would settle it:** Fit the complex two-mode response at the locked point and compare with a low-noise measurement of the bare linewidth.
- **Summary:** The fit gives 7.6 MHz for the locked peak, but the paper itself reports about 15 MHz as the unperturbed bare linewidth.

### B-04: Output gain of about 1 dB

**Check.** Fig. 2c peaks near 1.65 dB on a baseline of 1.1-1.2 dB, and the map reaches about 1.9 dB against an off-resonance level of about 1.0-1.2 dB, so 0.5 to 0.9 dB is read off. The normalization of |Delta S21| is not defined; the text also says 'Reflection' for a transmission measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 2a,c
- **Would settle it:** Define the normalization and reference level.
- **Summary:** The plotted normalization does not show where 0 dB of gain lies; the trace shown rises about 0.5 dB above its baseline.

### B-05: Attribution to Kerr feedback

**Claim (verbatim).** "The suppression of resonance-frequency fluctuations is attributed to the intrinsic negative feedback provided by the cavity Kerr nonlinearity Kc ." (Fig. 2 caption; Abstract)

**Internal evidence.** The branch frequencies vs pump power follow Eq. 9 (Fig. 11). Quasi-statically, the model gives |d omega_s / d omega_c| well below 1 at the locked points (about 0.1 at the measured frequencies, this review's calculation; see D-01).

**Literature.** Standard driven-Kerr-cavity theory [C-001].

**Alternatives.** A strong pump could also change the qubit state and so the flux-dependent noise coupling, or the noise level could differ between records. No pump-on, feedback-off control excludes this (P-7, P-8). The model's about 10-fold suppression against the measured 30-100 leaves room for it.

**Standard practice.** One device, one operating point.

**Strongest reading.** Kerr feedback is an established mechanism that must act here; it is not shown to account for the whole measured reduction, which is judged under D-01.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III; Fig. 11; C-001
- **Summary:** The mode frequencies follow the Kerr model and the model predicts suppression of the observed sign, though not of the observed size at the measured point.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
