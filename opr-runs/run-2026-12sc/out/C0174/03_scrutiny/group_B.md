# Group B: cryogenic calibration

### B-01: Cold-short residuals

**Claim (verbatim).** "the four cold-short standards exhibited an RMS residual of approximately 0.007–0.008 dB in magnitude and 0.05–0.06◦ in phase" (§IV-A)

**Internal evidence.** Asserted; no residual plot. The same short fixture was used to derive the compensation, so a residual on it measures repeatability or self-consistency of the correction, not the accuracy of a corrected through measurement. The paper says source/load match and tracking errors are not included.

**Literature.** The paper follows [12], whose abstract [C-001] reports a 4 K hybrid measurement but does not describe the calibration.

**Alternatives.** Small residuals can coexist with large errors in transmission. Fig. 6b error bars of about ±4° are some 70 times the quoted residual.

**Standard practice.** A thru or known two-port at the cold plane, or a second calibration method, would bound the error on S31 and S41 (P-18).

**Strongest reading.** The compensation is self-consistent to the quoted level. Because the paper states the limitation, this is Minor; its effect on the imbalance claims is weighed in C-01 and C-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §IV-A
- **Would settle it:** a measurement of a known cold two-port through the same compensation.
- **Summary:** The residual is on the correction standard itself and does not bound the transmission error.

### B-02: Other ports behave comparably

**Claim (verbatim).** "the transmission and imbalance are shown for excitation at port 1 only, since the device is symmetric and the remaining ports exhibit comparable behavior" (§IV-A)

**Internal evidence.** Only the standard deviation between port combinations is shown (Fig. 6b): up to about ±3–5° in phase and ±0.2 dB in amplitude (read from the figure). That spread is as large as the whole design target of 5°. The other ports' curves are not shown.

**Literature.** None needed.

**Alternatives.** The spread may be calibration error (B-01) rather than device asymmetry; the paper does not separate them.

**Standard practice.** Plot all four excitations (P-3, P-15).

**Strongest reading.** The other ports agree with port 1 to within about ±4° and ±0.2 dB.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Would settle it:** imbalance curves for all four input ports.
- **Summary:** Port-to-port spread of about ±4° is large compared with the stated phase figure.

### B-03: Cause of the discrepancies

**Claim (verbatim).** "The discrepancies between measurement and simulation are attributed to fabrication sensitivity of the capacitive coupling geometry and to residual uncertainties in the cryogenic calibration" (§IV-A)

**Internal evidence.** No tolerance simulation, no measured dimensions compared with design (Fig. 5c shows the structure but gives no as-built versus design table), and no calibration error estimate on transmission.

**Literature.** None cited.

**Alternatives.** The 400 nm SiO₂ of the Fig. 4 model against the 350 nm of §III, if the full-wave simulation used 400 nm; packaging transitions and glass beads not in the simulation; mismatch ripple.

**Standard practice.** Re-simulate with measured thickness, width and overlap (P-7).

**Strongest reading.** These are candidate causes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §IV-A, §III, Fig. 4
- **Would settle it:** a full-wave simulation with as-built dimensions and the transitions included.
- **Summary:** The causes are named without a tolerance analysis or as-built comparison.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
