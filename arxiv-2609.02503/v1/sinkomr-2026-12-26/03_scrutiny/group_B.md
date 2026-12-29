# Group B: Framework and fidelity definition

### B-01: Loss-then-response factorisation

**Check.** The factorisation is the usual loss-then-response model. The paper states the assumption. It would fail with dead time, pile-up or position dependence, none of which is tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds under the stated assumption that the response depends only on the detected number.

### B-02: Composition keeps the two error sources separate

**Claim (verbatim).** "by composing a resolution-driven confusion matrix, built directly from a detector's continuous energy response, with its conventional (efficiency-only) POVM, keeping the two origins of error structurally separate" (Abstract, p. 1; Eq. (6), p. 7)

**Internal evidence.** Eq. (6) is a valid product of two stochastic matrices. But the matrix called efficiency-only in the abstract is the measured Pexp, which p. 7 says also holds "small residual label errors". The paper calls them small; at k = 1 they are not. With eta = 0.99 and the quoted 1.61 % resolution error at n = 1 (p. 21), the composition would give F1 about 0.99 x 0.984 = 0.974. The reported value is 0.942, so Pexp(1|1) is about 0.957: a 3 percentage-point deficit that is neither efficiency loss nor the quoted resolution error, about twice the latter. If Pexp was fitted as an unbiased population estimate (p. 5), label errors in it are unexplained; if it contains misassignment, composing with R counts overlap twice.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** The deficit could be fit scatter, an effective efficiency below 99 %, dark or stray counts, or binning in the maximum-likelihood step. F1 < F2 = 0.951 (Fig. 7) suggests scatter or bias at the several-point level. The paper excludes none. Even the lower end of the efficiency range, 98.4 % [C-008], gives only about 0.968.

**Standard practice.** A tomography result would show Pexp against the binomial model with uncertainties (P-3, P-4).

**Strongest reading.** The two matrices can be written and multiplied separately; the measured one is not an efficiency-only matrix.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7, p. 20, p. 21, Fig. 7
- **Would settle it:** Publish Pexp with uncertainties beside the binomial matrix for the same eta, and recompute F_k with the binomial matrix in place of Pexp.
- **Summary:** The measured matrix holds errors beyond efficiency that at k = 1 exceed the quoted resolution error.

### B-03: F_k as heralding probability

**Claim (verbatim).** "recombining them into a single-shot fidelity that reports, directly, the probability of correctly heralding a given photon number." (Abstract, p. 1; Eq. (7), p. 9)

**Internal evidence.** Eq. (7) defines F_k = Pss(k|k), the probability of reporting k given k incident (pp. 7-9 say so). A heralding event conditions on the report. Its correctness is P(k|report k) = Pss(k|k) p(k) / sum_j Pss(k|j) p(j), which needs the source distribution p(j) and the whole row of the matrix. The paper gives a p(j) for the CV case (Eq. 14) and never uses it. Example with perfect resolution and a two-mode squeezed source, p(j) = (1-x) x^j: sum_j C(j,k) eta^k (1-eta)^(j-k) p(j) gives P(k|report k) = [1 - (1-eta) x]^(k+1). At eta = 0.99, k = 16, x = 0.5 this is 0.918, while eta^16 = 0.851. As x goes to 0 it goes to 1. With any upward misassignment it instead goes to 0 as x goes to 0, because k-1 photons become arbitrarily more likely than k.

**Literature.** Provaznik et al. take the heralded fidelity as <n|rho_S|n> of the conditioned state, which depends on the squeezing [C-001]. Humphreys et al. state that the quantity of interest is p(n|s), obtained with Bayes' theorem and a prior [C-004].

**Alternatives.** The abstract phrase can be read as the chance that a given k is heralded correctly, which is Eq. (7). The text excludes that reading: p. 9 calls F_k the reliability of a measurement heralding k, and p. 3 equates it with the heralded-state fidelity. With a flat prior the posterior is Pss(k|k) divided by the row sum, which equals Pss(k|k) only if that sum is 1; nothing makes it so.

**Standard practice.** Checklist items P-12 apply.

**Strongest reading.** F_k is the probability that a k-photon Fock input is reported as k.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Abstract, Eq. (7), Eq. (14); C-001; C-004
- **Would settle it:** Compute P(k|report k) for a stated source and compare with F_k; or restate the metric as a detection probability.
- **Summary:** F_k is P(report k | k incident); heralding correctness is P(k incident | report k), which depends on the source.

### B-04: Equality with conditional-state fidelity

**Claim (verbatim).** "The single-shot fidelity Fk defined here is numerically identical to the fidelity of the same conditional photon-number-state generation process" (Introduction, p. 3; Interim Summary, p. 16)

**Internal evidence.** No derivation is given. The counter-example under B-03 shows the two differ already for loss alone: 0.918 against 0.851.

**Literature.** [7] defines the conditioned state rho_S and F = <n|rho_S|n> for a two-mode squeezed resource; its curves trade fidelity against success probability by changing the squeezing [C-001]. It does plot p(n|n) for click arrays, but does not equate it with the state fidelity in general.

**Alternatives.** Equality would need a source that never emits other photon numbers, which is not conditional generation.

**Standard practice.** Checklist items P-12 apply.

**Strongest reading.** F_k is one factor in the Bayes expression for the heralded-state fidelity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: p. 3
- **Would settle it:** State the source for which equality is claimed and derive it.
- **Summary:** The cited work's conditional-state fidelity depends on the source squeezing and is a posterior.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: none
