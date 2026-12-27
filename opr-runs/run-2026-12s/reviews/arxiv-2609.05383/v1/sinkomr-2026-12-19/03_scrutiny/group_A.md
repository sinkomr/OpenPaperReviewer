# Group A: Anisotropy engineering and the double-sided sample

### A-01: No in-plane anisotropy at normal incidence

**Check.** Fig. 1c (p. 3) shows a single, symmetric loop for the 5 nm Fe film at θ = 0°; the observation is routine and consistent with the caption.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1c shows no preferred axis for normal deposition.

### A-02: Easy axis perpendicular to the deposition direction at θ = 80°

**Check.** Fig. 1e shows distinct easy and hard loops; the sense (easy axis perpendicular to the flux) is the usual one for oblique deposition and agrees with the cited literature [19]–[23] as far as the record lets me say (those sources were not opened). Only one deposition angle is shown, which is enough for this statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Easy and hard loops in Fig. 1e support the stated axis orientation.

### A-03: Pt template forms elongated columns with a wavy surface

**Check.** The AFM image in Fig. 2b and Fig. S1 shows ripples; amplitude and period are given (1.8 nm, 24 nm). The Fig. 2 caption calls 1.8 nm an "amplitude" while the SI calls the same number the RMS roughness (Q-17); that is a labelling slip with no bearing on the claim. A placeholder remark "less pronounced/not detectable? (d)" remains in SI p. 15.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** AFM shows a rippled Pt surface perpendicular to the flux direction.

### A-04: Pt morphology is transferred to Fe and imprints the easy axis

**Claim (verbatim).** "This morphology is transferred to the normally deposited Fe layer, thereby imprinting a distinct magnetic easy axis (Fig. 2 (c))." (Sec. 2.1, p. 4)

**Internal evidence.** Fig. 2c shows an easy and a hard loop for 5 nm Fe on the OID Pt, so an in-plane axis is imprinted. The transfer of morphology to the Fe is inferred: no AFM of the Fe surface is shown, only of the Pt (Fig. 2b), and the Ku in Fig. S2d changes with the Pt thickness (waviness measured at two thicknesses only, Fig. S1).

**Literature.** The route is in line with the cited OID work [23]; these were not opened in this run (unverified).

**Alternatives.** Other origins of an axis on an oblique Pt film: texture or strain in the Fe grown on a columnar Pt template, interface anisotropy and intermixing at the Pt/Fe interface. Nothing in the paper separates these from the shape/stray-field mechanism.

**Standard practice.** Imaging the capping surface and a roughness-correlation measurement (e.g. XRR) against the anisotropy; P-26, P-7.

**Strongest reading.** An easy axis is induced in a 5 nm Fe film by an obliquely deposited Pt underlayer; roughness is the plausible but not demonstrated cause.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b, c; Fig. S1, S2
- **Would settle it:** AFM or XRR of the Fe surface on the Pt wedge, against the loop-derived Ku.
- **Summary:** The imprinted axis is shown; that it comes from transferred waviness is inferred, not imaged.

### A-05: Ku values of the bottom and top boundaries

**Claim (verbatim).** "Separate reference films yield uniaxial anisotropy energy densities of Ku = 5.25 x 104 J/m3 for the bottom-anisotropy conditions and 3.8 x 104 J/m3 for the OID-Fe top-anisotropy conditions." (Sec. 2.1, p. 5)

**Internal evidence.** The bottom value is read from Fig. S2d for a 5 nm Fe film on 8 nm Pt (≈ 5.25 × 10^4, ± 0.1 × 10^4 reading). It comes from Eq. (1), Ku = ½ μ0 Ms Hk, with a literature Ms = 1.7 × 10^6 A/m. The 5 nm film differs from the 92 nm Fe film the spiral sample actually has on the Pt, and the paper says the values are "used as estimates". The top value (3.8 × 10^4) has no figure or table anywhere. The PNR and SQUID give 1.3 μB/Fe (p. 5; ≈ 1.0 × 10^6 A/m), about 0.6 of the Ms used; Ku scales linearly with Ms, so Ku would be ≈ 3.1 × 10^4 J/m3 for the bottom (calculation: 5.25 × 10^4 × 1.3/2.2). The simulation (SI Table 2) uses 8.0 × 10^4 and 6.5 × 10^4, i.e. 1.5–1.7 times the text values. No uncertainty is given. Hk follows from the arctan fit; the hard-axis loops (Fig. S2c) approach saturation slowly over ≈ 100–200 mT, so Hk carries a sizeable fit uncertainty.

**Literature.** Eq. (1) is textbook (SI ref. 1 [Cullity], not opened).

**Alternatives.** Ku of the thick film may differ from the thin reference (the anisotropy arises at the interface and decays into the film).

**Standard practice.** Measure the anisotropy on the actual layer or a film of the same thickness, with Ms measured on the same film (P-26, P-4).

**Strongest reading.** Reference-film anisotropies of order 4–7 × 10^4 J/m3 are induced, with the bottom somewhat stronger than the top; the numbers for the actual 100 nm stack are not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S2d; p. 5 (1.3 μB/Fe); SI Table 2
- **Would settle it:** loops of the finished stack along both axes, with Ms from the same SQUID data and an uncertainty on Hk.
- **Summary:** Bottom Ku is shown for a 5 nm film with Ms assumed; top Ku has no data and the simulation uses other numbers.

### A-06: Linear Ku increase with Pt thickness; waviness governs anisotropy

**Claim (verbatim).** "The linear increase with thickness demonstrates that the amplitude of the waviness of the underlying OID Pt layer directly governs the magnetic properties of the Fe layer, allowing controlled tuning of its uniaxial anisotropy strength." (SI p. 16)

**Internal evidence.** Fig. S2d has four points (1.5, 5.4, 8, 10.4 nm; Ku ≈ 1.4, 4.0, 5.25, 6.6 × 10^4 J/m3). The slopes are 0.67, 0.48 and 0.56 × 10^4 J/m3 per nm, i.e. roughly linear within ≈ 20%. The amplitude of the waviness was measured at only two thicknesses (1.3 and 1.8 nm RMS at 5.4 and 10.4 nm, Fig. S1), so "directly governs" is a correlation from two points. Per-point uncertainties on Ku are not shown (P-3).

**Literature.** The idea follows refs. [31]–[33]; not opened.

**Alternatives.** Pt grain size, Pt/Fe intermixing and stress also vary with Pt thickness.

**Standard practice.** More thicknesses with AFM at each and error bars (P-19).

**Strongest reading.** Ku of a 5 nm Fe film increases roughly monotonically with the Pt thickness over 1.5–10.4 nm, in step with the waviness at two thicknesses.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S1, S2d
- **Would settle it:** AFM roughness and Ku on the same films at four or more thicknesses, with uncertainties.
- **Summary:** Ku rises with Pt thickness; the causal link to waviness rests on two AFM points.

### A-07: A 100 nm Fe film with crossed top and bottom easy axes

**Claim (verbatim).** "Using this approach, we fabricate a 100 nm Fe film with crossed top and bottom easy axes." (Sec. 2.1, p. 4)

**Internal evidence.** The procedure is given (Fig. 3, p. 4–5): Pt 8 nm at θ = 80°, Fe 92 nm at θ = 0°, then Fe 8 nm at θ = 80° after a 100° azimuthal rotation. Anisotropy was measured only on reference films (5 nm Fe, Figs. 1, 2, S2) and never on the finished stack: no MOKE loop of the 100 nm stack along the two axes, no AFM of its top surface, and the top anisotropy (3.8 × 10^4) has no data. In Fig. S3a the SQUID loop of the PNR sample is open up to ≈ 55 mT but the field direction is not stated. The twist seen in Figs. 4, 6, 7 is indirect support of two axes.

**Literature.** No reference contradicts it.

**Alternatives.** The top 8 nm layer on 92 nm of Fe grown at normal incidence might have a different anisotropy from the reference films; the bottom axis could weaken with the 92 nm thickness (the paper says the 92 nm film "is expected to damp the wavy surface profile").

**Standard practice.** Characterise the finished stack and a control stack (P-6, P-26).

**Strongest reading.** The deposition sequence was designed to give two crossed axes; their existence in the finished films is inferred from reference films and from the twist.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Figs. 1, 2, S2 (reference films only)
- **Would settle it:** MOKE or vector magnetometry of the finished 100 nm stack, and of stacks without the top OID layer.
- **Summary:** Axes are built in by design; they were not measured on the 100 nm stack.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-05, A-06, A-07
- Registry changes made in this phase: none
