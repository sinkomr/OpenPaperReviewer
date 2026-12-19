# Group D: In-plane magnetic field response

Figures re-read for this group: Fig. 2(e), Fig. 3(a), Fig. 3(f) and inset.

### D-01: SC persists to B// = 2 T, far beyond the Pauli limit

**Claim (verbatim).** "The characteristic SC evidence persists in in-plane magnetic fields up to 2T, which indicates a strong Pauli limit deviation [See Methods]." (p. 4; abstract sentence 3)

**Internal evidence.** At B// = 2 T the pocket is still present in Fig. 3(a), and the Fig. 3(f) inset shows a finite B⊥c(T) whose linear fit reaches zero near T ≈ 0.18 K, i.e. Tc at 2 T is about the same as at 0 T (≈180 mK). Recomputed Pauli limit with the weak-coupling formula BP = 1.25 kBTc/μB (g = 2) = 1.86 T/K × Tc: for Tc = 0.18 K, BP ≈ 0.34 T, so 2 T is about six times BP. The paper's own calculation is in the missing Methods. As in B-04, the state at 2 T is the same partially resistive state, so "SC evidence" means the same signatures as at zero field.

**Literature.** [C-002] uses the same formula (BP ≈ 0.30 T for Tc ≈ 160 mK) and reports persistence above four times BP in the same system, which makes the observation unsurprising.

**Alternatives.** Misalignment of B// adds a small B⊥ component, which would suppress, not sustain, superconductivity. Strong-coupling corrections raise BP by tens of percent, not sixfold. Spin–orbit protection is weak in graphene. None of these accounts for a sixfold excess.

**Standard practice.** The formula and Tc used, and Tc(B//) (P-12, P-63). Tc at 2 T is visible in the inset; the formula is not stated in the main text.

**Strongest reading.** As stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a), Fig. 3(f) inset; C-002

### D-02: B⊥c is substantially enhanced as B// increases

**Claim (verbatim).** "More strikingly, we observe a substantial enhancement of the perpendicular critical field B⊥c [Figs. 2(e) and S5(b), (c)] as B// increases." (p. 4)

**Internal evidence.** Fig. 2(e), one of the two cited sources, is a single map whose B// is not stated, so on its own it shows no B// dependence. B⊥c(T) is shown only at B// = 2 T (Fig. 3(f) inset, B⊥c(0) ≈ 15 mT). At B// = 0 and 1 T, B⊥c appears only through the ξGL values of Fig. 3(f) (ξ = 467 and ≈200 nm imply B⊥c(0) = Φ0/2πξ² ≈ 1.5 and ≈8 mT). If Fig. 2(e) was taken at B// = 0 inside the pocket (the text introduces it with the zero-field data), its low-resistance region extends beyond ±8 mT at Idc ≈ 0. That would mean B⊥c ≳ 8 mT at B// = 0, in tension with the 1.5 mT implied by ξ = 467 nm. Different ν or D could explain the difference, but the panel does not state them.

**Literature.** None cited.

**Alternatives.** Different (ν, D) points for different B// (the pocket moves with B//, C-02); B//-induced changes of the normal state (C-08).

**Standard practice.** B⊥c(T) curves at each B// at one stated (ν, D), on one criterion (P-17, P-19).

**Strongest reading.** At B// = 2 T, B⊥c(0) ≈ 15 mT; the enhancement relative to B// = 0 rests on Fig. S5/S6 values not supplied, and on a zero-field figure whose conditions are not stated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(e), Fig. 3(f) and inset
- **Would settle it:** B⊥c(T) at B// = 0, 1 and 2 T at the same (ν, D), and the B//, ν and D of Fig. 2(e).

### D-03: ξGL falls from 467 nm to 145 nm

**Claim (verbatim).** "ξGL decreases from 467 nm at B// = 0 to 145 nm at B// = 2 T." (p. 4; abstract sentence 4)

**Internal evidence.** Recomputed from the Fig. 3(f) inset: intercept B⊥c(0) ≈ 15.5 mT gives ξ = [Φ0/(2πB⊥c)]^½ = [2.068 × 10⁻¹⁵/(2π × 0.0155)]^½ ≈ 146 nm, agreeing with 145 nm. The 467 nm value needs B⊥c(0) ≈ 1.5 mT; its B⊥c(T) data are in Fig. S6, not supplied, and are in tension with Fig. 2(e) if that panel is at B// = 0 (D-02). Error bars reflect only the 0.45–0.55 RN threshold range, not the fit uncertainty or the choice of fit range above 40 mK (P-59, P-60). Three B// values define the trend.

**Literature.** [C-002] uses the same relation; its 1.18° device gives ξGL ≈ 64 nm from B⊥c ≈ 80 mT.

**Alternatives.** Different (ν, D) for different B//; the threshold criterion picking different parts of a broad transition.

**Standard practice.** Show B⊥c(T) and fits at each field, with fit uncertainties (P-3, P-4, P-58–P-60).

**Strongest reading.** ξGL ≈ 145 nm at B// = 2 T is reproduced from the figure, and the three-point trend in Fig. 3(f) shows ξ decreasing with B//; the 467 nm zero-field value cannot be checked and is in tension with Fig. 2(e) if both refer to the same conditions.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(f) and inset; Fig. 2(e); C-002
- **Would settle it:** B⊥c(T) data and fits at B// = 0 and 1 T (Fig. S6) with the (ν, D) of each.

### D-04: Coherence length approximates the coupling strength

**Claim (verbatim).** "The linear fit of B⊥c(T) yields a coherence length that approximates the SC coupling strength." (p. 4)

**Internal evidence.** Asserted without derivation. The GL relation gives an orbital length. In the clean limit ξ0 ∝ ħvF/Δ, so ξ tracks the gap only if vF stays fixed. In the dirty limit ξ ≈ (ξ0ℓ)^½ also depends on the mean free path. The paper itself shows that B// changes the normal state (C-08), so vF and ℓ need not stay fixed.

**Literature.** The standard textbook treatment (Tinkham, cited as [40]) was not opened in this run (C-008); this point rests on reasoning stated here, not on a verified source.

**Alternatives.** As above.

**Standard practice.** P-66: state the limit and what is assumed fixed.

**Strongest reading.** ξGL is an orbital pair-size scale; it relates to coupling strength only under assumptions the paper does not state.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4 (formula), Fig. 3(h)
- **Would settle it:** an estimate of vF and ℓ in the pocket at B// = 0 and 2 T.

### D-05: "Conclusively" more tightly bound Cooper pairs under B//

**Claim (verbatim).** "The observations conclusively indicate more tightly bound Cooper pairs under in-plane fields" (p. 4)

**Internal evidence.** Rests on D-03 (partly checkable) and D-04 (an unstated assumption). Tc at B// = 2 T (≈0.18 K, Fig. 3(f) inset) is about the same as at B// = 0 (Fig. 2(c)), while ξ falls about threefold. If the pairs were more tightly bound because coupling were stronger, a larger gap and normally a higher Tc would be expected. An unchanged Tc fits better with a change in vF, in ℓ, or in which Fermi surface pairs (C-08). The paper tests none of these.

**Literature.** No source cited.

**Alternatives.** B//-driven Fermi-surface changes (lower vF, shorter ℓ); a different (ν, D) point; B// orbital effects in a layer-polarized multilayer. None is excluded by a measurement.

**Standard practice.** P-8, P-66.

**Strongest reading.** The orbital coherence length decreases with B// (D-03); "conclusively … more tightly bound" is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(f) and inset, Fig. 2(c)
- **Would settle it:** Tc(B//) and a normal-state characterization (oscillation frequencies, mobility) at each B//, to separate gap changes from vF or ℓ changes.

### D-06: Motivates a spin-polarized superconductivity scenario

**Check.** A sixfold Pauli-limit excess (D-01) with Tc unaffected by 2 T is what a spin-polarized or equal-spin-triplet state would show, and [C-002] draws the same inference in the same system. Phrased as "motivate a scenario", the claim is as strong as the evidence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: Ic barely changes with B//

**Claim (verbatim).** "whereas the critical current Ic barely changes." (abstract)

**Internal evidence.** No main-text figure or sentence shows Ic against B//; presumably in Figs. S5/S6, not supplied.

**Literature.** Not applicable.

**Alternatives.** Not assessable.

**Standard practice.** P-11: an abstract statement should trace to a result in the body.

**Strongest reading.** Cannot be judged.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: abstract; no main-text figure
- **Would settle it:** Ic(B//) at fixed (ν, D).

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01 (G-02)
- Registry changes made in this phase: none
