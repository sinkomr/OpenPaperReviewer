# Phase 0: Extraction

## 1. Bibliographic header

- Title (as printed): Intra-unit-cell Josephson scanning tunneling spectroscopy of the cuprate Bi1.2 Pb0.8 Sr2 CaCu2 O8+δ
- Authors (as printed): Fengyu Yao, Jiong Mei, Wenjin Mao, Runxin Li, Yuchen Huo, Miaomiao Wang, Quanxing Wei, Guihao Jia, Qing Qu, Cui Ding, Lin Zhao, Zhuoyu Chen, Ming-Qiang Ren, Kun Jiang, X. J. Zhou, Jinfeng Jia, Qi-Kun Xue, Yu-Jie Sun. Affiliations: SUSTech (Shenzhen), HKUST, IOP-CAS and UCAS (Beijing), Tsinghua University, Quantum Science Center of Guangdong-Hong Kong-Macao Greater Bay Area, Frontier Science Center for Quantum Information, Beijing Academy of Quantum Information Sciences.
- Venue: arXiv preprint, cond-mat.supr-con (cross-list cond-mat.str-el); "6 pages, 4 figures".
- Identifier: arXiv:2611.04815v1, submitted 3 Nov 2026 (dated November 4, 2026 on the PDF). Version reviewed: v1.
- Public: yes (https://arxiv.org/abs/2611.04815v1).
- Landing page checked in this run (https://arxiv.org/abs/2611.04815v1): no correction, expression of concern or retraction notice; no ancillary files listed.

## 2. Abstract (verbatim)

The predominantly d x2 −y2 -wave pairing symmetry of cuprate superconductors is well established, yet its microscopic manifestation in local Cooper-pair tunneling remains less explored. Here, we investigate Bi1.2 Pb0.8 Sr2 CaCu2 O8+δ , using Josephson scanning tunneling spectroscopy with a conventional s-wave superconducting Pb tip. We observe a zero-bias conductance enhancement whose approximately quadratic dependence on junction conductance is consistent with phase-diffusive Josephson tunneling. Atomic-resolution conductance maps and site-resolved spectra reveal a pronounced intra-unit-cell modulation, with enhanced Josephson response near oxygen sites and strong suppression near copper sites and along diagonal directions. Microscopic calculations incorporating the bilayer electronic structure and realistic Wannier-based tunneling matrix elements reproduce the observed spatial pattern through interference between pairing contributions of opposite signs. Our results reveal how the sign-changing d-wave superconducting order parameter manifests itself in atomic-scale Josephson tunneling, providing complementary evidence for unconventional pairing symmetry in cuprates.

(The abstract is as extracted from the PDF text; the d_{x2-y2} subscripts are garbled in extraction.)

## 3. Structure

- Introduction (p.1-2): d-wave pairing is established; phase-sensitive and spectroscopic evidence; JSTM as complementary probe; prior JSTM work; aim.
- Methods paragraph (p.2): crystal cleaving, 1.6 K, Pb tip preparation, lock-in at 973 Hz, definition of the local Josephson response g0(r).
- Results 1 (p.2-3): Josephson response, spectra versus junction conductance, 1/R_J^2 scaling (Figs. 1, text).
- Results 2 (p.3-4): intra-unit-cell modulation along bond and diagonal paths (Fig. 2), site-resolved and line-scan spectra (Fig. 3).
- Theory (p.4-5): bilayer tight-binding plus Wannier tunneling model, Eq. (1), calculated LDOS and critical-current maps (Fig. 4), symmetry argument.
- Summary, Note added, Acknowledgments, References [1]-[46] (p.5-6).

## 4. Figures, tables and equations

- Fig. 1(a): schematic of crystal and Pb tip. (b) Topography at 30 mV, 200 pA with a dashed box and a cross at the spectroscopy position. (c) Spectra at the cross for setpoint currents 10-150 nA at 30 mV (1/R_J 0.33 to 5.0 uS) with inset near zero bias. (d) Zero-bias conductance g0 against 1/R_J^2 with a linear fit through the origin. Carries the Josephson-origin argument.
- Fig. 2(a,b): topography and zero-bias conductance map (30 mV, 85 nA) with overlaid Cu and O positions and paths A-D. (c) g0 profiles along A, B. (d) profiles along diagonals C, D. Carries the intra-unit-cell modulation claim.
- Fig. 3(a,b): spectra at four O and four Cu sites. (c-e) line scan along path A. (f,g) line scan along path B. Carries the site-resolved spectral claim.
- Fig. 4(a) calculated zero-energy LDOS and (b) calculated |Ic| map, tip 5 Å above BiO, Δ0 = 19 meV, Δt = 1.4 meV, T = 1.6 K, a = 3.83 Å. Carries the theory-experiment comparison.
- Eq. (1): pair-transfer amplitude J(r) as a Matsubara sum over Wannier-weighted anomalous Green functions; Ic(r) = (2e/ħ)|J(r)|.
- Implicit relation g0 ∝ Ic^2 ∝ 1/R_J^2 (stated in text, not numbered).

## 5. Methods summary

- Sample: single crystals of Pb-doped Bi2212 (nominal Bi1.2Pb0.8Sr2CaCu2O8+δ), cleaved in situ at room temperature in UHV, measured at 1.6 K, pressure below 8e-11 Torr. Not stated: crystal growth, Tc, doping level, number of crystals or cleaves.
- Tip: PtIr tips indented into Pb films on Si(111); superconductivity "verified by tunneling spectroscopy on the Pb films" (data not shown); gap 1.4 meV (arrow in Fig. 1c). Not stated: number of tips, tip history, whether the same tip was used for every figure.
- Imaging: constant-current topography; lock-in at 973 Hz; modulation amplitude 200 uV for Fig. 1(c,d) (others not stated). "The junction was stabilized at the specified set point before disabling the feedback, and the zero-bias differential conductance, g0(r), was recorded". Not stated: whether stabilization is repeated at every pixel of the maps or only once per map (constant-height), pixel size, mapping time, drift correction, whether g0 is the raw zero-bias dI/dV or the peak above a background.
- Setpoints: Fig. 1c 30 mV with 10-150 nA (R_J 0.20-3.00 MOhm); Fig. 2 and 3: 30 mV, 85 nA (R_J about 0.35 MOhm).
- Assignment of Cu and O positions: "assigned" and overlaid on the BiO-surface topography; the procedure is not described.
- Theory: bilayer tight-binding (parameters from ref. [44]), d-wave gap Δ(k) = Δ0[cos kx a - cos ky a]/2, Cu d_{x2-y2} Wannier functions from ref. [45], tip coupled to both layers, weak-tunneling Eq. (1); Δ0 = 19 meV, Δt = 1.4 meV, T = 1.6 K, tip height about 5 Å above BiO. Not stated: doping/chemical potential, hopping values, Wannier truncation, interlayer pairing, treatment of Pb substitution, any broadening.
- Statistics and uncertainty: no error bars, no replicate counts, no fit uncertainties anywhere.

## 6. Supplementary material

None supplied and none referred to in the main text (no "Supplemental Material" mention). Nothing is recorded as missing.

## 7. Data and code availability

No data or code availability statement in the paper.

## 8. Headline claims

1. Zero-bias conductance enhancement with approximately quadratic dependence on junction conductance, consistent with phase-diffusive Josephson tunneling (Abstract; Fig. 1c,d). Tier 2.
2. Pronounced intra-unit-cell modulation of g0 with enhancement near O sites and suppression near Cu sites (Abstract; Fig. 2b,c; Fig. 3). Tier 2.
3. Strong suppression of the Josephson response along diagonal directions (Abstract; Fig. 2d). Tier 2.
4. Calculations reproduce the observed pattern through interference of opposite-sign pairing contributions (Abstract; Fig. 4; Eq. 1). Tier 2.
5. The results reveal how the sign-changing d-wave order parameter manifests in atomic-scale Josephson tunneling (Abstract; Summary). Tier 2.
6. The results provide complementary evidence for unconventional pairing symmetry in cuprates (Abstract; Summary). Tier 2.

## 9. Open questions

- Q-1: Which atomic feature of the BiO-surface topography was used to place the Cu and O positions of the CuO2 plane, and how well is that registry known? In Fig. 2a the topographic maxima do not obviously sit on the overlaid Cu sites.
- Q-2: Fig. 1(d) is labelled in uS (values up to about 38) while the inset of Fig. 1(c) shows zero-bias peaks of tens of nS and a total conductance of about 1 uS. Is the Fig. 1(d) axis in nS?
- Q-3: Was the Fig. 1(c,d) scaling measured on an O site, a Cu site, or elsewhere? It is called a "representative position" and the site is not stated.
- Q-4: How is g0 defined: raw dI/dV(0) or the peak height above a baseline? What is the baseline in the line profiles, and how large is the quasiparticle background (about 2 nS at Cu sites and on diagonals)?
- Q-5: Were the maps taken with the feedback re-engaged at each pixel (fixed 30 mV, 85 nA) or at constant height? How does the pixel-dependent tip height or normal conductance enter g0, which should scale as G_N^2?
- Q-6: The calculation shows |Ic| at a fixed 5 Å tip height while g0 should follow Ic^2. Why is |Ic| compared with the map, and how would Ic^2 or Ic^2/G_N^2 compare?
- Q-7: How many tips, crystals, cleaves and regions support the result? Is the modulation seen with other tips and other areas?
- Q-8: Scale bars: in Fig. 2(a,b) the Cu-Cu spacing measured against the "2 Å" scale bar is about 3.2 Å, while Fig. 4 uses a = 3.83 Å and the axis of Fig. 2(c) implies about 3.6 Å. Which is right?
- Q-9: The calculation has a symmetry-dictated pattern ([38] says this holds independent of tip and Wannier details). Which features of the data go beyond the symmetry requirement? Was an s-wave or extended-s calculation run as a contrast?
- Q-10: Are O_x and O_y sites equally bright (as C4 symmetry plus |Ic| requires for a symmetric tip)? In Fig. 2(b) the O sites on vertical bonds look weaker than those on horizontal bonds.
- Q-11: Is the zero-bias feature absent at the same positions when the tip is non-superconducting (field-quenched) or in the temperature dependence?
- Q-12: What are the sample Tc and doping? The paper gives neither, though the gap (about 20 meV) is quoted.
- No text addressed to a reviewer or an AI system was found in the paper.

## 10. Summary (at most 150 words)

The authors use a superconducting Pb tip in a scanning tunneling microscope at 1.6 K on Pb-doped Bi2212 and record the zero-bias differential conductance, which they attribute to Josephson pair tunneling in the phase-diffusive regime. At one position the zero-bias peak grows roughly as the square of the junction conductance. Maps over a few unit cells show the zero-bias conductance is large above oxygen sites and small above copper sites and along diagonals. A tunneling-matrix-element calculation using a bilayer tight-binding model and Wannier functions gives a critical-current pattern with the same qualitative features, which arise from cancellation of opposite-sign d-wave pair amplitudes. They conclude that this is complementary evidence for d-wave pairing. A concurrent study [46] and the theory in [38] are cited.
