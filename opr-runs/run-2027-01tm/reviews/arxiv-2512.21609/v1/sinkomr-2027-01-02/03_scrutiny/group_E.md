# Group E: Hartree-Fock theory

### E-01: the state can originate from flat-band / remote-band entanglement

**Claim (verbatim).** "We further demonstrate such a state can originate from the entanglement between the low-energy moiré flat bands and high-energy remote bands according to the Hartree-Fock calculation." (Abstract)

**Internal evidence.** HF in 8 + 8 bands per flavour finds a spin-valley polarized state with occupied bands of C = 0 and +1 (Figs. 4(a), (d)–(f)). No decomposition of the occupied HF bands onto non-interacting bands is shown, and no calculation with the remote bands removed. The V1 = 0 row of Fig. 4(a) also has gapped |C| = 1 states, so the result does not need the moiré potential to be finite; what role "moiré flat bands" play is not isolated.

**Literature.** HF in rhombohedral graphene depends on the subtraction scheme [C-009]; only the charge-neutrality scheme is used. A doubly degenerate |C| = 1 state at ν = 2 has been obtained in thinner multilayers with or without hBN [C-012].

**Alternatives.** (a) Interaction-driven translation-symmetry-breaking (anomalous-Hall-crystal-like) physics, suggested by the V1 = 0 row. (b) A single-band mechanism with unequal flavour occupation. (c) Scheme or mesh dependence.

**Standard practice.** Band-weight analysis, cutoff and mesh convergence, second subtraction scheme (P-23).

**Strongest reading.** Within this model and scheme, HF can give a gapped state with total |C| = 1 at ν = 2 whose two bands have C = 0 and 1. The attribution to remote-band entanglement is a plausible interpretation.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Methods 5; C-009
- **Would settle it:** remote-band weight of the occupied HF states, and HF repeated with the projection narrowed until the state disappears.
- **Summary:** HF yields |C| = 1; that remote-band entanglement is its origin is not tested.

### E-02: gapped |C| = 1 over a broad range

**Check.** Fig. 4(a): of 24 grid points 7 are gapless, 1 undetermined and 16 gapped, all with |C| = 1. This is a statement about the model as computed (one mesh, one scheme, εr = 5); robustness to those is not shown (P-23).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** matches the phase diagram as computed.

### E-03: chirality reversed by V, hence by the applied field

**Claim (verbatim).** "The chirality of the Chern state can be switched between C = 1 and C = -1 by tuning V … demonstrating that the chirality can be reversed by tuning the applied electric displacement field." (p. 5)

**Internal evidence.** In Fig. 4(a) C = −1 occurs at V = 12 meV and C = +1 at V = 16–24 meV. No relation between V and D is given, and the model has no C = 0 phase between them, unlike the experiment.

**Literature.** Not applicable.

**Alternatives.** Mapping of the experimental D window (0.82–0.89 V/nm) onto V may not include the boundary.

**Standard practice.** State V(D) (P-23).

**Strongest reading.** In the model the Chern sign depends on V.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a)
- **Would settle it:** a self-consistent or estimated V(D) placing the transition within the measured range.
- **Summary:** shown for V in the model; the link to the applied D is assumed.

### E-04: R8G bands significantly flatter than R5G

**Claim (verbatim).** "under the same interlayer potential V and the same twist angle θ between hBN and RMG, R8G exhibits significantly flatter bands than R5G" (p. 5)

**Internal evidence.** Figs. 4(b), (c): the lowest R5G conduction band is nearly flat (about 26 meV, width of a few meV at most). R8G has a denser cluster of low bands between about 43 and 57 meV, whose lowest members disperse by several meV. The R8G lowest band is not visibly flatter; what differs is how closely the bands crowd. No bandwidths are given.

**Literature.** Not applicable.

**Alternatives.** "Flatter" may mean the group of low bands spans a narrower window.

**Standard practice.** Give bandwidths and gaps (P-16).

**Strongest reading.** R8G has more nearly degenerate low conduction bands than R5G at these parameters.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(b), (c)
- **Would settle it:** a table of bandwidths and band separations for both.
- **Summary:** the plots show denser R8G bands, not clearly flatter ones.

### E-05: HF bands computed at V = 24 meV

**Claim (verbatim).** "we plot the Hartree-Fock band structure of V = 24meV, V1 = 8meV in Fig. 4(d)" (p. 5)

**Internal evidence.** The caption of Fig. 4 says Fig. 4(d) is at V = 20 meV. The star in Fig. 4(a) is at V = 24 meV.

**Literature.** Not applicable.

**Alternatives.** Typographical error in one of the two.

**Standard practice.** P-14.

**Strongest reading.** Fig. 4(d) is at V = 20 or 24 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5; Fig. 4 caption and star
- **Would settle it:** correction of the text or caption.
- **Summary:** text and caption give different V for the same panel.

### E-06: Berry curvature of the two bands

**Check.** Figs. 4(e), (f) show sign-changing Ω for the C = 0 band and positive Ω everywhere for the C = +1 band.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** as plotted.

### E-07: explains absence in R5G/hBN

**Claim (verbatim).** "This may provide a possible explanation for the absence of a similar half-filling QAHE in previously studied R5G/hBN devices [3,5]." (p. 5)

**Internal evidence.** No HF calculation is shown for R5G; only its non-interacting bands. 

**Literature.** The preprints of Lu et al. and Waters et al. mention no quantum anomalous Hall state at ν = +2 in R5G/hBN [C-006, C-007]; Lu et al. mention correlated insulators at ν = 2 for D < 0. This is consistent with the premise, but is an absence of report, not a demonstrated null.

**Alternatives.** Differences in twist angle (0.26° here against larger moiré density elsewhere), disorder, or D range.

**Standard practice.** Run the same HF for R5G (P-6).

**Strongest reading.** A hypothesis, hedged as such.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Figs. 4(b), (c); C-006, C-007
- **Would settle it:** identical HF for R5G at the same θ showing no |C| = 1 state at ν = 2.
- **Summary:** the comparison calculation that would support it is not shown.

### E-08: model parameters from Ref. [33]

**Check.** The preprint of [33] tabulates vF = 542.1, v3 = 34, t1 = 355.16, t2 = −7 meV and VISP ≈ 16.65 meV, as quoted [C-008]. It gives ψ = 16.55° for this stacking where the paper takes 16.65° (p. 8); V1 of several meV is consistent. The ψ difference is too small to matter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** quoted parameters match the preprint of [33]; ψ differs by 0.1°.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
