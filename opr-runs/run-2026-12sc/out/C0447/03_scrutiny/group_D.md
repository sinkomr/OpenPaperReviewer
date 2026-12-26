# Group D: link between normal and superconducting state

### D-01: positive correlation

**Claim (verbatim).** "δLk0 is positively correlated with δRs in THz-FDS across the wafer (especially D5)." (Sec. III.B, p. 5)

**Internal evidence.** (δRs, δLk0) for D1, D3, D5: (−2.7, +0.4), (0, 0), (+3.9, +8.8) %. Pearson r ≈ 0.9 over three points, carried by D5; D1 and D3 have the same Lk0 while their Rs differ by 2.7 %.

**Literature.** Consistent with dirty-limit theory [C-003].

**Alternatives.** With three points and one outlier, a single mis-measured piece would give the same r.

**Standard practice.** More pieces and uncertainties (P-15, P-16).

**Strongest reading.** D5, highest in Rs, is also highest in Lk0; the text's 'especially D5' says as much.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1c, 5f
- **Would settle it:** Lk0 on D2 and D4 as well, with uncertainties.
- **Summary:** The correlation rests on one of three pieces.

### D-02: Lk deviations match Rs deviations

**Claim (verbatim).** "the deviations in superconducting sheet kinetic inductance match those of the normal-state sheet resistance" (Abstract)

**Internal evidence.** Relative to D3, δRs (Fig. 1c, post-dicing) is −2.7 % (D1) and +3.9 % (D5); δLk0 (Fig. 5c,f) is +0.4 % and 3.09/2.84 − 1 = +8.8 %. D5 differs by a factor of about 2.3, D1 by 3 points and in sign. The fair counter-reading: between D5 and D1 the Lk0 ratio is 1.084 against an Rs ratio of 1.068 (THz-FDS) or 1.087 (DC at 14.5 K), which does agree; the mismatch is in the comparison with the centre piece. Including Δ0 (Lk ∝ Rs/Δ0, DC Rs) predicts D5/D3 = 1.055 and D1/D3 = 0.979 against 1.088 and 1.004.

**Literature.** Lk ∝ Rs/Δ0 is established [C-003].

**Alternatives.** A few-per-cent error in Lk0 of D3 (or of the pieces) would explain the offsets; no uncertainty is given to judge this.

**Standard practice.** Lk0 uncertainties smaller than the deviations compared (P-9, P-16, P-19).

**Strongest reading.** D5 has higher Lk0 than D1 and D3, in the direction and of the order that its higher Rs predicts. A piece-by-piece match of the deviations is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1c, Fig. 5c,f, Sec. III.B
- **Would settle it:** Repeated THz-TDS measurements giving Lk0 to about 1 % on more pieces.
- **Summary:** D5 is +8.8 % in Lk against +3.9 % in Rs, D1 +0.4 % against −2.7 %; only the D5–D1 difference agrees.

### D-03: dirty-limit relation

**Claim (verbatim).** "In the Mattis-Bardeen theory for the dirty limit νσ2 (ν → 0, T → 0) = π∆0 σn /h = π∆0 /(hRs d) [40]" (Sec. III.B, p. 5)

**Internal evidence.** With ν a wavenumber, as in Eqs. 1 and 4, νσ2 = π∆0σn/h is not dimensionally consistent: with ∆0 an energy the right side needs hc. It is consistent if ν is a frequency, as in the source. The relation Lk = ħRs/(π∆0) that follows is correct.

**Literature.** [40] gives σ2(ν→0, T=0) = π∆(0)σn/(hν) in its supplement [C-003].

**Alternatives.** Not applicable.

**Standard practice.** State which ν is meant.

**Strongest reading.** The relation is right when ν is a frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Sec. III.B, Eqs. 1, 4; C-003
- **Would settle it:** Rewrite with consistent units.
- **Summary:** Correct physics, written with a frequency convention that conflicts with the paper's wavenumber.

### D-04: Lk proportional to Rs/Δ0

**Check.** With Eqs. 4, 5 and the relation above, Lk = m/(ns e² d) = ħ/(πΔ0 σn d) = ħRs/(πΔ0), matching [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the dirty-limit relation.

### D-05: predicting Lk maps from Rs maps

**Claim (verbatim).** "one could use THz room-temperature mapping of Rs to predict wafer-scale variations of Lk" (Sec. III.B, p. 5)

**Internal evidence.** Physics: Lk ∝ Rs/Δ0, with Δ0 nearly constant (C-06). Transfer from room temperature: THz-FDS room-temperature Rs ratios D5/D3 = 1.039 and D1/D3 = 0.973 against DC 14.5 K ratios 1.048 and 0.964, within 1 point. The direct Lk test is D-02.

**Literature.** Consistent with [C-003].

**Alternatives.** Films near the disorder-driven limit, or thin films where Δ0 changes with position, would break the proportionality.

**Standard practice.** A blind test of predicted against measured Lk with uncertainties (P-10).

**Strongest reading.** As a 'could', for 50 nm films of this kind, the prediction is reasonable; its accuracy is only shown to about 5 %.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III.B, Fig. 5a; C-003
- **Summary:** A hedged proposal backed by theory and a good room-to-low-temperature Rs transfer.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
