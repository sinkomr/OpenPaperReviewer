# Scrutiny, group C: Regime, processing and validity of the bounds

### C-01: Cotunneling regime

**Claim (verbatim).** "We apply all three results to a time trace showing the charge occupation of a double quantum dot in a cotunneling regime." (Abstract)

**Internal evidence.** The paper says (11) is never occupied and enters only virtually. The fitted generator has all pairs connected, for example (00)↔(20) (about 29 and 21 jumps in 1915 s at 0.855 V). With escape rates of 10-26 s⁻¹ and single-sample visits (below about 34 ms) discarded, a visit at 11.6 s⁻¹ is that short with probability 1−exp(−11.6×0.034) ≈ 0.33, so two sequential steps can be recorded as one. The inference results do not depend on the regime.

**Literature.** No source is cited for this device being in that regime; [59]-[65] are general cotunneling works, not opened.

**Alternatives.** Missed intermediate states (C-006); sequential tunneling only.

**Standard practice.** P-5: a stability diagram and coupling estimates would be expected.

**Strongest reading.** The trace shows four charge levels with transitions between all pairs after processing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; Eq. (S32)
- **Would settle it:** Stability diagram, tunnel couplings, and the two-step-jump rate expected from missed events.
- **Summary:** No stability diagram, bias or coupling dependence is shown, and apparent two-step jumps can come from missed intermediates.

### C-02: Renewal and independence after processing

**Claim (verbatim).** "every sampled visit to A is a renewal point, so sampled excursions, including those merged by a missed return, remain i.i.d." (p. 5; SM App. 6)

**Internal evidence.** If each sample revealed the state at an instant, the samples would form a Markov chain and visits to 3 would be renewal points. Here samples average the signal, are classified with noise, and single-sample visits are removed (rule depends on neighbours). A sample labelled 3 need not be a visit to state 3, so the labels are a hidden-Markov output. The paper's own SM says a jump sample can be read as a level never visited. The bootstrap, permutation and binomial tests rest on independence.

**Literature.** C-006 shows that finite-bandwidth detection makes the observed process non-Poissonian and warns about correlations and full counting statistics. C-001 treats Markovianity of the cutting events as something to be checked operationally.

**Alternatives.** Weak dependence that leaves the intervals nearly unchanged is plausible, and nothing in the paper measures it.

**Standard practice.** P-14: test whether successive (q, t) are independent.

**Strongest reading.** For instantaneous noiseless sampling, excursions are i.i.d.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SM App. 6; C-006
- **Would settle it:** Autocorrelation of q and t across successive excursions, and intervals from a block bootstrap, on the measured traces.
- **Summary:** True for exact state samples, not shown for noisy, averaged and filtered labels; no serial-correlation test is reported.

### C-03: Entropy bound for the processed trajectory

**Claim (verbatim).** "All three steps commute with time reversal, so the bounds hold for the processed trajectory, and σ̂exc and σ∆t are compared on the same footing." (p. 5)

**Internal evidence.** Data processing gives D_KL(processed || reversed) ≤ σ t for the whole trajectory. Reducing that to K D_KL(P(q)||P(−q)) uses independent excursions. In Fig. S3 the excursion values lie below exact σ in all ten cases, mostly far below.

**Literature.** Not needed beyond C-02.

**Alternatives.** The measured value may well be below σ; the margin in the emulations is large.

**Standard practice.** P-17.

**Strongest reading.** σ̂exc ≤ σ for instantaneous sampling, and empirically in ten emulated records.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 5; Fig. S3
- **Would settle it:** Test independence (C-02), or prove the bound for the hidden-Markov output.
- **Summary:** Holds for ideal sampling and in ten emulations; the general step from trajectory to excursion bound needs the unshown independence, and fails for the affinity bound (C-04).

### C-04: Affinity bound under sampling

**Claim (verbatim).** "The bounds therefore survive finite sampling, measurement noise and the assignment of the signal to states, none of which enters their derivation." (SM App. 6 D)

**Internal evidence.** App. 6 D adds that the estimators "stay below the exact values in any network". Counterexample (columns = initial state, s⁻¹; diagonal = minus column sum): off-diagonal rows (·, 5.91, 0.59, 16.77), (11.84, ·, 2.41, 30.13), (0.66, 1.18, ·, 29.35), (4.85, 0.08, 0.01, ·). It meets the SM's data-like ranges for rates, escape rates and occupations. Cycles crossing 1→3 have largest affinity 0.131. With A = {3} and q = +1 for 1→3 as in the main text (in this network the true net current runs 3→1, so it does not follow the orientation rule of the SM's emulations), the continuous limit gives ln P(+1)/P(−1) = −0.63; instantaneous noiseless sampling at 17.2 ms, computed from exp(WΔt), gives +0.292. A second network outside the ranges gives 0.663 against 0.528: rows (·, 1.24, 1.19, 18.56), (11.26, ·, 19.85, 28.94), (1.81, 1.96, ·, 29.16), (34.68, 1.16, 1.56, ·). In three random draws of 20000 data-like networks, taking q = +1 as the sampled majority, 8 to 13 violated the bound, all at sampled log-ratios below 0.5. With q = +1 oriented along the true net current, as in the emulations, I found none in 20000. Neither example exceeds the network's largest affinity over all cycles; it is the bound by Amax(q) in Eq. (5) that fails. The proof needs the excursion paths of the true network, so sampling does enter. The sentence on p. 5 ("so the bounds hold") says the same.

**Literature.** C-006: finite bandwidth changes the observed transition statistics.

**Alternatives.** The paper might mean only σ̂exc; the plural and App. 6 D ("for Amax and for σ") include the affinity bound. Violations found are at small log-ratios, so the measured 1.53 may still be a lower bound.

**Standard practice.** P-17: a bound applied to sampled data needs a proof or a stated regime.

**Strongest reading.** In the ten emulations the sampled log-ratio stays below the true Amax(+1).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM App. 6 D; C-006
- **Would settle it:** A proof for sampled chains, or an explicit range of rates×Δt in which the bound holds.
- **Summary:** With ideal sampling at 17.2 ms, a network inside the SM's data-like ranges gives ln P+/P− = 0.292 above its true Amax(+1) = 0.131.

### C-05: Insensitivity to processing choices

**Claim (verbatim).** "Absolute values depend on these choices, whereas the near-saturation and the asymmetries reported above do not [46]." (p. 5)

**Internal evidence.** I searched the SM. App. 6 describes one procedure (threshold of 4.5 σ for level 4, single-sample filter, nearest-level rule) and emulations run with that same procedure. No alternative threshold, filter or assignment is applied to the measured traces; the Baum-Welch fit of App. 6 D, a different route from signal to rates, is run on emulations only.

**Literature.** Not needed.

**Alternatives.** The analysis code may contain such a study; it was not opened, and the paper's text cites the SM.

**Standard practice.** P-7: show n±, the ratio and σ̂ for several filter lengths and thresholds.

**Strongest reading.** The values reported hold for the one procedure described.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM App. 6
- **Would settle it:** A table of the positive- and negative-bias results under varied filter length, level-4 threshold and assignment method.
- **Summary:** The SM contains no analysis in which any processing choice is varied.

### C-06: What the excursion side requires

**Claim (verbatim).** "Those quantities require only a rule to decide at each instant in time whether the system occupies the resolved region A or not." (SM App. 6)

**Internal evidence.** The observable counts 1→3 and 3→1 only. A rule that only says whether the system is in A cannot separate 3→1 from 3→2 or 3→4. The main text says so ("must resolve the right barrier. Here we evaluate Q̂ from the reconstructed trajectory"), and SM App. 6 B says "we emulate that the observer has access only to the right dot, and to the barrier through which an electron enters or leaves it". The sentence judged here omits that second access.

**Literature.** Not needed.

**Alternatives.** A current detector on the right barrier would supply the information; no such signal was measured.

**Standard practice.** P-18.

**Strongest reading.** The excursion quantities need A-membership plus the identity of the boundary edge crossed.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4-5; Fig. 1(c)
- **Would settle it:** Correct the sentence and state the extra channel an observer would need.
- **Summary:** Q̂ needs to know whether each jump into or out of state 3 involved state 1, 2 or 4.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
