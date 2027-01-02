# Group C: Dressing

### C-01: Tunable dressing investigated in a three-element system

**Claim (verbatim).** "Here, we experimentally and analytically investigate a transmon-transmon-bus system where the computational states dressing is tunable over a broad range." (Abstract)

**Internal evidence.** Spectroscopy (Figs. 2, 3) tunes C across the bus, and the fitted model gives D from about 1% to about 50% (Fig. 4a). D itself is inferred through the model, not measured; 'analytically' refers to what are numerical diagonalisations.

**Literature.** Tunable hybridisation with a coupler is established [C-002, C-003].

**Alternatives.** D could differ if the fitted couplings were wrong; at large detuning D scales as g squared, so a 1% error in gC-bus moves D by about 2%.

**Standard practice.** A direct probe of the participation (for example mode lifetimes against C bias [C-002]) would be a second line of evidence (P-10); it is not required for this claim.

**Strongest reading.** A device in which the model-inferred dressing is tunable from about 1% to 50%.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2-4
- **Summary:** Tunability follows from measured mode frequencies and the fitted model.

### C-02: Three estimation methods

**Check.** Sec. III defines and applies the three methods; my reimplementation of the Hamiltonians reproduces their behaviour. No code or data are provided (P-1, P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The three methods are defined and applied.

### C-03: What the full-method D counts

**Claim (verbatim).** "Because the interaction is symmetric, this is equivalent to estimating the contribution of |g, e, 0⟩ to the dressed computational states |Q⟩ and |bus⟩." (Sec. III, p.5)

**Internal evidence.** For the non-computational eigenstate |C>, 1 - |<g,e,0|C>|^2 = |<e,g,0|C>|^2 + |<g,g,1|C>|^2, and by orthonormality this equals the g,e,0 weight summed over the other two eigenstates. So the identity holds by unitarity (not by symmetry of the interaction) and only for the sum over both computational states. My 3x3 model with the paper's couplings: at fU = 4.2606 the sum is 30.5%, split 24.5% and 6.0% between the two states; at 4.40 GHz it is 1.04%, split 0.95% and 0.09%. Type 2 and 3 are defined for a single mode |bus> (the paper says so for type 2) and contain no gQ-C term.

**Literature.** Participation ratios of a hybridised mode are defined per eigenstate [C-002]; at large detuning they reduce to (g/Delta)^2 [C-003].

**Alternatives.** One could define D as the total over the two-state subspace; that is a legitimate definition if stated, but the per-state values are then not D.

**Standard practice.** P-19: state whether D is per state or summed.

**Strongest reading.** D(full) is the total non-computational weight shared by the two computational states.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p.5; Eq. (5)
- **Would settle it:** Report the two per-state weights.
- **Summary:** Holds for the sum over |Q> and |bus>, by unitarity; individual states carry very unequal shares.

### C-04: Full-method value 31%

**Check.** Fig. 4a gives 31.5% at fU = 4.261 GHz and my model 30.5% at 4.2606; solving Eq. (4)'s three-mode form for the three frequencies quoted on p.4-5 with the quoted couplings gives 31.0%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced to about 1 point.

### C-05: Effective-mode value 49%

**Check.** Fig. 4a gives 48.2% at fU = 4.261. The value cannot be recomputed from the numbers in the text: with fC = 4.261 and fbus + geff(Q-bus) = 4.233172 GHz the splitting is 27.8 MHz, below 2 gC-bus = 29.35 MHz, so Eq. (6) with gC-bus = 14.675 MHz has no real solution (49% needs a coupling of about 13.9 MHz, and the value used is not stated). With eigenfrequencies from my linear model instead of the quoted ones the result is 44% or no solution, depending on the sign of gQ-bus. The value is very steep here (the curve begins at 50% at 4.2608), so two digits are not meaningful without uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Agrees with the plotted curve, but does not follow from the quoted frequencies with gC-bus; very sensitive to inputs.

### C-06: Unperturbed-mode value 26%

**Check.** Fig. 4a gives 27.0% at 4.261, and my model with the Q-resonant frequencies 25.8%. The quoted fC = 4.261 and fbus = 4.229 GHz with gC-bus = 14.675 MHz give 30%; 26% needs about 14.0 MHz, or the model's own upper-mode frequency (about 4.262 GHz).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced with model frequencies; the rounded values in the text give 30%.

### C-07: Range of D from the full method

**Claim (verbatim).** "the dressing D of the computational states |Q⟩ and |L⟩ by the non-computational state associated with |U⟩ increases from 1% at fU ≈ 4.4 GHz to 50% at fU = fUc ≈ 4.252 GHz." (Sec. III, p.5)

**Internal evidence.** Fig. 4a: 1% at 4.400 GHz, maximum 51% near 4.2527 GHz, 1% at 4.240 GHz. My model: 1.04% at 4.40 and 48.5% at bare resonance. 'The dressing D of the states' is the sum over both computational states (C-03).

**Literature.** Two-mode mixing: D about (gC-bus/Delta)^2 (1 + (gQ-C/gC-bus)^2) = (14.675/161)^2 x 1.29 = 1.07% at 4.40 GHz [C-003].

**Alternatives.** Model dependence only; no independent measurement of D.

**Standard practice.** Uncertainties on D are not given (P-3).

**Strongest reading.** The summed weight runs from about 1% to about 50% as C is tuned across the bus.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a; Eq. (5); C-003
- **Summary:** Reproduced from the paper's parameters and Fig. 4a.

### C-08: Low-frequency end of the range

**Check.** At fU = 4.238 GHz (the bus frequency) the coupler is infinitely detuned and D tends to 0. Fig. 4a and the two-mode estimate (fU - fbus = D x Delta, giving about 4.2395 GHz at 1%) put 1% at 4.240 GHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** 1% is reached at about 4.240 GHz, not 4.238.

## Group C summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
