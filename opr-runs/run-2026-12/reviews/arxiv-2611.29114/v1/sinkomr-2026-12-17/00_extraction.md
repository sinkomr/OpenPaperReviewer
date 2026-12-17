# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** A Fiber-Optic Platform for Cryogenic Laser-Pump Neutron-Probe Magneto-Optical Measurements
- **Authors as printed:** Lazar L. Kish, Andrei T. Savici, Tyler K. White, Vlad N. Sedov, Andrey A. Podlesnyak, Matthias D. Frontzek, Barry L. Winn, Igor A. Zaliznyak (Brookhaven National Laboratory; Oak Ridge National Laboratory)
- **Venue:** arXiv preprint, cond-mat.str-el; the arXiv comments field says "IPC 2026 IEEE Conference proceedings, 979-8-3315-4764-6/26; 2 pages, 2 figures"
- **Identifier and version:** arXiv:2611.29114v1, submitted 22 Nov 2026 (https://arxiv.org/abs/2611.29114v1). Reviewed from the PDF supplied (2 pages) and its plain-text extraction.
- **Public:** yes (arXiv).
- **Notices:** the arXiv abstract page, opened in this run, shows no correction, expression of concern or retraction.
- **Paper type:** a two-page conference paper describing an instrument platform with a first example measurement. It reports measured data of its own (Fig. 2B-D), so it is treated as experimental.

## 2. Abstract (verbatim)

"We report a fiber-optic laser-pump neutron-probe method for momentum- and frequency-resolved magneto-optical measurements. The technique uses inelastic neutron scattering to measure time-dependent two-point magnetization correlations, S(Q,𝝎), after resonant photoexcitation at cryogenic temperatures. We demonstrate it by measuring nonequilibrium thermalization dynamics in Yb-based quantum magnets."

Abstract sentences are numbered 1 to 3 in this review.

## 3. Figures and tables

All values read from the embedded figure image (1772 x 373 px, about 220 ppi) enlarged 2 to 4 times; reading uncertainty is stated for each.

- **Fig. 1 (p. 1): schematic of the platform.** Blocks: fibre-coupled QCW diode laser, "Fiber SS-enclosed", feedthrough, "Orange He Cryostat", sample, NIR spectrometer, DAQ, trigger line, incident and final wave vectors k_i and k_f. No dimensions, powers or timings. "QCW" (quasi-continuous-wave) appears only in the schematic, not in the text.
- **Fig. 2A (p. 2): photograph.** Sample stick (left) and the platform mounted on the cryostat on WAND2 (text, Sec. II.C); the insets show the fibre-bundle end face and the collimation package with a green beam. The beam colour in the photograph is green, while the text gives 940/975 nm; presumably an alignment/visible aid, not stated.
- **Fig. 2B (p. 2): S(Q,E) map at "6K"**, axes [0,0,L] (r.l.u., 0 to 3) and energy transfer ΔE (-1.5 to 1.5 meV), colour scale 0 to 0.0075 (a.u., saturating). Data cover L ≈ 0 to 1.7-2.0 only. Upper mode band at about 0.8-1.05 meV (± 0.05) with minimum near L ≈ 1; lower (energy-gain) band at about -0.9 to -1.05 meV (± 0.05); elastic line saturated at ΔE ≈ 0 (width about 0.2 meV). White gaps at ΔE ≈ 0.78 meV.
- **Fig. 2C (p. 2): same, at "10K".** Data cover L ≈ 0 to 2.8. Upper band at about 0.4-0.65 meV (± 0.05) with minimum near L ≈ 1 and maximum near L ≈ 0 and 2; lower band at about -0.45 to -0.8 meV (± 0.05). A light-blue rectangle with the label "10K" covers part of the upper-right data area. Whether B and C were taken with the laser off is not stated.
- **Fig. 2D (p. 2): "Time evolution of magnetic spectrum integrated along wave-vector between pulses".** Eight offset traces labelled 0, 16, 32, 48, 64, 80, 96, 112 ms (offsets uniform, about 0.0008 per trace on an axis labelled "Intensity (cts)", tick labels 0.000-0.006, so tick values are offsets and not scales), energy axis -1.5 to 1.5 meV. Points with error bars. The 112 ms trace is zero at every energy with error bars (about ±0.0003-0.0004 near ΔE ≈ 0 and 0.5-0.9 meV), consistent with its being the reference frame; the paper does not say so. 0 ms trace is consistent with zero within noise. At 32-64 ms there is a negative lobe at about 0.55-0.65 meV and a positive lobe at about 0.75-0.85 meV (± 0.05 meV), peak excursion about 0.0004-0.0007 (± 0.0001) in plotted units, i.e. a shift of the +0.7 meV feature to higher energy relative to the 112 ms frame. At 80 ms the pattern reverses sign (positive lobe at about 0.45-0.6, negative dip at about 0.65-0.7 meV). At 96 ms the features are within noise. Feature near ΔE ≈ 0 (elastic) changes sign between 64 and 80 ms. Mirror-like structure on the energy-gain side (-0.9 to -0.5 meV) is smaller and noisier.
- **Text values with no figure:** base temperature about 1.6 K "without laser excitation" (p. 1); waist 2.5 mm (p. 1-2); 940 nm (3 W) or 975 nm (1 W) (p. 2); modulation bandwidth 100 kHz (p. 2); neutron pulse width 20~50 microseconds, 60 Hz at SNS (p. 2); laser every 8 neutron pulses "spaced 16 ms apart" (p. 2); phase transition near 8 K (p. 2). No numbered equations; no tables.
- **Text/figure mismatch:** text cites "Figs. 2 D-G"; the figure has panels A to D only.

## 4. Methods (as stated)

Stated:
- Sample mounted on a custom sample stick in an "Orange" He-4 cryostat, base about 1.6 K without laser (p. 1).
- Seven multimode fibres (1+6 bundle), KF-40 flange feedthrough; central fibre carries pump light, six carry backscattered light to an NIR spectrometer or a photodiode (p. 1-2).
- Fixed-focus collimation package, beam waist 2.5 mm (p. 1-2).
- Temperature-controlled, current-driven fibre-coupled NIR diode lasers, 940 nm (3 W) or 975 nm (1 W); modulation bandwidth 100 kHz; square pulses triggered by TTL synchronised with SNS neutron pulses and the DAQ time structure (p. 2).
- Event-mode neutron data with per-neutron time stamps referenced to laser pulses [5]; two schemes at SNS (stroboscopic delay scan with resolution similar to the neutron pulse width, or laser every few frames) and continuous resampling at HFIR (p. 2).
- Instruments: HYSPEC [3] (SNS) for Fig. 2B-D; WAND2 diffractometer at HFIR shown in Fig. 2A; "three different beamlines" in total (p. 2).
- Material: YbFeO3 for Fig. 2B-D; "Yb-Al-O" perovskite and garnet named as "our initial test materials" (p. 2).
- Pump cycle for Fig. 2D: laser fired every 8 neutron pulses; spectra integrated along the wave-vector direction; "difference over the last neutron pulse before the next firing of the laser" (p. 2).

Unstated (a reader would need):
- Sample: size, mass, orientation, mounting, thermal contact, thermometer position, crystal source; which of YbFeO3 or Yb-Al-O was used on WAND2 and the third beamline.
- Laser: which wavelength, power at the sample, pulse duration, duty cycle and repetition rate used for Fig. 2D; fibre transmission and absorbed fraction; the timing of the laser pulse relative to the labelled delays.
- Sample temperature under illumination (base temperature of the Fig. 2D run, and the temperature rise); cryostat cooling power; whether Fig. 2B and C were taken with the laser on or off, and how long.
- Neutron settings: incident energy, resolution, counting time, number of laser cycles summed, integration range along L, normalisation, background treatment.
- What the difference in Fig. 2D is a difference of (which frame minus which); error-bar definition; any laser-off control run with the same 8-frame cycling.
- Any measured optical (backscatter) signal; any measured timing jitter or delay between trigger and light output.
- Any measurement on HFIR or the third beamline.

## 5. Supplementary material

None supplied; the main text does not refer to any supplement. The arXiv page lists no ancillary files. The platform's own description is deferred to ref. [6], "Unpublished", and the "accompanying presentation" (Sec. I, II.C) which was not supplied; neither could be obtained. Recorded as missing, not looked for further.

## 6. Data and code availability

No statement; no data, code or analysis description is given.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| "We report a fiber-optic laser-pump neutron-probe method for momentum- and frequency-resolved magneto-optical measurements." | Abstract 1; title | 2 |
| "The technique uses inelastic neutron scattering to measure time-dependent two-point magnetization correlations, S(Q,𝝎)" | Abstract 2 | 2 |
| "after resonant photoexcitation at cryogenic temperatures" | Abstract 2 | 2 |
| "We demonstrate it by measuring nonequilibrium thermalization dynamics in Yb-based quantum magnets." | Abstract 3 | 2 |
| "Counterintuitively, the nature of the spectral shift indicates a cooling of the Yb spins by each laser pulse." | Sec. II.C, p. 2 | 3 |
| "This setup has been successfully deployed in experiments at both the Spallation Neutron Source and the High-Flux Isotope reactor across three different beamlines" | Sec. II.C, p. 2 | 2 |
| "has developed a new fiberoptic platform [2]" | Sec. I, p. 1 | 2 |

## 8. Open questions

- Q-1: What is the sample temperature during Fig. 2D, with the laser on, and how was it measured? (Fig. 2B, C are labelled 6 K and 10 K; p. 2)
- Q-2: What is subtracted from what in Fig. 2D? The 112 ms trace is exactly zero, which suggests it is the reference frame; the text says "difference over the last neutron pulse". (p. 2)
- Q-3: Where in the 8-frame cycle does the laser fire, and for how long, relative to the labels 0 to 112 ms? (p. 2)
- Q-4: Fig. 2D-G is cited but Fig. 2 has panels A to D only; are panels missing? (p. 2)
- Q-5: Is there a laser-off run with the same 8-frame cycling, to show that the frame-to-frame differences are caused by the laser? (Fig. 2D)
- Q-6: Is the shift direction of the Yb mode a calibrated thermometer, and does its sign change between 64 and 80 ms (Fig. 2D) fit a monotonic "cooling"? (p. 2)
- Q-7: Which wavelength was used for the YbFeO3 data, and is it resonant with Yb3+ in YbFeO3 (the text names resonance for the "Yb-Al-O" system)? Does Fe3+ absorb at that wavelength? (p. 2)
- Q-8: Ref. [2] is cited for the new platform and for laser-excitation experiments; does it contain either? (p. 1, 2)
- Q-9: Ref. [4] (Hua et al.) is in the list but never cited in the text; where was it intended? (p. 2)
- Q-10: Where is the evidence for the HFIR and third-beamline deployments (only one photograph, Fig. 2A)? (p. 2)
- Q-11: No backscatter optical data are shown though six fibres are provided for it. Is there any? (p. 1-2)
- Q-12: The delay labels 16, 32 ... 112 ms are multiples of 16 ms; 60 Hz gives 16.67 ms spacing. Which is right? (p. 2)
- Q-13: Neutron pulse width is given as 20~50 microseconds; what instrument setting and what source? (p. 2)
- Q-14: The schematic names a "QCW" laser, the text a diode laser modulated at 100 kHz with "square pulses"; what pulse widths and duty cycle were used? (Fig. 1, p. 2)
- Q-15: Fig. 2B and 2C cover different L ranges (to about 1.7-2.0 and to about 2.8). Are both from the same run configuration? (Fig. 2B, C)
- Q-16: Fig. 2D axis is "Intensity (cts)" with values near 10^-3, while 2B, C are "a.u."; what is normalised? (Fig. 2)
- Q-17: Abstract promises measurement of "Yb-based quantum magnets"; only YbFeO3 data are shown. (p. 1, 2)

No text addressed to a reviewer or to an AI system was found in the paper.
