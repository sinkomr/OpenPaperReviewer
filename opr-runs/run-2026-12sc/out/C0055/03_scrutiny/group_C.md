# Group C: perturbative power sums

### C-01: analytical relations

**Claim (verbatim).** "We further derive analytical relations between the qubit spectrum and the first three transmission power sums" (Abstract)

**Internal evidence.** Re-derived: the expansion to φ⁶ of Eq. 2 gives Eqs. 3-6; first- and second-order perturbation theory gives the transition energies (supp. Eqs. 30-33); inversion gives Eqs. 7-9. The algebra agrees.

**Literature.** The fourth-order expansion and the dependence of anharmonicity on transmission are in [C-001]; that source stops at fourth order, so the sixth-order step is this paper's.

**Alternatives.** Not applicable.

**Standard practice.** Error estimate of the truncation (given in Fig. S1). S1 and S2 are leading order, so each carries a relative error of order λ.

**Strongest reading.** As written: the relations hold to the stated perturbative order.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 3-9, supp. pp. 2-5
- **Summary:** The derivation checks out as a perturbative result.

### C-02: size of the expansion parameter

**Check.** At f01 = 3.8 GHz with -α/h = 0.13 GHz, EJ = (f01 - α/h)²/(8EC) = 9.65 GHz, EJ/EC = 48, λ = 0.051. Agrees. Gates below 3.8 GHz (down to 3.5 GHz) have larger λ and are used.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed.

### C-03: accuracy on simulated spectra

**Check.** Fig. S1 shows what the sentence says. Applying Eqs. 7-9 to my numerical spectra of the Fig. 2c sets gives median errors of +0.00, -0.06 and -0.14 in S1, S2, S3 at high frequency and +0.00, -0.10, -0.25 at low frequency, the same pattern.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced in size and sign.

### C-04: inference without fitting

**Claim (verbatim).** "allowing us to infer the microscopic channel structure without fitting individual transmissions." (Abstract)

**Internal evidence.** S1 from Eq. 7 agrees with the fit at high frequency (median difference 0.002). S2 is biased low by 0.06 to 0.1. S3 is not usable: see C-05. EC and Δ still have to be taken from the full fit.

**Literature.** Using anharmonicity to limit channel numbers is established [C-001].

**Alternatives.** Many distributions share S1 and S2, so "structure" beyond those two is not inferred.

**Standard practice.** Uncertainties and bias correction on the sums (P-3); moment inequalities checked (P-13).

**Strongest reading.** f01 and α012 give S1 and, with a bias of order 0.1, S2: total transmission and how concentrated it is. The third sum adds nothing reliable in these data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3, supp. Fig. S1
- **Would settle it:** S3 values that satisfy S2² ≤ S1·S3 with propagated uncertainty.
- **Summary:** Two moments are usable; the third is not, and two moments do not fix a structure.

### C-05: S3 consistency

**Claim (verbatim).** "Although S3 exhibits larger deviations, its overall evolution is consistent with this picture and with the full-spectrum reconstruction in the right panel of Fig. 2(c)." (p. 4)

**Internal evidence.** For any transmissions, Cauchy-Schwarz gives S2² ≤ S1·S3. Reading the paired diamonds of Fig. 3a-c: the perturbative values break this at 107 of 110 high-frequency gates (57 by more than 10%) and most low-frequency gates (18 of 27; a recount gives 17 of 25). The fitted circles do not (except two gates at the rounding level). Example at fq = 8.53 GHz: S1 = 4.29, S2 = 3.98, so S3 ≥ 3.70; plotted 3.11. Five low-frequency diamonds are negative (down to -0.11); they fall below the plotted axis and show only in the figure's vector data. At high frequency the perturbative S3 lies below the fit by a median 0.42 (up to 0.89); truncation on model spectra accounts for about 0.14. The rest corresponds to measured α123 - α012 being about 1.4 MHz larger in size than the fitted model gives.

**Literature.** None needed: the inequality is elementary.

**Alternatives.** Truncation (too small to explain it), a line-position systematic, or a short-junction model that does not fit (the finite-length fit has lower residuals, Fig. S4).

**Standard practice.** P-13.

**Defence (Phase 7).** The paper says S3 has larger discrepancies, particularly at low frequencies (p. 4), and that the extracted third moment can become unphysical at low frequencies in simulation (supp. p. 6, Fig. S1). Its sentence claims only that the overall evolution is consistent, and the upward trend is. So the verdict is Partially Supported rather than Contradicted. The stated limitation does not cover the high-frequency points, where nearly all values are impossible, so the severity stays Major. Applying the truncation correction from model spectra still leaves 104 of 108 matched high-frequency gates in violation.

**Strongest reading.** The perturbative S3 rises with fq, as the fitted one does. Its values are not those of any set of channels.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a-c, supp. Fig. S1
- **Would settle it:** Uncertainties on S3 from line positions, and the same test after correcting truncation and using the finite-length relation.
- **Summary:** The trend matches, but the plotted S3 values violate an inequality that every set of transmissions obeys.

### C-06: S2 between the two-channel limits

**Claim (verbatim).** "In the low-frequency regime, S2 lies between these limits for two channels" (p. 4)

**Internal evidence.** Two channels require S2 ≥ S1²/2. In Fig. 3b, 7 of 30 low-frequency diamonds (fq 3.47 to 3.83 GHz) lie below that curve; the inset shows it. The fitted circles lie between the limits. The offset matches the perturbative bias in S2 (about -0.1).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b inset
- **Would settle it:** Bias-corrected S2 with uncertainty.
- **Summary:** True of the fitted values and of the higher-frequency diamonds, not of those below 3.85 GHz.

### C-07: S2 near the sequential curve

**Claim (verbatim).** "At higher frequencies, S2 approaches the sequential-opening trajectory, indicating a strongly nonuniform transmission distribution dominated by highly transmitting channels." (p. 4)

**Internal evidence.** S2/S1 is about 0.9, so highly transmitting channels dominate. Sequential and equal-transmission curves with the smallest possible channel number nearly coincide when S1 is near an integer (near 8.1 GHz they differ by about 0.01). Over 112 high-frequency diamonds, 61 are closer to the equal curve with N = ceil(S1) than to the sequential one. The median distances (0.16 and 0.21) are not much larger than the S2 bias.

**Literature.** None needed.

**Alternatives.** Four nearly equal channels near 0.9 (the C4 curve runs through the 7.7-8.2 GHz points), which is uniform.

**Standard practice.** Distances to both models with uncertainty (P-6).

**Re-rating (Phase 7).** That highly transmitting channels dominate (p. 4) stands, and the opening pattern is judged under B-07. Removing "strongly nonuniform" leaves the conclusions as they are. Severity lowered from Major.

**Strongest reading.** Transmission is carried mostly by channels near unity; many weak or half-open channels are excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b
- **Would settle it:** S2 with error below the separation of the two curves at gates where they differ.
- **Summary:** High transmission is shown; "nonuniform" or "sequential" is not.

### C-08: distinguishing opening scenarios

**Claim (verbatim).** "low-order spectroscopic nonlinearities can distinguish different channel-opening scenarios without explicitly reconstructing the individual transmissions." (p. 4)

**Internal evidence.** S2 separates collective opening of many channels from concentrated transmission. It does not separate sequential opening from equal opening of the minimum number (C-07), and S3 fails (C-05).

**Literature.** As [C-001] for anharmonicity and channel distribution.

**Alternatives.** See C-07.

**Standard practice.** P-6.

**Defence (Phase 7).** The paper's collective scenarios have a fixed number of channels (C2 to C5, p. 4, Fig. 3b). No single one of those curves follows S2 over the whole range, so collective and concentrated transmission are distinguished, as the conclusions say (p. 5). The local overlap with a collective curve calls for a caveat. Severity lowered from Major.

**Strongest reading.** Low-order nonlinearity can reject distributions with much lower S2/S1 than observed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b-c
- **Would settle it:** A demonstration on synthetic data with noise that the two scenarios are separable.
- **Summary:** A fixed-number collective opening is rejected over the range, but not at every gate.

## Group C summary

- Verdicts: 3 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
