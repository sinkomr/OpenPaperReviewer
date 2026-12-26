# Extraction map

## 1. Bibliographic header

- **Title:** PRIMA prototype spaceflight KID readout electronics laboratory characterization
- **Authors as printed:** Adrian K. Sinclair, Chris Albert, C. Matt Bradford, Patrick Brown, Sean Bryan, Jesse Coldsmith, Jennifer Corekin, Sumit Dahal, Thomas K. Devlin, Thomas Essinger-Hileman, Logan Foote, Marc Foote, Draisy Friedman, Alessandro Geist, Jason Glenn, Christopher Green, Kyle Helson, Kevin Horgan, Tracee Jamison-Hooks, Elijah Kane, Jared Lucey, Philip Mauskopf, Lynn Miles, Sanetra Bailey Newman, Gerard Quilligan, Cody Roberson, Salman Sheikh, Manuel Vega, Eric Weeks, Christopher Wilson, Travis Wise
- **Server / venue:** arXiv; the listing gives the journal reference Proc. SPIE 14156, 141560Y (2026), doi:10.1117/12.3104968. The published version was not opened.
- **Identifier and version:** arXiv:2610.24337v1, submitted 17 Oct 2026. Publicly available.
- **Notices:** none seen on the arXiv abstract page (https://arxiv.org/abs/2610.24337v1), read in this run.
- The listing abstract matches the PDF abstract in substance.

## 2. Abstract (verbatim)

"We present further development and testing of prototype kinetic inductance detector (KID) readout electronics for the PRobe far-Infrared Mission for Astrophysics (PRIMA). PRIMA is a NASA Probe-class astrophysics mission concept with two science instruments, FIRESS and PRIMAger, which provide spectroscopic and polarimetric imaging from 24 to 261 um. Together these instruments will explore the far-infrared sky with spatial-spectral mapping speeds that exceed previous studies by orders of magnitude, opening a vast discovery space. This increase in mapping speed is achieved by densely packed ultra-sensitive KIDs and cryogenically cooled optics. The PRIMA flight readout electronics will use the build-to-print SpaceCube Mini v3.0 which houses a radiation-tolerant Kintex KU060 field programmable gate array (FPGA). A custom high-speed digitizer board is being designed along with an RF electronics (RFE) board. The RFE was designed to provide programmable gain, band filtering, and RF switching between instruments. The prototype readout electronics, including the RFE, use functionally equivalent parts to the flight parts. In this proceeding we measure the readout loopback noise performance in the second Nyquist zone and timestream cross-talk performance. We present preliminary sweeps with the prototype readout coupled to prototype FIRESS detectors. Lastly, we demonstrate a cosmic ray pulse detection and real-time removal with an algorithm implemented in firmware."

## 3. Figures and tables

Values read from the embedded figure images and 600 dpi crops.

- **Table 1 (p. 2):** FIRESS 0.4–2.4 GHz, 1st Nyquist zone, NRZ; PRIMAger 2.6–4.9 GHz, 2nd zone, RF mode.
- **Fig. 1 left (p. 3):** spectrum of a PRIMAger comb at DAC output, RFE TX output and ADC input, RBW 20 kHz. DAC output about −53 to −54 dBm across 2.6–4.9 GHz at the band edges (±0.5 dB reading); ADC input between about −42 and −63 dBm.
- **Fig. 1 right (p. 3):** median phase-noise PSD, 410 tones. Frequency bins spaced about 0.145 Hz; first nonzero bin about 0.14 Hz; upper end about 74 Hz. High-frequency levels (±0.2 dB): FIRESS raw and 3-modes-removed about −100.2 dBc/Hz; PRIMAger about −99.3 dBc/Hz. Raw at 1 Hz: FIRESS about −97.4, PRIMAger about −96.2; at 1.9 Hz about −98.4 and −96.6. Caption: "1/f knee pushes below 0.1 Hz with a white noise level below -98 dBc/Hz".
- **Fig. 2 (p. 4):** phase PSD, 512 tones, one channel square-wave phase modulated at about 1.8 Hz. First nonzero bin about 0.018 Hz. Modulated-channel peak about −18.7 dBc/Hz (±0.5). Top of the envelope of other channels near 1.8 Hz about −80 to −84 dBc/Hz (±1). A faint, localised rise in that envelope at the modulation frequency is visible in the right panel.
- **Fig. 3 (p. 5):** magnitude sweep 0.4–2.4 GHz, arbitrary dB; no deep resonances below about 750 MHz. Zoom on one resonator near 1415.89 MHz, depth about 15 dB, points about 1–2 kHz apart.
- **Fig. 4 (p. 6):** 4.2 s phase timestream, one detector, sample spacing about 0.105 ms. Baseline about −2.21 rad, scatter about 0.03–0.04 rad. Pulse 1 (0.846 s): pass-through samples −0.49, 0.02, 0.12, 0.15, −1.21, −2.07; CRR output holds the baseline until −2.07. Pulse 2 (3.001 s): pass-through 0.17, 0.12, 0.19, 0.15, −1.41, −2.16; CRR output passes the −1.41 sample. Reading uncertainty about ±0.02 rad.

No numbered equations.

## 4. Methods

- Prototype: MicroBlaze soft core running Petalinux; Raspberry Pi 4 over Ethernet (p. 2).
- Sampling: NRZ for FIRESS, "RF" (inverted half-sample) DAC mode for PRIMAger (p. 3).
- Loopback noise: "410 tones" (Fig. 1 caption), "over 400 tones" (text), front panel.
- Cross-talk: 512 tones, "randomly assigned tones spread across the band", tone power lowered (p. 4).
- Array: FIRESS Band 1 prototype (24–43 µm), dilution refrigerator, two cryogenic RF chains (LNF pair at 18 K and 70–100 K; ASU amplifier at 4 K) (p. 4).
- Sweep: MicroBlaze C application, about 1 kHz steps (p. 5).
- Cosmic-ray removal: running mean, high and low thresholds, hold of last good mean, about 9.5 kHz (p. 5).

Samples per result: noise, 410 tones; cross-talk, one modulated channel of 512; sweep, one array; glitch removal, one channel, 4 s, two events.

**Left unstated:** DAC/ADC sample rate (inferred 5 GSPS from the band edges); whether the RFE is in the Fig. 1 right and Fig. 2 loopbacks; tone powers and crest factor; record lengths, segment length and window of the PSDs; the common-mode removal procedure; modulation depth; which RF chain, temperature and tone power were used for Figs. 3 and 4; running-mean length; numerical thresholds; the noise requirement itself; expected cosmic-ray count rate; FPGA resource use.

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Prototype uses functionally equivalent parts to flight | Abstract | 1 |
| 2 | Loopback noise in both instrument modes is similar | Conclusion, Sec. 2.2 | 2 |
| 3 | It meets the median noise requirement | Conclusion | 2 |
| 4 | It meets the 1/f requirement | Conclusion | 2 |
| 5 | At least 60 dB cross-talk isolation | Conclusion, Sec. 2.3 | 2 |
| 6 | Preliminary sweeps of a prototype FIRESS array | Abstract, Conclusion | 1 |
| 7 | Real-time cosmic-ray pulse detection and removal demonstrated | Abstract, Conclusion | 2 |

## 8. Open questions

- Q-1: What numerical noise and 1/f requirements does "meets the median noise requirements and 1/f" refer to, and at what tone count? (p. 5)
- Q-2: Can a knee below 0.1 Hz be read from spectra whose first nonzero bin is about 0.14 Hz? (p. 3)
- Q-3: How can a 1/f knee, a frequency, differ by "1 dB"? (p. 3)
- Q-4: What shows that the ADC, not the DAC, limits the noise? (p. 3)
- Q-5: Is one aggressor channel enough for a statement about all channel pairs? (p. 4)
- Q-6: Is −40 dB in the cited work a measured intrinsic level? (p. 3)
- Q-7: Are the two pulses in Fig. 4 cosmic rays? (p. 5–6)
- Q-8: Is the second pulse's passed sample consistent with a threshold just above 5σ? (p. 6)
- Q-9: What count rate was the algorithm shown to handle? (p. 5)
- Q-10: Do several cosmic rays hit one detector within one science sample? (p. 5)
