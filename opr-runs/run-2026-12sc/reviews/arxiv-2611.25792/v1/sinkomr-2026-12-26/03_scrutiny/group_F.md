# Phase 3: Group F, Mechanism discussion

### F-01: Fermi-surface shift estimate

**Check.** δk = m*J/(neħ) with m* = 40 mₑ, n = 10²⁸ m⁻³, J = 10⁸ A/m²: 2.2×10⁴ m⁻¹; /6×10⁹ = 3.6×10⁻⁶. Copper: 4×10⁻⁹. Ratio ≈850.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5
- **Summary:** Recomputed.

### F-02: Rigid shift is too small

**Check.** A relative shift of 10⁻⁶ is negligible in a Boltzmann picture.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6
- **Summary:** Follows from the size of the shift.

### F-03: Kondo-coherence field estimate

**Claim (verbatim).** "This comparison yields an electric field of order 103 V/m for a Kondo coherence temperature ∼ 10 K in UTe2, corresponding to a current density of J ∼ 100 kA/cm2, only one order of magnitude above the critical electric current observed experimentally" (p. 5; Supp. Sec. V)

**Internal evidence.** Supp. Eq. 22 gives 4.3×10³ V/m (an upper estimate). The measured threshold field at 54° is ≈50 V/m (Fig. 2b), so the estimate is 20 to 90 times the observed field. J ≈ 100 kA/cm² from 10³ V/m implies ρ = 100 µΩ·cm, above the 15–50 µΩ·cm before the transition (with 17 µΩ·cm at 54°, J ≈ 600 kA/cm²).

**Literature.** Coherence temperature and mean free path are taken from refs. not reopened here.

**Alternatives.** A longer transport mean free path lowers the estimate, as the supplement notes.

**Standard practice.** Compare in the variable of the model, E.

**Strongest reading.** The estimate is an upper bound one to two orders above the measured threshold field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; Supp. Eqs. 21–22
- **Would settle it:** Quote the comparison in E.
- **Summary:** In electric field the gap is 20–90 fold, not one order.

### F-04: Scattering explains Jc(T)

**Claim (verbatim).** "thermal broadening increases the electron-electron scattering rate as Γ ∼ (T /TF )2, limiting the acceleration of individual quasiparticles without relaxing the total current" (p. 5)

**Internal evidence.** Low-bias ρ at 12° is ≈45–55 µΩ·cm from 0.3 to 1.4 K (Fig. 3a), showing no measurable change of scattering, while the threshold nearly doubles. The paper offers this as a direction, not a result.

**Literature.** None.

**Alternatives.** Momentum-conserving scattering would not show in ρ; its size for a near-doubling is not estimated.

**Standard practice.** Estimate Γ(T) against the measured change.

**Strongest reading.** A speculative idea.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, p. 5
- **Would settle it:** Quantitative model of Jc(T).
- **Summary:** Offered without an estimate, against a flat low-bias resistivity.

### F-05: No known field-induced order

**Claim (verbatim).** "The MM line is the only high-field transition in the normal state" (p. 5)

**Internal evidence.** Argument against density-wave or texture depinning.

**Literature.** Ref. 33 reports ripples and possible magnetic sub-phases at high field [C-003].

**Alternatives.** Undetected order.

**Standard practice.** Not applicable.

**Strongest reading.** It is the only established transition; further sub-phases have been suggested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** Thermodynamic probes above 50 T.
- **Summary:** A cited work raises possible sub-phases.

### F-06: What the ripple study concluded

**Claim (verbatim).** "As these features are not accompanied by any additional thermodynamic phase transition, they point to nearly degenerate states of the same symmetry rather than to a hidden order parameter" (p. 6)

**Internal evidence.** Attributed to the features of ref. 33.

**Literature.** Ref. 33 (v1 and v2) concludes that its results point to 'possible magnetic sub-phases' and offers its ripples as a candidate for an unidentified additional state [C-003]. It reports no thermodynamic search that excludes a transition.

**Alternatives.** The sentence may be the authors' own inference; the wording does not mark it so.

**Standard practice.** Report the source's reading, then the disagreement.

**Strongest reading.** No further thermodynamic transition has been reported; the symmetry inference is the paper's own and is not the cited work's.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Reword, or give the thermodynamic evidence.
- **Summary:** The cited source raises possible sub-phases and does not support the symmetry inference.

### F-07: Wave-vector change under pressure

**Claim (verbatim).** "There, neutron scattering finds a change of the ordering wave vector at temperatures as low as 1–2 K" (p. 6)

**Internal evidence.** Used to suggest low energy scales.

**Literature.** Ref. 10 (preprint) reports a small drift of k between 1.5 and 3 K, TN ≈ 3.5 K, under pressure [C-007].

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** A small temperature dependence of k from 1.5 to 3 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** Reword.
- **Summary:** A small drift, not a distinct change at 1–2 K.

### F-08: Fermi-surface reconstruction

**Check.** Ref. 35 (arXiv:2003.08986v1) reports evidence of a band-structure change from thermopower and Hall effect [C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6
- **Summary:** The cited thermopower and Hall study says so.

### F-09: Coupling of fluctuations to carriers

**Claim (verbatim).** "That they couple to the charge carriers is evident from the reduction of resistance below 10 K at high magnetic fields" (p. 6, Fig. 1c)

**Internal evidence.** Fig. 1c shows resistance falling below 10 K; it does not identify fluctuating magnetic objects.

**Literature.** None.

**Alternatives.** Coherence, or other scattering channels freezing out.

**Standard practice.** A probe of the fluctuations.

**Strongest reading.** Scattering falls below 10 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 1c
- **Would settle it:** Inelastic neutron or NMR data at field.
- **Summary:** The drop does not identify what scatters.

### F-10: Metals generically

**Claim (verbatim).** "light as well as heavy fermion metals should not generically show current driven instabilities, in line with experimental observations of linear transport in them" (p. 6)

**Internal evidence.** Follows from δk/kF estimates, which address a rigid shift only; the paper's own p. 5 cites heavy-fermion exceptions.

**Literature.** Refs. 26, 27 not opened.

**Alternatives.** Heating gives current-driven switching in many resistive metals with steep ρ(T).

**Standard practice.** Not applicable.

**Strongest reading.** A rigid Fermi-surface shift is negligible in most metals.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: pp. 5–6
- **Would settle it:** Restrict to intrinsic electronic mechanisms.
- **Summary:** Broader than the estimate that supports it.

## Group F summary

- Verdicts: 3 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
