# Phase 3: Group A — Samples and methods

Passages re-read: Sec. 2 (p. 4–6), Figs. 1, 2, 6; Sec. 3 p. 10–11.

### A-01: Film thicknesses from SEM

**Check.** Fig. 1 prints 81.96, 199.2, 615.9 and 812.8 nm on the four cross-sections, matching the stated 82, 199, 616 and 813 nm. Each panel also shows an Al overlayer (83–142 nm), which is the TDTR transducer and is not part of the SnS thickness. One measurement position per film is shown, so thickness uniformity is not given; nothing in the conclusions depends on better than a few per cent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1 shows SEM cross-sections whose printed thicknesses match the four stated values.

### A-02: EDS shows Sn and S

**Check.** Fig. 2 shows Sn and S maps of the 199 nm sample in which both elements are present in the film region. The maps are qualitative: there is no spectrum, no Sn:S ratio, and no map for the other three films (P-29). As written ("consists of Sn and S elements") the claim is about which elements are present, and that much is shown. The bright band appears taller than 199 nm against the 500 nm scale bar, which is typical of beam spreading in cross-section EDS and does not affect this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 2 shows Sn and S signals in the 199 nm film; the maps are qualitative and do not give the stoichiometry.

### A-03: SnS films prepared by magnetron sputtering

**Claim (verbatim).** "In this work, SnS thin films with four different thicknesses (82 nm, 199 nm, 616 nm, and 813 nm) were prepared using magnetron sputtering." (Introduction, p. 4)

**Internal evidence.** No deposition parameters are given (target, power, pressure, substrate, substrate temperature, anneal). The phase is not identified: there is no XRD, Raman or electron diffraction, and the only compositional evidence is the qualitative EDS map of one film (A-02). The substrate is visible in Fig. 1 but never named. Every quantitative comparison in the paper is with SnS: the He et al. crystal data [32] and the SnS phonon spectrum [56]. Those comparisons presuppose that the films are orthorhombic SnS of near-stoichiometric composition.

**Literature.** Sn–S thin films can form SnS, SnS₂, Sn₂S₃ or mixtures, depending on growth conditions; I opened no source on sputtered Sn–S phase formation in this run, so this point rests on general knowledge and is recorded as unverified judgement (P-29).

**Alternatives.** Films that are off-stoichiometric or mixed-phase would also give p-type S of 270–400 μV/K and σ of order 10⁴ S/m, so the transport data do not on their own establish the phase.

**Standard practice.** A thin-film thermoelectric study normally reports the deposition conditions, an XRD pattern for each thickness (phase, texture, grain size) and a quantitative composition (P-29). Texture also matters here because SnS is strongly anisotropic [C-003], so the measurement direction relative to the crystal axes sets the values of S, σ and κ (P-26).

**Strongest reading.** Films containing Sn and S, of the four stated thicknesses, were deposited by magnetron sputtering. That they are single-phase orthorhombic SnS, and with what texture, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2 p. 4–5, Figs. 1–2 (no XRD, no deposition parameters); C-003
- **Would settle it:** XRD (θ–2θ and, for texture, pole figures or GIXRD) for each thickness, with quantitative EDS or XPS composition and the deposition conditions.
- **Summary:** Sputtered Sn–S films of the stated thicknesses are shown; their SnS phase, stoichiometry and texture, on which every bulk comparison relies, are not.

### A-04: TDTR accurate for nanofilms; ZEM-3 measures S and σ

**Claim (verbatim).** "TDTR provides accurate characterization of the thermal conductivity of nanoscale thin films, while ZEM-3 is used to comprehensively measure the Seebeck coefficient and electrical conductivity of the films." (Introduction, p. 4)

**Internal evidence.** As a statement about the techniques, the claim is standard. The paper gives the TDTR principle and an error-propagation formula, Eq. (3), but no number for any term in it: no sensitivity coefficients, modulation frequency, spot size, Al thickness, heat capacity, interface conductance or substrate. The error bars in Fig. 7 (about ±10 %) therefore cannot be traced.

**Literature.** TDTR is an established method for the cross-plane thermal conductivity of thin films. Its accuracy depends on a sensitivity analysis over the model inputs "laser spot size w0, the thermal conductance G of interfaces, and the thickness h, volumetric heat capacity C, cross-plane and the in-plane thermal conductivity of each layer" [C-005]. The measurement probes the sample only within the thermal penetration depth d_p = sqrt(D/(πf)) [C-005].

**Alternatives.** Not applicable to a method statement.

**Standard practice.** P-24 and P-25 are not met: no sensitivity analysis or model inputs are reported, and d_p is not compared with the film thickness. With κ of 1–3 W m⁻¹ K⁻¹ and C ≈ 1.25 × 10⁶ J m⁻³ K⁻¹ (ρ = 5.22 g cm⁻³ × c_p ≈ 0.24 J g⁻¹ K⁻¹, my estimate), d_p ≈ 160–270 nm at 10 MHz and 290–500 nm at 3 MHz. So the 616 and 813 nm films act as semi-infinite layers at typical frequencies, while for the 82 and 199 nm films the signal also depends on the SnS/substrate interface and on the substrate, neither of which is described.

**Strongest reading.** TDTR and ZEM-3 are appropriate standard techniques. Their accuracy in this work is asserted, not demonstrated, and TDTR yields the cross-plane value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 2 p. 5–6, Eq. (3); C-005
- **Would settle it:** The TDTR model inputs, modulation frequency and spot size, a sensitivity plot for each film, and the numbers that enter Eq. (3).
- **Summary:** The techniques are standard, but the paper reports none of the TDTR inputs or sensitivities needed to show that its use here was accurate.

### A-05: ZEM-3 precision and reliability

**Claim (verbatim).** "The system ensures high precision and reliability of data across a wide temperature range from room temperature to approximately 800 ℃ through automatic detection of ohmic contacts, elimination of parasitic thermoelectric potentials, and full computer-controlled programming." (Sec. 2, p. 5)

**Internal evidence.** This is a description of the instrument, not of its performance on these samples. ZEM-3 is built for bar-shaped bulk samples; the abstract calls it a "dedicated thin-film thermoelectric parameter test system", but nothing describes how a 82–813 nm film was mounted. Unstated are: the substrate and whether it conducts or contributes a Seebeck voltage; the probe geometry on the film; the thickness value used to convert resistance to σ; and whether the Al transducer seen on every film in Fig. 1 was removed or absent during the ZEM-3 runs (an Al layer of ~100 nm on top would short the film electrically). No uncertainty is given for S or σ (P-3). The near-identical σ of all four films at 300 K (31–35 × 10³ S/m, Fig. 4) over a tenfold thickness range argues against a large fixed substrate shunt, which would make the apparent σ of the 82 nm film several times that of the 813 nm film; it does not exclude a substrate contribution to the measured Seebeck voltage.

**Literature.** No source on ZEM-3 film measurements was opened in this run (P-29 marked unverified judgement).

**Alternatives.** A substrate contribution to in-plane conduction or thermopower, a contact geometry error or an Al shunt would each change S or σ systematically. The paper's own σ excludes the two largest: an Al layer of ~100 nm (σ of order 10⁷ S/m) on an 82 nm film would raise the apparent σ by about three orders of magnitude above the measured 3.3 × 10⁴ S/m, and a substrate whose conductance mattered would make the apparent σ scale inversely with film thickness, which Fig. 4 does not show; a substrate with negligible conductance also adds negligibly to the measured Seebeck voltage. A contact-geometry error and the missing uncertainty remain (Phase 7 defence pass).

**Standard practice.** Reports of film S and σ normally state the substrate (insulating, e.g. fused silica or sapphire), the sample geometry, a reference sample, and the measurement uncertainty, often with heating and cooling runs to show stability (P-3, P-5, P-20).

**Strongest reading.** S and σ were measured with a commercial instrument whose design features are described; the precision and freedom from substrate effects of these film measurements are not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2 p. 5 (instrument description only), Fig. 1 (Al layer on every film), Figs. 3–5 (no error bars)
- **Would settle it:** The substrate, sample geometry and mounting for the ZEM-3 runs, a statement that the films measured had no Al overlayer, and an uncertainty for S and σ from repeat or heating/cooling runs.
- **Summary:** The text describes the instrument's design, not its accuracy on these films; geometry, substrate and uncertainties are unstated, though Fig. 4's σ rules out an Al or substrate shunt.

### A-06: TDTR fits confirm the model and extracted κ

**Claim (verbatim).** "The experimental data exhibit excellent agreement with the theoretical model, confirming the reliability of the adopted heat transport model and the extracted thermal conductivity values." (Sec. 3, p. 10–11)

**Internal evidence.** Fig. 6 shows ratio data and fitted curves at 300, 400, 500 and 600 K for each film, and the fits do follow the data. A good fit shows that some set of parameters reproduces the curve, not that the extracted κ is unique or accurate: that needs the sensitivity of the signal to κ relative to the other inputs (P-11, P-24). The paper gives no fitted values other than κ (Fig. 7), and no interface conductance, heat capacity, Al properties, frequency or spot size. In Fig. 6(c) (616 nm), the 300, 400 and 500 K data nearly coincide (within about 0.02 in −V_in/V_out over 100–4000 ps), yet Fig. 7 gives κ = 2.8, 2.2 and 1.6 W m⁻¹ K⁻¹ at those temperatures, a 43 % change. For a film thicker than d_p, the signal depends mainly on sqrt(κC), and C of SnS changes little above room temperature, so a 43 % drop in κ would be expected to move the curve visibly (about 25 % in sqrt(κC)). Panel (a) (82 nm) shows the same near-overlap of 300 and 400 K while κ changes from 2.1 to 1.5. Either other parameters (G, C or the Al properties) were changed with temperature to absorb the difference, or the signal is insensitive to κ. The paper does not say which.

**Literature.** Standard TDTR practice derives uncertainty from the sensitivity of R_f to each input and reports it [C-005].

**Alternatives.** A fit with several free or temperature-adjusted parameters can match the data equally well over a range of κ values; temperature-dependent changes in the Al transducer's thermoreflectance or in G can mimic or cancel changes in κ.

**Standard practice.** P-11 and P-24 are not met: no sensitivity analysis, no list of fixed and free parameters, no test of robustness to the fixed inputs.

**Strongest reading.** The thermal model can be made to reproduce the measured ratio curves; that the κ values extracted are reliable to the plotted ±10 % is not demonstrated, and the near-overlap of curves in Fig. 6(a) and (c) at temperatures where κ is said to differ by 30–43 % raises a question the paper does not answer.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a), (c); Fig. 7; Sec. 2 p. 6 (no model inputs); C-005
- **Would settle it:** The fitted and fixed parameters at each temperature, with a sensitivity plot and an uncertainty budget (the numbers that enter Eq. (3)); ideally a second modulation frequency.
- **Summary:** Agreement of a fit does not establish the extracted κ; no sensitivities or model inputs are given, and curves at temperatures with very different fitted κ nearly overlap.

## Group A summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (every bulk comparison), A-05 (B, C, D-13), A-06 (D-02, D-03, D-09, D-13)
- Registry changes made in this phase: none
