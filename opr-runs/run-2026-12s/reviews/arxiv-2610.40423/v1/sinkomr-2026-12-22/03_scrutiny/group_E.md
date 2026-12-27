# Group E: Band structure and mechanism

### E-01: Band anisotropy from DFT

**Check.** Fig. 1d,e show the anisotropic dispersion, and [C-003] reports strongly anisotropic transport.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-003
- **Summary:** Standard CrSBr band anisotropy, consistent with transport.

### E-02: Stark staircase

**Check.** Fig. 5a shows layer-split bands for an undoped six-layer cell. The result holds for the model; whether the field is uniform in a doped 30 nm channel is judged under E-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** Expected for a six-layer cell in an applied field; screening in the device is a separate issue.

### E-03: D sign and confinement for I along a

**Claim (verbatim).** "For I ∥ a, a positive D places layer 1 at the bottom of the ladder, confining Γ–X electrons to the injection layer even after spin filtering is lifted." (Results, p.12; Fig. 5c)

**Internal evidence.** Fig. 5 is an equilibrium band calculation; no transport or screening calculation is shown. 30 nm is about 38 layers at 0.791 nm [C-001], not 6.

**Alternatives.** Screening confines the gate field near the surfaces: a sheet density of 5.5×10^12 cm^-2 is enough to terminate 1 V/nm (ε0E/e), within the n range of Fig. 4. Band bending near the bottom contact could give the D dependence without a staircase.

**Standard practice.** P-6.

**Strongest reading.** In a thin undoped model, a field offsets layer states by an amount comparable with the Γ–X width.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Fig. 4b
- **Would settle it:** Self-consistent Poisson calculation for the real thickness and density, or a thickness series.
- **Summary:** Rests on an undoped six-layer calculation with a uniform field applied to a doped 38-layer channel.

### E-04: No energy penalty along b

**Claim (verbatim).** "for I ∥ b, a continuum of states (up to eVD ) enables interlayer tunnelling (by changing k-state) without energy penalty" (Results, p.13)

**Internal evidence.** No calculation of interlayer transmission or momentum relaxation is shown.

**Alternatives.** Both current directions use the same occupied states near the band edge, which extend in kx and ky. A direction dependence more naturally follows from the ratio of in-plane to interlayer resistance (current spreading), which the circuit model treats.

**Standard practice.** P-6, P-9.

**Strongest reading.** Dispersive states along Γ–Y overlap between shifted layers at higher energy; whether carriers reach them depends on density and temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** Layer-to-layer transmission at the Fermi level for the gated structure.
- **Summary:** Interlayer transfer is a vertical process; the in-plane current direction does not choose which k states tunnel.

### E-05: Mechanism assignment and quantification

**Claim (verbatim).** "We show that negative MRR arises predominantly from interlayer spin filtering, whereas positive MRR is governed by an intralayer mechanism, and we quantify their anisotropic contributions." (Discussion, p.18)

**Internal evidence.** Saturating NMR at the switching fields is seen (Figs. 1, 4). The "quantification" is the fit of Fig. 6 with parameters fitted at each D and terms assumed to be interlayer (negative) and intralayer (positive plus a small negative term).

**Literature.** Interlayer spin filtering in CrSBr NMR is established [C-006, C-002]. Positive MR in monolayers [C-002] supports an intralayer PMR, though with a defect origin.

**Alternatives.** Contact-resistance changes; interlayer contributions to PMR through redistribution.

**Standard practice.** P-9: thickness series or vertical and lateral devices together.

**Strongest reading.** Negative MRR in this multilayer is mainly interlayer spin filtering, consistent with prior work; a positive intralayer term is consistent with the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6; C-002; C-006
- **Would settle it:** Monolayer and multilayer devices from one crystal, measured with the same gates.
- **Summary:** Spin-filtering NMR is well supported; the intralayer origin of PMR and the split between terms rest on a fitted model.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
