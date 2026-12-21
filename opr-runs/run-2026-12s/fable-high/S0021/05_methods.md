# Phase 5: Methods deep-dive

## Topic 1: Film preparation and characterization

**What the paper does.** Films are "prepared using magnetron sputtering" (p. 4). Thickness comes from one SEM cross-section per film (Fig. 1); composition from an EDS map of the 199 nm film (Fig. 2). Nothing else: no target composition, power, pressure, substrate, substrate temperature or anneal; no diffraction, Raman or TEM; no Sn:S ratio; no grain-size analysis; no statement of how many films were made per thickness.

**What standard practice requires.** That the deposited film is the named compound is ordinarily shown by diffraction or Raman and a quantified composition, and the deposition conditions are given so the work can be repeated (P-2, P-28; judgement of this review, no benchmark source opened). Texture matters here in particular because SnS transport is anisotropic [C-004].

**Assessment.** Gap. The SEM cross-sections are clear and carry scale bars and thickness markers, and the Al transducer layer is visible, which is useful. But the identity of the films as single-phase, undoped SnS rests on an elemental map of one film, and Fig. 1 shows that morphology differs between thin (granular) and thick (columnar) films, so thickness is not the only variable in the series.

**Claims affected.** A-04; through it C-07, E-01, E-03, F-01.

**What would close it.** XRD patterns (with texture coefficients) and quantified EDS or XPS for all four films; grain sizes; the deposition conditions and substrate.

## Topic 2: Seebeck coefficient and electrical conductivity (ZEM-3)

**What the paper does.** A paragraph (p. 5) describes the instrument's general principle: static DC Seebeck measurement and DC four-probe resistivity under low-pressure helium, with conductivity "derived by incorporating the geometric dimensions of the sample". No description of the film samples as measured: substrate, lateral dimensions, contact arrangement, whether the Al layer of Fig. 1 was present, number of runs, heating and cooling data, or uncertainties.

**What standard practice requires.** Uncertainties on S and σ (P-3); the substrate identified and shown not to conduct in parallel over the temperature range (P-30); repeat runs or samples (P-20); and, where the discussion turns on carrier concentration and mobility, Hall data (P-29). P-29 and P-30 are judgement of this review; no benchmark source was opened for them.

**Assessment.** Gap, with sound points. The data are internally consistent: the plotted power factors are reproduced from the plotted S and σ (C-06), and σ scales with thickness the way film conduction should (the four films have nearly the same σ although their thicknesses differ tenfold, which a fixed substrate conductance divided by film thickness would not give). That argues against gross substrate conduction, though it does not replace a substrate blank. Against this: the values are exceptional (PF of 30 to 35 μW cm⁻¹ K⁻² at 300 K, equal to the "~30" that [C-001] reports for hole-doped crystals) and the paper offers no uncertainty, no repeat and no Hall data; the thinnest film's σ carries roughly ±10 % from thickness roughness alone (A-05).

**Claims affected.** C-02, C-04, C-07, B-03, B-06, B-08, E-02, E-04.

**What would close it.** S and σ with stated uncertainties from heating and cooling runs on two samples per thickness; a bare-substrate run; Hall carrier concentration and mobility at 300 K at least.

## Topic 3: Thermal conductivity by TDTR and the series-resistance check

**What the paper does.** Ratio signals −V_in/V_out against delay time are fitted with "a thermal diffusion model" (p. 6); traces and fits are shown at four temperatures per film (Fig. 6), and κ with error bars at seven (Fig. 7). Eq. (3) gives the form of the error propagation. No modulation frequency, spot size, transducer thickness as used in the model, heat capacities, substrate properties or interface conductances are given, and the paper does not say which parameters were fitted.

**What standard practice requires.** The tutorial [C-005] describes the standard measurement as determining the through-plane conductivity together with the transducer/sample interface conductance, with a sensitivity analysis to show what the signal can determine, and cautions that for thermally thin films the sensitivity to the film's own conductivity is low (P-22, P-23, P-24). Reported interface conductances and inputs are needed for a reader to judge the fit (P-9, P-11).

**Assessment.** Gap. Showing the raw traces with fits (Fig. 6) and error bars on κ (Fig. 7) is good practice, and the error bars (7 to 10 %) are of the size the tutorial quotes for such fits. What is missing decides the interpretation of the thickness series.

*Worked check.* If each film has the same conductivity κ₀ and the fitted value absorbs a constant series resistance R, then d/κ_app = d/κ₀ + R, a straight line in d. Using the Fig. 7 values:

| T (K) | d/κ_app at 82, 199, 616, 813 nm (10⁻⁸ m² K W⁻¹) | Fitted κ₀ (W m⁻¹ K⁻¹) | Fitted R (10⁻⁸ m² K W⁻¹) | κ_app returned by the fit | κ reported |
|---|---|---|---|---|---|
| 300 | 3.90, 7.96, 22.0, 28.0 | 3.02 | 1.31 | 2.04, 2.52, 2.84, 2.88 | 2.1, 2.5, 2.8, 2.9 |
| 400 | 5.47, 11.1, 28.0, 38.7 | 2.25 | 1.84 | 1.50, 1.87, 2.11, 2.14 | 1.5, 1.8, 2.2, 2.1 |
| 500 | 6.31, 13.3, 38.5, 50.8 | 1.64 | 1.22 | 1.32, 1.49, 1.59, 1.60 | 1.3, 1.5, 1.6, 1.6 |
| 600 | 8.20, 16.6, 47.4, 58.1 | 1.44 | 2.88 | 0.96, 1.19, 1.35, 1.37 | 1.0, 1.2, 1.3, 1.4 |

Every reported value in the table is returned within 0.1 W m⁻¹ K⁻¹, inside the error bars. At the three temperatures not tabulated (added in Phase 7) the same fit gives κ₀ = 2.48, 1.95 and 1.63 W m⁻¹ K⁻¹ with R = 1.1, 1.7 and 2.8×10⁻⁸ m² K W⁻¹ at 350, 450 and 550 K, returning the reported values within 0.05 at 450 and 550 K and within 0.22 at 350 K (2.38 against 2.6 for the 616 nm film, where the plotted error bar is about ±0.25 and the 813 nm point is itself low). R of 1.1 to 2.9×10⁻⁸ m² K W⁻¹ is an interface conductance of 35 to 90 MW m⁻² K⁻¹. So the data do not distinguish a size-dependent film conductivity from a thickness-independent one (about 3.0 W m⁻¹ K⁻¹ at 300 K) with one interface resistance left in the film term. The check does not show that the paper's fits omitted an interface; it shows that the paper has to say how the interfaces were handled before the thickness trend can be read as a property of the films.

A second observation from Fig. 6: for the 616 nm film the 300, 400 and 500 K traces nearly coincide while the reported κ falls from 2.8 to 1.6, and the 600 K trace is well separated while κ changes little (1.6 to 1.3). The fitted κ therefore leans on temperature-dependent inputs (heat capacities, interface conductance) that are not given.

**Claims affected.** A-08, D-02, D-03, D-06, E-01, E-02, E-04, F-02.

**What would close it.** The model inputs and fitted interface conductances per film and temperature; sensitivity curves for the 82 nm film; a plot of d/κ against d; measurements at a second modulation frequency.

## Topic 4: Combining the measurements into ZT

**What the paper does.** ZT = S²σT/κ is computed from the ZEM-3 and TDTR values (p. 13, Fig. 8). The arithmetic is correct (E-01). No uncertainty is propagated.

**What standard practice requires.** The three properties along the same direction of the same material, or a demonstration that the material is isotropic (P-25); propagated uncertainty on the derived quantity (P-4). SnS has cross-plane lattice conductivity 40 to 60 % below in-plane [C-004], and standard TDTR is through-plane [C-005].

**Assessment.** Gap. The measurement directions are not stated; from the instruments and the sample geometry in Fig. 1 they differ (in-plane electrical, through-plane thermal). With no texture data, the plotted ZT may over- or under-state the in-plane figure of merit by up to about a factor of two. Independently, a ZT uncertainty of at least 13 to 15 % (7 to 10 % from κ, 5 % assumed on S and on σ with S entering squared, added in quadrature) is not shown, and it is comparable to several of the differences the paper interprets.

**Claims affected.** E-01, E-02, E-03, E-04.

**What would close it.** An in-plane κ measurement on the same films (or XRD showing random orientation), and error bars on Fig. 8.

## Topic 5: The bulk comparison

**What the paper does.** Curves labelled "He et al." are overlaid on Figs. 3, 4, 5, 7 and 8 and described as "undoped bulk SnS" (p. 6), "bulk material" and "traditional bulk materials" (p. 13). The paper does not say which sample or crystal direction of [32] was digitized.

**What standard practice requires.** A control in which the claimed effect should be absent (P-6): here, bulk SnS of the same doping state measured the same way and along the same directions.

**Assessment.** Gap. The abstract of [32] describes hole-doped SnS crystals [C-001], and the plotted curve's power factor at 300 K (30.7 μW cm⁻¹ K⁻²) matches that paper's hole-doped starting material. The comparison therefore differs from the films in doping, crystallinity and (for κ and ZT) probably direction, as well as in dimensionality. It cannot isolate an effect of dimensionality. Including a literature reference curve on every figure is in itself helpful to the reader.

**Claims affected.** B-02, B-08, C-07, C-08, D-02, E-03, E-04, F-01, F-02.

**What would close it.** A bulk reference made from the target material, or literature data for undoped polycrystalline SnS, with the source sample and direction stated.

## Topic 6: Replication, uncertainty and what is treated as a difference

**What the paper does.** One film per thickness is reported, with seven temperatures each. Only κ has error bars. Differences of a few percent between curves, and single-point features, are interpreted: the 199 nm dip in S at 550 K (B-09, B-10), the power-factor recovery at 500 K (C-09), the ZT maximum at 550 K (E-04), the 82 nm film's ZT against bulk (E-03).

**What standard practice requires.** The number of independent samples stated and differences judged against uncertainties (P-20, P-21).

**Assessment.** Gap. The scatter in the curves themselves (for example the 813 nm κ dropping from 2.9 to 2.3 between 300 and 350 K while the 616 nm film goes from 2.8 to 2.6) is of the same size as features the text interprets. The broad trends (S rising with T, σ and κ falling with T, 82 nm lowest in S, PF and κ) are large compared with any plausible uncertainty and stand.

**Claims affected.** B-09, B-10, C-07, C-09, E-02, E-03, E-04.

**What would close it.** Repeat samples, heating and cooling runs, and error bars on S, σ, PF and ZT.

## Topic 7: Consistency between text, figures and quantities

**What the paper does.** Quoted values match the figures (B-11, C-05, C-06), and PF and ZT are reproducible from S, σ and κ (C-06, E-01). Three statements in the text do not match the figures: the high-temperature behaviour of S (B-09), the power factor being less affected than κ by thinning (D-07), and the 199 nm power factor being "generally higher" than bulk (C-07). The thickest film is called 800 nm twice.

**What standard practice requires.** Text that describes what the figures show (P-16, P-17, P-18).

**Assessment.** Sound for the numbers; gap for the three statements above, one of which (D-07) bears on the headline.

**Claims affected.** B-09, C-07, D-07.

**What would close it.** Correcting the three statements.

## Topic 8: Availability

**What the paper does.** No data or code statement; no supplementary material; the comparison curves are digitized from [32] without saying how.

**What standard practice requires.** Data behind the main figures available, and analysis described well enough to repeat (P-1, P-2).

**Assessment.** Gap. The TDTR analysis in particular cannot be repeated from the paper.

**Claims affected.** None directly.

**What would close it.** The numerical data of Figs. 3 to 8 and the TDTR model inputs, deposited or tabulated.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 1, 3, 8; A-04, A-08 |
| P-3 | Uncertainty on each quantity | departs (only κ has error bars) | Topics 2, 6; A-05, C-07, E-02 |
| P-4 | Uncertainty carried into PF, ZT | departs | Topic 4; E-01, E-02, E-04 |
| P-5 | Calibration described | not enough detail to tell | Topic 2, Topic 3 |
| P-6 | Control without the effect | departs | Topic 5; B-02, B-08, E-03, F-01 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 6 |
| P-8 | Alternatives tested by measurement | departs | B-03, B-04, B-08, D-03, F-02 |
| P-9 | Processing steps described | departs | Topic 3; A-08 |
| P-10 | Unprocessed data shown | complies (TDTR traces in Fig. 6) | Topic 3 |
| P-11 | Robust to processing choices | not enough detail to tell | Topic 3; A-08 |
| P-12 | Evidence for tier-3 claims | departs | B-04, C-07, E-03, E-04, F-02 |
| P-13 | Independent lines of evidence | departs | F-01, F-02 |
| P-14 | Conclusions matched to results | departs | A-01, A-02, F-01, F-03 |
| P-15 | Values beyond reported bests | departs (not remarked on) | Topic 2; C-07, E-03, E-04 |
| P-16 | Same samples and values everywhere | complies, except "800 nm" label | Topic 7; A-05, C-06 |
| P-17 | Derived numbers recomputable | complies | C-06, E-01, E-04 |
| P-18 | Figures show what text says | departs in three places | Topic 7; B-09, C-07, D-07 |
| P-19 | Separate panels, separate data | complies (no repeated panel found in Figs. 1, 6) | Topic 3 |
| P-20 | Sample number and replication | departs | Topic 6; E-02, E-04 |
| P-21 | Scatter and differences against uncertainty | departs | Topic 6; C-07, C-09, D-02, E-03 |
| P-22 | TDTR direction stated | departs | Topics 3, 4; E-01 |
| P-23 | TDTR inputs, interfaces, sensitivity | departs | Topic 3; A-08, D-03 |
| P-24 | Thin films thermally thick enough | not enough detail to tell | Topic 3; A-08, D-03 |
| P-25 | Same direction for S, σ, κ | departs | Topic 4; E-01 |
| P-26 | Size below de Broglie wavelength | departs (films 9 to 190 times larger) | A-03, B-04, F-02 |
| P-27 | Thickness against phonon mean free path | departs on the source read; the paper's own source not accessible | D-05, D-06 |
| P-28 | Phase and stoichiometry | departs | Topic 1; A-04 |
| P-29 | Hall carrier data | departs | Topic 2; B-03, B-06, C-02 |
| P-30 | Substrate identified and excluded | not enough detail to tell | Topic 2; C-07 |

## Effect on verdicts

No verdict changed.
