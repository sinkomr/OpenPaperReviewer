# Scrutiny, group A: Samples, motion and measurement

### A-01: mobile, non-wetting droplets

**Check.** MSD against lag time has slope near 1 (Fig. S7), except the late times of run (0.082,127), which the caption attributes to drift. Wetting is judged from images only; no contact angle is given. SI S1 states that a few percent of droplets pin on PEG.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S7
- **Summary:** MSDs are linear in lag time for most runs; SI reports slight pinning on PEG.

### A-02: sedimentation times

**Check.** With drho = 5 kg/m^3, R = 2.1 um, eta = 0.85 mPa s: v = 2 drho g R^2/(9 eta) = 57 nm/s, so 30 um takes 8.8 min and 127 um takes 37 min. The density difference is taken from [46], whose full text was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3
- **Summary:** Recomputes to 9 and 37 min with the stated inputs.

### A-03: dense-phase volume conserved

**Check.** Fig. S1A shows phi_v falling steadily in several runs, by roughly 5 to 15% (run 0.082,127 from about 0.092 to 0.079). Computed from Fig. 2 as (4 pi/3) <R>^3 N/Lz, the fall from 60 min to the end is 0.0190 to 0.0138 (27%) for run 0.018,30 and 0.079 to 0.071 (10%) for run 0.082,127, and 2 to 27% over all ten runs (<R>^3 stands in for <R^3>). Volume is approximately, not exactly, conserved; this is one reason mu is not exactly 3 nu.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1A; Fig. 2
- **Would settle it:** A statement of the measured drift of phi_v and its cause (adsorption, bleaching, threshold).
- **Summary:** phi_v drifts down over a run: about 5 to 15% in Fig. S1A.

### A-04: no effect of surface treatment

**Check.** The vector slopes of the PEG runs are mu = 0.68 (run 0.012) and 0.57 (run 0.027), against 0.49 to 0.63 for the PAM runs, so one PEG run is the steepest of the ten and lies outside the PAM range. SI S1 says these two also used H-shaped instead of X-shaped nanostars, so surface and particle change together and only two PEG runs exist. With one run each, a difference or its absence cannot be assigned to the coating.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI S1; Fig. 2
- **Would settle it:** X-shaped nanostars on PEG and on PAM at matched concentration.
- **Summary:** The two PEG runs also use a different particle, and one has the steepest exponent of all runs.

### A-05: statistical uncertainty negligible

**Check.** With several hundred to thousands of droplets the standard error of <R> at one time is below 1%. Each condition is a single run, and vector slopes differ between runs (mu 0.49 to 0.68, nu 0.14 to 0.20), well beyond counting noise. No replicate or systematic (radius threshold) uncertainty is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Would settle it:** Repeat runs at one condition and a threshold-variation test.
- **Summary:** Counting noise is small; run-to-run spread of the exponents is not.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
