# Group C: intensity estimation

### C-01: dark count robust to nth of about 10

**Claim (verbatim).** "Despite this, the interferometric structure of the protocol renders the dark-count probability robust to thermal noise up to nth ≈ 10, beyond which it increases more noticeably." (p. 8)

**Internal evidence.** Fig. 3c: depths 1–5 are flat to about 10. Depths 8–10 rise from about 0.11–0.12 near nth = 0.1 to 0.15–0.16 at 5.5 and 0.19–0.20 at 12.

**Alternatives.** None needed; this is a description of the plot.

**Strongest reading.** Robust to about 10 for shallow circuits; deep circuits drift from about 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** stating the depths for which the statement holds.
- **Summary:** the deepest circuits' dark count rises by about 40% before nth = 10

### C-02: sensitivity falls with nth but stays above zero

**Check.** Fig. 3c and 13a: eta falls at high occupation and the plotted points stay positive; at nth = 74 some error bars are large, but several depths are resolved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** several depths remain positive beyond their error bars

### C-03: 200 times fewer rounds than ideal number-resolving detection

**Claim (verbatim).** "At nth ≈ 70, the PNR protocol requires a factor of 200 more samples to match the experiment’s sensitivity." (p. 8)

**Internal evidence.** PNR at weak signal gives F = 1/[nth(nth+1)] (Eq. D39) = 1.8e-4 at 73.6. Fig. 3d points there lie at about 0.025–0.055, ratios of about 130–300, so "200" is within the data, with wide scatter between depths and large error bars. Fig. 13b shows about 290 at ncutoff = 0.1 and nth = 74, maximized over depth. The abstract and Fig. 3d call the baseline heterodyne; the two differ by 1.4% at this occupation (1/(nth+1)^2), so the number is unaffected. The factor scales about as nth squared. The point is at 20 dB, where the characteristic function reads about 54 instead of 74 (A-02); the ratio then falls by 0.54, to about 110 for a quoted 200.

**Literature.** 1/[nth(nth+1)] was re-derived in App. D5; the noiseless-case optimality of counting is consistent with [50] [C-002].

**Alternatives.** Picking the best depth from noisy estimates biases the ratio upward (P-7). The dark count is treated as exactly known, as is nth for the baseline.

**Standard practice.** An uncertainty on the factor, and depth chosen on data separate from those used to quote it (P-4, P-7).

**Strongest reading.** An advantage of order 100 or more over the ideal baseline near nth = 70.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: Figs. 3d, 7d, 13b, Eq. (D39)
- **Would settle it:** resolved occupation calibration and a factor quoted with uncertainty on held-out data.
- **Summary:** order-100 advantage holds; the value 200 depends on calibration and depth selection

### C-04: advantage above 500 at ncutoff = 1

**Check.** Fig. 13b shows about 600–800 at the highest occupations, so the statement holds on the calibration used. With the offset of A-02 at 20 dB it would be about 380. App. H2 places the value at nth = 100 while data stop at 74. The occupation is not given in the main-text sentence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: Figs. 7d, 13b
- **Would settle it:** the calibration check of A-02.
- **Summary:** holds on the chosen calibration only

### C-05: optimized sensitivity converges to 2n + 1

**Claim (verbatim).** "our variational protocol achieves a sensitivity which increases with N , converging to the theoretical upper bound of η = 2ncutoff + 1" (p. 8)

**Internal evidence.** Fig. 12 (vacuum input) shows eta of about 0.96 at N = 10 and ncutoff = 0.1, against a bound of 1.2, still rising with N; at ncutoff = 1, about 2.25 against 3. The dashed "ideal N = 10" line in Fig. 3c reads 0.48: per App. G1 it is the large-nth limit, 40% of the bound. The main text does not say which.

**Literature.** The bound 1 + 2n for phase-randomized displacements is stated in [49] [C-003] and [50] [C-002].

**Alternatives.** Not applicable.

**Strongest reading.** Simulated sensitivity rises with N and exceeds 2n, reaching 75–80% of the bound at N = 10 for vacuum input, and about 40% for the large-nth limit at ncutoff = 0.1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 3c, 12, App. G1
- **Would settle it:** simulations to larger N.
- **Summary:** convergence to the bound is not shown and does not apply to the large-nth line

### C-06: thermal photons degrade even an ideal detector

**Check.** Eqs. (D33)–(D39) re-derived: single-photon F = 1/[nth(nth+1)^2] and number-resolving F = 1/[nth(nth+1)].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** standard results, recomputed

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
