# Group B

### B-01: qubit Q near 1e6

**Claim (verbatim).** "Flip-chip transmons incorporating electroplated indium bumps exhibit qubit quality factors around 10^6" (Abstract)

**Internal evidence.** Recomputing Q = 2 pi f T1 gives 5.55e5, 1.40e6, 7.28e5 and 1.04e6, matching Table I. The mean, 0.935e6, matches the line in Fig. 2 (about 0.95e6). The quoted 68 % intervals on T1 (0.7 to 7 us) are wider, by a factor of a few, than a naive standard error estimated from the Fig. 2 widths and a few hundred counts (reading estimate); time correlation could explain this, but the bootstrap is not described. Qubit 4 has about 7 values near zero; no rejection rule is stated.

**Literature.** Comparable in order of magnitude to early flip-chip transmons with evaporated bumps (T1 about 20 us) [C-001].

**Alternatives.** Fit failures would lower, not raise, the average.

**Standard practice.** P-2, P-4, P-7: T1 fit and exclusion rules are not given; four qubits on two chips from one run.

**Strongest reading.** Four flip-transmons from one fabrication run have mean Q of 0.56 to 1.40e6 over about 20 h.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 2
- **Summary:** Table I gives Q of 0.56 to 1.40 million for four qubits, and the arithmetic checks.

### B-02: spread of Q

**Check.** Read from the histograms, a minority (roughly a quarter) lies below 0.5e6 and about a tenth above 1.5e6. 'Over time' rests on the 20 h record; no time trace is plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Fig. 2 shows most values between 0.5 and 1.5 million, with differences between qubits and spread within each.

### B-03: fluctuations consistent with TLS

**Check.** Klimov et al. report T1 fluctuating by up to an order of magnitude [C-009], covering the spread seen. 'Consistent with' is a weak statement and is not a test of the cause.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-009
- **Summary:** Large T1 fluctuations from two-level defects are established.

### B-04: Purcell limit

**Check.** The inputs to a Purcell estimate are absent from the text and appendices (P-8). Even a much smaller limit would leave the conclusions unchanged as long as it exceeds T1 by a large factor.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 3
- **Would settle it:** Qubit-resonator coupling, resonator linewidth and detuning for each qubit.
- **Summary:** No couplings, linewidths or readout frequencies are given to check the 10 ms figure.

### B-05: reproducible across two chips

**Check.** The second-chip comparison is a single qubit (0.56e6 against 0.73 to 1.40e6), both chips from the same run (P-7). This shows similar order of magnitude, not process reproducibility.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 3; Table I
- **Would settle it:** Several qubits per chip over more than one fabrication run.
- **Summary:** One qubit from the first chip and three from the second, from one run, show similar order of magnitude.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: splits or merges, or none: none
