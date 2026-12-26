# Scrutiny, group D: Positive-bias results

### D-01: Frequency asymmetry

**Check.** z = (1372−490)/√686 ≈ 34, and the tail probability is far below 10⁻²⁰⁰. The exact p assumes independence (C-02), which affects the exponent, not the conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2(a)
- **Summary:** The split is about 34 standard deviations from one half; dependence between excursions could not plausibly remove it.

### D-02: Duration asymmetry

**Check.** With effective n = 402, D = 0.083-0.09 gives an asymptotic p of 0.003-0.008, consistent with 4.5×10⁻³. The plotted step line peaks at 0.083 ± 0.003, probably because it is drawn on a coarse time grid; worth stating. Exchangeability assumes independent excursions (C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)
- **Summary:** Size and p-value agree with a large-sample estimate; the plotted maximum reads 0.083, slightly below the quoted 0.09.

### D-03: Detection within 1% of the record

**Claim (verbatim).** "We detect a violation of detailed balance within the first 1% of the record" (Abstract; p. 4)

**Internal evidence.** 12.5 s is 0.65 % of 1915 s, with 19 nonzero excursions, consistent with the mean rate (18). For 19 trials, p < 10⁻³ needs at least 17 of one sign. The frequency asymmetry of the full record makes early detection expected (p+ ≈ 0.82).

**Literature.** Not needed.

**Alternatives.** Optional stopping: the paper flags it. With p+ ≈ 0.82 a fixed window of 1 % (about 27 nonzero excursions) would typically give p near 10⁻³ as well.

**Standard practice.** P-4: no equilibrium (zero-bias) trace is analysed, so the false-positive behaviour of the pipeline is not shown on data. This is a note.

**Strongest reading.** The claim as written, as a data requirement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4
- **Summary:** First crossing at 12.5 s of 1915 s; the text says these are not significance levels.

### D-04: Affinity value from excursions

**Check.** ln(2254/490) = 1.526; the standard error √(1/2254 + 1/490) = 0.050 gives [1.43, 1.62]. It assumes independence (C-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4
- **Summary:** Recomputed as 1.526; the interval matches the binomial standard error.

### D-05: Entropy-production value from excursions

**Check.** Recomputed 1.406 s⁻¹. The quoted conservative limit 1.21 s⁻¹ I reproduce only roughly (1.17-1.22 depending on how the limits are combined); the SM should give the formula.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4
- **Summary:** Recomputed: (2254−490)/1915 s × 1.526 = 1.406 s⁻¹.

### D-06: Closeness to the fitted generator

**Claim (verbatim).** "both bounds come close to the values of a generator fitted to the full trace, as expected when a single cycle dominates" (Abstract; p. 4)

**Internal evidence.** I recomputed from Eq. (S32): σΔt = 1.4715 s⁻¹, Amax(+1) = 1.568, ring edges 1.454 s⁻¹ (98.8 %). Ratios 1.526/1.568 = 0.97 and 1.406/1.472 = 0.955. The benchmarks carry no uncertainty at this bias.

**Literature.** Not needed.

**Alternatives.** The agreement is partly built in, since both sides come from the same jump counts (D-07), but n+/n− is not an edge count, so its agreement with the ring affinity is a real consistency check of Markov behaviour. The paper states that σΔt is not σ; its emulations show σΔt far below σ (mostly 5-30 %), so closeness to the fit says little about closeness to the device value.

**Standard practice.** P-2.

**Strongest reading.** The claim as written, about the fitted generator.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (S32), (S34)
- **Summary:** 97 % and 96 %; the ring carries 99 % of the fitted σ. The comparison is with the fit, not with the device.

### D-07: Independence of the benchmark

**Claim (verbatim).** "against Amax (+1) ≃ 1.57 (dashed), obtained independently from the generator fitted to the same trace" (Fig. 2 caption)

**Internal evidence.** With maximum-likelihood rates N_yx/τ_x and occupations τ_x/T, the fluxes are N_yx/T. The cycle affinity is then the sum of ln(N_forward/N_backward) over its edges, including the 1-3 edge whose imbalance equals (n+−n−). The method is different, the data and events are the same.

**Literature.** Not needed.

**Alternatives.** "Independently" may mean that the fit does not use Eq. (7); that reading supports the narrower statement.

**Standard practice.** P-10.

**Strongest reading.** Obtained by a different calculation from the same counts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (S31); p. 9 of SM
- **Would settle it:** Replace "independently", or benchmark on a separate record.
- **Summary:** The fit uses the same jump counts; Amax is a sum of log count ratios.

### D-08: Detection without reconstructing hidden dynamics

**Claim (verbatim).** "The violation of detailed balance is detected from a single visible state, a counting observable, and about 1% of the total trace, without reconstructing the hidden dynamics." (Conclusions)

**Internal evidence.** p. 4 states that the observer "needs no access to the left dot, but must resolve the right barrier" and that Q̂ is evaluated "from the reconstructed trajectory". Whether an electron left the right dot through the right barrier (to 00) or to the left dot (to 10) is distinguished here only by the left-dot occupation. Fig. 1's caption defines the events the same way ("while the left dot is empty"). SM App. 6 B also says the observer is emulated with access to the right dot and to that barrier. The conclusions drop this: they say an observer "monitors a single dot" and that the violation is found "without reconstructing the hidden dynamics", so the caveat stated earlier does not make the finding Minor.

**Literature.** Not needed.

**Alternatives.** A separate barrier current detector could give Q̂ without the left dot; none is used. No rate model is needed for the test, which is the narrower true statement.

**Standard practice.** P-18.

**Strongest reading.** Given a record that labels right-barrier crossings, the test needs no rate model of B and about 1 % of the trace.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4-5; Fig. 1(c)
- **Would settle it:** Run the test with an observable computable from right-dot occupation and a really available extra signal, or state that the result is an emulation using full-state information.
- **Summary:** The observable was computed from the full four-state reconstruction; an observer of the right dot alone cannot form it.

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
