# Extraction

## 1. Bibliographic header

- Title: Wideband overlapped polyphase channelizer for kinetic inductance detector readout: split-path architecture and experimental characterization
- Authors as printed: Alberto Hernández Fernández, David Díaz Martín, José Javier Díaz García, Roger John Hoyland, Luis Fernando Rodríguez Ramos, Diego Portero Rodríguez, Silvestre Rodríguez Pérez
- Server: arXiv:2608.24459v2 [astro-ph.IM], 17 Nov 2026; listing comments say "Submitted to Measurement (Elsevier)"; 18 pages, 8 figures, 3 tables. Publicly available.
- Notices: the abstract page https://arxiv.org/abs/2608.24459v2 (fetched 2026-12-26) shows no correction, withdrawal or retraction, no journal reference and no ancillary files. v1 (25 Aug 2026) had another title and no experimental characterization (listing comment).

## 2. Abstract (verbatim, line breaks removed)

Frequency-multiplexed readout of kinetic inductance detector arrays measures the complex transmission of thousands of superconducting resonators. The channelizer that separates them introduces systematic effects: a gain that depends on where each tone falls in the channel grid, leakage between channels and added noise. This article presents a 4096-channel polyphase channelizer with 2/1 overlap for a 4.096 GS/s input, implemented on a first-generation radiofrequency system-on-chip, and a procedure to characterize it on the board with two receive chains, one digitizing the excitation as a reference. A split-path architecture computes the two overlap states in parallel filter branches at 256 MHz and reorders them frame by frame, under three control rules; it keeps only the transform stage at 512 MHz and affords a prototype of 16 taps per polyphase path (65 536 coefficients) at the multiplication rate of a published 8-tap bank. Each selected channel is exported as a complex series at 1 MS/s. The measured channel response follows the coefficient-table model within 0.15 dB down to −28 dB, with both overlapping channels at full gain across their common band. Leakage into every measured channel 1.875 MHz or more from the tone is −94 dBc or lower, apart from images attributed to converter interleaving. The signal-to-noise ratio per sample lies within 1.7 dB of the limit set by the data-sheet noise density of the converter, and an emulated detector pulse is recovered with a decay time of 14.65 µs (standard uncertainty 0.04 µs), within 0.7% of the expected value.

The listing abstract matches apart from markup.

## 3. Figures, tables, equations

- Eq. (1) p.3: PFB definition. Eq. (2) p.4: R(i) = (iD) mod M. Eq. (3) p.8: |S| <= 2^11 x 42 221 = 86 468 608 < 2^27.
- Eqs. (4)-(7) pp.9-10: coherent leakage estimator, per-sample SNR, relative phase, phase noise.
- Fig. 1 p.3: critically sampled vs 2/1 overlapped responses (model).
- Fig. 2 p.5: 8 vs 16 taps (model); 0.752 / 0.876 MHz flat at 0.1 dB; -39 / -75 dB at 1.25 MHz; integer table stopband below -82 dB beyond 1.34 MHz (p.4).
- Fig. 3 p.6, Fig. 4 p.7: signal path and reordering memories. Fig. 5 p.9: set-up.
- Table 1 p.8: 275 244 LUT (64.7%), 365 BRAM, 1312 DSP (1024 in filter banks), set-up slack 0.000 / +0.060 ns, 12.89 W.
- Fig. 6 p.12: 45 tones, channels 1193 and 1194, -10 dBm, 1191.9-1194.1 MHz; measured vs model at -1.91, -6.00, -14.05, -28.23 dB (lower flank) (p.11).
- Fig. 7 p.13: leakage, one tone (1192.875 MHz); |n| = 2..32 plus 14 distant channels between -94.2 and -124.2 dBc; n = +1 at -39.2 dBc; images -46 to -62 dBc; n = 513 at -83.7 dBc (p.11).
- Table 2 p.13: SNR 55.6-80.2 dB, 1.7 dB below limit at three levels, two chains; sigma = 0.555 / 0.553 counts (source off); simulation 0.59 counts (p.12).
- Fig. 8 p.14: mean of 18 emulated pulses; tau = 14.65 us (u 0.04; 95% 14.55-14.70) vs 14.75 expected; 2 and 5 us per code: 29.50, 75.80 vs 29.70, 76.20 expected; baseline phase noise 0.085 deg vs 0.078 deg from Eq. (7) (p.13).
- Table 3 p.14: comparison with Smith et al.

## 4. Methods

- Hardware: ZCU111, XCZU28DR (speed -2), Vivado / Vitis HLS 2022.1; RF-ADC 4.096 GS/s, 12 bit (pp.4, 8).
- Source: R&S ZNB20 CW tone, splitter; chain A through pSemi PE44820 phase shifter; chain B direct reference (p.9).
- Tone: 1192.875 MHz at -10 dBm unless stated (p.9). Restarts: 20, +10 dBm, ~15 s apart, no bitstream reload (p.11).
- Data: one bitstream, one session, 154 captures, 635 132 packets (p.9).
- Export: every second filter-bank frame, one channel per chain, 2048 samples per component per UDP packet (p.8).
- Uncertainty: Type A only; 20 segments for leakage; bootstrap (300 resamples, 18 pulses) for tau (p.10).
- Simulation: 100 filter-bank + reordering RTL simulations (20.0-29.9 MHz); whole-design XSim with data-sheet noise, 11 frames averaged (pp.10-11).
- Samples/units: one board, two RF-ADCs, one tone channel (1193) for leakage, SNR and pulse; channels 1193/1194 for response. Abstract names no channel; Sec. 6 and figure captions do.

Unstated: packet sample word length (8214 bytes hold 16-bit, not 18-bit, components); number of channels or frames behind the simulated sigma = 0.59; how the "expected" decay times were computed (fit window); ADC background-calibration mode used for Figs. 6-8; phase-shifter law data.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

Not publicly available; "can be obtained from the corresponding author upon reasonable request" (p.16).

## 7. Headline claims

1. Split-path architecture, two overlap states in parallel branches at 256 MHz, frame reordering under three rules (abstract, Sec. 4) - tier 2.
2. 16-tap prototype at the multiplication rate of a published 8-tap bank (abstract, Sec. 4.1, 9) - tier 2.
3. Three control rules make the design correct and restartable (Sec. 9) - tier 2.
4. Response follows the model within 0.15 dB to -28 dB (abstract, Sec. 7.3) - tier 1.
5. Both overlapping channels at full gain across the common band (abstract) - tier 1.
6. Leakage -94 dBc or lower at 1.875 MHz or more (abstract, Sec. 9) - tier 2.
7. SNR within 1.7 dB of the data-sheet limit (abstract) - tier 2.
8. Emulated pulse decay 14.65 us, within 0.7% (abstract) - tier 2.

## 8. Open questions

- Q-1 (p.8): if only every second frame is exported and pulse_in resets the state every microsecond, does any board measurement exercise the second overlap state?
- Q-2 (p.11, abstract): how does the -94 dBc figure depend on tone position, when the table stopband is only -82 dB (p.4)?
- Q-3 (p.8): what happens to a second tone within +/-0.9 MHz of a channel centre once the channel is exported at 1 MS/s?
- Q-4 (p.4): is the 16-tap-for-8 comparison made at equal processed bandwidth?
- Q-5 (pp.12, 15): how much of the measured noise is arithmetic rather than converter noise?
- Q-6 (p.13): why are expected decay times 29.70 and 76.20 us and not 2x and 5x 14.75 us?
- Q-7 (p.13): the 95% interval of tau excludes the expected value; what systematic remains?
- Q-8 (p.10): does the noise with the tone on equal the noise with the source off?
