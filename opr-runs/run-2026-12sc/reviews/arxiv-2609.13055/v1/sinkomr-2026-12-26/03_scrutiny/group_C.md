# Scrutiny, group C: Parametric rates and design

### C-01: Scaling exponents of the figures of merit

**Check.** α·η^k with η ∝ (ωq/α)^0.61 gives exponents (−0.83, 1.83), (−0.22, 1.22) and (0.39, 0.61) for k = 3, 2, 1, as tabulated. The three rates also recompute from the stated inputs: 3.06, 1.08 and 12.74 MHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** exponents follow algebraically

### C-02: Estimated maximum rates

**Claim (verbatim).** "We also estimate the maximum interaction rates for a typical coupler design assuming reasonable values for the frequency (ωq /2π = 5 GHz)" (Sec. IV, p. 7, Table I; abstract)

**Internal evidence.** Table I uses ηmax = 0.1 γ^0.61. The paper's experimental fit at Ωd = 0.35 is log ηmax = 0.59 log γ − 0.80, and the MBC fit has c = −0.75 (prefactor 0.18). At γ = 33.3 the printed experimental fit gives ηmax ≈ 1.25 against 0.85 (the measured points at γ = 32 and 36 are 1.28 and 1.33), so the iSWAP, single-mode and Fock-state entries would be about 2.2, 3.2 and 1.5 times larger. All 14 measured thresholds lie 1.25–1.65 times above 0.1γ^0.61. Fig. 4c reaches a prefactor near 0.1 only around Ωd ≈ 0.8. No drive frequency, range or uncertainty is given with the table, and no gate rate was measured.

**Literature.** The interaction terms are leading-order forms; [C-005] gives the Bessel-function corrections, which are a few percent at these values.

**Alternatives.** The conclusion says beamsplitter rates differ by a factor of a few with drive frequency, but Table I is not tied to any frequency. The 0.1 may be a deliberate conservative value; the text calls it an approximation and the column a maximum.

**Standard practice.** A design estimate would give the value with its frequency dependence (P-2).

**Strongest reading.** The table is an order-of-magnitude, conservative estimate. The maximum rates at a given drive frequency can be several times higher according to the paper's own thresholds.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b intercept, Fig. 4c, Table I
- **Would settle it:** State the Ωd for the prefactor, or give rates for the range of Fig. 4c.
- **Summary:** prefactor 0.1 is below the paper's own 0.16 at Ωd = 0.35; rates depend on drive frequency by factors not stated

### C-03: Stark shift at threshold

**Claim (verbatim).** "The Stark shift at the ηmax point is −2αηmax2 ≈ −2αγ/16 ≈ ωq /8, which is independent of anharmonicity and is a fixed fraction of the qubit frequency." (Sec. IV, p. 7)

**Internal evidence.** The middle step sets ηmax² = γ/16, that is ηmax = nzpf, which Sec. IV (p. 6) offers as a close approximation to the measured trend. The measured Fig. 4a points give 2αηmax² = 2η²ωq/γ between ωq/16 and ωq/7 (median about ωq/10), so ωq/8 is a fair rough figure at Ωd = 0.35. It is not exactly independent of α: the fitted law gives 2αηmax² ∝ γ^0.18–0.22. With the 0.1γ^0.61 of Table I it would be only 0.035–0.065 ωq.

**Literature.** Not applicable.

**Alternatives.** The '≈' signals an nzpf-based estimate.

**Standard practice.** Use one threshold law throughout (P-6).

**Strongest reading.** At Ωd = 0.35 the shift at threshold is of order ωq/10, within about a factor of two of ωq/8, and depends weakly on α. At other drive frequencies it is lower.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV p. 6, Fig. 4a-c
- **Would settle it:** State the drive frequency and the spread of the shift computed from the thresholds.
- **Summary:** an nzpf estimate that the measured thresholds match to within about a factor of two; not exactly independent of α

### C-04: Insensitivity to anharmonicity

**Claim (verbatim).** "the rate limits on commonly used beamsplitter/i SWAP gates are relatively insensitive to coupler anharmonicity" (Sec. I, p. 2; Sec. IV, p. 7)

**Internal evidence.** At fixed ωq the figure of merit goes as γ^0.22, a factor of 1.84 over γ = 13–208. With the experimental exponent 0.59 the power is 0.18, and with 0.63 it is 0.26.

**Literature.** [C-005] gives Bessel-function amplitudes. With argument 4η/sqrt(γ), the leading factor J2 stays within about 11% of its quadratic form for η below the thresholds here, so truncation does not change the conclusion.

**Alternatives.** Frequency-dependent hybridization factors or resonances could add dependence on α in a real circuit.

**Standard practice.** No gate was operated (P-5); the claim is a model inference.

**Strongest reading.** Within this model and γ range, yes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** α^−0.22 gives less than a factor of two over the studied γ range

### C-05: Insensitivity to drive frequency

**Claim (verbatim).** "This suggests that parametrically actuated two-qubit gates should be quite insensitive to both drive frequency and anharmonicity" (Sec. IV, p. 7; also Sec. I, p. 2)

**Internal evidence.** The beamsplitter rate is proportional to αη². Fig. 4c's main band falls from about 0.18 to about 0.09–0.1 between Ωd = 0.33 and 0.9, so the chaos-limited rate varies by about a factor of three to four across the range, and by about two over Ωd = 0.35–0.7. The conclusion (p. 8) states exactly this: 'only a factor of a few difference in chaos-limited gate rates', with an advantage for lower drive frequency and anharmonicity. The deeper dips near subharmonics are resonances that Sec. II says can be passed with steep or chirped pulses.

**Literature.** Not applicable.

**Alternatives.** 'Quite insensitive' means a factor of a few, as the paper says.

**Standard practice.** Give the frequency dependence with the estimate (P-2).

**Strongest reading.** The claim as the paper quantifies it: rates vary by a factor of a few with drive frequency and less with anharmonicity.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a factor of a few with drive frequency, which the conclusion states

### C-06: Ten-fold rate needs five orders in α

**Claim (verbatim).** "a ten-fold rate increase would require the anharmonicity −α be reduced by approximately five orders of magnitude, while keeping the coupler frequency constant" (Sec. IV, p. 7)

**Internal evidence.** 10^(1/0.22) = 3.5e4, about 4.5 orders of magnitude. The power law was checked over γ = 13–208 only, and at large γ the Bessel factor [C-005] and other limits enter.

**Literature.** See [C-005].

**Alternatives.** Meant as an illustration of weak dependence.

**Standard practice.** Mark extrapolations.

**Strongest reading.** Within the tested range a rate change of less than two comes from α; the ten-fold figure is an illustration, not a result.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** Remove or qualify the extrapolation.
- **Summary:** arithmetic gives 4.5 orders, far outside where the power law was tested

### C-07: Which processes favour which anharmonicity

**Check.** The exponent of α is +0.39 for the η-linear process and negative for η² and η³, for any threshold exponent between 0.5 and 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** follows from the sign of the exponent

### C-08: Higher coupler frequency raises rates

**Check.** At fixed γ and Ωd the threshold η is fixed and α = ωq/γ to leading order, so α f(η) scales with ωq. This holds with Bessel-function forms too, at fixed hybridization g/Δ.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** dimensional analysis at fixed γ

### C-09: Fidelity roughly independent of frequency

**Check.** With rate ∝ ωq and T1 = Qint/ωq the product is independent of ωq. It is stated as an expectation and assumes a frequency-independent Qint as the limit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** rate times coherence time is constant at fixed Q

### C-10: Bessel rates keep the frequency scaling

**Check.** The Bessel arguments depend only on η and γ, so at fixed γ the rates scale with ωq [C-005]. The supplement was not available and is not needed for this step.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** holds by the same dimensional argument as C-08

### C-11: No gate-speed roll-over in the data

**Claim (verbatim).** "One limit which we did not observe in our data is a roll-over in gate speed due the Bessel-function behavior" (Conclusion, p. 9)

**Internal evidence.** The data are ground-state populations and thresholds. No parametric rate against drive amplitude is shown.

**Literature.** Not applicable.

**Alternatives.** The sentence may mean that the model predicts no roll-over below threshold.

**Standard practice.** Rate-versus-amplitude data would be needed (P-5).

**Strongest reading.** The data could not have shown a roll-over; the model argument is C-12.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Secs. III–IV
- **Would settle it:** Beamsplitter or subharmonic rate against η up to threshold.
- **Summary:** no gate speed or parametric rate was measured

### C-12: Chaos comes before the roll-over

**Check.** The classical phase excursion 4η/sqrt(γ) is about 0.7–1.1 rad at the measured thresholds, where J2 is within about 11% of its quadratic form and still rising [C-005]. The paper states this as a belief.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** phase excursion at threshold stays near 1 rad

### C-13: Upper limit of ωq/20

**Claim (verbatim).** "Our figure of merit establishes an upper-limit on the i SWAP/beamsplitter rate of around ωq /20." (Conclusion, p. 9)

**Internal evidence.** The figure of merit αηmax² omits (g/Δ)², which is below 1, so it does bound the rate (loosely: the Table I rate at g/Δ = 0.1 is 1.08 MHz). Its value η²ωq/γ from the measured Fig. 4a points is ωq/32 to ωq/14, centred near ωq/20; nzpf gives ωq/16. The MBC curve gives up to about ωq/12, and Table I's 0.1γ^0.61 gives ωq/57 to ωq/31. The paper does not show the derivation or name the drive frequency.

**Literature.** Not applicable.

**Alternatives.** 'Around' allows the factor of two between data sets and drive frequencies.

**Standard practice.** Derive the number and say what it bounds (P-6).

**Strongest reading.** As an order-of-magnitude ceiling at sub-resonant drive near Ωd = 0.35, the claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** measured thresholds give αηmax² of ωq/32 to ωq/14; the derivation is not shown

### C-14: Ceiling for other couplers

**Claim (verbatim).** "we might expect other couplers to be limited to no more than a factor of a few to ten times better than the simple, robust, and yet surprisingly performant transmon." (Conclusion, p. 9)

**Internal evidence.** The argument posits that a rate cannot exceed ωq; no other coupler is studied.

**Literature.** No source is offered.

**Alternatives.** Couplers with different nonlinearity and hybridization need not share the figure of merit.

**Standard practice.** Analysis of at least one other coupler.

**Strongest reading.** A speculation, which the wording partly signals.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** Threshold and figure of merit computed for another coupler.
- **Summary:** rests on a posited bound and no analysis of other couplers

### C-15: Coupler frequency is the main lever

**Check.** At fixed hybridization, the anharmonicity dependence is weak for two-mode processes (C-04) and frequency scaling is linear (C-08). Drive frequency gives at most about four (C-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** within the transmon model the other dependences are weak

## Group C summary

- Verdicts: 10 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
