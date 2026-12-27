# Extraction

## 1. Bibliographic header
- **Title:** 24-hr Solid-State Power Generation with Self-Adaptive Tunable Radiative Coatings
- **Authors:** Ken Araki, Liping Wang
- **Venue:** arXiv preprint (cond-mat.mtrl-sci)
- **Identifier:** arXiv:2609.36983v1, submitted 29 Sep 2026; 21 pages; public.
- **Notices:** none on the arXiv listing (https://arxiv.org/abs/2609.36983v1), checked in this run.

## 2. Abstract
In the PDF (verbatim, from the text extraction):

> Day-night solid-state power generation is experimentally demonstrated with thermoelectric generators integrated with a tunable radiative coating, which switches between a selective solar absorber during daytime and a radiative cooler during nighttime by temperature without any external control. The self-adaptive radiative coating is carefully designed with thermochromic VO2 thin film on heavily doped silicon substrate along with a phase-shifting silicon spacer in between, whose physical mechanism is elucidated. The fabricated coating exhibits a high solar absorptivity of 0.90 and a low infrared emissivity of 0.23 during daytime, and a high emissivity of 0.85 at night, resulting in large emissivity change of 0.62 within the atmospheric transparency window upon metal-to-insulator phase transition. From outdoor tests in a high vacuum apparatus, the tunable radiative coating in 35- mm squared size achieves 1.64 W/m2 power generation around noon time from a stack of commercial thermoelectric modules of 15 mm squared, which is 28% more from that with a black absorber. At night, it produces 26 mW/m2 power in vacuum, outperforming the black emitter by 63%. Even exposed the ambient with convective loss, the 2-inch-round tunable coating generates power of 0.48 W/m2 at noon time, 14% more than the black absorber of the same size. The tunable radiative coating covered thermoelectric modules produces open circuit voltages from 433 mV to -62 mV in vacuum and from 300 mV to -51 mV in ambient through 24-hr continuous outdoor tests.

The arXiv listing abstract differs: it says "which is **32%** more from that with a black absorber" (PDF: 28%) and "it produces 26 mW/m2 power, outperforming the black emitter" (PDF: "26 mW/m2 power in vacuum").

## 3. Figures and equations
Values marked "read" were taken from crops of 300-600 dpi renderings.
- **Fig. 1 (p. 16):** A concept, ideal spectra (solar band 0.3-2.5 um). B layer stack and modelled spectra; bare-HDSi emissivity maximum about 0.84 at 6.1 um (read); metallic absorptivity about 0.70 at 1.6 um, 0.45 at 2.5 um (read).
- **Fig. 2 (p. 17):** A design maps; B bare HDSi measured (minimum 0.165 at 4.8 um), 400 nm Si/HDSi measured, calculated 100-400 nm; C phase shift; D "calculated" reflectance with and without VO2; E field maps.
- **Fig. 3 (p. 18):** A photo and process; B absorptivity 0.4-1.6 um (0.89 at 95 C; about 0.50 at 1.6 um); C emissivity 2-20 um; D emissivity 8-14 um, 0.85 and 0.23, about 0.42 at 75 C on heating; E derivative, 74 and 66 C; F thermal images.
- **Fig. 4 (p. 19):** panels printed as A, B, C (night temperatures), C (day I-V), D (night I-V); caption letters are A-E. Day vacuum: tops 114 and 98.5 C, q_sun 928/930 W/m2, peaks 1.65 (coating, 6 Nov) and 1.25 W/m2 (black, 2 Nov); Voc about 410 and 370 mV. Night vacuum: peaks 23.0 (coating, 31 Oct) and 13.4 mW/m2 (black, 30 Oct), +/-0.3; Voc 42 and 32 mV at 5 am; top about 11 and 10.4 C, base 18 C.
- **Fig. 5 (p. 20):** Day ambient: tops 87 and 67 C; peaks 0.484 (coating, 23 Jul) and 0.40 W/m2 (black, 22 Jul), +/-0.01. Night coating only: vacuum 20.3 mW/m2 (2 Jul), ambient 12.1 mW/m2 (1 Jul); about 10 K both; Voc 55 and 42 mV.
- **Fig. 6 (p. 21):** 24 h Voc: 433/-62 mV (vacuum, 9 Nov), 300/-51 mV (ambient, 23 Jul).
- **Equations (p. 10, unnumbered):** total phase, layer phase, three-layer reflection coefficient.

## 4. Methods (pp. 10-11)
- **Samples:** tunable coating (VO2TRC) 35 mm square and 2-inch; black foil (Actar Metal Velvet); metafilm solar absorber (MetaSA, 2-inch); LiF wafer (2-inch, 500 um); 200 nm Al backing on all.
  - Abstract: coating 35 mm and 2-inch, black. Results: all four. Conclusion: coating, black, MetaSA, LiF. Figures show outdoor data for the coating and black only; MetaSA and LiF outdoor data are in Figs. S4, S5.
  - Number of coating samples per size is not stated.
- **Stack:** 16 TEG modules (15 mm square) in series on a water block; thermal paste.
- **Instruments:** integrating sphere with tunable source; FTIR with Harrick Seagull; Keithley 2400; thermistors; FLIR E8-XT infrared camera for night sample temperature; pyranometer.
- **Procedures:** vacuum below 0.01 Pa; quartz window by day, ZnSe by night; ambient runs with polyethylene film; 20 degree tilt by day only.
- **Not stated:** number of repeats; uncertainties (except 0.90+/-0.01); temperature sensor accuracy and calibration; emissivity settings of the camera per sample; wind; ambient air temperature in most runs; FTIR angle and reference; I-V sweep timing.

## 5. Supplementary material
Referred to: Figs. S1-S5, Table S1. None supplied; the arXiv listing page fetched in this run shows no ancillary files. No published version was found.

## 6. Data and code availability
"The data to support the findings of this work is available upon reasonable request." No code statement.

## 7. Headline claims
F-01 (tier 2), B-02 (2), B-05 (2), B-06 (2), C-03 (2), C-04 (2), D-02 (2), D-03 (2), C-07 (2), C-08 (2), E-05 (2), E-06 (2), F-02 (2), F-03 (2). Ids are those of the registry.

## 8. Open questions
- Q-1: Do the night peak powers in Fig. 4 (p. 19) equal the 26 and 16 mW/m2 of the text (p. 7-8)?
- Q-2: Why is the listing abstract's daytime gain 32% and the PDF's 28%?
- Q-3: How can equal temperature differences give different night powers (p. 7)?
- Q-4: Over what wavelength range is the 0.90 absorptivity defined (p. 5)?
- Q-5: Is the green curve of Fig. 2D calculated (p. 17)?
- Q-6: Is the night ambient comparison with black reported anywhere (p. 9)?
- Q-7: Is ref. [9] the recipe for the metafilm absorber (p. 10)?
- Q-8: Are the values quoted from [20] and [24] those of the sources (p. 2)?
- Q-9: Is the 2-inch area ratio 8.4 (p. 7)?
- Q-10: Is VO2 400 nm or 300 nm thick in the phase calculation (p. 5)?
No text addressed to a reviewer or AI system was found.
