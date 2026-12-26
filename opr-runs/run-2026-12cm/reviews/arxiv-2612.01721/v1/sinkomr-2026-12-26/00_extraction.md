# Phase 0: Extraction

## 1. Bibliographic header
- Title: Separating Measurement Artifacts from Endurance Degradation in HfOx-Based FeFETs
- Authors as printed: Gilad Zilberman, Mor-Mordechai Dahan, Yair Keller, Halid Mulaosmanovic, Stefan Dünkel, Johannes Müller, Sven Beyer, Eilam Yalon
- Server: arXiv (cond-mat.mes-hall), arXiv:2612.01721v1, submitted 1 Dec 2026. Publicly available. https://arxiv.org/abs/2612.01721v1
- Notices: none found on the arXiv abstract page. No ancillary files. No journal reference.
- 32 pages: main text 1-25 (10 figures, 1 table), Supporting Information 26-32 (S1-S6, Figs S1-S5).

## 2. Abstract (verbatim; the listing and the PDF agree apart from formatting)
"Ferroelectric field-effect transistors (FeFETs) are promising candidates for nonvolatile memory and neuromorphic computing, but their limited endurance remains a major reliability challenge. Meaningful comparison of FeFET endurance across devices and studies requires measurement methodologies that separate cycling-induced degradation from measurement-induced effects. Here, we show that the extracted endurance depends strongly on the cycling conditions, readout scheme, and pulse parameters. In particular, bipolar readout protocols that probe both low- and high-threshold-voltage states after each cycling interval can substantially inflate the apparent endurance when the parameters are not carefully optimized, yielding values exceeding 10⁸ cycles. For example, reducing the cycling inter-pulse delay by four orders of magnitude increases the apparent endurance by approximately four orders of magnitude, while the cycling-pulse amplitude likewise exerts a strong influence. These results show that non-optimized conditions can either accelerate apparent memory-window closure or artificially extend the extracted endurance. Moreover, tracking the evolution of the full transfer characteristics, rather than relying on a single readout metric, enables a more reliable assessment of endurance by resolving both threshold-voltage shifts and subthreshold-swing degradation. Overall, this work provides an experimental framework for separating measurement artifacts from endurance degradation and for establishing reliable benchmarks for HfOₓ-based FeFETs."

## 3. Figures and tables
Values marked (v) were read from the vector plot coordinates of the PDF; reading uncertainty about ±0.01 V and ±5 % in cycle number. MW = HVT − LVT. "Half" = first cycle count with MW below 50 % of its starting value.

| Item | Page | Content and key values |
|---|---|---|
| Fig. 1 | 3 | Schematic of MW evolution. |
| Fig. 2 | 5 | Cycling/readout scheme table. Bipolar-read delay ~100 ms. |
| Fig. 3 | 7 | BW-BR, bulk; VT read through ~3.5×10⁴ cycles; VT rises to ~2.25 V. Conditions not stated. |
| Fig. 4 | 8 | Unipolar write, five read schemes, to ~10⁹ (W=L=0.5 µm, ±4.5 V, 10 µs, tRAW 1 s). UW-UR LVT and HVT cross near 10⁷. Dashed VT level drawn near 2×10⁻⁷ A. |
| Fig. 5 | 10 | BW-UR vs BW-BR, VP 4.5 V, VN −3.5 V, tD 1 µs, tRAW 3 s. (v) BR: MW0 1.53 V, half 7×10⁷ (first), 2.8×10⁸ (sustained). UR: MW0 1.41 V, half 2×10²; last UR point 4×10⁵; BR to 10⁹. |
| Fig. 6 | 11 | Schematic mechanism; bipolar read pulses drawn as fully switching. |
| Fig. 7 | 12 | (a) VT, (b) ID at fixed VGS 0-1.25 V. Caption: same bulk measurement as Fig. 3. (v) VT values 1.96 V at 2-3×10⁴ for both states. |
| Fig. 8 | 14 | BW-BR, one TW device, VP 4.5, VN −4.8 V, tRAW 3 s, tR,F 50 ns. (v) tD 10 ms: MW0 1.17 V, half 6.9×10⁴. 1 ms: MW0 1.47 V, 0.73 V (50 %) at 9×10⁵, end of run. 1 µs: MW0 1.35 V, half 2×10⁸. Top axis "Readings", ~9 per decade of cycles. |
| Fig. 9 | 16 | BW-BR, 1 µm devices, VP 4.5 V; tD not stated. (v) VN −4 V: MW0 1.50 V, half 3×10⁴. VN −3.5 V: MW0 1.01 V, half 3×10³. |
| Fig. 10 | 18 | Bulk vs TW, BW-BR, 4.5/−4.8 V, tD 1 µs, tRAW 3 s. Bulk LVT steep rise 2×10³-10⁴; TW to 2×10⁹. |
| Table 1 | 19-20 | Common practice, artifacts, recommended validation. |
| Fig. S1-S2 | 27-28 | Simulated band diagrams; device schematic (10 nm Si:HfO2, ~0.8 nm SiO2). |
| Fig. S3 | 29 | BW-UR vs BW-BR "identical cycling conditions", values not stated. (v) BR MW0 1.07 V, half 2×10⁶. UR MW0 1.35 V, half 9×10², closed by ~10⁴. |
| Fig. S4 | 30 | PN vs NP order, one TW device, ±5 V, 100 µs, tD 1 s. HVT first point 1.26 vs 0.80 V. |
| Fig. S5 | 31 | tR,F 50 vs 500 ns, one TW device, 4.5/−4.8 V, tD 1 µs, tRAW 3 s. (v) 50 ns half 3×10⁸; 500 ns half 2×10⁶. |

### Dataset identities found by comparing plotted coordinates
- Fig. 8 (1 µs) = Fig. 10 (TW) = Fig. S5 (50 ns): the same VT values at the same cycles.
- Fig. S5 (500 ns) = Fig. S3 (bipolar read): all 71 points of S3 agree with S5 within 0.008 V.
- Fig. 7a = Fig. 10 (bulk), not the Fig. 3 data: Fig. 3 has LVT ≈ 0.45 V and HVT ≈ 1.7 V at 10⁴ cycles; Fig. 7a has 1.60 and 1.96 V.

## 4. Methods (pages 21-22)
- Devices: n-type FeFETs, GlobalFoundries 28 nm bulk and triple-well (TW), TiN / Si:HfO2 / SiO2. 300 K. WGFMU.
- "Each investigated measurement configuration was evaluated on at least three devices to verify reproducibility."
- Transfer curves: VD 0.2 V, VG −0.5 V to 1.5-2 V; VT at 10⁻⁷ A; compliance 10⁻⁶ A; MW = HVT − LVT; endurance = cycle count at which MW falls to 50 % of initial; tRAW ≥ 1 s; SS over 10⁻⁸ to 10⁻⁶ A.
- One cycle = one pulse (unipolar) or one positive+negative pair (bipolar).
- Not stated: conditions for Figs 3, 7, S3; tD for Fig. 9; tP for the triangular-pulse figures; body bias or body connection for TW devices; order of measurements on reused devices; replicate results; a numerical endurance table.

## 5. Supplementary material
Supplied in the same PDF (S1-S6). Nothing referred to is missing.

## 6. Data and code availability
"available from the corresponding author upon reasonable request". No code statement.

## 7. Headline claims
| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Extracted endurance depends strongly on cycling conditions, readout and pulse parameters | Abstract | 1 |
| 2 | Bipolar readout can substantially inflate apparent endurance, exceeding 10⁸ | Abstract | 2 |
| 3 | tD reduced by 10⁴ raises endurance by ~10⁴ | Abstract | 2 |
| 4 | Pulse amplitude exerts a strong influence | Abstract | 1 |
| 5 | Non-optimized conditions can accelerate closure or artificially extend endurance | Abstract | 2 |
| 6 | Full transfer curves give a more reliable assessment | Abstract | 1 |
| 7 | Framework separating artifacts from degradation and giving reliable benchmarks | Abstract, Conclusions | 2 |
| 8 | UR closure reveals incomplete switching, not irreversible degradation | p.11, Conclusions | 2 |

## 8. Open questions
- Q-1: Were Figs 8, 10 (TW) and S5 (50 ns) one run (p.14, 18, 31)?
- Q-2: Under what conditions was Fig. S3 measured, given its bipolar trace equals the S5 500 ns trace (p.29, 31)?
- Q-3: Why does the Fig. 7 caption name the Fig. 3 data (p.12)?
- Q-4: In what order were the delays run on the single device of Fig. 8, and how much prior cycling did it carry (p.14)?
- Q-5: Is any condition shown where unipolar and bipolar readout agree (p.3)?
- Q-6: Is the "linear in readings" trend different from linear in log(cycles) (p.13)?
- Q-7: Why do Fig. 5 (BR) and Fig. 9 (−3.5 V, BR) differ by about 10⁵ in endurance (p.10, 16)?
- Q-8: Was recovery of the memory window ever tested on a device closed under unipolar readout?
- Q-9: How were VT values above 2 V (Fig. 3) obtained with a sweep ending at 1.5-2 V; are the 1.96 V plateaus sweep limits (p.12, 30)?
- Q-10: Are Refs. [29] and [43] one work (same DOI, p.24)?
- Q-11: Does the TW device's body connection differ from the bulk device's (p.17)?
