# Extraction

## 1. Bibliographic header

- Title: Site-resolved observation of the superfluid to Bose-glass transition in an optical quasicrystal
- Authors (as printed): Zhuoxian (Chelsea) Ou, Leanne Reeve, Qijun Wu, Baptiste Lerat, Yuchen Zhang, Yong-Guang Zheng, Ulrich Schneider
- Venue: arXiv preprint (cond-mat.quant-gas); "Dated: December 22, 2026"
- Identifier: arXiv:2612.33407, version v1 (only version listed)
- Public: yes
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2612.33407v1); no published version listed.

## 2. Abstract (arXiv listing; matches the PDF)

"Quasicrystals are long-range ordered yet non-periodic, giving rise to distinctive localization and topological properties. In ultracold-atom quantum simulators, their aperiodic structure has so far prevented site-resolved imaging, restricting studies of their quantum phases to momentum space. Here, we use a quantum gas magnifier to image ultracold bosons in an eight-fold rotationally symmetric optical quasicrystal with single-site resolution, and observe the transition from a superfluid to a Bose glass in real space. From each image, we reconstruct the underlying lattice structure and map the site occupations into configuration space, which labels every site by its local environment. We find that the Bose glass forms first at the low-density edge of the trapped cloud. Once formed, it not only halts global mass transport but also freezes the local site occupations in a configuration distinct from the ground state, consistent with non-ergodic behavior. These results establish site-resolved optical quasicrystals as a platform for exploring phenomena such as topological pumping, quench dynamics and, most notably, many-body localization in two dimensions."

## 3. Figures, tables, equations

- Fig. 1 (p. 2): apparatus, magnifier principle, raw images and TOF images at 1.0, 2.5, 4.0 Er.
- Fig. 2 (p. 3): lattice reconstruction at 2 Er, 10 a0; fitted Ammann-Beenker tiling over one image; X cut.
- Fig. 3 (p. 4): (A) extracted occupations at 1.0, 2.5, 4.0 Er. (B) RMS cloud size (left axis) and condensate fraction (right), 1.0-4.0 Er in 0.1 Er steps, SD of three repeats.
  - Read from a 400 dpi crop (p. 4): condensate fraction 0.61-0.62 at 1.0-1.4 Er (dashed line, mean of first nine points, 0.61); 0.55 at 2.4; 0.50 at 2.5; 0.10 at 3.6; 0.055 at 3.7; 0.015 at 4.0 (each +/- 0.01).
  - Cloud size: 5.2 (1.0 Er), 6.35 (2.4), 6.55 +/- 0.25 (2.5), 6.4-6.8 from 2.6 to 4.0 (lambda). Simulation: 5.05 (1.0), 7.1 (2.5), about 10.5 (4.0), +/- 0.1.
- Fig. 4 (p. 4): (A) occupations in configuration space. (B) RMS configuration-space width per ring (green outer, red middle, blue inner) with mean-field curves (solid to 2.5 Er, dashed above).
  - Read (+/- 0.003 lambda): all rings 0.177 at 1.0 Er (uniform octagon 0.182). Green 0.165 at 1.5, 0.117 at 2.5, 0.109 at 2.8-3.1, 0.109-0.115 at 3.3-4.0. Red/blue 0.173 at 1.5, about 0.126/0.134 at 2.5, 0.098-0.105 at 3.2-4.0. Dashed curves at 4.0: green 0.063, red 0.078, blue 0.084.
- Eqs. 1-3 (pp. 1-2): lattice potential, continuum Hamiltonian, Bose-Hubbard model.
- Table S1 (p. 11): trap frequencies 979(2), 956(2), 978(8), 952(5) Hz; quarter periods 255, 262, 256, 263 us; pulse used 256 us.
- Fig. S1-S5 (pp. 9-13): sequence, fringe removal, magnifier astigmatism, anharmonicity, single-site profile.
- Fig. S6 (p. 14): TOF images 3.0-4.0 Er; caption gives central critical depth about 3.6 Er.
- Fig. S7 (p. 15): tiling construction.
- Fig. S8 (p. 15): mean-field SF fraction and configuration-space width for homogeneous systems, n = 0.1-7.2; inset fit V_c = 1.78 + 1.47 sqrt(n).
  - Read from a 600 dpi crop: width for n = 7.2 about 0.118 (3.25 Er), 0.112 (3.5), 0.104 (4.0); n = 4.3 about 0.090 at 4.0 (+/- 0.002).
- Eqs. S1-S20: fringe removal, focusing condition (S6), configuration space (S7-S8), reconstruction (S9-S12), tiling (S13-S14), GPE (S15), SF fraction (S16), deep-BG scaling (S17-S20).

## 4. Methods

- Sample: BEC of about 2e5 39K atoms, |1,1>, stack of quasi-2D layers; a_s = 10 a0 (main text: resonance near 403 G; SM: 363.8 G).
- Potentials: horizontal 8QC, 726 nm, depth 1-4 Er; Z lattice 20 Er; horizontal trap 136 Hz initially (p. 2).
- Loading: exponential ramp 45 ms, time constant 10 ms (p. 9).
- Magnifier: ramp to 8 Er in 50 us, hold 100 us; dipole Z to 3.6 W in 5 us (967(2) Hz), 256 us, 9 ms TOF, absorption imaging (I/Isat about 6, 10 us pulse).
- Processing: PCA fringe removal (32 components); Gaussian smoothing for display; cross-entropy fit of 4 phases + 4 affine parameters; Wannier-function fit per site with 2.2-pixel Gaussian PSF.
- Simulation: 2D GPE, one layer of about 6000 atoms chosen to match weak-lattice cloud size; imaginary-time then real-time ramp.
- Replication: "three repetitions" per lattice depth (Figs. 3, 4).
- Samples by section: abstract, methods, results and conclusion all refer to the same single system (39K in the 8QC); Figs. 1-4 show data for it at 10 a0; Fig. S4 uses 8.8 a0 and lattice Z off as a test.
- Left unstated: atom number versus depth; how the condensate fraction is extracted; ring boundaries; definition of the cloud-size and width estimators (noise/background handling); uncertainty of site occupations; how 0.033 rad was obtained; units of density n in Fig. S8; hold time between the end of the ramp and the magnifier; whether experimental order was randomized.

## 5. Supplementary material

Supplied in the same PDF (pp. 9-16). No item referred to is missing. No ancillary files listed.

## 6. Data and code availability

No statement found.

## 7. Headline claims

1. Single-site-resolved imaging of bosons in the 8QC (abstract, Sec. QGM, conclusion). Tier 2.
2. Observation of the SF to BG transition in real space (abstract, conclusion). Tier 2.
3. BG forms first at the low-density edge (abstract, conclusion). Tier 2.
4. Once formed, BG halts global mass transport (abstract, Sec. probing, conclusion). Tier 2.
5. It freezes local site occupations in a configuration distinct from the ground state (abstract, conclusion). Tier 2.
6. This is consistent with non-ergodic behaviour (abstract, conclusion). Tier 2.
7. Aperiodic structure had so far prevented site-resolved imaging (abstract). Tier 2.
8. The platform for pumping, quench and 2D MBL studies (abstract, outlook). Tier 1.

## 8. Open questions

- Q-1 (p. 3): How can "almost all atoms are superfluid" be read with a condensate fraction of at most about 0.62 in Fig. 3B?
- Q-2 (p. 3): Does the condensate fraction vanish at 3.6 Er, where Fig. 3B shows about 0.10?
- Q-3 (p. 4): Is the atom number constant with lattice depth? No data are shown, and the Fig. 4 caption invokes three-body losses.
- Q-4 (p. 5): Does the outer ring's earlier narrowing indicate localization, when it starts below 1.78 Er and the ground-state curves show it too?
- Q-5 (p. 5): Is the saturated width above the n = 7.2 homogeneous curve of Fig. S8B?
- Q-6 (p. 5): Are non-adiabatic loading or heating separated from localization by any measurement here?
- Q-7 (p. 15): In what units is n in Fig. S8?
- Q-8 (p. 14): Is the prefactor of M_AB in Eq. S14 correct?
- Q-9 (p. 16): Is Eq. S19 dimensionally complete?
- Q-10: Could noise or background set a floor on the ring widths?
