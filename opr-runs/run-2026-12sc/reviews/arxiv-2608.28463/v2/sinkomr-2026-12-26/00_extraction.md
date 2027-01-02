# Phase 0: Extraction

## 1. Bibliographic header

- Title: Fabrication-free assessment of microwave losses in germanium-based dielectrics and superconductors
- Authors as printed: Haoran Lu, Kushagra Aggarwal, Xiangqin Wang, Pauline Drexler, Daniel Tong, Maciej W. Olszewski, Anand Ithepalli, Lingda Kong, Debdeep Jena, Peter L. McMahon, David A. Muller, Dominique Bougeard, Valla Fatemi
- Server and identifier: arXiv:2608.28463v2 [quant-ph], 25 Sep 2026 (v1 28 Aug 2026). Public, CC BY 4.0.
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2608.28463v2): no withdrawal or correction comment, no journal reference.
- Scope: experimental (new resonator, STEM-EELS, XPS and transport measurements). In scope for this batch.

## 2. Abstract (verbatim, from the listing; the PDF matches)

"We present a flip-chip-based sensing scheme to measure effective microwave losses associated with target materials for quantum technologies, without requiring any device fabrication on the material under test. Using this approach, we quantify the microwave losses of a strain-engineered Ge/SiGe quantum well heterostructure and investigate losses arising from its Ge substrate and intermediate layers. The quality factors of the fabricated microwave resonators agree with the losses of dielectric materials independently extracted from flip-chip sensing measurements. We further study the superconductor platinum silicon germanide (PtSiGe) prepared by thermal reaction with a deposited Pt film, finding high microwave losses that limit the suitability of the films studied here as the sole superconductor for high-quality resonator applications. By coating Pt with Nb prior to the reaction, we observe a substantial reduction in microwave loss and a nearly three-fold enhancement of the transport critical temperature. The temperature dependence of the microwave loss is consistent with gap inhomogeneity in both superconducting films. These results identify constraints on material choices, provide design guidance for microwave circuits on planar Ge heterostructures, and demonstrate a fast-turnaround testing method for new materials for superconducting quantum circuits."

## 3. Figures, tables, equations (values in units of 1e-6 unless said)

- Eq. (1), p. 2: participation ratio. Fig. 1, p. 2: sensing scheme and participation against SU-8 height. Text: pr_material = 2.62 % at 4 um; detectable loss tangent 20 to 1000; 26 % of target field energy in top 2 um.
- Fig. 2, p. 4: (a) sensor loss per resonator, boxes; vacuum median 1.5; (b) material loss: Ge 199±40, QW etched 197±29, on-chip 222±20, QW as-grown 678±457, QW HF 102±54, Ge HF 82±51; (c, d) loss against photon number.
- Fig. 3, p. 5: STEM-ADF and EELS; (e) R(T), Tc 0.54 K and 1.5 K (Nb-PtSiGe transition spans about 1.5 to 1.85 K, ±0.05 K read from panel); (f) RRR 1.82 and 1.59.
- Fig. 4, p. 7: (a) film losses per resonator: Nb/Si, Nb/Ge, PtSiGe (six points, about 34 to 490), BOE (four), aged PtSiGe (one point, about 740), Nb-PtSiGe (seven), aged Nb-PtSiGe (three). (b) high-power loss at 15, 30, 42, 53, 58 mK; PtSiGe about 580, 550, 580, 800, 1000 (±20, left axis); Nb-PtSiGe about 13, 14, 26, 107, 161 (±5, right axis). Stated fit parameters A_QP = 0.1, 1/Q_other = 550 and 14.3, f_r = 7.3 and 4.7 GHz, Tc_RF 0.30 and 0.33 K.
- Fig. 5, p. 10, Eq. (D1), (D2), (E1): frequency shift against kinetic inductance. L_K flip-chip: NbN 6.9±1.1, PtSiGe 3.8±0.2, Nb-PtSiGe 3.0±0.2 pH/sq; transport estimates (App. E): 7.7, 6.1, 5.6.
- Eq. (F1), (F2), Figs. 6 to 8, pp. 10-12: participation simulations; MA participation of target 4.3e-6 (1 nm, eps_r 10); heterostructure 1.15 um holds 18 % of target field energy.
- Fig. 9, p. 12: Nb/Si baseline, LP 1.5±1.0, HP 0.48±0.28. Fig. 10, p. 13: high-power film losses. Eq. (G1), (G2): required MA loss tangent 14.8±2.3, 36.4±32.8, 2.72±0.52.
- Fig. 11, p. 17: wiring. Table I, II, p. 14: XPS. Table III, p. 15: literature compendium.

## 4. Methods (as stated)

- Sensor: Ta (100 nm, Nb seed) on Si, eight quarter-wave CPW resonators, 6 um centre, 12 um gap, SU-8 pillars 4 um; pogo pins; 10 mK unless stated; two Bluefors fridges; diameter-correction fits.
- Dielectric samples (Sec. III A): commercial epi-ready Ge; as-grown QW heterostructure (1.5 nm Si cap, 66 nm SiGe, 15 nm Ge QW, 370 nm SiGe, 520 nm graded, 180 nm Ge buffer); "QW etched" (RIE, QW removed); HF-treated versions (5 % HF, 30 s). App. B 5 names "the Ge bare substrate and the SiGe virtual layer substrate" as HF-treated; the text and figure labels say the QW heterostructure was HF-treated.
- On-chip check: one Nb coplanar-strip resonator design on the etched heterostructure, 15 s BOE before Nb sputtering, Cl-based etch.
- Films (abstract, results, App. B): PtSiGe (60 nm Pt, 400 C, 9 min), Nb-PtSiGe (60 nm Pt / about 40 nm Nb), BOE-treated PtSiGe (1 min), aged versions of both (2 months); calibration films 60 nm Nb on Si and on Ge; delta-NbN 50 nm.
- Statistics: "average" of points with n<10 (LP) and of the two highest-photon points with n<1e7 (HP); uncertainty from standard deviations of target and baseline.
- Unstated: number of chips per condition, rule for missing resonators, whether box lines are medians, how the temperature-sweep parameters were obtained, number of on-chip resonators.

## 5. Supplementary material

Appendices A to K are in the PDF. No arXiv ancillary files. A public dataset and plotting notebook are deposited at doi:10.5281/zenodo.22964967 and were opened in this run (CSV tables, temperature tables, notebook). The sheet-resistance estimate promised for App. G 2 is not in the PDF.

## 6. Data and code availability

"All data generated and code used in this work are available at: 10.5281/zenodo.22964967." (p. 8)

## 7. Headline claims

1. A-01 fabrication-free flip-chip sensing (abstract), tier 2.
2. B-01 loss tangents of Ge and etched heterostructure (abstract, Sec. III A), tier 2.
3. B-03 buffer and interfaces not different from bulk Ge (abstract, intro, Sec. IV), tier 2.
4. B-05 on-chip resonator agrees with flip-chip (abstract), tier 2.
5. D-01 PtSiGe high loss (abstract), tier 2.
6. D-06 Nb coating reduces loss (abstract), tier 1.
7. C-06 nearly three-fold higher Tc (abstract), tier 1.
8. E-02 temperature dependence consistent with gap inhomogeneity (abstract), tier 2.
9. F-01 design guidance and fast-turnaround method (abstract), tier 1.

## 8. Open questions

- Q-1 How many independent resonators and chips are behind the on-chip value 208±19? (p. 3-4)
- Q-2 Do the on-chip and flip-chip samples share surface treatment, given the 15 s BOE before Nb sputtering? (p. 9)
- Q-3 Which resonator and film do the temperature sweeps in Fig. 4(b) come from, given that the PtSiGe values (about 550) are far above the as-grown high-power loss (157)? (p. 6-7)
- Q-4 Were A_QP, Tc and 1/Q_other fitted or set, and is A_QP = 0.1 physical? (p. 6)
- Q-5 How tightly do the data bound the loss of a layer holding 18 % of the target field energy? (p. 12)
- Q-6 Why do the flip-chip kinetic inductances of the Pt films differ from the transport estimates by 40 to 46 %? (p. 10)
- Q-7 How many resonators are behind the aged PtSiGe value, and what is its ±112? (p. 6-7)
- Q-8 Where is the sheet-resistance estimate announced for App. G 2? (p. 6, 13)
- Q-9 Are the quoted central values means or medians? (p. 3-4)
- Q-10 Was the HF-treated heterostructure sample the as-grown stack or the etched virtual layer (text against App. B 5)? (p. 4, 9)
- Q-11 Is the 0.01e-6 silicon value in [36] for float-zone silicon? (p. 3)
