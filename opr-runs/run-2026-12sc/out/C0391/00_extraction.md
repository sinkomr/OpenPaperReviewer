# Phase 0: Extraction

## Bibliographic header

- **Title:** An Open Source RFSoC-based Readout Electronics System for Arrays of Kinetic Inductance Detectors and Superconducting Resonators
- **Authors (as printed):** Cody Roberson, Nia McNichols, Jack Sayers, Sean Bryan, Daniel Cunnane, Peter K. Day, Fabien Defrance, Simon Hempel-Costello, Tracee Jamison-Hooks, Bradley R. Johnson, Maya Lee, Philip Mauskopf, Adrian Sinclair, Liam C. Walters, Eric Weeks
- **Server:** arXiv (physics.ins-det); manuscript formatted for the Journal of Astronomical Instrumentation
- **Identifier and version:** arXiv:2608.02860v1, 3 August 2026, 16 pages
- **Public:** yes
- **Notices:** abstract page https://arxiv.org/abs/2608.02860v1 fetched; no withdrawal, comment, journal reference or ancillary files seen.

## Abstract (verbatim)

"We present a novel readout electronics system for large arrays of superconducting electromagnetic resonators, such as kinetic inductance detectors (KIDs), based on a Radio Frequency System on Chip (RFSoC) architecture. Each channel in the readout system is designed for frequency division multiplexing of up to 1024 high quality factor resonances placed on a single microwave transmission line at unique frequencies within a 512 MHz bandwidth. We describe the design of the digital and analog signal processing chains for the implementation of a two-channel 2048-resonator system on the Xilinx ZCU111 RFSoC evaluation board in combination with a custom intermediate frequency (IF) system to convert the RFSoC band to higher frequencies up to 4 GHz. We also detail an associated software interface that provides a range of tools commonly utilized for characterizing KID resonators and for operating them as part of a photometric millimeter-wave imager. We additionally provide noise characterizations of the individual readout components, along with the complete readout system in isolation and in operation to readout KID resonators. Utilizing millimeter-wave KIDs as a specific example, we find that the performance of the readout system is sufficient for detector-noise-limited operation while also being scalable to the large detector counts in existing and planned imagers. When operated with the maximum number of readout tones, the achieved noise spectrum of the full system is flat down to at least 100 mHz with an amplitude relative to the carrier tone of −100 dBc Hz−1. With a smaller number of readout tones, noise amplitudes as low as −110 dBc Hz−1 are possible."

The listing abstract is the same in substance.

## Figures and tables

No tables and no numbered equations.

- **Fig. 1 (p. 3):** firmware block diagram, ADC 1/2, DAC 1/2, PFB N=1024, CORDIC DDC.
- **Fig. 2 (p. 4):** ADC data path, 4.096 GSPS, 8x decimation, 512 MSPS.
- **Fig. 3 (p. 6):** IF converter: amplifiers, equalizers, modulator, demodulator, one programmable LO, two 0–31.75 dB attenuators.
- **Fig. 4 (p. 7):** GUI screenshots. **Fig. 5 (p. 8):** LO sweep diagnostic screenshot.
- **Fig. 6 (p. 10):** left, ADC spectrum, 0–1.97 GHz, legend "240 MHz", SNR 56.2 dB, SFDR 75.70 dB. Read at 600 dpi: the strongest line is at 0.254 ± 0.003 GHz, with lines at 0.51 and 0.76 GHz. Right, one DAC tone of 1000 at 65.9 MHz, ±0.4 kHz span, peak −43.9 dBm, noise −141.7 dBm in 10 Hz.
- **Fig. 7 (p. 11):** 1000-tone digital and IF loopback, raw and cleaned. Raw about −80.5 dBc/Hz (digital) and −81 (IF) at 0.1 Hz (±1 dB). IF raw has narrow lines near 98 and 195 Hz.
- **Fig. 8 (p. 12):** cleaned loopback, 1000/100/10 tones. Flat levels: digital −102.7, −115.0, −125.5; IF −100.6, −109.8, −110.8 dBc/Hz. Value at 0.1 Hz (±1 dB): digital −101, −112, −119.5; IF −100, −106, −98.
- **Fig. 9 left (p. 13):** dark KIDs, 100 tones. Flat levels: IF loopback −109.4, off resonance −105.4, frequency −102.3, dissipation −104.9. At 0.1 Hz (±1 dB): off resonance −97.5, frequency −87. At 1 Hz: off resonance about −104, frequency about −96.
- **Fig. 9 right:** SKIPR on sky, 869 tones: IF loopback −101.1, off resonance −98.5, frequency −87.0, dissipation −92.4; frequency about −65 at 0.1 Hz.

## Methods

- **Hardware:** Xilinx ZCU111 (XCZU28DR); custom 1U IF up/down converter; LO up to 4 GHz (p. 4–6).
- **Tones:** 2^20-bin frequency LUT, random phases, IFFT, 14-bit, DDR4; DAC at 4.096 GSPS after 8x interpolation (p. 4).
- **Channelizer:** 1024-point four-tap PFB, Blackman-Harris; bin selection; CORDIC down-conversion; accumulation; UDP (p. 5). Sample rate 488 Hz (p. 9).
- **ADC test:** real sampling at 3.932 GHz, decimation x1, SMB100A at 240 MHz, +5 dBm (p. 9–10).
- **DAC test:** FSP spectrum analyzer, +12 dB amplifier with 4 dB noise figure (p. 10).
- **Loopback noise:** 100 s, PSD averaged over 10 s blocks, median over tones; 1000 tones (500 between −246 and −11 MHz, 500 between +10 and +245 MHz), 100, 10; IF with LO = 400 MHz (p. 10–12).
- **Cleaning:** PCA templates, 2 components (digital) and 8–10 (IF) (p. 11).
- **Samples:** abstract: "millimeter-wave KIDs as a specific example". Results (p. 12–13): a dark prototype array "of order 100 detectors", read with 100 tones; a SKIPR array with 869 detectors on sky. Summary: "typical KID-based imagers".
- **Left unstated:** definition of the noise PSD (which quadrature, normalisation, sidebands); normalisation of the frequency and dissipation bases; number of PCA components for 100 and 10 tones and for Fig. 9; whether Fig. 9 data were cleaned; which channel was measured; LO frequency for Fig. 9; uncertainties; attenuator settings and ADC input power per configuration; on-sky conditions and integration time.

## Supplementary material

None supplied and none referred to.

## Data and code availability

No statement. KidPy is called "A free open-source library" (p. 3). No URL, repository, licence or archive for KidPy, rfsocinterface, firmware or IF hardware appears in the text.

## Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Performance sufficient for detector-noise-limited operation, scalable | Abstract | 2 |
| 2 | The system is open source | Title, p. 2 | 1 |
| 3 | Design for 1024 tones per 512 MHz channel | Abstract | 1 |
| 4 | Two-channel 2048-resonator system | Abstract, Summary | 2 |
| 5 | IF converts up to 4 GHz | Abstract, Summary | 2 |
| 6 | Full-system noise flat to 100 mHz at −100 dBc/Hz | Abstract | 2 |
| 7 | As low as −110 dBc/Hz with fewer tones | Abstract | 2 |
| 8 | On-sky SKIPR performance detector-noise limited | p. 13 | 2 |

## Open questions

- Q-1: Do any data use both channels, or more than 1000 tones? (p. 10–13)
- Q-2: Do any data use an LO above 400 MHz? (p. 11)
- Q-3: With +5 dBm input and 56.2 dB SNR, how is −149.2 dBm/Hz obtained? (p. 10)
- Q-4: Why is the line in Fig. 6 left near 254 MHz when the legend says 240 MHz? (p. 10)
- Q-5: Which quadrature does "dBc Hz−1" refer to? (p. 10–13)
- Q-6: Where can the code be obtained? (p. 1–3)
- Q-7: Is the dark-array frequency noise detector limited at the quoted flat level? (p. 12–13)
- Q-8: Is the LNA larger than the IF loopback noise in the dark test? (p. 12)
- Q-9: Can delay mismatch in a homodyne loop leave only 25 dB of LO phase-noise suppression at 100 Hz? (p. 12)
- Q-10: What Xilinx values are the ADC results compared with? (p. 10)
