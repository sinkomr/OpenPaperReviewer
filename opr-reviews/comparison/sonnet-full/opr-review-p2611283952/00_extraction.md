# Phase 0: Extraction

## 1. Bibliographic header

- Title: Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2IrO4
- Authors and affiliations as printed: A. Singh (1, corresponding author), J. Kwon (2), AM Milinda Abeykoon (1). (1) NSLS2, Brookhaven National Laboratory, Upton, NY 11973, USA; (2) Department of Physics, Pohang University of Science and Technology, Pohang, South Korea.
- Venue: arXiv preprint, cond-mat.str-el. Identifier arXiv:2611.28395. Version reviewed: v2 (submitted 20 Nov 2026, last revised 26 Nov 2026). 11 pages, 4 figures, 64 references.
- Publicly available: yes (arXiv). An ancillary file, `Supplemental_Sr2IrO4.pdf` (13 pages), is listed on the arXiv abstract page and was read in this run.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2611.28395v2) was opened; it shows no correction, expression of concern or retraction. No journal version was looked for.

## 2. Abstract (verbatim)

Correlated quantum phenomena arising from spin-orbit-coupled degrees of freedom provide foundational paradigms in emerging quantum technologies and spin-based functionalities. Elucidating the cooperative behaviors of these systems requires a precise probing of their intertwined magnetic and structural configurations. Using complementary resonant X-ray diffraction and high-energy total scattering measurements on single crystals of Sr2IrO4, we observe that spontaneous structural distortions scale quadratically with the magnetic order parameter. Importantly, the lattice distortion inherits the characteristic 2D XY-like critical behavior of the underlying antiferromagnetic order. X-ray photon correlation spectroscopy (XPCS) reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics characterized by compressed-exponential relaxation and signatures of critical slowing down near the magnetic transition. These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism orchestrating such heterogeneous magnetic dynamics.

## 3. Structure

| Section | Location | Content |
|---|---|---|
| I Introduction | p. 1-2 | Sr2IrO4 as spin-orbit Mott insulator, canted AFM, TN about 240 K, T3D about 225 K; aims; summary of findings |
| II Methods | p. 2-3 | Flux growth (IrO2, SrCO3, SrCl2, 1:7); RXD and XPCS at CHX (11-ID, NSLS-II) at Ir L3; powder XPD/total scattering at PDF (28-ID-1) at 75 keV, 15-375 K |
| III Background | p. 3 | Landau free energy with magnetoelastic coupling; Eq. 1 (epsilon = N M^2), Eq. 2 (M = A0 (Tc - T)^beta) |
| IV.A RXD analysis | p. 3-5 | (1 2 0) and (3 2 -4) temperature dependence; composite power-law fit (Eq. 3), Table I; FWHM and correlation lengths |
| IV.B XPD analysis | p. 5-6 | Rietveld lattice parameters; octahedral rotation, Ir-O1 bond length, thermal-expansion-like derivative; critical scaling of rotation and c-axis strain (Table II) |
| IV.C XPCS | p. 6-9 | g2 and ISF; double stretched exponential; (1 2 0) at 100 K by Q region; (3 2 -4) temperature series; compressed exponents; critical slowing down |
| V Discussion | p. 9-10 | Competing interactions; nu about 0.69; linear-response framework (Eq. 4); Cipelletti-Bouchaud picture |
| VI Conclusions | p. 10-11 | Summary |
| Supplement (ancillary) | 13 p. | Sec. I XPCS analysis; Sec. II Landau derivation; Sec. III linear-response derivation; Table I Rietveld results; Figs. 1-11 |

## 4. Figures, tables and equations

- Fig. 1 (p. 2): structure, electronic level scheme, phase diagram from [13], room-temperature powder pattern (f), (1 2 0) rocking curve at 110 K with two components (g). Supports the two-component picture.
- Fig. 2 (p. 3): (a) integrated (1 2 0) intensity with composite fit, inset (3 2 -4); (b) rocking-curve FWHM of Pk1 and Pk2 with exponential and power-law fits (nu = 0.691), insets with correlation lengths; (c) a(T); (d) c(T). Supports the 2D/3D decomposition, the crossover at 210 K and nu.
- Fig. 3 (p. 5): (a) octahedral rotation with power-law fit, inset Ir-O1-Ir angle; (b) Ir-O1 bond length, inset its temperature derivative; (c) c-axis "spontaneous strain" with power-law fit, inset c(T) with linear high-T baseline. Supports the structural scaling claims.
- Fig. 4 (p. 7): XPCS schematic, ROIs, ISFs at 100 K for three Q regions of (1 2 0), (3 2 -4) ISFs 170-220 K, tau_F(T) and gamma(T). Supports all dynamics claims.
- Table I (p. 4): beta1, TN, beta2, T3D, T2D-3D for (1 2 0) and (3 2 -4). Table II (p. 6): beta and TN for octahedral rotation and c-lattice strain.
- Eq. 1-2 (Landau scaling), Eq. 3 (two-component power law), Eq. 4 (linear-response cross-correlation), unnumbered g2 and double-stretched-exponential formulas.

## 5. Methods summary

- Samples: flux-grown single crystals (IrO2 + SrCO3 in SrCl2 flux, powder:flux 1:7); one crystal used for RXD/XPCS (dimensions not given); powder for XPD obtained by grinding as-grown crystals, "same sample batch". No composition, oxygen content, magnetometry or transport characterization stated.
- RXD: CHX, Ir L3 edge, unfocused beam about 200 micron, 100-300 K, closed-cycle cryostat. Integrated intensity from rocking curves "raw normalized data", baseline I = 1.0, then subtracted by the value at the highest temperature. Fit window 100-250 K with TN, T3D free plus constant (Eq. 3; 7 free parameters).
- XPCS: focused beam about 50 micron, Eiger 1M (75 micron pixels), 150 cm, 1 h equilibration at each temperature, 30 min at 1 Hz (1800 frames). ISF from g2 with baseline g_inf = 1 "for simplicity" where no plateau. Double stretched exponential for (1 2 0) at 100 K; single stretched exponential (a = 1) for (3 2 -4). ROI selection by intensity percentiles (85-98); background from Savitzky-Golay high-pass of time-averaged images (Supplement Sec. I).
- XPD/total scattering: PDF beamline 28-ID-1, 75 keV, 15-375 K in 5 K steps, PerkinElmer detector, powder < 20 micron in Kapton, liquid-He cryostat. Rietveld refinement (software not named); only lattice parameters, positions and bond lengths are reported. No PDF analysis is shown. Supplement Table I: Rwp 14-15.5 %, GOF 62-66.
- Statistics: fit uncertainties in Tables I and II, no replicate samples, no goodness-of-fit or residuals shown for the critical fits; no uncertainties on most plotted points.
- Not stated: crystal size and mosaic, resolution function, beam dose or heating, software for Rietveld and for correlation beyond "scikit-beam", fit ranges for Tables I and II (except 100-250 K for Eq. 3), the number of XPCS repeats.

## 6. Supplementary material

Supplied (arXiv ancillary): Supplemental_Sr2IrO4.pdf, 13 pages (Secs. I-III, Table I, Figs. 1-11). Referred to by the main text and found there: derivation of equilibrium M and strain (Sec. II), derivation of Eq. 4 (Sec. III), SM Fig. 4 (rocking curves), SM Fig. 5 (c/a, volume, apical bond), SM Fig. 6 (200 K and 205 K profiles). Not supplied: raw data, fit scripts, the Rietveld input files, the PDF analysis implied by "total scattering", the susceptibility/magnetometry of the sample. The main text cites "SM Fig. 6" for specular static measurements at 100 K, but SM Fig. 6 as supplied shows 200 K and 205 K coherent data; the 100 K static profile is not in the supplement as supplied (SM Fig. 7 shows 100 K speckle images).

## 7. Data and code availability

No data or code availability statement is given in the paper or supplement.

## 8. Headline claims (title, abstract, conclusions)

1. Title: magneto-structural criticality drives heterogeneous collective-pseudospin dynamics (tier 3: a causal mechanism).
2. Spontaneous structural distortions scale quadratically with the AFM order parameter (abstract; Sec. IV.B.2; tier 2).
3. The lattice distortion inherits the 2D XY-like critical behavior of the AFM order (abstract; tier 2).
4. The (1 2 0) intensity decouples into 2D-like (beta1 about 0.25) and 3D-like (beta2 about 0.36) components, TN about 240 K, T3D about 225 K (Sec. IV.A; tier 2).
5. XPCS shows two relaxation channels, slow (about 10^3 s) tied to 3D correlations and fast (about 10^1 s) tied to 2D correlations (Sec. IV.C.1; tier 2).
6. The ISFs are compressed-exponential (gamma > 1, mean about 1.8), indicating collective, non-diffusive dynamics (abstract; tier 2).
7. Signatures of critical slowing down near T3D from the (3 2 -4) tau_F (abstract; tier 2).
8. Spin-orbit coupling and local structural distortions are the possible mechanism of the heterogeneous dynamics (abstract; tier 3).
9. Conclusion: octahedral distortions are locked to pseudospin canting, "dynamically imprinting critical magnetic fluctuations onto the lattice" (Sec. VI; tier 3).
10. Eq. 4 and the coupling parameter g give a "rigorous theoretical foundation" for interpreting the XPCS (Sec. V; tier 2).

## 9. Open questions

- Q-1. Why does the fit of Eq. 3 span 100-250 K (reduced temperature up to about 0.6) when critical exponents are meant to describe the neighbourhood of the transition? How sensitive are beta1, beta2 and the two T's to the window?
- Q-2. Are the two (1 2 0) peaks (separated by about 0.09 deg in rocking angle, Fig. 1g) two correlation lengths of one domain population or two mosaic blocks? Is the intensity of Pk1 and Pk2 fitted separately anywhere?
- Q-3. Table I gives TN = 244 +/- 0.8 K, the text gives 240 K, Table II gives 243.26 and 240.38 K; T3D = 225 +/- 0.03 K in Table I is quoted with an uncertainty far below the temperature step. How were these uncertainties obtained?
- Q-4. The literature quoted in the paper's own references reports beta of about 0.18-0.2 for the AFM order parameter; the paper reports 0.33-0.36 for the "3D" component. Is this difference explained?
- Q-5. Rotation angles in Fig. 3a (8.3-9.2 deg) differ from the 11.8 deg neutron value for the low-temperature structure; are the absolute x-ray values, and the 0.002 Angstrom Ir-O1 changes, within the refinement uncertainty? No error bars are shown. Supplement Table I gives GOF about 65 and a negative Uiso for Sr at 15 K.
- Q-6. Fig. 3c plots "Delta(dc/dT)" in Angstrom/K with values near 1, but the text fits Delta c_mag. What is plotted, and is the linear c(T) baseline from T > 340 K valid down to 200 K?
- Q-7. Supplement Fig. 5a,b describes c/a and volume as smooth across TN; the main text speaks of a "distinct anomalous response" of c in 200-240 K. Which is right?
- Q-8. What controls show the XPCS decorrelation is magnetic and not drift, beam heating or cryostat motion (for example a structural Bragg peak measured under the same conditions, or the q dependence of tau)?
- Q-9. g2 baselines in Supplement Fig. 9 are 1.07-1.085 at 200-210 K while the speckle contrast is 0.009-0.012; how was |F|^2 normalised, and how does the choice g_inf = 1 enter?
- Q-10. Main-text text says the (3 2 -4) gamma is about 1.7-2.1; Supplement Fig. 11b gives 1.067 at 210 K. Which fit enters Fig. 4(j)?
- Q-11. The supplement's section on XPCS is cited as "SM Fig. 6" for 100 K static profiles; is that figure missing?
- Q-12. Reference 63 (El Shawish et al.) carries the journal location of reference 49 (Kukreja et al., PRL 121, 177601); references 13 and 40 are the same work.
- Q-13. "High-energy total scattering" is named in the abstract; where is the PDF analysis?
- No text addressed to a reviewer or to an AI system was found in the paper or supplement.

## 10. Summary (at most 150 words)

The authors study a flux-grown Sr2IrO4 crystal with resonant X-ray diffraction and coherent XPCS at the Ir L3 edge, and powder from ground crystals with high-energy X-ray diffraction. Fitting the (1 2 0) intensity with two power laws gives a "2D XY-like" exponent of about 0.25 above a 3D transition near 225 K. Octahedral rotation and c-axis changes below about 245 K are fitted with exponents of 0.19 and 0.26, taken as quadratic coupling to the order parameter. XPCS at 100 K shows slow and fast decays attributed to 3D and 2D correlations; (3 2 -4) decays at 200-220 K lengthen toward T3D. All decays are compressed exponentials, taken as collective dynamics. The authors suggest spin-orbit coupling and local distortions drive these dynamics.
