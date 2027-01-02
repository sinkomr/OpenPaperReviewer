# Phase 0: Extraction

## 1. Header
- Title: CCAT: a two-octave 1.024 GHz KID readout featuring an overlap-channel polyphase synthesis filter bank on RFSoC
- Authors as printed: Ruixuan (Matt) Xie, Adrian K. Sinclair, James Burgoyne, Maxwell Chapman, Scott Chapman, Steve K. Choi, Anthony I. Huber, Ben Keller, Michael D. Niemack
- Server: arXiv, arXiv:2608.13852v1 [astro-ph.IM], submitted 14 Aug 2026; 17 pages. Listing comment: submitted to SPIE Astronomical Telescopes + Instrumentation 2026, paper 14156-101. Publicly available.
- Notices: none on the arXiv listing (https://arxiv.org/abs/2608.13852v1), one version.

## 2. Abstract (verbatim)
"Next-generation submillimeter instruments require gigahertz-scale readout bandwidths to support the growing detector counts of large microwave kinetic inductance detector (KID) arrays. Designed to meet the readout bandwidth and tone-capacity requirements of the CCAT Prime-Cam 850 GHz and 410 GHz instrument modules, we developed our second-generation (Gen2) KID readout system on a Xilinx ZCU111 radio frequency system-on-chip (RFSoC), based on a parallelized overlap-channel polyphase synthesis filter bank and a companion wideband receiving channelizer. This two-octave architecture reads out four independent RF networks, each with 1.024 GHz instantaneous bandwidth and up to 2048 detectors. The polyphase synthesis doubles the baseline channel count and bandwidth, and enables on-the-fly control of individual tone frequency, amplitude and phase, facilitating optimized KID biasing and providing a gateway to tone tracking. These capabilities may also be useful more broadly across Prime-Cam and in similar frequency-division multiplexed (FDM) readout systems. We present the design in DSP simulation, and measurements in RF loopback as well as with two KID test chips, one spanning the full two-octave band. Loopback measurements demonstrate comparable noise performance between the first-generation (Gen1) baseline and Gen2; preliminary on/off-resonance measurements indicate detector-noise-limited operation for the majority of channels; and the digital channel crosstalk is measured and discussed. We report FPGA resource and power utilization and assess scalability toward future large-format KID instruments."

The listing abstract matches.

## 3. Figures, tables, equations
- Fig. 1 (p.3): block diagram; TX DDS, Tone-Select, 2048-point IFFT, 1024-path polyphase filter; RX fine NCLO, 2048-point FFT, bin select, DDC, vector accumulator.
- Table 1 (p.4): Gen1 vs Gen2: BW 512 MHz / 1.024 GHz; max tones per chain ~1000 / 2048; per board ~4000 / 8192.
- Table 2 (p.5): 2048 channels, 1 MHz wide, 50 % overlap, ~15 Hz placement, SNR >= 110 dB (sim), >= 83.39 dB at 1 MHz offset (measured; one tone in a 1024-tone comb). No spectrum shown.
- Fig. 2 (p.6): 1060 scheduled resonators; 1086 empty, 864 single, 98 double channels; resonances about 225-900 MHz (axis read, +-10 MHz).
- Eq. 1, 2 (p.6): boxcar response; null spacing 488.28125 Hz = 500 kHz/1024.
- Fig. 3 (p.7): simulation; 1024-tone comb, "Channel 2"; (d) carrier about 135 dB at 198.364 Hz, residual at DC about 73 dB (stated 62.3 dB below carrier).
- Eq. 3 (p.6), Fig. 4 (p.8): bin-edge loss 3.922 dB; correction 0.637 to 1.
- Table 3 (p.9): LUT 299,166 (70.4 %), FF 421,282 (49.5 %), BRAM 1008 (93.3 %), URAM 47 (58.8 %), DSP 1544 (36.1 %).
- Table 4 (p.9): wall power 20, 45, 56, 62, 68, 75, 82 W.
- Fig. 5 (p.10): loopback power spectrum, one channel, Gen1 and Gen2; dashed line -92 dB; trace bulk about -100 dB.
- Fig. 6 (p.11): loopback phase-noise spectra, unfiltered and PCA-filtered, 0.12-244 Hz; levels about -86 to -93 dBc/Hz above 10 Hz. From pixel colours, the filtered Gen2 trace lies about 1.5-2.5 dB above the filtered Gen1 trace from about 2 to 244 Hz (+-1 dB; overplotting hides part of each trace).
- Fig. 7 (p.12): VNA S21, 200-1200 MHz. Left (ch3): 272 dips, marked range 295.287-1089.495 MHz, dip depths about 5-25 dB (+-2 dB). Right (ch4): 22 dips, 371.04-785.88 MHz, dip depths about 6-17 dB (+-1 dB).
- Fig. 8 (p.13): on/off phase-noise spectra and histograms. ch3 histogram: 272 channels, about 22 below 1.3 dB, 46 in the 1.3-4.2 dB bin, range -29 to +61 dB, mode about 8 dB. ch4: 22 channels, 3 in the 1-3.6 dB bin, 19 above 6 dB, largest bin 14.5-17.3 dB. Some ch3 spectra lie at -10 to -30 dBc/Hz, on and off.
- Fig. 9 (p.14): DC-bin power, nine channels. Zero-tone reference 129 dB; Ch5 carrier 216.5 dB. Middle panel: Ch3 and Ch7 about 142 dB; Ch4 and Ch6 about 128 dB (below the reference); Ch1, 2, 8, 9 about 133.5-135 dB (+-1 dB). Bottom panel: Ch2 about 135.5, Ch4 about 117, Ch6 about 131, Ch8 about 134.5 dB. PCA-filtered.

## 4. Methods
- Hardware: ZCU111, four DAC-ADC pairs, 256 MHz fabric, parallel by four; Opsero Ethernet FMC; output 488.28 Hz per tone.
- Loopback (p.10): 1000 tones at 510 kHz spacing, snapped to 488.28125 Hz grid, 60 s of I/Q, both generations.
- Cryogenic (pp.11-12): chains on ch3 (populated two-octave chip) and ch4 (TLS-noise chip); four chips installed, only ch3 and ch4 gave transmission. Off-resonance: tones moved 1 MHz. Phase = arg(I+jQ) of raw I/Q, Welch PSD in dBc/Hz; dark; tone powers not optimized; ratio = median over "high-offset white-noise band".
- Crosstalk (p.12): nine tones in nine adjacent FFT bins; DC power; PCA-filtered.
- Samples each time listed: abstract "two KID test chips, one spanning the full two-octave band"; Sec. 2 "two test chips, one of which spans two octaves"; Sec. 5.2 "a populated two-octave chip and a two-level-system noise (TLS-noise) chip" (data: both, 272 and 22 resonators); conclusion "two KID test chips".
- Not stated: tone power and attenuation in any measurement; Welch segment length and window; the frequency band used for the median ratio; number of PCA modes in Fig. 9; absolute bin-center offsets used in Fig. 9; resonator quality factors; temperature; which Gen2 chain was used in loopback; Table 2 RBW and tone power for the SNR.

## 5. Supplementary material
None referred to; no arXiv ancillary files.

## 6. Data and code availability
Gen2 gateware URL given in a footnote (not opened in this review); no data availability statement.

## 7. Headline claims (tier)
1. 1.024 GHz instantaneous bandwidth per chain, four chains (abstract, conclusion) - 2
2. Up to 2048 detectors per chain (abstract, conclusion, Table 1) - 2
3. On-the-fly control of tone frequency, amplitude, phase (abstract, conclusion) - 2
4. Inter-bin aliases suppressed by placing tones on the null grid, without a PFB (Sec. 3.3, conclusion) - 2
5. Loopback noise comparable to Gen1 (abstract, conclusion) - 2
6. Detector-noise-limited operation for the majority of channels (abstract, conclusion) - 2
7. Digital crosstalk measured (abstract, Sec. 5.3) - 2

## 8. Open questions
- Q-1 (p.11): Is a ratio of phase noise in dBc, taken about the I/Q origin, independent of the resonance dip depth?
- Q-2 (p.6-7): Do tones differing by a whole number of bins with the same bin-center offset alias to DC?
- Q-3 (p.12): How often do two of 1024 or more tones share one of 1024 offsets?
- Q-4 (p.12, 15): Which channels in Fig. 9b carry the largest DC power?
- Q-5 (p.11): Do the Fig. 6 filtered traces coincide?
- Q-6 (p.6): Is the 488.28 Hz grid incommensurate with FFT bin centres, as stated?
- Q-7 (p.5): How was the 83.39 dB SNR measured, and why is it lower than the 2024 value?
- Q-8 (p.3, 9): Has any configuration with more than 1024 tones per chain run?
- Q-9 (refs 17, 19): Why do two different works carry arXiv:2510.06491?
- Q-10 (p.12): What linewidth do the cited works give?
- Q-11 (p.2, 12): Does any test chip span the full 1.024 GHz?
- No text addressed to a reviewer or AI system was found. The acknowledgments state that an LLM helped with LaTeX and language.
