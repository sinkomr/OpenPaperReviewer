# Phase 0: Extraction

Page numbers are PDF pages of `paper.pdf` (25 pages: main text pp. 1-19 with the reference list on pp. 16-19, Supplementary Information pp. 20-25 including its own reference list). Paper text is quoted from `paper.txt` (pdftotext).

## 1. Bibliographic header

- **Title:** Wavelength-selective bidirectional plasticity in self-powered Se/ZnMgO visual synapses
- **Authors as printed:** Zacharie Jehl Li-Kao, Miho Akasaka, Myeongok Kim, Kunal J. Tiwari, Antoine Moore, Mykhailo A. Koltsov, Sergio Giraldo, Saiki Kitagawa, Marcel Placidi, Taizo Kobayashi
- **Venue:** arXiv preprint, cond-mat.mtrl-sci
- **Identifier:** arXiv:2610.21618; version reviewed: v1 (submitted 15 Oct 2026; the only version at the time of review)
- **Publicly available:** yes (arXiv)
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2610.21618, opened in this run) shows a single version, no withdrawal, no comment, no journal reference, no ancillary files. No correction, expression of concern or retraction found.
- **Text addressed to a reviewer or an AI system:** none found. The paper states that Claude Opus 4.6 was used "for part of the SYNAPSYS code" (p. 16).

## 2. Abstract (verbatim, p. 1)

Artificial visual synapses combine sensing, memory and processing in a single device, but most of them need an external voltage to read the synaptic weight and light is generally able to strengthen the weight rather than to weaken it. We report here Se/ZnMgO thin film photodiodes in which the photocurrent at zero bias writes and reads the synaptic weight, with a direction of change set by the photon energy alone. At equal photon flux, 365 nm pulses increase the photocurrent by 38 % while 455 nm pulses decrease it, and the depression reaching 30 % at higher flux, with up to 19 distinguishable levels per branch and no electrical energy spent. Spectrally resolved light soaking shows that short wavelengths potentiate while low-energy light erases. The interesting property is therefore the photon energy-dependent competition between potentiation and depression, the crossover being set by the defect population of the interface. Optical simulations show that both wavelengths are absorbed within the first tens of nanometres of Se, and the stored state is erased by a reverse bias in a voltage-dependent way and by sub-gap light, which indicates that potentiation corresponds to interface defects filled with electrons, in agreement with drift-diffusion simulations. The devices also show relearning, their response is modulated by bending on flexible substrates, and a network built from the measured weight updates reaches 89 % accuracy on handwritten digit recognition without noise and 85 % with the measured noise, against 97.5 % for floating-point weights.

## 3. Figures and tables

Device: glass or PET / ITO 150 nm / ZnMgO 300 nm / Se 500 nm / MoO3 20 nm / Au 80 nm, area 8 mm2 (p. 2). Two fabrication batches: batch A (zero-bias plasticity at 365 and 455 nm; Figs 1, 2, S2, S3, Table 1) and batch B (dark conductance, spectral light soaking, electrical reset, relearning, flexible devices, zero-bias reset; Figs 3, 5, 6, S1, S4).

**Fig. 1 (p. 4).** (a) stack schematic. (b) Photocurrent per pulse at 0 V, trains of 60 pulses, 5 ms, 20 Hz, 365 and 455 nm at equal flux 3.2e14 cm-2 s-1, "recorded three minutes apart on the same device". (c) Same normalised to mean of pulses 3-5 (I_ref), plus 455 nm at 1.5e15 cm-2 s-1.
- Text: pulses 3-5 mean 600 nA (365 nm) and 611 nA (455 nm); EQE "about 15 %"; +38 % (365), -22 % (455), -30 % at 4.7x flux.
- Read from Fig. 1b (300 dpi crop): 365 nm rises from about 600 to about 820 nA at pulse 60 (+37 %, +/-2 %); 455 nm falls from about 610 to about 480 nA (-21 %, +/-2 %). Fig. 1c end values: 365 nm 1.37-1.38; 455 nm 3.2e14 about 0.78-0.80; 455 nm 1.5e15 about 0.70. Pulse 1 of 365 nm in Fig. 1c reads about 1.24 (excluded).
- Order of the two trains and the rest before each are not stated.

**Fig. 2 (p. 5).** Photocurrent vs pulse number at maximum flux of each LED (365 nm 3.1e14; 455 nm 1.5e15). (a,b) frequency 5/10/20 Hz at 40 ms pulses, 80 pulses. (c,d) pulse duration 10-45 ms at 20 Hz, 60 pulses.
- Text: 365 nm plateau about 906 to 963 nA from 5 to 20 Hz; 455 nm end-of-train 474 nA (5 Hz) to 402 nA (20 Hz); 434 to 399 nA from 25 to 45 ms.
- Read: Fig. 2c plateaus about 1050 nA (10 ms) to about 1200 nA (45 ms) at the same flux; Fig. 2b/d first pulses of 455 nm trains about 600-640 nA in every run.

**Fig. 3 (p. 6, batch B).** (a) Change of dark current (%) after successive 5 min exposures at 1450, 850, 660, 530, 505, 455, 365 nm (in that order), read at 1.0 V, 0.5 V and 0.7 V ("second series"); error bars are the standard error over a +/-0.03 V window. (b) Dark current at 1.0 V after the 365 nm exposure: +208 %, +174 % (+20 min dark), +144 % (+30 min dark, i.e. 50 min of dark in total, as the text says), +66 % (40 min 1450 nm), +29 %, -6 %.
- Read from Fig. 3a (+/- 10 %): 1.0 V series: 530 nm about -10, 505 nm about 0, 455 nm about +58, 365 nm +208. 0.5 V series: 530 nm about +32 (bar about 0 to 70), 505 nm about +44 (bar about 0 to 85), 455 nm about +79 (bar about 30 to 125), 365 nm about +372 (bar about 260 to 480). 0.7 V series: 365 nm about +165. All three series about -20 to -30 % at 660 nm and 850 nm.
- Text: potentiation "sets in at a photon energy between 2.45 (505 nm) and 2.73 eV (455 nm) for this batch"; changes below "about 20 %" are called drift.

**Fig. 4 (p. 7).** Transfer-matrix optics. (a) absorptance, Mg0.26Zn0.74O. (b) fraction absorbed in Se and ZnMgO vs Mg fraction. (c) generation profile in Se.
- Text: ZnO (x = 0): 81 % of 365 nm absorbed in the window, 0.3 % reaches Se. x >= 0.12: Se absorbs 55-72 % at 365 nm and about 68 % at 455 nm; absorption depth in Se 10.5 nm (365) and 23 nm (455); 59 % within first 50 nm of Se at both; 21-29 % of 365 nm photons and 13 % of 455 nm photons within first 5 nm (505 nm 12 %, 530 nm 10 %). Photocurrent ratio at start of trains 0.98.

**Fig. 5 (a,b p. 9; c-e p. 10; batch B).** (a,b) Zero-bias photocurrent during 10 s exposures at 455 nm; ten exposures; dark rest (grey) or -1 V in dark (red). (c) Current at 0.5 V read bias after a 3 s train (100 Hz, 5 ms), 1 s reset at indicated voltage. (d) Residual fraction R at 2 s and 20 s. (e) R after 25 Hz reset pulses for 5 s.
- Text: ten exposures raise the photocurrent "by about 30 to 50 %"; 40 % of the change remains after 5 min and about 2 % after 20 min (dark); with -1 V only 8 % remains after 5 min; "a second period under bias brings the photocurrent 38 % below its initial value".
- Read from Fig. 5b (300 dpi crop, +/-0.02): grey peak 1.29 at about 3.5 min, 1.11 at 8.5 min, 1.005 at 23.5 min; red peak 1.53 (first series), 1.035 at 9.3 min, minimum 0.79 at 14.3 min, then rising to 1.45. The two nominally identical first series reach 1.29 and 1.53.
- Fig. 5d: R at 20 s about -0.2 (0 V) to about -1.0 (-1.4 V); dashed no-reset lines about +0.4 (2 s) and +0.05 (20 s). Fig. 5e: R (0.5 s) 0.56 at -0.25 V to 0.31 at -1 V.

**Fig. 6 (p. 11, batch B, 455 nm).** (a) Conductance at 0.5 V during two trains (10 Hz, 5 ms; 5 s then 10 s, 10 s dark between) at six power densities 0.06-5.61 mW cm-2. (b) t1/t2 and fraction retained. (c) Initial rate. (d) PET device, flat/compressive 2.5 mm/tensile 2.5 mm/tensile large/flat after; train of 1000 pulses at 160 Hz; read bias about 0.7 V. (e) change at end of 100-pulse trains vs frequency.
- Text: change after first train 0.4 to 1.3 uS; 40-50 % retained; second train recovers the first-train level in 0.6-1.4 s vs 5 s (3.5-8x); initial rate 0.17 to 0.77 uS/s between 0.3 and 5.61 mW cm-2; rate ratio train 2/train 1 0.57-0.64 below 1 mW cm-2 and 0.76-1.11 above 2 mW cm-2; powers measured in sequence, lowest to highest, on one device.
- Read from Fig. 6b: t1/t2 about 4.4, 8.2, 6.9, 3.5, 6.3 (non-monotonic); Fig. 6c: train 2 rate at 0.06 mW cm-2 about 0.011 uS/s vs train 1 about 0.13 uS/s (ratio about 0.09, not mentioned in text).
- Fig. 6d text: "response under illumination" 28 % flat, 17-24 % at 2.5 mm, 12 % large, 21 % flat after; "stored change" 12.3 % flat, 7-8 % in all bent states, 6.9 % flat after. Read: about 27.5, 17.5, 24, 12.5, 21 %. Single device, one measurement per state.
- Fig. 6e: change 1-6 % at end of 100 pulses; compressive curve peaks at about 5.7 % at 5 Hz with large error bar; open symbols = "weak onset".

**Fig. 7 (pp. 12-13).** (a,b) soft-bound fits to Fig. 1b trains. (c) weight change per pulse vs state. (d-g) simulated 50 x 35 array image write/erase. (h) MNIST accuracy per epoch.
- Text: potentiation alpha = 2.5 +/- 0.6, R2 = 0.97, nu = 0.14; depression nu = 0.63 (not saturated in 60 pulses; exponent "not well constrained"); image correlation 0.88; uniform 455 nm exposure (58 pulses) removes 78 % of contrast; MNIST 88.7 +/- 1.0 % (ten seeds), 85 +/- 2 % with scatter, 73.4 +/- 9.3 % and 73.8 % for 10 ms pulses; floating point 97.5 %. Q = 22 pulses per window "not optimised".

**Table 1 (p. 13, caption "batch A, zero bias").** Metrics: x1.38 potentiation; x0.78 / x0.70 depression; levels 15 / 6 (5 ms) and 9 / 19 (10 ms); nu 0.14 / 0.63; EQE about 15 %; 56-70 nJ per pulse; electrical energy for writing and reading 0; relaxation (batch B) 40 % left after 5 min, 2 % after 20 min; relearning speed-up 3.5 to 8; MNIST 88.7 % (85 %) / 97.5 %.
- Level definition (p. 13, S2): (excursion of fitted train between pulse 3 and last pulse) / (2 sigma, sigma = pulse-to-pulse std of last 20 pulses after linear detrend) + 1. Values: pot. 270 nA, sigma 9.3 nA (15); dep. 139 nA, sigma 13.3 nA (6); 10 ms: pot. 226 nA, 13.1 nA (9); dep. 471 nA, 12.8 nA (19).
- Recomputed: 270/18.6 + 1 = 15.5; 139/26.6 + 1 = 6.2; 226/26.2 + 1 = 9.6; 471/25.6 + 1 = 19.4 (all truncated, not rounded, to the printed values).
- Energy per pulse recomputed: 0.17 mW cm-2 x 0.08 cm2 x 5 ms = 68 nJ; 3.2e14 photons cm-2 s-1 at 2.73 eV = 0.14 mW cm-2, x 0.08 cm2 x 5 ms = 56 nJ; 0.66 mW cm-2 x 0.08 cm2 x 10 ms = 0.53 uJ. Agree with 56-70 nJ and "up to 0.5 uJ".
- EQE recomputed: 600 nA / (3.2e14 x 0.08 cm2 x 1.602e-19 C) = 14.6 %. Agrees.

**Table 2 (pp. 14-15).** Comparison of self-powered (SP), all-optical bidirectional (AOB), wavelength-selective sign reversal (WSR) and mechanical modulation (MM) in refs [11-21, 38-42] and this work: "Yes, Yes, Yes (365/455 nm), Yes" for this work. Footnotes a-d.

**Supplementary (pp. 20-25).**
- Fig. S1 (p. 20): dark current at 0.5 V, 548 s, mean 5.002 uA, sd 0.044 uA (0.9 %), drift +0.06 % per minute (batch B).
- Fig. S2 (p. 20): batch A, 10 ms pulses, 20 Hz, 60 pulses; 365 nm at 3.1e14 and 455 nm at 1.5e15, "recorded three minutes apart". Read: 365 nm from about 650 (pulse 1, excluded) rising to about 1150 nA; 455 nm from about 1750 (pulse 1) and about 1650 (pulse 3) falling to about 1190 nA. The two trains end at the same level, +/- 50 nA.
- Fig. S3 (p. 21): raw samples (3 to 5 per pulse) and extracted values for the runs of Fig. 1b. Read at 300 dpi: in the 365 nm run the samples within a pulse block span about 570 to 950 nA at late pulses (lowest sample about constant at 570-600, highest rising from about 700 to about 950); in the 455 nm run the upper samples go from about 650 to about 570 nA while a lower cluster falls from about 450-490 to about 300-340 nA after pulse 33, and extracted means fall from about 600 to about 480 nA.
- S4 / Fig. S4 (p. 22): forward bias +0.7 V in the dark between series raises I/I1 to about 2.0-2.1; run described as contaminated by a short negative bias "according to the laboratory notes", "qualitative indication only".
- S5 / Fig. S5 / Table S1 (pp. 22-23): SCAPS-1D, calibrated EQE 14.4 / 15.1 % (Eg 3.6 eV) and 12.2 / 14.0 % (3.9 eV) at 365 / 455 nm; window doping 1.5e17 (3.6 eV) or 5e16 (3.9 eV) cm-3 "calibrated"; interface charge change as donor density in a 5 nm slab; model has no leakage (dark current about 1e3 below measured). Fig. S5: Jsc ratio vs delta-Q.
- S6 / Fig. S6 / Table S2 (pp. 23-25): network details; differential pair W = wmax (g+ - g-), each branch state normalised "to the window of its own branch"; open-loop updates; read/write noise = plateau scatter / window (0.024, 0.093 for 5 ms; 0.038, 0.016 for 10 ms). Table S2: Q = 22: 88.7 +/- 1.0 (no noise), 85.1 +/- 2.3 (write noise); Q = 11 selected: 89.8 +/- 0.2 / 87.5 +/- 0.8; 10 ms, Q = 22: 73.4 +/- 9.3 / 73.8 +/- 5.1; Q = 1.4 selected: 88.4 +/- 0.5 / 88.0 +/- 0.5.

## 4. Methods (as stated)

Samples and instruments (pp. 2-3):
- ITO/ZnMgO/Se/MoO3/Au on soda-lime glass and 125 um PET; ZnMgO sputtered, rest evaporated, "followed by annealing"; full fabrication in Ref. [22].
- Two batches with "the same stack": A measured "December 2024", B "January 2024".
- Thorlabs fibre-coupled LEDs (365, 455 nm; 1450, 850, 660, 530, 505 nm for spectral soaking), waveform-generator driven. Maximum flux 3.1e14 cm-2 s-1 at 365 nm (0.17 mW cm-2) and 1.5e15 at 455 nm (0.66 mW cm-2); both set to 3.2e14 for comparison.
- Keysight 34461A DMM, triggered per pulse, 3-5 samples per pulse; pulse value = mean of samples while LED on; samples below 50 % of the local bright level excluded; spurious triggers discarded; blocks with shifted timing or deviating by > 4 robust sd from running median shown open and excluded from fits; first two pulses of each train excluded; relative changes referenced to mean of pulses 3-5; same rule for every run; runs of a series separated by "one to a few minutes" in the dark.
- Dark conductance (batch B): read bias 0.5 V (reset, relearning) or about 0.7 V (flexible), G = I/Vread; Fig. S1 for read stability.
- Spectral soaking: I-V curves in the dark before and after successive 5 min exposures at 1450, 850, 660, 530, 505, 455, 365 nm in this order, then 1450 nm exposures.
- Flexible devices: bending stage of Ref. [22]; 2.5 mm compression, 2.5 mm tension, larger tension; each state measured once; flat state re-measured after.
- Optics: SOLEY transfer-matrix; MgxZn1-xO optical constants for x = 0, 0.12, 0.26, 0.38 from ellipsometry [24]; Mg fraction of the sputtered layer "not known precisely"; LEDs as Gaussians 9 and 18 nm FWHM.
- Drift-diffusion: SCAPS-1D, Table S1.
- Network: SYNAPSYS soft-bound fits, NeuroSim nu, 784-100-10 perceptron on MNIST, ten seeds (twenty with noise).

Left unstated:
- Order and rest durations of the two trains of Fig. 1b and Fig. S2, and whether the device state was reset between them.
- Number of devices, and number of repeats per condition, in batch A and batch B; no statistics across devices anywhere.
- DMM integration time (NPLC), range, sample timing relative to LED edges, LED rise/fall time, and photoresponse time of the device; sampling phase within the pulse.
- Mg fraction, annealing conditions, interface treatment; batch differences (only dates and "same stack"); batch B date "January 2024" precedes batch A "December 2024".
- Maximum power density in batch B (Fig. 6a goes to 5.61 mW cm-2, above the stated 0.66 mW cm-2 maximum of the 455 nm LED); LED used in batch B.
- Light-spot size, uniformity and how the "8 mm2 illuminated" EQE assumption was checked.
- Which measurements (Figs 3, 5, 6) were made on the same physical device.
- Fitting uncertainties other than alpha; how the 10 % device-to-device variability was chosen.
- Dark control for the bias-interrupt experiments (Fig. 5c-e), and for the sequence of 1450 nm exposures (Fig. 3b) without a prior 365 nm exposure.

## 5. Supplementary material

Supplied: the Supplementary Information is appended to the PDF (pp. 20-25): Figs S1-S6, Tables S1-S2, Sections S1-S6, with a reference list [1]-[3]. Every supplementary item cited in the main text (Figs S1, S2, Table S1, Fig. S5, Section S6) is present. The raw data and processing scripts are not available (see 6). Not supplied: raw DMM sample files; SYNAPSYS input files (code is linked on GitHub, not opened here as the brief forbids repository searches beyond the paper and literature). No ancillary files on arXiv.

## 6. Data and code availability

"Raw measurement data for all figures, together with the processing scripts, will be deposited in the SOLIS project community on Zenodo ... upon publication" (p. 16); SYNAPSYS code cited at a GitHub URL, Ref. [26], marked "(n.d.)".

## 7. Headline claims

- H1: At equal photon flux 365 nm pulses potentiate (+38 %) and 455 nm pulses depress (-22 %) the zero-bias photocurrent (Abstract; Sec. 3.1; Fig. 1b). Tier 2.
- H2: "a direction of change set by the photon energy alone" (Abstract; Sec. 3.1, Conclusions). Tier 3: exceptional, requires excluding history, dose, flux and batch effects.
- H3: Depression reaches 30 % at 4.7x flux; "up to 19 distinguishable levels per branch" (Abstract; Table 1). Tier 2.
- H4: "no electrical energy spent" for writing and reading (Abstract; Table 1; Conclusions). Tier 2.
- H5: Spectrally resolved light soaking shows that short wavelengths potentiate while low-energy light erases (Sec. 3.2; Fig. 3). Tier 2.
- H6: The crossover is set by the defect population of the interface, so the batch-to-batch shift "is less a lack of reproducibility ... but ... a direct consequence of its defect origin" (Sec. 3.2). Tier 3.
- H7: Both wavelengths are absorbed within the first tens of nanometres of Se (Sec. 3.2; Fig. 4). Tier 1.
- H8: Reverse-bias and sub-gap-light erasure "indicates that potentiation corresponds to interface defects filled with electrons, in agreement with drift-diffusion simulations" (Abstract; Sec. 3.2; Fig. 5; Fig. S5). Tier 3.
- H9: The devices show relearning (Sec. 3.3; Fig. 6a-c). Tier 2.
- H10: The response is modulated by bending and the device keeps operating as a synapse on a flexible substrate (Sec. 3.3; Fig. 6d,e). Tier 2.
- H11: A network built from the measured weight updates reaches 89 % (no noise) and 85 % (measured noise) accuracy on MNIST against 97.5 % floating point (Sec. 3.3; Fig. 7; S6). Tier 2.
- H12: Novelty: combination of zero-bias reading, wavelength-selective bidirectional plasticity, electrical reset and flexible operation in a single solid-state junction; light soaking "can be used as a functional and spectrally controllable memory" and "other photovoltaic material systems may be used in the same way" (Sec. 3.3 Table 2 text; Conclusions). Tier 2 for the novelty, tier 3 for the generalisation.

Note added in Phase 2: in the registry the headline flag is given to H1 (B-02, B-12), H2 (B-03), H5 (C-04), H6 (C-06), H7 (D-03), the voltage-dependent reset observation and H8 (E-07, E-13); H3, H4 (levels, energy), H9 to H12 (relearning, bending, network, novelty) are listed above because the abstract or conclusions mention them but are flagged non-headline, since the title and the central finding do not depend on them.

## 8. Open questions

- Q-1: What was the order and the rest time between the 365 nm and 455 nm trains of Fig. 1b and Fig. S2, and does the 455 nm "depression" start from a state left by the 365 nm train? (p. 4, p. 20)
- Q-2: In Fig. S2 the 365 nm and 455 nm trains converge to about the same photocurrent (about 1150-1190 nA); is the direction set by the starting state relative to a dose-dependent steady level rather than by photon energy alone? (p. 20)
- Q-3: Absolute photocurrent of 455 nm trains at the same nominal flux (1.5e15) is about 600-640 nA in Fig. 2b/d (first pulses) and about 1750 nA in Fig. S2; what changed between series? (pp. 5, 20)
- Q-4: Fig. S3 shows the samples within a pulse block spanning about 570-950 nA (365 nm) and a lower sample cluster falling from about 480 to about 320 nA (455 nm); does the extracted "photocurrent" change reflect response kinetics or sampling phase, and does the result hold for steady-state current? (p. 21)
- Q-5: 455 nm potentiates in batch B (Fig. 3a, Fig. 5) and depresses in batch A (Fig. 1b); was the sign tested against flux, pulse length, history and device-to-device spread within one batch? (pp. 4, 6, 9)
- Q-6: The text puts the batch B crossover between 505 and 455 nm, but at 0.5 V read the 530 and 505 nm exposures show about +32 % and +44 % (error bars reaching 0), above the "about 20 %" noise level; does the crossover depend on read voltage? (p. 6)
- Q-7: Fig. 5b: text says the second bias period brings the photocurrent "38 % below its initial value"; the figure reads about 0.79 (21 % below). Which normalisation applies? And why do the two nominally identical first series peak at 1.29 and 1.53? (p. 9)
- Q-8: Fig. 5c-e: is there a control with the same bias interruption and no light train, to separate a generic bias-transient undershoot from the stored state? (p. 10)
- Q-9: Relearning, bending and the electrical reset experiments (Figs 5c-e, 6) use a 0.5-0.7 V read bias on batch B; how do they bear on "self-powered" operation, and why does Fig. 6a go to 5.61 mW cm-2 when the maximum stated is 0.66 mW cm-2? (pp. 3, 11)
- Q-10: Is the "relearning speed-up" (3.5-8x) anything more than retention of 40-50 % of the first-train change, given that the second-train initial rate is lower than the first at low power (ratio 0.57-0.64; about 0.09 at 0.06 mW cm-2)? (p. 11)
- Q-11: Bending: with one device and one measurement per state, can the reversible part (response under illumination 12 to 21 %) be separated from ITO damage, and does the stored change (12.3 to 6.9 %) show any mechanical modulation at all? Table 2 lists MM "Yes". (pp. 11, 14)
- Q-12: Network simulation: the 365 nm and 455 nm branches are measured as separate trains from the rested state and normalised to their own windows; has a single device been driven up and down in sequence, and is depression of a previously potentiated device measured in batch A? (pp. 12, 23)
- Q-13: Dates: batch B "January 2024" precedes batch A "December 2024"; typo? (p. 2)
- Q-14: Equal flux 3.2e14 exceeds the stated maximum 3.1e14 cm-2 s-1 of the 365 nm LED (3 %); within calibration? (p. 2)
- Q-15: "Up to 19 distinguishable levels per branch" comes from the 10 ms depression train, whose potentiation counterpart has 9 levels and a different flux; at equal flux the figures are 15 and 6. Is the abstract wording ("per branch") a maximum over conditions? (pp. 1, 13)
- Q-16: The metric "levels" is excursion / 2 sigma + 1 on one train; can the levels be addressed individually and reproducibly from a given starting state? (pp. 13, 20)
- Q-17: "Table 1" caption says batch A but includes batch B rows (relaxation, relearning); retention for batch A at zero bias is not given (Fig. 2 first pulses suggest recovery within minutes). (p. 13)
- Q-18: Optical energy per pulse is 56-530 nJ at 8 mm2; the statement that it "is expected to scale with the device area" is untested. (p. 13)
- Q-19: SCAPS: the model is calibrated to EQE by window doping and the reproduction of x1.38 and x0.78 is by a free interface-charge change of 2-13e10 q cm-2; can the model discriminate the proposed defect mechanism from other charge-sign mechanisms? (p. 8, Fig. S5, p. 23)
