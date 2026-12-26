# Group E: junction length

### E-01: effective coherence length and velocity

**Claim (verbatim).** "we obtain an effective coherence length ξeff ≃ 5.4 µm and Fermi velocity vF,eff = ∆ξeff/ℏ ≃ 1.5 × 106 m/s." (p. 5)

**Internal evidence.** Arithmetic: 270 nm / 0.05 = 5.4 µm; 2π × 43 GHz × 5.4 µm = 1.46e6 m/s. ℓ has no uncertainty; the three fits of Fig. S4 give 0.035 to 0.051, so ξ ranges over at least 5.3 to 7.7 µm. The fit also frees an overall scale EJ,scale/h = 47.64 GHz, 11% above Δ/h = 43 GHz, although the model has EJ,scale = Δ (supp. p. 10 says so). ℓ and the scale can compensate. The device paper gives about 200 nm for the etched segment [C-006], against 270 nm from SEM here.

**Literature.** The model is that of [C-002]; its Eqs. B.11-B.12 with RR = 0 reduce to Eq. 45, and the ℓ = 0 limit gives Eq. 2 (checked).

**Alternatives.** The small ℓ may absorb other model error.

**Standard practice.** Uncertainty and correlation of ℓ (P-3).

**Strongest reading.** The fit prefers a small ℓ, of order a few hundredths, under these assumptions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, supp. pp. 9-10; C-002
- **Would settle it:** A profile of the residual against ℓ with the scale fixed to Δ.
- **Summary:** Arithmetic is right; the values are order-of-magnitude only.

### E-02: comparison of velocities

**Claim (verbatim).** "This is comparable to the value reported for highly populated InAs nanowires36, but considerably larger than velocities considered in low-density regimes37." (p. 5)

**Internal evidence.** References only.

**Literature.** [C-003] reports vF ≈ 1.3e6 m/s, computed with the bulk InAs effective mass, for wires with many channels. [C-004] says the Fermi velocity goes to zero toward depletion; no number for it was found in the preprint read.

**Alternatives.** Not applicable.

**Standard practice.** P-14.

**Strongest reading.** The value is near that of a many-channel wire; low-density wires have lower, unquantified velocities.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; C-004
- **Summary:** Both comparisons agree with the sources read, the second only qualitatively.

### E-03: finite length leaves the qualitative evolution unchanged

**Claim (verbatim).** "we include finite-length corrections, which do not change the qualitative channel evolution but modify the inferred transmission values." (Abstract)

**Internal evidence.** Low regime (Fig. 4, left): the same pattern, with τ2 shifted from about 0.2-0.3 to 0.3-0.5. High regime: five instead of four near-open channels at the start; a partly open channel appears near Vg = -0.6 V in the short model and near -0.1 V in the finite-length model; at Vg above 1.1 V the nominal finite-length set has no low sixth channel where the short model has one. At Vg below -0.2 V two channels rise side by side in Fig. 4b. The finite-length residuals are lower (Fig. S4), so this is the better-fitting model. It also fits four to six values to at most five data.

**Literature.** [C-002] shows that finite length reduces nonlinearity, so it should change inferred values.

**Alternatives.** Similarity may reflect the same optimizer behaviour in both models (B-06).

**Standard practice.** Compare under the same identifiability analysis (P-8, P-9).

**Defence (Phase 7).** The paper states the differences itself: four appreciably transmitting channels in one model against five in the other, with channel count and individual values model dependent and the sequential evolution shared (p. 5; conclusions). Read with that text, the comparison holds. That neither model's sequence is uniquely fixed is judged under B-06 and B-07, not here. Verdict raised from Partially Supported.

**Strongest reading.** Both fits put most transmission near unity with one lower channel that rises with gate voltage. Which channel opens when, and how many, differs, as p. 5 says in part.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 5, supp. Fig. S4; C-002
- **Would settle it:** Degeneracy analysis in both models and a stated criterion for "same evolution".
- **Summary:** The two fits share the broad evolution; the paper states that channel count and values differ.

### E-04: independent lengths not constrainable

**Check.** Asserted without a figure or numbers (p. 5). It is what B-06 would predict, but the attempt itself cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** The parameter uncertainties from the attempted fit.
- **Summary:** No evidence of the attempted fit is shown.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
