# Group B: The QFI witness and its sum rule

### B-01: f_Q > m certifies (m+1)-partite entanglement for spin 1/2

**Check.** Hyllus et al. [36] give the bound for k-producible states and state that its violation proves (k+1)-particle entanglement [C-002]. For the generator sum_j (-1)^j S^z_j each term has spectral width 1 (eigenvalues +/-1/2), so f_Q > m means at least m+1 spins. Laurell et al. [41] write the same criterion as f_Q > 3n for the sum over three components [C-004], which equals a single-component f_Q > n. The paper's threshold agrees.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the published bound is applied with the right normalisation

### B-02: the QFI density is a sum rule over the dynamical response

**Check.** Hauke et al. [38] derive F_Q as a tanh-weighted integral of the dynamic susceptibility for a thermal state at any temperature [C-001]. The paper's Eq. (4) with S(q, omega) and tanh^2 follows from the fluctuation-dissipation theorem (SM Eq. 17-20), and the derivation in the SM is complete for single components at q = 0 and q = 1/2. A finite energy resolution gives a lower bound (for symmetric broadening, as the source assumes), so resolution works in the authors' favour [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the sum rule is the published one

### B-03: total-moment sum rule

**Check.** For S = 1/2, <(S^z)^2> = 1/4 per site, which equals S(S+1)/3 = (3/4)/3 = 1/4 (calculation). The integral over q from -1/2 to 1/2 and over all omega of the single-component S(q, omega) equals this by SM Eq. (19). The reference [84] was not opened; the statement is elementary.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** elementary and correctly stated

### B-04: logarithmic divergence of the QFI at the AF wave vector

**Check.** Menon et al. [98] find f_Q growing as (log(1/T))^(3/2) in the Heisenberg chain, with f_Q(T = 0.01 J) of about 5.9 [C-005]. "Diverges logarithmically" is loose (a power of a logarithm) but the sense is right.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** cited theory diverges as (log 1/T)^(3/2); loosely worded

### B-05: staggered correlations make q = QAF the sensitive witness

**Check.** For generic q the generator is split into cosine and sine parts (SM S6C), giving a normalisation of the bound that is unchanged (SM Eq. 25), so the bound is valid at every q and weaker in practice away from Q_AF. The attribution of the construction to [48] was not found in that source (C-010). The reference [99] (2026 arXiv) was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the construction in SM S6C is self-consistent; one attribution could not be matched

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02 (D-02)
- Registry changes made in this phase: none
