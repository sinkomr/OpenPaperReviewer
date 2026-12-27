# Review of "Quantifying Electronic, Thermal, and Photonic Contributions to the Spatiotemporal Dynamics of Amorphous Silicon Thin Films"

| | |
|---|---|
| Paper | arXiv:2612.02024v1 (with the ancillary Supplemental Material) |
| Notices on the paper | none found (arXiv listing opened 2026-12-19; no correction, expression of concern or retraction) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (skill, commit 1fbbf50, unmodified) |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0–6). Phase 7 sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5); effort: not stated in the sub-agent's context (parent session setting: high) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial (19 of 20 outside sources were opened, 18 at abstract level and 1 in full text, and confirmed or corrected; 1 is unverified; see Appendix B and C) |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a one-dimensional model for a-Si:H films (transfer-matrix optics, a three-temperature energy model, Drude–Smith free-carrier optics, band-filling and band-gap-shift terms) and fits it to broadband pump-probe spectra of a 233 nm and a 355 nm film. It reports recombination coefficients B = (1.3 ± 0.5)×10⁻⁹ cm³ s⁻¹ and C = (1.5 ± 0.5)×10⁻²⁷ cm⁶ s⁻¹, a band-gap temperature coefficient, and concludes that recombination and diffusion homogenize the carrier density within 100 ps and that this resolves the long-standing disagreement over the order and rate of recombination. What holds: the optical set-up and the photonic (interference) treatment are sound; the model reproduces the main spectral features of the 233 nm film from 1 to 2000 ps; the arithmetic of the recombination results recomputes. What does not: the inputs said to be "previously reported" include assumed or fitted values, some borrowed from other systems; the fluence series that is said to fix B and C is not shown; the ± ranges have no stated basis; the diffusion coefficient is assumed rather than measured; and the new values differ from earlier work (the paper's C is 65× that of Scholz et al.) without being reconciled. The single most important reason is that the quantities the abstract highlights (B, C, the role of diffusion, the depth-resolved evolution) are outputs of a model whose key inputs and alternatives are not tested against the data.

**In plain language.** The authors flash a thin silicon film with a very short laser pulse and watch how its reflection and transmission change over the next two nanoseconds. They write a computer model of the light, the excited electrons, and the heating, and tune a few numbers until the model matches the measurement. The model matches the shape of the measured signals well for one film. But the numbers they report for how fast the excited charges disappear depend on choices the paper does not test, so the claim that it settles a decades-old disagreement is not shown.

## 2. What the paper establishes

- The sample optics are well described: the ellipsometry-derived dielectric function reproduces the measured reflection and transmission of the 233 nm film (A-03), the band gap and Urbach energy are typical (A-02), and the interference-modulated generation profile follows from standard transfer-matrix optics, with a recomputed mean density (3.4×10¹⁸ cm⁻³) matching the stated 3.3×10¹⁸ (A-06).
- The transient data have the described signs, line shapes and late-time shifts (B-01 to B-04), and their fringe modulation supports a partly photonic origin (B-03).
- A one-dimensional treatment is justified: the pump is uniform to 0.5% over the probe and all diffusion lengths are far below the spot (C-03).
- Within the model, the recombination arithmetic is consistent: τ_c ≈ 10 ps at the surface, N* ≈ 9×10¹⁷ cm⁻³ and the stated ratios recompute (D-02, D-03), and the comparison with Scholz et al.'s k₃ and its 65× ratio is correct (D-06; the abstract of that paper confirms k₃ and its third-order conclusion).
- For the 233 nm film, one parameter set reproduces the main spectral features at 1, 10, 100, 1000 and 2000 ps to about 30% in peak amplitude (E-02 narrowed). The thermal-diffusion statements, the late-time dominance of lattice heating and the L_D(t) values recompute (E-05, E-06, F-04).
- In the paper's own model, nonlinear recombination alone reduces the density contrast across the film by about a factor of 4 within 100 ps (F-01; reproduction, which reproduces the Fig. 6c profiles to 10–15%), and the density at the 205 nm interference minimum rises by about 1.8× between 1 and 100 ps through diffusion, as the text says (F-06; Fig. 6c and the reproduction).
- The band-gap coefficient of −8×10⁻⁴ eV K⁻¹ is at the top of the range (4–8×10⁻⁴ eV K⁻¹) reported for a-Si:H by Park & Han (E-04 narrowed).
- Methods done well: explicit, depth-resolved optics; full-spectrum comparison at several delays; a supplement that lists each model input.

## 3. Main problems

### 3.1 Critical

None. No headline claim was found to fail in every form its evidence supports; each of the headline claims that fall short stands in a narrower, model-dependent form.

### 3.2 Major

#### I-1: The recombination coefficients, and the claim that they resolve the literature, rest on an undocumented and unconstrained fit (D-01, D-04, D-07, C-02, C-04)

The paper says B and C are determined from fluences "varied from 12.5 to 50 μJ cm⁻²" (p.6), but only one fluence per film is shown: 233 nm at 50 and 355 nm at 21 μJ cm⁻² (SM Figs. S2–S7). The ± ranges come from "the range of values that still reproduce the measured kinetics" with no criterion or covariance. The first-order rate A is fixed at 10⁵ s⁻¹ by assumption although the literature the paper cites reports trapping dynamics below 5×10¹⁸ cm⁻³ (C-001). The SM states that a global fit of several data sets "is beyond the scope of this initial study" (SM p.3–4). Inputs that are assumed or fitted rather than "previously reported" (C_e, a, C_p, A, and the amplitudes C_BF, dE_g/dT, C_S; C-01, Minor) are not propagated into the ± ranges either. The fluence definition is not stated: if it is the pulse energy over the FWHM area, the peak fluence at the beam centre is 1/1.44 of it for a Gaussian beam, which would change B by 1.44 and C by 2.1, more than the quoted ranges. No fit with C = 0 or B = 0 is shown, so the claim that "the dominant recombination order depends on the injected carrier density" (D-04) is a consequence of having two non-zero parameters, not shown to be required by the data. The paper's C is 65× the k₃ of Scholz et al. (recomputed: 65.2), and where the two rate laws are evaluated at the same density the paper's rate is about 70× theirs (8.3×10¹⁰ vs 1.1×10⁹ s⁻¹ at 7×10¹⁸; 1.6×10¹¹ vs 2.3×10⁹ s⁻¹ at 10¹⁹, an extrapolation of this paper's law; recomputed). Both analyses assign third order at these densities, so "depends on density" does not reconcile the factor of 65 (D-07). The paper itself puts Scholz's data at 10¹⁹–10²⁰ cm⁻³, above its own range (not in the abstract; unverified), and the films (25 nm vs 233/355 nm) and pump wavelengths differ. What stands: B of order 10⁻⁹ and C of order 10⁻²⁷ in this model and a crossover near 10¹⁸ cm⁻³. What would resolve it: the fluence-dependent transients for both films with a global fit and joint confidence region (A free), fits with single orders, and a statement of the fluence definition.

#### I-2: The Smith parameter is a prescribed time course reported as a finding, and the mobility law is an assumed input (C-09 Major; C-08 Minor)

"we observe a time-dependent diffusion coefficient" (p.6) describes D(t) = μ(T_e − T_l)k_BT/e with μ bounded by 1 and 7.3 cm² V⁻¹ s⁻¹ and a slope of 0.5 cm² V⁻¹ s⁻¹ K⁻¹ that has no source (SM II.C); Fig. 6b is reproduced by that law (D between 2.5 and 18.5 nm² ps⁻¹). In my reproduction of the profile evolution, a constant D of 0.0254 cm² s⁻¹ gives the same 100 ps density contrast as D(t) (1.66 vs 1.64), so the time dependence is not constrained by it. The main text says the data "can be fit with a constant Smith parameter (C_S ∼ −0.4)" after ≈ 5 ps (p.7), but the SM prescribes C_S = −0.4(1 − ΔT_p,norm), which equals ≈ 0 at 5 ps (ΔT_p,norm ≈ 1.0, re-read from Fig. 6a: ΔT_p ≈ 3.2 K, ΔT_l ≈ 0), about −0.2 at 20 ps and −0.4 only from ≈ 100 ps (SM p.3). The two descriptions disagree (the paper also says on p.8 that the model "evolv[es] the Smith parameter"), and in either case C_S is prescribed, not fitted; its attribution to "relaxation into tail states" is an assumption, and the Drude–Smith form can arise from diffusion-limited confinement (C-007). What would resolve it: per-delay fits with C_S free, fits with constant and time-dependent D, and a statement of which prescription produced Figs. 5 and S2–S7.

#### I-3: The diffusion and depth-resolution conclusions are model outputs that are not tested against alternatives (F-02, F-07)

In the paper's model diffusion halves the residual density contrast at 100 ps (3.78 → 1.64 in my reproduction with Q_abs digitized from Fig. 2d, which reproduces the Fig. 6c profiles to about 10–15%). That rests on D ≥ 0.025 cm² s⁻¹, an electron-like mobility; the transport model has one carrier type, whereas an electron–hole plasma diffuses ambipolarly with a rate set by the slower carrier. The abstract of Sakata et al. says only that the ratio of the electron to the hole drift mobility in a-Si:H was determined (C-011); that the two differ and that holes are the slower carrier is the reviewer's recollection and was not opened. With D = 5×10⁻⁴ cm² s⁻¹ as an arbitrary illustration, diffusion would matter little (contrast 3.39). No fit with D = 0 is shown, and the depth dependence of N(z, t) is inferred from the optics model; no fit with an alternative generation profile or pump wavelength tests that the data are sensitive to it. What stands: the model gives a self-consistent N(z, t) for the 233 nm film. What would resolve it: fits with D = 0 and D(t), pump-wavelength or thickness variation that changes the profile, and an independent estimate of D.

#### I-4: The separation of contributions lacks the tests that would establish it (E-01; the single-wavelength claim D-08 is Minor)

The photonic contribution is handled exactly by transfer-matrix optics. The electronic–thermal split is a model-defined partition with tuned amplitudes: with E_F = 2.8 eV the Fermi factor in Eq. (7) is 1 across the probe range, so the band-filling term is a scaled copy of ε₂, and the band-gap-shift term has a similar blue-edge shape with the opposite sign; C_BF, dE_g/dT, C_S and the N scale are tuned together, and no fit statistic, covariance or fit with a term removed is shown. The 355 nm film is fitted noticeably worse (model above data by ≈ 30% at 845 nm and 50–100% at 675 nm, SM Fig. S6). What would resolve it: fits with each term removed or freed, with residuals and covariance for both films; 

#### I-5: "Transferable" is shown for two thicknesses of one recipe (G-02)

The abstract calls the model "transferable" to "amorphous semiconductor films", and p.2 says it applies to films "grown under different conditions". Two a-Si:H thicknesses from one stated recipe are analysed, each at one fluence; C_BF is re-fitted per film and many inputs are a-Si:H specific. What stands: the framework runs on two thicknesses. What would resolve it: application to a film with different deposition conditions (defect density) and to another amorphous semiconductor.

## 4. Minor and cosmetic points

- A-04 (Minor): E_t = 1.7624 eV is a switching energy of the CL expression, not a measured mobility edge; it does not enter the model.
- A-05 (Cosmetic): absorptance is about 0.2 at 620 nm; it is negligible only beyond about 660 nm (Fig. 2a).
- C-01 (Contradicted, Minor): the sentence "we use previously reported parameters … except for … B and C" (p.6) is contradicted by the paper's own SM and text: the electronic heat capacity C_e "although not explicitly measured or reported, was approximated"; the mobility slope a has no source; C_p is set at 10% of C_l; A "was set" (p.6); and C_BF, dE_g/dT and the Smith-parameter amplitude are fitted or prescribed (SM p.2–3). The paper states each of these, so a rewording fixes the sentence; the missing propagation of these inputs into the ranges of B and C is part of I-1.
- C-05 (Partially Supported, Minor): τ_ep ≈ 0.2–0.3 ps is supported by a measurement (C-009), but G_ep = 1.44×10¹⁷ W m⁻³ K⁻¹ is the abstract's bulk-counterpart value in a simulation of polycrystalline silicon at 6.9×10²¹ cm⁻³ (C-003), whereas the films have 10¹⁷–7×10¹⁸ cm⁻³, and the resulting C_e (4×10⁴ J m⁻³ K⁻¹) is 130–300× the heat capacity of a carrier gas at the injected density (3k_BN = 1.4–3.2×10² J m⁻³ K⁻¹; recomputed). The plotted "T_e" excursions of 12–15 K (Figs. 4b, 6a) are therefore an effective energy variable (the excess energy of 0.67 eV per pair would be ≈ 2.6×10³ K for a carrier gas), as the paper's "effective electron temperature" wording (p.6) allows. It enters the results only through D(t), which does not change the 100 ps profile (F-02).
- C-06 (Partially Supported, Minor): the 10 ps optical-phonon lifetime is cited to a study of Si–H stretch modes in a-Si:H (51–92 ps at 25–200 K, abstract; C-004) and to a theory for Si nanocrystals whose abstract gives 1–10 ps (C-016); full texts were not read.
- C-08 (Partially Supported, Minor): "we observe a time-dependent diffusion coefficient" (p.6) describes D(t) = μ(T_e − T_l)k_BT/e with μ bounded by 1 and 7.3 cm² V⁻¹ s⁻¹ and an unsourced slope of 0.5 cm² V⁻¹ s⁻¹ K⁻¹ (SM II.C); the paper itself says on p.8 that it "define[s]" D(t) this way. A constant D of 0.0254 cm² s⁻¹ gives the same 100 ps contrast as D(t) (1.66 vs 1.64).
- D-08 (Unsupported, Minor): "Our results demonstrate that interpreting single-wavelength decay kinetics … can lead to erroneous conclusions": plausible (Tanguy et al., C-010) and followed by a mechanism (p.9), but no single-wavelength analysis of these data is shown; not in the abstract or Conclusions.
- D-05 (Minor): B is 4.6× below Esser et al.'s value; the proposed reason (fit window < 20 ps) is untested and could not be verified from the abstract.
- E-02 (Minor): no goodness-of-fit measure is given; the 233 nm film fits within about 30% (Fig. 5f: 0.44 vs 0.34×10⁻² at 610 nm; re-read in Phase 7), the 355 nm film worse (Fig. S6: model above data by ≈ 30–50%); some parameters were tuned.
- E-03 (Minor): "we verified" the band-filling approximation: no comparison is shown.
- E-04 (Minor): dE_g/dT is at the top of the reported 4–8×10⁻⁴ range; its "±1" is not derived, and a possible heat loss to the substrate over 2 ns would change it (the size of that loss is an assumption).
- F-03 (Minor): "T_e stays elevated" cites a perovskite review (C-005); in the model it follows from the assumed τ_pl and recombination heating.
- F-05 (Cosmetic): Fig. 6c gives a surface decay of ≈ 4.5, the text says "∼4".
- G-01, G-03, G-04, G-05 (Minor): "enhanced" thermal effects are not compared with other materials; separation of thermal and electronic parts and localization effects have precedent (C-010); the extension to nanoresonators is untested and the 1-D lateral-uniformity assumption excludes them; the extracted quantities are transient model parameters, not device-level diffusion lengths.
- Cosmetic: the SM reference is a placeholder URL; colourbars for dimensionless ΔR/R read "arb. units"; the log base of Eq. (3) is not given; "photonic effects" on p.2 has no citation.

## 5. Concerns raised at intake

Not applicable: the run was automated, no intake question was asked and no concerns were given (standard review).

## 6. References

Eleven references were deep-dived and four more were checked at abstract level in Phases 1–6; in Phase 7 five more were added or opened (C-016 to C-020; Appendix B). Esser et al. [21] and Scholz et al. [24] support the paper's description of their conclusions (the abstracts give the mechanisms and k₃); the numerical value of B quoted for Esser, its fit window, and Scholz's density and delay ranges were not in the abstracts and are unverified. Liu et al. [47] gives the quoted G_ep as the bulk counterpart value in a simulation of polycrystalline silicon at 6.9×10²¹ cm⁻³ (supports in part; corrected wording). Lin et al. [63] is a perovskite review (supports in part). Atta-Fynn et al. [19]: abstract reports different quantities (Si–H stretch lifetimes, 51–92 ps; full text not read); Prokofiev et al. [46], the other source for τ_pl, gives 1–10 ps for Si nanocrystals (abstract). Park & Han [36] supports in part (top of the range). Cocker et al. [60] confirms the Smith-parameter range (full text) and shows that the form can arise from confinement (supports in part). Silver et al. [59], Le Comber & Spear [11] and White et al. [23] support the mobility and cooling-time inputs (the latter 0.2 vs 0.3 ps). Tanguy et al. [25] supports the paper's use and shows earlier separation of electronic and thermal effects. The 56 reference records for which a journal DOI was found were checked with Crossref; 54 matched on the first pass, [55] matched on a retry, and [56] differs only in how the author name is stored in the registry; none carries a notice. Seven references without a DOI (books, theses, conference papers, the SM) were not checked.

## 7. Methods

Ten topics (05_methods.md). Sound: the optical set-up and spot sizes (recomputed), TMM optics matching R, T and A, the lateral 1-D assumption, the arithmetic of the recombination terms, the thermal diffusion length, and the full-spectrum, multi-delay comparison for the 233 nm film. Gaps: fluence definition and calibration; fluence series, fit procedure and uncertainties for B and C; provenance and physical meaning of the eTTM inputs (C_e, G_ep, a, C_p, A); prescribed Smith parameter and mobility law; absence of fit statistics and of term-removal tests; ambipolar diffusion and a D = 0 comparison; heat loss to the substrate; data available only on request and no code.

## 8. What would settle the open questions

Most decisive first. There are no Critical findings; items 1 and 2 are the smallest set that would settle the Major finding on B, C and the claim of resolution (I-1) and the Minor findings on the model inputs (C-01, C-05):
1. The fluence-dependent transients (12.5–50 μJ cm⁻²) for both films, with a global fit with B, C and A free, joint confidence region, fits with C = 0 and B = 0, and the fluence definition.
2. A provenance table for every model input and a sensitivity analysis of B, C, D(t) and dE_g/dT to them, with a justified C_e and G_ep.
3. Fits with D = 0, constant D and D(t) (and an ambipolar D) on all fluences, and fits with each spectral term removed or freed, with residuals for both films.
4. A statement of which C_S prescription produced the figures; per-delay C_S fits.
5. Application to the 25 nm film conditions of Scholz et al. and a film from a different recipe, to test transferability and reconcile the 65× difference in C.
6. An independent determination of D (films of several thicknesses, or spatially resolved imaging) and a substrate boundary conductance parameter.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: B = (1.3 ± 0.5)×10⁻⁹ and C = (1.5 ± 0.5)×10⁻²⁷ at ∼10¹⁸ cm⁻³ | established in part (order of magnitude within the model; ranges and fluence scale not established) |
| D-04: dominant recombination order depends on density | established in part (follows from B, C; need for both terms untested) |
| D-07: "addresses long-standing uncertainties" | established in part (a new model-dependent estimate; not reconciled with earlier values) |
| E-01: electronic, thermal and photonic contributions separated | established in part (photonic exact; electronic–thermal split model-defined) |
| F-01: higher-order recombination homogenizes the profile within 100 ps | established (in the model, ≈ 4× contrast reduction) |
| F-02: carrier diffusion homogenizes the profile within 100 ps | established in part (in the model with an assumed electron-like D) |
| F-07: temporal and depth-resolved evolution "properly" extracted | established in part (a model output; depth dependence untested) |
| G-02: "transferable" model | established in part (two thicknesses of one recipe) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Our samples include 233 nm and 355 nm a-Si:H… | 1 | Supported | — | Medium |
| A-02 | In agreement with commonly reported values, a-Si:H exhibits a… | 1 | Supported | — | Medium |
| A-03 | The validity of our εr determination (Fig. 2(b)) was… | 1 | Supported | — | Medium |
| A-04 | We find that the mobility edge is located 0.04… | 2 | Unsupported | Minor | Medium |
| A-05 | However, the absorptance of the sample, defined as A… | 1 | Partially Supported | Cosmetic | High |
| A-06 | photoexcitation will generate a highly non-uniform charge distribution along… | 1 | Supported | — | High |
| B-01 | The ∆Abs signal is positive over the measured temporal… | 1 | Supported | — | High |
| B-02 | The ∆R/R spectra exhibit dispersive-type lineshapes while the ∆T… | 1 | Supported | — | High |
| B-03 | The ∆Abs spectrum is modulated at the spectral positions… | 1 | Supported | — | Medium |
| B-04 | The positions of these features are relatively constant over… | 1 | Supported | — | Medium |
| C-01 | In Eq. (4), we use previously reported parameters [19,… | 1 | Contradicted | Minor | High |
| C-02 | we determine B and C using a set of… | 2 | Unsupported | Major | Medium |
| C-03 | carrier diffusion lengths are significantly smaller than the spot… | 1 | Supported | — | High |
| C-04 | The first-order recombination coefficient, while negligible at the injected… | 2 | Unsupported | Major | Medium |
| C-05 | The hot carrier thermalization was captured through the electron-optical… | 1 | Partially Supported | Minor | Medium |
| C-06 | The anharmonic optical to acoustic phonon decay was captured… | 1 | Partially Supported | Minor | Medium |
| C-07 | The value of the extended state mobility has been… | 1 | Supported | — | Medium |
| C-08 | The dynamics of charge-carrier cooling, as shown in Fig.… | 2 | Partially Supported | Minor | Medium |
| C-09 | We find that after a delay time of approximately… | 2 | Contradicted | Major | Medium |
| D-01 | At carrier densities of ∼ 1018 cm−3 , we… | 2 | Partially Supported | Major | Medium |
| D-02 | the effective charge carrier lifetime (τc−1 = A +… | 1 | Supported | — | High |
| D-03 | second-order free carrier recombination with B = (1.3 ±… | 1 | Supported | — | High |
| D-04 | shows that, in the density range studied here, the… | 2 | Partially Supported | Major | Medium |
| D-05 | Our value of B is lower than the reported… | 1 | Partially Supported | Minor | Medium |
| D-06 | Scholz et al. concluded that third-order recombination was the… | 1 | Supported | — | Medium |
| D-07 | This addresses long-standing uncertainties concerning the dominant order and… | 3 | Partially Supported | Major | Medium |
| D-08 | Our results demonstrate that interpreting single-wavelength decay kinetics to… | 2 | Unsupported | Minor | Medium |
| E-01 | we are able to separate the electronic, thermal, and… | 2 | Partially Supported | Major | Medium |
| E-02 | our functional form for ∆εr reproduces the experimentally measured… | 2 | Partially Supported | Minor | Medium |
| E-03 | We verified that this approximation had minimal effect on… | 1 | Unsupported | Minor | Medium |
| E-04 | We determine the bandgap temperature coefficient dEg /dT =… | 2 | Partially Supported | Minor | Medium |
| E-05 | the thermal contributions that shift the band edge are… | 1 | Supported | — | Medium |
| E-06 | lattice heating effects dominate on timescales longer than 100… | 1 | Supported | — | Medium |
| F-01 | both higher-order recombination … lead to homogenization of carrier… | 2 | Supported | — | Medium |
| F-02 | carrier diffusion lead to homogenization of carrier density within… | 2 | Partially Supported | Major | Medium |
| F-03 | Importantly, the electronic temperature remains elevated over a timescale… | 1 | Partially Supported | Minor | Medium |
| F-04 | the calculated carrier-density-dependent diffusion length LD = √Dτc [33,… | 1 | Supported | — | Medium |
| F-05 | after a delay time of 100 ps, the carrier… | 1 | Partially Supported | Cosmetic | Medium |
| F-06 | At a depth of 200 nm, the initial carrier… | 1 | Supported | — | Medium |
| F-07 | our model accounts for progressive carrier localization in time… | 2 | Partially Supported | Major | Medium |
| G-01 | amorphous semiconductors in the thin film limit pose several… | 1 | Partially Supported | Minor | Medium |
| G-02 | develop a transferable model capable of separating electronic, thermal,… | 2 | Partially Supported | Major | High |
| G-03 | However, these aspects have not been integrated into a… | 1 | Partially Supported | Minor | Medium |
| G-04 | Furthermore, this methodology can be extended to treat more… | 1 | Unsupported | Minor | Medium |
| G-05 | This allows us to quantify essential optoelectronic properties of… | 2 | Partially Supported | Minor | Medium |
| G-06 | Time-resolved optical methods can provide high-throughput, contactless probing of… | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Esser et al., Phys. Rev. B 41, 2879 (1990) [paper ref. 21] | abstract | confirmed |
| C-002 | Scholz et al., ACS Appl. Electron. Mater. 1, 2396 (2019) [24] | abstract | corrected |
| C-003 | Liu, Xiang, Zhou, Phys. Rev. B 112, 155301 (2025) [47] | abstract | corrected |
| C-004 | Atta-Fynn et al., Phys. Rev. B 95, 104205 (2017) [19] | abstract | confirmed |
| C-005 | Lin et al., ACS Energy Lett. 9, 298 (2024) [63] | abstract | confirmed |
| C-006 | Park & Han, J. Appl. Phys. 65, 4456 (1989) [36] | abstract | confirmed |
| C-007 | Cocker et al., Phys. Rev. B 96, 205439 (2017) [60] | full_text | confirmed |
| C-008 | Silver et al., Appl. Phys. Lett. 50, 983 (1987) [59] | abstract | confirmed |
| C-009 | White et al., J. Appl. Phys. 84, 4984 (1998) [23] | abstract | confirmed |
| C-010 | Tanguy et al., Appl. Phys. Lett. 53, 880 (1988) [25] | abstract | confirmed |
| C-011 | Sakata et al., J. Appl. Phys. 81, 1323 (1997) [39] | abstract | corrected |
| C-012 | Ferlauto et al., J. Appl. Phys. 92, 2424 (2002) [41] | abstract | corrected |
| C-013 | Hack et al., J. Appl. Phys. 53, 6270 (1982) [34] | abstract | corrected |
| C-014 | Le Comber & Spear, Phys. Rev. Lett. 25, 509 (1970) [11] | abstract | confirmed |
| C-015 | Pfost et al., Phys. Rev. B 30, 1083 (1984) [37] | abstract | confirmed |
| C-016 | Prokofiev et al., Phys. Rev. B 89, 125409 (2014) [46; SM 5] | abstract | confirmed |
| C-017 | Esser et al., Phys. Rev. B 47, 3593 (1993) [31] | abstract | confirmed |
| C-018 | Shcherbakov et al., Nano Lett. 15, 6985 (2015) [40] | abstract | confirmed |
| C-019 | Wang et al., Phys. Rev. Applied 11, 064039 (2019) [12] | abstract | unverified |
| C-020 | Wilkinson et al., Sci. Data 3, 160018 (2016) (checklist benchmark) | abstract | confirmed |

## Appendix C: Limits of this review

- Of twenty outside sources, eighteen were read at abstract level, one (Cocker et al., arXiv version) in full text and one (Wang et al., C-019) is unverified because its abstract gives no a-Si:H mobility values; publisher pages (APS, ACS, AIP) were blocked by bot checks, and open copies of Atta-Fynn et al. and of Liu et al. were not reachable. Details that are only in the full texts (Esser's value of B and fit window; Scholz's density and delay ranges; the full texts of [4, 5] for τ_pl) are unverified; C-06 is judged on the two abstracts.
- The statements that electron and hole drift mobilities differ and holes are the slower carrier in a-Si:H (the abstract of C-011 gives only that their ratio was determined) and that E_u = 50 meV and E_g ≈ 1.7 eV are typical of a-Si:H were not opened and are the reviewer's recollection; none carries a Critical or Contradicted verdict. Where they appear they are marked as recollection.
- The fluence series, raw transients, fit code and the fit results for B and C were not available (data on request only); verdicts that depend on them are Unsupported, not Cannot Evaluate, because the paper offers them as evidence it does not show.
- The numerical checks in Group F use a reproduction of Eq. (4a) with a Q_abs(z) digitized from Fig. 2d (re-digitized in Phase 7, ± 0.1×10⁻³ nm⁻¹); with D(t) it reproduces the Fig. 6c profiles to about 10–15%, and the other equations (4b–4d), optics and spectra were not reproduced.
- Values read off plots carry the reading uncertainty stated in each place.
- No author-related information was sought.
