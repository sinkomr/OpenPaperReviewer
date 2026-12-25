# Phase 0: Extraction

## 1. Bibliographic header

- Title: A self-compliant selector-free memory with functional bismuth ferrite
- Authors as printed: Suman Roy, Subhabrata Das, Priyanka Sahu, Majid Ahmadi, Sameer Kumar Mallik, Kaushik Ghosh, Saroj Prasad Dash, Satyaprakash Sahoo
- Server: arXiv:2609.15732v1, submitted 14 September 2026; publicly available. 25 pages.
- Notices: none found on https://arxiv.org/abs/2609.15732v1 (no comment, withdrawal or journal reference). No ancillary files.

## 2. Abstract (verbatim; the arXiv listing matches in wording)

In-memory computing requires selector-free operation, low variability, and stable multilevel switching, all of which remain challenging to achieve in a single system. Here, we demonstrate a robust selector-free memory based on a multiferroic BiFeO3 that combines self-compliance with stable bipolar switching, high yield, long endurance, and extended retention. We observe that BiFeO3 memristive crossbar arrays become self-compliant through a naturally formed TiOx interfacial layer, enabling forming-free bipolar switching without external selector devices, addressing major bottlenecks that have limited the practical deployment of resistive memories. The array delivers stable bipolar switching with a 97% device yield, endurance beyond 105 cycles, and data retention exceeding 105 s with low cycle-to-cycle and device-to-device variability. In addition, the devices exhibit 16 wellseparated conductance states, enabling 4-bit multilevel operation via precise pulsecontrolled programming for digit visualization in edge applications. Noise measurements reveal predominantly 1/f-type behavior with minimal random telegraph noise, indicating robust conductance stability across the programmable window. These results establish BiFeO3 as a practical materials platform for multibit, selector-free crossbar memories offering high reliability, making it well-suited for scalable computing architectures based on functional materials.

## 3. Figures and tables (no numbered equations or tables)

- Fig. 1 (p4): a schematic; b, c top-view SEM of 10x10 array and 2x2 sub-array (scale bars 20 um, 10 um); d XPS Bi 4f (peaks about 158.9 and 164.2 eV); e XPS Fe 2p, components labelled Fe2+ (about 711.1 +/- 0.3 eV) and Fe3+ (about 712.9 +/- 0.3 eV), the Fe2+ one larger. A faint "10 nm" scale mark overlies panel d.
- Fig. 2 (p6): a one I-V loop, +/-2.7 V; at 0.7 V, I_ON about 1e-4 A, I_OFF about 2.5e-5 A; ON current at 0.35 V about 3e-5 A (+/-30%). b, c V_SET and V_RESET maps, black squares at (column,row) (4,2), (6,4), (9,5). d V_SET/V_RESET histograms: mu 1.442 V, sigma 0.487 V, CV 0.338; mu -2.077 V, sigma 0.375 V, CV 0.18; V_SET fit curve peaks near 1.1 V. e, f I_ON and I_OFF bars for 100 positions. g DR histogram and map (colour scale to 170). h endurance to 1e5 cycles, about 30 plotted cycles, R_ON 9 to 10.5 kohm, R_OFF 12 to 18.5 kohm. i retention to about 1e5 s at 0.7 V, I_ON about 2.5e-4 A, I_OFF falling from about 8.3e-5 to 6.2e-5 A.
- Fig. 2e,f read bar by bar (pixel reading of the 192 ppi embedded image, about +/-10% per bar): mean I_ON 8.3e-5 A, mean I_OFF 2.6e-5 A; I_OFF exceeds I_ON at bars 55 (ratio 0.95), 59 (0.07), 66 (0.16), 84 (0.45); ratio below 2 at 10 of 100 bars; maximum ratio about 168; median 3.5; mean of ratios 8.6.
- Fig. 3 (p10): a, b 16 sweeps each, 0 to +/-1 V; at 0.7 V currents about 3e-8 to 1.1e-7 A (SET), strongly nonlinear. c CDFs of 16 states over 10 devices, conductance 0.03 to 0.32 uS, curves overlap. d box plot of |G-G0| over 18 cycles, one device; boxes of neighbouring states overlap (state 15 about 0.013 to 0.055 uS, state 16 about 0.017 to 0.064 uS). e, f radar plots against literature.
- Fig. 4 (p13): a 16 I-t traces over 160 s, 0.6 to 12.6 uA at 0.7 V. b G5 (spikes about 0.15 uA on 2.86 uA) and G12 (steps about 0.4 uA on 7.5 uA). c time-lag plots of G5, G12. d PSD 0.1 to about 12.5 Hz. e gamma per state, read: 1.15, 0.97, 1.38, 1.27, 1.40, 1.32, 1.19, 0.93, 1.02, 1.05, 1.37, 1.50, 0.91, 1.04, 1.07, 1.16 (+/-0.02).
- Fig. 5 (p16): a current after each of four pulses for 16 input words, 20 devices; after pulse 4 the current is high (about 190 to 290 uA) when the last bit is 1 and low (about 60 to 90 uA) when it is 0. b digits 2, 0, 2, 6 as grey-scale maps of chosen words.

## 4. Methods (pp. 19-20)

- BFO: RF sputtering, 200 W, 20 mTorr Ar 30 sccm, 0.02-0.03 A/s, about 3 h, "about 26 nm" (p19; "28-nm" p5); lift-off; 500 C, 1 h, low-pressure O2.
- Electrodes: 10 nm Ti then 50 nm Pt (bottom); "50 nm Pt/15 nm Ti" top, lift-off. 285 nm SiO2/Si.
- XPS: Al K-alpha, 20 eV pass energy, flood gun, two spots.
- Electrical: Lakeshore probe station, Keithley 4200-SCS, 4225-RPM PMU; top electrode driven, bottom grounded. Noise: "sampling interval of 30 ms and 4096 data points" for 160 s (p20); "sampling interval of 10 ms" (p14).
- Sample counts as stated: "100 memristors" / "10 x 10 array" (yield, maps, histograms); "over 400 I-V curves from 100 randomly selected devices" (p8); "randomly selected 50 devices" retention (p9, supplementary only); "ten independent memristors" (Fig. 3c); one device, 18 cycles (Fig. 3d); "20 memristors" (Fig. 5); endurance and retention figures: one "representative device". Abstract and conclusions speak of "the array(s)".
- Unstated: bias on unselected lines; current-compliance or range setting of the analyzer; endurance read protocol; how the 16 states were set (sweep sequence); how gamma was fitted; XPS charge reference; instrument noise floor; definition of the variability minima.

## 5. Supplementary material

Not supplied and not in arXiv ancillary files; no published version found. Referred to but missing: Supplementary Figs. 1-20, Notes 1 and 2.

## 6. Data and code availability

"available from the corresponding author upon reasonable request"; no code statement.

## 7. Headline claims (tier)

A-06 multiferroic BFO basis (2); B-01 forming-free (2); B-03 self-compliance through TiOx (2); B-08 selector-free (2); B-09 bottlenecks addressed (3); C-01 97% yield (2); C-02 low variability (2); C-07 endurance (2); C-08 retention (2); D-01 16 well-separated states (2); D-02 4-bit by pulses (3); E-01 1/f noise (1); E-02 minimal RTN (2); F-01 16 input combinations distinguished (2); G-01 practical scalable platform (3).

## 8. Open questions

- Q-1 Was TiOx observed by any measurement? (p5)
- Q-2 Which polarity sets the device: +2.7 V (Fig. 2h) or -3 V (Fig. 5)? (pp6, 17)
- Q-3 Why do the conductances of Fig. 3 (0.03-0.3 uS), Fig. 4 (0.9-18 uS) and Figs. 2, 5 (about 40-400 uS) differ by orders of magnitude? (pp6-16)
- Q-4 Is the sampling interval 10 ms or 30 ms? (pp14, 20)
- Q-5 How were 6 us latency and 18 / 12.6 nJ obtained with 1 ms pulses? (p17)
- Q-6 Is the read voltage in Fig. 5 1 V (caption) or 0.7 V (text)? (pp16, 17)
- Q-7 Is BFO 26 or 28 nm? (pp5, 19)
- Q-8 Over which population is the mean DR of 4.56? (p8)
- Q-9 Where is the sneak-path or read-margin test? (p7)
- Q-10 RESET markers are green in Fig. 2c but called blue in the caption. (p6)

No text addressed to a reviewer or AI system was found.
