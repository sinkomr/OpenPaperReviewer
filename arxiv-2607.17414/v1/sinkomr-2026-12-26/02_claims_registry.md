# Phase 2: Claims registry

## Group A: Simulation method and PSF definition

### A-01
- **Text (verbatim):** "Simulations of the coupling factor can be efficiently performed using the Amperian-loop model, which was first described in [37, 38] and later confirmed in [39]."
- **Location:** §II B, p. 2
- **Type:** citation
- **Tier:** 1, established reciprocity
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [37], [38], [39]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-02
- **Text (verbatim):** "Results obtained from 3D-MLSI simulations closely match those obtained from Ginzburg-Landau calculations, while reducing simulation time significantly [39]."
- **Location:** §II B, p. 3
- **Type:** citation
- **Tier:** 1, a cited method property
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [39]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "To model this film, we use 11 equidistant parallel sheets, which are enough to suppress any spurious results depending on the number of 2D sheets used."
- **Location:** §II B, p. 3
- **Type:** method
- **Tier:** 1, a convergence statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-2

### A-04
- **Text (verbatim):** "Data is normalized to the maximum magnetic flux of 17.4 nΦ0"
- **Location:** Fig. 2 caption, p. 3
- **Type:** quantity
- **Tier:** 1, follows from Eq. 1 and the geometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b); Figs. 3 and 4 show the same scale
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-05
- **Text (verbatim):** "The PSF is therefore a property of the probe and is, for non-invasive probes, independent of its distance to the sample or other external factors."
- **Location:** §II C, p. 3
- **Type:** model
- **Tier:** 1, linear response
- **Headline:** no
- **Evidence offered in the paper:** Eq. 2; Figs. 5, 6
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-06
- **Text (verbatim):** "Integrating over its area results in the effective area Aeff of the SQUID [45]."
- **Location:** §II C, p. 3
- **Type:** model
- **Tier:** 1, follows from Eq. 2
- **Headline:** no
- **Evidence offered in the paper:** footnote [45]
- **Supplementary material:** not needed

### A-07
- **Text (verbatim):** "The iteration is performed over the index j ∈ N using the update rule: F[PSF]j+1 = F[PSF]j − ω F[Φ]∗ F[PSF]j · F [Φ] − F[Bz ]"
- **Location:** §II C, Eq. 4, p. 4
- **Type:** method
- **Tier:** 1, a standard algorithm
- **Headline:** no
- **Evidence offered in the paper:** Eq. 4
- **References cited for it:** [46]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-10

### A-08
- **Text (verbatim):** "this work provides a mathematical description of the SOL PSF, which contains a full description of the probe’s magnetic sensitivity and spatial resolution."
- **Location:** abstract
- **Type:** method
- **Tier:** 2, a new result by established methods
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. 2-4; Figs. 2, 4, 5, 6
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8

### A-09
- **Text (verbatim):** "PSF calculated by iterative Landweber deconvolution from data depicted in (b) and (c) and normalized to its maximum value of 0.59."
- **Location:** Fig. 2 caption, p. 3
- **Type:** quantity
- **Tier:** 2, the central computed object
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(d); Fig. 6 inset
- **Depends on:** A-07
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8

## Group B: Resolution criteria from simulated flux

### B-01
- **Text (verbatim):** "in the near field, where the distance between the probe and the source is comparable to the size of the PSF … such measures begin to fail."
- **Location:** §III, p. 4
- **Type:** interpretation
- **Tier:** 1, general optics reasoning
- **Headline:** no
- **Evidence offered in the paper:** points to Fig. 2(d), Fig. 4(i)-(l)
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "The spatial resolution is seen to improve with reduced probe-sample distance, only saturating at a limit set by the characteristic size of the SOL, dSQ ."
- **Location:** §III, p. 4; Appendix A
- **Type:** interpretation
- **Tier:** 2, a design rule
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-03
- **Text (verbatim):** "decreasing the SQUID hole diameter reduces the width at which the signal saturates, therefore improving spatial resolution."
- **Location:** §III, p. 4
- **Type:** model
- **Tier:** 1, expected trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "The line scans show the signals from the individual dipoles (solid lines) and their sum (dashed line). The standard deviation σ = 43 nm is acquired by fitting a Gaussian to the individual dipole signal."
- **Location:** Fig. 3 and caption, p. 5
- **Type:** quantity
- **Tier:** 1, direct evaluation of simulated curves
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, with M and Δx for four criteria
- **Supplementary material:** not needed

### B-05
- **Text (verbatim):** "The magnetic flux line scans (middle row) illustrate the distance dependence of the flux profile amplitude and FWHM."
- **Location:** §III, p. 4-5; Fig. 4
- **Type:** model
- **Tier:** 1, expected broadening
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a)-(h)
- **Supplementary material:** not needed

## Group C: Properties of the extracted PSF

### C-01
- **Text (verbatim):** "the FWHM of the extracted PSF remains invariant at ≈ 107 nm over the investigated height range from h ∈ (5 nm; 100 nm)"
- **Location:** §III, p. 5
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 6
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### C-02
- **Text (verbatim):** "confirming that it constitutes an intrinsic, geometry-limited resolution metric."
- **Location:** §III, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4, 6
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-03
- **Text (verbatim):** "the PSFs remain identical for all three orientations of the dipole, which demonstrates the independence of the PSF from applied magnetic fields"
- **Location:** §III, p. 5
- **Type:** observation
- **Tier:** 1, linear response
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(g)-(i)
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "(d)-(f) z-component of the magnetic dipole field at h = 50 nm."
- **Location:** Fig. 5 caption and colour bar "B (fT)", p. 7
- **Type:** quantity
- **Tier:** 1, textbook dipole field
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5 colour bar
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-05
- **Text (verbatim):** "The saturation of the FWHM of the PSF for h ≲ 80 nm also indicates that the signals from a single magnetic dipole have enough frequency information to fully describe the width of the PSF."
- **Location:** §III, p. 5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-06
- **Text (verbatim):** "moderately tilting the cantilever has little to no effect on the width of the PSF."
- **Location:** §III, p. 5
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **Supplementary material:** not needed

### C-07
- **Text (verbatim):** "we observe an almost constant deff ≈ 120 nm over a wide range of h down to 10 nm."
- **Location:** §III, p. 5
- **Type:** quantity
- **Tier:** 1, internal consistency check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 right inset; 118 nm from a uniform-field simulation
- **Supplementary material:** not needed

### C-08
- **Text (verbatim):** "varying λL on the order of several tens of nanometers produces no measurable change in the FWHM of the sensor’s signal response."
- **Location:** §III, p. 5; Appendix B
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9
- **Supplementary material:** not needed

### C-09
- **Text (verbatim):** "Because the SQUID lacks rotational symmetry due to the presence of the Josephson junctions, the PSF, and hence its FWHM, is anisotropic."
- **Location:** §III, p. 4
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4, 6
- **Supplementary material:** not needed

### C-10
- **Text (verbatim):** "The SOL is at h = 30 nm with α = 10°, corresponding to the tip of the cantilever hovering 5 nm above the sample."
- **Location:** Fig. 2 caption, p. 3
- **Type:** method
- **Tier:** 1, geometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1(b)
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-11
- **Text (verbatim):** "The junction width is w = 50 nm and the shortest distance between the SQUID hole and the cantilever edge is m = 100 nm."
- **Location:** Fig. 2 caption, p. 3
- **Type:** method
- **Tier:** 1, geometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a)
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group D: Skyrmion experiment and comparison

### D-01
- **Text (verbatim):** "we map the flux contrast ∆Φ(x, y) produced by an isolated magnetic skyrmion at the surface of a bulk Cu2 OSeO3 crystal, as also reported by Weber et al. [30]."
- **Location:** §IV, p. 6; Fig. 7(i)
- **Type:** observation
- **Tier:** 1, known phase and technique
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(i)
- **References cited for it:** [30], [11]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7

### D-02
- **Text (verbatim):** "As simulation parameters, we use a saturation magnetization of 103 kA/m, an exchange stiffness of 0.42 pJ/m, a bulk Dzyaloshinskii-Moriya constant of 0.89 µJ/m2"
- **Location:** §IV, p. 7
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-03
- **Text (verbatim):** "we simulate an effective diameter of deff,sim = 64 nm similar to the measured effective diameter deff,meas ≈ 62 nm [30]."
- **Location:** §IV, p. 7
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(b) geometry; [30]
- **References cited for it:** [30]
- **Supplementary material:** not needed

### D-04
- **Text (verbatim):** "the FWHM of the PSF along the x-direction is 63 nm and along the y-direction 58 nm, thereby verifying previous claims about the spatial resolution of our probes [30]."
- **Location:** §IV, p. 7
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7(f), (g)
- **References cited for it:** [30]
- **Depends on:** A-09
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8

### D-05
- **Text (verbatim):** "the anisotropy in the PSF hints towards better spatial resolution along the y-direction due to the implementation of a third junction by adding a cut from the tip of the cantilever."
- **Location:** §IV, p. 7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(g)
- **Depends on:** D-04
- **Supplementary material:** not needed

### D-06
- **Text (verbatim):** "Nevertheless, the PSF calculated from the single-dipole field is validated by convoluting it with the skyrmion field in Fig. 7(c)"
- **Location:** §IV, p. 7
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(h), (j)
- **Depends on:** A-09
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-07
- **Text (verbatim):** "We attribute this decrease in signal strength to a lack of low-frequency components in the PSF … The extraction of spatial resolution from the PSF is only slightly affected by this effect"
- **Location:** §IV, p. 8
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-11

### D-08
- **Text (verbatim):** "We see that the SQUID signal simulated by the coupling factors matches the measured data of the skyrmion."
- **Location:** §IV, p. 8
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7(e), (i), (j)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-7, P-13

### D-09
- **Text (verbatim):** "The measured FWHM of the skyrmion signal is slightly larger than simulated, probably as a result of the lack of an absolute reference in the measured data."
- **Location:** §IV, p. 8-9
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### D-10
- **Text (verbatim):** "Nevertheless, the FWHM of the PSF can still be verified to be far below 70 nm"
- **Location:** §IV, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(g), (j)
- **Depends on:** D-04, D-08
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-11
- **Text (verbatim):** "We do not directly extract the PSF from the simulated magnetic field of the skyrmion (Fig. 7(c)) and the simulated or measured flux response of the SQUID, because the skyrmion field does not contain high enough spatial frequencies"
- **Location:** §IV, p. 7
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(c) width
- **Supplementary material:** not needed

## Group E: Conclusions and significance

### E-01
- **Text (verbatim):** "We demonstrate excellent agreement with flux responses that are obtained from simulations"
- **Location:** abstract
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7(j)
- **Depends on:** D-08
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-13

### E-02
- **Text (verbatim):** "thereby confirming the calculated PSF and spatial resolution."
- **Location:** abstract
- **Type:** interpretation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** E-01, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-13

### E-03
- **Text (verbatim):** "we introduce the width of the PSF as an appropriate intrinsic measure of spatial resolution in SSM."
- **Location:** conclusion, p. 9
- **Type:** significance
- **Tier:** 2, a novelty statement
- **Headline:** no
- **Evidence offered in the paper:** §III
- **Supplementary material:** not needed

### E-04
- **Text (verbatim):** "Ultimately, we verify that our SOL probes achieve spatial resolutions well below 100 nm"
- **Location:** conclusion, p. 9
- **Type:** quantity
- **Tier:** 1, already reported for these probes
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7
- **References cited for it:** [30]
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "exhibiting a full width at half maximum of the PSF below 70 nm in the x- and below 60 nm in the y directions."
- **Location:** conclusion, p. 9
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7(g)
- **Depends on:** D-04
- **Supplementary material:** not needed

### E-06
- **Text (verbatim):** "Currently, spatial resolution is primarily limited by flux focusing effects, that cause a broadening of the shape of the PSF."
- **Location:** conclusion, p. 9
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2, 8
- **Supplementary material:** not needed

### E-07
- **Text (verbatim):** "We expect the most significant improvement by removing superconducting material, to further narrow down the width of the SQUID loop geometry."
- **Location:** conclusion, p. 9
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

### E-08
- **Text (verbatim):** "we simulate coupling factors to model the PSF of SOL probes with the highest spatial resolution to date [30]."
- **Location:** §I, p. 2
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [30]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1-3: "Superconducting quantum…", "In scanning…", "SQUID-on-lever…" | background, not separate claims |
| Abstract 4: "In order to optimize…" | A-05 (motivation) |
| Abstract 5: "The size and shape…" | E-06, C-08 |
| Abstract 6: "By simulating the coupling…" | A-08 |
| Abstract 7: "We then use measurements…" | D-01 |
| Abstract 8: "We demonstrate excellent…" | E-01, E-02 |
| Conclusion: "In this work, we model…" / "For a given SOL geometry…" | A-08, E-03 |
| Conclusion: "Moreover, the PSF can be used…" | A-05 (a use of Eq. 2, not tested) |
| Conclusion: "By simulating the magnetic coupling…" | D-08, E-01 |
| Conclusion: "Ultimately, we verify…" | E-04, E-05 |
| Conclusion: "While these results…" | E-04 |
| Conclusion: "Currently, spatial resolution…" | E-06 |
| Conclusion: "However, the mathematical framework…", "Beyond simply…" | E-07 (outlook) |
| Conclusion: "We expect the most…", "However, this will…", "Accordingly…" | E-07 |

## Reading list

[30], [39], [11] (high priority). Also read for the review's own benchmarks: Clem and Brandt 2005; Kirtley et al. 2016 ([40]).
