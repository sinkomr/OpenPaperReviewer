# Extraction

## 1. Bibliographic header

- Title: Multiplexed Readout of Kinetic Inductance Detectors Based on Red Pitaya FPGA
- Authors as printed: M. G. Gullo, F. E. Borgarello, G. Guichal, G. Fernandez, L. Bulus, P. Costanzo, H. Pastoriza, K. J. Ramos, L. Tosi
- Server: arXiv, physics.ins-det; arXiv:2612.20392v1, submitted 13 Dec 2026; public.
- Landing page https://arxiv.org/abs/2612.20392v1 opened: single version v1, no correction, withdrawal or retraction notice seen.

## 2. Abstract (verbatim)

We present a frequency-division multiplexing (FDM) readout system for an array of microwave kinetic inductance detectors (MKIDs) based on Red Pitaya STEMlab 125-14, a low-cost open-source FPGA platform. The system generates a multi-tone frequency comb at intermediate frequency using direct digital synthesis (DDS) and upconverts it to the microwave regime via I/Q modulation with a local oscillator near 5 GHz. We demonstrate the readout of a 15-pixel MKID array, fabricated in aluminum with resonance frequencies spanning a 200 MHz band centered near 5.1 GHz and quality factors of order 10^5. The programmable logic implements 16 parallel DDS-based demodulation channels with a boxcar integrator, producing one complex sample per tone every 10 µs. The readout is validated against a vector network analyzer (VNA) and tested under 1550 nm optical illumination in both continuous and pulsed regimes, demonstrating real-time detection of the resonator response and simultaneous multiplexed readout of three pixels.

The listing abstract is the same apart from LaTeX markup.

## 3. Figures, tables and equations

- Fig. 1 (p. 2): LC schematic and simulated amplitude and phase with and without photons. Simulation only.
- Fig. 2 (p. 2): cryostat lines; 30 dB at 300 K, 20 + 10 + 20 dB cold, circulator at 10 mK, HEMT +30 dB at 4 K, +30 dB at 300 K, fibre with VOA.
- Fig. 3 (p. 3): (a) design drawing with 16 resonators (8 above, 8 below the line); (b, c) VNA |S21| and phase, 15 dips. Dip positions read from the axis: pixel 1 about 5.030 GHz, pixel 15 about 5.210 GHz (±0.002), span about 180 MHz; pixels 5, 6, 7 about 5.096, 5.099, 5.107 GHz.
- Fig. 4 (p. 3): heterodyne scheme, two I/Q mixers, one LO.
- Fig. 5 (p. 4): programmable logic (two DDS banks, sum ÷N, complex mixer, boxcar, DMA).
- Fig. 6 (p. 5): one resonator, VNA and Red Pitaya amplitude, 5098.45 to 5098.85 MHz, no phase. From the figure's vector paths: VNA minimum 5098.650 MHz, depth 20.2 dB, width at the half-power level 96 kHz; Red Pitaya 5098.652 MHz, 18.0 dB, 102 kHz (width method: symmetric-notch half-power level; ±10 kHz).
- Fig. 7 (p. 5): Red Pitaya amplitude, light off and on; LO 5080 MHz, IF 1 to 14 MHz, 2000 steps. From vector paths (same method), off → on: #5 5082.249/5082.242 → 5082.217/5082.209 MHz, width 244 → 254-262 kHz, depth 13.8 → 11.7 dB; #6 5084.904 → 5084.878 MHz, 296 → 306 kHz, 22.7 → 21.5 dB; #7 5091.364 → 5091.345 MHz, 263 → 285 kHz, 22.2 → 18.5 dB.
- Fig. 8 (p. 6): (a) resonator #5 alone, 50 Hz square wave, amplitude and phase; (b) three tones, 2 ms pulses per 20 ms, phase only. Shaded "light on"; 1.5 kHz line and harmonics notch-filtered. From vector paths: (a) mean step 2.5 dB and 5.9°, off-state standard deviation 1.8 dB and 3.1°; (b) mean steps 5.8° (5082.2), 7.7° (5084.9), 6.5° (5091.4); off-state standard deviation 1.9°, 2.2°, 2.2°.
- Eq. 1: f_k = Δφ_k f_clk / 2^Bφ. Eqs. 2, 3: I and Q combs normalised by 1/N. Eq. 4: up-converted signal. Eq. 5: transmitted signal. Eqs. 6, 7: demodulation products.
- No tables.

## 4. Methods

- Device: 15-pixel λ/4 MKID array, one feedline; aluminium (stated only in the abstract); BlueFors LD-250 at about 10 mK (p. 2).
- Electronics: Red Pitaya STEMlab 125-14 (Zynq-7010), 125 MSPS, 14 bit; 16 + 16 DDS cores; 32-bit phase accumulator; Marki MMIQ-0416LS mixers; LO near 5 GHz (pp. 2-4).
- Demodulation: boxcar over M = 1250 samples; 16 complex samples, 128 bytes, per window; AXI DMA scatter-gather (p. 4).
- VNA comparison: single IF tone swept 250 to 650 kHz in 200 steps; ADC samples demodulated offline (p. 5).
- Phase rotation to zero mean in post-processing (p. 4).
- Sample lists: abstract "15-pixel MKID array"; results: all 15 resonances said resolved by Red Pitaya; data shown: one resonator (Fig. 6, at 5098.6 MHz, the frequency of pixel 6), pixels 5, 6, 7 (Figs. 7, 8b), pixel 5 (Fig. 8a). Conclusion: "15-pixel MKID array", "three pixels".
- Unstated: laser power and pulse generation; readout tone power; DAC scaling used when fewer than 16 tones are played; number of acquisitions; cooldown of the Fig. 6 data; temperature after fibre installation; resonator fit parameters; notch-filter widths; firmware.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Readout of a 15-pixel array (abstract, p. 1; conclusion, p. 6). Tier 2.
2. 16 parallel demodulation channels (abstract). Tier 1.
3. One complex sample per tone every 10 µs (abstract, conclusion). Tier 1.
4. Validated against a VNA (abstract, conclusion). Tier 2.
5. Real-time detection and simultaneous readout of three pixels (abstract). Tier 2.
6. Multiplexing does not degrade the per-pixel response (conclusion). Tier 2.
7. Viable low-cost platform for multiplexed MKID readout (conclusion). Tier 2.

## 8. Open questions

- Q-1: Are Red Pitaya data for the other pixels available, beyond the three shown? (p. 5)
- Q-2: How are 15 tones spanning about 180 MHz read with "approximately 50 MHz of IF bandwidth"? (p. 3)
- Q-3: Do measured loaded quality factors match "order 10^5"? (pp. 1, 3, 5)
- Q-4: What supports the heat-load explanation of the 14 MHz shift? (p. 5)
- Q-5: Was the real-time demodulator compared with the VNA? (p. 5)
- Q-6: How were the "light on" intervals timed without synchronization? (pp. 5-6)
- Q-7: Is channel crosstalk measured? (pp. 5-6)
- Q-8: Is the phase step in Fig. 8a consistent with the Fig. 7b shift at the same laser power? (pp. 5-6)
- Q-9: What measurement gives the 20 dB image suppression? (p. 3)
- Q-10: Is the quasiparticle recovery time measured? (p. 4)
- No text addressed to a reviewer or AI system was found.
