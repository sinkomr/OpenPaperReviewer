# Phase 0: extraction

## 1. Bibliographic header
S. Grotowski, D. Landes, F. Wietschorke, P. Pucknus, R. Flaschmann, T. Langer, T. Krause, K. Müller, J. J. Finley, "Dual-Trigger of Series Nanowire Detector for Event-Based Photon Number Assignment", arXiv:2609.08811v1 [quant-ph], submitted 8 Sep 2026. Publicly available. The arXiv abstract page (opened in this run) shows one version and no withdrawal, correction or comment notice.

## 2. Abstract
"Photon-number-resolving (PNR) detectors are essential components of photonic quantum technologies. However, conventional single-channel edge-triggered readout struggles to resolve the photon number n in real time or to characterize how timing jitter depends on n. In this work, we use a dual-trigger method on a three-pixel series-connected superconducting nanowire single-photon detector (SNSPD) that triggers on both the rising and falling edges of the detection pulse. By doing so, we preserve the precise arrival time of the detection event while mapping the photon number onto the time interval between the rising and falling edges, allowing clear separation of the events. Using this technique, we assign each detection event to n = 1, 2, or 3 photons with 99 % posterior confidence across all three classes. The timing jitter decreases as n increases, reaching values below 41 ps for n ≥ 2. Comparing edge-triggering with constant-fraction discrimination (CFD) for arrival-time extraction, we find CFD yields lower jitter for single-photon events and a nearly constant mean arrival time. Altogether, our results establish dual-triggering as a robust, low-latency readout scheme for PNR detectors, while revealing a photon-number dependence of the timing jitter relevant to timing precision achievable in heralded photonic quantum applications."

The listing abstract differs only in wording ("we find that CFD yields").

## 3. Figures, tables, equations
- Fig. 1 (p. 2): oscilloscope waveforms for n = 1, 2, 3 after the four-way splitter. Peaks ≈ 35, 66, 96 mV (text). Inset: falling crossings at 20 mV, t_fall = 12.7, 19, 22.2 ns (text). Main-panel dashed line reads 25 ± 1 mV. Undershoot minima ≈ −10, −18, −27 mV; at 140 ns the n = 3 trace reads ≈ −6 ± 2 mV.
- Fig. 2 (p. 3): setup. 1×4 splitter; PicoHarp channels (i) edge rising 15 mV, (ii) amplified, inverted (SIA400, high-pass) CFD at −85 mV, (iii) edge falling 25 mV; (iv) oscilloscope (thresholds from text, p. 3).
- Fig. 3 (p. 4): Δt against t_ver (a, CFD) and t_rise (b, edge). Three islands at Δt ≈ 1.8, 7.9, 10.2 ns. In (a) the 1-photon island has a second faint ridge near t_ver ≈ 1.8 ns. In (b) the 1-photon island is tilted: smaller Δt goes with later t_rise.
- Fig. 4 (p. 5): a, Δt histogram and three EMG fits, logarithmic; peaks ≈ 2.5×10^4, 1.2×10^3, 20 (a.u.). b, posteriors. Dashed lines at b12 = 6.48 ns, b23 = 9.53 ns.
- Fig. 5 (p. 6): leakage fraction against threshold T; ≈ 9×10^-5 at T = 0.99, ≈ 6×10^-4 at T = 1.
- Fig. 6 (p. 6): a, jitter. Read values (±1 ps): CFD 61, 34.5, 39.6 ps; edge ≈163, 41.0, 38.4 ps (text: 161 ps edge, 60 ps CFD at n = 1). b, mean delay relative to n = 1: CFD 0, 0.04, 0.11 ns; edge 0, 0.37, 0.44 ns (±0.01).
- Fig. 7 (p. 8): amplitude 128, 241, 353 mV; rise time 684 ± 95, 638 ± 48, 653 ± 53 ps; fall time 14.1 ± 0.4, 13.5 ± 0.3, 15.4 ± 0.3 ns (bars: standard deviation over 1500 events, p. 7).
- Eq. (1) μ_det = −ln(1 − r_count/r_rep), μ_det = 0.15. Eq. (2) EMG. Eq. (3) prior weights. Eq. (4) posterior. Eq. (5) boundaries. Eq. (6) y_n = y P(n|t). Area ratios stated to give μ = 0.12 (p. 5).

## 4. Methods
- Sample, every mention: one "SND made of three pixels connected in series, each shunted with a parallel resistor", from Munich Quantum Instruments (p. 2). Abstract: "a three-pixel series-connected ... SNSPD". Conclusion: "an SND". All figures with data show this one device.
- ADR cryostat, 2.3 K; bias 8 μA (maximum 10 μA); bias tee; CITLF3 at 3 K and LNA2000 at room temperature; MSO64 oscilloscope or PicoHarp 330; 780 nm, 2 ps pulses, 8 MHz by AOM; VOA.
- Fits: sum of three EMGs, Poisson weighting. Jitter: FWHM of EMG fit to events grouped by Δt.
- Not stated: number of events in the histograms, time-bin width, count rate r_count, integration time, fit parameters and uncertainties, uncertainties on jitter and delays, system (laser, sync, time-tagger) jitter, CFD zero-cross setting, detection efficiency, dark counts, how the click-number weights in Eq. (3) were computed.

## 5. Supplementary material
Section V A and Fig. 7 (appendix in the PDF), present. No ancillary files listed.

## 6. Data and code availability
No statement.

## 7. Headline claims
| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Dual trigger keeps arrival time and maps n onto Δt, separating events | Abstract | 1 |
| 2 | Every event assigned to n = 1, 2, 3 with 99 % posterior confidence | Abstract | 2 |
| 3 | Jitter decreases as n increases | Abstract | 2 |
| 4 | Jitter below 41 ps for n ≥ 2 | Abstract | 2 |
| 5 | CFD gives lower single-photon jitter | Abstract | 2 |
| 6 | CFD gives nearly constant mean arrival time | Abstract | 1 |
| 7 | Dual triggering is a robust, low-latency PNR readout | Abstract | 2 |

## 8. Open questions
- Q-1: Is the jitter monotonic in n when Fig. 6a shows CFD n = 3 above n = 2? (p. 6)
- Q-2: Are fall times constant within uncertainty when Fig. 7c shows 13.5 and 15.4 ns? (p. 8)
- Q-3: Why is a 15 mV threshold, 43 % of a 35 mV pulse, called unoptimized for single photons? (pp. 3, 4, 6)
- Q-4: Which click model turns the fitted area ratios into μ = 0.12? (p. 5)
- Q-5: Is n a photon number or a number of fired pixels? (pp. 1, 5)
- Q-6: Has dual-edge time-over-threshold readout of series SNSPDs been shown before? (pp. 2, 6)
- Q-7: How much of the CFD/edge difference comes from the different amplifier and filter chain? (p. 3)
- Q-8: Text gives trigger level 20 mV, Fig. 1 main panel draws ≈25 mV; which? (p. 2)
- Q-9: Where are latency and robustness measured? (p. 1)
- Q-10: Reference 7 has no journal name, and reference 3's authors and year: do they match its linked DOI? (p. 8)
