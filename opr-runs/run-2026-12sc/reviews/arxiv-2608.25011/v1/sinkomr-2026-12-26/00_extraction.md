# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Aliased noise characterization and mitigation in BICEP Array 150, 220 and 270 GHz time-division multiplexed detectors
- **Authors (as printed):** S. Fatigoni, P. A. R. Ade, Z. Ahmed, M. Amiri, D. Barkats, R. Basu Thakur, D. Beck, C. A. Bischoff, J. J. Bock, V. Buza, B. Cantrall, J. R. Cheshire IV, J. Connors, J. Cornelison, M. Crumrine, A. J. Cukierman, E. Denison, L. Duband, M. A. Echter, M. Eiben, B. D. Elwood, J. P. Filippini, A. Fortes, M. Gao, C. Giannakopoulos, N. Goeckner-Wald, D. C. Goldfinger, S. Gratton, J. A. Grayson, A. Greathouse, P. K. Grimes, M. Halpern, S. Henderson, T. D. Hoang, J. Hubmayr, H. Hui, K. D. Irwin, M. Izquierdo Poza, J. H. Kang, K. S. Karkare, S. Kefeli, J. M. Kovac, C. Kuo, K. Lasko, K. Lau, M. Lautzenhiser, T. Liu, S. C. Mackey, N. Maher, K. G. Megerian, L. Minutolo, L. Moncelsi, Y. Nakato, H. T. Nguyen, R. O'Brient, S. N. Paine, A. Patel, M. A. Petroff, A. R. Polish, T. Prouve, C. Pryke, C. D. Reintsema, T. Romand, M. Salatino, A. Schillaci, B. Schmitt, B. Singari, A. Soliman, T. St. Germaine, A. Steiger, B. Steinbach, R. Sudiwala, K. L. Thompson, C. Tucker, A. D. Turner, C. Vergès, A. G. Vieregg, A. Wandui, A. C. Weber, J. Willmert, W. L. K. Wu, H. Yang, C. Yu, L. Zeng, C. Zhang, S. Zhang
- **Venue:** arXiv preprint, physics.ins-det; listing comment "Submitted to SPIE Astronomical Telescopes + Instrumentation 2026"
- **Identifier and version:** arXiv:2608.25011v1, 25 Aug 2026, 9 pages
- **Public:** yes
- **Notices:** none seen on the abstract page (https://arxiv.org/abs/2608.25011v1); no ancillary files, no journal reference.

## 2. Abstract (verbatim)

"Early observations with the BICEP Array 150 GHz (BA2-150) and 220/270 GHz (BA3-220/270) receivers revealed detector noise equivalent temperatures (NETs) higher than expected, together with substantial detector-to-detector and module-to-module scatter. Noise measurements acquired with multiplexing off and high frequency sampling demonstrate that this excess originates from elevated high-frequency detector noise that aliases into the science band during time-division multiplexing.

We show that the excess high-frequency noise is correlated with anomalously large logarithmic TES transition slopes, α, resulting in elevated electrothermal loop gain and operation near the detector stability boundary. Measurements of α indicate values substantially larger than expected, consistent with the sharper superconducting transitions introduced by the inverted TES fabrication process adopted for BA2-150 and BA3-220/270 detectors.

Operational mitigation strategies were investigated through both increased multiplexing rates and elevated focal-plane operating temperatures. Faster multiplexing reduces aliasing by shifting the multiplexing Nyquist frequency beyond the excess noise roll-off, while elevated bath temperatures reduce TES electrical power and loop gain, improving detector stability and reducing NET by approximately 10%.

These results demonstrate the importance of balancing TES responsivity, electrothermal stability, and multiplexed readout performance in next-generation CMB polarimeters."

The arXiv listing abstract matches.

## 3. Figures, tables, equations

- **Fig. 1 (p. 4):** (a) micrograph of a 270 GHz TES island; (b) two-body thermal model sketch (TES island, "bling", bath; G_int, G0).
- **Fig. 2a (p. 5):** single-detector current-noise ASD, multiplexing off, ~400 kHz, 10 bias points (0, 0, 0.04, 0.11, 0.18, 0.26, 0.36, 0.58, 0.84, 1.0 Rn). Read from the panel at high resolution (log axes, about ±15%): 0.26 Rn ≈ 500-700 pA/√Hz below 5 kHz with a peak ≈ 950 near 15 kHz; 0.36 Rn ≈ 450 at 1 kHz; 0.58 Rn ≈ 280 at 1 kHz; 0.84 Rn ≈ 190 at 1 kHz; 0-0.18 Rn lie on one curve ≈ 140 below 30 Hz falling to ≈ 2; 1.0 Rn ≈ 22.
- **Fig. 2b (p. 5):** one detector at 0.58 Rn. Read values (about ±15%): multiplexing off ≈ 155 pA/√Hz at 3-10 Hz, ≈ 320 at 1 kHz, ≈ 200 at 10 kHz, ≈ 130 at 20 kHz, ≈ 15 at 100 kHz; "13.7 kHz alias noise" ≈ 310 at 3-10 Hz, ≈ 420 at 1-7 kHz; multiplexing on ≈ 330-420 at 3-20 Hz, ≈ 450 at 200 Hz, ≈ 270 at 1 kHz, ≈ 60-90 at 5-7 kHz; "photon noise + phonon noise" line ≈ 73. Frequency axis starts near 2 Hz.
- **Fig. 3 (p. 6):** 13.7 kHz aliased ASD at low frequency (frequency of evaluation not stated) against R (axis labelled "%Rn", values 0-1) for about a dozen detectors (count not stated) at 9 bias values. Peaks: two curves at 0.11 (≈ 300-350); several at 0.26 (≈ 530-1730); several at 0.36 (≈ 730-2880); two at 0.58 (≈ 620, 2090).
- **Fig. 4 (p. 7):** receiver NET normalised to 300 mK. BA150: 1.000 (300 mK), 0.894 (400), 0.944 (425), 0.998 (450). BA220: 1.000, 0.931 (400), 0.963 (450). Legend: "10.6% at 400 mK" (BA150), "6.9% at 400 mK" (BA220). Reading uncertainty ±0.002. No error bars.
- **Eqs. (pp. 3-4):** (1) L = αPe/(G0 Tc); (2) α = dlnR/dlnT; (3) τ = C/G; (4) τ_el = L/(R_L + R0(1+β_I)); (5) β_I = dlnR/dlnI; (6) τ_eff ≃ τ/(1+L); (7) L < γ+1; (8) γ = G_int/G0; (9, p. 7) α = (T/R)dR/dT.
- **Tables:** none.

## 4. Methods

- Detectors: BA2-150 and BA3-220/270, inverted TES process, TDM SQUID readout (pp. 2-3).
- Noise with multiplexing off at ~400 kHz (p. 5). "13.7 kHz alias noise" predicted from multiplexing-off spectra (pp. 5-6).
- α from load curves at a range of focal-plane temperatures, eq. (9) (pp. 6-7).
- SQUID settling-time measurements (pp. 3, 7; mentioned only).
- NET against focal-plane temperature at "the nominal operating resistance" (Fig. 4, p. 7).
- Sample lists: the abstract, introduction and conclusion name the BA2-150 and BA3-220/270 receivers. Figs. 2-3 do not say which receiver, module, band or detectors they show; Fig. 4 shows "BA150" and "BA220" (no 270 GHz label).

**Left unstated:** number and identity of detectors and modules; receiver and band of Figs. 2-3; bath temperature and optical loading of the noise data; how the aliased spectrum was computed (anti-alias filtering, number of folds, any readout filter); calibration of the current scale; the photon and phonon noise model; any NET value; any α value, expected design value or α-against-bias data; T_c, G0, G_int, γ, P_e, L; row length, number of rows and achievable multiplexing rates; settling-time data; how the receiver NET was measured (data span, sky conditions, weighting); uncertainties on anything.

## 5. Supplementary material

None supplied and none referred to; no ancillary files on arXiv.

## 6. Data and code availability

No statement.

## 7. Headline claims (tier)

1. BA2-150 and BA3-220/270 NETs exceed expectations, with large detector and module scatter (abstract 1; p. 2). Tier 1.
2. The excess originates from high-frequency detector noise aliased by TDM (abstract 2; p. 8). Tier 2.
3. Excess high-frequency noise is correlated with anomalously large α (abstract 3). Tier 2.
4. Measured α values are substantially larger than expected (abstract 4; p. 7). Tier 2.
5. The large α raises loop gain and puts detectors near the stability boundary, which is the primary origin of the excess (abstract 3; p. 8). Tier 2.
6. Faster multiplexing reduces aliasing (abstract 6; p. 8). Tier 1.
7. Elevated bath temperature lowers loop gain, improves stability and reduces NET by about 10% (abstract 6; pp. 7-8). Tier 2.

## 8. Open questions

- Q-1: Where are the α measurements? Section 4 gives a method and a conclusion but no figure or number (p. 7).
- Q-2: Why is ref. [8], a poster on titanium TES wafers for the BA4 receiver, cited after the α result (p. 7, p. 9)?
- Q-3: Where are the SQUID settling-time measurements announced on p. 3 and described on p. 7?
- Q-4: Is any spectrum or NET shown at a faster multiplexing rate?
- Q-5: Is "approximately 10% for both" consistent with the 6.9% in Fig. 4 (p. 7)?
- Q-6: Do the two operational strategies "together" give the quoted 10%, when only temperature data are shown (p. 8)?
- Q-7: Over which frequencies does the aliasing prediction agree with the multiplexing-on spectrum (Fig. 2b), and does that include the science band?
- Q-8: Why does the multiplexing-on spectrum roll off above ~500 Hz while the prediction is flat?
- Q-9: The multiplexing-off spectrum at low frequency (≈155) is already above the photon-plus-phonon line (≈73); what is that part?
- Q-10: Where is data on detector stability and reduced scatter at elevated temperature (p. 7)?
- Q-11: What are the uncertainties on Fig. 4, and was 400 mK resolved as the optimum with no point between 300 and 400 mK?
- Q-12: Fig. 3 x-axis says "%Rn" for values 0-1.
