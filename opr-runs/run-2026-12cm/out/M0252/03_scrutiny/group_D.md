# Scrutiny, group D: Comparison with DFT and scattering analysis

### D-01: Experiment and DFT agree well

**Claim (verbatim).** "The experimentally determined frequencies and cyclotron masses are in good agreement with DFT calculations as summarized in Table I." (Conclusion p.18)

**Internal evidence.** Large orbits: 8794 vs 9486 T (8%), 2733 vs 2708 T (1%). Small orbits: YVS alpha 50 vs 22 T (2.3 times), mass 0.34 vs 0.19; SVS alpha' 31 vs 44 T (+42%), mass 0.15 vs 0.23; beta' 89 vs 117 T (+31%). Predicted 1735, 4110 and 5606 T orbits are not seen. With B-03 the YVS gamma mass (about 3.7) no longer matches the shifted value 2.63, although it is near the unshifted 3.47 (p.31).

**Literature.** Not needed.

**Alternatives.** Small pockets are very sensitive to E_F, which the paper notes for YVS; this explains disagreement but does not make it agreement.

**Standard practice.** Agreement claims need uncertainties (P-2). (P-2, P-6, P-12)

**Strongest reading.** DFT reproduces the two large orbits and the order of magnitude of the small ones.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I; unshifted values p.31
- **Would settle it:** Report percentage deviations with experimental uncertainties and the shift criterion.
- **Summary:** Large orbits agree to 8%; several small orbits and masses differ by 30-130%.

### D-02: A -10 meV shift gives the best fit

**Claim (verbatim).** "determined that a shift of –10 meV yields the overall best fit." (p.7)

**Internal evidence.** Unshifted YVS values: 39, 113, 9746 T, masses 0.21, 0.41, 3.47. The shift improves beta (113 to 150 vs 166) and gamma frequency (9746 to 9486 vs 8794) but worsens alpha (39 to 22 vs 50), and the gamma mass moves from 3.47 to 2.63, away from the recomputed 3.3-3.7.

**Literature.** Not needed.

**Alternatives.** A different weighting could prefer another shift.

**Standard practice.** A tuned parameter needs a stated criterion. (P-12)

**Strongest reading.** A shift of order -10 meV improves some orbits.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.7, p.31
- **Would settle it:** State the figure of merit and show it against shift.
- **Summary:** No criterion is given and alpha gets worse.

### D-03: Dingle temperatures of the four orbits

**Claim (verbatim).** "the higher frequency branches γ′ and γ show larger Dingle temperatures of 6.0 ± 1.0 K and 15.3 ± 0.8 K respectively, indicating enhanced quasiparticle scattering." (p.12; Fig. 5)

**Internal evidence.** The ordinate is ln[A B^1/2 sinh(X)], so slope = -14.69 (m*/m0) T_D. Least-squares fits to the digitized points: beta' slope -16.0 T, m* 0.25, T_D = 4.3 +- 0.4 K (quoted 3.2); beta -30.7 T, 0.39, 5.4 +- 0.9 K (quoted 4.0); gamma' -556 T, 1.52, 25 +- 3 K (quoted 6.0); gamma -266 T, 2.78, 6.5 +- 0.2 K (quoted 15.3). No single mass convention reconciles all four.

**Literature.** Not needed.

**Alternatives.** A natural versus decimal logarithm would change all four by the same factor 2.3 and does not; reading error is a few per cent.

**Standard practice.** Quoted fit parameters must follow from the plotted fit (P-9). (P-2, P-9)

**Strongest reading.** Plots show scattering rates that differ from those quoted; on the plots gamma' is by far the largest.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5(a-d) axes, points and fit lines
- **Would settle it:** Recompute T_D = -slope/(14.69 m*/m0) from the plotted fits and correct the values or the plots.
- **Summary:** The plotted slopes give about 4.3, 5.4, 25 and 6.5 K, not 3.2, 4.0, 6.0, 15.3.

### D-04: Dingle 15 K for the large orbit is notable

**Claim (verbatim).** "The observation of quantum oscillations from a large orbit with a Dingle temperature of approximately 15 K is remarkable" (p.12)

**Internal evidence.** Fig. 5(d) gives about 6.5 K for the quoted mass (about 4.9 K for m* = 3.7), so the premise fails.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Depends on D-03. (P-9)

**Strongest reading.** The large orbit is observable with a moderate Dingle temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5(d)
- **Would settle it:** Correct T_D first (D-03).
- **Summary:** The 15 K premise does not follow from the plot.

### D-05: No magnetic breakdown orbits in SVS

**Check.** Fig. S3 shows the repeated-zone section and no additional breakdown frequencies appear in Fig. 2(e). The section is a single plane, so this is a reasonable rather than exhaustive check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.12
- **Summary:** Repeated-zone section and spectrum support it.

## Group D summary

- Verdicts: 1 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
