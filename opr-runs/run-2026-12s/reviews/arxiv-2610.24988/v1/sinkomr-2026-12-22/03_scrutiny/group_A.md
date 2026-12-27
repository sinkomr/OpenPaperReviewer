# Phase 3: Group A

### A-01: Comparable crystal quality

**Check.** Fig. 1: Raman FWHM 2.57/2.56 cm-1, (113) FWHM 62.69/62.96 arcsec, (004) 91.05/91.07 arcsec. The claim is worded as absence of evidence and the text says point defects are not excluded. Instrument resolution is not stated; near-identical widths may both be resolution-limited, so this does not show equal dislocation or cluster content.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The widths match; the claim is correctly limited.

### A-02: NV0 and NV- lines present

**Check.** Both zero-phonon lines are visible at 575 and 638 nm in Fig. 2a,b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both NV lines are visible in the spectra.

### A-03: Raman line obscured by stronger NV0

**Check.** Fig. 2b (532 nm) shows B14's NV0 line as very weak and its spectrum dominated by NV-, the opposite of what one would expect from a stronger NV0 emission hiding the line; the spectra are in arbitrary units and offset, so absolute NV0 intensity cannot be compared. The expanded view (Fig. S1) is not supplied. The same attribution is in the Fig. 2 caption.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Fig. S1 with both spectra normalised to the Raman line.
- **Summary:** The deciding figure is missing and Fig. 2b shows a weak NV0 line in B14.

### A-04: 13C concentrations

**Claim (verbatim).** "B1 contains approximately 5.5×1017 atoms cm-3 13C (~0.00031%) … B14 … ~6.3×1020 atoms cm-3 13C (~0.36%)"

**Internal evidence.** Fig. 2e shows flat traces at these levels. Atomic fractions recompute correctly with 1.76e23 cm-3 (3.1e-6 and 3.6e-3).

**Literature.** The B14 value needs no outside support. No source was opened on how low a 13C fraction SIMS can resolve.

**Alternatives.** For B1 the signal may be an instrumental floor (for example 12C1H at mass 13); nothing in the paper excludes it. The paper says B1 N is at background but says nothing of the kind for 13C.

**Standard practice.** No standard, mass resolution or detection limit is given (P-10).

**Strongest reading.** B14 has about 0.36% 13C, and B1 has at most about 3e-6 13C.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e
- **Would settle it:** SIMS mass resolution, blank level and a standard for 13C.
- **Summary:** B14 value stands; the B1 value is shown only as an upper level.

### A-05: Nitrogen levels

**Check.** Fig. 2e: B14 trace near 7e17 cm-3, B1 scattered near 1e16. 7.1e17/92 = 7.7e15, consistent with the abstract's ratio; since B1 is at background, 92 is a lower bound, which the abstract does not say. No calibration standard is stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The traces show the stated levels and the text says B1 is at background.

### A-06: NV0/Raman ratios

**Check.** Peak heights read from Fig. 2c,d give about 1.4 and 9.2 (±0.1 to 0.3 reading), consistent with 1.28 and 9.11. Baseline method is not described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ratios agree with the plotted peaks.

### A-07: 7.1-fold NV concentration

**Claim (verbatim).** "the ratio of the total NV concentrations can be approximated by the NV0 concentration ratio, yielding an estimated approximately 7.1-fold higher total NV concentration in B14 than in B1."

**Internal evidence.** 9.11/1.28 = 7.12. The step to total NV assumes equal NV0:NV- fractions. The paper's own Fig. 2a,b under 532 nm show the two samples differ strongly: B1 has a prominent NV0 line comparable to its NV- line, B14 a very weak NV0 line and a strong NV- line. At 405 nm the spectra look alike, so the balance is excitation dependent and unmeasured. The assumption is therefore not supported.

**Literature.** Ref. 29 assumes fluorescence proportional to NV- and calibrates it on a 10 ppm standard; it does not validate an NV0/Raman ratio at 405 nm [C-006]. Ref. 30 reports NV- concentration mapping [C-007].

**Alternatives.** The ratio can change through charge state, quenching by N or other defects, absorption and collection depth (B14 is visibly coloured), excitation power and baseline choice. None is controlled.

**Standard practice.** A concentration needs a standard or absorption measurement of the zero-phonon lines and a charge-state correction (P-9).

**Strongest reading.** B14 gives a 7.1-fold larger NV0-line to Raman-line ratio at 405 nm, and very probably more NV than B1; the factor for total NV is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a,b,c,d; C-006
- **Would settle it:** Absorption spectroscopy of the NV0 and NV- lines, or a calibrated PL standard, on both samples.
- **Summary:** The optical ratio stands but the total NV factor rests on an assumption the 532 nm spectra contradict.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05, A-07
- Registry changes made in this phase: none
