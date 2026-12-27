# Group A: Tip, junction and Josephson origin of the zero-bias feature

### A-01: Cited study [42] reports near-disappearance of the supermodu

**Check.** Ref. [42] (abstract read, C-005) states that the superstructure 'can be effectively suppressed by Pb substitution and it nearly disappears with a Pb substitution of x=0.8', which matches the nominal Bi1.2Pb0.8 composition. The paper itself shows no supermodulation analysis, and Fig. 1(b) has a slow undulating background, but the claim is a citation and the cited work supports it. Only the abstract of [42] was read.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Tip gap of about 1.4 meV is visible in Fig. 1(c)

**Check.** The Pb-film spectra are not shown, so the verification is asserted. The tip gap is marked at about 1.4 meV in Fig. 1(c), and the sample spectra there show gap-edge structure at about +-1.5 mV with a fully gapped low-bias region, which is what a Pb tip on a nodal d-wave sample is expected to give. Number of tips and tip history are not stated (P-19).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: 30 mV over 150 and 10 nA gives 0.20 and 3.00 MOhm

**Check.** Recomputed: 30 mV / 150 nA = 0.20 MOhm; 30 mV / 10 nA = 3.00 MOhm. The colour bar range of 0.33 to 5.0 uS equals 1/3.00 MOhm and 1/0.20 MOhm. Consistent.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Fig. 1(c) inset shows the zero-bias peak growing with 1/R_J 

**Check.** Fig. 1(c) inset shows the zero-bias peak height rising from near zero to about 35-40 nS over the series, riding on a gapped low-bias background. This is an observation at one position; its Josephson origin is judged in A-08.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: Fig. 1(d) is labelled in uS but its values match the nS peak

**Claim (verbatim).** "Zero-bias conductance extracted from (c) and plotted against the inverse square of the junction resistance" (Fig. 1(d) caption)

**Internal evidence.** The Fig. 1(d) vertical axis is labelled g0 (uS) and runs to about 38 with 1/R_J^2 up to 25 uS^2. The inset of Fig. 1(c), the source of g0, has a vertical axis in nS and a peak of about 35-40 nS at the largest 1/R_J = 5 uS. The total spectrum near +-2 mV is only about 1 uS. A zero-bias conductance of 38 uS would exceed the normal conductance 1/R_J = 5 uS by a factor of about 8, which a Josephson contribution in this regime cannot do. The two panels agree in numerical value (about 38) only if the Fig. 1(d) axis is in nS. Also, the Fig. 2(b) map maximum of 12.5 nS at 85 nA (1/R_J^2 about 8 uS^2) fits the nS reading of Fig. 1(d) (about 14 on the axis at that abscissa).

**Literature.** None needed.

**Alternatives.** A pure labelling error is the ordinary explanation; nothing in the paper says otherwise.

**Standard practice.** Consistent units between panels (P-15). The error does not change the scaling shown (the shape is unit-independent), so it is a labelling fault.

**Strongest reading.** The plotted values are in nS; the axis label 'uS' is wrong by a factor of 1000.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1(c) inset axis (nS) versus Fig. 1(d) axis (uS)
- **Would settle it:** Correct the axis unit of Fig. 1(d).

### A-06: Plot-read points follow g0 proportional to G^1.8-2 at one po

**Claim (verbatim).** "the measured zero-bias conductance exhibits an approximately linear dependence on the inverse square of the junction resistance" (p.3, Results 1; Fig. 1(d); Abstract)

**Internal evidence.** Fig. 1(d) has 14 points between 1/R_J^2 of about 0.1 and 25 uS^2 and a line forced through the origin, whose slope I estimate at about 1.5 (axis units per uS^2) from the plotted points. I read the points off the figure (no data are available) and fitted log g0 against log(1/R_J^2): slope 0.92, i.e. g0 proportional to G_N^1.8, against the expected 2. Residuals about the through-origin line are up to about 2.7 axis units at mid-range (about 15-20 percent of the value there) and change sign systematically (above the line at mid-range, on or below at the high end). There are no error bars, no fitted exponent with uncertainty, and no statement of which atomic site this single series was taken at. The fit constrained through the origin is a choice, though the data are close to zero at the origin anyway.

**Literature.** [31] (C-002, full text) shows the same kind of linear relation between a fitted Ic,0-related quantity and G_N for a Pb tip on Pb, over 50-300 kOhm; this paper extends to 0.2-3 MOhm with a cuprate sample.

**Alternatives.** Quasiparticle leakage at zero bias would scale as G_N, not G_N^2 (exponent 1 against the roughly 1.8-2 seen over a 15-fold range of G_N), so it does not mimic this result. Slow change of the electromagnetic environment or heating with current is not excluded, but would need to conspire to produce a near-quadratic law.

**Standard practice.** Report the exponent with its uncertainty, show data from more than one position and tip, and give the g0 definition and baseline (P-3, P-20, P-22). Not done; these are notes, since the scaling is plain.

**Strongest reading.** At one unspecified position, g0 follows roughly G_N^1.8-2 over G_N = 0.33-5 uS with scatter of order 10-20 percent about the through-origin line.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d); C-002

### A-07: [31] gives the phase-diffusive form with zero-bias slope pro

**Check.** [31] (full text, C-002) gives the Ivanchenko-Zil'berman form I(V) = (Ic,0^2 Zenv/2) V/(V^2+Vp^2) with Vp = (2e/hbar) Zenv kB Tn, whose zero-bias slope is proportional to Ic,0^2, and shows Ic,0 proportional to G_N from a linear fit. The paper's condition 'for a fixed electromagnetic environment' is needed because Zenv and the noise temperature enter. [31] found Tn about 5.8 K against 2.1 K physical temperature and Zenv about 1.5 kOhm; this paper gives neither for its set-up. [43] (the 1969 original) could not be opened.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-08: G^1.8-2 scaling at one position fits phase-diffusive Josephs

**Claim (verbatim).** "This behavior is consistent with phase-diffusive Josephson tunneling and provides further support for the Cooper-pair tunneling origin of the zero-bias enhancement." (p.3, Results 1; Abstract)

**Internal evidence.** The zero-bias peak is narrow (inset of Fig. 1c, width of order 0.3 mV, in a spectrum with a clean low-bias gap), grows with junction conductance and follows roughly G_N^1.8-2 (A-06). Coupling energy EJ is estimated below the thermal energy: with an illustrative Ic R_N of order 1 mV or less, Ic at 0.2 MOhm is at most about 5 nA, giving EJ/kB of order 0.1 K against T = 1.6 K, which fits the phase-diffusive regime; the paper does not make this estimate. The paper shows no I-V line shape, no fit for Vp or noise temperature, no temperature or field dependence of the peak, and no measurement with a non-superconducting tip.

**Literature.** [31] (C-002) establishes the phase-diffusive Josephson response with a superconducting STM tip and gives the same scaling. [38] (C-001) states that planar s-to-d Josephson signals in cuprates have been reported and attributed to surface imperfections, so a finite Ic is not forbidden.

**Alternatives.** Quasiparticle thermal or inelastic conductance (scales with G_N, not G_N^2); a tip DOS feature at low bias (the Pb gap is fully formed in the Pb-tip spectra); heating. The G_N^2 scaling argues against the first; nothing in the paper tests the others directly.

**Standard practice.** For a zero-bias feature assigned to the Josephson effect, a careful demonstration normally shows the scaling (done), states the environment (not done), and often quenches the tip or checks the temperature dependence (not done). The latter two are good practice but the scaling carries this claim as worded (P-23). The scaling is shown at one position only; for the maps the Josephson origin at the Cu sites and diagonals is assumed (see B-08).

**Strongest reading.** At the one position measured, the zero-bias peak behaves as phase-diffusive Josephson tunneling is expected to, and not as simple quasiparticle conduction.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(c,d); C-002

## Group A summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-06, A-08 (used by B-08, C-05)
- Registry changes made in this phase: none
