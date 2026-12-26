# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Atomic-scale Josephson interference imaging for probing pairing symmetry in unconventional superconductors
- **Authors (as printed):** Shiyuan Wang, Jiakang Zhang, Jingxiong Cheng, Feng Wu, Ziyuan Chen, Yixuan Wu, Yuanji Li, Jiashuo Gong, Yuguang Wang, Zengyi Du, Xiaoli Dong, Ziyi Liu, Da Wang, Qiang-Hua Wang, Dong-Lai Feng, Ya-Jun Yan
- **Server / identifier:** arXiv:2612.19963v1 [cond-mat.supr-con], submitted 12 December 2026; publicly available. 19 pages, 5 figures.
- **Notices:** arXiv abstract page (https://arxiv.org/abs/2612.19963v1) checked on 2026-12-26: no withdrawal, correction or comment other than "19 pages, 5 figures". No ancillary files listed.
- The paper is within the scope of this batch: it reports new measurements (scanning Josephson tunnelling on Pb(111), Bi2212, Li0.84Fe0.16OHFeSe and FeSe).

## 2. Abstract (verbatim)

"The symmetry and phase structure of the superconducting order parameter are central to understanding unconventional superconductivity, yet distinguishing competing pairing states remains challenging because conventional quasiparticle spectroscopy primarily probes the magnitude and momentum dependence of the superconducting gap. Here, we establish atomic-scale scanning Josephson tunneling microscopy (SJTM) using stable Pb-functionalized superconducting tips to investigate Cooper-pair tunneling in Bi2Sr2CaCu2O8+δ (Bi2212), Li0.84Fe0.16OHFeSe, and bulk FeSe. Remarkably, these systems exhibit distinct intra-unit-cell Josephson interference patterns. In Bi2212, the Josephson response is pronounced at the planar O sites but vanishes at the Cu sites and along the Cu-Cu plaquette diagonals. In Li0.84Fe0.16OHFeSe, pronounced Josephson maxima emerge near the midpoints of nearest-neighbor Fe–Fe bonds, and it is strongly suppressed at all the atomic sites and along the Fe–Fe plaquette diagonals. In contrast, bulk FeSe exhibits a spatially modulated but finite Josephson response throughout the unit cell. Combined with symmetry analysis and theoretical calculations, these observations establish a connection between symmetry-enforced Josephson nodal structures and the underlying pairing symmetry, supporting predominantly dx2-y2-wave pairing in Bi2212 and nodeless d-wave pairing in Li0.84Fe0.16OHFeSe, while remaining consistent with an A1g pairing state in bulk FeSe without uniquely identifying its specific form. Our results establish atomic-scale Josephson interference as a powerful phase-sensitive approach for constraining competing pairing states in unconventional superconductors."

The listing abstract (citation_abstract metadata) is the same apart from typography ("8+x" for "8+δ").

## 3. Figures, tables and equations

- **Eq. 1, p. 5:** IZ current I_J(V) = (I_c² Z_env/2) V/(V² + V_p²).
- **Eq. 2, p. 5:** I_max = I_c² Z_env/4V_p; G0 = I_c² Z_env/2V_p² = 2I_max/V_p. Text: "both I_max and G0 scale with I_c²".
- **Unnumbered formula, p. 12:** I_c(r) as a Matsubara sum over Wannier functions and the sample anomalous Green's function; derivation in SM part 4.
- **Fig. 1, p. 6 (Pb(111), 0.4 K):** (c) coherence peaks near ±2.7 mV. (d) I–V with IZ fit, extrema about ±65 pA. (e) zero-bias peak G0 about 2.3 µS. (f) G0 map, colour scale 1.94–2.16 µS.
- **Fig. 2, p. 8 (Bi2212):** (a) topograph with Cu/O lattice; (b) I_max map, colour scale 0–206 fA, 0.4 K; (c) spectra at Cu and four O sites, peaks ±28 meV; (d) low-bias I–V, same stated conditions as (b): O-site current maxima about 0.31, 0.42, 0.61, 0.74 pA (±0.02 pA), Cu trace without extremum; (e) I–V cuts #1 (10 mV, 400 pA) and #2 (6 mV, 500 pA), 2 K; (f) normalized I_max profiles, cuts #3, #4, with Gaussians; (g) FWHM against angle, ellipse ratio "~1.35", radial values about 1.1–1.8 Å, one O site, no error bars.
- **Fig. 3, p. 10 (Li0.84Fe0.16OHFeSe, 0.4 K, Vb = −10 mV, It = 10 nA):** (b) G0 map, 0–50 nS; (c) spectra at hollow, Se-up, Se-down, two Fe sites, peaks about 9 and 16 mV; (d) I–V, hollow-site extrema about ±1.3 pA, four atomic sites flat; (e) dI/dV cuts, peaks at hollow sites on cut #1, none on cut #2.
- **Fig. 4, p. 11–12 (bulk FeSe, 0.4 K, Vb = 8 mV, It = 6 nA):** (b) I_max map, 60–490 fA; bright at Se-up, horizontal dark rows through Se-down; (c) spectra at four sites with several coherence peaks; (d) I–V current maxima: Se-up ≈ 0.42, Fe1 ≈ 0.21, Fe2 ≈ 0.18, Se-down ≈ 0.12 pA (±0.01 pA); (e) I–V cuts, finite response everywhere.
- **Fig. 5, p. 14 (theory):** (a–e) schematic gap signs; (f) B1g Bi2212 |I_c| map, scale 0–1, nodal lines on Cu–Cu diagonals; (g) B2g, grid of nodes; (h) A1g, uniform; (i) nodeless d-wave for the Fe compound, like (f); (j) bulk FeSe s± orbital-selective, colour scale **0.98–1**, maxima at Se-up, minima at Se-down. All at z/a = 4.0.

## 4. Methods

- Samples (p. 4–5): Bi2212, Li0.84Fe0.16OHFeSe, FeSe single crystals cleaved at 80 K in UHV (< 2×10⁻¹⁰ mbar); Pb(111) by sputter–anneal. Sample lists: abstract: Bi2212, Li0.84Fe0.16OHFeSe, bulk FeSe; Sec. I: the same three; Sec. II: the same three plus Pb(111); conclusion: the three. All four have data in Figs. 1–4. Stated Tc: Bi2212 ~91.7 K (SM Fig. S1); Li0.84Fe0.16OHFeSe ~41 K (SM Fig. S3); FeSe none.
- Instrument (p. 4): UNISOKU-1300 STM; Pb-coated NbTi tips made by indentation in Pb(111).
- Spectroscopy: lock-in 731 Hz, ΔV = 10–30 µV; "approximately 0.4 K or 2 K".
- Setpoints as in captions above. Analysis: I_max = half the difference of current extrema; G0 = zero-bias peak height; Gaussian fits for FWHM.
- **Unstated:** number of crystals, cleaves, tips and fields of view; tip gap Δt for each experiment; map pixel numbers, acquisition time, drift correction, smoothing or symmetrization; how extrema are found where there is no peak; background subtraction; noise floor; whether maps are normalized by the normal-state junction conductance; whether the setpoint bias lies outside the gap; tip height; FeSe nematic domain orientation and Tc; uncertainties on any value.

## 5. Supplementary material

None supplied; none as arXiv ancillary files; no published version known. Referred to and missing: Fig. S1 (Bi2212 Tc), Fig. S2 (further Bi2212 maps; different tunnelling barriers), Fig. S3 (Li0.84Fe0.16OHFeSe Tc, further regions, barriers), SM part 4 (derivation, models, parameters).

## 6. Data and code availability

"The main data supporting the findings of this study are available within the article and its Supplementary Information files. All the raw data ... are available from the corresponding author upon request." No code statement.

## 7. Headline claims

1. Atomic-scale SJTM with stable Pb tips is established (abstract; Sec. V). Tier 2.
2. The three materials show distinct intra-unit-cell Josephson patterns (abstract). Tier 2.
3. Bi2212: response at O sites, vanishing at Cu sites and along plaquette diagonals (abstract; III.B). Tier 2.
4. Li0.84Fe0.16OHFeSe: maxima near Fe–Fe bond midpoints, strong suppression at atomic sites and diagonals (abstract; III.C). Tier 2.
5. Bulk FeSe: modulated but finite response (abstract; III.D). Tier 2.
6. Symmetry-enforced Josephson nodes connect to pairing symmetry (abstract; IV). Tier 2.
7. Bi2212 predominantly d(x²−y²) (abstract; V). Tier 1.
8. Li0.84Fe0.16OHFeSe nodeless d-wave (abstract; V). Tier 3.
9. Bulk FeSe consistent with A1g, not uniquely (abstract; V). Tier 2.
10. SJTM is a phase-sensitive approach for constraining pairing states (abstract; V). Tier 2.

## 8. Open questions

- Q-1 (p. 8): Why does the Fig. 2b colour scale end at 206 fA when Fig. 2d, under the same stated conditions, shows current maxima of 0.31–0.74 pA?
- Q-2 (p. 12–14): Fig. 5j predicts a 2 % modulation in FeSe; how does that compare with the measured several-fold modulation in Fig. 4?
- Q-3 (p. 13): Do rotations C4, S4 and C2'' each protect nodal lines, as stated?
- Q-4 (p. 14): Does an Fe–Fe bond midpoint at a cleaved FeSe surface keep two mirror symmetries?
- Q-5 (p. 11, 15): Bulk FeSe is orthorhombic at 0.4 K; are A1g and B1g still distinct representations there?
- Q-6 (p. 11): Does the Fig. 4b map keep fourfold symmetry?
- Q-7 (p. 8, 10): Setpoint biases of 10 mV (Bi2212) and −10 mV (Li compound) lie inside or among the gap features; how much does the tip height vary with position, and are maps normalized by junction resistance?
- Q-8 (p. 5): Is V_p measured to be the same from site to site?
- Q-9 (p. 14): Why z/a = 4.0 (about 11–15 Å), and how do Fig. 5 patterns depend on it?
- Q-10 (p. 8): On how many O sites, tips and fields of view does the 1.35 anisotropy rest?
- Q-11 (p. 6): Fig. 1f is one Pb map; does it exclude tip-shape effects for the tips used on the other samples?
- Q-12 (p. 15): What quantitative bound do the data set on an s-wave admixture in Bi2212?
- Q-13 (p. 9–10): Fig. 3 caption says Se sites are labelled magenta in (e); the panel uses cyan.
- Q-14 (p. 3, 15): Which earlier atomic-resolution SJTM work does the claim of establishing the technique build on?

No text addressed to a reviewer or an AI system was found.
