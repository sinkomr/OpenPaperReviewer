# Phase 0: Extraction

## 1. Bibliographic header
- Title: Magnetic interactions and spin-flop transition in LiFeP2O7
- Authors as printed: N. D. Andriushin, S. M. Avdoshenko, J. Ollivier, Y. Kuk, P. S. Halasyamani, D. C. Peets, D. S. Inosov
- Server: arXiv, cond-mat.str-el. Identifier: arXiv:2612.30568, version v1 (submitted 18 Dec 2026). Publicly available.
- Notices: none found on the arXiv abstract page (fetched 2026-12-26). No ancillary files listed. The supplemental material is part of the PDF (pp. 8-11).
- Scope check: the paper reports new INS and magnetization measurements, so it is in scope.

## 2. Abstract (verbatim; the listing's abstract matches)
"The diphosphate LiFeP2O7, which has potential Li-ion battery applications and is a known multiferroic, has recently been proposed as a candidate altermagnet. Below TN = 27 K, the Fe3+ moments form an almost collinear antiferromagnetic structure with propagation vector k = 0. Using inelastic neutron scattering, we measure the magnon spectrum and describe it with linear spin-wave theory, using five antiferromagnetic Heisenberg exchange interactions and the dipole–dipole interaction. The same model accounts for the orientation of the ordered moments and, semi-quantitatively, for the spin gap and the spin-flop transition, which we confirm by magnetization measurements and spin-dynamics simulations. A key observation is the lifted degeneracy of the two magnon branches: although the splitting lies below the instrumental resolution, it is revealed by a systematic modulation of the magnon peak energies. The model reproduces this splitting and attributes it to the dipole–dipole interaction. No magnon splitting related to altermagnetic exchange is observed within our resolution."

## 3. Figures, tables, equations
- Fig. 1 (p. 2): INS cuts (0K0), (01L), (H10), constant-E map 2.25 ± 0.1 meV, and LSWT maps. Zone-centre minima of the data near 0.5-0.7 meV; bandwidth about 3 meV.
- Eq. (1) (p. 2): H = Σ J_ij S_i·S_j + H_dip, S = 5/2.
- Fig. 2 (p. 3): peak centres (meV) from Gaussian fits. (0K0.5): 3.123(3), 3.160(3), 3.137(4) at K = 0.5, 1.5, 2.5. (0K1.5): 3.119(5), 3.154(4), 3.147(5), 3.121(5), 3.165(5) at K = -1.5 ... 2.5. Calculated: 3.154, 3.200, 3.167; 3.154, 3.194, 3.194, 3.154, 3.205. Map (c1) at 3.20 meV, (c2) at 3.22 meV. (d1,d2) energy cuts.
- Fig. 3 (p. 3): Fe sublattices and J1-J5.
- Table I (p. 4): J1-J5 = 0.062, 0.030, 0.220, 0.214, 0.166 meV; 2σ (-/+) 0.005/0.005, 0.010/0.011, 0.020/0.016, 0.015/0.020, 0.012/0.011; distances 4.809, 5.163, 5.522, 6.280, 6.311 Å.
- Fig. 4 (p. 4): M(H) at 1.7 K, H along a, ±10 T; jumps at ±4.3 T (read ±0.1 T); simulation jump near 3.5 T.
- Fig. S5 (p. 8): J1-J3 network. Eqs. (S2)-(S5): Fourier transforms and lowest eigenvalue.
- Fig. S6 (p. 8): one-parameter χ² curves. Fig. S7 (p. 8): residual maps; N = 151, M = 5.
- Fig. S8 (p. 9): intensity at q1 = (0.3,0,2.25), q2 = (-0.3,1,2.75), two parameter sets; measured ratio about 2.5 (text).
- Fig. S9 (p. 9): (H 1.25 0), (H 2.75 0), data, J11 = 0 and J11 = 0.025 meV (maximal splitting about 0.25 meV).
- Fig. S10 (p. 10): DFT spin density and bands.
- Text values: spin gap Δ ≈ 0.5 meV (p. 2); E_obs(010) = 0.714(2) meV, E_sim = 0.608 meV (p. 11); CASSCF D = 0.035 cm⁻¹ ≈ 0.0043 meV, easy axis [0.09, 0.98, 0.19] (pp. 10-11); "total zero-field splitting of only ∼4 µeV" (p. 4); DMI: μ0H_D ≈ 0.26 T, gap shift < 1 µeV (p. 11); ~30 µeV modulation (p. 2); DFT band splitting ~10 meV (p. 5).

## 4. Methods
- Samples: five coaligned single crystals, "several grams" (p. 1), grown by top-seeded solution growth [6]. One single crystal for VSM (p. 3); whether it is one of the five is not stated. The abstract and conclusions give no sample list.
- INS: IN5 (ILL), 1.5 K, 3.6 Å incident wavelength, (0KL) plane horizontal, H = ±0.4 (p. 1-2).
- VSM: Cryogenic Ltd CFMS, field along a, Laue aligned, 1.7 K, zero-field cooled (p. 3).
- LSWT: Sunny (dipole mode), Ewald dipole sum, both domains averaged (pp. 2-3). Landau-Lifshitz dynamics, 10×6×10 (1200 spins), six replicas (p. 4).
- Fit: χ² on 151 reference points, thresholds 1/(N-M) and 4/(N-M) (SM p. 8).
- DFT: VASP PBE PAW, 6×6×6 / 12×12×12 k; CASSCF FeO6 in point charges (SM pp. 9-10).
- Not stated: energy resolution; how the 151 points and their uncertainties were obtained; whether other parameters are re-optimised in the χ² scans; data reduction and integration widths for Figs. 1-2; sample mass and alignment accuracy for VSM; sign convention of D.

## 5. Supplementary material
Supplied in the PDF (pp. 8-11). Ref. [16] carries a placeholder "[URL to be provided by publisher]". Nothing cited as supplementary is missing.

## 6. Data and code availability
"openly available [21, 22]" (ILL data DOI and TU Dresden OPARA DOI). No analysis scripts are mentioned.

## 7. Headline claims
1. The INS magnon spectrum is described by LSWT with J1-J5 and dipole-dipole interaction (abstract; tier 2).
2. The same model accounts for the moment orientation (abstract; tier 2).
3. It accounts semi-quantitatively for the spin gap and spin-flop transition (abstract; tier 2).
4. The spin-flop transition is confirmed by magnetization (abstract; tier 2).
5. A lifted degeneracy is revealed by modulation of peak energies (abstract; tier 2).
6. The model attributes the splitting to the dipole-dipole interaction (abstract; tier 2).
7. No altermagnetic magnon splitting is observed within resolution (abstract; tier 1).
8. Dipole-dipole is the predominant source of anisotropy (p. 4; tier 2).
9. J3 and J4 are the strongest exchanges, with well-defined uncertainties (p. 3, p. 4; tier 2).

## 8. Open questions
- Q-1: Is D = 4.3 µeV negligible when exchange enhances single-ion anisotropy in an antiferromagnet? (pp. 4, 11)
- Q-2: What D sign convention makes D = +0.035 cm⁻¹ an easy axis? (p. 11)
- Q-3: Is the total zero-field splitting 4 µeV or 6D? (p. 4)
- Q-4: What is the energy resolution? (p. 1)
- Q-5: Why does the model lie 30-40 µeV above the data at the half-integer maxima? (p. 3)
- Q-6: How large is the predicted nonreciprocity? (p. 4)
- Q-7: Is the equal-domain assumption consistent with the single-domain behaviour in ref. [9]? (p. 2)
- Q-8: Are the χ² scans one-parameter or re-optimised? (SM p. 8)
- Q-9: p. 5 cites Fig. S6 for DFT bands; is it S10? p. 4 calls the CASSCF estimate "DFT calculations".
- Q-10: Do the two data DOIs resolve? (p. 5)
- No text addressed to a reviewer or AI system was found.
