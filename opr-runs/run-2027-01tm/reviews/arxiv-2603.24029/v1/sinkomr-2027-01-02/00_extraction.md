# Phase 0: Extraction

## 1. Bibliographic header

- Title: Identifying the origin of out-of-plane spin polarization in the noncollinear antiferromagnet Mn3Ge
- Authors as printed: Mingxing Wu, Kouta Kondou, Taishi Chen, Satoru Nakatsuji, YoshiChika Otani
- Server: arXiv:2603.24029v1 [cond-mat.mes-hall], submitted 25 Mar 2026 (dated March 20, 2026 in the PDF), 6 pages. Publicly available.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2603.24029v1) shows no withdrawal or comment beyond "6 pages, 5 figures". No ancillary files found there.
- Scope check (batch): experimental paper with new ST-FMR, STEM and EDX measurements. Review proceeds.

## 2. Abstract (verbatim)

"The noncollinear antiferromagnets Mn3Sn/Ge emerge as promising spin-current sources with both in-plane and out-of-plane spin polarizations, thereby enabling field-free magnetization switching. However, the microscopic origin of the out-of-plane spin polarization remains under debate, specifically whether it arises from the magnetic spin Hall effect (MSHE) or the spin swapping (SSW). Here, we comparatively evaluate the spin torques in single-crystal Mn3Ge/Py bilayers with different crystallographic orientations using the ferromagnetic resonance technique. The distinct angular dependences of the measured spin-torque signals provide clear evidence for the bulk MSHE, which depends on antiferromagnetic order. In addition, we identify the antiferromagnetic-order independent component originating from the interfacial SSW. The coexisting MSHE and SSW, with comparable magnitudes, give rise to the out-of-plane spin polarization. Our study disentangles the origins of spin-torque generation in noncollinear antiferromagnets, providing valuable insights for their spintronic applications."

The listing abstract matches.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): schematics of MSHE and SSW; ST-FMR circuit and device image; angle phi measured from the y axis (transverse to the current, x).
- Fig. 2 (p. 2): (a,b) in-plane (c along z) and out-of-plane (c along y) geometries; (c,d) V_mix vs H at phi = 45 deg, 11 GHz, 10 mW. Resonance near |H| = 1.25 +/- 0.03 kOe (read from panel). Panel (c) has steps near 0.72-0.85 kOe, height about 3-4 uV (read); panel (d) has none.
- Fig. 3 (p. 3): V_S and V_A vs phi, (a,b) in-plane, (c,d) out-of-plane. The figure is vector art, so marker centres and curves could be extracted from the PDF (63, 63, 71, 70 points). Fitting V = -sin2phi (a sin phi + b) to the extracted points gives (uV): 3a a = 0.66(18), b = -2.55(12); 3c a = 1.38(11), b = -1.94(8); 3b a = 32.92(23), b = -0.34(16); 3d a = 21.27(20), b = -1.57(14). The plotted curves reproduce these central values.
- The PDF text layer of p. 3 also contains a fit report not visible on the page: model "-sin(2*x*pi/180)*(t_y*sin(x*pi/180)+t_z)+C", t_y 21.28124 +/- 0.16575, t_z -1.5637 +/- 0.1172, C 0.40915 +/- 0.08231, reduced chi-square 0.49452. These correspond to panel (d).
- Fig. 4 (p. 4): torque ratios: xi_y^AD[SHE] 0.065, xi_z^FL[MSHE] -0.014, xi_z^AD[MSHE] -0.063, xi_z^FL[SSW] -0.077, xi_z^AD[SSW] -0.010 (bar error about 0.005).
- Fig. 5 (p. 4): STEM (a,b) of an in-plane device and EDX line profile (c). From (c): Py about 18 nm (26-44 nm), Mn3Ge about 270 nm (44-316 nm).
- Eq. (1) lineshape; Eqs. (2),(3) V_S, V_A (V_A carries sqrt(1+Meff/Hr)); Eqs. (4),(5) torque decomposition; Eqs. (6),(7) in-plane angular model; Eqs. (8),(9) out-of-plane.
- Text values (p. 4): xi_y^AD[SHE] = 0.065 +/- 0.005; xi_z^FL[SSW] = -0.077 +/- 0.004; xi_z^AD[SSW] = -0.01 +/- 0.05; out-of-plane sums -0.091 +/- 0.004 (FL) and -0.073 +/- 0.006 (AD); xi_z^FL[MSHE] = -0.014 +/- 0.006; xi_z^AD[MSHE] = -0.063 +/- 0.008.

## 4. Methods

- Sample: Mn3Ge single crystal (Bi flux), FIB strip 50 x 10 um, about 250 nm thick, transferred to Ti(5)/Au(100) CPW on SiO2/Si; Ar+ milling; 20 nm Py (e-beam); 3 nm AlOx.
- Sample list: abstract "single-crystal Mn3Ge/Py bilayers with different crystallographic orientations"; Methods "The Mn3Ge single crystal strip"; Results "an in-plane device ... and an out-of-plane device"; conclusion "single-crystal Mn3Ge/Py bilayers with different crystallographic orientations". Figures show data for one in-plane and one out-of-plane device; Fig. 3 caption says "devices" (plural). STEM/EDX: an in-plane device only.
- Instruments: Keysight N5183A, Keithley 2182a, Toei vector-field prober, FEI Scios.
- Procedure: field set to -2500 Oe, swept -500 to -2000 Oe at each phi; Lorentzian fit; angular fit.
- Not stated: number of devices per orientation; thickness of the out-of-plane device; resistances, AMR, Meff, damping, linewidths; g factor; how rf current compares between devices; whether a constant offset was fitted; uncertainty beyond fit errors; temperature.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. E-01 (abstract s4): distinct angular dependences give clear evidence for bulk MSHE. Tier 2.
2. E-02 (abstract s5): an AFM-order-independent component originates from interfacial SSW. Tier 2.
3. E-03 (abstract s6): coexisting MSHE and SSW give rise to the out-of-plane polarization. Tier 2.
4. E-04 (abstract s6): their magnitudes are comparable. Tier 2.
5. G-01 (abstract s7): the study disentangles the origins. Tier 2.

## 8. Open questions

- Q-1 (p. 2, 4): Do the torque ratios include the sqrt(1+Meff/Hr) factor of Eqs. (2),(3)?
- Q-2 (p. 3-4): Does the in-plane sin(phi) coefficient agree with the sum xi_SHE + xi_MSHE implied by the other three coefficients?
- Q-3 (p. 4): Why may SHE and SSW be taken as equal in devices with different crystal faces and current-flow tensor components?
- Q-4 (p. 4): xi_z^AD[MSHE] is assumed about 2% of the reference, then found to be 6%.
- Q-5 (p. 4): Is the uncertainty on xi_z^AD[SSW] 0.05 (text) or 0.005 (Fig. 4)?
- Q-6 (p. 3): Why is the octupole pinned in the out-of-plane device when the in-plane field component along a exceeds the reversal field of the other device?
- Q-7 (p. 2-3): Can Nernst, spin-pumping or perpendicular Oersted signals produce the terms assigned to spin torques?
- Q-8 (p. 1, 4): [26] is cited for Mn3Ge; is it a Mn3Ge study?
- Q-9 (p. 6): [45] is dated 2040.
- No text addressed to a reviewer or AI system was found.
