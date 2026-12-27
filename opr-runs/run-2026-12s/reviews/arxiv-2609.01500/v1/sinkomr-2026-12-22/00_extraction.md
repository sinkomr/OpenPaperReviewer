# 00 Extraction

## 1. Bibliographic header

- Title: A relational fabrication-to-modeling database for memristor devices
- Authors (as printed): Lai Gan, Guoyang Huang, Deepika Yadav, Spyros Stathopoulos, Ben D. Rowlinson, Themis Prodromakis
- Server: arXiv, cond-mat.mtrl-sci; arXiv:2609.01500v1, 1 Sep 2026; 46 pages; public
- Landing page https://arxiv.org/abs/2609.01500v1 : no correction, concern or retraction notice seen.

## 2. Abstract (PDF)

Resistive random access memory (RRAM) devices, also known as memristors, are highly dependent on fabrication, location on the wafer, and measurement protocols. However, openly available large-scale memristor datasets remain scarce, particularly those that combine experimental metadata with electrical measurements and preserve explicit links across the experimental workflow. Here, we present a comprehensive relational database of automated electrical characterization data from oxide-based memristors. The database links 6,190 memristor devices across TiN/HfOx Ny /TiN, Pt/TiOx /AlOy /Pt, and Pt/TiOx /Pt stacks to 161,006 validated experiments and over 169 million electrical point records. It integrates fabrication, wafer mapping, electrical characterization, and modeling to describe electroforming, current-voltage non-linearity, memory windows (Roff /Ron ), switching dynamics, and short-term volatility. Released as a normalized and indexed SQLite database with schema documentation, graphical user interfaces, and examples of empirical modeling, this resource supports provenance-aware querying, statistical analysis, and data-driven applications for the development of future memristor technologies.

The arXiv listing writes the first stack as TiN/HfOx/TiN; the PDF writes TiN/HfOxNy/TiN.

## 3. Figures and tables

- Fig. 1 (p. 2): SIPOC pipeline: fabrication, wafer mapping, characterization, modeling.
- Fig. 2 (p. 5): radar plots of storage benchmark, 1e6, 5e6, 1e7 points; "1 table" vs "9 tables".
- Fig. 3 (p. 6): table groups and granularity.
- Fig. 4 (p. 7): (a,b) Spearman heat map of 46 features (axis 0-45) and dendrogram; (c) forming voltage histograms, N = 2557, 289, 1044; (d) log10 b, N = 17253, 6960, 8327, discrete spikes below -0.68 and an abrupt edge there; (e) median Roff/Ron vs Vmax, higher-b; (f) median |dRsw| vs voltage; (g) same axes label "Switching magnitude |dRsw|" but values equal Fig. S20 (volatility).
- Fig. 5 (p. 8): raw-data GUI; resistance trace reaching log10 R about 11; database path Database_NEW_V2.db.
- Fig. 6 (p. 9): switching-rate fit GUI; R2 POS 0.0153, NEG 0.0567; RMSE 2.27e4, 2.48e4 Ohm/s; window_n=15.
- Table S1 (p. 12): stacks D1-D3; HfOxNy 10 nm ALD "thermal", 250 C; TiOx/AlOy 24/4 nm; TiOx 25 nm.
- Fig. S2 (p. 15): attached recipe "Three-step-ALD 250_HfOxNy TDMAHf + H2O + N2 plasma.txt". Fig. S3 (p. 16): ALD editor.
- Fig. S4 (p. 17): record-count heat maps.
- Fig. S5 (p. 20): forming example; caption "Pulses are 100 us in duration with 10 ms intervals."
- Figs. S6, S7 (pp. 22-24): sinh fits, Roff/Ron extraction.
- Figs. S8, S9 (pp. 25-27): switching and volatility sequences; S8(c) rate = dR / pulse width.
- Fig. S10 (p. 28): code tree; R2 vs Rstate is a step at about 4.73e7 Ohm (99.4% >= 0.95 below, 96.3% < 0.5 above).
- Table S2 (p. 29): EF classes, HfOxNy/TiOxAlOy/TiOx: UNCERTAIN 1723/3995/2242; NoEF 12727/34844/14598; NeEF 460/104/737; PoEF 2097/185/307; EF 31867/13784/12106; OTHER 68/187/100.
- Figs. S11, S12 (pp. 29-30): forming voltage (positive/negative counts 2107/450, 186/103, 309/735) and pre-forming R (medians 2.42, 1.10, 5.22 MOhm).
- Fig. S13 (p. 31): success rate vs area; n = 408, 364, 548 (HfOxNy); 514, 551, 659 (TiOx/AlOy); 471, 551, 553 (TiOx).
- Fig. S14 (p. 32): sinh a, b histograms; median log10 b 0.405, -0.068, -0.742.
- Figs. S15, S16 (pp. 33-34): Roff/Ron distributions.
- Figs. S17-S21 (pp. 35-38): |dRsw|, |dRvol| and their ratio; segments 86,148 / 13,056 / 21,060 in both.
- Table S3 (p. 40): key to the 46 feature numbers.
- Eq. 1 I = a sinh(bV); S1, S2 expansions; S3 stretched exponential; S4, S5 end minus start.

## 4. Methods

- Samples: three stacks on 150 mm Si wafers, 192 dies x 9 sub-dies x 32 devices, three areas in Fig. S13 (10, 20, 40 um sides; the text of S2 refers to nine areas). Abstract: 6,190 devices; 161,006 experiments; >169 million points.
- Instruments: MPI SENTIO prober; ArC ONE with 32x32 probe card.
- Protocol: 20 experiments: 10 CurveTracer sweeps +/-3.0 to 7.5 V, 10 uA compliance; 6 sweeps +/-0.5 to 3.0 V, no compliance; 4 ParameterFit / ParameterFit_interRetention, 10, 50, 100, 500 us, 200 pulses, read 0.5 V.
- Processing: validation filters (192,176 -> 189,106 -> 178,542 -> 161,006); sinh fit at |V| <= 0.5 V; R2 codes; Roff/Ron at 0.2 V from fit; 10-point means.
- Benchmark: synthetic data, one laptop.
- Unstated: number of wafers per stack; instrument range, noise floor, calibration; threshold for "physically invalid" values; how shorted or open devices are treated; which devices got PF vs PF-IR; benchmark repeats.

## 5. Supplementary material

Supplied in the same PDF (S1-S6). No ancillary files seen on the listing.

## 6. Data and code availability

Zenodo DOI 10.5281/zenodo.19390197, "currently under restricted access"; code at github.com/aprilaihub/STARS_GUI. Neither was opened: zenodo.org is blocked by this session's network settings, the DOI is not registered at doi.org on 2026-12-22, and access to the code repository was not permitted in this run.

## 7. Headline claims

A-01 (counts, tier 2), A-02 (release, tier 1), A-03 (scope, tier 1), C-03 (forming voltages, tier 2), D-02 (non-linearity, tier 2), D-04 (memory window, tier 2), E-04 (switching, tier 1), E-05 (volatility, tier 2), F-01 (scarcity, tier 2), F-02 (querying, tier 1), F-04 (modeling example, tier 2).

## 8. Open questions

- Q-1 Can the database be obtained? (p. 10)
- Q-2 Does Table S3 match the axis of Fig. 4(a)? (pp. 7, 40)
- Q-3 Is the R2 code a resistance threshold? (p. 28)
- Q-4 Are linear branches with Roff/Ron near 1 shorted devices? (pp. 32-34)
- Q-5 How many devices are excluded from Fig. S13? (p. 31)
- Q-6 Why do forming-voltage signs differ from the NeEF/PoEF counts? (p. 29)
- Q-7 Are 100 us and 50 ms consistent pulse timings? (pp. 19, 20)
- Q-8 Is ALD thermal or N2 plasma? (pp. 12, 15)
- Q-9 Why do two different filters give identical segment counts? (pp. 35, 37)
- Q-10 What is the noise floor for |dR|? (p. 37)
- Q-11 How does "several hundred GiB" follow? (p. 5)
- Q-12 Is the switching rate divided by one pulse width or the window duration? (p. 25)

No text addressed to a reviewer or an AI system was seen.
