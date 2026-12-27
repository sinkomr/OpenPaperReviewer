# Phase 0: Extraction

## 1. Bibliographic header

- Title (as printed): Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2IrO4
- Authors and affiliations (as printed): A. Singh (NSLS2, Brookhaven National Laboratory, Upton NY, USA; corresponding author), J. Kwon (Department of Physics, POSTECH, Pohang, South Korea), AM Milinda Abeykoon (NSLS2, Brookhaven National Laboratory).
- Preprint server: arXiv, cond-mat.str-el; identifier arXiv:2611.28395; version reviewed v2 (submitted 26 Nov 2026; v1 20 Nov 2026). 11 pages, 4 figures, 2 tables. Publicly available.
- Landing page (https://arxiv.org/abs/2611.28395v2, opened in this run): no correction, expression of concern or retraction notice. Comments field: "11 pages, 4 figures". One ancillary file, Supplemental_Sr2IrO4.pdf (13 pages), which was downloaded and read.

## 2. Abstract (verbatim)

Correlated quantum phenomena arising from spin-orbit-coupled degrees of freedom provide foundational paradigms in emerging quantum technologies and spin-based functionalities. Elucidating the cooperative behaviors of these systems requires a precise probing of their intertwined magnetic and structural configurations. Using complementary resonant X-ray diffraction and high-energy total scattering measurements on single crystals of Sr2IrO4, we observe that spontaneous structural distortions scale quadratically with the magnetic order parameter. Importantly, the lattice distortion inherits the characteristic 2D XY-like critical behavior of the underlying antiferromagnetic order. X-ray photon correlation spectroscopy (XPCS) reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics characterized by compressed-exponential relaxation and signatures of critical slowing down near the magnetic transition. These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism orchestrating such heterogeneous magnetic dynamics.

## 3. Structure

- I Introduction (p1-2): Sr2IrO4 background, claim that dynamics at the critical point are unexplored, and a summary of the approach and results.
- II Methods (p2-3): flux growth; RXD and XPCS at NSLS-II CHX (Ir L3 edge); XPD/total scattering at NSLS-II PDF beamline (75 keV, 15-375 K, ground powder).
- III Background (p3): Landau free energy with magnetoelastic coupling, Eqs. 1-2.
- IV Results. A: RXD of (1 2 0) and (3 2 -4), composite critical scaling Eq. 3, Table I, FWHM and correlation lengths (p3-5). B: powder diffraction, Rietveld lattice parameters, Ir-O1 bond, octahedral rotation, c-axis strain, Table II (p5-6). C: XPCS, the ISF and double stretched exponential, dynamics of (1 2 0) and (3 2 -4) (p6-8).
- V Discussion (p8-9): scales of competing interactions, nu = 0.69, linear response and fluctuation-dissipation framework (Eq. 4), Cipelletti-Bouchaud picture.
- VI Conclusions (p9-10). References [1]-[64].

## 4. Figures, tables and equations

- Fig. 1: structure, level scheme, theoretical phase diagram from [13] with experimental parameter box, room-temperature powder pattern, (1 2 0) rocking curve at 110 K with two components. Supports the sample/structure and the two-component decomposition.
- Fig. 2: (a) integrated (1 2 0) intensity vs T with composite fit (inset (3 2 -4)); (b) rocking FWHM vs T for Pk1 and Pk2 with nu = 0.691 fit and correlation-length insets; (c, d) a and c lattice parameters. Carries the magnetic critical scaling claims.
- Fig. 3: (a) octahedral rotation vs T with power-law fit (inset Ir-O1-Ir angle); (b) Ir-O1 bond length and its derivative; (c) c-axis "strain" and power-law fit (inset: c vs T with high-T linear baseline). Carries the structural scaling claims.
- Fig. 4: XPCS schematic, ROIs, ISF at 100 K (Q1-Q3) for (1 2 0), ISF of (3 2 -4) at 170-220 K, tau_F and gamma vs T. Carries the dynamics claims.
- Table I: beta1, TN, beta2, T3D, T2D-3D for (1 2 0) and (3 2 -4). Table II: beta and TN for octahedral rotation and c strain.
- Eq. 1-2 (Landau equilibrium strain and order parameter); Eq. 3 (two-term critical scaling for the integrated intensity); un-numbered double stretched exponential and g2 definition; Eq. 4 (spin-lattice cross-correlation from linear response).

## 5. Methods summary

- Sample: flux-grown single crystals (IrO2, SrCO3, SrCl2 flux, powder-to-flux molar ratio 1:7). Number of crystals, size, orientation of the surface studied, and characterisation (stoichiometry, oxygen content, mosaic) are not stated in the main text. Powder for total scattering made by grinding crystals (< 20 micrometre), "from the same sample batch".
- RXD: CHX 11-ID, near Ir L3, unfocused ~200 micrometre beam, 100-300 K, closed-cycle cryostat. Energy, polarization analysis, azimuth, footprint, absorption correction and temperature calibration/stability are not stated in the main text (SM Figs. 2-3 give fluorescence and energy scans; the L3 energy is 11.218 keV in SM Fig. 2, 11.229 keV in SM Fig. 3 and ~11.215 keV in Fig. 4b).
- XPCS: ~50 micrometre focused beam, Eiger 1M (75 micrometre pixels) 150 cm downstream, 1 h equilibration at each temperature, 30 min at 1 Hz. Analysis (SM Sec. I): average incoherent background (Savitzky-Golay high-pass of the time-averaged image) subtracted, residual minimum shifted, percentile ROIs (85th-98th), multi-tau in scikit-beam. g2 = beta|F|^2 + g_inf; where no plateau is reached g_inf is set to 1 "for simplicity". |F|^2 fitted with a double stretched exponential (6 parameters) at 100 K (1 2 0) and a single stretched exponential for (3 2 -4) at 200-220 K with baseline fixed.
- XPD: 75 keV, 15-375 K in 5 K steps, PerkinElmer detector, Rietveld refinement (SM Table I gives GOF 61-66 and Rwp 14-15.5% at five temperatures, 4095 points). No uncertainties on refined positions or bond lengths are given. No pair-distribution-function analysis is shown.
- Analysis of order parameter: integrated intensity (background-subtracted, then also referenced to the highest-temperature value) fitted with Eq. 3 (7 parameters: C, A, B, TN, T3D, beta1, beta2) over 100-250 K. Octahedral rotation and c strain fitted with (TN - T)^(2 beta), fit range not stated. FWHM of rocking curve fitted with exponential below 210 K and a power law above.
- Not stated: number of independent crystals or runs, repeat measurements, temperature stability, beam-heating assessment, speckle contrast expected vs measured, exclusion criteria, how the representative ISF curves were chosen.

## 6. Supplementary material

Supplied (arXiv ancillary file Supplemental_Sr2IrO4.pdf): Sec. I (XPCS analysis), Sec. II (Landau derivation), Sec. III (linear-response derivation), Table I (Rietveld results at five temperatures), SM Figs. 1-11. Items referred to in the main text and present: SM Fig. 4 (rocking curves), Fig. 5 (c/a, V, apical bond, distortion ratio), Fig. 6 (200 and 205 K ROIs and g2), Sec. II, Sec. III. Not supplied: SM Fig. S6 at 100 K static specular profiles is cited ("SM Fig. S6") but SM Fig. 6 shows 200/205 K data; the 100 K static decomposition used to define Q1-Q3 appears only as main-text Fig. 4(c). SM Fig. 9 contains a broken cross-reference ("Fig. ??"). The SM contains no individual-temperature tau and gamma tables for the (1 2 0) reflection above 100 K.

## 7. Data and code availability

No data or code availability statement. Acknowledgments state no competing interests.

## 8. Headline claims

1. "spontaneous structural distortions scale quadratically with the magnetic order parameter" (Abstract; Sec. IV.B.2). Tier 2.
2. "the lattice distortion inherits the characteristic 2D XY-like critical behavior of the underlying antiferromagnetic order" (Abstract). Tier 2.
3. The (1 2 0) intensity contains a 2D XY-like critical component, beta ~ 0.25, separable from a 3D component (Sec. IV.A.1, Table I). Tier 2.
4. "XPCS reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics" (Abstract). Tier 2.
5. Dynamics are "characterized by compressed-exponential relaxation" (Abstract). Tier 2.
6. "signatures of critical slowing down near the magnetic transition" (Abstract). Tier 3 (new dynamic critical result).
7. A slow (~10^3 s) channel is associated with 3D correlations and a faster (~10^1 s) channel with 2D XY-like critical correlations (Intro). Tier 3.
8. Compressed ISF "provides further evidence of this coupled, collective pseudospin dynamics" (Intro). Tier 3.
9. "spin-orbit coupling and local structural distortions" as "the possible mechanism orchestrating such heterogeneous magnetic dynamics" (Abstract). Tier 3.
10. "local octahedral distortions are structurally locked to the canting of pseudospins, dynamically imprinting critical magnetic fluctuations onto the lattice framework" (Conclusions). Tier 3.

## 9. Open questions

- Q-1: Is the quadratic relation Delta theta ∝ M^2 tested by plotting the structural quantity against the measured intensity (∝ M^2), or only assumed by fitting (TN - T)^(2 beta)?
- Q-2: What are the refinement uncertainties on the oxygen position, Ir-O1 bond length (changes of ~0.002 Angstrom) and rotation angle, given GOF ~66 in SM Table I and thermal parameters for O1 that fall by a factor of four from 100 K to 200 K?
- Q-3: Why are the absolute octahedral rotation values (8.3-9.2 degrees; Ir-O-Ir 162-164 degrees) smaller than the ~11.8 degrees usually quoted for Sr2IrO4?
- Q-4: Fig. 3(c) is labelled as Delta(dc/dT) in A/K with values 0.9-1.3, while the text calls the plotted quantity Delta c_mag. What is plotted, and how was the exponent 2 beta = 0.516 applied to it?
- Q-5: TN is 244 +/- 0.8 K (Table I), "≈ 240 K" (text), 243.26 +/- 2.26 K (Table II) and 240.38 K (c strain); T3D is 225, 226 and 227 K, and 210 K in the Fig. 3 caption (called T2D-3D in the text). Which values are used where?
- Q-6: Can beta1 = 0.25 +/- 0.06 discriminate 2D XY from 3D XY (0.345) or Heisenberg (0.365), and does the fit survive changes to the fit range, since the fit spans 100-250 K with seven free parameters on about 17 points?
- Q-7: Are Pk1 and Pk2 (0.09 degrees apart) two crystal blocks or domains, not two correlation types? The authors cite an extrinsic-defect explanation for a similar narrow component in [25].
- Q-8: XPCS contrast is 0.2-1.2% (SM Fig. 9), baselines g2(inf) are up to 1.085, and the slow time constants (900-2900 s at 100 K) exceed or equal the 1800 s acquisition. How are drift, temperature instability and normalization excluded as origins of the decays?
- Q-9: Is there a control (a structural Bragg peak, off-resonance or a static scatterer) measured under the same conditions to show that the decays reflect sample dynamics?
- Q-10: Only four temperatures (200-220 K) support "critical slowing down", and the signal is vanishing there. Is a divergence law fitted?
- Q-11: No temperature dependence of the fast (1 2 0) channel is shown. What shows that it is critical or 2D XY-like?
- Q-12: What structural dynamics were measured? XPCS was performed only on magnetic reflections.
- Q-13: Reference [49] (Kukreja et al.) and [63] share volume and page (PRL 121, 177601); is [63] correctly given?
- Q-14: Reference [24] reports isotropic 2D Heisenberg behaviour; is it correctly cited for XY anisotropy?
- Q-15: SM Fig. 11 fits a single stretched exponential with a fixed zero baseline; the main text says a double stretched form and g_inf = 1. Which procedure produced Fig. 4(h-j)?

No text addressed to a reviewer or an AI system was found in the paper or the supplement.

## 10. Summary

Single crystals of the iridate Sr2IrO4 were studied by resonant X-ray diffraction at the Ir L3 edge, by powder total scattering on ground crystals, and by X-ray photon correlation spectroscopy. The temperature dependence of a magnetic Bragg intensity is fitted with two power laws, giving a 2D XY-like and a 3D-like exponent. An octahedral rotation angle and a c-axis strain from Rietveld refinement are fitted with similar exponents, and the authors conclude the structure follows the square of the magnetic order parameter and its 2D XY-like criticality. XPCS shows decaying speckle correlations with two time scales at 100 K and a single slower one near 200-220 K, with compressed-exponential shapes. The authors read these as heterogeneous, collective, spin-lattice coupled dynamics with critical slowing down.
