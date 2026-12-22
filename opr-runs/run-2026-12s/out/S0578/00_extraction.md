# Phase 0: Extraction

## 1. Bibliographic header
- Title: Contrasting Crystal-Field and Dipolar Anisotropies in the Triangular Antiferromagnet NaBaEr(BO3)2
- Authors: Cheng Su, Yonglin Wang, Zihang Gao, Xinyang Liu, Jianglong Zhang, Chin-Wei Wang, Michael Marek Koza, Juping Xu, Wen Yin, Hao Deng, Wei Li, Junsen Xiang, Wentao Jin
- Server: arXiv:2610.28041v1 [cond-mat.str-el], submitted 20 Oct 2026. Public. 12 pages, the last a one-page supplement.
- Notices: none found on https://arxiv.org/abs/2610.28041v1. No ancillary files listed.
- Scope: reports new measurements (diffraction, magnetization, heat capacity, neutron scattering); in scope.

## 2. Abstract (verbatim)
"The magnetic ground states of rare-earth frustrated magnets can be governed by competing energy scales arising from crystal-field anisotropy, exchange interactions, and long-range dipolar interactions. Here we investigate this interplay in the triangular-lattice antiferromagnet NaBaEr(BO3)2 by combining magnetization, specific heat, and neutron scattering measurements. Neutron powder diffraction resolves rotations of the ErO6 octahedra and supports the lower-symmetry R-3 structure over the previously proposed R-3m model. Magnetization measurements and inelastic neutron scattering establish an effective spin-1/2 description of its low-temperature magnetism with pronounced easy-axis anisotropy, arising from a well-isolated Kramers ground-state doublet separated from the first excited crystal-electric-field level by approximately 4 meV. Below TN = 0.1 K, single-crystal neutron diffraction reveals A-type antiferromagnetic order with the ordered moment predominantly oriented within the ab plane, despite the pronounced paramagnetic easy-axis anisotropy. The estimated dipolar interaction scale is comparable to TN, and classical dipolar-energy calculations for the observed stacking pattern favor an in-plane moment orientation. These results reveal contrasting crystal-field and dipolar anisotropies in determining the magnetic ground state of NaBaEr(BO3)2."

The arXiv listing abstract agrees with this.

## 3. Figures, tables and equations
- Fig. 1, p. 3: (a) Rietveld fits, two banks, Rwp 5.27 and 3.50; (b) selected reflections, chi2 R-3 18.5 and 20.8, R-3m 44.5 and 50.8; (c, d) structures, rotation angles 0.43(9) and 8.06(8) degrees.
- Table I, p. 3: refined R-3 parameters at 300 K, a = 5.34644(6) A, c = 35.7552(7) A; O1 (0.3734, 0.2325, 0.0394), O2 (0.9611, 0.4781, 0.1275).
- Fig. 2, p. 4: (a) chi(T) at 500 Oe; at 1.8 K, ab about 2.9 and c about 2.73 emu/mol/Oe (read, ±0.05). (b) M(H) at 1.8 K; 7 T: c about 4.6, ab about 4.3 muB (±0.05); intercepts 4.26 and 2.76. (c) Cp 0.05-100 K with Debye fit. (d) Cm and entropy; entropy starts at zero at about 0.055 K and ends at about 5.5 J/mol/K (±0.1); Cm about 2.3 at 0.055 K, peak 3.8 at 0.10 K.
- Text, p. 4: CW fits 200-300 K: mu_eff 9.58 (ab), 10.43 (c) muB; 1.8-5 K: mu_eff 6.55 and 9.25 muB, theta_CW -0.11 and -2.14 K (ab, c).
- Fig. 3, p. 6: (a, b) S(Q,w) at Ei 30 and 110 meV; (c) Q dependence; (d, e) cuts with CEF fit; at 1.5 K the data have a broad peak near 60 meV while the fit has one near 50 meV (read, ±3). (f) M(H) with fit: at 7 T fit c about 5.2, ab about 4.65 muB. (g) M(T) at 500 Oe with fit: at 2 K ab data about 0.22, fit about 0.14 muB; at 10 K c data about 0.08, fit about 0.063 (±10 percent).
- Table II, p. 6: Stevens parameters (meV) for two sites; B43 set to 0.
- Table III, p. 6: three candidate magnetic models.
- Fig. 4, p. 7: (a) (0,0,L) and (1,1,L) scans; (b) (0,0,4.5) intensity vs T, about 71 at 57 mK, vanishing near 100 mK; (c) |F|^2 obs vs calc for L = 4.5-16.5; L = 10.5 obs about 2.2±0.35, calc 3.25; (d) field dependence of (0,0,4.5) and (0,0,9); (0,0,4.5) about 4±2 at 20 mT and 7±2.5 at 25 mT; (e) Model 2 structure.
- Equations, pp. 7-9: F(Q) = 3f(Q)[M2 - i e^(-in pi) M1]; I(Q) proportional to f^2(|M1ab|^2+|M2ab|^2); Edip estimate 74 mK; K matrix, Kxx = Kyy = -0.0180503, Kzz = 0.0361006 A^-3; Edip(theta); Delta E.
- Fig. 5, p. 8: (a) convergence of K; (b) Edip(theta) for g = (5.5, 8.5), (5.5, 0), (2, 2).
- Fig. S1, p. 12: allowed (phi, Mc) region; Mc < 0.35 muB; threshold I_lim = 22, two thirds of the (0,0,10.5) intensity 33(5).

## 4. Methods (pp. 2-3)
- Samples: polycrystal by solid-state reaction (3 percent excess of three precursors); single crystals by H3BO3-NaF flux; 95 percent 11B-enriched for neutrons.
- Bulk: MPMS; PPMS with dilution insert; single crystals.
- NPD: MPI at CSNS, room temperature, powder. Single-crystal diffraction: Wombat at ANSTO, 79 mg, dilution refrigerator, vertical field along [H,-H,0], 2.41 A. INS: PANTHER at ILL, about 7 g powder, Ei = 7.5-171 meV.
- Sample lists: methods give the polycrystal and single crystals above; results use single crystal for bulk and magnetic diffraction, powder for NPD and INS. Conclusion names none.
- Analysis: FullProf; BasIReps; CMA-ES with modified PyCrystalField.
- Unstated: crystal mass and orientation accuracy for bulk data; demagnetization correction; nuclear specific heat treatment; heat-capacity low-T extrapolation; normalization used for the ordered moment; goodness of fit of the magnetic refinement; CEF cost function; domain populations.

## 5. Supplementary material
Supplement (page 12) supplied: Note 1 and Fig. S1. No other items referred to.

## 6. Data and code availability
No statement.

## 7. Headline claims
1. NPD supports R-3 over R-3m, with octahedral rotations (abstract; III.A), tier 2.
2. Kramers ground doublet separated by about 4 meV (abstract; III.C), tier 1.
3. Effective spin-1/2 with pronounced easy-axis anisotropy (abstract; III.B-C), tier 2.
4. Order below TN = 0.1 K (abstract; III.B, D), tier 2.
5. A-type antiferromagnetic order (abstract; III.D), tier 2.
6. Ordered moment predominantly in ab plane (abstract; III.D), tier 2.
7. Dipolar scale comparable to TN (abstract; IV), tier 1.
8. Dipolar energy for observed stacking favors in-plane (abstract; IV), tier 2.
9. Contrasting CEF and dipolar anisotropies determine the ground state (abstract; IV), tier 2.

## 8. Open questions
- Q-1 (p. 7): Do (0,0,L) intensities fix the relative orientation of the Er1 and Er2 moments?
- Q-2 (p. 4): Why is chi_ab above chi_c at 1.8 K if c is the easy axis?
- Q-3 (p. 6): What g tensors does Table II imply, and does it put a level at 63 meV?
- Q-4 (p. 4): Is the entropy consistent with R ln 2 once the part below 0.055 K is counted?
- Q-5 (p. 8): Are other dipolar configurations (not A-type, not uniform) lower in energy?
- Q-6 (p. 8): Do lower-Ei data (not shown) exclude levels below 4 meV?
- Q-7 (p. 12): How was the detection threshold chosen?
- Q-8 (p. 4): Were the reduced chi2 and R-3m parameters reported?
