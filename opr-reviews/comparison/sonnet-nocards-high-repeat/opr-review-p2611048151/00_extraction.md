# Phase 0: Extraction

Mode: standard review (intake: stated in the request). The paper is 6 pages with 4 figures, and the PDF text and all four figures were read, with the figure pages rendered and viewed at higher resolution.

## 1. Bibliographic header

- Title: "Intra-unit-cell Josephson scanning tunneling spectroscopy of the cuprate Bi1.2 Pb0.8 Sr2 CaCu2 O8+δ"
- Authors as printed: Fengyu Yao, Jiong Mei, Wenjin Mao, Runxin Li, Yuchen Huo, Miaomiao Wang, Quanxing Wei, Guihao Jia, Qing Qu, Cui Ding, Lin Zhao, Zhuoyu Chen, Ming-Qiang Ren, Kun Jiang, X. J. Zhou, Jinfeng Jia, Qi-Kun Xue and Yu-Jie Sun. Affiliations as printed: SUSTech (Shenzhen), HKUST, Institute of Physics CAS and UCAS (Beijing), Tsinghua University, the Quantum Science Center of the Guangdong-Hong Kong-Macao Greater Bay Area, the Frontier Science Center for Quantum Information (Beijing) and the Beijing Academy of Quantum Information Sciences.
- Venue: arXiv preprint, cond-mat.supr-con (cross-list cond-mat.str-el). Identifier arXiv:2611.04815, version v1, submitted 3 Nov 2026 (printed date 4 November 2026). Arxiv page comment: "6 pages, 4 figures".
- Publicly available: yes (arXiv).
- Landing page (https://arxiv.org/abs/2611.04815v1, opened in this run): no correction, expression of concern, retraction or withdrawal notice; no journal reference; no ancillary files listed.

## 2. Abstract (verbatim)

"The predominantly d_{x2-y2}-wave pairing symmetry of cuprate superconductors is well established, yet its microscopic manifestation in local Cooper-pair tunneling remains less explored. Here, we investigate Bi1.2Pb0.8Sr2CaCu2O8+δ, using Josephson scanning tunneling spectroscopy with a conventional s-wave superconducting Pb tip. We observe a zero-bias conductance enhancement whose approximately quadratic dependence on junction conductance is consistent with phase-diffusive Josephson tunneling. Atomic-resolution conductance maps and site-resolved spectra reveal a pronounced intra-unit-cell modulation, with enhanced Josephson response near oxygen sites and strong suppression near copper sites and along diagonal directions. Microscopic calculations incorporating the bilayer electronic structure and realistic Wannier-based tunneling matrix elements reproduce the observed spatial pattern through interference between pairing contributions of opposite signs. Our results reveal how the sign-changing d-wave superconducting order parameter manifests itself in atomic-scale Josephson tunneling, providing complementary evidence for unconventional pairing symmetry in cuprates."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Abstract | p. 1 | as above |
| Introduction | pp. 1-2 | d-wave evidence (phase-sensitive, penetration depth, ARPES, STM); JSTM concept; prior JSTM on cuprates; motivation for Pb-doped Bi2212 |
| Methods paragraph | p. 2 | crystal cleave, 1.6 K, Pb tips, lock-in 973 Hz, feedback-off zero-bias conductance map |
| Josephson response | pp. 2-3, Fig. 1 | spectra versus junction conductance; g0 versus 1/R_J^2; Ivanchenko-Zil'berman argument |
| Intra-unit-cell variation | pp. 3-4, Figs. 2, 3 | conductance map, profiles along bond (A, B) and diagonal (C, D) paths, site-resolved spectra, line scans |
| Theory | pp. 4-5, Eq. (1), Fig. 4 | bilayer tight-binding plus d-wave pairing, Wannier-based tunneling amplitude, calculated LDOS and critical-current maps, symmetry argument |
| Summary, note added, acknowledgments, references | pp. 5-6 | conclusions; reference to a concurrent study [46]; 46 references |

## 4. Figures, tables and equations

- Fig. 1(a): schematic of Bi2212 layers and Pb tip pair tunneling. Illustration only.
- Fig. 1(b): topography (setpoint 30 mV, 200 pA) with dashed box and white cross marking the region of Fig. 2 and the spectroscopy position. Supports the claim that the atomic lattice is resolved and the supermodulation is suppressed.
- Fig. 1(c): low-energy spectra at the cross, setpoint 30 mV, 10-150 nA (R_J 3.00 to 0.20 MOhm), inset zoom of the zero-bias peak. Supports the claim that the zero-bias enhancement grows with junction conductance and that the tip gap is about 1.4 meV.
- Fig. 1(d): zero-bias conductance g0 versus 1/R_J^2 with a linear fit through the origin. Supports the "approximately quadratic dependence" and the phase-diffusive argument. The y-axis is labelled in microsiemens.
- Fig. 2(a,b): topography and zero-bias conductance map with Cu and O positions overlaid (setpoint 30 mV, 85 nA), paths A-D. Main evidence for the intra-unit-cell modulation.
- Fig. 2(c,d): zero-bias conductance profiles along A, B (bond direction) and C, D (diagonal direction). Quantitative support for O maxima, Cu minima and diagonal suppression.
- Fig. 3(a,b): spectra at four O and four Cu sites (insets over +-2 mV). Supports the site-resolved spectral claim.
- Fig. 3(c-e): near-zero-bias stack, distance-bias map and wide-bias stack along path A; 3(f,g): stack and map along path B. Support the periodic zero-bias peak and the coherence peaks near +-20 meV.
- Fig. 4(a,b): calculated zero-energy LDOS and critical-current magnitude maps for the bilayer d-wave state (Delta0 = 19 meV, Delta_t = 1.4 meV, T = 1.6 K, tip 5 Angstrom above the BiO surface). The comparison with Fig. 2(b) carries the theory claim.
- Eq. (1): J(r) = k_B T t0^2 sum over Matsubara frequencies and lattice sites of w_i(r) w_j(r) tr_spin[F-bar_t0(i omega_n) F0_s,ij(i omega_n)]. Basis of the calculation.
- No numbered tables. No other numbered equations (the gap function and the symmetry relation J(y,x) = -J(x,y) are unnumbered).

## 5. Methods summary

Stated:
- Sample: single crystals of Pb-doped Bi2212, nominal composition Bi1.2Pb0.8Sr2CaCu2O8+delta (from the title), cleaved in situ at room temperature in UHV, then measured at 1.6 K at pressure below 8e-11 Torr.
- Tips: Pb tips made by controlled indentation of PtIr tips into Pb films on Si(111); superconductivity of the tips "verified by tunneling spectroscopy on the Pb films"; gap 1.4 meV.
- Measurements: topography in constant-current mode; dI/dV spectra and maps by lock-in at 973 Hz; for the Josephson maps "the junction was stabilized at the specified set point before disabling the feedback, and the zero-bias differential conductance, g0(r), was recorded". Fig. 1(c,d) modulation amplitude 200 microvolt. Setpoint for Fig. 1(c): 30 mV with 10-150 nA; for Figs. 2, 3: 30 mV and 85 nA; for the topography in Fig. 1(b): 30 mV, 200 pA.
- Analysis: g0 versus 1/R_J^2 with R_J = |setpoint bias / setpoint current|, linear fit through the origin; Cu and O positions "assigned" and overlaid on Figs. 2(a,b); profiles along paths A-D.
- Theory: bilayer tight-binding Hamiltonian with parameters of [44]; intralayer d-wave gap Delta(k) = Delta0[cos(kx a) - cos(ky a)]/2 with the same condensate phase in both layers; Cu d_x2-y2 Wannier functions of [45]; tip coupled coherently to both layers; weak-tunneling critical current from Eq. (1); tip 5 Angstrom above the BiO surface; Delta0 = 19 meV, Delta_t = 1.4 meV, T = 1.6 K, a = 3.83 Angstrom.

Not stated:
- Hole doping level, Tc or Tc distribution of the crystals; number of crystals, cleaves, tips, regions and maps; whether Fig. 1 and Figs. 2-3 used the same tip and the same crystal.
- How the Cu and O positions were assigned from the topography (the surface atoms imaged are not named); the uncertainty of the registry.
- Whether feedback was reopened at each pixel of the map or once per map (the tip-height protocol), the pixel size and map size in nanometres, the acquisition time, drift correction, and any smoothing or interpolation applied to Figs. 2(b), 3(d,g).
- Whether g0 is the raw zero-bias value or background-subtracted; the unit calibration of the "a.u." spectra in Fig. 3; the position of the white cross relative to Cu and O sites.
- Fit uncertainty, fit statistics or alternative exponents for Fig. 1(d); error bars on any quantity.
- How the tip's superconducting gap, tip temperature and electromagnetic environment (Z_env) were determined; whether the tip was characterized before and after the maps.
- Whether the calculation is a fit or a parameter-free comparison (no free parameter is mentioned); calculation sensitivity to tip height, gap function and Wannier details; the intralayer pairing amplitude used for each layer; the treatment of the BiO and SrO layers other than through the Wannier function.

## 6. Supplementary material

Supplied: none (the PDF is the whole submission; the arXiv page lists no ancillary files). The main text refers to no supplementary item. The cited concurrent work [46] has its own supplement, which is outside this paper.

## 7. Data and code availability

No data availability statement, no code availability statement and no repository are given.

## 8. Headline claims

| # | Claim (location) | Tier |
|---|---|---|
| H1 | The zero-bias conductance enhancement and its "approximately quadratic dependence on junction conductance is consistent with phase-diffusive Josephson tunneling" (abstract; Fig. 1; p. 3) | 2 |
| H2 | "pronounced intra-unit-cell modulation, with enhanced Josephson response near oxygen sites and strong suppression near copper sites" (abstract; Figs. 2, 3) | 2 |
| H3 | Strong suppression of the response "along diagonal directions" (abstract; Fig. 2d) | 2 |
| H4 | "Microscopic calculations incorporating the bilayer electronic structure and realistic Wannier-based tunneling matrix elements reproduce the observed spatial pattern through interference between pairing contributions of opposite signs" (abstract; Fig. 4; p. 4-5) | 2 |
| H5 | "Our results reveal how the sign-changing d-wave superconducting order parameter manifests itself in atomic-scale Josephson tunneling, providing complementary evidence for unconventional pairing symmetry in cuprates" (abstract; conclusions) | 2 |
| H6 | The application of JSTM to "directly investigate the microscopic signatures of d-wave pairing symmetry in cuprates remains relatively unexplored" (p. 2) | 1 |

No claim is tier 3: the paper reports a prediction-confirming pattern within an established framework (d-wave pairing) and the claims are stated as "consistent with".

## 9. Open questions

- Q-1. How were the Cu and O sites assigned on the topography of Fig. 2(a), and how well is the registry known? A half-unit-cell error exchanges the sites the central claim is about.
- Q-2. Fig. 1(d) is labelled in microsiemens (values up to about 38) while the inset of Fig. 1(c) and the map in Fig. 2(b) are in nanosiemens (peak about 36 nS in the inset, map maximum 12.5 nS). Is the Fig. 1(d) unit a labelling error?
- Q-3. At the same setpoint as Fig. 2 (85 nA at 30 mV, 1/R_J^2 about 8 microsiemens squared) Fig. 1(d) gives about 14 nS, against a map maximum of 12.5 nS and Cu-site values near 2 nS. Is the white cross at an oxygen site, and is the same tip used?
- Q-4. Is g0 the total zero-bias conductance or the Josephson part? The inset of Fig. 1(c) shows a background of roughly 15-20 nS beside the peak for the highest curve. If the background scales with 1/R_J, how does it change the "quadratic" fit that is constrained through the origin?
- Q-5. Fig. 1(d) is measured at a single position. Does the same scaling hold at a Cu site and on a diagonal, where the response is said to be suppressed or to be a quasiparticle background?
- Q-6. The spectra in Fig. 3(a) show a clear zero-bias peak at O-2 but only small bumps at O-1, O-3 and O-4. How were the "selected" sites chosen, and what does a spectrum at every O site look like?
- Q-7. How many tips, crystals, cleaves and regions support the pattern, and is the map of Fig. 2(b) one scan?
- Q-8. The observable g0 is said to be proportional to I_c^2, but Fig. 4(b) plots |I_c|. Does the I_c^2 map, which has narrower lobes, still match the experiment?
- Q-9. Does the calculation distinguish d-wave from other symmetries (s-wave, extended s, d+is)? No calculation for another pairing state is shown.
- Q-10. Is the calculated pattern sensitive to tip height and to the bilayer? The paper stresses the bilayer, but no single-layer comparison is shown.
- Q-11. The diagonal profiles of Fig. 2(d) reach 4-5 nS, which exceeds the Cu-site minima (about 2 nS) of the bond paths. Is the "residual quasiparticle background" a measured or an assumed quantity?
- Q-12. Is the Josephson response at the O sites along the horizontal bond (path A, up to 10 nS) and along the vertical bond (path B, up to 6 nS) expected to be equal in a four-fold-symmetric junction? If not, what breaks the symmetry?
- Q-13. A note added says a concurrent study [46] reports similar observations in cuprate and iron-based superconductors. How do the two data sets compare in tip, temperature and background treatment, and does the paper use [46] for anything beyond the note?
- No text addressed to a reviewer or to an AI system was found in the paper.

## 10. Summary (at most 150 words)

The authors use a superconducting Pb tip on cleaved Pb-doped Bi2212 at 1.6 K and see a zero-bias conductance peak that grows roughly as the square of the junction conductance, which they attribute to phase-diffusive Josephson tunneling. Atomic-resolution zero-bias conductance maps show maxima near oxygen sites, minima at copper sites and weak signal along the diagonals of the CuO2 plane. A bilayer tight-binding calculation with Wannier-function tunneling amplitudes and a d-wave gap gives a critical-current map with the same qualitative features, because the opposite-sign pair amplitudes cancel along the diagonals. The authors conclude that the pattern shows how the sign-changing d-wave order parameter appears in local Cooper-pair tunneling and is complementary evidence for d-wave pairing.
