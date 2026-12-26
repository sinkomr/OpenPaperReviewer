# Group D: Accept region

### D-01: Loss leaves no trace

**Claim (verbatim).** "The output value x observed for this event is statistically identical to the output-value distribution of an event in which truly k−1 photons were incident and detected without loss; nothing in x retains any trace that this event was originally k photons." (p. 12)

**Internal evidence.** Under the model, p(x|k, m detected) = p(x|m), so no event-by-event rejection on x can separate a lost-photon event from a true m-photon event. This is the content of the abstract's "hardware-fixed floor". A source-side herald or a prior changes the posterior but not this statement.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** Pile-up or position dependence would break it; neither is examined.

**Standard practice.** Checklist items P-9 apply.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 12
- **Summary:** Under loss-then-response, x depends only on the detected number.

### D-02: Resolution errors convertible to erasures

**Claim (verbatim).** "resolution-driven misidentification can be converted into a heralded erasure by narrowing the accept region, trading generation rate for confidence." (Abstract, p. 1; Eqs. (8)-(12))

**Internal evidence.** Rejecting events near a boundary removes events whose likelihood ratio is near 1, which lowers the error among those kept. The conversion is partial (p. 14). This is the reject option of decision theory; Schapeler et al. demonstrate it on data [C-002] and Humphreys et al. plot a post-selected confidence [C-004]. The erasure-threshold context matches [C-009, C-010]. The label "generalizes unambiguous discrimination" (p. 10) is loose: with Gaussian tails no region is error-free.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** None for the qualitative statement.

**Standard practice.** Checklist items P-9, P-13 apply.

**Strongest reading.** As written, read as partial conversion.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. (8)-(12); C-002; C-004
- **Summary:** Rejecting ambiguous events lowers the conditional error at a cost in yield; long established.

### D-03: Which neighbour bounds tau

**Claim (verbatim).** "In the calibrated model where σn grows with n, the next-lower neighboring peak (n − 1) is always narrower than peak n itself, so raising τ too far causes the accept region on that side to vanish entirely at a finite τ ∗" (pp. 13-14)

**Internal evidence.** For Gaussians, ln[g_n/g_b] has x^2 coefficient 1/(2 sigma_b^2) - 1/(2 sigma_n^2). Against the narrower b = n-1 it is positive: the ratio grows without bound, so that condition alone can be met for any tau. Against the broader b = n+1 the ratio has a finite maximum, and above it no x qualifies. So the whole region empties at a finite tau because the n+1 ratio is bounded; the point where it empties is set by both neighbours, and lies on the lower side of mu_n. The half of the region toward n-1 does vanish at finite tau, but it does so toward either neighbour, whatever the widths.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** The paper's conclusion that the improvement is bounded by an optimum tau* (p. 16) stands; only the reason given is wrong.

**Standard practice.** Checklist items P-13 apply.

**Strongest reading.** A finite largest tau exists for every n with a broader upper neighbour.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (4), (8), p. 13
- **Would settle it:** Correct the text and give tau* per curve.
- **Summary:** A finite bound on tau follows from the broader upper neighbour, not from the narrower lower one as the text says.

### D-04: Stated rejection rule

**Claim (verbatim).** "any event that fails this condition against every neighboring candidate is rejected." (p. 12)

**Internal evidence.** An event midway between n and n+1 has g_n/g_(n-1) far above tau, so it does not fail against every neighbour and would not be rejected. That contradicts the next sentence, that the region contracts toward mu_a. The figures behave as if the rule were "fails against any neighbour".

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** No other reading changes the outcome.

**Standard practice.** Checklist items P-13 apply.

**Strongest reading.** The intended rule accepts a only if the ratio is at least tau against both neighbours.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 12, Fig. 4
- **Would settle it:** Replace "every" by "any".
- **Summary:** As worded, a boundary event passes against the far neighbour and is kept.

### D-05: C_n as delivered output quality

**Claim (verbatim).** "Cn (τ ) = Rn,n (τ ) , (12) Yn (τ ) which represents the quality of output an application actually receives" (p. 13)

**Internal evidence.** C_n = R_nn/sum_b R_nb is the chance that an accepted event from a true n input is labelled n. The quality of the output labelled n is R_nn p(n) / sum_a R_an(tau) p(a), which also includes loss and depends on the source. C_n omits both.

**Literature.** Humphreys et al. use p(n|s) with a prior for this purpose [C-004].

**Alternatives.** None: C_n and the posterior coincide only for a flat prior and a symmetric response.

**Standard practice.** Checklist items P-12 apply.

**Strongest reading.** C_n is the conditional correct-assignment probability of the detector's response for input n, without loss.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. (12); C-004
- **Would settle it:** Report the posterior for the accepted reports under a stated source.
- **Summary:** An application receives reports, not known inputs; C_n conditions on the true number.

### D-06: Confident generation rate

**Claim (verbatim).** "gives the number of confident reports of photon number n per unit time, the confident generation rate, Γn (τ ) = Rtrial × Yn (τ )" (p. 14, Eq. (13))

**Internal evidence.** Y_n is the acceptance probability given n photons at the detector. The number of accepted reports of n per second is R_trial x sum_a p(a) R_an(tau), with p after loss. With the paper's Eq. (14) and t = 4n = 64 (the value that maximises P(16) in the cited work [C-007]), normalised P(16) = 0.0149, so Eq. (13) overstates the rate by a factor of order 70.

**Literature.** [C-007] gives P(n) for this source.

**Alternatives.** No result depends on it: Fig. 5 (p. 15) plots yield, and no rate value is quoted.

**Standard practice.** Checklist items P-12 apply.

**Strongest reading.** R_trial x Y_n is the accepted rate if every trial delivers exactly n photons.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (13), (14); C-007
- **Would settle it:** Include p(a) in Eq. (13).
- **Summary:** The rate of reports of n omits the probability that the source delivers n.

### D-07: Curves end at an optimum

**Claim (verbatim).** "Each curve terminates at the optimum point τ ∗ beyond which raising τ no longer helps (star)." (Fig. 5 caption, p. 15)

**Internal evidence.** The legend inside Fig. 5 defines the star as a "knee" beyond which further narrowing buys negligible confidence; the caption defines it as the optimum tau* = argmax C_n. These differ. The 0.60 eV curve steepens into its end point (about 0.949 at yield 0.10), which a smooth interior maximum would not do.

**Literature.** No outside source is needed to judge this; it is checked from the paper itself.

**Alternatives.** The maximum could be a cusp where the region empties.

**Standard practice.** Checklist items P-7 apply.

**Strongest reading.** The curves stop at some chosen tau.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Plot C_n(tau) past the stars and give the criterion used.
- **Summary:** The in-figure legend calls the stars a knee, and the 0.6 eV curve is still rising at its end.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 1 Unsupported, 4 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
