# Phase 0: Intake and extraction

## Intake

Mode: standard. The request says "do a standard review, do not wait for answers"; intake recorded as `stated_in_request`. No concerns were given.

## 1. Bibliographic header

- **Title (as printed):** Intra-unit-cell Josephson scanning tunneling spectroscopy of the cuprate Bi1.2Pb0.8Sr2CaCu2O8+δ
- **Authors (as printed):** Fengyu Yao, Jiong Mei, Wenjin Mao, Runxin Li, Yuchen Huo, Miaomiao Wang, Quanxing Wei, Guihao Jia, Qing Qu, Cui Ding, Lin Zhao, Zhuoyu Chen, Ming-Qiang Ren, Kun Jiang, X. J. Zhou, Jinfeng Jia, Qi-Kun Xue, Yu-Jie Sun.
- **Affiliations (as printed):** SUSTech, Shenzhen; HKUST; Institute of Physics CAS and UCAS, Beijing; Tsinghua University; Quantum Science Center of Guangdong-Hong Kong-Macao Greater Bay Area; Frontier Science Center for Quantum Information; Beijing Academy of Quantum Information Sciences.
- **Venue:** arXiv preprint, cond-mat.supr-con. Dated November 4, 2026 in the PDF; arXiv v1 submitted 3 Nov 2026.
- **Identifier:** arXiv:2611.04815, version v1 reviewed (the only version listed on the abstract page, checked 2026-12-12).
- **Public:** yes (arXiv).
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2611.04815v1), opened in this run, shows no withdrawal or correction notice and no ancillary files. Comments field: "6 pages, 4 figures".

## 2. Abstract (verbatim)

"The predominantly dx2−y2-wave pairing symmetry of cuprate superconductors is well established, yet its microscopic manifestation in local Cooper-pair tunneling remains less explored. Here, we investigate Bi1.2Pb0.8Sr2CaCu2O8+δ, using Josephson scanning tunneling spectroscopy with a conventional s-wave superconducting Pb tip. We observe a zero-bias conductance enhancement whose approximately quadratic dependence on junction conductance is consistent with phase-diffusive Josephson tunneling. Atomic-resolution conductance maps and site-resolved spectra reveal a pronounced intra-unit-cell modulation, with enhanced Josephson response near oxygen sites and strong suppression near copper sites and along diagonal directions. Microscopic calculations incorporating the bilayer electronic structure and realistic Wannier-based tunneling matrix elements reproduce the observed spatial pattern through interference between pairing contributions of opposite signs. Our results reveal how the sign-changing d-wave superconducting order parameter manifests itself in atomic-scale Josephson tunneling, providing complementary evidence for unconventional pairing symmetry in cuprates."

## 3. Structure

The paper is a letter without section headings. Locations below are by page and column (L = left, R = right).

| Part | Location | Content |
|---|---|---|
| Introduction | p1–p2 L | d-wave pairing evidence in cuprates (phase-sensitive, penetration depth, ARPES, STM); JSTM as a probe; prior JSTM on cuprates and FeSe; aim of the work. |
| Methods paragraph | p2 L | Crystal cleaving, 1.6 K, UHV, Pb tip preparation, lock-in at 973 Hz, definition of g0(r). |
| Josephson characterization | p2 L – p3 R | Fig. 1: zero-bias enhancement vs junction conductance; Ivanchenko–Zil'berman phase-diffusion argument, g0 ∝ 1/R_J². |
| Intra-unit-cell maps | p3 R – p4 L | Fig. 2: topography, g(0,r) map, profiles along A, B (bond direction) and C, D (diagonals). |
| Site-resolved spectra | p4 L | Fig. 3: spectra at O and Cu sites; line cuts along A and B; wide-bias coherence peaks at ±20 mV. |
| Model | p4 R – p5 L | Bilayer tight-binding with d-wave gap, Cu dx2−y2 Wannier functions, Eq. (1) pair-transfer amplitude; Fig. 4 LDOS vs Ic maps; symmetry argument J(y,x) = −J(x,y). |
| Summary | p5 L | Restatement of results and conclusions. |
| Note added | p5 L–R | Awareness of independent study [46] reporting similar observations in copper- and iron-based superconductors. |
| References | p5–p6 | 46 references. |

## 4. Figures, tables and equations

- **Fig. 1(a)**: schematic of crystal structure and Pb tip. Illustrative only.
- **Fig. 1(b)**: topography (30 mV, 200 pA), ~10 nm field, with dashed box (region of Fig. 2) and cross (spectroscopy point of Fig. 1c). Supports surface identification and region choice.
- **Fig. 1(c)**: dI/dV spectra (±2 mV) at one point at setpoints 10–150 nA (R_J 0.20–3.00 MΩ), 200 µV modulation; inset ±0.6 mV in nS shows zero-bias peak g0 up to ~38 nS. Basis of the Josephson-origin claim.
- **Fig. 1(d)**: g0 vs 1/R_J² with a linear fit constrained through the origin; y-axis labelled "g0 (µS)" while the inset of (c) gives g0 in nS. Basis of the "approximately quadratic" claim.
- **Fig. 2(a,b)**: topography T(r) and zero-bias map g(0,r) (30 mV, 85 nA, colour scale 0.02–12.51 nS) of a ~1.6 nm region, with overlaid assigned Cu and O positions, paths A–D and numbered sites. Basis of the intra-unit-cell claim.
- **Fig. 2(c)**: g0 profiles along A (through Cu and bond O) and B (through the other O sublattice and plaquette centres). Path A maxima 5.6–10 nS at O, ~2 nS at Cu; path B maxima ~3.6–6.4 nS.
- **Fig. 2(d)**: profiles along diagonals C and D, ~1–4.5 nS, without the O-site maxima.
- **Fig. 3(a,b)**: dI/dV at four O sites and four Cu sites (±1 mV, a.u.; insets ±2 mV). O-site zero-bias bumps ~1–1.9 a.u., Cu sites ~0.5 a.u.
- **Fig. 3(c–e)**: line spectra along A: near-zero-bias stack, distance–bias map (2.5–10 nS), wide-bias stack (±40 mV) with coherence peaks near ±20 mV.
- **Fig. 3(f,g)**: same along B (2.5–12.5 nS).
- **Fig. 4(a,b)**: calculated zero-energy LDOS and |Ic(r)| maps for the bilayer d-wave model, tip ~5 Å above the BiO surface, Δ0 = 19 meV, Δt = 1.4 meV, T = 1.6 K, a = 3.83 Å. Basis of the "calculations reproduce the pattern" claim.
- **Eq. (1)**: pair-transfer amplitude J(r) = kBT t0² Σ wi(r)wj(r) tr_spin[F̄t(iωn) F_s,ij(iωn)]; Ic(r) = (2e/ħ)|J(r)|.
- In-text relation: g0 ∝ Ic² ∝ 1/R_J² (Ivanchenko–Zil'berman, phase-diffusive regime).

## 5. Methods summary

Stated:
- Samples: single crystals of Bi1.2Pb0.8Sr2CaCu2O8+δ, cleaved in situ in UHV at room temperature. Crystal source implied by [42] and author list, not stated explicitly.
- Instrument: STM at 1.6 K, pressure < 8×10⁻¹¹ Torr.
- Tips: PtIr tips indented into Pb films grown on Si(111); superconductivity "verified by tunneling spectroscopy on the Pb films"; ΔPb ≈ 1.4 meV.
- Topography in constant-current mode; dI/dV by lock-in at 973 Hz; modulation 200 µV for Fig. 1(c,d). Spatially resolved Josephson measurements: feedback disabled at setpoint, then zero-bias dI/dV recorded.
- Setpoints: Fig. 1(b) 30 mV/200 pA; Fig. 1(c,d) 30 mV with 10–150 nA; Figs. 2 and 3 30 mV/85 nA.
- Model: bilayer tight-binding from [44]; d-wave gap Δ(k) = Δ0[cos kx a − cos ky a]/2 with equal phase in both layers; Cu dx2−y2 Wannier functions from [45]; tip ~5 Å above BiO surface; Δ0 = 19 meV, Δt = 1.4 meV, T = 1.6 K.

Not stated:
- Doping level, Tc or growth details of the crystals; number of crystals, cleaves, tips, fields of view.
- Lock-in modulation amplitude and pixel number/time for the maps in Figs. 2 and 3.
- How Cu and O positions were assigned from the BiO-surface topography; any drift correction, lattice registration, filtering or smoothing of maps.
- How g0 is extracted (raw zero-bias value, or with quasiparticle background removed); in Fig. 1(c) inset g0 appears to be the raw zero-bias value.
- Uncertainties or fit statistics for the Fig. 1(d) fit; whether alternative forms (e.g. linear plus quadratic) were tested.
- Whether the calculation corresponds to constant height or to the constant-current setpoint condition of the experiment; whether s-wave or other pairing states were computed for comparison.
- Tip-to-sample distance calibration; scanner calibration.
- Temperature or magnetic-field dependence of the zero-bias peak; normal-tip control.

## 6. Supplementary material

None supplied; the paper refers to no supplementary material. The arXiv abstract page lists no ancillary files.

## 7. Data and code availability

No data or code availability statement.

## 8. Headline claims

1. Zero-bias conductance enhancement observed with an s-wave Pb tip (abstract; Fig. 1c). Tier 2.
2. Its approximately quadratic dependence on junction conductance is consistent with phase-diffusive Josephson tunneling (abstract; Fig. 1d). Tier 2.
3. Pronounced intra-unit-cell modulation: enhanced near O sites (abstract; Figs. 2, 3). Tier 2.
4. Strong suppression near Cu sites and along diagonal directions (abstract; Figs. 2c,d, 3b). Tier 2.
5. Microscopic calculations reproduce the observed spatial pattern through interference between opposite-sign pairing contributions (abstract; Fig. 4, Eq. 1). Tier 2.
6. The results reveal how the sign-changing d-wave order parameter manifests in atomic-scale Josephson tunneling and provide complementary evidence for unconventional pairing (abstract; summary). Tier 2.
7. The modulation is reproducible across multiple lattice periods (p4). Tier 1.

## 9. Open questions

- Q-1: Fig. 1(d) labels g0 in µS while Fig. 1(c) inset and Fig. 2 give g0 in nS (tens of nS). Which unit is correct?
- Q-2: Is g0 the raw zero-bias conductance or the Josephson part after removing a quasiparticle background? A background linear in 1/R_J would affect the quadratic test.
- Q-3: The Fig. 1(d) points between 1/R_J² ≈ 5 and 10 µS² lie systematically above the through-origin line and those above 14 µS² mostly below; was a free exponent or a linear-plus-quadratic form tested?
- Q-4: Are there independent Josephson signatures (I(V) at µV bias, temperature or field dependence, normal-tip control) beyond the 1/R_J² scaling?
- Q-5: How were the Cu and O positions assigned and registered to the map; was drift corrected? The overlaid lattice is visibly non-orthogonal in Fig. 2(a,b).
- Q-6: The 2 Å scale bars in Fig. 2(a,b) imply a Cu–Cu spacing of about 3.2 Å for the overlaid lattice, while a0 = 3.83 Å (Fig. 4) and Fig. 2(c) gives ~0.37 nm. Which is right?
- Q-7: In Fig. 2(b) the bright spots appear predominantly on one O sublattice (bond O along path A); path B maxima (other O sublattice) are lower (≈3.6–6.4 nS vs 5.6–10 nS). The model in Fig. 4(b) is C4 symmetric. Is the asymmetry discussed or explained?
- Q-8: The diagonal paths C and D pass through Cu sites and plaquette centres, not O sites. Is their low signal independent evidence, or a geometric consequence of O-centred maxima?
- Q-9: The maps are taken at constant setpoint (30 mV, 85 nA), while the calculation is at fixed tip height (~5 Å). Could setpoint normalization alter the intra-unit-cell contrast? Was a setpoint other than 30 mV/85 nA tried?
- Q-10: How many fields of view, tips and crystals show the pattern? Only one ~1.6 nm region is shown.
- Q-11: What is the doping and Tc of the crystals? The ±20 mV coherence peaks (including the tip gap) give a sample gap near 18.6 meV.
- Q-12: Was an s-wave (or other) pairing state computed with the same Wannier model to show the pattern discriminates pairing symmetries?
- Q-13: What is the lock-in modulation amplitude for the maps and site spectra (Figs. 2–3), relative to the width of the zero-bias peak?
- Q-14: No text addressed to reviewers or AI systems was found in the paper.

## 10. Summary

The authors use a superconducting lead tip in a scanning tunnelling microscope to measure pair (Josephson) tunnelling into a lead-doped Bi2212 cuprate. They see a small zero-voltage conductance peak that grows roughly as the square of the junction conductance, which they take as phase-diffusive Josephson tunnelling. Mapping this peak at atomic resolution over a small area, they find it is strongest near oxygen positions of the copper-oxide plane and weak at copper sites and along the diagonals. A tight-binding model with a d-wave gap and realistic orbital tunnelling shapes gives a similar pattern because contributions of opposite sign cancel above copper and along diagonals. They present this as a real-space manifestation of the sign-changing d-wave order parameter.
