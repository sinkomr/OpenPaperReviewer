# Group D: Spin-orbit coupling and model

### D-01: Proximity SOC is surface-selective

**Check.** Proximity spin-orbit coupling arises from interfacial hybridization; Ref. [28] models it on the adjacent layer only [C-004]. This is about where such coupling acts, not whether it was measured here (D-02).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Short-range proximity coupling acts on the adjacent layer.

### D-02: WS2 used as spin-orbit probe

**Claim (verbatim).** "Here we use one-sided WS2 proximity in rhombohedral pentalayer graphene (R5G) as a surface-selective spin-orbit probe." (Abstract; Methods)

**Internal evidence.** The paper reports no weak (anti)localization, Landau-level crossing, Shubnikov-de Haas splitting or other determination of λ_I, and no WS2 twist angle. λ = 1 meV enters only the model.

**Literature.** In calculations the coupling magnitudes vary little with twist angle, except that the valley-Zeeman term vanishes at 30° [C-008]; the angle is not stated. Ref. [28] estimated its value from its own quantum Hall data [C-004]. The published Ref. [16] reports an R5G/WS2 device whose behaviour it takes as consistent with induced SOC [C-001]; that is not this device.

**Alternatives.** A weak or absent coupling (bubbles, a poor interface, unfavourable twist), in which case the D-asymmetry would have another origin.

**Standard practice.** An in-device measurement of the induced coupling and its D dependence, which a probe needs as calibration (P-12). (P-11, P-12)

**Strongest reading.** A device with WS2 on one side, whose phase diagram is D-asymmetric, was measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: no SOC measurement in Results or Methods; C-008
- **Would settle it:** λ_I measured in this device, for both signs of D.
- **Summary:** No measurement shows that spin-orbit coupling is induced in this device or how large it is.

### D-03: SOC does not reorganize fermiology

**Claim (verbatim).** "the self-consistent calculations in Fig. 3b indicate that the SOC perturbation does not qualitatively reorganize the Coulomb-dominated fermiology or layer polarization." (Sect. "Suppression..."; Fig. 3b; Eq. 12)

**Internal evidence.** Eq. (12) adds (λ_I/2)(−1)^f d†d to every active-band state with no layer index, so as written the coupling is a uniform flavor splitting. Fig. 3b shows |n↑−n↓| at 0 and 1 meV: the two maps have the same overall structure. The 1 meV map is less symmetric under D → −D near |D| ≈ 0.05 V/nm, which a uniform splitting should not produce, so the computed term may have been layer-weighted (or the difference is convergence noise). Layer polarization, Fermi surfaces and couplings above 1 meV are not shown.

**Literature.** Ref. [28] applies the coupling on the top layer only [C-004].

**Alternatives.** A layer-resolved term could shift the competition between states differently for the two signs of D.

**Standard practice.** The SOC term written with its layer projector, and layer densities and band structures with and without it (P-13). (P-12, P-13)

**Strongest reading.** In this model, 1 meV changes the flavor-polarization map only modestly.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. 12; Fig. 3b
- **Would settle it:** Recalculation with a layer-projected term, showing layer densities and Fermi surfaces at both signs of D.
- **Summary:** Flavor polarization changes little at 1 meV; layer polarization and Fermi surfaces are not shown, and Eq. 12 has no layer dependence.

### D-04: Value of the SOC strength

**Claim (verbatim).** "we take the value of λI = 1 meV following Ref. [28]." (Methods, "Effect of proximitized TMD")

**Internal evidence.** No sensitivity to λ is shown beyond 0 and 1 meV.

**Literature.** Ref. [28] uses λ_I = 1 meV in a model and estimates ≈0.7 meV from quantum Hall data, for bilayer graphene on WSe2 [C-004].

**Alternatives.** For WS2 and an unknown twist the value may differ.

**Standard practice.** Vary λ over a stated range. (P-12)

**Strongest reading.** A plausible order of magnitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** A measured λ_I, or a sweep over λ.
- **Summary:** Ref. [28] is bilayer graphene on WSe2, where 1 meV is a modelling value and 0.7 meV the estimate.

### D-05: Ising SOC and pairing symmetry

**Check.** E(K,↑) = E(K′,↓) under time reversal, while E(K,↑) − E(K′,↑) is of order λ_I. This holds for a fixed parent state; it says nothing about coupling-driven changes of the parent, which E-05 and E-07 need.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Time-reversal partners stay degenerate under Ising coupling while same-spin intervalley partners are split.

### D-06: Fock calculation location

**Check.** Fig. 3i,j are labelled position 5, the SC1 position, and no candidate-state result at SC2 is shown; "SC2" appears to need to read SC1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Fig. 3i,j labels
- **Would settle it:** A corrected methods sentence.
- **Summary:** The candidate-state bands shown are at position 5, which is SC1, not SC2.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
