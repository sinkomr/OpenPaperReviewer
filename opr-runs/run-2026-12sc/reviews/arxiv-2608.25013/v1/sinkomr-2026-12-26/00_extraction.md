# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Advanced Time-Division Multiplexed Readout Chain for the BICEP Array 90/150 GHz Receiver
- **Authors as printed:** B. Cantrall, P. A. R. Ade, Z. Ahmed, M. Amiri, D. Barkats, R. Basu Thakur, C. A. Bischoff, D. Beck, J. J. Bock, V. Buza, J. R. Cheshire IV, J. Connors, J. Cornelison, M. Crumrine, A. J. Cukierman, E. Denison, W.B. Doriese, L. Duband, M. Durkin, M. A. Echter, M. Eiben, B. D. Elwood, S. Fatigoni, J. P. Filippini, A. Fortes, J. Gard, M. Gao, C. Giannakopoulos, N. Goeckner-Wald, D. C. Goldfinger, S. Gratton, J. A. Grayson, A. Greathouse, P. K. Grimes, G. Haller, M. Halpern, S. Henderson, T. D. Hoang, J. Hubmayr, H. Hui, K. D. Irwin, M. Izquierdo Poza, J. H. Kang, K. S. Karkare, S. Kefeli, J. M. Kovac, C. Kuo, K. Lasko, K. Lau, M. Lautzenhiser, T. Liu, S. C. Mackey, N. Maher, K. G. Megerian, L. Minutolo, L. Moncelsi, Y. Nakato, H. T. Nguyen, R. O'Brient, S. N. Paine, A. Patel, M. A. Petroff, A. R. Polish, T. Prouve, C. Pryke, C. D. Reintsema, T. Romand, M. Salatino, L. Sapozhnikov, A. Schillaci, B. Schmitt, R. Shi, B. Singari, A. Soliman, T. St. Germaine, A. Steiger, B. Steinbach, R. Sudiwala, K. L. Thompson, C. Tucker, A. D. Turner, C. Vergès, A. G. Vieregg, A. Wandui, A. C. Weber, J. Willmert, W. L. K. Wu, H. Yang, C. Yu, L. Zeng, C. Zhang, S. Zhang
- **Venue:** arXiv preprint (astro-ph.IM); the listing comment says "8 pages, 5 figures, SPIE conference proceedings"
- **Identifier and version:** arXiv:2608.25013v1, submitted 25 Aug 2026
- **Publicly available:** yes
- **Notices:** the abstract page (https://arxiv.org/abs/2608.25013v1, read 2026-12-26) shows a single version, no withdrawal, no journal reference, no DOI and no ancillary files.

## 2. Abstract (verbatim, p. 2)

"This work presents the current performance of the advanced time-division multiplexed (TDM) readout chain for the BICEP Array 90/150 GHz receiver. BA4-90/150, scheduled for deployment to the South Pole in 2026–27, will use photon-noise-limited, feedhorn-coupled transition edge sensor detectors and an upgraded DC SQUID-based TDM system to map the cosmic microwave background. This new TDM system mitigates readout-induced systematics that are beginning to emerge above the noise floor of the most sensitive maps produced by the BICEP collaboration. Improvements include faster, fully differential SQUID designs, higher TES signal amplification, reduced crosstalk, and hierarchical row-addressing that reduces wiring required for row switching. Measurements made through legacy single-ended warm readout electronics show the upgraded cryogenic readout chain performs as well as or better than the TDM system currently fielded on the BICEP experiment. New warm electronics currently in development at SLAC National Accelerator Laboratory will provide matched fully differential circuits and higher bandwidth, reducing RF susceptibility and aliased noise contributions. On-sky demonstration of this technology will establish a new low-noise, high-bandwidth TDM architecture for future CMB observatories."

## 3. Figures and tables

No tables and no numbered equations.

- **Fig. 1 (p. 3):** raw row-switching transients of one mux21 channel (50 MHz sampling) and their median. Title: t_sett = 0.8 +0.07/−0.04 µs. Row dwell 2.4 µs. Median trace minimum ≈ −1100 ADU at 0.40 µs; at the t_sett line (0.80 µs) ≈ −50 ± 15 ADU; late-time level ≈ −10 ± 15 ADU (read from the 300 dpi crop).
- **Fig. 2 (p. 4):** t_sett per component for "Current" and mux21 chips 0–6. Large markers (medians): Current 1.19; chips 1.06, 1.06, 0.98, 1.08, 0.98, 1.095, 1.10 µs (±0.005, read from the embedded image). 16th–84th percentile bars: Current ≈ 1.01–1.23; chips lie between ≈ 0.80 and 1.26 µs. Single points span 0.64–1.41 µs. Values appear quantised in 0.02 µs steps (one 50 MHz sample).
- **Fig. 3 (p. 4):** SQ1 feedback time streams of a shorted target channel and its time-forward neighbour at t_row = 1.78 µs; 0.5 Hz square wave. Target levels ≈ +1.62 and −1.38 µA (3.0 µA peak to peak); neighbour ≈ ±0.0006 µA (≈ 0.0012 ± 0.0002 µA peak to peak), with sign opposite to the target.
- **Fig. 4 (p. 5):** time-forward crosstalk against t_row, median with 16th–84th percentiles. Nearest neighbour (NN), ±0.003 % reading: 1.18 µs 0.175 % (0.053–0.285); 1.38 0.085 (0.040–0.128); 1.58 0.033 (0.006–0.052); 1.78 0.038 (0.021–0.058); 1.98 0.022; 2.18 0.020; 2.38 0.0135. Next-nearest: 0.030 % at 1.18 µs falling to 0.0025 %. Dashed line at 1.24 µs.
- **Fig. 5 (p. 5):** SSA modulation curves. Legend V_mod: single-ended 8.0, differential 2x3 6.5, differential 3x2 9.9 mV. Feedback-current period ≈ 35.3 µA (single-ended), ≈ 38.1 µA (differential). Peak |dV/dI| digitised from the curves (± about 5 %): 0.75, 0.67, 1.01 mV/µA.

## 4. Methods

As stated:
- Devices: a mux21 readout-only module without detector wafer; 7 row-select subgroups (chips) in Fig. 2 (p. 3–4).
- Warm electronics: legacy single-ended MCE (p. 3); single-ended SSAs for the settling-time data (p. 4).
- Settling: 50 MHz raw traces, t_row = 2.4 µs (Fig. 1); median and 16th/84th percentiles.
- Crosstalk: TES input coil of one row in a chip shorted, others open; 0.5 Hz square wave on the TES bias line; shorted row stepped through the multiplexing order; amplitude in time-forward NN and NNN channels; t_row 1.18–2.38 µs (p. 4–5).
- Minimal t_row = median settling time + 0.2 µs = 1.24 µs (p. 5).
- SSA: modulation curves of single-ended, 2x3 and 3x2 devices (p. 5–6).

Lists of samples: the abstract and conclusions name no devices; Sec. 2 names "a readout-only module"; Sec. 2.1 and Fig. 2 give "7 row select subgroups (chips)" and "the current TDM system".

Left unstated: the settling criterion (threshold or fit) that defines t_sett; which device, chain and conditions the "Current" data come from; number of components, columns and channels behind each point; whether crosstalk data include all seven chips; the multiplexing factor used in each measurement; SQUID bias conditions; temperature of the measurements; how the differential SSAs were biased and read out; how many SSA devices were measured; any noise measurement.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | The new TDM system mitigates readout-induced systematics | Abstract, Sec. 3 | 2 |
| 2 | Higher TES signal amplification | Abstract | 2 |
| 3 | The upgraded cryogenic chain performs as well as or better than the fielded system | Abstract | 2 |
| 4 | 10 % reduction in median settling time | Sec. 2.1, 3 | 2 |
| 5 | This demonstrates increased bandwidth through faster SQUID designs | Abstract, Sec. 3 | 2 |
| 6 | Crosstalk an order of magnitude below BICEP3 at equivalent row dwell | Sec. 2.2, 3 | 2 |
| 7 | Hierarchical row addressing reduces row-switching wiring | Abstract, Sec. 2 | 1 |
| 8 | First operation of fully differential SSAs | Sec. 2.3, 3 | 2 |

## 8. Open questions

- Q-1 What threshold or fit defines t_sett? (p. 3)
- Q-2 Why is the "representative channel" at 0.8 µs when the Fig. 2 medians are 0.98–1.10 µs? (p. 3–4)
- Q-3 Which hardware and settings produced the "Current" points? (p. 4)
- Q-4 What t_row did BICEP3 use, and does the 0.3 % figure measure the same quantity as Fig. 4? (p. 5)
- Q-5 Where is the noise performance behind "as well as or better than" and "low-noise"? (p. 2, 6)
- Q-6 Which SSA was in the chain for the crosstalk data? (p. 4–5)
- Q-7 What bandwidth measurement supports the statements on 2x3 against 3x2? (p. 5–6)
- Q-8 Is the settling time constant set by the SQ1 input coil, as written? (p. 4)
- Q-9 Why is the neighbour signal in Fig. 3 opposite in sign to the target? (p. 4)
