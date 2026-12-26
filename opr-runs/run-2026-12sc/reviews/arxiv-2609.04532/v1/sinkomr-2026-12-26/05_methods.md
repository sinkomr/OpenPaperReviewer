# Phase 5: Methods deep-dive

## Topic 1: Samples and characterization

**What the paper does.** Floating-zone crystals of the three compounds; laboratory XRD (Figs. S1, S2); c-axis cleaves.

**What standard practice requires.** Phase purity with a stated limit, oxygen content, and the ordering temperatures of the measured pieces, since 80 K and 22 K data are interpreted through magnetic order.

**Assessment.** Gap. Reflections identify the intended phases; no quantitative purity, oxygen content, transport or magnetization is given, and the number of crystals is not stated. Sound: the three compounds were measured on one instrument with matched geometry for the new data.

**Claims affected.** A-01, C-06, F-01, F-05.

**What would close it.** Susceptibility or transport on the measured crystals, refinement or an impurity limit, and crystal counts.

## Topic 2: Ni L3 RIXS dispersions and their fits

**What the paper does.** π-polarized RIXS at fixed 2θ; Gaussian elastic line of fixed width, two damped oscillators (the upper one fully fixed) and a piecewise quadratic background; the magnetic peak width fixed at 37 meV in the (H0L) plane; energy zero from the fit, with its uncertainty included.

**What standard practice requires.** Fit choices stated and their effect shown; polarimetry or an equivalent argument for magnetic character [C-001].

**Assessment.** Sound for the main 60 meV mode away from Γ: line cuts and fits are shown for every momentum (Figs. S8–S11) and error bars are given. Gaps: the fixed 32 meV width against 38 meV stated resolution for the L scan; fixed upper mode; near Γ the result depends on the elastic subtraction; no polarimetry.

**Claims affected.** A-03, C-01, C-02, C-03, C-12, C-13.

**What would close it.** Refits with the correct widths, a free upper mode, and a background-variation test.

## Topic 3: Spin modelling

**What the paper does.** Entangled-unit generalized spin waves (Sunny.jl) with SU(9) units for the two layers joined along c; two stripe domains; fit with imposed gaps for LNO-2222 (data of Ref. [17]) and without for La4Ni3O10.

**What standard practice requires.** A ground state consistent with the observed order, a stability or condensation check [C-011], data and model on the same axes, goodness of fit, and a comparison with the competing model [C-001, C-002].

**Assessment.** Gap, and the main one in the paper. Reviewer's check, harmonic bond-operator theory for S=1 dimers:

ω(k)² = Jc² + (8/3) Jc J(k), with ω, Jc and J(k) in meV (so ω² in meV²)

J(k) = 2 J3 (cos 4πH + cos 4πK) + 2 J2a cos 2π(H+K) + 2 J2b cos 2π(H−K)

With J2a = 1.23, J2b = 0.1, J3 = 4.3, Jc = 52.6 meV: ω = 74.5 meV at Γ, 52.6 at (0.25, 0), 69.3 at (0.5, 0), 6.1 at (0.25, 0.25), 25.9 at (0.25, −0.25). These match Figs. 4(b) and S12, which supports the assumed exchange geometry. The singlet product state is stable while ω² > 0 at every k, that is |J(Q)| < 3 Jc/8 (19.7 meV); the fit gives 19.5 meV. A real, positive gap in this expansion therefore means zero static moment, whatever the exact parameter values. The derivation assumes the paper's expansion is about the singlet product state; the match of the bands is the evidence for that.

For the trilayer, each magnetic site has two J1 and two J3 magnetic neighbours, so |J(Q)| = 2(16) + 2(5) = 42 meV against 3(22)/8 = 8.3 meV: an ordered state, where the dimer picture does not apply.

Sensitivity: the LNO-2222 margin to condensation is only 0.2 meV in |J(Q)|, so a slightly larger in-plane coupling would give an ordered state. Such a parameter set would have no gap without anisotropy, and the fit would change. A numerical minimisation of the product-state energy (verification) gives about 0.65 μB only at |J(Q)| ≈ 21 meV, 8 % above the fitted value. The conclusion would be wrong if the model used for Fig. 4 had terms not printed (anisotropy, a field) or parameters different from those printed; the match of the plotted bands argues against the second. The trilayer conclusion survives changes of several times in any parameter.

Sound: the formalism is a legitimate tool, domain averaging is included, and resolution broadening is applied.

**Claims affected.** D-01 to D-13, F-02.

**What would close it.** Fit dimer and ordered-state (with anisotropy) models to identical data with χ², parameter count, predicted moment, and overlays.

## Topic 4: O K RIXS phonons

**What the paper does.** Incident-energy maps and three representative spectra per panel, 27 meV resolution, self-absorption correction, normalization to counting time; features marked with lines at multiples of 53 and 70 meV.

**What standard practice requires.** Fitted energies, widths and intensities with uncertainties; detuning or cross-section analysis before comparing coupling strengths [C-019].

**Assessment.** Gap. No phonon is fitted, compared compounds sit on different elastic tails and, in π, at different incident energies, and overtones are identified by eye. Sound: resolved sub-75 meV structure is visible in all three compounds.

**Claims affected.** E-01 to E-12.

**What would close it.** Fits to all spectra, detuning series, and repeats of the post-edge spectrum.

## Topic 5: XAS and incident-energy maps

**What the paper does.** Total fluorescence yield XAS in two polarizations; RIXS maps at both edges.

**What standard practice requires.** A statement on saturation correction for yield XAS; a model before assigning ground-state weights.

**Assessment.** Sound for the qualitative comparison, gap for quantitative statements on occupancy or ligand-hole weight. No XAS saturation correction is stated.

**Claims affected.** B-02, B-03, B-06, B-07.

**What would close it.** Corrected XAS and cluster or impurity-model fits.

## Topic 6: Consistency between techniques

**What the paper does.** Compares its exchange picture with neutron, diffraction, infrared, NQR, muon and ARPES work.

**What standard practice requires.** Same conventions when numbers are compared, and disagreement reported.

**Assessment.** Mixed. Neutron gaps and diffraction wavevectors are used consistently. Exchange constants of different models are compared directly; the neutron ordered moment is not reproduced; the earlier bimagnon estimate of about 56 meV [C-009] is absent.

**Claims affected.** D-10, D-13, F-02, F-06, F-07.

**What would close it.** A table of exchange values by Hamiltonian convention with the outliers discussed.

## Topic 7: Data and code availability

**What the paper does.** States a Zenodo deposit; Ref. [91] is a placeholder. Modelling uses public software (Sunny.jl); no input scripts are given.

**What standard practice requires.** A deposit with identifier for the plotted data and analysis inputs.

**Assessment.** Gap.

**Claims affected.** A-04.

**What would close it.** The deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7; A-04 |
| P-2 | Values agree throughout | departs | A-03, C-12, C-13 |
| P-3 | Figures show what text says | departs | E-04, D-06 |
| P-4 | Comparison where effect is absent | complies | C-07; LNO-2222 serves as contrast |
| P-5 | Alternatives tested | departs | B-06, C-06, E-05 |
| P-6 | Evidence in proportion | departs | E-09, F-05 |
| P-7 | Processing described and robust | departs | Topics 2, 4; F-04 |
| P-8 | Sample numbers and effect sizes | not enough detail to tell | Topic 1 |
| P-9 | Uncertainties and calibration | departs | D-01, E-08; dispersion error bars comply |
| P-10 | Magnetic origin separated | departs | C-01 (no polarimetry; hedged and supported by other work) |
| P-11 | Wavevector by bracketed peak | departs | C-05, C-06 |
| P-12 | Model ground state consistent with order | departs | Topic 3; D-04, D-10 |
| P-13 | Model against data and competitor | departs | D-05, D-06 |
| P-14 | Like-for-like exchange | departs | D-13; F-02 met through outside work |
| P-15 | EPC from cross-section analysis | departs | E-05 |
| P-16 | Phonons fitted with uncertainties | departs | E-04, E-08, E-09 |

## Effect on verdicts

No verdict changed.
