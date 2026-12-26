# Scrutiny, group A: Framework and prior work

### A-01: A new inference paradigm

**Claim (verbatim).** "We introduce an inference paradigm, where an observer resolves a single region of a Markov jump process and treats the rest as a black box" (Abstract)

**Internal evidence.** The paper defines excursions between returns to region A and keeps the pair (q, t). It calls this "a complementary inference paradigm" cites [19] under waiting-time distributions and "Markovian events", and cites [38] there, for affinity bounds and for coarse-grained entropy production over a single excursion. It does not say which of its results follow from either.

**Literature.** C-001 (the paper's Ref. [19]) cuts a stationary trajectory into snippets that begin and end at Markovian events, allows any additional observation O inside a snippet, and proves an entropy-production lower bound from forward and reversed snippet statistics. An excursion from a single visible state is such a snippet with O = (q, t). C-002 (Ref. [38]) bounds the log-ratio of snippet probabilities by the extrema of the microscopic log-ratio and derives a hidden-cycle affinity bound from it (its Appendix B).

**Alternatives.** The counting-observable projection may be read as a distinct data type. It is a coarse-graining of the snippet observation, so the estimator inherits the snippet bound through the log-sum inequality. The affinity bound under Condition 2 is not obtained this way, because the supremum of the path log-ratio at fixed q is unbounded when B has internal cycles; the spanning-tree proof there is an addition (B-02).

**Standard practice.** P-16: a new estimator should be stated relative to the existing one it specializes. The text does not say that Eq. (7) follows from Ref. [19].

**Strongest reading.** Within the snippet framework, the paper studies the reduction of each excursion to a counting observable and duration, and gives a detailed-balance test, an estimator and an affinity bound that holds for any topology of B when the observable counts only boundary jumps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 1, introduction; C-001; C-002
- **Would settle it:** A statement of which of Eqs. (3), (5), (7) follow from Refs. [19] and [38] and which do not.
- **Summary:** The data reduction to (q, t) and a topology-free affinity bound are new as far as checked, but the framework is a case of the earlier snippet framework.

### A-02: Recovery of part of the visible-transition bound

**Claim (verbatim).** "First, it recovers part of the visible-transition bound of Refs. [17, 18] as a particular case" (p. 3, Entropy production bound)

**Internal evidence.** I checked it. Let P01, P10, P11 be the probabilities that an excursion returns, leaves, or does both through the edge, and P00 neither. Rates of ++ and −− pairs are K(P01+P11)P01/(1−P00) and K(P10+P11)P10/(1−P00). Then σ_frequency = [rate(++) − rate(−−)] ln(P01/P10) = K(P01−P10) ln(P01/P10) = σ̂exc.

**Literature.** C-004 states that only the statistics of repeated transitions ++ and −− contribute to the visible estimator, matching the derivation.

**Alternatives.** None relevant for an algebraic identity.

**Standard practice.** P-16: done for this special case.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3; C-004; C-003
- **Summary:** For one visible edge and A at one end, the excursion expression equals the frequency part of the transition-based estimator.

### A-03: Faster accumulation of samples

**Check.** From Eq. (S32) and n± I obtain about 1994 (++) and 230 (−−) pairs in 1915 s against 2744 excursions with q ≠ 0, a factor of 1.2 for the same point estimate. The claim is hedged by topology.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3; paper: Eq. (S32)
- **Summary:** Hedged claim; the paper's own counts give 2744 nonzero excursions against about 2220 repeated-transition pairs.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
