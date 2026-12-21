# Group A: Background, samples and methods

Figure values are those listed in `00_extraction.md`, read from 450 dpi crops. Citation ids refer to the citations table (`citations.json`, and Appendix B of the synthesis).

### A-01: SnS as a narrow-gap thermoelectric candidate

**Claim (verbatim).** "SnS as an environmentally friendly, cost-effective, and earth-abundant narrow-bandgap semiconductor material, has demonstrated significant application potential in the field of medium-temperature thermoelectric conversion." (Abstract 1)

**Internal evidence.** Asserted in the abstract; Sec. 1 (p. 3) supports the potential by citing [8] and [12].

**Literature.** The abstract of [8] calls SnS "a promising thermoelectric material due to its high ZT of 0.6 despite its relatively wide band gap of 1.2 eV" [C-002]. The abstract of [32] reports ZT of about 1.6 at 873 K in SnS-based crystals [C-001]. Both support the potential. The paper's own reference [8] describes the gap as relatively wide, not narrow.

**Alternatives.** Not applicable to a background statement.

**Standard practice.** A background statement should match the cited sources (P-14).

**Strongest reading.** SnS is an earth-abundant compound with demonstrated thermoelectric potential; "narrow-bandgap" is not how the cited source describes it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** C-002; C-001
- **Would settle it:** replacing "narrow-bandgap" by the gap value from the cited source.
- **Summary:** The potential of SnS is supported by the cited work; the paper's own reference [8] calls its 1.2 eV gap relatively wide, not narrow.

### A-02: Bulk SnS limited by point defects and band structure

**Claim (verbatim).** "the thermoelectric performance of its bulk counterpart is inherently constrained by intrinsic point defects (e.g., vacancies) and the material’s specific band structure." (Abstract 2)

**Internal evidence.** Asserted. The statement is not repeated in the body and no reference or data is attached to it anywhere in the paper.

**Literature.** Not checked beyond the abstracts opened: [8] attributes the gain from Ag doping to improved electrical conductivity [C-002], which is compatible with a carrier-limited undoped material but does not state the claim.

**Alternatives.** Not applicable.

**Standard practice.** A statement that motivates the work needs a source or data (P-14).

**Strongest reading.** A plausible motivation, not something the paper shows or cites.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract 2, no reference or data in the body
- **Would settle it:** a citation that identifies which defects and which band-structure features limit bulk SnS.
- **Summary:** The statement is asserted in the abstract with no reference or data anywhere in the paper.

### A-03: Low-dimensional engineering as a pivotal strategy

**Claim (verbatim).** "Low-dimensional engineering has emerged as a pivotal strategy for overcoming these limitations and enhancing thermoelectric performance." (Abstract 3; Sec. 1, p. 3)

**Internal evidence.** By citation in Sec. 1: [16]-[19].

**Literature.** [18] was read in full [C-003]. It supports enhancement by confinement only under a condition: "The power factor is enhanced for one- and two-dimensional semiconductors when L is smaller than Λ", and "when L is larger than Λ, bulk semiconductors may give a higher power factor". The thermal de Broglie wavelengths it uses are 4.5 nm (Si), 5 nm (PbTe) and 32 nm (Bi). [16] (record title: bulk thermoelectrics with all-scale hierarchical architectures) is about nanostructured bulk material, not low-dimensional systems; it was not opened.

**Alternatives.** Not applicable.

**Standard practice.** A cited result should be applied within its conditions (P-26).

**Strongest reading.** Low-dimensional structures are an established route to better thermoelectric performance when the confined dimension is below the carrier's thermal de Broglie wavelength (a few nanometres to tens of nanometres); the cited theory does not extend this to films of 82 to 813 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003
- **Would settle it:** stating the size condition of [18] and where the present films sit relative to it.
- **Summary:** The cited theory [18] supports enhancement only for confinement lengths below the thermal de Broglie wavelength, a condition the statement omits.

### A-04: SnS films of four thicknesses were prepared by sputtering

**Claim (verbatim).** "SnS thin films with four different thicknesses (82 nm, 199 nm, 616 nm, and 813 nm) were prepared using magnetron sputtering." (Sec. 1, p. 4; Abstract 4; title)

**Internal evidence.** Fig. 1 shows four films of the stated thicknesses under Al layers. Fig. 2 shows Sn and S in a band in the 199 nm sample. Nothing else characterizes the films: no diffraction or Raman data, no Sn:S ratio, no deposition conditions, no substrate (extraction, Sec. 4). The other three films have no composition data at all.

**Literature.** None needed for what is missing. The electrical data make the question sharper: the films show σ ≈ 3×10⁴ S/m with a power factor of 30 to 35 μW cm⁻¹ K⁻² at 300 K (Figs. 4, 5), equal to or above the "~30" that the abstract of [32] reports for hole-doped SnS crystals [C-001]. An undoped sputtered film reaching that level is unusual enough (C-07) that phase and stoichiometry cannot be taken for granted.

**Alternatives.** The Sn-S system contains other phases, and sputtered films can be off-stoichiometric, mixed-phase or partly amorphous; nothing in the paper excludes these. An EDS map shows which elements are present, not which compound they form. The p-type sign (Fig. 3) and a κ at the SnS reference curve in the thick films (Fig. 7) are consistent with SnS but give neither the phase fraction nor the Sn:S ratio.

**Standard practice.** Phase identification by diffraction or Raman and a quantified composition are the ordinary evidence that a deposited film is the named compound (P-28; judgement, no benchmark source opened). The claim needs this; deposition parameters are needed for anyone to repeat the work (P-2).

**Strongest reading.** Four sputtered films containing Sn and S, with thicknesses of about 82, 199, 616 and 813 nm, were made. That they are single-phase SnS, and undoped, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1-2 and Sec. 2 (no phase, stoichiometry, substrate or deposition data); C-001
- **Would settle it:** X-ray diffraction (or Raman) patterns and quantified Sn:S ratios for all four films, with the deposition conditions and substrate.
- **Summary:** Thickness and the presence of Sn and S are shown; phase, stoichiometry, substrate and deposition conditions are not, so "SnS" rests on an EDS map of one film.

### A-05: Film thicknesses

**Check.** Fig. 1 labels the SnS layers 81.96, 199.2, 615.9 and 812.8 nm, which round to the stated values. Each is a single marker on one cross-section, and the visible roughness in panels (a) and (b) is of order 10 nm, so the thinnest film's thickness carries roughly ±10 % that the paper does not state (P-3); the conductivity of that film inherits it. The thickest film is called "800 nm" twice in Sec. 3 (P-16), a labelling slip.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The SEM labels in Fig. 1 give the stated thicknesses; no thickness uncertainty is stated.

### A-06: EDS shows Sn and S

**Check.** Fig. 2 shows Sn and S counts concentrated in one band for the 199 nm sample, which is what the sentence says. It shows the elements, not the phase or their ratio; that limit is taken up under A-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The EDS maps in Fig. 2 show Sn and S in the 199 nm film, as stated.

### A-07: Measurement methods

**Check.** Figs. 3 to 5 and 6 to 7 show data of the kinds these instruments produce, over 300 to 600 K, for all four films. The statement of which methods were used is taken as given. What the paper leaves out about how they were used (substrate, sample geometry, measurement directions, TDTR model inputs; P-2, P-5, P-22) is assessed where it affects a result: A-08, D-03 and E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The data shown are consistent with ZEM-3 and TDTR measurements over 300-600 K on all four films.

### A-08: TDTR fits confirm the model and the extracted values

**Claim (verbatim).** "The experimental data exhibit excellent agreement with the theoretical model, confirming the reliability of the adopted heat transport model and the extracted thermal conductivity values." (Sec. 3, p. 10; Fig. 6)

**Internal evidence.** In Fig. 6 the fitted curves pass through the data at four temperatures per film; for the 616 and 813 nm films the agreement is close, for the 82 and 199 nm films the data scatter by about ±0.02 around the curves. The model itself is not specified: no modulation frequency, spot size, heat capacities, interface conductances or substrate properties, and no statement of which parameters were fitted (P-9, P-23). Some traces at different temperatures nearly coincide (616 nm at 300, 400 and 500 K) while the reported κ differs by 43 % between them (Fig. 7), so the fitted κ depends strongly on other temperature-dependent inputs that are not given.

**Literature.** The TDTR tutorial [C-005] treats the signal as depending on the through-plane conductivity and the interface conductance together, notes that sensitivity analysis is needed, and states that for thermally thin films "the measurements of Kz of the film would be challenging due to the low sensitivity to Kz".

**Alternatives.** A smooth curve through a monotonic decay can be obtained with different combinations of film conductivity and interface conductances; a good fit does not by itself show that the film conductivity is uniquely determined. Nothing in the paper excludes this (P-11).

**Standard practice.** Stated model inputs, a sensitivity analysis and the fitted interface conductances [C-005] (P-23, P-24). The claim needs the inputs and sensitivities.

**Strongest reading.** A diffusion model can reproduce the measured traces. That the extracted conductivities are reliable does not follow from fit quality alone.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6 and Sec. 2 (no model inputs); C-005
- **Would settle it:** the full list of model inputs with their uncertainties, the fitted interface conductances, and sensitivity curves for the 82 nm film.
- **Summary:** The fits reproduce the traces, but fit quality does not confirm the extracted κ: model inputs, interface conductances and sensitivities are not given.

## Group A summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-07, A-08
- Registry changes made in this phase: none
