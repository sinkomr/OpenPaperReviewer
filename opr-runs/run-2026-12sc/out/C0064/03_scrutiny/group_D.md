# Group D: Noise spectroscopy

### D-01: Noise characterized over eight decades

**Claim (verbatim).** "We characterize the remaining noise in these qubits in detail over eight decades of frequency" (Abstract)

**Assessment.** 0.06 Hz to 29.5 MHz is 8.7 decades. Low-frequency points are of the trajectory with jumps removed, stated on p. 3, with jumps analysed separately; spectra are given for two qubits. The Ramsey points above ∼90 Hz are not qubit noise (D-02), but CPMG covers from 0.17 kHz.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Summary:** Three methods span 0.06 Hz–29.5 MHz; the low end describes the jump-removed trajectory.

### D-02: Spectra agree where they overlap

**Claim (verbatim).** "find that their absolute levels agree in the frequency ranges where they overlap" (p. 2)

**Assessment.** Fig. 3a: around 0.5–1.2 MHz CPMG points sit at about 1–2×10^3 s^-1, above the fit and most spin-lock points (read ±50%). Page 33 states the repeated-Ramsey floor (2720±250 s^-1) cannot arise from qubit frequency noise; its closeness to the CPMG level (2370±100) is then not a physical cross-check. Reduced χ² of the joint fit is 1.99, disclosed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, p. 33
- **Would settle it:** Overlap ratios with uncertainties.
- **Summary:** Near 0.5–1 MHz CPMG lies above spin locking, and the supplement says the Ramsey floor in the overlap is not qubit noise.

### D-03: High-frequency white floor

**Check.** The joint and separate fits agree (Table 8). Excluding narrow features gives 383±24 s^-1 (p. 33), disclosed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, p. 33
- **Summary:** Fitted floor, with its dependence on narrow features disclosed.

### D-04: Plateau is thermal photon shot noise

**Check.** The corner matches κ/2π, the standard signature. No added-photon calibration was done, which is a note; the wording is 'suggesting'.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Summary:** 213±18 kHz vs 207±6 kHz, and a plausible 50 mK.

### D-05: Echo time predicted from photons and relaxation

**Claim (verbatim).** "Photon shot noise and energy relaxation together predict 𝑇2𝐸 = (1.37 ± 0.13) ms" (p. 3)

**Assessment.** 1/(2×1.96 ms) + 1900/4 s^-1 = 730 s^-1, giving 1.37 ms; adding 473/4 gives 1.18 ms. Both within the measured 1.22±0.31 ms. The comparison is weak given the 25% spread.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1
- **Summary:** Recomputed 1.37 ms; measured 1.22±0.31 ms.

### D-06: Two kinds of jumps

**Check.** Fig. 3b shows the two branches; dwell times are exponential over 0.05–10 s (Extended Data Fig. 20d). 466 of 7099 jumps are undecided, stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b–d, Extended Data Fig. 20
- **Summary:** Two branches and smaller jumps are plainly visible.

### D-07: Ramsey envelope predicted from trajectory

**Claim (verbatim).** "The model predicts 𝑇2𝑅 = (379±151) 𝜇s," (p. 3; Fig. 3e)

**Assessment.** Levels are grouped into lines when gaps exceed 1/(2 T2R measured) (p. 34), which decides what counts as decay rather than beating. The window is set to the measured acquisition time; halving or doubling it gives 521 or 248 µs (p. 35, disclosed). The ±151 and ±150 µs are spreads, so agreement within them is loose. Because the output (379 µs) matches the input (380 µs), taking the threshold from the model itself would give nearly the same grouping: the result is self-consistent, though not shown to be the only self-consistent value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 34, p. 35
- **Would settle it:** Predictions with the grouping threshold set from the trajectory alone, or scanned over a range.
- **Summary:** The grouping step uses the measured T2R; the result is self-consistent but not a fully independent test.

### D-08: Differential noise follows charge dispersion

**Check.** Table 2: 770 vs 300 s^-1. Two qubits and line-resolution choices limit this to a consistency statement, which is how it is worded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 2
- **Summary:** Direction agrees with the 7.6× larger dispersion on Q5.

### D-09: Drift from a common weak-TLS bath

**Check.** Page 36 gives 0.29 and 0.35 kHz. The TLS-bath origin is offered only as consistent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 36
- **Summary:** 0.29 and 0.35 kHz.

### D-10: Added noise is refocusable

**Claim (verbatim).** "we find that the added low-frequency noise for charge-sensitive, low-frequency qubits is slow enough to be efficiently refocused" (Abstract)

**Assessment.** Parity switching at 0.74 s^-1 is three orders slower than the echo time, and Q5's T2E agrees with D-05 without any low-frequency term. Shown in detail for one charge-sensitive qubit (52 kHz), with a second for comparison. Q1's long echo supports it at higher sensitivity.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table 1, Fig. 3, p. 3
- **Summary:** Jumps occur on second timescales and echo times match the photon-plus-relaxation estimate.

## Group D summary

- Verdicts: 8 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
