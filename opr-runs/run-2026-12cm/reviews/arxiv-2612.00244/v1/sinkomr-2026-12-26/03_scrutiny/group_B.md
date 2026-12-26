# Group B: thickness dependence and interference

### B-01: 115 × GaAs at 12.1 nm

**Check.** Fig. 2a shows 115 at 12.1 nm, with neighbours at 12.5 to 14.4 nm between about 100 and 115, so the value does not rest on one point. 115/2.6 = 44, matching the quoted gain over bulk.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 2a and backed by neighbouring flakes.

### B-02: two orders of magnitude, peaks at 12 and 120 nm

**Check.** Points span 0.9 to 115 (a factor of about 130) with maxima near 12 and 120 nm (P-5).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 2a.

### B-03: peak positions from the model without adjustment

**Check.** The indices are only in the SI. An independent rebuild with fitted, physically ordinary indices reproduces the solid curve, with peaks at 10.4 and 121 nm (paper: 10.0 and 120.6), so the model can produce these positions; that the paper's indices were not tuned cannot be checked (P-20). No flake lies between 9 and 12.1 nm, so the first peak is not located by data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An independent rebuild of the model reproduces the peak positions.

### B-04: fitted χ = 527 pm/V, 15% above bulk

**Claim (verbatim).** "we find χxxx = 0.85χGaAs or 527 pm/V, which is 15% above the value inferred from bulk measurements." (p. 4, trimmed)

**Internal evidence.** 0.85 × 620 = 527, and 527/460 = 1.15. The 0.85 is the all-heights fit, which includes the sub-10 nm points the paper calls anomalous. The Fig. 2 caption gives 0.99 (614 pm/V) for flakes above 10 nm, the range in which the text says the model reproduces the data. That is 33% above bulk, a factor 1.8 in intensity, and the body text does not mention it (P-3, P-8).

**Literature.** Not needed.

**Alternatives.** See A-03.

**Standard practice.** Quote the fit for the regime the model is claimed for, with its uncertainty.

**Strongest reading.** 527 pm/V is the all-flake fit; the thick-flake fit is 614 pm/V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4; Fig. 2 caption
- **Would settle it:** fit values with uncertainties for both ranges, set against bulk.
- **Summary:** The relevant thick-flake fit is 33% above bulk, not 15%.

### B-05: the excess comes from flatter exfoliated surfaces

**Claim (verbatim).** "We believe this difference comes from features not considered in the model such as higher surface quality and flatness in exfoliated samples." (p. 4)

**Internal evidence.** Asserted. No roughness of bulk crystals is given. Fig. 5a shows flake roughness from below 1 nm to about 12 nm, and the explanation is not tested against it.

**Literature.** None cited.

**Alternatives.** Index errors, objective-dependent collection, power dependence, or the GaAs reference measurement on the chip.

**Standard practice.** Measure the proposed cause (P-9).

**Strongest reading.** A possibility.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** bulk ratio on freshly cleaved crystals against surface roughness.
- **Summary:** Offered without a measurement.

### B-06: variation is primarily interference

**Claim (verbatim).** "the two-order-of-magnitude SHG intensity variation with thickness primarily comes from cavity enhancement" (p. 6)

**Internal evidence.** A single thickness-independent χ with linear interference reproduces the maxima, the minimum near 60 nm and most points from 12 to 307 nm. My rebuild confirms this. Residuals reach a factor of about 2 at 90 and 101 nm, and no point lies between 152 and 307 nm, so the second-order peak is untested (P-10, P-16).

**Literature.** Interference has explained thickness dependence in GaSe [C-007].

**Alternatives.** Thickness-dependent χ above 10 nm cannot produce the observed oscillation.

**Standard practice.** Met in the main.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A constant χ plus interference accounts for the oscillation.

### B-07: 5.4-fold field enhancement at 11 nm

**Check.** My rebuild gives a depth average of |E|² in an 11 nm film equal to 5.40 times the bulk surface value (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced independently.

### B-08: bulk in-phase fraction 5.2%

**Check.** For a semi-infinite film the fraction is (κ1+κ2)²/|ñ1+ñ2|²; with my fitted indices it is 5.0% (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced independently.

### B-09: coherence length 9.7 nm

**Claim (verbatim).** "a phase that varies quickly with depth below the surface (the coherence length is 9.7 nm)" (p. 3, trimmed)

**Internal evidence.** With |ñ1+ñ2| = 6.8, λ/(4π|ñ1+ñ2|) = 9.4 nm, so the quoted number is the inverse magnitude of the complex wave-vector sum. The usual coherence length π/Δk for reflected SHG is λ/[4(n1+n2)] ≈ 30 nm. The definition is not given in the main text.

**Literature.** Not needed.

**Alternatives.** The SI may define it.

**Standard practice.** State the definition.

**Strongest reading.** 9.7 nm is the length over which the source term changes appreciably.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** the definition used.
- **Summary:** The number is 1/|Δk̃|, about three times shorter than the usual coherence length.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06
- Registry changes made in this phase: none
