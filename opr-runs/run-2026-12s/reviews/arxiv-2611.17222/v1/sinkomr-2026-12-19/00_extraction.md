# Phase 0: Extraction

Scope check: the paper reports new measurements of its own (time-resolved polarization rotation in 6H-SiC, Fig. 3; stray-field magnetometry with a GaP detector, Fig. 4; calibration by finite-element simulation, Fig. 5). It is in scope. Pages are those of the PDF (main text 1-13, supplementary material 14-32).

## 1. Bibliographic header

- Title: Circular phonons generate negligible magnetization in insulators
- Authors as printed: C-C. Wu, M. Buzzi, A. Iudica, R. Romero III, G. De Vecchi, R. Merlin, A. Cavalleri
- Preprint server: arXiv, cond-mat; identifier arXiv:2611.17222; version reviewed: v1 (submitted 12 Nov 2026, 3,417 KB). No journal reference or DOI listed on the arXiv page.
- Publicly available: yes. PDF read from https://arxiv.org/pdf/2611.17222v1; listing read from https://arxiv.org/abs/2611.17222v1 on 2026-12-19.
- Notices: the arXiv listing shows no correction, withdrawal or retraction notice, no comments field content and no ancillary files.

## 2. Abstract (verbatim)

The listing abstract is word for word the same as the abstract in the paper.

> The optical excitation of circular phonons has opened up non-equilibrium phenomena with no equilibrium counterparts, ranging from the generation of synthetic magnetic fields to the control of topological order or the manipulation of ferroaxial states. In this area, significant controversy has arisen on whether sizeable "true" magnetizations accompany circular phonons. Several confounding factors cloud the interpretation of the experiments, which are based on probing polarization rotation in the driven material. These range from the interpretation of the Faraday effect in non-equilibrium conditions to spurious nonlinear optical contributions in pump probe experiments. Here we resolve these ambiguities by measuring both polarization rotation inside the driven material and the stray magnetic field generated outside it with a proximate Faraday detector. For a 5 MV/cm mid-infrared drive, we observe a colossal polarization rotation inside a driven SiC crystal, similar to what was reported in previous work. Depending on the assumptions made, this could correspond to magnetizations as high as mu0 M = 0.3 T or as low as 4 microT. However, when measuring the magnetic stray field outside the driven sample we unambiguously determine that the magnetization in SiC is negligibly small (mu0 M < 0.001 T).

(The paper prints mu0 M and microT as symbols; they are spelled out here only because the text extraction garbles the symbols.)

## 3. Figures, tables and equations

Fig. 1 (p. 3): schematics. (a) circular phonons give current loops and a magnetic moment; the in-material rotation is "proportional through a coefficient alpha to the induced magnetization ... and a second one due to a four-wave mixing process". (b) stray-field detection, "geometry-determined calibration factor beta".

Fig. 2 (p. 4): (a) 6H-SiC unit cell; (b) the two degenerate E1 modes driven pi/2 out of phase; (c) FTIR reflectivity of 6H-SiC (E perpendicular to c) with Lorentz fit and the pump spectrum. Text values: Reststrahlen band "from Omega_TO = 23.9 THz to Omega_LO = 29.8 THz", about 6 THz wide; pump 25.8 THz, ~500 fs. Read from Fig. 2c (panel enlarged on p. 4 at 100 dpi only; values are approximate): reflectivity on the plateau 0.95-1.0 between about 25 and 29 THz; pump spectrum spans about 25-27 THz (reading uncertainty about 0.5 THz). The pump therefore sits where the reflectivity is close to 1.

Fig. 3 (p. 6): (a) schematic, 35 um-thick 6H-SiC, pump and probe from opposite sides; (b) polarization rotation, half-difference between opposite pump helicities, probe-polarization averaged, double pass. Read from the panel cropped at 300 dpi: peak 3.0 +/- 0.1 urad (points at 0.0 ps: 2.98; at -0.2 ps: 2.90); fitted curve peak 3.3 urad; FWHM of the data about 0.8 +/- 0.1 ps (points sampled every 0.2 ps; text says ~700 fs); points scatter about +/-0.1 urad on the baseline. Caption: "fluence of 10 mJ/cm2, above the saturation fluence threshold"; the curve is described in the text as "an exponential rise and decay fit" but is drawn as a nearly symmetric peak. Text values: Beq ≈ 0.3 T (via the equilibrium Verdet constant, S2); mu0 M ≈ |chi_SiC| Beq ≈ 4 microT with chi_SiC = -1.3e-5.

Fig. 4 (p. 7): (a) schematic; 35 um SiC pumped from the side opposite the detector, 60 um GaP above the unpumped surface. (b) GaP polarization rotation, half-difference between helicities, pump cross-correlation above, fluence ~40 mJ/cm2. Read from the panel cropped at 300 dpi: 16 points between -2.3 and +3.7 ps; individual error bars about +/-0.4 microT (about +/-5 nrad); scatter of the points about 0.3 microT rms (reading uncertainty about 0.1 microT); the largest point is +0.55 microT near +0.9 ps; grey band +/-0.8 microT (caption: "+/- 800 nT uncertainty band"); left axis microT and right axis nrad are aligned so that 1 microT corresponds to about 10 nrad (axis reading uncertainty about 10 %). Text: "uncertainty of better than 1 microT, corresponding to a Faraday rotation of 10 nrad".

Fig. 5 (p. 10): (a) geometry and calculated B_z map (colour scale about +/-3 microT) at the peak of the response; (b) calibration, peak mu0 M against peak stray field: first point (peak H ≈ 0.8 microT, M = 1 mT), last (≈ 250 microT, M ≈ 300 mT); read from the enlarged panel with an uncertainty of about 15 % in H; (c) calibrated data with grey band "±1 mT" and blue dashed expected signal for 300 mT (peak at 0 ps, falling over about 2 ps). Text: "upper bound ... mu0 M < 1 mT"; "expected response for mu0 M_peak = 300 mT".

Eq. S1.1-S1.7 (p. 15-16): four-wave-mixing change of the dielectric tensor for circular pump, Delta-epsilon off-diagonal term proportional to chi(3)_xyxy - chi(3)_xyyx (breakdown of Kleinman symmetry); magnetization-induced Faraday term; S1.8-S1.12 linear pump. S2.1 theta = V B L. S3.1 Delta-theta = (A-B)/(2(A+B)) (garbled in extraction). S7.1 theta = V integral of B(z) dz. S9 saturation law |Delta-theta| = Delta-theta_max F/(F + F_sat), called "Eq. XX" in the text, F_sat = 6.17 mJ/cm2.

Fig. S1.1 (p. 17): calculated polarimetry; circular birefringence independent of incoming probe polarization, linear birefringence has a sin 4 theta dependence.

Fig. S2.1 (p. 18): SQUID magnetization, chi_SiC = -1.3e-5 (room temperature, field along c). Fig. S2.2 (p. 19): Faraday rotation of a 240 um 6H-SiC sample, 800 nm; read: 48 +/- 2 urad at 11 mT; this gives V = 48e-6/(0.011 x 240e-6) = 18 rad/T/m, in agreement with the stated 19 rad/T/m.

Fig. S3.1 (p. 20): setup. Fig. S3.2 (p. 22): drift of overlap parameters over ~60 h. Text values: 1 kHz and 2 kHz amplifiers; probe from the 2 kHz one; 11.6 um pump after DFG; pump spot 80 um (1/e2 diameter), probe 40 um; ~110 h in total for Fig. 4 (~9 h per point), ~5 nrad per point.

Fig. S4.1-S4.3 (p. 23-25): phase retarder; "ellipticity of 0.95" for CP1 and CP2 (polar plot of transmission against analyzer angle).

Fig. S5.1 (p. 25): probe-angle-averaged traces for each helicity and the half-difference. Read from the 300 dpi crop (reading uncertainty about 0.5 urad): sigma-minus pump: -3.6 urad at -0.4 ps, -3.0 at -0.2, +5.3 at 0.0, +6.5 at +0.2; sigma-plus pump: -9.5 at -0.4, -12.3 at -0.2, -0.5 at 0.0, +2.4 at +0.2; half-difference peak about +4.7 urad at -0.2 ps. Half-sum (helicity-even part) therefore reaches about -7.7 urad at -0.2 ps and about +4.5 urad at +0.2 ps. Fluence not stated.

Fig. S6.1 (p. 26): micrographs of the GaP wedge lying on the SiC; the gap increases toward the thick end of the wedge.

Fig. S7.1 (p. 27): GaP calibration with a Helmholtz coil, read: 115 +/- 3 urad at 11 mT, i.e. 10.5 urad per mT, equal to 10.5 nrad per microT; stated Verdet constant ~120 rad/T/m. Fig. S7.2 (p. 28): reproduced from Ref. 6, a 0.2 mT field step from a quenched YBCO disc measured with GaP.

Fig. S8.1 (p. 29): geometry and time snapshots of the simulated B_z. Fig. S8.2 (p. 30): assumed M(t) peaking at 2 mT, FWHM about 0.7 ps; calculated detector field peaks at ~0.8 microT, about 0.5 ps after the peak of M, followed by a negative lobe of about -0.2 microT near +1.2 ps. Fig. S8.3 (p. 31): calibration curves for d = 250, 500 and 750 nm; read: peak H for M = 1 mT is 0.37, 0.75 and 1.15 microT (reading uncertainty about 15 %).

Fig. S9.1 (p. 31): peak |Delta-theta| against fluence, 11 points, 2-89 mJ/cm2. Read from the 300 dpi crop (uncertainty about 0.1 urad and 1 mJ/cm2): (2.2, 0.21), (4.4, 0.60), (8.9, 1.33), (17.6, 2.60), (26.3, 2.85), (35, 3.0), (43.8, 3.45), (52.5, 3.35), (70, 3.5), (78.7, 4.35), (87.4, 4.05). The plotted grey curve passes through about 0.9 urad at 5 mJ/cm2 and 2.2 at 18 mJ/cm2 (corrected in Phase 7: the 2.6 urad at 17.6 mJ/cm2 is a data point, not the curve).

## 4. Methods (as stated)

Sample and device (S2, S6, p. 18, 26):
- Undoped 6H-SiC single crystals from a commercial supplier, 5x5x0.25 mm3, ab-oriented (Laue); a c-cut crystal hand-polished to 35 um for the magnetometer and for Fig. 3 (caption: "35 um-thick"). Thicknesses of ~15 um and ~35 um were tried for the stack.
- GaP (100) detector, wedged: "50 um thick on the thin edge, with a 1.5 degrees wedge angle"; the thick side lifted by a "~70 um thick spacer"; main text says "~60 um thick" and a gap of 5 um (p. 8, S8).
- Samples shown: Fig. 3 one 35 um 6H-SiC crystal; Fig. 4 and 5 one 35 um 6H-SiC / GaP stack. The 15 um stack and the 240 um sample (S2.2) are named; the data for the 15 um stack are not shown. Number of independent samples or stacks behind each figure: one each, as far as stated.

Drive and probe (S3, S4): 25.8 THz (11.6 um), ~500 fs, circular via a home-built interferometric retarder, "better than 95% polarization purity" (main text) and "ellipticity of 0.95" (S4); pump 80 um (1/e2 diameter), normal incidence; probe 800 nm, 40 um (1/e2 diameter), ~7 deg incidence in SiC; balanced detection; pump on/off on neighbouring pulses at 2 kHz; room temperature.

In-sample measurement (p. 5, S5): probe reflected from the second surface (double pass); probe polarization angle varied 0 to 355 deg in 5 deg steps and averaged; half-difference between the two helicities.

Magnetometer (p. 7-8, S6-S8): double pass in GaP; half-difference between helicities; detector sensitivity calibrated with a Helmholtz pair (calibrated with a gaussmeter), Verdet constant ~120 rad/T/m; simulation by COMSOL in cylindrical coordinates; disk of the pump-beam diameter (main text: "spatially homogeneous"; S8: "Gaussian") and thickness equal to the penetration depth (d = 0.5 um in the main text; 0.25 and 0.75 um as variants); M(t) follows the in-sample rotation dynamics; probed volume averaged over the GaP thickness and a 40 um width.

Statistics and processing: points are averages of long acquisitions (~9 h per point); error bars are not defined in the captions (shot-noise estimate in S3.2); no fitting of the Fig. 4 data; the bound is read from a +/-0.8 microT band.

Fluences: Fig. 3 10 mJ/cm2; Fig. 4 ~40 mJ/cm2; Fig. S9 2-89 mJ/cm2; Fig. S5.1 not stated. Peak electric field: only the abstract gives one ("5 MV/cm").

Left unstated that a reader would need:
- the pump field "5 MV/cm" (vacuum or inside the crystal, peak or rms) and how it follows from the fluences;
- the GaP-to-SiC distance and GaP thickness at the position of the probe (the simulation assumes 5 um and 60 um; S6.1 describes a wedge);
- the pump spot position relative to the probe on the GaP, and the number of pump and probe positions tried;
- the definition of the error bars in Figs. 3, 4, S5.1, S9.1 and of the confidence level of the "+/-800 nT" band;
- the fluence and time sampling of Fig. S5.1 and the reason it differs from Fig. 3b;
- the data of the linear-pump control (S6.2) and of the 15 um stack;
- which magnetization profile (uniform or Gaussian) Fig. 5b uses;
- the number of the "Eq. XX" in S9; S7 refers to "Supplementary Section S2" for GaP preparation, which is about SiC.

## 5. Supplementary material

Supplied: the 19-page supplementary material appended to the PDF (S1-S9, pp. 14-32), 8 references of its own. No separate ancillary files on arXiv.

Items the main text refers to that are not supplied: none missing. The source data mentioned in "Data Availability" ("Source data are provided with this paper") are not part of the PDF or the arXiv listing.

## 6. Data and code availability

"Source data are provided with this paper. All other data that support the plots within this paper and other findings of this study are available from the corresponding authors." No code statement; the COMSOL model is described but not provided.

## 7. Headline claims

1. Title: "Circular phonons generate negligible magnetization in insulators" (p. 1), tier 3: generalizes from one material.
2. Abstract: "we unambiguously determine that the magnetization in SiC is negligibly small" (p. 1), tier 2.
3. Abstract and p. 9: upper bound "mu0 M < 0.001 T" / "< 1 mT" (p. 1, 9), tier 2.
4. p. 9: "the observation of a large helicity-dependent polarization rotation in an insulator does not imply a comparably large magnetization, validating the original theoretical estimates" (p. 9), tier 2.
5. p. 9: the bound is "more than two orders of magnitude smaller" than the field-equivalent inference (p. 9), tier 1.
6. p. 9: "ultrafast stray-field magnetometry provides an experimental basis to extract macroscopic magnetization in driven and non-equilibrium quantum solids, bypassing many of the controversial interpretations ..." (p. 9), tier 2.
7. Abstract: "we observe a colossal polarization rotation inside a driven SiC crystal, similar to what was reported in previous work" (p. 1), tier 2 (a supporting claim that the abstract's logic needs; see Phase 2).

## 8. Open questions

- Q-1. Is the peak magnetization bound "< 1 mT" (Fig. 5c) consistent with the calibration of Fig. S8.2, where 2 mT gives 0.8 microT (so 0.8 microT corresponds to about 2 mT), as against Fig. 5b and S8.3, where 1 mT gives about 0.75 microT? (p. 10, 30, 31)
- Q-2. Is the magnetization profile used for the calibration uniform (main text p. 8) or Gaussian (S8, p. 29), and does the choice change the bound?
- Q-3. What is the GaP-to-SiC gap at the position where the probe sits, given a 1.5-degree wedge lifted by ~70 um at the thick side (S6.1, p. 26), and how was it measured?
- Q-4. Is there a positive control with this exact stack, i.e. a known transient field of microT size applied through the SiC or at the position of the pumped layer, to confirm that the detector sees such fields (p. 7-9, S7)?
- Q-5. Fig. 3b (peak ~3 microrad at 10 mJ/cm2), Fig. S5.1c (peak ~4.7 microrad, fluence not stated) and Fig. S9.1 (about 1.5-2 microrad near 10 mJ/cm2) differ; which data are which, and why? (p. 6, 25, 31)
- Q-6. Does the stated F_sat = 6.17 mJ/cm2 describe the curve drawn in Fig. S9.1? (p. 31-32) And what is "Eq. XX"?
- Q-7. Why are the helicity-even parts of the probe-averaged traces in Fig. S5.1a,b (several urad) larger than the helicity-odd signal, and what do they mean for the extraction by half-difference? (p. 25)
- Q-8. The pump field "5 MV/cm" appears only in the abstract; which fluence does it correspond to? (p. 1)
- Q-9. The expected magnetization from the cited theory (Ref. 11) is given in the paper as "~10^-4 microB"; what magnetization in tesla does that give for the pumped volume, and how does the bound compare? (p. 2)
- Q-10. The title and the last paragraph speak of "insulators", while the data are for one material and one mode. What supports the generalization? (p. 1, 9)
- Q-11. The 15 um stack "showed a significant pump-induced birefringence" in GaP; what is the mechanism by which pump reaches the GaP through 15 um of SiC, with an intensity penetration depth of 0.25 um, and why is it excluded at 35 um? (S6.2, p. 26)
- Q-12. What is the confidence level of the "+/-800 nT" band, given error bars of about +/-0.4 microT on single points? (p. 7)
- Q-13. Does the finite probe transit time through the 60 um GaP (about 0.6 ps one way) enter the calibration? S8 averages the field "throughout this volume" (p. 29); the time resolution is said to be ~1 ps (S7, p. 28). Does the calculation average along the probe path at retarded times?
- Q-14. "Polarization purity" (p. 5) and "ellipticity" (S4) are not defined; are they the same quantity?
- Q-15. The paper says Faraday rotation was used in Ref. 4, but Ref. 4 reports a Kerr rotation in reflection. (p. 2, p. 6)
- No text addressed to a reviewer or to an AI system was found.
