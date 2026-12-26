# Group E

### E-01: Shunt-corrected Dingle analysis

**Claim (verbatim).** "Beneath a film the oscillation amplitude is not proportional to the Dingle factor of the semiconductor branch."

**Internal evidence.** Eq. (3) follows from inverting the two-channel tensor; the single-channel cancellation and the δR = −(R_s^2/g)δσ_xx limit check out. The Drude factor P = (µ²B²−1)/(1+µ²B²)² is reproduced. The paper states that the full Eq. (3) is used, which matters where the film does not dominate (A-03).

**Literature.** A field-dependent envelope from current redistribution into the metal is described in [26] [C-001]; [46] was only partly opened [C-006].

**Alternatives.** Not applicable.

**Standard practice.** P-12: the transfer function is not validated against an independent lifetime, but the statement itself is standard.

**Strongest reading.** In a shunted two-channel film the measured amplitude carries a field-dependent prefactor.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1), (3); C-001
- **Summary:** Tensor algebra is correct.

### E-02: Origin of non-monotonic envelopes

**Check.** A pure Dingle exponential times R_T cannot turn over, and Eq. (1) fits the turnover in Fig. 2f. Beating or field-induced effects could also give turnovers (the V interface branch has a minimum near 3.7 T that Eq. (1) does not explain), so "the origin" for every branch is stronger than the fits show.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f; p. 4, 7
- **Would settle it:** Fits with the prefactor tested against an independently measured µ_t.
- **Summary:** The model accounts for most envelopes; V is an exception the paper notes.

### E-03: Temperature reproducibility

**Claim (verbatim).** "The interval reproduces to 1–10% across analysis temperatures of 2–6 K (SI), whereas a conventional Dingle plot of the same data moves by factors of 1.5–4 with the analysis temperature."

**Internal evidence.** No data in the paper; the SI is not supplied and arXiv has no ancillary file.

**Literature.** Not a literature question.

**Alternatives.** Not assessable.

**Standard practice.** P-9: this is the main validation of the method.

**Strongest reading.** None beyond the statement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, 8
- **Would settle it:** Release the SI with µ_q against temperature for both analyses.
- **Summary:** The validating data are not available.

### E-04: Range of τ_t/τ_q used

**Claim (verbatim).** "so the hybrid ratio lies between about 1 and the uncapped value, and µq is reported over that range"

**Internal evidence.** Table I intervals run from µ_t → ∞ to τ_t/τ_q = 2 (Methods, preceding sentences; Table I caption). Ratios between 1 and 2 are not covered, although the Methods say the hybrid ratio may be as low as 1. The next sentence of the Methods says a sweep of the ratio over [1, 4] is in the SI, which was not supplied, so the lower ratios may be reported there. The intervals in the paper are therefore not ceilings on µ_q. The coupling bounds use the lower ends and are not affected.

**Literature.** Not a literature question.

**Alternatives.** Not applicable.

**Standard practice.** P-2.

**Strongest reading.** In the paper itself µ_q is reported from µ_t → ∞ to a ratio of 2; ratios down to 1 are said to be in the SI.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, p. 8, Table I caption
- **Would settle it:** Extend the intervals to τ_t/τ_q = 1 or justify 2 as the floor.
- **Summary:** The paper's intervals stop at a ratio of 2; lower ratios are only said to be in the SI.

### E-05: No film shortens the well lifetime

**Claim (verbatim).** "Within the uncertainty set by the transport mobility, no film shortens the quantum lifetime of the buried well"

**Internal evidence.** Against B1 (µ_q = 9.9×10^3) every interval overlaps or exceeds. Against B2 (12.1×10^3) the whole 6-nm Re interval (8.1–10.8) lies below, the Ta upper end (12.3) barely reaches it and V reaches only 12.6. In τ_q: B2 0.29 ps; Re 6 nm 0.20–0.26 ps. The paper's own Γ_QW of 0.52 meV for Re 6 nm is this shortening. The text (p. 4) makes the comparison with B1 for all films and with B2 only for Sn and Al.

**Literature.** Not a literature question.

**Alternatives.** The two references differ by 22% in µ_q, so wafer or chip variation of that size cannot be separated from a film effect in either direction.

**Standard practice.** P-8, P-11, P-6: one sample per film and no uncertainty on µ_q beyond the µ_t interval.

**Strongest reading.** No film's interval lies entirely below the range spanned by the two uncapped wells.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** Several uncapped and metallized pieces from the same wafer, with uncertainties.
- **Summary:** Holds against B1 but not against B2 for 6-nm Re.

### E-06: Al and Sn lengthen the lifetime

**Claim (verbatim).** "and Al and Sn lengthen it"

**Internal evidence.** Al: 10.9–16.0 overlaps B2 (12.1), with its lower end between B1 and B2. Sn: 12.2–15.9 exceeds B2 by 0.8% at the lower end, smaller than the 1–10% reproducibility the paper quotes and the 22% difference between references. The upper ends depend on the choice τ_t/τ_q = 2 (E-04).

**Literature.** Not a literature question.

**Alternatives.** Better-than-average chips or cooldowns for the Al and Sn pieces; screening by any metal (not specific to sp metals).

**Standard practice.** P-11: a matched reference and replicates are needed.

**Strongest reading.** Al and Sn wells have lifetimes at least comparable to the uncapped wells, with intervals that extend higher.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** Replicate metallized and uncapped pieces cut side by side; independent µ_t.
- **Summary:** The increase is within the spread of the references and the analysis interval.

### E-07: Ordering of lower bounds by class

**Claim (verbatim).** "The lower bound is (1.1–1.2) × 104 cm2 V−1 s−1 beneath Al and Sn against (0.8–1.0) × 104 beneath Ta, V and Re, an ordering of the bounds that does not depend on the transport mobility"

**Internal evidence.** The listed values are right, but Nb (d-band, 10.2) is left out of the comparison and lies 6% below Al (10.9), within the quoted reproducibility. So the sp values are all numerically higher, but the margin over the best d-band film is not resolved.

**Literature.** Not a literature question.

**Alternatives.** Chip-to-chip variation (B1 against B2 is 22%).

**Standard practice.** P-2.

**Strongest reading.** Al and Sn lower bounds are numerically highest; the difference from Nb is not resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** Uncertainties on each µ_q, including Nb in the comparison.
- **Summary:** Nb is omitted and nearly matches Al.

### E-08: Screening explanation

**Claim (verbatim).** "A dense interface layer screens the remote charge that limits the buried well."

**Internal evidence.** No measurement isolates screening. Nb has half the interface density of Al but a similar lower bound (10.2 against 10.9); 1-nm Re has more density than 6-nm Re with a similar lower bound.

**Literature.** Not tested against literature in this review.

**Alternatives.** Metal gating of surface charge independent of the interface subband; chip variation.

**Standard practice.** P-5: a mechanism needs a test that varies density at fixed film.

**Strongest reading.** Screening is a possible explanation of a small difference that is itself not resolved.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-06
- **Basis:** paper: Table I, p. 4
- **Would settle it:** Gate the interface density at fixed film and follow the well lifetime.
- **Summary:** No test of the mechanism; counter-examples in the table.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-05, E-06
- Registry changes made in this phase: none
