# Group B: single-quadrature estimation

### B-01: cat-protocol phase independent of the initial state

**Check.** Eqs. (G20)–(G22) give Kg = D(alpha) cos(theta) with no state-dependent displacement, so independence holds for ideal gates. The stated definition of theta is off by factors of two (see the methods file), which does not affect the result.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** algebra checked

### B-02: small cats remain sensitive to nth of about 1400

**Check.** Fig. 2d and 11b: for beta = 0.2 the Fisher information falls from about 0.15 to about 0.002–0.003 at the highest setting, a factor of 50–70, and still exceeds ideal homodyne (0.0014) by 1.5–2. The fringe is clearly resolved (512 shots per point). "Significant" is met in the sense of non-zero and above homodyne. Fig. 2d has no error bars. The occupation axis carries A-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** resolved fringe and Fisher information above the homodyne line

### B-03: 130 times fewer rounds than ideal homodyne at nth of about 300

**Claim (verbatim).** "Our experiment achieves a larger sensitivity than that achievable with an idealized homodyne detection protocol with access to 130× more sensing rounds at nth ≈ 300, and 10× more sensing rounds at nth ≈ 1000." (p. 3)

**Internal evidence.** Ideal homodyne gives F = 2/(nth+1/2) (Eq. D5), which is the optimum without an ancilla for a displaced thermal state. At nth = 345, F = 0.0058; the beta = 1 point reads 0.78 ± 0.05 (Fig. 2d), a ratio of 135, matching Fig. 11c. At 1000 the ratio is 10–18. The arithmetic holds. The ratio is proportional to nth, so it inherits the calibration: the point used sits at 15 dB, where the characteristic function reads about 210 instead of 345 (A-02). With 210, F_hom = 0.0094 and the ratio is about 83.

**Literature.** No outside source is needed for the baseline.

**Alternatives.** A fit artefact is unlikely: the fringes are large at nth of a few hundred (Fig. 11b). The Fisher information is taken at the best operating phase of the fitted sinusoid (Eq. H1), which assumes the displacement is known to within a fringe; this is usual for local estimation.

**Standard practice.** The ratio should carry an uncertainty from the fit and from nth (P-3, P-4); none is given.

**Strongest reading.** A large advantage in rounds, about 80–135 near the quoted point depending on which occupation calibration is right, and about 10 near the top of the range.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: Figs. 2d, 7d, 11c, Eq. (D5)
- **Would settle it:** resolving the calibration offset and quoting the ratio with its uncertainty.
- **Summary:** arithmetic holds but the factor depends on an unresolved 40% calibration offset

### B-04: equivalent squeezing above 20 dB

**Claim (verbatim).** "Equivalently, a single-mode squeezed state protocol would need to squeeze the initial state by more than 20 dB to achieve the same Fisher information" (p. 6)

**Check.** From Eq. (D11), 10 log10[F (nth+1/2)/2] with F of about 0.8 and nth = 300 gives 20.8 dB. With the lower calibration of A-02 the point used is at nth of about 210 and the figure is about 19 dB, below 20.

**Strongest reading.** About 19–21 dB, depending on the occupation calibration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: Figs. 2d, 7d, Eq. (D11)
- **Would settle it:** the calibration check of A-02.
- **Summary:** above 20 dB on the chosen calibration only

### B-05: ideal F = 16n against 4n for idler-only SU(1,1)

**Check.** A cat of size beta gives a fringe with F = 4 beta^2 = 16n; the SU(1,1) idler carries F = 4 sinh^2 r = 4n (Eq. F14). At large nth the signal mode adds nothing, so the factor of four stands there. The restriction to the idler is stated (App. F1).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** both expressions recomputed

### B-06: Gaussian probes are limited to sensitivity falling with nth

**Check.** At E = nth Theorem 1 gives 4/(2nth+1), the homodyne value, and at fixed squeezing it falls as 1/nth. Theorem 2's one-experiment quantum Fisher information, Eq. (E42), was checked numerically in a truncated Fock space at three (nth, r) points and agrees to better than 1e-6. The class excludes ancillas, as Definition 1 states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** limits and one closed form checked

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
