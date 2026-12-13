# Group C: D dependence and the model

Re-read: p. 1 para 1, p. 2 last paragraph, p. 3 (both columns), p. 4 left column, Figs. 2-3 (Fig. 3 at 250 dpi); sources C-005, C-006, C-007, C-008, C-009, C-010.

### C-01: Out-of-plane vibrations can modulate the moiré potential and enhance interlayer EPC

**Check.** This is stated as a possibility ("can"). The physical argument is sound: the moiré potential depends on interlayer separation, so a vibration that changes the separation modulates it. The paper's model is built on this premise (Figs. 2-3). As a premise, it is supported by the argument and is consistent with the data. Whether it is the mechanism actually at work is judged in C-06 and C-07.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Group 1 transitions carry oscillator strength, Group 2 dominate EPC

**Claim (verbatim).** "Group 1 transitions exhibit much stronger optical oscillator strength (Fig. 2(b)), whereas Group 2 transitions, which are unique to moiré materials, dominate the interlayer EPC strength (Fig. 2(c))." (p. 3)

**Internal evidence.** Fig. 2(b): I1 has a dipole-strength peak of about 4.2 a.u. near 40 meV, and I4 a broad peak of about 0.5 a.u. near 75 meV. I2 and I3 are near zero. Fig. 2(c): I3 reaches about 1.9 a.u. and I2 about 0.6 a.u., while I1 is about 0.5 a.u. at its onset and I4 is small. The figure therefore shows what the sentence says, for I1-I4 at Δ = 40 meV. The momentum argument on p. 3 is internally consistent: the photon carries negligible momentum, so it couples same-k states, while a perturbation proportional to Σ Vj e^{iGj·r} couples states differing by Gj. The calculation itself (Hamiltonian parameters, the EPC operator, the normalization of the a.u. scales) is in the SM and could not be checked (P-2).

**Literature.** The tight-binding and moiré-potential models cited ([18], [55]-[58]) are established. Their records match (Phase 1). Their content was not re-read for this claim.

**Alternatives.** The ranking is a model result and could depend on the choice of Vj and of the EPC operator. Only I1-I4 at one Δ are shown, and the claim covers all of Group 2.

**Standard practice.** Model parameters and code, or a full specification, should be available (P-2). This is a reproducibility gap, not a reason to doubt the result as presented.

**Strongest reading.** Within the authors' model at Δ = 40 meV, the same-momentum transitions carry the dipole and the moiré-umklapp transitions carry the EPC, for the representative transitions shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b)-(c), p. 3

### C-03: B and N contributions add constructively

**Claim (verbatim).** "the out-of-plane displacements of B and N atoms modulate the wavefunction overlap and the amplitude of moiré potential with the B and N contributions adding up constructively (see Supplemental Material [42])" (p. 2)

**Internal evidence.** The argument is only in the SM, which was not available. In a ZO mode, B and N move in opposite directions along z, so whether their effects on the moiré potential add or cancel depends on the opposite signs of the B and N site potentials. This is plausible, but it is not shown in the main text.

**Literature.** None checked.

**Alternatives.** If the contributions partly cancelled, the coupling would be weaker than modelled. Since η is a free scale (C-05), the fit would absorb this.

**Standard practice.** A short derivation in the main text or in an available SM (P-2).

**Strongest reading.** Asserted; the evidence is in material not available.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** the SM derivation of the ZO-induced change of the moiré potential, with the signs of the B and N terms

### C-04: Mapping from D to Δ

**Claim (verbatim).** "The correspondence between D and ∆ is described in the Supplemental Material [42]." (p. 4)

**Internal evidence.** Fig. 3(b) plots the fitted γ and EΩ against Δ, but the measured quantity is D (Fig. 1d, −0.38 to −0.71 V/nm). The conversion, and any screening model in it, is in the SM. The data points span Δ ≈ −100 to −40 meV and +40 to +85 meV. A different D-to-Δ conversion would stretch or shift these points relative to the calculated curves.

**Literature.** For bilayer graphene, Tang et al. state in their methods an explicit closed-form approximation of Δ as a function of D, from self-consistent tight-binding calculations, valid for D < 3 V/nm (C-005). This is the kind of mapping needed here; TLG requires its own.

**Alternatives.** Not applicable.

**Standard practice.** The mapping should be given with its parameters and uncertainty (P-22, P-34).

**Strongest reading.** A mapping was used; its form is not available.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Fig. 3(b); C-005
- **Would settle it:** the D-to-Δ relation with its parameters, and Fig. 3(b) replotted against D

### C-05: Good agreement with one adjustable parameter

**Claim (verbatim).** "Using η as an adjustable parameter, with an intrinsic broadening γ0 = 0.12 meV and an intrinsic (bare) ZO-phonon energy E0 = 101.93 meV, consistent with previously reported values of ∼102 meV [33, 59–61], we find a good agreement between the fitting results and calculated values" (p. 3-4)

**Internal evidence.** In Fig. 3(b) the curves follow the data's main features: γ rising towards −100 meV and peaking near +70 meV; EΩ dropping steeply above +60 meV. One η scales both γEPC and EEPC, which is a real constraint. There are discrepancies. At Δ ≈ −95 meV the data (0.72-0.77 meV) lie above the curve (about 0.57 meV). At +85 meV, one EΩ point (101.3 meV) lies about 0.3 meV below the curve. The plotted values also depend on γ0 and E0. E0 is quoted to 0.01 meV, which suggests it was fitted, and the paper does not say whether γ0 and E0 were fitted or fixed independently (P-38). So the comparison may have three adjustable parameters. No data exist for |Δ| < 40 meV, where the model predicts its sharpest feature, the γ minimum of about 0.3 meV near Δ = 0 (P-19). The placement of the points also depends on C-04.

**Literature.** E0 agrees with the reported ZO energies: ≈103 meV (C-008), ~820 cm⁻¹ = 101.7 meV (C-009), 102.5 meV DFT (C-010).

**Alternatives.** With three parameters and two gentle trends, a model of a different coupling could also fit, unless its Δ dependence differs in shape. The sharp drop of EΩ above +60 meV, reproduced with the same η, is the most discriminating feature shown.

**Standard practice.** Report which parameters were fitted, a goodness of fit, and residuals (P-35, P-37, P-38). These are needed to call the agreement quantitative (C-07). For the qualitative statement "good agreement", the figure is sufficient.

**Strongest reading.** With η and the offsets γ0 and E0, the model reproduces the main Δ trends of γ and EΩ over the measured range |Δ| ≈ 40-100 meV, with a few points off by up to about 0.2-0.3 meV.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), p. 3-4; C-008; C-009; C-010

### C-06: D dependence shows coupling to the moiré continuum rather than zone folding

**Claim (verbatim).** "Because D tunes the electronic spectrum without changing the lattice periodicity, this agreement indicates that the phonon feature originates from coupling to the moiré electronic continuum rather than from zone folding." (p. 4; abstract: "Displacement field-dependent measurements confirm …")

**Internal evidence.** The D dependence of γ and EΩ (B-06, Fig. 3b) shows that the phonon is renormalized by the graphene electrons, and that the renormalization follows the calculated moiré-EHP spectrum (C-05). That is real evidence for electronic involvement. The inference has two weak points. (1) "Zone folding" is not defined. A moiré-folded hBN phonon (q = Gj folded to Γ) would also sit at about 102 meV, because the ZO branch is flat near Γ. Such a mode would also be renormalized by graphene electrons in a D-dependent way, so D dependence alone does not separate the two. The paper's own mechanism uses momentum transfer Gj (p. 3), which is a form of moiré umklapp. (2) The abstract's "confirm" rests on the agreement in C-05, whose free parameters and D-to-Δ mapping (C-04) are not fully specified, and on data at |Δ| ≥ 40 meV only.

**Literature.** In graphene systems, D-tuned phonon width and energy are standard evidence of EPC with interband transitions (C-005, C-006, C-007). This supports "coupling to an electronic continuum", not specifically "moiré".

**Alternatives.** (i) Zone-folded hBN phonon renormalized by graphene electrons. (ii) Coupling to a non-moiré continuum (intraband or plasmonic) that also changes with D (B-05). The model comparison favours moiré EHPs over (ii). Nothing shown separates (i) from the paper's mechanism, and the two may not be fully distinct.

**Standard practice.** A test of the moiré origin needs a variation of λM at fixed D (D-03 is the attempt, in the SM), or a matched non-aligned device measured over the same D range (P-9, P-11).

**Strongest reading.** The D dependence shows that the 102 meV mode couples to the TLG electronic continuum, with Δ dependence matching the moiré-EHP model over the range measured. It does not by itself exclude a zone-folding contribution, and "confirm" overstates it.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig. 3(b), p. 3; C-005
- **Would settle it:** the same D series on a non-aligned TLG device with matched hBN, or on aligned devices of different λM, showing the width and shift vanish or scale as the moiré model predicts

### C-07: The model demonstrates the role of the moiré quantitatively

**Claim (verbatim).** "We model the interlayer EPC in the TLG/hBN moiré system with calculable wavefunctions and obtain results consistent with the experimental observations, demonstrating quantitatively the role of the moiré superlattice." (p. 2)

**Internal evidence.** The model's absolute EPC scale is set by the free parameter η (Fig. 3a scales are in a.u.), and the offsets γ0 and E0 are adjustable or of unstated origin (C-05). What is predicted is the shape of γ(Δ) and EΩ(Δ) at one λM, and the ratio of width to shift through a common η. The magnitude of the coupling is not predicted. The model's λM dependence (Fig. 3a) is not compared with TLG data. The D-to-Δ mapping is unavailable (C-04). The summary (p. 5) goes further: "the microscopic mechanism is established here for ABC-TLG/hBN through detailed modeling".

**Literature.** Not needed beyond C-05.

**Alternatives.** As in C-06: the shape agreement over |Δ| ≥ 40 meV is good evidence but leaves room for other couplings with similar Δ dependence.

**Standard practice.** A quantitative demonstration would give the fitted η with its uncertainty and an independent estimate of it (for example from the moiré potential's dependence on interlayer distance), a goodness of fit, and the D-to-Δ mapping (P-22, P-38).

**Strongest reading.** The moiré EPC model, with one fitted scale and two offsets, reproduces the measured Δ dependence of the phonon width and energy at λM ≈ 14.5 nm. This is consistent with the moiré mechanism, but it is a shape comparison, not a quantitative demonstration.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 2, p. 3-4, p. 5
- **Would settle it:** an independent estimate of η compared with the fitted value, and data at |Δ| < 40 meV testing the predicted γ minimum

### C-08: Off-resonant EHPs below the phonon energy give a peak-like response

**Claim (verbatim).** "Over the displacement-field range in our experiment, the dominant electronic resonances lie predominantly below the ZO-phonon energy, so their contributions tend to add rather than cancel, giving the dressed phonon a substantial optical dipole." (p. 4)

**Internal evidence.** Fig. 2(b) at Δ = 40 meV places the strongest dipole (I1) near 40 meV and I4 near 75 meV, both below 102 meV. The claim says this holds over the experimental D range, and the full I1-I9 energies are in Fig. S4 (not available). The argument (the off-resonant contributions from below and above have opposite signs) is standard. It is consistent with the large |q| seen (B-04).

**Literature.** The q ≈ 0 dip-like regime for a strong resonance near the phonon is documented in BLG (C-005) and in few-layer graphene (C-007).

**Alternatives.** None that changes this qualitative explanation. It is an interpretation within the model.

**Standard practice.** Not applicable beyond making Fig. S4 available.

**Strongest reading.** For the case shown, the dipole-carrying transitions lie below the phonon, consistent with a peak-like response.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), p. 4; C-005; C-007

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-05, C-06, C-07 (E-01)
- Registry changes made in this phase: none
