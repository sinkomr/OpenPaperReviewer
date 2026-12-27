# Group B: Angle-dependent MR of the 10-nm Fe85Mn15 film

Re-read: p.2–3 text, Eqs. (1)–(3), Fig. 2 rendered at 220 dpi.

### B-01: ρ1, ρ2, ρ3 from the in-plane fit

**Check.** In Fig. 2(c) the half-sum (orange) has amplitude about 0.085 μΩ·cm and the half-difference (green) about 0.047 μΩ·cm with no visible fourfold part, matching ρ1 = 0.0842, |ρ2| = 0.0470 and ρ3 ≈ 0. No fit uncertainties are given (P-42); the values are well determined by eye, so this is a note.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: Parameter-free out-of-plane predictions from the cubic theory

**Check.** Recomputing Eqs. (2)–(3) with the B-01 values gives amplitudes 0 (θ = 0°, yz), 0.047 (θ = 45°, yz), −0.037 (θ = 0°, zx) and −0.084 μΩ·cm (θ = 45°, zx), matching the blue curves of Fig. 2(d)–(g). The zero at θ = 0° in the yz plane follows from cubic symmetry alone (the [010] and [001] axes are equivalent for current along [100]). The abstract of [22] [C-009] confirms a cubic theory with universal angular dependences verified on Fe30Co70; [23] [C-012] (abstract) treats Fe(001) films. The prediction is valid for a cubic crystal; that a strained film is not cubic is what the residual then measures.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: Out-of-plane data deviate from the cubic prediction

**Check.** Fig. 2(d) shows a cos2β oscillation of about ±0.057 μΩ·cm where the cubic prediction is zero; panels (e)–(g) differ from the blue curves by similar amounts. The four panels show visibly different curves (P-6).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: A common twofold residual, average 0.0567 μΩ·cm

**Claim (verbatim).** "Subtracting the conventional AMR contribution reveals a robust twofold residual … We denote its amplitude by ρε and obtain an average value of 0.0567µΩ · cm." (p.2)

**Internal evidence.** Data minus prediction, read from Fig. 2: (d) +0.057 − 0 ≈ 0.057; (e) ≈ 0.105 − 0.047 ≈ 0.058; (f) ≈ +0.020 − (−0.037) ≈ 0.057; (g) ≈ −0.027 − (−0.084) ≈ 0.057 μΩ·cm, all with maximum resistivity for M ∥ z. The four residuals agree in sign, phase and amplitude to within plotting precision, and the single-parameter black curves follow the data in all four panels. Individual amplitudes and uncertainties are not reported (P-18, P-21), and the temperature is not stated.

**Literature.** None needed.

**Alternatives.** A misalignment of the rotation plane would mix in-plane AMR into the out-of-plane scans; it would not give the same residual in both planes and both current directions. Nothing seen suggests it.

**Standard practice.** Fit uncertainties and the four separate amplitudes would let a reader judge "essentially the same"; this is good to have, not needed given the visual agreement.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-05: An additional MR contribution beyond conventional cubic AMR

**Claim (verbatim).** "The persistence of this residual across different crystallographic orientations, together with its absence in the in-plane geometry, identifies an additional MR contribution beyond conventional cubic AMR." (p.2)

**Internal evidence.** The θ = 0° yz rotation (Fig. 2d) is the decisive panel: in a cubic crystal it must have no twofold term, and it has one of 0.057 μΩ·cm. The in-plane data are fully described by the cubic form (Fig. 2c). The residual is θ-independent.

**Literature.** That cubic symmetry forbids this term and tetragonal distortion along [001] allows a term in the out-of-plane magnetization component is standard in the phenomenological expansion [C-001].

**Alternatives.** Any lowering of symmetry along z (strain, interfaces, shape) produces such a term; that is the question for Groups C and D, not for this claim, which only says the term is beyond cubic AMR.

**Standard practice.** One film, one temperature (not stated), one device per direction (P-43). Repetition on a second 10-nm film would be good practice; the thickness series partly serves this.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: The "previously unexplored regime Δρ1 ≈ 0"

**Claim (verbatim).** "In contrast, the additional MR observed here falls into the previously unexplored regime ∆ρ1 ≈ 0, naturally yielding equivalent out-of-plane responses with no in-plane counterpart." (p.3)

**Internal evidence.** The residual (B-04) does have Δρ1 ≈ 0 in the sense of the two-vector form.

**Literature.** The cited [25] [C-002] says "To our knowledge, the case of Δρ1≃0 is yet to be observed", so the citation supports the novelty statement as of 2023. However, the phenomenology of a term in the out-of-plane magnetization component, linear in vertical strain, in tetragonally distorted cubic ferromagnets was set out and measured against strain in (Ga,Mn)As [C-001]; there it sits on top of the cubic AMR, but it is the same term. Not cited.

**Alternatives.** Not applicable.

**Standard practice.** Prior work on strain-dependent tetragonal AMR (P-47) should be acknowledged.

**Strongest reading.** Isolating a pure Δρ1 ≈ 0 component in a single-layer metal film is new as far as [25] reports; the underlying tetragonal term has been described before.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-001
- **Would settle it:** a discussion relating ρ9 to the strain-linear tetragonal resistivity parameters of the existing expansion [C-001].

### B-07: Exclusion of the geometric size effect

**Claim (verbatim).** "The geometric size effect generally produces a higher resistance for magnetization along the in-plane y direction than along the out-of-plane z direction [26–28], opposite to the behavior observed here." (p.3)

**Internal evidence.** In Fe85Mn15 ρε > 0, i.e. ρ(M ∥ z) > ρ(M ∥ y) (Fig. 2d), opposite to the sign stated for the size effect, so for Fe85Mn15 the argument holds as far as signs go (a size effect could still coexist and reduce the residual). In Fe50Co50, ρε < 0 (Fig. 3b; Eq. 10 defines ρε = ½[ρ(mz=1) − ρ(mz=0)]), i.e. ρ(M ∥ z) < ρ(M ∥ y): the same sign as the size effect as described. The paper offers no other argument against the size effect in Fe50Co50, where it is also expected to grow as films get thinner.

**Literature.** The abstract of [26] [C-005] reports size effects in Ni films that "depend on the electronic structure"; it does not state the sign in the abstract. [27] [C-004] (abstract) reports that all four kinds of MR angular correlation, including size-effect and interfacial ones, occur in Fe films depending on thickness, texture, interface and morphology, and that a correlation should not be used as the sole criterion of origin. [28] was not opened. The sign statement therefore rests on sources not read in full.

**Alternatives.** For Fe50Co50, the size effect remains open.

**Standard practice.** P-9: an alternative should be tested by measurement, e.g. by the dependence of the residual on the ratio of thickness to mean free path, or by the field dependence.

**Strongest reading.** The geometric size effect cannot be the source of the positive ρε in Fe85Mn15; it is not excluded for the negative ρε in Fe50Co50.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (10), Fig. 2(d), Fig. 3(b); C-004
- **Would settle it:** an estimate or measurement of the size-effect contribution in the Fe50Co50 series (mean free path from the measured resistivity, against thickness).

### B-08: Field independence rules out ordinary MR

**Claim (verbatim).** "Furthermore, field-dependent measurements (Supplemental Note S2 [29]) show that the amplitude of the additional MR remains essentially unchanged with magnetic-field strength, ruling out ordinary MR [30, 31]." (p.3)

**Internal evidence.** The data are only in Supplemental Note S2, not supplied. Note that ordinary MR in a metal depends on the angle between H and J and would itself give ρ(α) = ρ(γ), not the observed pattern, so it is an unlikely source in any case; ordinary MR is significant in Fe(001) films [C-012].

**Strongest reading.** Cannot be judged without S2.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p.3, Supplemental Note S2 not supplied
- **Would settle it:** the field dependence of ρε (S2).

### B-09: "Cannot be explained by established magnetoresistance mechanisms"

**Claim (verbatim).** "The observed angular symmetry therefore represents a distinct MR response that cannot be explained by established magnetoresistance mechanisms." (p.3)

**Internal evidence.** The paper excludes cubic AMR (B-05), the size effect (B-07, only for Fe85Mn15) and ordinary MR (B-08, in missing S2).

**Literature.** The paper's own framework source [25] [C-002] derives ρxx = ρ0 + Δρ1 mx² + Δρ2 mz² from two vectors, "the magnetization of the bilayer, and the other is an interfacial field perpendicular to the heterostructure interface"; [24] [C-003] (abstract) reports giant unusual MR "in single-layer magnetic metals" attributed to the magnetization and an "interfacial electric field". A z-directed interfacial field, which every film has (MgO below, Al cap above), allows exactly an mz² term with ρ(β) = ρ(γ) and none in-plane. Tetragonal AMR in strained cubic ferromagnets [C-001] gives the same term. These are established frameworks with the observed symmetry.

**Alternatives.** Interfacial (two-vector) MR; strain-dependent tetragonal AMR (which is what the paper then proposes, under a new name). The paper does not test the interfacial alternative, e.g. by changing the cap or the substrate at fixed strain.

**Standard practice.** P-9, P-48.

**Strongest reading.** The symmetry is not that of cubic AMR, spin-Hall-type MR or (in Fe85Mn15) the size effect. It is the symmetry of established uniaxial (interfacial or tetragonal) terms.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-002; C-001; C-003
- **Would settle it:** films of the same thickness and different strain (different substrates or buffers) and of the same strain with different interfaces (cap or substrate changed).

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-04 (D-03, E-06), B-05 (F-01), B-09 (F-01)
- Registry changes made in this phase: none
