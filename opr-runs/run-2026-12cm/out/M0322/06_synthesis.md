# Review of "Flicker Spectroscopy of Soft Biopolymer Assemblies by Liquid Transmission Electron Microscopy"

| | |
|---|---|
| Paper | arXiv:2612.05425v1 |
| Notices on the paper | none found (https://arxiv.org/abs/2612.05425v1) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper analyses liquid-cell TEM videos of liposomes, amyloid-type protein assemblies and polymer micelles by contour flicker spectroscopy, and reports bending rigidities, interfacial tensions and how they depend on size, environment and composition. The videos and contour spectra are an attempt at a new measurement, but the mechanical constants are not established. The single most important reason is that the frame-to-frame contour variation is not shown to be thermal shape fluctuation: each frame averages 0.25 s, many orders longer than the relaxation times of the modes fitted, and no noise or rigid-object control is shown. Independently, the fitted expression is the spectrum of a flat two-dimensional sheet (with its area factor missing), not of a one-dimensional contour, and no spectrum shows the asymptotic exponents that would identify it (the PC spectrum does follow the fitted curve). Several conclusions also disagree with the paper's own figures.

**In plain language.** The authors filmed tiny particles in water with an electron microscope and tried to work out how stiff they are from how much their outlines jiggle. The jiggling seen is probably not the particles' natural thermal motion, which is far too fast for this camera timing, and the formula used to turn it into stiffness is not the right one. So the stiffness and tension numbers, and the comparisons built on them, should not be relied on yet.

## 2. What the paper establishes

- Liquid-cell TEM videos were recorded and frame-by-frame contours of nanoscale dark objects were extracted and Fourier analysed; images are shown for PC, Aβ42 and DOPC (A-09).
- The PC spectrum of Fig. 2B follows the fitted expression with the reported mean values.
- The six PC objects give a mean fit coefficient of 10.8 ± 2.3 kBT, which is the size of value expected for bilayers of polyunsaturated PC (Rawicz et al.); the number is consistent with the literature even though its origin is not established (B-01).
- The background citations on flicker analysis of condensates and on capillary-wave analysis by liquid-phase TEM are correct (F-04, F-06).
- Practice that is sound: the excluded modes n = 0 and 1 and the subtraction of the static shape are described; cumulative doses are tabulated; a second lipid was tried; a thickness criterion was set; the fibril interpretation is stated as a hypothesis.

## 3. Main problems

### 3.1 Critical

#### I-1: The fitted formula is not the spectrum of a contour (A-01, B-02, B-04, B-01)

Eq. 2, kBT/(σq² + κq⁴), is the height spectrum of a flat sheet without its area factor; its units are m⁴ while the plots are in nm². For the equatorial contour of a 3D interface the limits are q⁻¹ and q⁻³ (Faizi et al. 2020, which the paper cites). Integrating the sheet spectrum over the unobserved direction gives (kBT/2σL)[1/q − 1/√(q²+σ/κ)]. A TEM image is also a projection, which changes inferred κ even in optics (Rautu et al.). The PC spectrum follows Eq. 2 with the reported values closely (segment slopes about −1.8 and −3.3, a crossover), but Aβ42 becomes shallower with q (−3.1, then −2.6), which one κ and σ cannot produce, and the DOPC high-q segment (−2.2) sits on a flat tail (B-02). Agreement of the PC number with a literature spread of 3 to over 30 kBT cannot validate the method. Resolution: refit all spectra with the contour (or spherical-harmonic) form in correct units, and test on objects of known κ.

#### I-2: The contour variation is not shown to be thermal fluctuation (A-06, A-02, F-01, A-08, F-02)

With the relaxation law quoted on p.17 and water viscosity, τ is about 10⁻¹⁰ to 10⁻¹¹ s for the reported parameters at q = 0.1–1 nm⁻¹, against 0.25 s per frame: undulations would average out unless the dynamics were slowed about 10⁹-fold. An untruncated 1.5 nm Gaussian blur would remove almost all power above 2 nm⁻¹ (estimate; S1 gives a 5×5-pixel kernel and no pixel size), and for the Aβ42 video (0.46 e⁻/Å² in total) a Rose estimate gives 14–40 nm resolution with 32 assumed frames, and about 2.5–7 nm even with one, not 1 nm. The edge is a fixed threshold in speckle. No rigid-particle, blank or exposure-series control is shown. Resolution: those controls, a measured resolution at the dose used, and mode autocorrelations.

#### I-3: The size laws do not follow from the plotted data (D-01, D-03, D-06, D-02, D-04, D-05, D-07, E-06)

σ ∝ d^3.4 for Aβ42: a pure law through the largest point would give 0.09 mN/m at 10 nm, where about 45 is plotted; the fitted curve has a flat offset near 25–30 mN/m that is not stated, and a pure log-log fit of the digitized points gives 0.4. Tau averages the highest tension in Fig. 6, and κ for Aβ42 does trend upward, but the exponent is 0.58 ± 0.15 unweighted against 0.77 ± 0.05 stated, and size changes the number of modes and contrast, which no control separates from rigidity. Micelle κ scatters from 2 to 23 kBT, so the lack of a visible trend is weak evidence of constancy. Aβ40 is said to be consistent with stiffening, but the paper's own Fig. S2c gives b = −1.51 ± 0.58; captions say the tau and Aβ40 fits are omitted while the figures show them. The structural and "universal" interpretations have no model; σ is per unit area, so surface-area growth gives it no size dependence. Resolution: stated fit functions, per-particle tables, and a null size series.

#### I-4: The fibril effect rests on apparently single values (C-03, C-04)

Fig. 4C compares one value on and off a fibril at 22 nm; Fig. 4D–E give one ratio per size. The ratios range from 1.6 to 4.8 (κ) and 1.1 to 3.5 (σ), so they do not show size independence, and two σ ratios are close to 1. The fibril value of κ, 7.9 ± 0.8 kBT, coincides with a solution-series point near 24 nm in Fig. 5a; the paper should say whether they are the same datum. Doses differ fifteenfold (Table S1), the fibril sits under the contour, and Fig. 4B shows no identifiable oligomer outline. Resolution: many particles on and off fibrils in one video at one dose.

#### I-5: The cross-system comparison uses one particle per bar (E-01, E-02, E-03, E-04, E-05)

All five bars and error bars of Fig. 7 coincide with single points of Figs. 2, 5 and 6, although the caption says they are multi-particle averages. Micelles between 51.4 and 53.5 nm have (κ in kBT, σ in mN/m) of about (5.7, 209), (10.0, 177), (5.6, 321), (14.8, 155); the bar uses (5.6, 321). Their mean, about (9, 215), is not the lowest κ, and its σ is level with tau's 222 rather than by far the highest. The other Aβ40 particle near 52 nm has κ about 32 and σ about 145; tau particles near 50 nm span σ 51–222. Many particles in Fig. 5 exceed 10 kBT. Resolution: distributions over all particles in a stated size window.

### 3.2 Major

#### I-6: Interfacial tensions beyond physical limits (B-07, B-08, C-02)

Intact PC liposomes are assigned 181 ± 39 mN/m, higher than free bilayers as the paper says, but fluid PC bilayers rupture at about 3–10 mN/m (Olbrich et al., abstract). The stated explanation is said to account for this quantitatively, but no numbers are given, and σ ≈ κ/R² with κ = 10 kBT and R = 50 nm is 0.016 mN/m, about 10⁴ times too small. The large Aβ42 values share the estimator.

#### I-7: DOPC benchmark and lipid specificity (B-05, B-06)

One DOPC object about 0.7 × 1.1 µm (after 100 nm extrusion). Its high-q dashed segment, under Eq. S5 with the quoted σ, corresponds to κ of about 220–660 kBT, not 26.2. The comparison with PC is therefore not a demonstration of lipid specificity.

#### I-8: Sample identity and cell conditions (A-07, A-10)

The only thickness map (Fig. S5) reads t/λ 2.7–3.4 everywhere, while analysis is said to be restricted to 0.9–1.1 and regions above 1.3 excluded. No independent characterisation shows that the imaged objects, 4–95 nm, are the named oligomers.

#### I-9: Planar approximation outside its range (A-04)

qR is not ≫ 1 over the stated range: it is 0.5 at the stated lower ends, and 2 for the lowest mode.

#### I-10: Aβ42 compliance relative to PC (C-01)

The comparison inherits I-1 and I-2.

## 4. Minor and cosmetic points

- "200-fold" and "two orders of magnitude" beyond optics: the paper's own limits (6 nm⁻¹, 3 µm⁻¹) give 2000-fold (A-03).
- Surface-viscosity terms of order ηₛq grow with q; they are not negligible (A-05).
- The PC value (10.8 ± 2.3 kBT) overlaps the quoted 11–16 kBT, but that is one lipid's range; Table 1 lists a wider one (B-03).
- Aβ40 does not show the stiffening with size that p.11 attributes to Aβ40 and tau; the paper already calls these data too few to fit (D-05).
- No micrographs for Aβ40, tau or micelles (A-09).
- The secondary-nucleation reading is a stated hypothesis on an unestablished difference (C-05).
- Novelty on single-oligomer measurements was not checked (F-03).
- Data are promised on publication and no code is given (F-05).
- Caption of Fig. 4 says 50 nm scale bars; the images show 20 nm and 5 nm. SiN windows are given as about 50 nm (p.4) and 100–200 nm (p.5). Fig. 5 spans 4–95 nm, not 10–90 nm.

## 5. Concerns raised at intake

None (standard review).

## 6. References

- Support their use: Williamson et al. [28], Ou et al. [31], Faizi et al. 2024 [30].
- Support in part: Rautu et al. [19] (DOPC values, but also shows projection matters), Pan et al. [34] (DOPC, nothing on soy PC), Keskin and de Jonge [26] (graphene cells, 5 nm).
- Against the use: Faizi et al. 2020 [29] gives contour exponents q⁻¹ and q⁻³, unlike the fitted expression.
- Do not support: Nagarajan [50] (abstract: surfactant tails, nothing on Aβ) and Goedert et al. [52] (a synucleinopathy review; no tau-versus-Aβ kinetics).
- Supports the value: Rawicz et al. [33] (abstract).
- Could not be judged: Pécréaux et al. [16] (no open copy), Stine et al. [56] (abstract only).

## 7. Methods

Model: wrong dimensionality and normalisation. Time, resolution and dose: exposure, blur and dose are incompatible with the claimed signal. Contours: fixed threshold, untested; static subtraction and mode exclusion are sound. Cell: thickness map disagrees with the criterion. Samples: not characterised; Aβ40 imaged on a different instrument from the other species. Selection and uncertainty: no counts or rules; fit-covariance errors only. Availability: deposit not yet released.

## 8. What would settle the open questions

The first three are the smallest set that addresses the Critical findings.

1. A rigid particle and a blank region imaged and processed identically, plus spectra versus exposure time and dose rate.
2. Refit with the contour form in correct units, with projection considered, stated fit windows and local slopes.
3. A per-particle table (n, size, κ, σ, window, exclusions) with distributions for each species and for fibril-bound versus free oligomers at matched dose.
4. Measured resolution and t/λ at each analysed particle.
5. Independent characterisation of each preparation and replicates.
6. Release of videos, contours and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: flicker spectroscopy extended to 10–200 nm assemblies | not established |
| A-02: q to 6 nm⁻¹ gives direct κ | not established |
| A-06: fluctuations are genuine thermal motion | not established |
| B-01: PC κ ≈ 10 kBT | not established |
| B-04: platform validated | not established |
| D-01: Aβ42 κ increases with size | not established |
| D-03: Aβ42 σ ∝ d^3.4 | contradicted |
| D-06: micelle κ constant | not established |
| C-03: fibril association raises κ and σ | not established |
| C-04: stiffening independent of size | contradicted |
| E-01: all oligomers and micelles below 10 kBT | contradicted |
| E-02: micelles lowest κ, highest σ at 52 nm | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fluctuation spectrum used for fitting | 2 | Contradicted | Critical | High |
| A-02 | Wavevector reach gives direct access to κ | 3 | Unsupported | Critical | High |
| A-03 | Size of the gain over optics | 1 | Contradicted | Minor | High |
| A-04 | Planar modes equal spherical harmonics | 2 | Contradicted | Major | High |
| A-05 | Surface viscosity negligible | 1 | Contradicted | Minor | High |
| A-06 | Fluctuations are genuine thermal motion | 3 | Unsupported | Critical | High |
| A-07 | Liquid thickness at imaged regions | 1 | Contradicted | Major | High |
| A-08 | Contour follows the assembly-liquid interface | 2 | Unsupported | Major | High |
| A-09 | Species imaged | 1 | Partially Supported | Minor | High |
| A-10 | Identity of the imaged protein objects | 2 | Unsupported | Major | Medium |
| B-01 | PC liposome κ | 2 | Unsupported | Critical | High |
| B-02 | Fitted exponents follow Helfrich | 2 | Unsupported | Major | Medium |
| B-03 | Range of flicker values | 1 | Partially Supported | Minor | High |
| B-04 | Platform validated | 3 | Unsupported | Critical | High |
| B-05 | DOPC κ | 2 | Contradicted | Major | Medium |
| B-06 | Lipid-specific differences resolved | 2 | Unsupported | Major | Medium |
| B-07 | PC interfacial tension | 3 | Partially Supported | Major | High |
| B-08 | Elevated σ accounted for | 3 | Unsupported | Major | High |
| C-01 | Aβ42 more compliant than PC | 2 | Unsupported | Major | Medium |
| C-02 | Aβ42 tension and its origin | 3 | Unsupported | Major | Medium |
| C-03 | Fibril association raises κ and σ | 3 | Unsupported | Critical | High |
| C-04 | Stiffening independent of size | 3 | Contradicted | Critical | Medium |
| C-05 | Secondary-nucleation interpretation | 3 | Unsupported | Minor | Medium |
| D-01 | Aβ42 κ rises with size | 2 | Unsupported | Critical | Medium |
| D-02 | Heterogeneous interior from sublinear scaling | 3 | Unsupported | Major | Medium |
| D-03 | Aβ42 tension power law | 3 | Contradicted | Critical | High |
| D-04 | Surface reorganisation from steep scaling | 3 | Unsupported | Major | High |
| D-05 | Aβ40 and tau directionally consistent | 2 | Partially Supported | Minor | High |
| D-06 | Micelle κ size-independent | 2 | Unsupported | Critical | Medium |
| D-07 | Universal surface-area tension scaling | 3 | Unsupported | Major | High |
| E-01 | All below 10 kBT | 2 | Contradicted | Critical | High |
| E-02 | Micelles lowest κ, highest σ | 2 | Contradicted | Critical | High |
| E-03 | Aβ40 tension above Aβ42 | 2 | Unsupported | Major | High |
| E-04 | Tau highest tension | 2 | Unsupported | Major | Medium |
| E-05 | Fig. 7 error bars from many particles | 1 | Contradicted | Major | High |
| E-06 | Protein κ and σ rise together | 2 | Partially Supported | Major | High |
| F-01 | Extends flicker spectroscopy to 10-200 nm | 3 | Unsupported | Critical | High |
| F-02 | Same rigour as giant vesicles | 3 | Unsupported | Major | High |
| F-03 | No prior direct measurement on oligomers | 2 | Cannot Evaluate | Minor | Low |
| F-04 | Fluctuation methods previously applied | 1 | Supported |  | High |
| F-05 | Data availability | 1 | Contradicted | Minor | High |
| F-06 | LTEM capillary-wave precedent | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. A. Faizi et al., Fluctuation spectroscopy of giant unilamellar vesicles using confocal and phase contrast microscopy, Soft Matter 16, 8996 (2020), doi:10.1039/d0sm00943a | full_text | confirmed |
| C-002 | S. A. Rautu et al., The role of optical projection in the analysis of membrane fluctuations, Soft Matter 13, 3480 (2017), doi:10.1039/c7sm00108h | full_text | confirmed |
| C-003 | H. A. Faizi, R. Granek, P. M. Vlahovska, Curvature fluctuations of fluid vesicles reveal hydrodynamic dissipation within the bilayer, PNAS 121, e2413557121 (2024), doi:10.1073/pnas.2413557121 | full_text | confirmed |
| C-004 | T. A. Williamson et al., Non-invasive measurement of biomolecular condensate interfacial tension and bending rigidity, Cell Rep. Methods 5, 101223 (2025), doi:10.1016/j.crmeth.2025.101223 | full_text | confirmed |
| C-005 | W. Rawicz et al., Effect of chain length and unsaturation on elasticity of lipid bilayers, Biophys. J. 79, 328 (2000), doi:10.1016/S0006-3495(00)76295-3 | abstract | confirmed |
| C-006 | K. Olbrich et al., Water permeability and mechanical strength of polyunsaturated lipid bilayers, Biophys. J. 79, 321 (2000), doi:10.1016/S0006-3495(00)76294-1 | abstract | confirmed |
| C-007 | R. Nagarajan, Molecular packing parameter and surfactant self-assembly: the neglected role of the surfactant tail, Langmuir 18, 31 (2002), doi:10.1021/la010831y | abstract | confirmed |
| C-008 | M. Goedert, R. Jakes, M. G. Spillantini, The synucleinopathies: twenty years on, J. Parkinsons Dis. 7, S51 (2017), doi:10.3233/JPD-179005 | full_text | confirmed |
| C-009 | S. Keskin, N. de Jonge, Reduced radiation damage in transmission electron microscopy of proteins in graphene liquid cells, Nano Lett. 18, 7435 (2018), doi:10.1021/acs.nanolett.8b02490 | abstract | confirmed |
| C-010 | J. Pan, S. Tristram-Nagle, J. F. Nagle, Effect of cholesterol on structural and mechanical properties of membranes depends on lipid chain saturation, Phys. Rev. E 80, 021931 (2009), doi:10.1103/PhysRevE.80.021931 | full_text | confirmed |
| C-011 | Z. Ou et al., Imaging how thermal capillary waves and anisotropic interfacial stiffness shape nanoparticle supracrystals, Nat. Commun. 11, 4555 (2020), doi:10.1038/s41467-020-18363-2 | full_text | confirmed |
| C-012 | W. B. Stine et al., In vitro characterization of conditions for amyloid-beta peptide oligomerization and fibrillogenesis, J. Biol. Chem. 278, 11612 (2003), doi:10.1074/jbc.M210207200 | abstract | confirmed |
| C-013 | J. Pécréaux et al., Refined contour analysis of giant unilamellar vesicles, Eur. Phys. J. E 13, 277 (2004), doi:10.1140/epje/i2004-10001-9 | metadata | unverified |
| C-014 | T. P. J. Knowles, M. Vendruscolo, C. M. Dobson, The amyloid state and its association with protein misfolding diseases, Nat. Rev. Mol. Cell Biol. 15, 384 (2014) | metadata | unverified |
| C-015 | F. M. Ross, Liquid Cell Electron Microscopy (Cambridge University Press, 2016) | none | unverified |
| C-016 | W. Helfrich, Elastic properties of lipid bilayers: theory and possible experiments, Z. Naturforsch. C 28, 693 (1973) | none | unverified |
| C-017 | R. Kayed et al., Common structure of soluble amyloid oligomers implies common mechanism of pathogenesis, Science 300, 486 (2003) | none | unverified |
| C-018 | D. Bhowmik et al., Cell-membrane-mimicking lipid-coated nanoparticles confer Raman enhancement to membrane proteins, ACS Nano 9, 9070 (2015) | none | unverified |
| C-019 | S. I. A. Cohen et al., Proliferation of amyloid-beta42 aggregates occurs through a secondary nucleation mechanism, PNAS 110, 9758 (2013) | none | unverified |
| C-020 | M. Törnquist et al., Secondary nucleation in amyloid formation, Chem. Commun. 54, 8667 (2018) | none | unverified |
| C-021 | J. Adamcik, R. Mezzenga, Amyloid polymorphism in the protein folding and aggregation energy landscape, Angew. Chem. Int. Ed. 57, 8370 (2018) | none | unverified |

## Appendix C: Limits of this review

- Videos, contours and per-particle values were not available; numbers from figures were digitized from the embedded images (about ±0.3 kBT, ±5 mN/m, ±0.5 nm; slopes about ±0.1 to 0.3). Overlapping markers may hide points.
- Pixel size, frame counts and temperature are not stated; estimates that use them state their assumption.
- Pécréaux et al. was not opened. Rawicz, Olbrich, Nagarajan, Keskin and Stine were read only as abstracts. Three papers were read as arXiv versions.
- References to books and Helfrich 1973, Knowles 2014 (which carries an erratum) and most background references were not opened, so statements resting on them are not assessed.
- The composition of soy PC as mainly polyunsaturated, the Rose criterion and the Gaussian transfer function are textbook knowledge, not checked against an opened source.
- No search for competing single-oligomer measurements was made.
