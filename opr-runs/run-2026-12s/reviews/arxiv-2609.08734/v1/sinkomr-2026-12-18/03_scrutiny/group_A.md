# Group A: Background, samples and measurement methods

### A-01: Sputtered SnS films of four thicknesses

**Claim (verbatim).** "SnS thin films with four different thicknesses (82 nm, 199 nm, 616 nm, and 813 nm) were prepared using magnetron sputtering." (Sec. 1, p. 4)

**Internal evidence.** Thickness is shown by SEM (Fig. 1, A-02). Composition: Sn and S dot maps for the 199 nm film only (Fig. 2). Nothing else identifies the phase: no XRD, Raman or TEM, no atomic ratio, no deposition parameters, no substrate. The thin (a, b) and thick (c, d) films differ visibly in microstructure in Fig. 1 (fine grains versus columnar, fractured grains 100–300 nm wide).

**Literature.** Not applicable.

**Alternatives.** The films may be a mixture of Sn–S phases or non-stoichiometric (Sn- or S-deficient) SnS. Nothing in the paper excludes this; the p-type sign and S ≈ 270–400 μV/K at σ ≈ 10–35×10³ S/m are what a hole-doped SnS-like film would give, but they do not identify the phase.

**Standard practice.** A thin-film transport study reports deposition conditions, substrate, phase and orientation and stoichiometry, because S and σ depend on carrier concentration set by composition (P-1, P-2, P-20). A missing phase identification is more than optional here, because the mechanism arguments (E group) and the comparison with a crystal (D-01) turn on carrier concentration and structure.

**Strongest reading.** Four sputtered films containing Sn and S with SEM thicknesses of 82, 199, 616 and 813 nm were measured. That they are single-phase SnS of comparable stoichiometry is assumed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 1 p. 4; Figs. 1–2
- **Would settle it:** XRD (and Raman) of every film, plus quantitative composition (EDS/RBS/XPS) and the deposition parameters.
- **Summary:** thicknesses and Sn–S content shown; SnS phase, stoichiometry and deposition conditions not shown.

### A-02: SEM thicknesses

**Check.** Fig. 1a–d prints 81.96, 199.2, 615.9 and 812.8 nm, matching the stated 82, 199, 616 and 813 nm. Each value is a single line measurement on one cross-section with no uncertainty; the 616 and 813 nm cross-sections are rough (fractured) so a few-percent uncertainty is likely. It does not change a conclusion except as a 3–5% scale on σ and on TDTR thickness (Minor, P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the printed SEM labels match the stated thicknesses.

### A-03: EDS shows Sn and S

**Check.** Fig. 2 shows Sn and S dot maps with a band of both elements at the position expected for a 199 nm film (about 160–210 nm at the 500 nm scale bar, from pixel counts) plus a weaker S signal below the band. The statement is only that Sn and S are present; it does not show stoichiometry or absence of other elements, and it covers one of four films. As a statement about presence, it is established.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2 shows Sn and S in the 199 nm film; nothing more is claimed or shown.

### A-04: ZEM-3 "high precision and reliability"

**Claim (verbatim).** "The system ensures high precision and reliability of data across a wide temperature range from room temperature to approximately 800 ℃" (Sec. 2, p. 5)

**Internal evidence.** The sentence closes a generic instrument description. For these films nothing is given: no uncertainty on S or σ, no calibration or validation sample, no probe geometry, no substrate, no ΔT, no film width or length, no repeat. Fig. 3–5 have no error bars.

**Literature.** Borup et al. review the techniques used to measure the transport properties that enter zT [C-007, abstract only; the abstract says nothing specific about films, so no point below rests on it]. That film accuracy depends on substrate, contacts and geometry is the reviewer's own reasoning, labelled as such.

**Alternatives.** A systematic offset (substrate conduction, thermocouple offset, probe contact) would shift S and σ for all films alike and would not show as scatter.

**Standard practice.** An uncertainty and a validation on a reference material for the same geometry (P-3, P-5, P-26). Missing here.

**Strongest reading.** The instrument is of a type commonly used for S and σ; its accuracy for these films was not demonstrated.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2 p. 5; Figs. 3–5 (no error bars); C-007
- **Would settle it:** stated uncertainties on S and σ, the geometry and substrate, and a measurement of a reference film or bar.
- **Summary:** generic instrument statement; no calibration or uncertainty is given for these films.

### A-05: TDTR "accurate characterization"

**Claim (verbatim).** "TDTR provides accurate characterization of the thermal conductivity of nanoscale thin films" (Sec. 1, p. 4)

**Internal evidence.** Fig. 6 shows signals and fits (80–4000 ps, four temperatures per film) and Fig. 7 shows error bars of 6–11%, said to come from Eq. (3). The inputs (Al thickness, heat capacity, interface conductances, spot size) and their sensitivities are not listed, so the error bars cannot be checked. For the 82 and 199 nm films the signal at short delay scatters by roughly ±0.02–0.04 in ratio units (Fig. 6a, b) and the fit curves for different temperatures overlap.

**Literature.** TDTR is a standard method for thin-film κ, and Cahill's analysis is a model of heat flow in layered structures [C-006, abstract opened]. The treatment of interfaces in that model is not described in the abstract; the point about interface resistances under Alternatives is the reviewer's own reasoning. [C-008] (the paper's own ref. [26]) was reached at metadata level only.

**Alternatives.** For a film of 82–200 nm with κ ≈ 1–2.5 W m⁻¹ K⁻¹, the film's thermal resistance (t/κ ≈ 4–8×10⁻⁸ m² K W⁻¹) is comparable to plausible transducer/film and film/substrate interface resistances (order 10⁻⁸ m² K W⁻¹). A fit can then return an effective κ that mixes them (see C-04). The paper does not say how this was handled.

**Standard practice.** List fixed and fitted parameters with sensitivities, show that the fit is not degenerate (P-24), validate on a reference sample.

**Strongest reading.** TDTR is an appropriate technique; the reported κ values come with stated 6–11% uncertainties whose derivation is not shown. Accuracy for the thinnest films is not demonstrated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2 p. 5–6, Figs. 6–7; C-006
- **Would settle it:** the table of fit parameters with sensitivity coefficients for each film and temperature.
- **Summary:** method is standard and error bars are given, but inputs and sensitivities are not, so accuracy for 82–200 nm films is unshown.

### A-06: "inherently low thermal conductivity and high Seebeck coefficient" of SnS [8]

**Check.** The abstract of [8] (opened) reports "SnS is a promising thermoelectric material due to its high ZT of 0.6" with Ag doping, S above 400 μV/K and κ below 0.45 W m⁻¹ K⁻¹ at 873 K [C-004]. That supports "high Seebeck coefficient and low κ" for doped SnS at high temperature. Two notes: (i) [8] describes the gap as "relatively wide … 1.2 eV", whereas the paper's abstract calls SnS "narrow-bandgap" and invokes bipolar conduction on that basis (E-04); (ii) the paper's own comparator κ is 3.3 W m⁻¹ K⁻¹ at 300 K, which is not low in absolute terms. Neither changes the background claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [8]'s abstract reports high S and low κ in doped SnS; only the abstract was read.

### A-07: bulk SnS "inherently constrained" by point defects and band structure

**Claim (verbatim).** "the thermoelectric performance of its bulk counterpart is inherently constrained by intrinsic point defects (e.g., vacancies) and the material’s specific band structure" (Abstract, p. 1)

**Internal evidence.** Stated in the abstract without a reference or a measurement. Nothing in the paper measures defects or band structure.

**Literature.** The paper's own comparator [32] reports ZT ≈ 1.6 at 873 K in a bulk Se-alloyed SnS crystal with a power factor up to ~53 μW cm⁻¹ K⁻² at 300 K [C-001], so that bulk SnS is "inherently" limited is at least not the whole picture; it concerns what limit and at what temperature.

**Alternatives.** Not applicable; the statement is too general to test as written.

**Standard practice.** A limiting mechanism is cited or measured (P-14).

**Strongest reading.** Vacancy defects and band structure are commonly discussed limits of SnS; the paper does not show them.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract p. 1; C-001
- **Would settle it:** a cited or measured limit (carrier concentration range reachable by doping, defect formation energies, band-structure calculation) stated for a named temperature.
- **Summary:** a general background statement with no reference or measurement; vague as written.

### A-08: low-dimensionality as a mainstream strategy

**Check.** The idea that quantum-well and other low-dimensional structures can raise ZT is long established [C-005, abstract opened]; the statement is about the direction of the field, with [16] cited. [16] was not opened. The claim is routine background.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** established background; [16] not opened, C-005 supports the idea.

## Group A summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04 (B), A-05 (C)
- Registry changes made in this phase: none
