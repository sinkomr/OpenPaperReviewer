# Phase 3: Group C, Longitudinal thermal conductivity

### C-01: Zero-field thermal conductivity enhancement

**Check.** Fig. 1(d) shows κxx/T rising from 0.30 at 6 K to 0.91 W K-2 m-1 at 2.05 K. The same ratio, 3.1, appears at H = 0 in Fig. S4.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(d)
- **Summary:** κxx/T triples between Tc and 2 K.

### C-02: Debye-Callaway description of the lattice channel

**Claim (verbatim).** "The fit yields a boundary mean free path ℓb = (0.9±0.1) mm, comparable to the physical cross-sectional dimensions of the crystal." (SM, Debye–Callaway model)

**Internal evidence.** A 1 × 0.15 mm cross-section has a Casimir length 2·sqrt(wt/π) = 0.44 mm. The prefactor Λ of Eq. (23) evaluates to 10.7 W m-1 K-1 with ΘD = 120 K; the standard Debye expression with 24 atoms per cell and the same ℓ gives 268, about 25 times more. So ℓb depends strongly on a convention that is not explained.

**Literature.** Ref. [44] was not opened; its normalization may differ.

**Alternatives.** Specular reflection can lengthen ℓ beyond the Casimir value.

**Standard practice.** State the sound velocity and atom count behind Λ (P-4).

**Strongest reading.** The model can reproduce κxx/T; ℓb is not established as a physical length.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (23); paper: SM synthesis (bar dimensions)
- **Would settle it:** The derivation of Λ and the sound velocity used.
- **Summary:** The fit reproduces the data, but ℓb is twice the Casimir length and the printed prefactor differs from the standard Debye one.

### C-03: Electronic channel fixed without free parameters

**Claim (verbatim).** "our normal-state transport and specific heat measurements completely determine the electronic thermal conductivity below Tc without free parameters." (p. 3; SM Eq. (18))

**Internal evidence.** Eq. (18) has no fitted number, but it takes as given which gap carries ch = 0.4 (the assignment sought later), two isotropic gaps, no interband scattering, and unchanged τ. The phonon part then absorbs the rest with fitted ℓb, Γph-e and Γd; at 2.1 K it is about 95% of the signal, so the data hardly test the electronic part.

**Literature.** BRT covers impurity-limited electronic conduction [C-001] (abstract).

**Alternatives.** Swapped assignment or a lifetime change below Tc would be absorbed by the phonon fit.

**Standard practice.** Show the fit quality with the assignment reversed (P-3).

**Strongest reading.** A consistent, not unique, decomposition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (18); paper: Fig. 1(d); C-001
- **Would settle it:** Refit with the gaps swapped and with τ(T) free; report whether χ² distinguishes them.
- **Summary:** It is parameter-free only inside a model whose band-gap pairing and constant lifetimes are assumed.

### C-04: Free band weight converges to the same value

**Claim (verbatim).** "if ch is instead left as an unconstrained fitting parameter in Eq. (18), fitting the zero-field thermal conductivity independently converges to the same hole weight" (SM, BRT model)

**Internal evidence.** No fitted ch, uncertainty or set of other free parameters is given. Electronic conduction at 2.1 K is about 0.05 of 0.91 W K-2 m-1, with three phonon parameters free.

**Literature.** None.

**Alternatives.** Degeneracy of ch with Γph-e.

**Standard practice.** Report the fit and its covariance (P-4).

**Strongest reading.** Not testable from the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SM; paper: Fig. 1(d)
- **Would settle it:** The free-ch fit with its uncertainty and parameter correlations.
- **Summary:** No value, uncertainty or fit is shown, and phonons dominate where the two bands differ.

### C-05: Field recovery argues against a large phonon background

**Claim (verbatim).** "attributing the low-temperature thermal conductivity to a two-band BQP channel rather than an unphysically large phonon background is independently corroborated by the rapid recovery of κxx (H) in the mixed state below 0.75Hc2" (p. 3; Fig. S4)

**Internal evidence.** Figs. 1(d) and S4 assign nearly all of κxx at 2.1 K and H = 0 to phonons (2.9 of 3.1 in units of κN). The sentence reads as the opposite for the low-temperature conductivity. What the minimum and rise in S4 show is that an electronic channel returns with field.

**Literature.** Not needed.

**Alternatives.** Field-dependent phonon scattering of another form.

**Standard practice.** Reword to the quantity meant.

**Strongest reading.** Quasiparticle conduction recovers in the mixed state.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d); paper: Fig. S4
- **Would settle it:** Statement of which fraction is meant.
- **Summary:** The recovery shows an electronic part that grows with field, while the zero-field low-temperature signal is still about 95% phonons in the paper's own model.

### C-06: Mixed-state profile corroborates the two-band split

**Claim (verbatim).** "this field-dependent constraint independently corroborates our zero-field two-band decomposition (ch = 0.4)." (SM, BRT model in the mixed state; Fig. S4)

**Internal evidence.** Eq. (19) with a free vortex parameter z and c̃h = 0.5 follows the data up to 0.7 Hc2. The text says the blue curve attributes all electronic heat to the larger gap, but Fig. S4 uses 12.1 K, the single-gap specific-heat value. The paper calls the substitution phenomenological.

**Literature.** The 1/(1+zH) form is used in [C-011].

**Alternatives.** Other combinations of z and c̃h; an anisotropic gap.

**Standard practice.** Give z, its uncertainty and the allowed range of c̃h (P-4).

**Strongest reading.** The profile is compatible with a mixed electronic channel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4; paper: Eq. (19)
- **Would settle it:** Fit ranges of c̃h and z, and the 13.0 K curve.
- **Summary:** The curve uses weight 0.5 not 0.4, a 12.1 K comparison gap not 13.0 K, a fitted phonon parameter and a stated phenomenological gap suppression.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
