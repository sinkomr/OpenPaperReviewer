# Phase 3: Group D, Landau fan, Berry phase and topology

### D-01: Extremum indexing rule

**Claim (verbatim).** "magnetization maxima occur when … + ϕ = n + 1/4, while minima occur … + ϕ = n − 1/4" (Sec. III, p. 7)

**Internal evidence.** The paper writes M_osc ∝ −sin[2π(F/B + ϕ)]. Calculation: −sin(2πx) = +1 at x = n + 3/4 ≡ n − 1/4 and −1 at x = n + 1/4. So the stated maxima and minima are exchanged, which shifts ϕ by half a cycle.

Fig. 8, read at 600 dpi (circles maxima, squares minima): for α, maxima carry n + 1/4 (1.25, 2.25, …) and minima n + 3/4, as the text says. For β the first point, a minimum at 1/B ≈ 0.072 T⁻¹, is n = 14.25 and the next maximum 14.75: minima n + 1/4, maxima n + 3/4, the reverse, and the rule that follows from the formula.

**Literature.** The same expression with the same sign is used for ScV6Sn6 [C-003].

**Alternatives.** A sign convention of the recorded magnetization would change both pockets together; it cannot justify treating them differently. A different filter per band (F < 140 T, F > 160 T) changes no sign.

**Standard practice.** One rule, derived and applied to all orbits (P-12).

**Defence.** The slip could be called harmless because the qualitative pair can survive re-indexing for one δ (see D-04). It is not harmless: by the paper’s own standard for β, the corrected α result is then inconclusive, so D-04 does not stand.

**Strongest reading.** A fan analysis is possible from these data once both bands are indexed alike.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 7; Fig. 8; C-003
- **Would settle it:** Re-index the α fan with the rule used for β and refit.
- **Summary:** The paper’s own expression puts maxima at n − 1/4, and Fig. 8 uses different rules for α and β.

### D-02: α phase and Berry phase values

**Claim (verbatim).** "Averaging the results from the three samples gives ϕ = −0.2(1), which corresponds to a Berry phase of ΦB = 0.85(2)π or ΦB = 0.35(2)π for δ = −1/8 and δ = +1/8" (Sec. III, pp. 7–8)

**Internal evidence.** With the indexing that follows from the paper’s formula (and that Fig. 8 uses for β), ϕ_α = −0.2 + 0.5 = +0.3 ± 0.1. Calculation, ΦB = 2π(ϕ + 1/2 − δ): δ = −1/8 gives 2π × 0.925 = 1.85π (equivalent to −0.15π); δ = +1/8 gives 1.35π, each ± 0.2π. Separately, ϕ = −0.2(1) gives ΦB ± 0.2π, not ± 0.02π.

**Literature.** Phase conventions as in [C-003].

**Alternatives.** Spin damping cos(πg m*/2m0) can change sign and add π for large g (at m*/m0 = 0.09 this needs g above about 11); δ depends on whether the orbit is a maximum or minimum; none is determined.

**Standard practice.** P-12, P-13.

**Strongest reading.** An intercept can be measured from these fans; its value is about +0.3, not −0.2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01
- **Basis:** paper: Sec. III, p. 7; Fig. 8
- **Would settle it:** Refit with one indexing rule; report ΦB with propagated uncertainty.
- **Summary:** The values rest on the exchanged α indexing; the uncertainty is also ten times too small.

### D-03: Trivial phase of β

**Claim (verbatim).** "the high-frequency pocket yields an average phase consistent with the trivial value ϕ = 1/8, corresponding to δ = +1/8 and ΦB = 0." (Sec. III, p. 8)

**Internal evidence.** With ϕ = −1/2 + ΦB/2π + δ, ΦB = 0 and δ = +1/8 give ϕ = −0.375, which is where Fig. 8(f) puts the data; “ϕ = 1/8” is wrong. The β indexing is the one that follows from the formula. The paper states that δ = −1/8 would give 0.5π and leaves the character open.

**Literature.** Not a literature point.

**Alternatives.** Zeeman phase and δ sign, as in D-02.

**Standard practice.** Determine carrier type and extremum type (P-13).

**Strongest reading.** For δ = +1/8 the β phase is consistent with zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8(f)
- **Would settle it:** Carrier type from Hall data and extremum type from angle dependence.
- **Summary:** The data sit near ϕ = −3/8, not +1/8, and trivial holds only for one δ.

### D-04: Nontrivial Berry phase of α

**Claim (verbatim).** "Landau fan diagram analysis reveals evidence for a nontrivial Berry phase associated with the Fα pocket" (Abstract; Fig. 8(a–c))

**Internal evidence.** See D-01 and D-02. With the rule from the formula for both bands: δ = +1/8 gives α ≈ 1.35π and β ≈ 0, so the qualitative pair survives; δ = −1/8 gives α ≈ 1.85π (−0.15π, within ±0.2π of trivial) and β ≈ 0.5π. With the rule from the text for both, β ≈ 1.0π or 1.5π is no longer trivial. Three crystals agreeing shows repeatability of the analysis, not of the convention.

**Literature.** Later publication of this work keeps the statement in its abstract [C-008]; its methods were not read.

**Alternatives.** Large g-factor sign flip, δ, filtering of a 19 T signal with only about six periods. None is tested.

**Standard practice.** A Berry-phase claim needs a fixed convention, δ, and a spin-damping check (P-12, P-13).

**Defence.** The authors can reply that, with one δ = +1/8 for both pockets, α stays nontrivial and β trivial after re-indexing. The paper does not determine δ, and on p. 8 it calls β’s character inconclusive because one choice of δ gives a trivial value and the other does not. The corrected α result is in that same position.

**Strongest reading.** The α phase is reproducible across crystals; whether it is trivial depends on δ, which is not determined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-01, D-02
- **Basis:** paper: Sec. III, p. 7; Fig. 8; C-003
- **Would settle it:** A multi-band LK fit to the unfiltered magnetization with the signs fixed by the formula, plus carrier and extremum type (for δ) and a g-factor constraint.
- **Summary:** The α fan contradicts the paper’s formula; re-indexed, α is nontrivial for one δ and consistent with trivial for the other.

### D-05: Possible nontrivial topology

**Claim (verbatim).** "indicating possible nontrivial electronic topology in LuNb6Sn6." (Abstract; Sec. IV)

**Internal evidence.** The only experimental support offered is the α intercept. The DFT Dirac points are for the pristine phase and are not linked to the measured pockets.

**Literature.** DFT and ARPES find Dirac features in this compound [C-006], which does not show that the measured orbits enclose them.

**Alternatives.** Trivial pockets at light mass.

**Standard practice.** P-13.

**Defence.** “Possible” is a weak word, and the corrected α phase is nontrivial for δ = +1/8. But the abstract says the analysis indicates it, Sec. IV says the results “provide evidence”, and a result the paper’s own standard for β (p. 8) would call inconclusive indicates neither.

**Strongest reading.** Band structure suggests Dirac crossings exist; the oscillations shown do not demonstrate topology.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Fig. 8; Sec. III, p. 7
- **Would settle it:** A corrected phase analysis, and an identification of which calculated (CDW-phase) band gives the α orbit.
- **Summary:** It rests on the α Berry phase, which is not established.

### D-06: Dirac-like quasiparticles survive in CDW state

**Claim (verbatim).** "This suggests that light Dirac-like quasiparticles can remain present in the CDW state" (Sec. III, p. 9)

**Internal evidence.** Small m* is shown (C-01). “Dirac-like” rests on the α Berry phase.

**Literature.** An alloy study argues for Dirac dispersion from mass scaling with frequency [C-002]; that is a different argument not made here.

**Alternatives.** Ordinary small parabolic pockets.

**Standard practice.** P-13.

**Strongest reading.** Light quasiparticles are present in the CDW state.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-04
- **Basis:** paper: Sec. III, p. 9
- **Would settle it:** A corrected phase analysis or a mass-versus-k_F test.
- **Summary:** Light mass alone does not make a quasiparticle Dirac-like.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
