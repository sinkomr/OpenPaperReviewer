# Extraction

## 1. Bibliographic header

- Title: Chemical sensing through intrinsic collective dynamics in nanocluster networks
- Authors as printed: Bo Xie, Mingxin Chen, Meng Peng, Wenhui Chen, Chengxiang Cui, Saibo Li, Min Han, Peng Mao
- Server: arXiv:2612.19488v1, submitted 11 December 2026 (abstract page, https://arxiv.org/abs/2612.19488v1). Publicly available.
- Notices: no withdrawal or correction notice seen on the abstract page. No ancillary files linked.
- File: 125 pages (main text, methods, references, supplementary figures, movies list, supplementary methods). Read as extracted text; main figures and selected supplementary figures viewed as page images.

## 2. Abstract (verbatim; the listing's abstract is the same)

"Structural evolution can change how a material responds electrically to the same chemical stimulus. Here we show that intrinsic electrical activity in disordered palladium nanocluster networks provides a complementary chemical readout. Hydrogen modulates discrete conductance activity generated under constant direct-current bias. Across 40 exposures of one network, hydrogen recruited activity even as the net conductance response repeatedly reversed sign. Using each recording's initial-air reference, a frozen linear decoder achieved 94.2% balanced accuracy across held-out fabrication batches, versus 78.5% using conductance level and its history. In situ microscopy revealed heterogeneous junction changes, and network calculations illustrated how such changes can alter the electrical visibility of local dynamics. Intrinsic electrical dynamics thus offer a chemical readout in networks with evolving conductance responses."

## 3. Figures, tables, equations

- Fig. 1 (p. 6): deposition, 10-V 4.2-h record (8,287 detections, 0.547 Hz), resistor and blank-PCB controls (0.000 Hz), bias profiles of six devices.
- Fig. 2 (p. 9): 14-V H2 record; 0.5/8/0.5-V stages (SG −2.62, −2.88, −2.50 %; ΔR 0, 20.45, 0.083 Hz); six-device rates 2.32 → 9.83 Hz; 9-concentration heatmap.
- Fig. 3 (p. 12): T15 40 exposures (SG −12.05 to +7.19 %); CO stages; Air–N2–Air.
- Fig. 4 (p. 16): decoder (Final BA 78.5, 88.0, 92.4, 94.2 %; Stage 74.2, 89.3, 90.6, 92.7 %), per-device BA, alarms.
- Fig. 5 (p. 20): three TEM images of one field (neck 3.0 → 6.2 → 4.7 nm; separations 1.7 → 1.7 → 3.1 nm and 3.8 → 5.1 → 3.8 nm), static sensitivities, two simulated cycles (15/5/4/5 and 14/8/6/8 counts), redeposition.
- Fig. S9: signed concentration correlations. S18: SMU–ADC agreement (Pearson r 0.29–0.34; F1 0.85–0.89 at 0 ms against 0.75–0.85 for time-shifted controls, read ± 0.02 from S18a). S19: development validation. S20/S21: confusion matrices and per-device H2 recall (T79: 3, 1, 4 %; T87: 23, 51, 28 %). S24: six alarm models. S32: sham-subtracted conditioning contrasts.
- Tables S1–S6: activity representations; bias grids; training-cache provenance; Stage results; current-cutoff sensitivity (10 mA: Final 80.62 vs 94.23 %); refits without unverified windows.
- Equation: S_e = ∂G_net/∂g_e = (ΔV_e/V)^2 (p. 17).

## 4. Methods

- Samples: Pd nanocluster networks on PCB spiral electrodes (~100 µm), gas-aggregation sputtering (Pt for the extension). Sample sets by experiment: DS13–DS16 (deposition); D03–D08 (bias, concentration, I–V, conditioning); T02/T03 (sequential bias); T15 (storage), T15/T26 (CO), T15/T46 (N2); D03–D06 (humidity); 24 development, 10 Stage, 16 Final devices (decoder); 18 devices (alarm); DS24–DS29 (redeposition); DH01–DH04 (isotope); P1–P3 channels (Pt); separate TEM specimens.
- Instruments: Keithley 2602B (20 or 25 ms), ADS1220 on a 40-Hz grid; MFC gas mixing; FEI Titan ETEM 300 kV, ~0.4 mbar H2.
- Processing: unsmoothed increments, |ΔG| > 0.005 G0 (most experiments) or k × initial-air scaled MAD (decoder, redeposition); logistic regression, frozen; per-run initial-air reference [2,302) s.
- Statistics: device as unit; whole-pair bootstrap within batch; sign-flip tests.
- Not stated: chamber total pressure; electron dose/beam protocol in the ETEM; how many devices were fabricated per batch and why the evaluated ones were chosen (a source-data manifest is mentioned); uncertainties on TEM dimensions.

## 5. Supplementary material

Supplied in the same PDF. Not available: Movies S1, S2; "Source Data"; the Zenodo archive (the DOI 10.5281/zenodo.25079120 had no record on 2026-12-26).

## 6. Data and code availability

"will be deposited before publication ... in Zenodo"; the paragraph ends with the placeholder "[ACCESS TO PHYSICAL SAMPLES TO BE CONFIRMED.]" (p. 26).

## 7. Headline claims

1. Intrinsic activity in Pd networks provides a complementary chemical readout (abstract; tier 2).
2. H2 modulates activity under constant d.c. bias (abstract; tier 2).
3. 40 exposures: recruitment despite sign reversal of the net response (abstract; tier 2).
4. 94.2 % balanced accuracy across held-out batches (abstract; tier 2).
5. 78.5 % for conductance level and history (abstract; tier 2).
6. In situ TEM revealed heterogeneous junction changes (abstract; tier 2).
7. Network calculations illustrate changes in electrical visibility (abstract; tier 1).
8. Intrinsic dynamics offer a chemical readout in networks with evolving responses (abstract, discussion; tier 2).

## 8. Open questions

- Q-1 (p. 13): Are the conductance-level features given the same noise-referenced normalization and sign invariance as the activity features?
- Q-2 (p. 17): Can ~0.4 mbar H2 produce nanometre-scale changes in neck width, or are beam and projection effects excluded?
- Q-3 (p. 14): Do time-shifted controls leave any event-level correspondence between the two readout chains?
- Q-4 (p. 11): Does the weaker recruitment in N2 implicate O2 (surface reaction, heating)?
- Q-5 (p. 13): How were the 26 evaluation devices chosen from those fabricated?
- Q-6 (p. 22): Does reference 41 show bias-driven link growth?
- Q-7 (p. 26): Is the data archive accessible, and what is the sample-access placeholder?
- Q-8 (p. 14): Where are the per-device crossing rates behind "each of the 26 evaluation devices"?
