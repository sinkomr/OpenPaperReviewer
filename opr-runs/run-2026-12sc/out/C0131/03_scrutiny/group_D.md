# Group D: Disorder and quasiparticles

### D-01: Disorder cannot lower a long-array threshold

**Check.** ℓ⋆ ≈ 87, ω⋆ ≈ 18 µeV and 2.2ω⋆N/ℓ⋆ ≈ 380 µV reproduce. A threshold growing with length under strong disorder is reported in [C-003] and [C-006], and observed in chains [C-002]. The statement is about a configuration average; the tail argument is D-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4; C-002; C-003
- **Summary:** Length scaling of the disordered threshold is established.

### D-02: Simulated average threshold and width

**Claim (verbatim).** "yielding an average threshold voltage Vth ≈ 382 µV with the quoted array’s parameters. However, we uncover a substantial width of the threshold distribution function" (p. 4)

**Internal evidence.** The formulas give 376 µV and a width of 78 µeV, matching the quoted values, but their prefactors are attributed to simulations listed as "in progress".

**Literature.** [C-003] gives the scaling; the prefactors could not be checked.

**Alternatives.** Not applicable.

**Standard practice.** Describe the simulations or make them available (P-1).

**Strongest reading.** A disordered threshold of several hundred µV is expected from scaling; the prefactors are unverified.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; ref. [27]; C-003
- **Would settle it:** Release the simulation method and results.
- **Summary:** Prefactors rest on unpublished work.

### D-03: Measurement picks the low tail

**Claim (verbatim).** "We may conjecture that in case disorder is present, the current measurement setup would preferentially select the “distribution tail” configurations corresponding to a lower threshold." (p. 4–5)

**Internal evidence.** With the paper's mean 382 µV and width 78 µeV, 87 µV lies 3.8 standard deviations low. For a Gaussian, which is this review's assumption, that fraction is below 1 in 10^4. No switching statistics or time dependence are shown.

**Literature.** None cited.

**Alternatives.** Disorder weaker than maximal, smaller λ, different Cg, or thermal and noise-assisted escape.

**Standard practice.** Repeated sweeps and a threshold histogram (P-7).

**Strongest reading.** A conjecture, offered as such.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4–5
- **Would settle it:** Long-time switching statistics.
- **Summary:** No evidence, and the required tail is very far out.

### D-04: Quasiparticles in the leads

**Check.** Saira et al. report a residual quasiparticle density below 0.033 µm^-3 even with traps and shielding [C-007], and Cole et al. treat nonequilibrium quasiparticles in arrays [C-004]. The density in this device is not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-007; C-004
- **Summary:** Presence of some excess quasiparticles is well established.

### D-05: Dilute condition up to 200 mK

**Claim (verbatim).** "we find that the inter-soliton distance exceeds their size at at temperatures below 200 mK – a necessary condition for Eq. (15) to hold." (p. 5)

**Internal evidence.** The condition is xqp ≪ δ/(2Δℓs) = 1.9 neV/(2 × 200 µeV × 12) = 3.9×10^-7. The stated equilibrium formula gives 6.7×10^-6 at 200 mK, 17 times above the limit; equality falls near 162 mK.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Recompute (P-12).

**Strongest reading.** The equilibrium condition holds well below about 160 mK, which covers the fitted data (≤143 mK) with a smaller margin near the top. Excess quasiparticles add to this and are unmeasured.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Correct the temperature and bound xqp.
- **Summary:** The paper's own formula gives about 160 mK.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02, D-03, D-04, D-05
- Registry changes made in this phase: none
