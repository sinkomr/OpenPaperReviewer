# Phase 5: Methods deep-dive

Paper: arXiv:2611.28395v2. Checklist items are cited as P-n (Phase 1). Sources are cited by the ids of the citations table (C-001 to C-016); sources that were not opened are said to be so.

## Topic 1: Critical-scaling fits of the RXD intensities, with background subtraction

**What the paper does.** The integrated (1 2 0) and (3 2 -4) intensities are background-subtracted by removing the value at the highest measured temperature (243 K for (1 2 0), 227 K for (3 2 -4); SM Sec. I, Fig. 4). Eq. 3, I = C + A(TN - T)^(2 beta1) + B(T3D - T)^(2 beta2), is then fitted (Fig. 2a, Table I), with seven free parameters for about 21 points. Table I gives beta1 = 0.25 +/- 0.06, TN = 244 +/- 0.8 K, beta2 = 0.36 +/- 0.08, T3D = 225 +/- 0.03 K, and from the (3 2 -4) reflection beta2 = 0.334 +/- 0.007, T3D = 227 +/- 0.03 K. The Fig. 2(b) width exponent (nu = 0.691) comes from 7 points with no uncertainty or range.

**What standard practice requires.** A class-identifying exponent needs the transition temperature free (or fixed by an independent measurement), the fit window stated and varied, and a covariance-based interval, because the exponent and the transition temperature are strongly correlated. Established exponents to compare with are 0.3485 for 3D XY [C-009], 0.23 for 2D XY and a window of 0.125-0.23 for 2D XY with fourfold anisotropy [C-008], and 0.195(4) with TN = 226.8 K measured on the order parameter in another crystal [C-001]. Distinguishing 0.25 from 0.349 needs a combined uncertainty below about 0.04.

**Assessment.** Gap. The background is set at points that coincide with the fitted transition temperatures (244 K against 243 K; 227 K against 227 K), the stated uncertainties of 0.03 K are far smaller than the 2-5 K temperature steps, the 225 K and 227 K values differ by about 50 sigma by those errors, and the (3 2 -4) inset scatters by about 0.13 about the curve at 150 K against error bars of about 0.02. The exponents are therefore not independent of the processing choice, and the class assignments cannot rest on them. The raw rocking curves are shown in SM Fig. 4, which is sound practice and which allowed B-01 to be judged Supported.

**Claims affected.** B-04, B-05, B-06, B-07, B-08, B-09, B-10, B-12, B-13, D-05.

**What would close it.** Refits with the background offset and both transition temperatures free, a stated and varied fit window, uncertainties from the covariance matrix, and the same for the width exponent with the number of points and Tc stated.

## Topic 2: Rietveld-derived structural quantities

**What the paper does.** Rietveld refinement in I41/acd of 75 keV powder data (15-375 K) gives a, c, the oxygen positions, and from them the Ir-O1-Ir angle, the Ir-O1 distance and an octahedral rotation angle (Figs. 2c,d, 3a,b; SM Table I). The rotation is derived from the Ir-O1 distance and a through theta = arccos((a/2 sqrt 2)/d). SM Table I gives GOF of about 62-66 and Rwp of 14-15%, one negative Uiso, identical O1 and O2 Uiso at four temperatures, a typo ("0.0.547509") and a non-monotonic O1 x between 300 and 375 K. No error bars appear on the refined positions, the derived angle or the derived bond lengths. The abstract calls the data "total scattering", but no PDF analysis is shown.

**What standard practice requires.** Oxygen positions from X-ray powder data are weakly determined, so derived angles are normally given with esd and compared with neutron values. A neutron refinement of the same compound gives a rotation of 11.8(1) deg at 4 K and an in-plane Ir-O distance of 1.981 A [C-007]. A total-scattering study of Sr2IrO4 reports that average-structure fits miss local distortions and that PDF fits are needed to see them [C-012].

**Assessment.** Gap. The paper's rotation of about 8.3 deg at 255 K (9.4 deg at 1.9645 A) is 2.5-3.5 deg below the neutron value, its Ir-O1 distance of 1.9645 A is 0.017 A below 1.981 A, and the total rotation change of about 0.9 deg is more than twice the 0.36 deg between room temperature and 10 K quoted from earlier work [C-010]. None of this is commented on. The Rietveld quantities are trends, not quantities with known size, and the scale is uncertain. The refinements do show smooth lattice parameters (sound) and a trend in the in-plane angle consistent with growing rotation.

**Claims affected.** A-01, C-02, C-03, C-04, C-05, C-06, D-01, D-04, D-05, G-01.

**What would close it.** Esd on all refined and derived quantities, a comparison with the neutron values, and the PDF fits that the abstract implies.

## Topic 3: The magnetoelastic strain baseline and the derivative quantities

**What the paper does.** The c-axis "magnetic" strain is obtained by subtracting a linear baseline fitted to 340-375 K and extrapolated (Fig. 3c inset), citing [37]. Fig. 3(c) plots a derivative quantity (dc/dT minus the high-T slope) with a baseline of 1.0 and values to 1.33 on an axis labelled in A/K, and fits it to (TN - T)^(2 beta) with beta = 0.258 +/- 0.11. The thermal-expansion coefficient of Ir-O1 in the Fig. 3(b) inset oscillates by about 2e-5 per K, with minima at 210 K and at 240 K.

**What standard practice requires.** A magnetostrictive length change needs a non-magnetic baseline justified over a window where the lattice is non-magnetic, with a small extrapolation (P-26; an unverified judgement, no benchmark source was verified). The cited method source [C-011] rescales the unit-cell volume onto c/a at high temperature, not a straight line.

**Assessment.** Gap. The baseline window starts 100 K above TN and a straight line is extrapolated by about 100 K, across a range where the data leave the line below 340 K; the plotted quantity is not the one in the fit equation (D-03); scatter above TN (0.83-1.06) is as large as the signal. The numerical derivative amplifies refinement noise. The smoothness of V and c/a across TN (SM Fig. 5) is stated in the paper's own supplement.

**Claims affected.** C-02, C-05, C-06, D-03, D-04.

**What would close it.** Length-change data against an independent baseline (a non-magnetic analogue or a Grueneisen-type fit), with the fit window varied and uncertainty bands on derivatives.

## Topic 4: Consistency between techniques, and between exponents

**What the paper does.** The structural rotation exponent (beta = 0.186 +/- 0.022, TN = 243 K; Table II), the c-axis exponent (0.258 +/- 0.11, TN = 240.4 K), the persisting magnetic component (0.25 +/- 0.06, TN = 244 K) and the 3D reflection (0.334 +/- 0.007, T3D = 227 K) are compared by their values. The abstract says the distortion "scales quadratically with the magnetic order parameter". The fit exponents for intensity, 2 beta1 = 0.50 +/- 0.12 and 2 x 0.334 = 0.668 +/- 0.014, are 1 and 6.4 sigma from the angle exponent 0.372 +/- 0.044. The same transition temperature appears as 240, 243, 243.26, 244 or 240.38 K, and T3D as 225, 226 or 227 K, and "T3D" labels the 210 K dip in the Fig. 3 caption.

**What standard practice requires.** A coupling law is tested by plotting one quantity against the other on a common temperature grid and fitting the slope. Tightly agreeing transition temperatures for different observables would be expected if they track one order parameter.

**Assessment.** Gap. No quantity is plotted against another; the agreement of exponents is partial, and the transition temperatures scatter by more than their stated errors. This is where the headline D-04 and D-05 claims lose weight.

**Claims affected.** B-05, B-07, D-04, D-05, G-01.

**What would close it.** Rotation angle and magnetic intensity plotted against each other from one temperature grid, with the slope and its uncertainty.

## Topic 5: XPCS normalisation, contrast and stability

**What the paper does.** g2 = beta |F|^2 + g_inf is fitted to speckle series (about 1800 s windows) from the (1 2 0) at 100 K and the (3 2 -4) at 170-220 K. For curves with no plateau, g_inf is "taken to be unity" (Sec. IV.C). SM Fig. 9 prints g2(inf) of 1.0847, 1.0728, 1.0039 and 1.0021 at 200, 210, 215 and 220 K, and speckle contrast beta of only 0.003-0.012; its caption says these plateaus were used to calculate the (3 2 -4) ISFs, which SM Fig. 11 then fits with a baseline of 0 (already subtracted). The (1 2 0) curves at 100 K (SM Fig. 7) end at about 1.001-1.003 at the longest lags and have no plateau, so the unit baseline applies to them. Curves at 170-190 K stay flat through the window.

**What standard practice requires.** XPCS studies of magnetic order show stability of the instrument and sample over the acquisition (a speckle pattern that stays static over 5 h in the Cr spin-density-wave work [C-004]), keep the baseline as a fit parameter, and test a compressed exponent against drift by the q-dependence of tau [C-005, C-006]. Madsen et al. and Shpyrko 2014 would give the general XPCS practice but were not opened in this run (P-28, P-29).

**Assessment.** Gap with a sound element. The flat 170-190 K curves (E-09) are a useful partial stability control. But the unit baseline assumed for the 100 K curves, on a total decay of only 0.003-0.01 and against plateaus in the same experiment that lie up to 8.5% above 1, sets the amplitude of the slow component, and its decay time (1000-3000 s) lies beyond the 1800 s window; the 200-220 K curves use measured plateaus and do not share this problem. No repeat runs and no q-dependence test are reported.

**Claims affected.** E-01, E-02, E-05, E-06, E-07, E-10, E-11.

**What would close it.** Fits with the baseline free, repeated runs, a drift control, and tau against q.

## Topic 6: Mapping of detector regions to 2D and 3D correlations

**What the paper does.** A one-dimensional line cut at 100 K is decomposed into two pseudo-Voigt peaks, assigned to the 3D and 2D components, and the detector is divided into Q1 (3D), Q2 (mixed) and Q3 (2D) (Fig. 4c,d; SM Fig. 6). The paper adds that the assignment "remains highly suggestive rather than definitive".

**What standard practice requires.** A stated pixel-to-Q mapping, the fraction of each component per region, and a test of the sensitivity to the region boundaries.

**Assessment.** Gap. The mapping is not quantified. The 0.09 deg omega separation of the two components is much larger than a pixel (about 0.003 deg), which supports distinct regions, but the overlap per region and the dependence on boundaries are not shown, and the two-peak assignment itself (B-03) is untested against grains.

**Claims affected.** B-03, E-03, E-04.

**What would close it.** The component fractions per region and the sensitivity of the weights and times to shifts of the region boundaries.

## Topic 7: Link between the theory and the measurement

**What the paper does.** Sec. III and SM Sec. II give a Landau minimisation (mean-field, beta = 1/2, strain proportional to M^2). Sec. V and SM Sec. III give a linear-response cross-correlation chi_Su = g chi_SS chi_uu. Sec. V then says g = 0 restricts the decay to gamma = 1 and that the formalism is "a rigorous theoretical foundation" for the XPCS results.

**What standard practice requires.** A theory that is offered to interpret a measurement should predict the measured quantity. Compressed XPCS decays have been derived for stress relaxation in an elastic gel, and the exponent 3/2 holds in one regime, with 5/4 in another [C-006].

**Assessment.** Gap. The Landau result is mean-field and does not predict the fluctuation exponents fitted (0.19-0.33). The linear-response result gives a spin-distortion cross-spectrum, not the spin-spin XPCS decay, and gives no decay shape. Both parts are correct as derived (F-01, A-04), but the link to the data is not made (F-02, F-03).

**Claims affected.** A-04, F-01, F-02, F-03, F-04, G-02.

**What would close it.** A derivation of the spin-spin decay function for the coupled model, with a fit of the coupling to the data.

## Topic 8: Sample characterisation, replication and availability

**What the paper does.** Flux-grown single crystals are used for RXD and XPCS (the number of crystals measured is not stated), and a powder ground from the same batch is used for the powder diffraction (Methods). No magnetisation, stoichiometry or oxygen-content characterisation of the crystal is given, no second crystal identified, and no repeat of any run. No data, code or fit-file statement exists, and SM carries no raw data. SM Fig. 9 has a broken cross-reference ("Fig. ??").

**What standard practice requires.** A statement of where the data are, a characterisation of the sample (TN from magnetisation is standard for this compound, where TN varies between about 225 and 240 K between crystals, so the reported 244 K needs a check), and replication for the claims that rest on a single run. A comparable crystal in the cited critical-scattering work has TN = 226.8 K [C-001].

**Assessment.** Gap. Without a magnetisation TN and a second crystal, the unusually high TN of 244 K, the narrow component and the XPCS slow dynamics cannot be tested against sample dependence, which the cited work shows to matter [C-001].

**Claims affected.** A-02, B-03, B-04, B-05, E-04, G-02.

**What would close it.** A data and code statement, magnetisation of the crystal, and the key measurements on a second crystal.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability and location | departs | Topic 8 |
| P-2 | Analysis described well enough to repeat | departs | claims B-04, E-01; Topics 1, 5 |
| P-3 | Uncertainty with stated origin on headline quantities | departs | claims B-04, B-12, C-05; Topics 1, 2 |
| P-4 | Uncertainties carried into derived quantities | departs | claims C-05, D-01; Topic 2 |
| P-5 | Calibration described | not enough detail to tell | Topic 2 |
| P-6 | Control where the effect should be absent | departs | claims E-03, G-01, G-05; Topic 4 |
| P-7 | Ordinary alternatives tested by measurement | departs | claims B-03, B-07, E-04, G-02; Topics 1, 6 |
| P-8 | Each processing step described | complies | claims B-04, E-01; Topic 1 |
| P-9 | Raw data shown beside processed data | complies | claims B-01, E-09; Topic 1 (raw curves in SM, no data files) |
| P-10 | Features survive processing changes | departs | claims B-04, B-05, D-03, E-01; Topics 1, 3, 5 |
| P-11 | Tier-3 claims exclude ordinary explanations | departs | claims E-11, G-01, G-05 |
| P-12 | More than one independent measurement per headline claim | departs | claims B-03, D-04, E-04, G-01 |
| P-13 | Conclusions match body results, not stronger | departs | claims A-01, G-01, G-05 |
| P-14 | Values beyond established limits commented on | departs | claims B-06, D-01; Topic 2 |
| P-15 | Same value wherever it appears | departs | claims B-04, B-02, C-06; Topic 4 |
| P-16 | Derived numbers recomputable | complies | claims F-05, B-12; Topic 4 (nu is the exception) |
| P-17 | Figures show what the text says | departs | claim D-03; Topic 3 |
| P-18 | Separate panels show different data | complies | claims B-11, B-14 (checked by eye only, no pixel comparison) |
| P-19 | Number of independent samples stated | departs | claim A-02; Topic 8 |
| P-20 | Effect sizes with uncertainties, not thresholds | departs | claims B-05, B-09; Topic 1 |
| P-21 | Analysis choices disclosed | departs | claims E-02, E-03; Topics 1, 6 |
| P-22 | Scatter matches stated measurement | departs | claims C-02, C-05, D-03; Topics 1, 3 |
| P-23 | Critical scaling: independent Tc, fit window | departs | claims B-04, B-05, B-08; Topic 1 |
| P-24 | Accepted theoretical exponents used | departs | claims B-06, B-12; Topic 1 |
| P-25 | Rietveld esd, goodness of fit and neutron agreement | departs | claims C-03, D-01; Topic 2 |
| P-26 | Magnetoelastic baseline justified | departs | claim D-03; Topic 3 (unverified judgement) |
| P-27 | XPCS stability shown | departs | claims E-05, E-09; Topic 5 |
| P-28 | XPCS normalisation and baseline | departs | claim E-01; Topic 5 |
| P-29 | XPCS lag window and statistics | departs | claims E-02, E-04; Topic 5 |
| P-30 | Compressed exponent tested against drift | departs | claims E-07, E-08; Topic 5 |
| P-31 | Critical slowing down with divergence fit | departs | claim E-11 |
| P-32 | Theory predicts the measured quantity | departs | claims F-02, F-03, A-04; Topic 7 |

## Effect on verdicts

No verdict changed.
