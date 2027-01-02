# Phase 0: Extraction

## 1. Bibliographic header
- Title: Gigacount-per-second single-photon detection with sub-50-ps timing jitter using superconducting nanowires
- Authors (as printed): Dianpeng Wang, Jia Huang, Hao Liu, Haoji Wang, Hongxin Xu, Huiqin Yu, Jiamin Xiong, Zhiyun Shu, Lixing You, Hao Li
- Server: arXiv, arXiv:2612.24573v1, submitted 15 Dec 2026. Publicly available. 16 pages.
- Notices: the listing (https://arxiv.org/abs/2612.24573, opened in this run) shows v1 only; no withdrawal or correction.

## 2. Abstract (verbatim)
"High-throughput single-photon detection with high temporal resolution remains a critical bottleneck in advanced photonic systems. Despite remarkable advances in superconducting nanowire single-photon detectors (SNSPDs) that have enabled deep-space laser communication and high-rate quantum key distribution, achieving gigacount-per-second (Gcps) detection rates with picosecond timing precision simultaneously remains challenging owing to the trade-off between count rate and timing jitter arising from the interplay between intrinsic nanowire recovery dynamics and readout circuitry. Here, we address this challenge by combining parallel-operated superconducting nanowires with memory-configurable readout (MCR). By matching the electrical memory timescale to the intrinsic nanowire recovery timescale and employing pole-zero compensation, this architecture suppresses readout-induced timing degradation, preserves stable operation, and mitigates the trade-off between count rate and timing jitter. The fabricated detector system with 32 nanowires achieves an average timing jitter of 17.1 ps at low count rates, maintains 47 ps timing jitter at an aggregate count rate of 1 Gcps with an absolute system detection efficiency (SDE) of 54.8%, and reaches a maximum SDE of 75.1% and aggregate count rate of 4.5 Gcps. These results open a new route to high-throughput, high-time-resolution single-photon detection for photonic sensing, communication, and quantum optical systems."

The listing's abstract matches.

## 3. Figures and tables (no tables, no numbered equations)
- Fig. 1 (p. 3): setup, SEM, stack, MCR schematic.
- Fig. 2 (p. 5): (a) g2 of Ch1, recovery from ~7 to ~10 ns; (b) Ch1 jitter 15.5 ps FWHM; (c) SDE and DCR vs bias, Ch1, Isw ≈ 21.3 µA; (d) per-channel dead time (mean 7.1 ns), jitter (mean 17.1 ps; Ch7 ≈ 27, Ch30 ≈ 24 ps), Isw (20.9 µA), SDE (2.4%; bars sum to ≈ 76 ± 1% as read); (e) pulse of Ch1, undershoot returning to zero at ≈ 20–25 ns; (f) SDE_TE 75.1%, SDE_TM 62.6% vs bias; at 16.1 µA the TE curve is ≈ 71 ± 1% (read); (g) normalized SDE vs count rate: ≈ 0.73 at ≈ 1.04 Gcps, 0.5 at ≈ 2.2 Gcps, last point ≈ 0.065 at ≈ 4.6 Gcps.
- Fig. 3 (p. 7): (a) channel delays, ≤ ≈ 500 ps; (b) FW50%M 49/57/89 ps (28/40/79 ps after subtraction) at 5/330/1000 Mcps; (c) measured 48 → 132 ps and subtracted 26 → 125 ps from ≈ 3 Mcps to ≈ 1.7 Gcps; prediction from Ch1 lower.
- Fig. 4 (p. 8): (a) time-walk curve, ≈ 520 ps at 5 ns, ≈ 180 ps at 10 ns, ≈ 40 ps at 16 ns, ≈ 0 beyond ≈ 25 ns (± 20 ps); (b) per-channel FW50%M before/after; Ch25 absent; Ch7 and Ch30 ≈ 140 ps after correction; (c) 83/62/59 ps (73/47/43 ps) at 1 Gcps.
- Fig. 5 (p. 10): jitter vs count rate comparison; this work 47 ps at 1 Gcps; Ref. 32 46 ps (estimated).
- Fig. A1 (p. 11): (a) coincidence histograms: photon peak ≈ −2.7 ns, crosstalk peaks ≈ −1.85, −1.4, −1.0 ns (read ± 0.2 ns); (b) crosstalk probability ≈ 100% at Isw, ≈ 95% at 0.90, < 1% at 0.77; (c) workpoint.
- Fig. A2 (p. 12): SDE vs bias, all 32 channels.

## 4. Methods (as stated)
- Laser: 1.25 GHz ps pulsed, 1550 nm (QuantumCTek QPLS-B20), ~30 ps FWHM; CW laser for g2; 20 MHz fs laser and LeCroy 804HD oscilloscope for single-channel jitter (pp. 3, 6).
- Coupling: SMF → 50 µm MMF, lens to ~17 µm spot on 23 µm array; manual alignment (pp. 3–4).
- Device: two 16-channel interleaved NbN arrays, 80 nm wide / 140 nm pitch, NbN/SiO2/NbN 6/3/6 nm, 15-layer Ta2O5/SiO2 DBR, 360 nm SiO top (p. 4).
- Readout: resistor bias, 51 pF coupling, 51 Ω + 127 nH RL branch, 40 K LNA, two Time Tagger Ultra units with synchronizer, TDC ~27 ps FWHM; 1.2 K (pp. 3–4).
- Parallel operation: 31 channels (Ch25 excluded), bias ≈ 0.77 Isw (p. 8).
- Jitter at rate: FW50%M, "deconvolved" of laser and TDC (p. 8). Time walk: first-order curve per channel; timestamps recorded one channel at a time, 2 s each, with all 31 operating; offline (pp. 9, 13).
- Count rate: event divider N = 50 above 80 Mtags/s per unit (p. 12).
- Samples: abstract "32 nanowires"; results two 16-channel arrays, 32 characterised, 31 in parallel; conclusion "active detector channels". One device system.

Not stated: how SDE was calibrated (power meter, attenuation, reflections, DCR subtraction, uncertainty); bias used for Fig. 2f and 2g; laser used for Fig. 2g; kinetic inductance / electrical recovery constant; oscilloscope and laser contributions for 17.1 ps; deconvolution formula; calibration/evaluation data split for time walk; number of repeats; any uncertainties.

## 5. Supplementary material
None supplied; none referred to (appendices are in the PDF). "Control measurements" on the laser tail are mentioned (p. 9) but not shown.

## 6. Data and code availability
"The data that support the findings of this study are available from the corresponding author upon request." No code statement beyond this.

## 7. Headline claims
| Claim | Location | Tier |
|---|---|---|
| Readout memory matched to nanowire recovery; suppresses readout-induced degradation, preserves stability, mitigates trade-off | Abstract; Sec. 2.1 | 2 |
| 17.1 ps average jitter at low count rate | Abstract | 2 |
| 47 ps at 1 Gcps | Abstract; Sec. 3 | 3 |
| 54.8% SDE at 1 Gcps | Abstract | 2 |
| 75.1% maximum SDE | Abstract | 2 |
| 4.5 Gcps | Abstract | 2 |
| Gcps with sub-50 ps under simultaneous operation | Title; Sec. 1 | 3 |
| Resolves the count-rate/jitter trade-off | Sec. 3 | 3 |

## 8. Open questions
- Q-1 (p. 6): At what bias were the 75.1% maximum SDE and the normalized count-rate curve measured?
- Q-2 (p. 6): How was SDE calibrated, and with what uncertainty?
- Q-3 (p. 8): How accurate are the ~30 ps and ~27 ps instrument widths, and is quadrature subtraction valid for these non-Gaussian shapes?
- Q-4 (p. 4): What is the nanowire electrical recovery constant to which the readout is matched?
- Q-5 (p. 4): Is there any comparison with a conventional readout on this array?
- Q-6 (p. 9): Were time-walk curves calibrated on data separate from those evaluated?
- Q-7 (p. 8): Why do Ch7 and Ch30 keep ≈ 140 ps at 1 Gcps?
- Q-8 (p. 11): Do the crosstalk delays of "2-5 ns" agree with Fig. A1a?
- Q-9 (p. 11): Where are the control measurements on the laser tail?
- Q-10 (p. 14): References "[34-36]", "[41]" (no DOI): do they resolve?
No text addressed to reviewers or AI systems was found.
