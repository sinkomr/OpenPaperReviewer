# Phase 3: Group C, WS2 gate series

### C-01: X- at zero gate matches residual doping, WS2

**Check.** Fig. 3b shows the low-energy peak at 0 V, consistent with Fig. S1d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b; paper: Fig. S1d
- **Summary:** Optical and electrical data agree.

### C-02: Early negative then positive signal, 0 to 10 V

**Check.** Extracted traces of Fig. 3c: minima of about -0.24, -0.14 and -0.07 % at 0, 5 and 10 V, each followed by a positive signal. Fig. S3b agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c; paper: Fig. S3
- **Summary:** The sign change is in the data.

### C-03: Picosecond rise at 10 to 15 V

**Claim (verbatim).** "In the intermediate range from VG = 10 V to 15 V, the dominant PB displays a slow effective rise time of the order of picoseconds, which then transforms into an ultrafast rise time for VG ≥ 20 V" (Results, p. 13; Fig. 3c)

**Internal evidence.** Extracted traces of Fig. 3c (5-point smoothing): 90 % of the 1.5 ps maximum is reached at about 0.71 ps (10 V) and 0.60 ps (15 V), 50 % at 0.21 and 0.16 ps; at 20 V 90 % at 0.26 ps and at 25-30 V about 0.13 ps. At 10 and 15 V the signal is at 82-90 % of its end value by 0.5 ps and creeps up after that.

**Literature.** Not a citation claim.

**Alternatives.** The authors could reply that "order of picoseconds" is loose order-of-magnitude wording and that the signal still creeps up at 1.5 ps. But half of the maximum is reached by 0.16-0.21 ps, and the Fig. S3b spectra at 2000 fs show no large further growth at the trion energy. The creeping part can equally be read as the difference of two decays; no single rise constant is extracted.

**Standard practice.** Rise times need a definition and uncertainties (P-2).

**Strongest reading.** At 10-15 V the positive signal develops over some hundreds of femtoseconds, with a slow tail to at least 1.5 ps; at 20 V and above it is largely complete within about 0.3 ps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Rise times with a stated definition over the full 4 ps window.
- **Summary:** The rise at 10-15 V is mostly sub-picosecond (90 % by 0.6-0.7 ps), not of order picoseconds.

### C-04: Bleaching grows with gate voltage

**Claim (verbatim).** "the fits in Figure 3d show that the PB amplitude increases rapidly with VG , particularly of the fast component A1" (Results, p. 13; Fig. 3d)

**Internal evidence.** Without any fit, subtracting the 0 V trace from each gated trace of Fig. 3c leaves a positive signal whose peak grows steadily: 0.16, 0.30, 0.41, 0.52, 0.90, 1.44 % from 5 to 30 V. Each difference rises within the instrument response (10-90 % about 0.2 ps).

**Literature.** Not a citation claim.

**Alternatives.** Part of the growth is a gate-dependent line shift rather than loss of oscillator strength (Fig. S3b is derivative-like at high voltage).

**Standard practice.** Absolute component amplitudes depend on the fit constraints (P-12); their growth is robust in the difference.

**Strongest reading.** The gate adds a prompt positive signal at the trion energy that increases with voltage.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Summary:** Difference traces show the gate-added positive signal growing without any model.

### C-05: Induced-absorption amplitude independent of gate

**Claim (verbatim).** "while the PA amplitude remains essentially constant." (Results, p. 13; Fig. 3d)

**Internal evidence.** Fig. 3d shows flat A1 and A2 for PA. The text does not say whether PA parameters were free, shared or bounded; the PA τ2 is identical at all voltages to the plotted precision, and the pure-PA fit was "used as a starting point to inform the fitting procedure" (p. 11).

**Literature.** Not a citation claim.

**Alternatives.** Only the difference PB minus PA is measured. In a refit of the extracted points (reviewer calculation, corrected Eq. 2, Gaussian response of 60 fs standard deviation, τR free), holding both PA amplitudes at 0.5 or 1.5 times the reported values and freeing the decay times gave residuals of 0.0106 and 0.0102 % at 0 V, 0.0111 and 0.0110 % at 15 V, and 0.0127 and 0.0130 % at 30 V, against 0.0102, 0.0109 and 0.0113 % with all amplitudes free and non-negative. In the constrained fits the PB amplitudes were not forced to be non-negative (one came out negative, at 0 V with half the PA), and at 30 V the residual is 12-15 % larger, so the data disfavour large changes somewhat there. With the published time constants the refit returns PB amplitudes close to Fig. 3d at 0 and 15 V, so the amplitude units match.

**Standard practice.** Constraints and covariances should be reported (P-6, P-12).

**Strongest reading.** A gate-independent PA is compatible with the data; the data do not determine it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11-13, Fig. 3d
- **Would settle it:** State which parameters were fixed and show the fit with PA amplitudes free at each voltage.
- **Summary:** Fits with half or 1.5 times the PA amplitude describe the traces almost as well.

### C-06: Fast decay speeds up with density

**Claim (verbatim).** "The first decay, τ1 becomes faster for increasing electron density" (Results, p. 14; Fig. 3e)

**Internal evidence.** Fig. 3e: PB τ1 falls from about 445 to 358 fs. Independently, the fraction of the difference trace remaining at 1.45 ps falls from about 0.77 (10 V) to 0.56 (20 V) and 0.38 (30 V), so the gate-added signal does decay faster in its early part at higher voltage.

**Literature.** Not a citation claim.

**Alternatives.** The absolute τ1 values shift when PA amplitudes are changed (C-05), so the numbers are less firm than the trend.

**Standard practice.** Uncertainties are plotted; constraints are not stated (P-6).

**Strongest reading.** The gate-added signal relaxes faster at higher doping.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, e
- **Summary:** The trend is visible in model-free difference traces.

### C-07: Slow decay lengthens with density

**Claim (verbatim).** "By contrast, the second decay, τ2 , increases with electron density" (Results, p. 14; Fig. 3f)

**Internal evidence.** Fig. 3f: PB τ2 from about 8 to 12 ps, with error bars of about 0.5 ps. Fig. 3c shows 1.5 ps; Fig. S3 shows 4 ps. The fit range is not stated.

**Literature.** Not a citation claim.

**Alternatives.** In the reviewer refit of the plotted 1.5 ps traces (as in C-05, all amplitudes free), fixing PB τ2 anywhere from 2 to 40 ps at 0 V, or 1.6 to 40 ps at 15 V, left the residual unchanged within 2 %; at 30 V, 2 and 4 ps fit worse (0.013 %) but 10 and 40 ps fit equally (0.0113 %). With the PA parameters held at the reported values the residual changed by under 5 % between 4 and 40 ps at 0 and 15 V, but at 30 V 4 ps fits worse (0.0138 against 0.0114 % at 40 ps), so a lower bound of roughly 10 ps would follow there under those constraints. No upper bound or gate trend follows. A longer fitting range than the one plotted could constrain it better.

**Standard practice.** A decay time several times longer than the window needs a long-delay measurement (P-12).

**Strongest reading.** There is a slowly decaying positive component; its time constant and gate trend are not determined by the data shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, f
- **Would settle it:** Delay scans to several tens of picoseconds, or the fit range and parameter covariance.
- **Summary:** An 8-12 ps constant and its trend are not constrained by the 1.5 ps traces shown.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: none
