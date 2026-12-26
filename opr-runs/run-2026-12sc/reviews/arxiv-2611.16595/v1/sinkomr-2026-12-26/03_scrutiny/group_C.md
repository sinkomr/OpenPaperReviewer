# Group C: Coherent control and time domain

### C-01: Coherent control

**Claim (verbatim).** "Rabi oscillations and Ramsey interference show coherent qubit control" (Abstract, p. 1; Fig. 3)

**Internal evidence.** Fig. 3a shows many Rabi periods with the expected chevron shape; Fig. 3c shows several Ramsey periods at about 2.2 MHz detuning.

**Literature.** Standard signatures (recall).

**Alternatives.** No classical resonator response produces a chevron of this form together with Ramsey fringes.

**Standard practice.** Readout calibration to excited-state population and gate fidelity are not given (optional for this claim). (P-4)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a, 3c
- **Summary:** A clear chevron and damped Ramsey fringes.

### C-02: Representative T1 and T2*

**Claim (verbatim).** "with representative values T1 = 0.79 µs and T2∗ = 0.91 µs." (Abstract, p. 1; Fig. 3b, 3c)

**Internal evidence.** The review refitted the points taken from the vector figure (201 in 3b, 144 in 3c): T1 = 0.79 µs; T2* = 0.94 µs with an exponential envelope, within the quoted 0.91 ± 0.10 µs. A Gaussian envelope fits as well or slightly better and gives 1.23 µs, so T2* depends on the assumed envelope. 0.79 µs is the third highest of the 13 values in Fig. 4 (median 0.63 µs); it is within the range but on its high side. The device and bias of Fig. 3 are not named.

**Literature.** No outside source needed.

**Alternatives.** Fit-window or offset choices; the refit shows little sensitivity for T1.

**Standard practice.** T2* is one trace with no repeat (optional). (P-2, P-4, P-6)

**Strongest reading.** Values of the traces shown, about 0.8 µs and 0.9 µs.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b, 3c
- **Summary:** Refitting the plotted points reproduces both values.

### C-03: Rabi frequency relation

**Check.** Standard detuned-Rabi relation; fringes shorten in period away from the centre near 7.12 GHz as it requires. No extracted frequencies are compared with it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** The chevron is consistent with it by eye; no fit is shown.

### C-04: Repeated T1

**Check.** The 60 points lie between about 0.44 and 0.73 µs around 0.60 µs. Their scatter exceeds the typical fit error (about 0.02 to 0.04 µs), so real fluctuations are present; the error bars grow after about the 35th point without comment. Device, bias and duration are not stated (the value matches the QB1 point at 7.13 GHz in Fig. 4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** Fig. 5 shows 60 values scattered about 0.60 µs.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
