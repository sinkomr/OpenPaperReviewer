# Phase 0: Extraction

## 1. Bibliographic header
- **Title:** All-Optical Physical Reservoir Computing Across Nine Decades of Time Enabled by Hybrid Perovskite Opto-Ionics
- **Authors:** Philipp Kollenz, Lissy Phung, Moritz Lang, Felix Deschler
- **Server / id:** arXiv:2612.17082v1 [cond-mat.mtrl-sci], submitted 10 Dec 2026; publicly available.
- **Notices:** none on the arXiv abstract page (opened this run). No ancillary files. No published version found.
- **Length:** 27 pages: main text pp. 1-21, Supporting Information pp. 22-27 (Figs. S1-S6).

## 2. Abstract (verbatim, p. 1; the arXiv listing gives the same text)
"Metal-halide perovskite photoluminescence intensities depend on excitation history, a consequence of opto-ionic processes that are often regarded as instabilities. Here, we show that this history dependence can support full all-optical reservoir computing across an exceptionally wide temporal range. Using a perovskite microcrystal polymer composite as substrate, carrier trapping, defect screening and ionic migration jointly produce photoluminescence dynamics spanning nine orders of magnitude in time, a far broader range than previously reported for physical reservoirs. We describe the reservoir dynamics with a phenomenological model of parallel linear filters followed by a static nonlinearity, and find high-order interactions beyond first- and second-order expansions. The system offers 3.5 bits of transient memory from 10 Hz to 1 MHz and solves the NARMA2 task with an error below 7×10⁻² between 1 - 1000 Hz. Using our model as a digital twin for reservoir evolution, we demonstrate input encoding optimization on benchmark data for spoken-digit recognition, achieving 83% accuracy. Our all-optical inexpensive hardware with exceptional memory bandwidth, together with a full digital model for rapid implementation on any data set, unlocks excited state reservoirs for neuromorphic edge computing."

## 3. Figures and tables (no tables, no numbered equations)
- **Fig. 1 (p. 5):** device schematic; process timescale bars (electronic ns-µs, defect µs-s, ionic s-h). 400 nm LED; 330 µm × 330 µm spot, 1.1 mW, 1.0 W/cm² (p. 3).
- **Fig. 2 (p. 7):** A paired-pulse protocol. B second-pulse transients; colour bar "Pulse delay (µs)", 10⁴ µs curve highest (peak ≈1.09), 10⁰ lowest. C mean PL of second pulse vs delay and pulse length, ≈0.94-1.09. E 4-bit read transients, ≈0.97-1.08. F memory depth vs bit rate, 11 points, ≈3.42 (10⁶ bit/s) to ≈4.75 (10⁵), ±0.03 reading. G feature space, 1-5 bits.
- **Fig. 3 (p. 10):** panels A-G. A RTN segment, B EWMA features, C 60 h data and 90/10 split, D predicted vs measured for linear, quadratic, XGBoost (no R² or RMSE given), E linear weights (largest ≈0.51 at τ ≈ 3×10⁴ s), F quadratic weights (strongest at τ ≳ 10³ s), G SHAP (largest excursions near 10⁻⁵-10⁻⁴·⁵ s and ≈10 s). The caption names panels up to I.
- **Fig. 4 (p. 11):** NARMA2. E filtered NMSE over 12×12 (t_write, t_read), some short/short cells blank. F best filtered NMSE vs t_write, read ±10%: 0.25 (10² µs), 0.09, 0.12, 0.065, 0.055, 0.062, 0.043 (1.5×10⁴ µs), 0.048, 0.066, 0.068, 0.054, 0.054 (10⁶ µs).
- **Fig. 5 (p. 13):** A cochleagram, 16 channels × 10 bins. B burst waveform, ≈2.7 ms. C CMA-ES, best ≈0.72. D confusion matrix, diagonal sum 336 of 400. E CV accuracy: baseline reservoir ≈0.47 / reference ≈0.53; optimised ≈0.83 / ≈0.58; error bars undefined.
- **Fig. 6 (p. 15):** TRPL. C biexponential plus offset, τ1 = 1.72 ns, τ2 = 10.7 ns, C = 0.00914; dashed components start near 0.05 (τ1) and 0.02 (τ2). D τ1 (1.66-1.77 ns) and τ2 (9.5-11.9 ns) vs time; in the expanded view (≈1.3-2.3 h) both step with the LED, higher when it is off. E variance shares: τ1 33% short-term, τ2 89%, A2 37%, C 53%. F τ2 quadratic weights.
- **Fig. S1 (p. 22):** absorbance, Eg = 542 nm = 2.29 eV.
- **Fig. S2 (p. 23):** data pipelines; panel D says "8 ch." and "32 time bins".
- **Fig. S3 (p. 24):** R² (all samples) vs τmax: linear ≈0.01 → 0.89, XGBoost ≈0.04 → 0.998; ≈0.96 at 10² s, ≈0.985 at 10³ s.
- **Fig. S4 (p. 25):** four 1 h runs (labels #99, #101, #110, #123; caption says 99, 100), quadratic maps with strongest weights near τ ≈ 10⁴ s.
- **Fig. S5 (p. 26):** mirror runs; C plateau overshoot ≈1.007 ± 0.0005 at full drive; D factor ×38.
- **Fig. S6 (p. 27):** CMA-ES stage 1 best ≈0.72, stage 2 best ≈0.79.

## 4. Methods (pp. 16-19)
- **Samples:** MAPbBr3:PEO spin-coated (1.5:1 MABr:PbBr2, 500 g/L; PEO 16 g/L; 1:4 by volume PEO:precursor as written "4:1 ratio"), PMMA cap, cut to 5×5 mm. Sample lists: abstract "a perovskite microcrystal polymer composite"; methods 4.5 "a fresh sample" (60 h RTN); Fig. S4 "sample B" (two spots, and after 3 d) and "sample D" (after 3 d); no sample ids for Figs. 2, 4, 5, 6. Conclusion: "a halide perovskite".
- **Instrument:** RP2040; 400 nm LED (25 mW) at full drive, binary; 315-445 nm filter; 490 nm dichroic; 495 nm long-pass; Si photodiode; TIA 10⁵ V/A; gain ×5; 16-bit ADC at 1 MSa/s; optional log binning (factor 1.2).
- **Paired pulse (4.3):** t_pulse 5 µs-10 ms (15 steps), delay 1 µs-10 ms, 30 s each; first two samples after onset dropped.
- **Bit memory (4.4):** 1-5 bit words, bit duration 1 µs-100 ms (11 values), window 5× bit length, per-window normalisation, 3-NN, 5-fold; depth = Σk max(0, 2·acck − 1).
- **RTN (4.5):** one 60 h run; dwell 5 µs-1000 s log-uniform; 40 EWMAs, τ = 5×10⁻⁷-5×10⁵ s (p. 8 says 10⁻⁶-10⁶ s); on-state points ≥2 µs after a switch; chronological 90/10; ridge, quadratic ridge, XGBoost (500 trees, depth 5, rate 0.05).
- **NARMA2 (4.6):** t_w, t_r 100 µs-1 s (12 steps each); 50-step washout; ridge; 5-fold shuffled CV; NMSE after excluding worst 1% of squared errors.
- **Speech (4.7):** 400 FSDD recordings (40 per digit), 16 ERB channels 80 Hz-6 kHz, 10 time bins, per-recording maximum normalisation; CMA-ES against the surrogate; baseline 8×8, g=4, Tr 50 µs, Tw 20 µs; optimised 16×10, g=1, Tr 162 µs, Tw 79 µs; ridge, stratified 5-fold, 10 shuffles.
- **Unstated:** NARMA2 equation and input range; number of time steps per point; number of read samples used as features; ridge penalties; R²/RMSE of the three models; surrogate retraining data; which recordings the optimiser used; the whole TRPL experiment (pump wavelength and fluence, LED intensity at that setup, gate settings, fit procedure details); sample ids and number of films; ambient conditions; error-bar definitions.

## 5. Supplementary material
Supplied in the same PDF (Figs. S1-S6). Nothing referred to is missing. The text cites "Figure S3"; S1, S2, S4-S6 are not called out.

## 6. Data and code availability
No statement.

## 7. Headline claims (with tier)
1. PL processes jointly give dynamics over nine orders of magnitude (abstract; tier 2).
2. A broader range than previously reported for physical reservoirs (abstract; tier 3).
3. The material's state carries history from 1 µs to 1000 s (§2.3; tier 2).
4. Linear-filter bank plus static nonlinearity describes the reservoir (abstract; tier 2).
5. High-order interactions beyond second order (abstract; tier 2).
6. 3.5 bits of transient memory, 10 Hz-1 MHz (abstract; tier 2).
7. NARMA2 error below 7×10⁻², 1-1000 Hz (abstract; tier 2).
8. Surrogate-based encoding optimisation (abstract; tier 2).
9. 83% spoken-digit accuracy (abstract; tier 2).

## 8. Open questions
- Q-1 (p. 6/7) Does Fig. 2B's colour scale agree with its caption?
- Q-2 (p. 7) Is memory depth separable from LED/electronics history (no mirror run for the bit task)?
- Q-3 (p. 8, 17) Filter range 10⁻⁶-10⁶ s or 5×10⁻⁷-5×10⁵ s?
- Q-4 (p. 9) How much of the nine decades rests on in-sample model fits?
- Q-5 (p. 9) Do the SHAP features described in the text match Fig. 3G?
- Q-6 (p. 9) Are off-diagonal quadratic weights "distributed evenly"?
- Q-7 (p. 12) Is "1 %-trimmed" NMSE what the abstract quotes?
- Q-8 (p. 12) Is the linear cochleagram reference a fair control for the reservoir's contribution?
- Q-9 (p. 12, 23) Was the surrogate trained once or retrained; which encoding does S2D describe?
- Q-10 (p. 14-15) Does τ1 stay unmodulated, as stated, in Fig. 6D?
- Q-11 (p. 26) Is the instrument overshoot below 0.5%?
- Q-12 (p. 9) Figure caption/text refer to panels G-I and 3I that do not exist.
No text addressed to a reviewer or AI system was found. The acknowledgements state AI assistance with programming, literature search and drafting.
