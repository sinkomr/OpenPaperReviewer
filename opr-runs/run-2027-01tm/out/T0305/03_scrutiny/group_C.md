# Phase 3: Group C, Mo NQR and NMR

### C-01: Experimental quadrupole parameters

**Claim (verbatim).** "From these values, νQ and η are determined" (Sec. 4.2, p.8; Fig. 5(a))

**Check.** Exact diagonalisation for I = 5/2 with nuQ = 6.34 MHz, eta = 0.73 gives 9.282 and 11.691 MHz. The values are those in Fig. 5; the number printed in the text is judged in C-02. The assignment of both lines to one site and to these transitions rests on DFT guidance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5
- **Summary:** f1 = 9.28 and f2 = 11.70 MHz give nuQ = 6.34 MHz, eta = 0.73.

### C-02: Printed 97Mo frequency

**Claim (verbatim).** "ν Q = 0.54 and η = 0.73" (Sec. 4.2, p.8)

**Check.** Fig. 5 and its caption give 97nuQ = 6.34 MHz. The number has no unit in the text.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 5 and caption
- **Would settle it:** Correct the text.
- **Summary:** The 97Mo value is 6.34 MHz; 0.54 MHz is about the 95Mo value.

### C-03: Accuracy of the DFT EFG

**Claim (verbatim).** "demonstrating that highly accurate DFT calculations prove to be a powerful tool in the detection of unknown NQR signals" (Sec. 4.2, p.9)

**Internal evidence.** f1 agrees within 1.5%; f2 differs by 11-16%. The splitting f2 - f1 is 2.42 MHz measured against 1.10 and 0.93 MHz calculated, and eta is 0.73 against 0.87-0.88. The simulated Mo NMR spectrum uses the experimental, not the DFT, parameters, so it does not test DFT, nor the DOS under pressure.

**Strongest reading.** DFT was a useful search guide.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 5(a)
- **Would settle it:** A convergence and functional study of the EFG.
- **Summary:** DFT located the lines within about 16%, but misses the line splitting by more than a factor of two.

### C-04: Why one Mo site is seen

**Claim (verbatim).** "because of the small differences in νQ and η between the Mo(1) and Mo(2) sites, as suggested by the DFT calculation, the site differentiation was not observed" (Sec. 4.2, p.9)

**Internal evidence.** Table I: f1 9.42 vs 9.15 MHz, f2 10.52 vs 10.08 MHz. Observed lines are roughly 0.03 and 0.08 MHz wide, so sites split as calculated would be resolved. Fig. 5(a) shows windows of only about 9.14-9.40 and 11.55-11.85 MHz.

**Alternatives.** A second pair of lines outside the swept windows, or weak; or DFT site differences that are wrong.

**Strongest reading.** One pair of lines was observed in the swept windows.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 5(a)
- **Would settle it:** A continuous sweep over about 8.5-12.5 MHz.
- **Summary:** The calculated site differences (0.27 and 0.44 MHz) are many times the observed linewidths.

### C-05: 95Mo quadrupole frequency

**Claim (verbatim).** "95νQ was calculated from the result of 97νQ = 6.34 MHz and the ratio of nuclear quadrupole moment 95Q/97Q = 0.086" (Fig. 5 caption, p.10)

**Check.** 0.57/6.34 = 0.090. The 5% difference has little visible effect on a simulation whose 95Mo satellites are weak.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 5 caption
- **Would settle it:** State the ratio actually used.
- **Summary:** 0.086 x 6.34 = 0.545 MHz, while the figure uses 0.57 MHz.

## Group C summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none across groups
- Registry changes made in this phase: none
