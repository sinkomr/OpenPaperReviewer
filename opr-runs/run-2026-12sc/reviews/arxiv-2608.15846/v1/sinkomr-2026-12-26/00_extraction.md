# Phase 0: Extraction

## 1. Bibliographic header

- Title: Morphology-Guided Deterministic Fabrication of Low-Noise High-Temperature Superconducting Quantum Interference Devices
- Authors (as printed): Bingke Xiang, Wanjuan Tang, Shiqun Liu, Lingtong Hou, Geming Zhang, Yibo Wang, Ruonan Wang, Zhiqiang Cao, Jiaqi Wei, Xueshen Wang, Xueying Zhang, Xiaoyang Lin
- Server: arXiv, cond-mat.mes-hall. Identifier arXiv:2608.15846. Version reviewed: v1 (16 Aug 2026). Publicly available: yes. 12 pages.
- Notices: the arXiv abstract page shows one version, no withdrawal comment, no ancillary files (checked 2026-12-26).
- Text addressed to a reviewer or AI system: none found.

## 2. Abstract (verbatim)

"Reproducible bicrystal high-temperature superconducting quantum interference devices remain limited by local variability along the grain boundaries that form the Josephson junctions. Here, we develop a site-selective fabrication workflow in which atomic force microscopy maps the intended junction region before lithography, quantifies an apparent grain-boundary width, rejects pore-rich segments, and writes a nearby registration mark for site-specific pattern alignment. The apparent grain-boundary width provides a practical morphology metric, with narrower regions consistently yielding larger critical currents and characteristic voltages. Iterative optimization within this workflow further improves junction and device performance, reaching a liquid-nitrogen-temperature field-noise level of 40 fT Hz^-1/2. This strategy turns local grain-boundary heterogeneity from an uncontrolled source of variability into a basis for site-selective fabrication, providing a route towards scalable manufacturing of low-noise HTS SQUIDs with high uniformity."

The listing abstract matches.

## 3. Figures and tables (no tables, no numbered equations)

- Fig. 1 (p. 9): schematic of GB width variation and pores (a), AFM-written mark (b), dc SQUID loop placed over the selected segment (c). No data. No pickup loop drawn.
- Fig. 2 (p. 10): AFM topographs of a pore-rich GB (a; height -1.22 to 1.03 nm), a GB without resolved pores (b; -1.07 to 0.85 nm), a mark (c; -13.30 to 79.50 nm; the GB is not visible at this scale). (d) Curves titled "Aligned AFM Gaussian fits" for L1-L5 and their FWHM with standard errors: L5 105 ± 4, L3 113 ± 4, L4 121 ± 5, L1 134 ± 5, L2 (pore) 158 ± 4 nm (read from the panel, about ±1 nm reading uncertainty). Scale bar 1 um; the visible pores in (a) are about 0.3-0.55 um across.
- Fig. 3 (p. 11): (a) I-V of junctions D1-D5, ±200 uA. (b-d) Ic, Rn, IcRn against wAFM. Read values (D3, D1, D5, D4, D2): wAFM 48, 56, 76, 84, 98 nm (±2-3 nm); Ic 138, 117, 89, 46, 32 uA; Rn 0.452, 0.480, 0.492, 0.412, 0.312 ohm; IcRn 63, 56, 44, 19, 10 uV.
- Fig. 4 (p. 12): (a) normalized R(T), J1-J3, offset, 77-95 K; main transitions near 88, 87, 86.5 K (±0.5 K). (b) normalized RSJ-fit Ic(B), J1-J3, offset, ±11.5 G; first minima near ±3.5, ±4.8, ±5.5 G (±0.5 G). (c, d) flux noise of SQUIDs S1-S5, DC and AC bias, 10 Hz-1.6 kHz. Dashed line 100 fT/rtHz sits at 17 uPhi0/rtHz. S1 AC: about 7 uPhi0/rtHz (about 41 fT) above about 40 Hz; about 115 uPhi0/rtHz near 10 Hz. S1 DC: about 8.5 uPhi0/rtHz at 1 kHz. At 100 Hz (S1..S5) DC about 27, 70, 35, 45, 48; AC about 7.3, 28, 16, 16, 32 uPhi0/rtHz (±15%). S5 at 1 kHz: DC about 23, AC about 31.

Values stated in text: "narrow continuous segment of roughly 60-70 nm, an ordinary boundary segment near 100 nm, a laterally wider segment about 130 nm, and a pore-like depression around 160 nm" (p. 3, on Fig. 2d). wAFM 40 to 100 nm; Ic 140 to 31 uA; Rn 0.31-0.49 ohm; IcRn 0.063 to 0.010 mV (p. 4). Screening bands: below 60, 60-80, 90-100 nm (p. 4). 40 fT/rtHz (p. 5).

## 4. Methods

- AFM before patterning; GB width wAFM = FWHM of "the resulting profile" (pp. 2-3); Gaussian fit appears only in the Fig. 2d title.
- AFM-written mark as coordinate reference; "standard microfabrication procedures" (p. 3).
- Measurements: I-V, R(T), Ic(B) by RSJ fits, noise under dc and ac bias at liquid-nitrogen temperature (p. 3).
- Sample lists. Abstract: none. Methods: "Bicrystal substrates and HTS films"; no count. Results: "Five bicrystal Josephson junctions" D1-D5 (Fig. 3); "junctions J1-J3" (Fig. 4a,b); "five bicrystal SQUIDs (S1-S5)" (Fig. 4c,d); profiles L1-L5 (Fig. 2). Conclusions: none. No mapping among L, D, J and S is given.
- Unstated: film material (YBCO appears only in a citation context, p. 5), film thickness and growth; substrate and misorientation angle; junction widths; AFM instrument, tip radius, mode, pixel size, levelling and filtering; profile averaging and fit; how the mark is written; lithography and alignment tolerance; SQUID inductance, loop and pickup-loop geometry, effective area or field calibration; readout electronics, ac-bias frequency and scheme; shielding, measurement temperature; how Rn and Ic were extracted; what "iterative optimization" consisted of; the widths of the sites used for S1-S5 (the Methods, pp. 2-3, say SQUIDs were fabricated after AFM inspection).

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

"The data and analysis code supporting this study are available from the corresponding author upon reasonable request."

## 7. Headline claims

1. Workflow maps, quantifies width, rejects pore-rich segments and writes a mark (Abstract). Tier 1.
2. AFM reveals substantial heterogeneity along nominally identical boundaries (Conclusions). Tier 1.
3. wAFM is a practical metric to rank sites (Abstract, Conclusions). Tier 2.
4. Narrower regions consistently give larger Ic and IcRn (Abstract). Tier 2.
5. Iterative optimization improves junction and device performance (Abstract). Tier 2.
6. 40 fT/rtHz at liquid-nitrogen temperature (Abstract, p. 5). Tier 2.
7. Preferred sites are selected and transferred into fabrication (Abstract, Conclusions). Tier 2.
8. Refinement yields high-quality junctions and low-noise SQUIDs (Conclusions). Tier 2.
9. A route to scalable manufacturing with high uniformity (Abstract, Conclusions). Tier 2.

## 8. Open questions

- Q-1: Why does the text give 60-70 nm for the narrow segment when every Fig. 2d width is 105 nm or more? (pp. 3, 10)
- Q-2: Do the Fig. 3 widths (48-98 nm) and Fig. 2 widths (105-158 nm) share a tip, pixel size and fit procedure? (pp. 10, 11)
- Q-3: Do the Fig. 3c Rn values follow from the Fig. 3a curves? (p. 11)
- Q-4: What are the junction widths of D1-D5? (p. 4)
- Q-5: Where are the data for "iterative optimization"? (p. 1)
- Q-6: At what frequency is 40 fT/rtHz quoted, and with what effective area? (p. 5)
- Q-7: Were S1-S5 made at AFM-selected sites, and what are their widths? (p. 5)
- Q-8: How far from the boundary is the mark, and how accurately was lithography registered? (pp. 3, 10)
- Q-9: Is a junction on a pore-like defect measured anywhere? (p. 6)
- Q-10: Are the SQUID dimensions consistent with a field noise of tens of fT? (pp. 9, 12)
- Q-11: Which of references 26-32 are comparable devices at 77 K? (p. 5)
