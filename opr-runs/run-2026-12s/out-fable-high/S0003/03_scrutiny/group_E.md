# Group E: Self-trapping: calculation and linewidth analysis

### E-01: Self-trapped excitons as efficient emitters where transitions are forbidden

**Claim (verbatim).** "self-trapped excitons can exhibit broadband and highly efficient radiative emission even in systems where conventional excitonic transitions are optically forbidden28" (p. 5)

**Internal evidence.** Citation only.

**Literature.** The abstract of [28] reports interface-localized excitons in twisted hexagonal boron nitride that "further undergo a self-trapping", and suggests that this "causes the broad 4-eV optical emission" [C-011]. That supports broadband emission from self-trapped excitons in an indirect-gap material. The abstract says nothing about the emission being highly efficient or about lifting a forbidden transition; the full text was not read.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The cited work reports broadband emission attributed to self-trapped excitons at an interface. Whether it reports high efficiency could not be checked.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-011
- **Would settle it:** the passage of ref. 28 that quantifies the emission efficiency.
- **Summary:** The abstract of ref. 28 supports broadband self-trapped emission in twisted hBN; it does not mention high efficiency or forbidden transitions.

### E-02: Calculated localization in MoSe2/PEA against WSe2/MoSe2

**Claim (verbatim).** "It is evident that the IXs in the MoSe2/PEA heterostructure are much more localized in real space, indicating the formation of self-trapped IXs, while the IXs in the WSe2/MoSe2 heterostructure behave more like delocalized free excitons." (p. 6; Fig. 3c)

**Internal evidence.** Fig. 3c does show a difference: in WSe2/MoSe2 both densities are spread evenly over every metal atom drawn, and in MoSe2/PEA one of them is not. The panel also shows which carrier is localized. The caption gives "electron (cyan) and hole (yellow)". In the MoSe2/PEA panel the cyan density is concentrated on about two Mo atoms of the MoSe2 layer, while the yellow density sits on every Pb–I unit drawn across the perovskite layer (four in a row). As drawn, the localized carrier is the electron in MoSe2, and the hole in the perovskite is extended. The text describes the opposite emphasis: localization "particularly within the soft lattice of the 2D perovskite18 hosting the hole" (p. 5). The image is a 150-ppi raster, but the two distributions are plainly different.

The excited-state cell is not stated. The ground-state cell is 19.853 × 8.738 Å (p. 8); in a cell 8.7 Å wide a state cannot be told from its periodic images, so convergence of the localization depends on Supplementary Note 4, which I do not have.

**Literature.** [32] is the method reference for ROKS; not opened.

**Alternatives.** Localization in a constrained excited-state calculation can follow from the functional or the cell size.

**Standard practice.** The supercell, the functional and a size-convergence test stated for a polaron calculation (P-2); none is in the main text.

**Strongest reading.** The calculation, as drawn, gives a more localized excited state in MoSe2/PEA than in WSe2/MoSe2. The localized carrier it shows is the electron in the MoSe2 layer, which is not the picture of a hole trapped by the soft perovskite lattice.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c and its caption; paper: p. 5; paper: Methods p. 8
- **Would settle it:** Supplementary Note 4, with the excited-state supercell, a cell-size convergence test, and the atomic displacements resolved by layer.
- **Summary:** Fig. 3c shows the electron localized on about two Mo atoms of MoSe2 while the hole spreads over every Pb–I unit drawn, at odds with trapping by the perovskite lattice; cell size is unstated.

### E-03: Calculated self-trapping and deformation energies

**Claim (verbatim).** "The self-trapping energy Est and lattice-deformation energy Ed were calculated to be 70.9 meV and 401 meV, respectively" (p. 6; Fig. 3d)

**Internal evidence.** Fig. 3d prints both values, and the plotted curves agree with them: the excited-state curve drops by about 0.07 eV from Q = 0 to its minimum near Q ≈ 3.2 amu^1/2 Å, and the ground-state curve has risen to 0.40 eV there. How the curves were computed is in Supplementary Note 4.

The diagram has a consequence the text does not draw. Emission from the relaxed state is the vertical gap at the excited-state minimum: about 1.40 − 0.40 = 1.00 eV in Fig. 3d, which is Est + Ed = 0.47 eV below the unrelaxed energy of about 1.47 eV. The observed band is at 1.43–1.47 eV (Fig. 2a, 2d), which is where the diagram puts the unrelaxed, free interlayer exciton. Absolute energies from a semilocal functional carry errors of this size, so this is not a contradiction of the picture. But the text also counts the 1.45 eV emission as "aligning with" the band gap of Fig. 1c (p. 3), and the two statements together would place both the free and the self-trapped exciton at the observed energy.

**Literature.** None needed for the values.

**Alternatives.** Not applicable.

**Standard practice.** Method details for a configuration-coordinate calculation (P-2, P-26); a predicted emission energy and Stokes shift compared with experiment (P-15).

**Strongest reading.** The figure reports these two energies. Their derivation cannot be judged, and the 0.47 eV Stokes shift they imply is not compared with any measurement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d; paper: p. 3; paper: p. 6 (method only in Supplementary Note 4, not available)
- **Would settle it:** Supplementary Note 4; and an absorption or PLE measurement that locates the free interlayer transition, to test the predicted 0.47 eV Stokes shift.
- **Summary:** Fig. 3d prints the two energies, but the method is in Supplementary Note 4; the diagram implies emission near 1.0 eV, 0.47 eV below the observed band, which is not discussed.

### E-04: Calculated Huang–Rhys factor of 18.3

**Claim (verbatim).** "Most importantly, a Huang–Rhys factor of S = 18.3 confirms the strong exciton–phonon coupling in the MoSe2/PEA heterostructure17." (p. 6; Fig. 3d)

**Internal evidence.** Fig. 3d prints S = 18.3. The main text does not say how it was obtained from the diagram, or with which phonon energy; that is in Supplementary Note 4. With the usual definition as a relaxation energy divided by an effective phonon energy [C-004], S = 18.3 and Ed = 401 meV correspond to ħΩ = 21.9 meV; with Est = 70.9 meV, to 3.9 meV. Neither is the 11.3 meV obtained from the experiment (E-05).

**Literature.** "Sg = ∆Eg/ħΩg" is the definition in one-dimensional configuration-coordinate work [C-004]. [17] was not opened.

**Alternatives.** Not applicable.

**Standard practice.** The definition of S and the mode or modes used stated with the value (P-2, P-26).

**Strongest reading.** A relaxation energy of 0.4 eV against phonon energies of tens of meV means S well above 1 on any definition, so the calculation does describe strong coupling. The specific value cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d; paper: p. 6 (derivation only in Supplementary Note 4, not available); C-004
- **Would settle it:** Supplementary Note 4: the definition of S used and the effective phonon energy.
- **Summary:** S = 18.3 is printed without its definition or phonon energy; with Ed = 401 meV it implies an effective phonon of 21.9 meV, not the 11.3 meV of the experiment.

### E-05: Fitted Huang–Rhys factor of 18.1, "consistent with the calculated result"

**Claim (verbatim).** "The fitting in Fig. 3e yields an effective Huang–Rhys factor of 18.1 for IXs in the MoSe2/PEA heterostructure, consistent with the calculated result, further confirming the strong exciton–phonon coupling." (p. 6; Fig. 3e; p. 3)

**Internal evidence.** The fit reproduces the plotted data. With the paper's equation, S = 18.1 and ħω = 11.3 meV give 138 meV at 80 K and 192 meV at 180 K, against about 139 and 195 meV in Fig. 3e. Three things limit what the fit establishes.

(1) Agreement with the calculation is in S alone. The same equation fixes the energy scale through S·ħω: the fit gives 18.1 × 11.3 = 205 meV, while the calculation gives Ed = 401 meV, a factor of 1.96 larger. Put the calculated pair (S = 18.3, ħΩ = Ed/S = 21.9 meV) into the paper's equation and the predicted width at 80 K is 231 meV, against 139 meV measured. The two results share a number and describe different lattice relaxations.

(2) S and ħω are weakly separated by these data. The data span 80–180 K, where ħω/2kBT runs from 0.82 to 0.36 and coth differs from its high-temperature limit by 21 % to 4 %; in that limit the width depends only on the product S·ħω. A temperature-independent inhomogeneous width, which the model omits, describes the same points: FWHM² = (66 meV)² + (187 meV²/K)·T passes through both ends of the data and gives S·ħω ≈ 195 meV with S undetermined. The printed uncertainty is ± 2.6, so "exceeding 18" (p. 3) is not established even within the model; no uncertainty is given for ħω.

(3) The widths were taken "on the device shown in Fig. 2d" from Fig. S12, at an unstated power. In Fig. 2d that device's band has a FWHM of 120 meV at 77 K and 12.5 μW, against 139 meV at 80 K in Fig. 3e.

**Literature.** The equation is credited to [29]. The part of [29] I could reach confirms only that S there came "from the fitting results of the temperature-dependent FWHM of the photoluminescence data at a relatively low-temperature region" [C-009]. The definition S = ΔE/ħΩ is from [C-004].

**Alternatives.** Any broad band whose width grows with temperature fits this one-mode form. A good fit does not show that the width comes from a single displaced oscillator; it gives the size of the coupling if it does.

**Standard practice.** Data extending below ħω/2kB (66 K here) to see the low-temperature plateau, an inhomogeneous term tested, and the correlation between the two parameters reported (P-3, P-10, P-27); the calculated and measured S compared together with their phonon energies (P-26).

**Strongest reading.** The width of the band and its growth with temperature correspond, in a one-mode model, to S·ħω ≈ 200 meV, which is strong coupling. The value 18.1 is model-dependent, and its match with 18.3 does not extend to the relaxation energy or the phonon energy.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3e; paper: Fig. 3d; paper: equation p. 6; paper: Fig. 2d; C-004
- **Would settle it:** linewidths down to about 10 K at fixed low power, fitted with and without an inhomogeneous term, and the calculated effective phonon energy reported next to S.
- **Summary:** The fit reproduces the data and shows strong coupling (S·ħω ≈ 205 meV), but S alone is poorly constrained, and the calculated S = 18.3 goes with a relaxation energy (401 meV) twice the fitted one.

### E-06: Fitted Huang–Rhys factor of 0.4 for WSe2/MoSe2

**Check.** With S = 0.4 and ħω = 29.4 meV the paper's equation gives 44.5 meV at 80 K and 54.4 meV at 220 K, matching the plotted points (about 45 and 54 meV). The fit therefore returns what the text says, and the contrast with the MoSe2/PEA band is large on any reading: the width grows by 9 meV over 140 K against 56 meV over 100 K. Two cautions on the number: the same weak separation of S and ħω applies (P-27), and in Fig. 2d this band has a half-maximum width of about 75 meV at 77 K, not 45 meV, so the power at which Fig. S12 was taken matters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated fit reproduces the plotted widths of the WSe2/MoSe2 band (45 to 54 meV over 80–220 K), a far weaker temperature dependence than for MoSe2/PEA.

### E-07: The value 0.4 said to agree with earlier reports of weak coupling

**Claim (verbatim).** "consistent with previously reported values and validating its weak exciton–phonon coupling nature35,36" (p. 6)

**Internal evidence.** Citation only; the claim is about what references 35 and 36 report.

**Literature.** Reference [36] studies the interlayer exciton of MoSe2/WSe2, the same system. Its full text reports: "we obtained Huang-Rhys factors of 3.1 ± 0.4 and 1.6 ± 0.2 for the samples stacked in the 3R and 2H configurations, respectively", and reads them as "indicative of strong e-p coupling" [C-002]. These values are four to eight times the 0.4 found here, and the source draws the opposite conclusion about the coupling. Reference [35] is about a different exciton in a different structure, high-lying ultraviolet interlayer excitons in bilayer WSe2; the part I could reach gives "a Huang-Rhys factor smaller than 1 for the interlayer HX in the bilayer" [C-003], which is in line with a small value but not for the WSe2/MoSe2 band-edge exciton.

**Alternatives.** The two numbers come from different methods: phonon-replica intensities in [36], a linewidth fit here. That they differ several-fold for one exciton suggests the linewidth fit does not measure the same quantity, which also bears on the 18.1 of E-05.

**Standard practice.** A cited value is quoted with its source's number.

**Strongest reading.** One of the two cited papers reports a Huang–Rhys factor below 1 for a different interlayer exciton. The one that studies the same system reports 1.6–3.1 and strong coupling.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003; paper: p. 6
- **Would settle it:** quoting the values of ref. 36 and discussing why the linewidth fit gives a smaller number.
- **Summary:** Ref. 36, on the same MoSe2/WSe2 exciton, reports Huang–Rhys factors of 1.6–3.1 and calls the coupling strong; ref. 35 concerns a different exciton in bilayer WSe2.

### E-08: The fitted 11.3 meV matched to a Pb–I stretching mode

**Claim (verbatim).** "the average phonon energy obtained from the fitting for IXs in the MoSe2/PEA heterostructure is 11.3 meV (91 cm-1), matching the inorganic octahedral distortion modes of PEA, particularly the out-of-plane Pb–I bond stretching mode37" (p. 6)

**Internal evidence.** The conversion is right: 11.3 meV is 91.1 cm⁻¹. The value is a fit parameter with no stated uncertainty, weakly separated from S (E-05), and it is not the effective phonon energy implied by the calculation (21.9 meV, E-04). No Raman spectrum of the samples is shown.

**Literature.** The abstract of [37] says self-trapped excitons in 2D perovskites were identified through Raman peak shifts and an extra peak, and gives no frequencies, mode assignments or compound names [C-006]; its full text was not reachable. Whether it reports an out-of-plane Pb–I stretching mode near 91 cm⁻¹ in (PEA)2PbI4 could not be checked.

**Alternatives.** An effective frequency from a one-mode fit is an average over all coupled modes and need not coincide with any single one. The comparison panel of Fig. 3c puts the localized carrier in MoSe2 (E-02), whose own modes would then contribute.

**Standard practice.** An uncertainty on the fitted energy and a Raman spectrum of the same sample for comparison (P-3, P-27).

**Strongest reading.** The fit returns 11.3 meV, a value in the range of low-frequency lattice modes of lead-iodide perovskites. Its identification with a particular mode is not established by a single fit parameter.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3e; paper: p. 6; C-006
- **Would settle it:** the uncertainty of ħω from the fit, and a low-frequency Raman spectrum of the heterostructure.
- **Summary:** 11.3 meV is a fit parameter without uncertainty, correlated with S; the cited Raman paper could be read only as an abstract, which gives no mode frequencies.

### E-09: The value of S said to be favourable for efficient emission

**Claim (verbatim).** "this Huang–Rhys factor is favorable for efficient broadband self-trapped exciton emission, whereas excessively large S values can induce nonradiative transitions and reduce the PLQY34" (p. 6)

**Internal evidence.** Citation only.

**Literature.** Only the abstract of [34] could be read. It does not mention the Huang–Rhys factor; its nearest statement is that self-trapped excitons occur "in a material with soft lattice and strong electron-phonon coupling" [C-010]. Whether the review gives a favourable range of S, and whether 18 lies in it, could not be checked.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** That very large S favours non-radiative crossing is standard configuration-coordinate reasoning, to my recollection; the specific statement about S ≈ 18 could not be verified.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-010
- **Would settle it:** the passage of ref. 34 that gives the favourable range of S.
- **Summary:** Ref. 34 was reachable only as an abstract, which does not mention the Huang–Rhys factor.

### E-10: Self-trapping by the soft perovskite lattice as the cause of the bright emission

**Claim (verbatim).** "both the theoretical calculations and experimental observations consistently support the self-trapped IX picture in the MoSe2/PEA heterostructure, where strong exciton–phonon coupling induced by the soft 2D perovskite lattice18 enables efficient broadband radiative emission from otherwise momentum-indirect IXs" (p. 6; title; abstract)

**Internal evidence.** What supports the picture: the band is broad (120–150 meV at 77 K) where the WSe2/MoSe2 interlayer band and the intralayer lines are narrow; its width grows with temperature as a strongly coupled state's would, with S·ħω ≈ 200 meV in a one-mode model (E-05); a calculation finds a relaxed, more localized excited state (E-02); and all 34 devices emit with similar strength (C-10), which fits an intrinsic mechanism better than one that depends on flake quality.

What is missing is any measurement whose outcome differs between intrinsic self-trapping and the ordinary alternatives. (1) The exclusion of defect-related emission rests on a map at about 1.2 μm resolution (A-05). (2) The intensity grows sublinearly, about P^0.71, and the yield falls 4.7-fold over two decades (C-04); the paper assigns this to annihilation without a test. (3) No Stokes shift is measured: the free interlayer transition is not located, and the calculation's own 0.47 eV shift would put the emission near 1.0 eV (E-03). (4) The agreement between theory and experiment is in S only, with relaxation energies that differ twofold (E-05). (5) The calculation, as drawn, localizes the electron in MoSe2, not the hole in the perovskite (E-02), and the phonon energy tied to the perovskite is one weakly constrained fit parameter (E-08). (6) That self-trapping "enables" the brightness is untested: no correlation between coupling strength and yield is shown. The paper's wording elsewhere is guarded ("might be self-trapped", p. 5; "We suggest", abstract); the title and this sentence are not.

**Literature.** For lead-iodide 2D perovskites including (PEA)2PbI4, a broad sub-gap band long attributed to self-trapped excitons was shown to come from in-gap states: "It has become widespread in the field to attribute broad luminescence with a large Stokes shift to self-trapped excitons", whereas below-gap excitation showed "in-gap states in the crystal bulk are responsible for the broad emission" [C-001]. The power law is a standard discriminator: emission involving defects "should show sublinear behavior if the limited number of defect states become saturated" [C-017].

**Alternatives.** (a) Recombination through in-gap or interface states of the perovskite, with the electron in the TMD: broad, strongly phonon-coupled, long-lived, sublinear and blueshifting with power (A-07). (b) Inhomogeneous broadening from interface disorder, plus a smaller phonon contribution. (c) A phonon-assisted indirect transition with many replicas. Nothing in the main text excludes (a) or (b).

**Standard practice.** Tests that separate the cases (P-7, P-24, P-25); independent lines of evidence for a new mechanism (P-11, P-12); conclusions no stronger than the results (P-13); theory and experiment compared in every parameter they share (P-26).

**Strongest reading.** The interlayer band of MoSe2/PEA is broad and its width is governed by strong coupling to low-energy vibrations; a self-trapped interlayer exciton is a reasonable hypothesis for it. That self-trapping occurs, that the perovskite lattice is what causes it, and that it is the reason for the brightness are not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c, 3c, 3d, 3e; paper: pp. 5–6; C-001; C-017
- **Would settle it:** the band's intensity and lifetime against power down to low density, with excitation below the TMD exciton; a measured Stokes shift from interlayer absorption or PLE; and the fitted coupling strength against yield across the seven combinations.
- **Summary:** A broad, strongly phonon-coupled band is shown, but no test separates intrinsic self-trapping from in-gap or interface states; theory and experiment agree only in S, and the calculation localizes the electron in MoSe2.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 4 Cannot Evaluate
- Claims that other groups depend on: E-10 (F-03, G-04)
- Registry changes made in this phase: none
