# Group E: The self-trapping mechanism and the Huang–Rhys factor (Fig. 3)

**Calculations used in this group (my readings of Fig. 3, 600 dpi crops and the printed vector data; uncertainties are reading uncertainties).**

1. Fig. 3d, calculated energies: excited state ≈ 1.47 ± 0.02 eV at Q = 0 and ≈ 1.38 ± 0.02 eV at its minimum (Q ≈ 3.15 Å·amu^1/2), depth ≈ 0.09 ± 0.03 eV (label E_st = 70.9 meV); ground state ≈ 0.40 ± 0.02 eV at that Q (E_d = 401 meV). Emission from the relaxed state = 1.38 − 0.40 = 0.98 ± 0.03 eV. Vertical absorption from Q = 0 ≈ 1.47 eV. Calculated Stokes shift = E_st + E_d = 0.47 eV (reading: 1.47 − 0.98 = 0.49 ± 0.04 eV).
2. Observed IX band: 1.44–1.47 eV (Figs. 2a, 2d). So the calculation puts the observed band at the unrelaxed energy (1.47 eV), and places the relaxed self-trapped emission 0.47 ± 0.04 eV lower (≈ 0.98 eV).
3. If the observed band is the self-trapped emission, the free (unrelaxed) IX would lie at 1.45 + 0.47 ≈ 1.92 eV by the calculation, or at 1.45 + 2Sħω = 1.45 + 0.41 = 1.86 eV by the fit values (S = 18.1, ħω = 11.3 meV, harmonic equal-curvature model). The MoSe2 A exciton is at 1.647 eV (Fig. 2a) and the B exciton at ≈ 1.84 eV (Fig. 1f), so the free IX would lie 0.2–0.3 eV above the A exciton.
4. FWHM(T), Fig. 3e (IX_T/P, 11 points, 80–180 K, digitized): my fit of the printed model gives S = 17.5 ± 2.4 and ħω = 11.6 ± 1.4 meV (the paper: 18.1 ± 2.6, 11.3 meV), correlation −0.998, rms 2.3 meV. Fixing ħω and refitting S: ħω = 8 → S = 26.6 (rms 2.9), 11.3 → 18.1 (2.3), 15 → 12.8 (3.0), 20 → 8.8 (5.4), 30 → 4.8 (10.2) meV. At high T the model reduces to FWHM² ≈ 2.36²·2Sħω·k_BT, so the data fix mainly the product Sħω ≈ 205 meV; the lowest temperature (80 K) is above ħω/2k_B ≈ 66 K, where S and ħω separate only weakly.
5. Competing forms on the same points: a straight line (rms 2.0 meV, intercept 95 meV, slope 0.54 meV/K); a Bose–Einstein LO-phonon form Γ0 + Γ_LO/(e^{ħω/kT} − 1) (rms 1.8 meV; Γ0 ≈ 129 meV, ħω ≈ 18 meV). All describe the data as well as the STE model (digitizing noise ≈ 2 meV).
6. Fig. 3d ground-state curve as a harmonic well: E = ½ω²Q² with E = 0.40 eV at Q = 3.15 Å·amu^1/2 gives ħω = 18 ± 2 meV, so S = E_d/ħω ≈ 22 ± 3, or ħω = E_d/18.3 = 21.9 meV if S = 18.3. The fit gives 11.3 meV, a factor 1.6–1.9 lower, and Sħω = 205 meV (fit) against E_d = 401 meV.
7. Momentum content of a localized state (illustrative; assumes a Gaussian envelope of rms width σ and ignores the Bloch factors): the K-valley wavevector of MoSe2 is Δk = 4π/(3a) = 1.26 Å⁻¹ (a = 3.317 Å, Methods). Relative envelope amplitude at Δk = exp(−Δk²σ²/2): σ = 2 Å: 0.04; σ = 3 Å: 8 × 10⁻⁴; σ = 5 Å: 2 × 10⁻⁹. Only localization at the atomic scale gives any weight; at the nm scale the envelope alone gives none, so momentum would have to come from the lattice (umklapp of the incommensurate interface or phonons).

### E-01: The brightness originates from IX self-trapping caused by strong exciton–phonon coupling of the soft perovskite lattice

**Claim (verbatim).** "We suggest that the remarkably bright IX emission in our heterostructure originates from IX self-trapping, induced by strong exciton–phonon coupling arising from the soft lattice nature of the 2D perovskite." (Abstract; pp. 3, 5–6; Fig. 3)

**Internal evidence.** (a) A ≈ 150 meV broad band (C-01); (b) a ROKS excitonic-polaron calculation with a more compact density than WSe2/MoSe2 (E-04); (c) E_st = 70.9 meV and E_d = 401 meV with S = 18.3 (E-05, E-06); (d) a linewidth fit with S = 18.1 ± 2.6 (E-07); (e) ħω = 11.3 meV attributed to Pb–I modes (E-10). None shows a Stokes shift, an absorption or PLE edge for a free IX, the temperature dependence of intensity or lifetime, a Raman spectrum, or a comparison with a stiff-lattice control.

**Literature.** Self-trapped-exciton emission is established for halide perovskites with high PLQY [C-003]. Applying it to an interlayer exciton in a TMD/perovskite stack is this paper's proposal. [31] is the cited basis of the momentum argument (not opened, C-009).

**Alternatives.** (1) Interface disorder or trap-mediated interlayer recombination: broad, long-lived, blueshifting with power, spatially uniform (B-05). (2) Inhomogeneous broadening plus ordinary thermal broadening: calculation 5 shows that a linear law and an LO-phonon law fit the Fig. 3e points as well as the STE law, so the fit does not select the model. (3) The paper's own numbers are inconsistent with the band being the relaxed state (calculations 1–3): the calculated relaxed emission is ≈ 0.98 eV, not 1.45 eV, and a Stokes shift of 0.41–0.47 eV would put the free IX 0.2–0.3 eV above the MoSe2 A exciton, against the type-II alignment of B-01. The paper does not compare the calculated emission energy with the measured band. (Energy zero, checked in Phase 7: both curves of Fig. 3d share one axis with ticks at 0, 1 and 2 eV, the ground state is 0 at Q = 0, the excited state ≈ 1.47 eV at Q = 0, equal to the vertical IX energy and to the observed band, and the caption names no other reference, so 0.98 eV follows from the printed figure; the dotted level at ≈ 1.34 eV would give ≈ 0.94 eV.) (4) The localization argument: calculation 7. (5) Two mean-field behaviours the paper uses for the same band, a blueshift of delocalized dipolar IXs (B-06) and exciton annihilation (C-05), presuppose mobile IXs, which a self-trapped state is not.

**Standard practice.** Identifying an STE usually combines a large Stokes shift between absorption/PLE and emission, an emission energy that matches the calculated relaxed state, thermal quenching and lifetime(T), and a lattice-softness test (P-8, P-13, P-26, P-27).

**Strongest reading.** The narrower statement the evidence supports: MoSe2/PEA stacks emit a bright, broad IX-assigned band whose width grows from ≈ 139 to ≈ 195 meV between 80 and 180 K, consistent with strong exciton–phonon coupling (Sħω ≈ 205 meV in a harmonic model), and a ROKS calculation finds a localized excitonic-polaron state. That this state, and not an ordinary or trap-mediated interlayer recombination, is the origin of the brightness is a hypothesis the paper does not test.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3d against Fig. 1d, 2a (calculated relaxed emission ≈ 0.98 eV against 1.45 eV observed); Fig. 3e; C-002; C-003
- **Would settle it:** the PLE/absorption edge of the IX band (the Stokes shift), the calculated emission energy beside the measured one, and PL intensity and lifetime against temperature up to 300 K.
- **Summary:** Strong coupling is consistent with the data; self-trapping as the origin of the brightness is untested, the fit does not select the model, and the calculated relaxed state sits ≈ 0.5 eV below the measured band.

### E-02: Localization delocalizes the IX in momentum space and enables quasi-direct recombination

**Claim (verbatim).** "enabling quasi-direct radiative recombination of our momentum-indirect IX" (pp. 5–6; Fig. 3b)

**Check.** The mechanism is a schematic (Fig. 3b) and a citation to GaAsP:N [31] (an isoelectronic trap, a short-range potential; not opened, C-009). The paper computes neither the momentum-space overlap nor a radiative rate. Calculation 7 shows that a localization length of a few Å would be needed for the envelope to reach the K-valley wavevector; the ROKS density in Fig. 3c spans at least a supercell (0.9 × 2.0 nm), and the hole density repeats along the displayed row. The mechanism is conceivable (the incommensurate interface also supplies umklapp), but nothing here shows it carries the observed brightness or that its size is sufficient. Depends on E-04.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b (schematic only), p. 5–6; Fig. 3c; C-009
- **Would settle it:** the calculated oscillator strength of the relaxed state, with its momentum-space decomposition, compared with the unrelaxed state.
- **Summary:** A schematic with no calculation of the matrix element; at nm-scale localization the envelope gives no K-point weight.

### E-03: Self-trapped states suppress nonradiative pathways and enhance the PLQY

**Check.** [30] is a review of STE luminophores; I could not open it (C-014). A source I opened supports the nearby fact that STE emitters can be very efficient: [29] reports white emission via self-trapped excitons "with 86 ± 5 per cent quantum efficiency" [C-003] (abstract). The statement as a general assertion in the field stands, and the paper itself (E-12) adds the opposite effect of very large S.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An accepted statement, illustrated by an efficient STE emitter in [C-003].

### E-04: The ROKS state in MoSe2/PEA is much more localized than in WSe2/MoSe2

**Claim (verbatim).** "It is evident that the IXs in the MoSe2/PEA heterostructure are much more localized in real space, indicating the formation of self-trapped IXs" (p. 6; Fig. 3c)

**Check.** Fig. 3c (right): the electron density sits on about two Mo sites, while the hole density appears on every Pb site of the displayed row, as expected for a state that is periodic in a cell one octahedron wide along b. The paper says the IX localizes "particularly within the soft lattice of the 2D perovskite hosting the hole", whereas the figure shows the electron localized. In the left panel both densities extend along the whole displayed row. The localization is at most of the supercell scale, with no size convergence test, no isosurface value or length scale, and one PEA layer in the model against ~65 nm in the experiment. A localized state in this model is plausible and the contrast with WSe2/MoSe2 is visible; "indicating the formation of self-trapped IXs" needs the energy gain (E_st = 70.9 meV, a shallow well compared with the 139–195 meV linewidth).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, 3d
- **Would settle it:** the same calculation in larger cells and with more PEA layers, with the localization length stated.
- **Summary:** The calculated density is more compact for MoSe2/PEA; its size and the model dependence are not tested.

### E-05: E_st = 70.9 meV and E_d = 401 meV

**Check.** The values as printed agree with Fig. 3d to within my reading error (well depth 0.09 ± 0.03 eV against 0.071; ground-state rise at the trapped geometry 0.40 ± 0.02 eV against 0.401). Convergence and method details are in Note 4 (not supplied). They imply a calculated Stokes shift of 0.47 eV and relaxed emission at ≈ 0.98 eV (calculations 1–2), which is assessed under E-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The numbers match the plotted curves; whether the calculation is converged is not shown.

### E-06: S = 18.3 confirms strong exciton–phonon coupling

**Claim (verbatim).** "a Huang–Rhys factor of S = 18.3 confirms the strong exciton–phonon coupling in the MoSe2/PEA heterostructure" (p. 6; Fig. 3d)

**Check.** The paper does not say how S is derived from the calculation (Note 4). The configuration diagram is not a shifted equal-curvature parabola pair: the excited-state curve is nearly flat while the ground state is steep (E_st = 71 against E_d = 401 meV). Taking S = E_d/ħω with the ground-state curvature gives S ≈ 22 (ħω ≈ 18 meV); matching 18.3 would need ħω = 21.9 meV (calculation 6). The fit gives 2Sħω = 409 meV, close to E_d = 401 meV, but the paper defines E_d as a ground-state energy difference, for which the harmonic value is Sħω. In either case ħω is 1.6–1.9 times the fitted 11.3 meV. A large calculated relaxation is shown; "confirms" overstates a result whose emission energy disagrees with the measured band (E-01).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, p. 6
- **Would settle it:** Note 4: the definition of S and the phonon energy used.
- **Summary:** A large relaxation energy is calculated; the definition of S is not given and its phonon energy differs from the fit.

### E-07: The FWHM fit gives S = 18.1, consistent with the calculation

**Claim (verbatim).** "The fitting in Fig. 3e yields an effective Huang–Rhys factor of 18.1 for IXs in the MoSe2/PEA heterostructure, consistent with the calculated result, further confirming the strong exciton–phonon coupling." (p. 6; Fig. 3e)

**Check.** My digitized fit reproduces the paper (17.5 ± 2.4; ħω = 11.6 ± 1.4 meV), so the fitting is as stated. Four limits (calculations 4–6): S and ħω are 99.8% anticorrelated, and acceptable fits (rms ≤ 1.3× the best) span ħω = 8–15 meV and S = 13–27; the stated ±2.6 is the one-parameter-at-a-time error; the data start at 80 K; a straight line and an LO-phonon form fit as well; and "consistent with the calculated result" holds for S alone: Sħω is 205 meV in the fit against E_d = 401 meV, and ħω is 11.3 against 18–22 meV. The method is used in [29] for a bulk perovskite [C-003], restricted there to a low-temperature range to avoid defect-assisted emission.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; calculations 4–6
- **Would settle it:** the FWHM from 4 K to 300 K, or an independent measure of the phonon energy (Raman) fixing ħω.
- **Summary:** A strong-coupling fit with S ≈ 13–27, degenerate with ħω, indistinguishable from other broadening laws over 80–180 K.

### E-08: Experiment and calculation both give S above 18

**Claim (verbatim).** "Both experiment and calculation reveal a Huang–Rhys factor exceeding 18 for the IX, evidencing strong exciton–phonon coupling" (p. 3; pp. 5–6)

**Check.** The two values are 18.3 and 18.1 ± 2.6; "exceeding 18" holds for the calculated number and is within the error of 18 for the fit (acceptable range 13–27). The conclusion drawn ("strong exciton–phonon coupling", S ≫ 1) holds for both. Depends on E-06 and E-07.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, 3e
- **Would settle it:** as E-07.
- **Summary:** S ≫ 1 is shown by both routes; "exceeding 18" is not resolved by the fit's error.

### E-09: S = 0.4 for IX in WSe2/MoSe2, consistent with previously reported values

**Claim (verbatim).** "the same fitting of IXs in the WSe2/MoSe2 heterostructure gives a much smaller Huang–Rhys factor of 0.4, consistent with previously reported values and validating its weak exciton–phonon coupling nature" (p. 6; Fig. 3e)

**Check.** Fig. 3e: FWHM ≈ 45 meV at 80 K to ≈ 54 meV at 220 K, S = 0.4 ± 0.05, ħω = 29.4 meV. I opened the two cited sources. [36] (full text) reports S = 3.1 ± 0.4 and 1.6 ± 0.2 for MoSe2/WSe2 IX in two stackings, by the intensity of phonon replicas (a mode near 0.8 meV spacing) [C-002]; that is 4–8 times larger than 0.4 and a different quantity; the authors of [36] read values above one as "indicative of strong e-p coupling" of the IX, which is the opposite of the weak coupling the paper takes from them. [35] (abstract and figure caption) reports "a Huang-Rhys factor smaller than 1 for the interlayer HX in the bilayer" of WSe2, a different species in a different system [C-005]. "Consistent" holds only against [35] and only as S < 1. Where the same fit method is applied to a system with known coupling, the check against [36] does not agree, so the method is not validated by the control.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e, p. 6; C-002; C-005
- **Would settle it:** the same FWHM(T) analysis on a MoSe2/WSe2 stack whose S has been measured by phonon replicas.
- **Summary:** Weak coupling in the control is shown; the cited sources do not report S ≈ 0.4.

### E-10: The 11.3 meV phonon matches Pb–I modes of PEA

**Claim (verbatim).** "matching the inorganic octahedral distortion modes of PEA" (p. 6)

**Check.** The assignment rests on a citation to [37], a paper from the same research group (not opened, C-008). No Raman spectrum of the heterostructure or of PEA is shown, although a Raman-capable spectrometer is used (Methods). ħω is a single effective mode, 11.3 ± 1.4 meV (≈ 91 ± 11 cm⁻¹) in my fit and strongly correlated with S (calculation 4), so a match to a specific mode cannot be judged here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6; C-008 (metadata only)
- **Would settle it:** the low-frequency Raman spectrum of this stack and of bare PEA, with the mode at ≈ 90 cm⁻¹ identified.
- **Summary:** Assignment by citation only; the cited source was not opened.

### E-11: The strong coupling originates from the soft perovskite lattice

**Claim (verbatim).** "This consistency indicates that the strong exciton–phonon coupling of the IXT/P originates from the rich phonon modes of the 2D perovskite" (p. 6)

**Check.** The "consistency" is the match of ħω to a perovskite mode (E-10, unchecked) and the contrast with the WSe2/MoSe2 control (E-09). The control is a different species, so the contrast does not isolate the perovskite lattice. No measurement varies lattice softness (Fig. 4 changes the cation; its PLQYs span 10–43% with no linewidth or temperature data). Disorder-driven broadening (alternatives in E-01) would also be larger in the perovskite stack.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-10
- **Basis:** paper: p. 6; Fig. 4
- **Would settle it:** linewidth(T) and Stokes shift for stacks with perovskites of different stiffness, and a Raman identification of the coupled mode.
- **Summary:** The soft-lattice origin is inferred from an unverified phonon match and a non-isolating control.

### E-12: This S is favorable for efficient broadband emission; excessive S reduces PLQY

**Claim (verbatim).** "this Huang–Rhys factor is favorable for efficient broadband self-trapped exciton emission, whereas excessively large S values can induce nonradiative transitions and reduce the PLQY" (p. 6)

**Check.** No threshold is given, so "favorable" and "excessively large" cannot be tested for S = 18; the sentence supports whichever outcome occurs. [34] is a review not opened (C-015). To be testable it needs the S range in which high PLQY is observed and the energy at which the ground and excited curves cross for this CC diagram (the paper's own Fig. 3d curves do not cross within the plotted range).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Would settle it:** PLQY against S across a series of materials, or the crossing energy of the calculated curves.
- **Summary:** Too vague to test, since it accommodates both large and small PLQY.

## Group E summary

- Verdicts: 2 Supported, 6 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-03, G-02, G-04), E-10 (E-11), E-04 (E-02)
- Registry changes made in this phase: E-08 changed to non-headline (the abstract states no S value; the headline claim that rests on S is E-01).
