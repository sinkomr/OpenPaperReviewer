# Extraction

## 1. Bibliographic header

- Title: picoMUX: microcontroller based time-domain multiplexing readout for kilopixel TES arrays
- Authors: Simon Tartakovsky, Alexandre E. Adler, Jason E. Austermann, Steven J. Benton, Shannon M. Duff, Malcolm Durkin, Jeffrey P. Filippini, Aurelien A. Fraisse, Thomas J.L.J. Gascard, Sho M. Gibbs, Suren Gourapura, Jon E. Gudmundsson, Johannes Hubmayr, William C. Jones, Ashesh Khatua, Jared L. May, Darby McCauley, Johanna M. Nagy, Ivan L. Padilla, Ricardo R. Rodriguez, John E. Ruhl, M. Shaaf Sarwar, Christopher Rooney, Joseph van der List, Michael R. Vissers, Philippe Voyer
- Venue: arXiv [astro-ph.IM]; listing comment: "9 pages, 4 figures. Submitted for SPIE Astronomical Telescopes + Instrumentation 2026 proceedings"
- Identifier: arXiv:2607.13004v1 (14 Jul 2026). Publicly available.
- Notices: none found on https://arxiv.org/abs/2607.13004v1 (opened in this run). No ancillary files listed.

## 2. Abstract

Advances in cryogenic SQUID-based time-domain multiplexing (TDM) have outpaced their warm readout electronics. Next generation CMB telescopes are baselining kilopixel TES arrays with few viable electronic options.
We present picoMUX, a new TDM readout electronics architecture that replaces the FPGA typically used in
such systems with a complement of modern microcontrollers. Designed around the current generation NIST
multiplexer, it fully exploits its differential nature and two-level switching. The system achieves the desired timing metrics (sub µs row dwell time) while reducing cost, complexity, and power consumption over a comparable
FPGA solution. Preliminary noise measurements are consistent with expectations and show no evidence that
the novel architecture introduces excess noise. picoMUX demonstrates how recent advances in microcontrollers
enable simpler, low-power, low-cost TDM readouts for kilopixel TES arrays.

The arXiv listing abstract has the same content.

## 3. Figures and tables

- **Fig. 1 (p. 3):** schematic of one TDM column.
- **Fig. 2 (p. 5):** column-module block diagram: RP2350, CPU0 (data, commands), CPU1 (servo loop), PIO blocks (serial DAC output, LDAC/row dwell, row counter, ADC sampler), 14-bit ADC and two 14-bit DACs.
- **Fig. 3 (p. 6):** timing diagram, 3 rows. SQ1 serial 450 ns; feedback 400 ns; filter 150 ns. Caption calls these "Measured timings of serial tasks". No row-dwell value is marked and no measured waveform is shown.
- **Fig. 4 left (p. 7):** response of one SQ1 to a feedback ramp at nine bias levels (8.5 to 25.6 uA), FLL closed on SSA. Minima near -8.8 and +13.3 uA (period about 22 uA, reading +/-0.5 uA).
- **Fig. 4 right (p. 7):** open-loop SSA-output-referred noise, single row, 1 Hz to 2 kHz, log-log. Read from a 600 dpi crop (reading uncertainty about +/-10 %). SSA biased: about 24 nV/rtHz at 1 Hz, 9 at 10 Hz, 3.8 at 100 Hz, 3.1 at 300-500 Hz, 2.9 at 1 kHz. SQ1 biased continuum: about 75 at 1 Hz, 27 at 10 Hz, 10-11 at 100-200 Hz, falling to a few nV/rtHz above 1 kHz. Strong lines, including 60 Hz.
- No tables, no numbered equations. In-text relations: f_s = N_row f_r, t_row = 1/f_s (p. 2).

Values in text: revisit about 10 kHz, multiplexing about 80, row visit about 1 us (p. 2); ADC 50 MS/s (p. 4); feedback bound about 600 ns (p. 6); RP2350 50 mW, MCE digital about 500 mW per column, "hundreds of watts" saved (p. 6); about 1 W per column, factor about 2, 192 columns under 200 W versus about 500 W (p. 6); tuning under a minute (p. 6); 1/f knee about 10 Hz, 100 pA/rtHz, SQ1 gain 4, expected 50 nV/rtHz, "tens of rows" (p. 7).

## 4. Methods

- Device and setup: retrofitted 4 K cryostat at Princeton; 100 ohm resistors across SQ1 input coils; no TESs; no dedicated RF shielding (p. 7).
- Test articles: "column module and frontend" (p. 8). Data shown: one SQ1 response (Fig. 4 left); single-row noise, SSA biased and SQ1 biased (Fig. 4 right).
- Processing: transient glitches removed from the SQ1 timestream before the power spectrum (p. 7).
- Unstated: multiplexer chip model; number of rows wired or multiplexed during the SQ1 sweep; row dwell, settling delay and number of ADC samples used for any measurement; record length, sample rate, windowing, filtering of the spectra; glitch criterion and fraction removed; how power and timing numbers were measured; SSA transimpedance; expected SSA noise value; what the 1 W per column includes.

## 5. Supplementary material

None referred to and none supplied.

## 6. Data and code availability

No statement; no repository for data or firmware.

## 7. Headline claims

1. picoMUX replaces the FPGA of TDM warm readout with microcontrollers (abstract, p. 1). Tier 2.
2. It achieves sub-us row dwell (abstract). Tier 2.
3. It reduces cost over a comparable FPGA solution (abstract, p. 8). Tier 2.
4. It reduces complexity (abstract, p. 8). Tier 2.
5. It reduces power consumption (abstract, p. 6). Tier 2.
6. Noise measurements are consistent with expectations (abstract). Tier 2.
7. No evidence the architecture introduces excess noise (abstract). Tier 2.
8. It enables simpler, low-power, low-cost TDM readout for kilopixel arrays (abstract, conclusion). Tier 2.

## 8. Open questions

- Q-1 (p. 6-7): Is any measurement shown with two or more rows actually switched?
- Q-2 (p. 6): At what row dwell was the system run?
- Q-3 (p. 6): Does (500 - 50) mW x 192 give "hundreds of watts"?
- Q-4 (p. 7): Does Fig. 4 show a 1/f knee at 10 Hz?
- Q-5 (p. 7): Do the measured spectra support "tens of rows" at frequencies in the science band?
- Q-6 (p. 2): Does ref. [6] support a multiplexing factor of 80?
- Q-7 (p. 6): How were 50 mW and 1 W measured and what do they include?
- Q-8 (p. 1): What differential features does the design exploit?
- Q-9 (p. 7): What are the expected noise values against which the data are called consistent?
