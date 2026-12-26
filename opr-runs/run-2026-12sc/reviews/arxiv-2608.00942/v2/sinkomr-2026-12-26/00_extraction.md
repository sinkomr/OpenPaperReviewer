# Phase 0: Extraction

## 1. Bibliographic header

- Title: Evidence for superconductivity at 190 K in a pressure-overdoped cuprate
- Authors as printed: Alexander C. Mark, Huu T. Do, David Rodriguez, D. Gonzalez Arevalo, Adam Denchfield, Eduardo H. T. Poldi, Daniel P. Phelan, N. K. Man, Russell J. Hemley
- Venue: arXiv (cond-mat.supr-con), preprint; 9 pages, 6 figures; CC BY 4.0
- Identifier: arXiv:2608.00942. Version reviewed: v2 (4 August 2026)
- Publicly available: yes
- Landing page https://arxiv.org/abs/2608.00942v2 opened on 2026-12-26: no withdrawal, correction or other notice shown.

## 2. Abstract (verbatim, from the PDF)

"It is well established that the critical temperature (Tc) of cuprate superconductors can be tuned by pressure. For example, compression decouples the hole doping from chemical doping allowing for overdoped samples far beyond what is possible at ambient pressure. In this work, multiple techniques are used to probe the onset of the Meissner effect at Tc as a function of pressure in Pb0.4Bi1.6Sr2Ca2Cu3O10+δ (Bi-2223) to 60 GPa in different compression environments. Samples compressed under quasihydrostatic conditions exhibit a distinctive non-monotonic pressure dependence of Tc below 25 GPa, in agreement with previous reports. With further increase in pressure Tc climbs continuously to 190 K at 60 GPa. Evidence for critical temperatures exceeding those reported to date for cuprates at ambient and high pressures, the results may be understood in terms of the proposed second superconducting regime at high hole doping."

The arXiv listing's abstract has the same wording.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): schematics of AC, double-modulation and RF set-ups; unit cell.
- Fig. 2 (p. 3): χ′ and χ″ of 20/80 Bi-2223/KCl at 16, 22, 31, 39 GPa, 98 Hz. Arrow Tc (read ±0.3 K): 121.3, 123.4, 130.3, 140.8 K. Second feature (*) at 128 K, 39 GPa; an unmarked one near 135 K at 22 GPa. Inset: 22 GPa raw data with linear baseline. Caption: "a linear background has been subtracted around Tc from all measurements".
- Fig. 3 (p. 4): sideband amplitude, 50/50 mixture, 4.5, 14, 22, 44 GPa. Arrow Tc (±0.5 K): 106.7, 108.7, 108.5, 100.4 K. Inset: 14 GPa raw data with curved dashed baseline.
- Fig. 4a (p. 5): sideband phase angle, 20/80, 43, 50, 55, 60 GPa; "driving frequency of 98 Hz and a modulation frequency of 2450 Hz". Arrow Tc (±1 K): 149.5, 161.7, 184.1, 194.0 K, each at the crossing of two drawn straight lines on a sloping trace. Inset from Chen et al. (17.1 GPa).
- Fig. 4b (p. 5): "Transmitted RF signals", 20/80, 0.1, 25, 48, 60 GPa. Arrow Tc (±1 K): 98.2, 117.4, 144.3, 178.5 K. Caption mentions a "6 GPa dataset" that is not plotted.
- Fig. 5 (p. 6): Tc against pressure. Highest points (±0.5 K): 60 GPa 187 and 175 K; 56 GPa 184 K; 55 GPa 180 and 172 K; 51 GPa 158 K; 43 GPa 149 and 137 K; 39 GPa 140 K. No point at or above 190 K; no point at 48 GPa. Error bars not defined. Inset: 50/50 and literature data.
- Fig. 6 (p. 7): DFT hole doping nH = 0.16, 0.35, 0.42, 0.53 at 0, 15, 30, 51 GPa (read ±0.01); dotted "chemical doping limit" 0.3; Tc trace; schematic Fermi surfaces adapted from refs. [55, 56].
- Eq. 1 (p. 2): I = |Iex| sin(2π fex t) + |Im| sin(2π fm t); sideband fSB = fm − 2fex.
- Eq. 2 (p. 5): Tc/Tc,max = 1 − 82.6 (nH − 0.16)².

## 4. Methods

- Samples (pp. 1-2): solid-state synthesis, Bi1.6Pb0.4Sr2Ca2Cu3O10+δ, δ = 0.16; "near optimal Tc = 109 K [22–24]". CuBe DACs, culets 100-300 µm. Methanol/ethanol below 10 GPa; Bi-2223/KCl 20/80 and 50/50 at higher pressure. Ruby pressure scale; diamond-edge Raman above 30 GPa.
- Lists of samples: abstract, "different compression environments"; methods, methanol/ethanol, 20/80 and 50/50; results, 20/80 and 50/50; conclusion, none named. Data shown: 20/80 (Figs. 2, 4) and 50/50 (Fig. 3). Methanol/ethanol data are mentioned (p. 4) but not identified in any figure. Number of samples and DACs: not stated.
- AC and double modulation (p. 2-3): 48 AWG coils, 12 mm inner diameter, 420 turns, 100 Ω, 40 µH; SRS 860 lock-in.
- RF (p. 3): single-turn transformers, SRS 844, 2.3 MHz.
- Tc criterion (p. 3): "onset of a broad maximum" in |Vmod| and phase deviating from "the near constant background"; calibrated "using ambient-pressure Bi-2223 samples".
- DFT (pp. 3-4): PBE, Quantum ESPRESSO, lattice data of ref. [8]; charge from orbital PDOS of planar Cu and O.
- Not stated: thermometer type and position, temperature sweep direction and rate, how temperature was assigned to each reading, uncertainty of Tc and pressure, how Fig. 4a traces were processed, applied field amplitudes, number of runs per pressure, DFT hole-counting formula.

## 5. Supplementary material

None referred to; no arXiv ancillary files. The data deposit of ref. [67] (Zenodo record 21072112, CC BY 4.0, published 2026-06-30, title "Raw data from “Evidence for enhanced superconductivity in a pressure-overdoped cuprate”") was opened: four .xlsx workbooks read (AC, modulation, RF, 50/50); four .ogwu project files not opened. It is treated as part of the paper's own data.

## 6. Data and code availability

"All data supporting this study has been uploaded to an online repository [67]." No code statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Multiple techniques probe the Meissner onset to 60 GPa | Abstract, Conclusions | 2 |
| H2 | Non-monotonic Tc below 25 GPa, agreeing with earlier reports | Abstract | 2 |
| H3 | Phase data give Tc of about 150-194 K at 43-60 GPa | Fig. 4a | 3 |
| H4 | Tc climbs to 190 K at 60 GPa | Abstract, p. 4, Conclusions | 3 |
| H5 | Highest cuprate Tc reported | Abstract, Introduction | 3 |
| H6 | Second superconducting regime at high hole doping (Lifshitz transition) | Abstract, pp. 6-8 | 3 |

## 8. Open questions

- Q-1 Fig. 5 has no point at 190 K: which measurements give the abstract's value? (pp. 1, 6)
- Q-2 At 60 GPa Fig. 4a gives 194 K and Fig. 4b 178.5 K: how is this consistent with "2-5 K lower"? (pp. 4, 5)
- Q-3 Do |V|(T) traces at 43-60 GPa show the maximum the Tc criterion requires? (p. 3)
- Q-4 Do the plotted temperatures equal the recorded ones? (deposit)
- Q-5 Is the χ″ baseline linear, as the caption says? (p. 3)
- Q-6 Why does the 0.1 GPa RF transition read 98 K for a 109 K sample? (p. 5)
- Q-7 Is the deposit complete for the Fig. 4b and Fig. 5 data? (p. 8)
- Q-8 Do the coil dimensions agree with the quoted R and L? (p. 2)
- Q-9 Which of fex and fm is the low frequency? (pp. 2, 5)
- Q-10 Does ref. [63] use TEM, and ref. [10] concern Bi-2223? (pp. 1, 8)
- Q-11 Are the DFT nH values compatible with Eq. 2 and the measured Tc? (p. 7)

No text addressed to a reviewer or AI system was found.
