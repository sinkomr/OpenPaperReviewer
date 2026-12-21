# 05 Methods deep-dive

## Topic 1: Samples, composition and structure

**What the paper does.** One stack, PI (25 µm)/Ta (15 nm)/CFA (25 nm)/Cu (5 nm), DC sputtered (p. 2). Composition ≈ 52 at.% Al by EDXS over several regions (p. 2), without uncertainty or Co:Fe ratio. The films are called amorphous (p. 2); morphology by AFM/SEM. All structural evidence is in SM S4–S5, which is not available.

**What standard practice requires.** Composition with an uncertainty and all three elemental fractions; a structural measurement (XRD or electron diffraction) shown; a local-structure probe if local order is claimed (P-12, P-13, P-16).

**Assessment.** Gap. The Co:Fe ratio is needed to choose a model and to interpret Ms; nothing measured supports the "inverse-Heusler-like local order" of the title. The measured Ms (≈ 1.02 × 10^6 A/m) equals that of stoichiometric Co2FeAl and is 2.5 times the paper's own Al-rich model, which calls the composition, the volume normalisation, or both, into question.

**Claims affected.** A-01, A-02, A-05, A-06, D-02, C-01, E-01.

**What would close it.** EDXS or RBS with uncertainty and Co:Fe ratio; XRD; EXAFS or PDF compared with the Al2CoFe model.

## Topic 2: Strain generation and calibration

**What the paper does.** Bending over concave and convex molds and deposition on pre-bent substrates (p. 2; Fig. 1; SM Fig. S1). Strains 0.03, 0.12 and 0.25% of each sign; no radii, no formula, no Young's modulus stated in the main text; the stress axis of Fig. 4(c) has no unit. Which data come from which strain method is not stated.

**What standard practice requires.** Radii, ε = t/2R (or a direct strain measurement), and the modulus used for stress, as in Gueye et al., who give radii of 13.2, 32.2 and 59.2 mm and E = 243 GPa [C-001] (P-5, P-25).

**Assessment.** Gap. The stated strains need radii of ≈ 5–42 mm, which is plausible, but not traceable. The stress/strain ratio implied by Fig. 4(c) (≈ 21.5 GPa if MPa) is about a tenth of the modulus [C-001] used for CFA. If separate depositions supplied different strain states, sample-to-sample variation enters every strain-dependent quantity.

**Claims affected.** A-03, A-04, B-12, C-01.

**What would close it.** A table of radius, strain, method and film piece for every data point, and the modulus with its source.

## Topic 3: SQUID magnetometry of a bent film (absolute Ms)

**What the paper does.** Ms in A/m at seven strains (Fig. 4a), "determined from the measured M–H hysteresis data"; the raw loops are not shown (in-plane and out-of-plane loops in SM Fig. S8). No volume, area, mounting, substrate subtraction or uncertainty is described.

**What standard practice requires.** Geometry and centring corrections for mm-size samples, which reach several per cent [C-008]; substrate background subtracted with a bare-substrate measurement; the same piece measured flat before and after bending; replicates (P-10, P-24).

**Assessment.** Gap. The headline effect (−22%/+14%) is a few times the typical systematic error of the method [C-008], from one series with no repeat and no reference. A curved sample in the gradiometer has a geometry that differs between convex and concave mounting, which could produce a sign-dependent artefact; nothing excludes it. The absolute Ms is implausibly high for the stated composition (Topic 1).

**Claims affected.** C-01, C-04, B-10, E-01, F-01.

**What would close it.** Moment in A m² for one piece measured flat, convex, flat, concave, flat, with geometry corrections; a bare-substrate and a reference film (e.g. Ni or Co2FeAl) measured in the same holders.

## Topic 4: MOKE loops, anisotropy constants and λ

**What the paper does.** Longitudinal MOKE loops normalised to ±1 (Fig. 2), Mr/Ms (Fig. 3a), Hc(φ) (Fig. 3b), Ku "extracted from the hard-axis saturation field" (Fig. 4b), and λ from a linear fit of Ku against stress (Fig. 4c).

**What standard practice requires.** Normalisation to the saturated signal; Ku = µ0MsHk/2 with a defined axis; λ from the slope of the strain-induced anisotropy against stress, with the zero-strain anisotropy separated [C-001] (P-9, P-11, P-26).

**Assessment.** Sound for the qualitative result: the loops and the polar plot show the 90° easy-axis switch and its sign is that of λ > 0. Gap for the quantities: Ku in Fig. 4(b) implies µ0Hk ≈ 1.2–1.7 T, inconsistent with in-plane loops that change within tens of mT; Ku falls under tension while the hard-axis loop becomes harder; the Fig. 4(c) slope does not give 4.8 × 10^-6 with any consistent unit and has the opposite sign. Some normalised loops are unsaturated at ±30 mT (Fig. 2b, 2c), so Mr/Ms from them depends on how the loops were normalised. Note: the as-grown film already has an easy axis along the later strain direction (Fig. 3a), so tension and compression act on different starting anisotropies; this is not discussed.

**Claims affected.** B-02, B-04, B-08, B-10, B-11, B-12, B-13.

**What would close it.** The Hk values, the Ms and the formula for each Ku, the Ku axis definition, the stress unit and modulus, and a fit with uncertainty.

## Topic 5: DFT+U on strained ordered cells

**What the paper does.** VASP, PBE (citing both PBE [35] and PBEsol [36]), 520 eV, DFT+U (UCo = 3.5, UFe = 4.5 eV), strains of ±1–5% described as "uniaxial" (Fig. 5) and "epitaxial" (Table I), unstrained cells fully relaxed (p. 2). Al2CoFe built from an inverse-Heusler cell (p. 2, p. 4). Results in Table I and Fig. 5.

**What standard practice requires.** Configuration energies of competing collinear states at each strain (P-28); U sensitivity (P-27; cRPA values for Co2FeAl [C-003]); the strain protocol (which axes fixed, which relaxed); points in the measured strain range; consistent reporting of site and total moments.

**Assessment.** Gap. The Al2CoFe result is a step between two magnetic solutions between 0 and ±1%, with no energies, no U test and no points in the experimental range (≤ 0.25%). Table I and Fig. 5(b) disagree on the total moment at 0% and under tension. UFe is about 1 eV above the cited cRPA effective value. The Co2FeAl reference calculation is sound and agrees with the Slater–Pauling value [C-007].

**Claims affected.** D-01 (sound), D-04, D-05, D-06, D-07, D-08, D-09, E-01, E-02.

**What would close it.** Energies of parallel and antiparallel Co–Fe states at strains of 0, ±0.1, ±0.25, ±0.5 and ±1%, at U = 0 and cRPA values, with one consistent table of site and total moments.

## Topic 6: Consistency between experiment and model

**What the paper does.** Compares the sign of the Ms change (Fig. 4a) with the sign of the DFT total-moment change (Fig. 5b), and adds a Landau model not fitted to either.

**What standard practice requires.** Comparison in the same units and strain range (P-15, P-17).

**Assessment.** Gap. Converted to A/m, the model gives ≈ 4.0 × 10^5 A/m (0%) and ≈ 6.3 × 10^5 A/m (compressed), versus 1.02–1.17 × 10^6 A/m measured; the model change is a step at ≥ 1%, the data a graded change at ≤ 0.25%. Only the sign agrees. The Landau analysis is internally correct (Eqs. 3–6), except that Eq. (7) does not support the "increasing aCo" route in the antiparallel state.

**Claims affected.** E-01, E-02, E-03, E-04, E-06, E-07.

**What would close it.** DFT points inside the measured strain range, in A/m, and an element-resolved measurement of the films.

## Topic 7: Statistics, replication and availability

**What the paper does.** One loop per state; one point per strain; no error bars anywhere; number of films not stated. No data or code availability statement; the SM is cited throughout but is not public; reference [27] is a placeholder, and the text cites an "updated SM".

**What standard practice requires.** Replicates and uncertainties for every plotted quantity (P-3, P-20, P-21, P-23); data and SM available (P-1).

**Assessment.** Gap. For a tier-3 effect of −22%/+14% the absence of any uncertainty or replicate is the main weakness of the paper's central experimental claim. Nine claims could not be evaluated because their evidence is only in the SM.

**Claims affected.** C-01, A-01, A-02, A-04, A-05, B-06, B-07, D-03, D-11, D-12.

**What would close it.** Error bars from repeated measurements on at least two films; the SM published with the preprint; a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability statement | departs | Topic 7 |
| P-2 | DFT and Ku/λ reproducible detail | departs | D-08, B-12; Topics 4, 5 |
| P-3 | Uncertainties on reported quantities | departs | C-01, B-12, A-01; Topic 7 |
| P-4 | Uncertainty propagated into λ | departs | B-12 |
| P-5 | Ms and strain calibration described | departs | A-03, C-01; Topics 2, 3 |
| P-6 | Control film or unbent remeasurement | departs | C-01, C-04, B-09, F-01 |
| P-7 | Blinding or fixed analysis | not applicable | Not standard for this measurement type; noted only |
| P-8 | Alternatives for Ms change tested | departs | C-01; Topic 3 |
| P-9 | Loop normalisation and Ku extraction | not enough detail to tell | B-04, B-10; Topic 4 |
| P-10 | Raw SQUID loops shown | departs | C-01, B-07; Topic 3 |
| P-11 | Robustness of Ku reading | not enough detail to tell | B-10 |
| P-12 | Tier-3 evidence strength | departs | A-06, C-01, E-02 |
| P-13 | Independent lines of evidence | departs | C-01, A-06, E-03, D-02 |
| P-14 | Conclusions match results | departs | F-01, F-02, F-03, B-09, E-02 |
| P-15 | Values beyond established limits | departs | C-01, B-10, E-01; Topics 1, 4, 6 |
| P-16 | Same values everywhere | departs | D-06, D-05, A-01; Topic 5 |
| P-17 | Recomputable numbers | departs | B-12, D-06, E-01 |
| P-18 | Figures match text, units shown | departs | B-03 (panel label), B-12 (stress unit), B-05 (angle reference) |
| P-19 | Separate panels, separate data | complies | B-08: the 0% loops in Fig. 2(c) and 2(d) differ, so they are not duplicated; they indicate different pieces or mountings |
| P-20 | Number of independent samples | departs | C-01; Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | C-01 |
| P-22 | Choice of representative loops | not enough detail to tell | B-01, B-08 (loops at 0.03% and 0.12% are in the missing SM) |
| P-23 | Scatter vs measurement noise | not enough detail to tell | C-01 (no error bars; the 0.03% compressive point lies below 0%) |
| P-24 | SQUID geometry corrections, same piece | departs | C-01; Topic 3 |
| P-25 | Strain from radius and modulus | departs | A-03, B-12; Topic 2 |
| P-26 | λ from anisotropy vs stress slope | departs | B-10, B-11, B-12; Topic 4 |
| P-27 | U justified and sensitivity shown | departs | D-08, D-09; Topic 5 |
| P-28 | Competing configurations compared by energy | departs | D-05, D-07; Topic 5 |

## Effect on verdicts

No verdict changed.
