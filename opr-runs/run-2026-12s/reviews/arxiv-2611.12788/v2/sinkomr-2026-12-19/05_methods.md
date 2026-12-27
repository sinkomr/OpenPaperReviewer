# Phase 5: Methods deep-dive

## Topic 1: Crystal growth and structural characterization

**What the paper does.** HPHT growth at 7 GPa (and 5 GPa) from sol-gel precursors with La:Ni 6:5 (n = 4) and 7:6 (n = 5), Pt capsule, 1600 °C to 1480 °C over 8 h, quench (p. 7); single-crystal XRD on a Rigaku XtaLAB mini II and Rietveld refinement of crushed crystals (pp. 2-3, 7-8); Table 1; batch comparison in SM5.

**What standard practice requires.** Crystallographic reports give R factors, reflection counts, occupancies and refinement details in a table; mixed-layer phases need an image-based check for intergrowth. An independent HPHT study of the n = 5 phase gives crystallographic data deposition numbers and STEM imaging that confirms the stacking [C-001].

**Assessment.** Sound for identifying the phases (lattice parameters, stacking period 17.83 and 21.65 Å recomputed from Table 1, a single-phase powder fit). Gap: no R factors or reflection data; no electron microscopy for intergrowths; the n = 5 batch pressure is unstated; one La6Ni5O16 batch.

**Claims affected.** A-01 to A-08.

**What would close it.** CIF files with R factors, STEM or TEM across a crystal, the pressure and batch count for n = 5.

## Topic 2: Topotactic reduction and composition (TGA, EDX, PXRD)

**What the paper does.** CaH2 reduction in evacuated quartz ampoules at 300 °C for 100 or 130 h, direct or indirect contact (p. 7); TGA of "as-grown" and "reduced" samples to 2.5 La2O3 + 4 Ni (Fig. 2j); EDX of about 20 points (Fig. 2i); PXRD with I4/mmm (Fig. 2h); c-axis ratios (Fig. 2c); a forming-gas test (SM7).

**What standard practice requires.** Oxygen content is measured on the same material used for the physical measurements, with repeats, stated atmosphere, heating rate and mass, an uncertainty, and an independent valence probe (X-ray absorption or titration); for hydride reductions a hydrogen check. A comparable study reports TGA oxygen contents for three reduction temperatures and notes that its bulk TGA value is likely slightly higher than the intrinsic content [C-001].

**Assessment.** Gap. The TGA arithmetic is right (C-06, C-07) and the as-grown value (12.89) is within 1% of nominal. But the reduced value (9.605, 4% below ideal) is reported without uncertainty, atmosphere, mass or repeat, and is read as "fully reduced"; the EDX oxygen is ±18%; hydrogen, Ca residues and Ni metal are not checked; the Methods section does not describe TGA or EDX.

**Claims affected.** C-02, C-03, C-04, C-05, G-02, G-04, G-06.

**What would close it.** Repeated TGA with stated conditions on crystals from the superconducting batches, hydrogen analysis and a direct valence measurement.

## Topic 3: SQUID magnetometry and the shielding fraction

**What the paper does.** MPMS3 ZFC magnetization of crystals on quartz holders with minimal grease; 4πM/H at 10-1000 Oe (Fig. 3b), at 50 Oe for reduction series (Fig. 3c), at 50 and 100 Oe for individual crystals (SM8); M(H) at 2 K in VSM mode (Fig. 3a); subtraction of a background measured on over-reduced crystals (p. 4).

**What standard practice requires.** A shielding fraction is quoted after correction for the effective demagnetizing factor of the actual shape, with the crystal volume and its uncertainty, ZFC and FC curves, and the field dependence; for a cuboid the factor is computed from the geometry [C-010]. For a study that quotes 26% on seven pieces, the total mass and field are given [C-001].

**Assessment.** Gap. The data are raw 4πM/H, with "minimal" demagnetization asserted (D-06) though a cuboid formula gives N ≈ 0.31-0.40 for the stated dimensions and about 0.17 for the thinner platelets the weighed masses imply; the mass stated disagrees with the stated dimensions by about 2.8 times (D-07), so the volume and shape behind the fractions are unresolved; the field dependence (-0.87 to -0.15 between 10 and 1000 Oe) is large and not discussed; FC data are not visible; the weighing method and the VSM scaling for Fig. 3a are not described. Sound: the use of over-reduced crystals as a background control (D-05) and the display of all reduction conditions.

**Claims affected.** D-02 to D-09, G-01, G-03.

**What would close it.** ZFC and FC data from 1-10 Oe with a computed demagnetization factor and measured volume for each crystal.

## Topic 4: Specific heat and the phonon background

**What the paper does.** PPMS relaxation calorimetry on several crystals together on a sapphire platform with Apiezon N, addenda subtracted, three points per temperature, zero field only; a fit of one Debye and two Einstein terms with N = 19 and an electronic entropy constraint at T* = 20 K to the data at 19.5-80 K and below 4 K; α-model and two-component fits (SM pp. 17-19).

**What standard practice requires.** A normal-state γn fixed with data independent of the superconducting fit, typically the high-field Cp; the sample mass and number of crystals; the addenda fraction; and a magnetic or in-field test that the anomaly is superconducting. A comparable study measures 0, 7 and 14 T on a 13 mg pellet, fits the 14 T data and checks entropy balance [C-001].

**Assessment.** Mixed. Sound: the raw Cp is shown with the fit; the as-grown compound is a useful null over 8-19 K (E-01); the fit-range sensitivity is shown (SM10h); the two-gap versus two-component comparison is disclosed with its limits. Gap: zero field only, so γn depends on the phonon model; fit residuals of about ±2-2.5% are comparable to the 10% of γn that matters; the sample mass and addenda fraction are not stated; the specific-heat crystals are not the magnetically characterized ones.

**Claims affected.** E-01 to E-06, G-01, G-03.

**What would close it.** Cp in a field that suppresses the anomaly, with the sample mass and the addenda fraction, and SQUID data on the same crystals.

## Topic 5: Resistive transport, contacts and the Hc2 analysis

**What the paper does.** Four-probe van der Pauw measurements in a 14 T PPMS, contacts of silver epoxy cured at 350 °C under argon (Methods p. 7) or room-temperature-drying paint (Fig. 4b); Hc2 from 90%, 50% and 10% criteria with WHH, GL and power-law fits (SM pp. 11, 14); anisotropy and coherence lengths from initial slopes.

**What standard practice requires.** Contact method and current stated per curve; the criterion for Hc2 given with its range; extrapolations to zero temperature reported with the span of criteria and models; for a layered superconductor, a comparison of ξc(0) with the layer-repeat period and an angle-dependent Hc2 [C-011, unverified].

**Assessment.** Mixed. Sound: three criteria and two models are shown (SM9), the dominant systematic is acknowledged, and field dependence of the resistive transition is shown for both orientations (F-01). Gap: contact type is not stated for each curve (S1 appears with both); the 350 °C cure exceeds the reduction temperature; the residual is 5-6%, not 2% (F-02); the abstract's γ ≈ 2.4 is one value in a 1.9-3.6 range; the 3D argument compares ξc(0) with the intra-block and inter-block gaps instead of the block period c/2 (F-06).

**Claims affected.** F-01 to F-08, G-04.

**What would close it.** Contact type per curve, a same-crystal contact comparison, angle-dependent Hc2 and the repeat period used in the dimensionality test.

## Topic 6: Consistency between techniques

**What the paper does.** It compares onset temperatures, volume fractions and the 90-100 K feature across transport, magnetization and specific heat (Discussion p. 6).

**What standard practice requires.** Quantities from different probes are compared on the same samples, with uncertainties, and the same sample list is used throughout.

**Assessment.** Gap. The onsets agree within 1-2 K (good), but the quoted 18.7 K, 17.2 K and "18 K" are not tied to samples; the two volume fractions are from different crystals (best individual crystals against an unspecified ensemble); the 90 K feature is named near 90 K in the abstract and 98 K in the text; the stated crystal mass and size disagree; the oxygen content of the physical-measurement crystals is not measured; the n = 5 point of Fig. 4f comes from another study.

**Claims affected.** G-01, G-03, D-04, E-02, F-03, G-06.

**What would close it.** One table listing each crystal with growth batch, reduction, mass, dimensions, oxygen content and each measurement made on it.

## Topic 7: Statistics, sample selection and reproducibility

**What the paper does.** Many crystals measured for shielding (SM8 shows at least seven per batch); four samples for transport; "several" for specific heat; reproducibility asserted ("every superconducting crystal displays the same Tc").

**What standard practice requires.** The number of independent crystals behind each result, the selection rule for those shown, uncertainties on volume fractions; no claim of reproducibility from a subset.

**Assessment.** Gap. SM8a shows crystals with 5-11% shielding that are not in the legend and the caption says "selected crystals"; the text's -0.65 is above the -0.55 to -0.63 of the legend crystals; fSC's uncertainty is limited to fit ranges; no uncertainty is given on Tc, γ or the oxygen content. Sound: the SM does display shielding of several reduction series including the weak ones.

**Claims affected.** D-02, D-08, D-09, E-02, G-03.

**What would close it.** A complete table of all crystals measured and the rule for choosing those plotted.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** The Supplemental Material is in the PDF (pp. 11-19). There is no data or code availability statement; no CIF files; the analysis equations and the fit parameters of the specific-heat and Hc2 analyses are given in SM.

**What standard practice requires.** A repository or a stated reason for withholding data, and enough detail for a re-analysis [FAIR; reproducibility manifesto, listed in the core card].

**Assessment.** Gap for data and code; sound for the description of the Hc2 and Cp fitting equations.

**Claims affected.** all (reproducibility).

**What would close it.** Deposit the raw M(T), Cp(T) and R(T) curves, the CIF files and the fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis detail repeatable | departs | Topics 2, 3, 4; D-03 |
| P-3 | Uncertainty on headline values | departs | C-03, D-04, E-02, F-05 |
| P-4 | Uncertainty carried through | departs | C-03, G-02, E-02 |
| P-5 | Calibration described | not enough detail to tell | Topics 2, 3; D-07 |
| P-6 | Control where effect is absent | complies | E-01, D-05 |
| P-7 | Selection of shown crystals | departs | D-08, Topic 7 |
| P-8 | Alternatives tested | departs | C-02, F-04, G-01, G-04 |
| P-9 | Processing steps described | departs | C-02, D-03, Topic 3 |
| P-10 | Raw next to processed | complies | Figs. 3b-f, SM8, SM10 |
| P-11 | Robustness to processing choices | complies | F-05, E-02 (fit ranges shown); model form not varied |
| P-12 | Evidence vs tier-3 claims | departs | G-02 |
| P-13 | More than one independent probe | complies | G-01 (three probes); departs for G-02 |
| P-14 | Conclusions matched to results | departs | G-02, G-03, G-04 |
| P-15 | Values beyond established limits | complies | F-07 (Pauli limit stated); the low ρ of Fig. 1j is not discussed (B-03) |
| P-16 | Same samples and values everywhere | departs | A-05, G-01, F-03 |
| P-17 | Numbers recomputable | departs | D-07, C-04, F-02 (others reproduce: C-06, C-07, F-08) |
| P-18 | Figures show what the text says | departs | Fig. 3 caption lettering; F-02 |
| P-19 | Separate measurements, separate data | not enough detail to tell | Fig. 3c direct 130 h and SM8b 0.014 mg share -0.19 at 2 K and -0.12 at 10 K but are labelled 50 and 100 Oe and differ near 15 K; whether they are one crystal is not stated |
| P-20 | Number of independent samples | departs | Topic 7 |
| P-21 | Effect sizes with uncertainty | departs | D-04, E-02 |
| P-22 | Exclusions and selection disclosed | departs | D-02, D-08 |
| P-23 | Scatter fits the measurement | complies | Fig. 3f error bars grow above 20 K as expected; SM8 scatter is plausible |
| P-24 | Demagnetization, volume, FC, field dependence | departs | D-04, D-06, D-07 |
| P-25 | Low-field shielding vs Hc1 | departs | D-03 |
| P-26 | γn fixed independently; mass stated | departs | E-01, E-02, E-04 |
| P-27 | Volume fractions compared on same crystals | departs | E-02, G-03 |
| P-28 | Measured oxygen and valence | departs | C-03, G-02, G-06 |
| P-29 | Hc2 range and ξc against block period | departs | F-05, F-06, F-07 |

## Effect on verdicts

No verdict changed.
