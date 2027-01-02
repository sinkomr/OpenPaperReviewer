# Phase 0: Extraction

Scope check: the paper reports new NanoARPES measurements on gated devices, so it is in scope for this batch.

## 1. Bibliographic header

- **Title.** Field-induced asymmetric band flattening and ideal quantum geometry in rhombohedral graphene
- **Authors as printed.** Hongyun Zhang, Jinxi Lu, Size Wu, Yijie Wang, Kai Liu, Fei Wang, Wanying Chen, Lingzhi Wen, Jinling Zhou, Kenji Watanabe, Takashi Taniguchi, Jose Avila, Pavel Dudin, Matthew D. Watson, Takafumi Sato, Pu Yu, Wenhui Duan, Zhida Song, Guorui Chen, Shuyun Zhou
- **Venue.** arXiv preprint (cond-mat.mes-hall), arXiv:2605.05199v1, 6 May 2026. Publicly available. 39 pages.
- **Notices.** The abstract page (https://arxiv.org/abs/2605.05199v1, opened in this run) lists only v1 and shows no withdrawal or correction comment. No ancillary files are listed.

## 2. Abstract (verbatim)

"Rhombohedral graphene exhibits an exceptionally diverse array of correlated phases that depend sensitively on the displacement field. Compiling reported phases into a unified phase diagram reveals a pronounced field-dependent electron-hole asymmetry: correlated states on the hole-doped side emerge at small displacement fields, whereas the fractional quantum anomalous Hall effect (FQAHE) is observed exclusively on the electron-doped side under large displacement fields. This stark asymmetry highlights the need to understand how flat bands evolve with displacement fields. Here, we directly visualize the field-induced electron-hole asymmetric band flattening in rhombohedral pentalayer graphene (R5G) using nanospot angle-resolved photoemission spectroscopy with electrostatic gating. Beyond gap opening and spectral weight redistribution indicative of layer polarization, the gating field drives a strongly asymmetric modification of the flat bands: the flat valence band (FVB) evolves into an M-shaped dispersion at high field, whereas the flat conduction band (FCB) progressively flattens with increasing field. Comparison with calculations identifies critical parameters governing the band curvature of R5G, from which the resulting finite Berry curvature and near-ideal quantum geometry support the emergence of topological phases under electron doping at large fields. These results establish a direct link between the asymmetric phase diagram, band structure evolution, and quantum geometry, providing a microscopic framework for understanding correlated and topological phases in rhombohedral graphene."

## 3. Figures, tables, equations

- **Fig. 1** (p. 5): literature compilation, |D/ε0| against n_e for RG of 3 to ≥6 layers. FQAHE markers at n_e ≈ +0.3 to +0.9 ×10^12 cm^-2 and |D/ε0| ≈ 0.9 to 1.0 V/nm (read, ±0.05). Hole-side markers at ≤ 0.55 V/nm.
- **Fig. 2** (p. 8): device schematic; optical image of S1; dispersions at D/ε0 = 0 and 0.61 V/nm (Vbg = 8 V, p. 6); sketches.
- **Fig. 3** (p. 10): a–h S1 dispersions, 0 to 0.91 V/nm; i EDCs at K; j EDC intensity map; k–o model at Δ = −50 to +50 meV. Text p. 9: Eg = 0.17 ± 0.02 eV at 0.91 V/nm.
- **Fig. 4** (p. 12): a–e S2 dispersions at 0, 0.39, 0.79, 0.99, 1.18 V/nm with traced peaks; f–j EDC stacks with ticks; k, l model at Δ = 0 and 60 meV. Read from crops at 500–900 dpi (±5 meV, ±0.005 Å^-1):
  - FCB trace half-width in k: 0.39 V/nm ≈ 0.027; 0.79 ≈ 0.049; 0.99 ≈ 0.054; 1.18 ≈ 0.058 Å^-1. Total energy variation along each trace: 4 to 9 meV.
  - FVB at 1.18 V/nm: shoulders ≈ −0.213 eV, K ≈ −0.244 eV (dip ≈ 31 meV). At 0.79 V/nm: dip ≈ 10–15 meV. The K-point peak at 1.18 V/nm is barely above background (Fig. 4j).
- **Fig. 5** (p. 15): calculation only. b FCB and c FVB dispersions for Δ = 0–90 meV; d–f layer polarization; g–i Berry curvature; j–l idealness. k1 to k2 separation 0.1 Å^-1. In b, the Δ = 70 curve is visibly flatter between k1 and k2 (≈ 5 meV, read ±2) than the Δ = 60 curve (≈ 11 meV).
- **ED Fig. 1** (p. 30): S1 images. **ED Fig. 2** (p. 31): S2 images, four spots. **ED Fig. 3** (p. 32): S1 at 0.61 V/nm, five cuts and EDCs. **ED Fig. 4** (p. 33): S1, −0.45 to +0.45 V/nm, cut perpendicular to Γ–K. **ED Fig. 5** (p. 33): model; S2 data at 0 and 1.18 V/nm with model overlay. **ED Fig. 6** (p. 34): model with γ4 = 0–0.14 eV, V_ISP = 0 to −0.049 eV. **ED Fig. 7** (p. 35): S2 constant-energy maps and model contours. **ED Fig. 8** (p. 36): model Berry curvature and idealness. **ED Fig. 9** (p. 37): Fig. 1 with reference numbers.
- **Eq. 1** (p. 27): tight-binding Hamiltonian; f(k) to second order; V_l = V_ISP|2−l| + Δ(l−2). **Eq. 2** (p. 28): quantum geometric tensor. Unnumbered, p. 28: surface-state ansatz and Ω_k = 1/(1−|v_F k/γ1|^2)^2.

## 4. Methods

- **Samples.** Two back-gated devices of exfoliated R5G on hBN on graphite, top surface exposed, twist kept away from 0° (p. 25). S1: BN 26.4 nm. S2: BN 20.3 nm. The abstract lists no samples. Methods (p. 25): "The BN thicknesses were 26.4 nm (sample S1) and 20.3 nm (sample S2)"; "Data in Fig. 2,3 and Extended Data Fig. 1,3,4 were obtained from sample S1, while Fig. 4 and Extended Data Fig. 2,5,6 were obtained from sample S2, which gave the same results in the overlapping field regions." The main text (p. 6) gives d = 26.4 nm only. ED Fig. 6 is a calculation; ED Fig. 7 is captioned as S2 data.
- **Field definition.** D/ε0 = ε_r V_bg/2d with ε_r = 4; D and carrier density are coupled (p. 25).
- **ARPES.** ANTARES (SOLEIL), 95 eV, 78 K, 40 meV total resolution; I05 (Diamond) for ED Figs. 4 and 7a, 75 eV, 20 K, < 33 meV. Spot < 1 µm. UHV anneal at 180 °C. Leakage < 1 nA; beam-induced voltage drop < 0.25 V ("< 0.02 V/nm") (p. 26).
- **Model.** Eq. 1; γ values "follow our previous results" (ref. 24); no numerical table in this paper (γ4 = 0.14 eV and V_ISP = −0.049 eV appear in ED Fig. 6).
- **Left unstated.** γ0–γ3 values; how Δ = 60 meV was matched to 1.18 V/nm; peak-fitting procedure and uncertainties for the Fig. 4 traces; energy-axis calibration per gate voltage; momentum resolution; carrier density at any gate voltage; number of devices/spots/cooldowns measured; any image processing.

## 5. Supplementary material

None referred to beyond the Methods and Extended Data in the PDF. No ancillary files.

## 6. Data and code availability

Data "available from the corresponding author upon reasonable request" (p. 38); no statement on code.

## 7. Headline claims

1. FQAHE is reported only on the electron side at large D, while hole-side states appear at small D (abstract; p. 3). Tier 1.
2. Direct visualization of field-induced e–h asymmetric band flattening in gated R5G (abstract). Tier 2.
3. Gap opening and spectral-weight transfer indicating layer polarization (abstract; p. 9). Tier 2.
4. FVB becomes M-shaped at high field (abstract; Fig. 4). Tier 2.
5. FCB progressively flattens with field (abstract; p. 11). Tier 2.
6. Calculations reproduce the asymmetric reshaping (p. 11, p. 13). Tier 1.
7. Finite Berry curvature and near-ideal quantum geometry at large field (abstract; p. 16). Tier 2 (model).
8. FCB maximally flat and near ideal at Δ = 60 meV, matching the FQAHE field (p. 16). Tier 2.
9. The results give the microscopic origin of the asymmetric phase diagram (abstract; p. 16–17). Tier 3.

## 8. Open questions

- Q-1 (p. 6, 25): What carrier density does each gate voltage induce, and how does it compare with the densities in Fig. 1?
- Q-2 (p. 11): Is the growth of the FCB momentum range a filling effect?
- Q-3 (p. 11): What number measures "flattens", with what uncertainty, given 40 meV resolution and a band at E_F?
- Q-4 (p. 14–16, Fig. 5b): Why is Δ = 60 meV called maximally flat when the Δ = 70 meV curve looks flatter?
- Q-5 (p. 13, ED Fig. 5c): Does the model M-shape have the measured depth?
- Q-6 (p. 16): Does uniform Berry curvature imply ideal geometry, as the text says?
- Q-7 (p. 28): Are the units of the Ω_k expression right?
- Q-8 (p. 9): How much of the FCB intensity growth is occupation rather than layer polarization?
- Q-9 (p. 9, ED Fig. 4): Do negative-gate data show reversed layer polarization?
- Q-10 (p. 25): Where is the S1/S2 agreement shown, and which sample is ED Fig. 6/7?
- Q-11 (p. 26): Is < 0.02 V/nm right for S2's thinner BN?
- Q-12 (p. 14): Why are γ0 and t0 labelled out-of-plane and in-plane the other way round from p. 27 usage?

No text addressed to a reviewer or an AI system was found.
