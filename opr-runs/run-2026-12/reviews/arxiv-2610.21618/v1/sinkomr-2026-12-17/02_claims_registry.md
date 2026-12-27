# Phase 2: Claims registry

58 claims in 8 groups. Quotes are taken from `paper.txt` and trimmed with ellipses only where marked. Headline flag: claims that the title and the abstract's main findings depend on (the bidirectional wavelength-dependent plasticity at zero bias, its attribution to photon energy, the spectral and crossover claims, the optical-absorption statement, the mechanism sentence of the abstract and its supporting observation). Quantitative metrics (levels, energy), relearning, bending, the network simulation and the novelty statements are flagged non-headline: the abstract mentions them, but the title and the central finding do not depend on them.

## Group A: Device, protocol and data processing

### A-01
- **Text (verbatim):** "The device stack consists of ITO (150 nm) / ZnMgO (300 nm) / Se (500 nm) / MoO3 (20 nm) / Au (80 nm), with an active area of 8 mm2."
- **Location:** Sec. 2, p. 2
- **Type:** method
- **Tier:** 1, standard device description
- **Headline:** no
- **Evidence offered in the paper:** stated; "full fabrication details are given in Ref. [22]"
- **References cited for it:** [22]
- **Supplementary material:** not needed
- **Checklist items:** P-1

### A-02
- **Text (verbatim):** "The value assigned to each pulse is the mean of the samples taken while the LED is on; samples below 50 % of the local bright level (LED rising edge, or sample taken after the LED switched off) are excluded"
- **Location:** Sec. 2, p. 2; S3, p. 21
- **Type:** method
- **Tier:** 2, every plasticity number depends on this extraction
- **Headline:** no
- **Evidence offered in the paper:** S3 text and Fig. S3 (raw samples of the runs of Fig. 1b)
- **Depends on:** none
- **Supplementary material:** partly needed; available (S3, Fig. S3); raw sample files not available
- **Checklist items:** P-9, P-10, P-11, P-19, P-23, P-24

### A-03
- **Text (verbatim):** "The first two pulses of each train are treated in the same way: at the start of a train, the timing of the trigger with respect to the LED pulse was not stable and the first pulse after a rest in the dark rises more slowly, so that their values cannot be compared with the rest of the train."
- **Location:** Sec. 2, p. 2; S3, p. 21
- **Type:** method
- **Tier:** 1, a disclosed exclusion rule
- **Headline:** no
- **Evidence offered in the paper:** Fig. S3 sample patterns; open symbols in Figs 1, 2, 7
- **Supplementary material:** partly needed; available
- **Checklist items:** P-9, P-22

### A-04
- **Text (verbatim):** "The maximum photon flux available at the sample was 3.1 × 1014 photons cm−2 s−1 at 365 nm (0.17 mW cm−2) and 1.5 × 1015 photons cm−2 s−1 at 455 nm (0.66 mW cm−2). For the comparison of the two wavelengths, both fluxes were set to 3.2 × 1014 photons cm−2 s−1."
- **Location:** Sec. 2, p. 2
- **Type:** method
- **Tier:** 1, standard calibration statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no calibration instrument, date or uncertainty)
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-16

### A-05
- **Text (verbatim):** "The qualitative behaviour is reproduced over the devices which we fabricated, but the crossover photon energy changes between the two fabrication batches."
- **Location:** Sec. 4, p. 14
- **Type:** observation
- **Tier:** 2, reproducibility across devices
- **Headline:** no
- **Evidence offered in the paper:** asserted; no count of devices; Fig. 1 (batch A), Fig. 3 and Fig. 5 (batch B)
- **Supplementary material:** not needed
- **Checklist items:** P-20, P-21

### A-06
- **Text (verbatim):** "which corresponds to an external quantum efficiency of about 15 % if the whole area is illuminated"
- **Location:** Sec. 3.1, p. 4; Table 1
- **Type:** quantity
- **Tier:** 1, a unit conversion
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b (600 nA at 3.2e14 photons cm-2 s-1 on 8 mm2)
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17

## Group B: Zero-bias plasticity in batch A (Figs 1 and 2, Table 1)

### B-01
- **Text (verbatim):** "At the beginning of the trains (mean of pulses 3 to 5), the two wavelengths give similar photocurrents, 600 nA at 365 nm and 611 nA at 455 nm"
- **Location:** Sec. 3.1, p. 4; Fig. 1b
- **Type:** observation
- **Tier:** 1, a reading of a plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### B-02
- **Text (verbatim):** "the photocurrent increases by 38 % under 365 nm (potentiation), with most of the change happening within the first 20 pulses, while it decreases by 22 % under 455 nm (depression)"
- **Location:** Sec. 3.1, p. 4; Abstract; Fig. 1b,c; Table 1
- **Type:** observation
- **Tier:** 2, a new result within an established framework (light-soaking photodiode)
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b,c; Fig. S3 raw samples
- **Depends on:** A-02, A-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-7, P-11, P-19, P-20, P-24

### B-03
- **Text (verbatim):** "with a direction of change set by the photon energy alone"
- **Location:** Abstract; Sec. 3.1, p. 4 ("achieve bidirectional control through the spectrum of only the optical stimulus"); Conclusions, p. 15
- **Type:** interpretation
- **Tier:** 3, the sign of the change is attributed to photon energy and to nothing else (flux, dose, history, starting state, sample)
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1b,c and Fig. S2 (two wavelengths, one device, batch A); Fig. 3 and Fig. 5 (batch B); optical simulations, Fig. 4
- **Depends on:** B-02, C-04, C-06, D-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-7, P-8, P-12, P-14, P-16

### B-04
- **Text (verbatim):** "The depression becomes stronger when the flux is increased by a factor of 4.7, reaching a decrease of 30 % (Figure 1c)."
- **Location:** Sec. 3.1, p. 4; Fig. 1c
- **Type:** observation
- **Tier:** 1, a reading of a plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### B-05
- **Text (verbatim):** "Under 365 nm light, the photocurrent saturates within about ten pulses whatever the frequency (5 to 20 Hz) and the pulse duration (10 to 45 ms), and the plateau increases slightly with the photon dose, from about 906 to 963 nA between 5 and 20 Hz (Figure 2a,c)."
- **Location:** Sec. 3.1, p. 5; Fig. 2a,c
- **Type:** observation
- **Tier:** 1, a reading of a plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,c
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-18

### B-06
- **Text (verbatim):** "Under 455 nm light, the depression is slower and extends over the whole train, and it depends more strongly on the pulse parameters: higher frequencies give a faster and deeper depression, the photocurrent at the end of the train going from about 474 nA at 5 Hz to 402 nA at 20 Hz (Figure 2b)"
- **Location:** Sec. 3.1, p. 5; Fig. 2b,d
- **Type:** observation
- **Tier:** 1, a reading of a plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b,d
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-17, P-18

### B-07
- **Text (verbatim):** "These results show that the asymmetry between a fast, saturating potentiation and a slower, more gradual depression is a strong feature of the device, and that the rate of plasticity can be tuned through the number of photon delivered per pulse."
- **Location:** Sec. 3.1, p. 5
- **Type:** interpretation
- **Tier:** 2, a generalisation of Fig. 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a-d
- **Depends on:** B-05, B-06
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### B-08
- **Text (verbatim):** "with up to 19 distinguishable levels per branch"
- **Location:** Abstract; Conclusions; Sec. 3.3 and Table 1, p. 13; S2, Fig. S2
- **Type:** quantity
- **Tier:** 2, a quantity derived by a stated rule
- **Headline:** no (a metric; the title and the central finding do not depend on the count)
- **Evidence offered in the paper:** Table 1; S2; Fig. 1b; Fig. S2
- **Depends on:** A-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-4, P-17, P-23

### B-09
- **Text (verbatim):** "No electrical energy is spent for writing or reading however."
- **Location:** Sec. 3.3, p. 13; Abstract ("no electrical energy spent"); Table 1; Conclusions
- **Type:** quantity
- **Tier:** 2, an energy claim used as a selling point
- **Headline:** no
- **Evidence offered in the paper:** operation at 0 V; optical energy per pulse given in the preceding sentence
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-10
- **Text (verbatim):** "The incident optical energy is 56 to 70 nJ per pulse at equal flux and up to 0.5 µJ for the 10 ms pulses at maximum flux, for an area of 8 mm2"
- **Location:** Sec. 3.3, p. 13; Table 1
- **Type:** quantity
- **Tier:** 1, a unit conversion
- **Headline:** no
- **Evidence offered in the paper:** fluxes and area of Sec. 2
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-17

### B-11
- **Text (verbatim):** "this is larger than the values reported for micrometre-sized devices, and since the photocurrent density is the relevant quantity, it is expected to scale with the device area"
- **Location:** Sec. 3.3, p. 13
- **Type:** interpretation
- **Tier:** 2, an extrapolation in size
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (one device size, 8 mm2)
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### B-12
- **Text (verbatim):** "in which the photocurrent at zero bias writes and reads the synaptic weight"
- **Location:** Abstract; Sec. 3.1, p. 4; Conclusions
- **Type:** method
- **Tier:** 1 for the measurement, since the photocurrent of a photodiode at 0 V needs no external supply
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1; Sec. 2 (0 V, short circuit)
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group C: Spectral light soaking and the crossover (batch B, Fig. 3)

### C-01
- **Text (verbatim):** "The dark current then increases by 60 % after 455 nm and by 208 % after 365 nm, which is well above this drift"
- **Location:** Sec. 3.2, p. 5; Fig. 3a
- **Type:** observation
- **Tier:** 1, a reading of a plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a (1.0 V series)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-18, P-20

### C-02
- **Text (verbatim):** "so that the potentiation sets in at a photon energy between 2.45 (505 nm) and 2.73 eV (455 nm) for this batch"
- **Location:** Sec. 3.2, p. 5; Fig. 3a
- **Type:** quantity
- **Tier:** 2, a threshold derived from one sweep
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a; the 20 % drift criterion
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-7, P-20

### C-03
- **Text (verbatim):** "after the 365 nm exposure, 50 min in the dark only bring the dark current from 208 % to 144 %, while 40 min of 1450 nm light then bring it to 66 % and further exposures back to −6 %, which shows that low-energy photons actively erase the potentiated state rather than simply leaving it to relax"
- **Location:** Sec. 3.2, p. 5-6; Fig. 3b
- **Type:** interpretation
- **Tier:** 2, a new result within the light-soaking framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-8, P-28

### C-04
- **Text (verbatim):** "Spectrally resolved light soaking shows that short wavelengths potentiate while low-energy light erases."
- **Location:** Abstract; Sec. 3.2; Conclusions
- **Type:** interpretation
- **Tier:** 2, a result within an established framework, here extended from the dark current to the synaptic weight
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a,b (dark current, batch B); Fig. 5a,b (455 nm only); Fig. 1 (batch A, two wavelengths)
- **Depends on:** C-01, C-02, C-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-13, P-14

### C-05
- **Text (verbatim):** "The retention, from minutes to tens of minutes, places the devices in the short-term plasticity regime"
- **Location:** Sec. 4, p. 14; Table 1
- **Type:** observation
- **Tier:** 1, a statement of a limitation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b; Fig. 5a,b
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-06
- **Text (verbatim):** "In both batches, the shortest wavelengths potentiate and low-energy photons depress or erase, and in the end only the position of the crossover does change from one batch to the other, which we attribute to differences in the defect population of the interface between fabrication runs."
- **Location:** Sec. 3.2, p. 6; Abstract ("the crossover being set by the defect population of the interface")
- **Type:** interpretation
- **Tier:** 3, an attribution of the central property to a specific cause with no direct measurement of that cause
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 1 (batch A) vs Fig. 3 and Fig. 5 (batch B); asserted for the cause
- **Depends on:** B-02, C-02, C-04, A-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12, P-13

## Group D: Optical absorption (Fig. 4)

### D-01
- **Text (verbatim):** "For pure ZnO, 81 % of the 365 nm light is absorbed in the window and only 0.3 % reaches the Se"
- **Location:** Sec. 3.2, p. 6; Fig. 4b
- **Type:** model
- **Tier:** 1, a transfer-matrix calculation with measured constants
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b; Ref. [24] for the optical constants
- **References cited for it:** [23], [24]
- **Supplementary material:** not needed
- **Checklist items:** P-29, P-30

### D-02
- **Text (verbatim):** "the Se absorbs between 55 and 72 % of the 365 nm light and about 68 % of the 455 nm light, in agreement with the measured ratio of the photocurrents at the beginning of the trains (0.98)"
- **Location:** Sec. 3.2, p. 7; Fig. 4b
- **Type:** comparison
- **Tier:** 2, a comparison of a calculation with a measured ratio
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b; Fig. 1b
- **Depends on:** D-01, B-01
- **Supplementary material:** not needed
- **Checklist items:** P-17, P-29

### D-03
- **Text (verbatim):** "59 % of the incident photons are absorbed within the first 50 nm of Se next to the Se/ZnMgO interface at both wavelengths (Figure 4c)"
- **Location:** Sec. 3.2, p. 7; Abstract ("both wavelengths are absorbed within the first tens of nanometres of Se"); Fig. 4c
- **Type:** model
- **Tier:** 1, a transfer-matrix calculation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-04
- **Text (verbatim):** "21 to 29 % of the incident photons are absorbed within the first 5 nm of Se, against 13 % at 455 nm, so that the density of carriers generated right at the interface is about twice higher in the ultraviolet"
- **Location:** Sec. 3.2, p. 7; Fig. 4c
- **Type:** model
- **Tier:** 1, a transfer-matrix calculation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-17

### D-05
- **Text (verbatim):** "It cannot explain however the crossover of batch B between 455 and 505 nm, since 455, 505 and 530 nm light deposit nearly the same fraction of photons within 5 nm of the interface (13, 12 and 10 %), and for this batch the photon energy itself must decide the sign of the change."
- **Location:** Sec. 3.2, p. 7
- **Type:** interpretation
- **Tier:** 3, the step that excludes the absorption-profile alternative and so supports "photon energy alone"
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c; Fig. 3a
- **Depends on:** D-04, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8, P-12, P-25

## Group E: Mechanism, electrical reset and device simulation (Figs 3b, 5, S4, S5)

### E-01
- **Text (verbatim):** "the most plausible candidate so far, and it was previously observed: it is a deep donor with a (2+/0) transition level about 1 eV below the conduction band, its charge-state transitions involve large lattice relaxations [31,32], and anion vacancies of this type have been identified as a source of persistent photoconductivity in II-VI and chalcopyrite semiconductors [29]"
- **Location:** Sec. 3.2, p. 7
- **Type:** citation
- **Tier:** 1, background taken from other work
- **Headline:** no
- **Evidence offered in the paper:** [29], [31], [32]
- **References cited for it:** [29], [31], [32]
- **Supplementary material:** not needed
- **Checklist items:** P-26, P-27

### E-02
- **Text (verbatim):** "The direction of the charge transfer can be deduced from the electrical experiments presented below, independently of the defect identification."
- **Location:** Sec. 3.2, p. 7
- **Type:** interpretation
- **Tier:** 3, the sign and site of the charge change is the basis of the mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5; Fig. 3b; Fig. S4
- **Depends on:** E-03, E-06, E-07, C-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-8, P-12, P-26

### E-03
- **Text (verbatim):** "When a reverse bias of −1 V is applied in the dark instead, only 8 % of the change remains after 5 min, and a second period under bias brings the photocurrent 38 % below its initial value"
- **Location:** Sec. 3.2, p. 9; Fig. 5a,b
- **Type:** observation
- **Tier:** 2, a new result within the framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a,b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-17, P-18, P-19, P-20

### E-04
- **Text (verbatim):** "When the device is then left in the dark, the stored state relaxes slowly: 40 % of the change remains after 5 min and about 2 % after 20 min."
- **Location:** Sec. 3.2, p. 9; Fig. 5b; Table 1
- **Type:** quantity
- **Tier:** 1, a reading of a plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-20

### E-05
- **Text (verbatim):** "A short application of the reverse bias (10 s) is not sufficient, which shows that the reset is a gradual (analogue) and field-driven process and not just the effect of the bias switching itself."
- **Location:** Sec. 3.2, p. 9
- **Type:** interpretation
- **Tier:** 2, an inference from a measurement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no figure or table shows the 10 s application)
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10

### E-06
- **Text (verbatim):** "removing it is already a reverse step, so that the built-in field alone empties part of the states which were filled under 0.5 V before the train, and these refill in the dark under the read bias"
- **Location:** Sec. 3.2, p. 9; Fig. 5c,d
- **Type:** interpretation
- **Tier:** 2, an ad hoc explanation of an undershoot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c,d (no control without the light train)
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8

### E-07
- **Text (verbatim):** "The undershoot is larger for more negative voltages, the residual fraction 20 s after the reset going from −0.2 at 0 V to −1.0 at −1.4 V."
- **Location:** Sec. 3.2, p. 9; Fig. 5d,e; Abstract ("erased by a reverse bias in a voltage-dependent way")
- **Type:** observation
- **Tier:** 2, a new result within the framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5d,e
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-18, P-20

### E-08
- **Text (verbatim):** "photons whose energy is too low to be absorbed in Se (1450 nm, below the Se band gap of about 1.95 eV) erase the potentiated state much faster than a rest in the dark (Figure 3b), which is consistent with an optical or photothermal emptying of trapped carriers rather than with a generation of carriers in the Se"
- **Location:** Sec. 3.2, p. 7-8; Fig. 3b
- **Type:** interpretation
- **Tier:** 2, a mechanistic reading of Fig. 3b
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26, P-28

### E-09
- **Text (verbatim):** "The potentiation measured at 365 nm (×1.38) is reproduced by a decrease of the positive interface charge of 2 to 7×1010 q cm−2, and the depression measured at 455 nm (×0.78) by an increase of 4 to 13×1010 q cm−2, depending on the window parameters."
- **Location:** Sec. 3.2, p. 8; Fig. S5; Table S1
- **Type:** model
- **Tier:** 2, a calibrated device simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5, Table S1, S5
- **References cited for it:** [25]
- **Depends on:** B-02
- **Supplementary material:** fully needed; available
- **Checklist items:** P-29, P-30

### E-10
- **Text (verbatim):** "The two wavelengths therefore drive the interface charge in opposite directions, and ultraviolet light reduces the positive charge as expected from electron capture and blue light increases it as expected from photoionisation, which is consistent with the direction that we observed in the electrical experiments."
- **Location:** Sec. 3.2, p. 8
- **Type:** interpretation
- **Tier:** 3, the key inference from a fitted model to a physical mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5; Fig. 5
- **Depends on:** E-02, E-09
- **Supplementary material:** partly needed; available
- **Checklist items:** P-8, P-12, P-26, P-27, P-29

### E-11
- **Text (verbatim):** "The low external quantum efficiency of the devices (about 15 %, and it is decreasing at higher flux) indicates that the collection of the photogenerated carriers is limited by the junction"
- **Location:** Sec. 3.2, p. 8
- **Type:** interpretation
- **Tier:** 1, a standard inference from a low EQE
- **Headline:** no
- **Evidence offered in the paper:** EQE of Fig. 1b; S5 model
- **Depends on:** A-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-25, P-29

### E-12
- **Text (verbatim):** "Alternative mechanisms for persistent photoconductance in ZnO, in particular the photodesorption of oxygen from the surface [33,34], are unlikely here since the interface is buried beneath 500 nm of Se and a Au contact"
- **Location:** Sec. 3.2, p. 8
- **Type:** interpretation
- **Tier:** 1, an argument from the geometry
- **Headline:** no
- **Evidence offered in the paper:** the device geometry (Sec. 2)
- **References cited for it:** [33], [34]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### E-13
- **Text (verbatim):** "the stored state is erased by a reverse bias in a voltage-dependent way and by sub-gap light, which indicates that potentiation corresponds to interface defects filled with electrons, in agreement with drift-diffusion simulations"
- **Location:** Abstract; Sec. 3.2, p. 7-8; Conclusions, p. 15
- **Type:** interpretation
- **Tier:** 3, an attribution of the stored state to a specific kind of defect and charge
- **Headline:** yes
- **Evidence offered in the paper:** Figs 3b, 5, S4, S5
- **Depends on:** E-02, E-07, E-08, E-09, E-10
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-8, P-12, P-13, P-14, P-26, P-27

## Group F: Relearning and flexible operation (Fig. 6)

### F-01
- **Text (verbatim):** "Thanks to this residual trace, the second train recovers the level reached at the end of the first one in 0.6 to 1.4 s instead of 5 s, which is 3.5 to 8 times faster"
- **Location:** Sec. 3.3, p. 10; Fig. 6a,b; Table 1
- **Type:** observation
- **Tier:** 1, a reading of a plot
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a,b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-7, P-17, P-18, P-20

### F-02
- **Text (verbatim):** "The devices also show relearning"
- **Location:** Abstract; Sec. 3.3, p. 10; Conclusions
- **Type:** interpretation
- **Tier:** 2, an analogy with a biological property
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a-c
- **References cited for it:** [35], [36]
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-8

### F-03
- **Text (verbatim):** "Bending therefore modulates the response under illumination by up to a factor of two, partly reversibly, and the irreversible part (about 25 % after the whole sequence) is consistent with the cracking of the ITO electrode under bending"
- **Location:** Sec. 3.3, p. 10-11; Fig. 6d; Abstract ("their response is modulated by bending")
- **Type:** observation
- **Tier:** 2, a new result for a known device type
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6d
- **References cited for it:** [22], [37]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-18, P-20

### F-04
- **Text (verbatim):** "The stored change behaves differently: it decreases from 12.3 % in the flat state to 7 to 8 % in all bending states and it stays at 6.9 % when the device is flat again, so that its reduction cannot be distinguished from the irreversible degradation."
- **Location:** Sec. 3.3, p. 11; Fig. 6d
- **Type:** observation
- **Tier:** 1, a reading of a plot, with its limit stated
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6d
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-20

### F-05
- **Text (verbatim):** "A piezopotential is generated in the ZnMgO layer under strain, as demonstrated on the photovoltaic performance of the same stack [22], and it is expected to contribute to the reversible part through the same field-controlled defect population"
- **Location:** Sec. 3.3, p. 11
- **Type:** citation
- **Tier:** 2, a causal expectation resting on another paper
- **Headline:** no
- **Evidence offered in the paper:** [22]; no measurement here
- **References cited for it:** [22]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-20

### F-06
- **Text (verbatim):** "The pulse frequency dependence is preserved in all bending states (Figure 6e), so that the device keeps operating as a synapse on a flexible substrate."
- **Location:** Sec. 3.3, p. 11; Fig. 6e
- **Type:** interpretation
- **Tier:** 2, an inference from a plot with few points
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6e
- **Depends on:** F-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-20, P-23

## Group G: Network simulation (Fig. 7, S6, Table S2)

### G-01
- **Text (verbatim):** "The soft-bound model describes the potentiation well (𝛼 = 2.5 ± 0.6, 𝑅 2 = 0.97), with a strongly nonlinear update (𝜈 = 0.14), while the depression is close to linear over the measured range (𝜈 = 0.63)"
- **Location:** Sec. 3.3, p. 12; Fig. 7a-c; Table 1
- **Type:** model
- **Tier:** 1, a fit of a standard model to data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7a,b
- **References cited for it:** [26], [27]
- **Depends on:** B-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-4

### G-02
- **Text (verbatim):** "A uniform exposure of the whole array to 58 pulses at 455 nm then removes 78 % of the contrast (Figure 7g), which illustrates the optical writing and erasing of an image in the array without any electrical signal."
- **Location:** Sec. 3.3, p. 12; Fig. 7d-g
- **Type:** model
- **Tier:** 2, an array behaviour from a simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7d-g (simulated array)
- **Depends on:** G-01, G-05
- **Supplementary material:** not needed
- **Checklist items:** P-31

### G-03
- **Text (verbatim):** "a perceptron which weights are updated only through the measured potentiation and depression pulses of Figure 1b reaches 88.7 ± 1.0 % accuracy (ten seeds), against 97.5 % for floating-point weights, and 85 ± 2 % when the measured cycle-to-cycle scatter is included"
- **Location:** Sec. 3.3, p. 12; Fig. 7h; S6, Table S2; Abstract
- **Type:** model
- **Tier:** 2, a simulation result with stated seeds
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7h; Table S2
- **Depends on:** G-01, G-05
- **Supplementary material:** partly needed; available
- **Checklist items:** P-2, P-4, P-31, P-32

### G-04
- **Text (verbatim):** "The loss compared with floating point therefore comes mainly from the size and the nonlinearity of the first updates rather than from the number of levels or the noise, and it decreases when the photon dose per pulse is reduced."
- **Location:** Sec. 3.3, p. 12
- **Type:** interpretation
- **Tier:** 2, an attribution within a simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7h; Fig. S6; Table S2
- **Depends on:** G-03
- **Supplementary material:** partly needed; available
- **Checklist items:** P-31, P-32

### G-05
- **Text (verbatim):** "with each weight being stored as a differential pair of devices updated only through the fitted potentiation (365 nm) and depression (455 nm) pulses"
- **Location:** Sec. 2, p. 3; S6, pp. 23-24
- **Type:** method
- **Tier:** 2, the assumption on which the network numbers rest
- **Headline:** no
- **Evidence offered in the paper:** S6 (each branch normalised to its own window); no measured potentiation-then-depression sequence on one device
- **Depends on:** B-02
- **Supplementary material:** fully needed; available
- **Checklist items:** P-2, P-6, P-31

## Group H: Novelty, comparison and significance

### H-01
- **Text (verbatim):** "its combination with zero-bias operation remains largely unexplored to our knowledge, and the few existing reports are on a photoelectrochemical cell in aqueous electrolyte [20] or on the competition between photovoltaic and photothermoelectric effects in a hybrid heterojunction [21]"
- **Location:** Introduction, p. 2
- **Type:** citation
- **Tier:** 2, a claim of novelty resting on two references
- **Headline:** no
- **Evidence offered in the paper:** [20], [21], Table 2
- **References cited for it:** [16]-[21]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### H-02
- **Text (verbatim):** "The Se/ZnMgO photodiodes combine zero-bias reading and wavelengthselective bidirectional plasticity within a single solid-state junction"
- **Location:** Sec. 3.3, p. 14; Table 2 (last row: Yes, Yes, Yes (365/455 nm), Yes)
- **Type:** comparison
- **Tier:** 2, a comparison with the literature
- **Headline:** no
- **Evidence offered in the paper:** Table 2; Figs 1, 6
- **Depends on:** B-03, F-03, F-04
- **Supplementary material:** not needed
- **Checklist items:** P-14

### H-03
- **Text (verbatim):** "can be used as a functional and spectrally controllable memory, and since such metastable defects are common to many thin film heterojunctions, other photovoltaic material systems may be used in the same way"
- **Location:** Conclusions, p. 15
- **Type:** significance
- **Tier:** 3, a generalisation from one material system
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence beyond [10]
- **References cited for it:** [10]
- **Depends on:** E-13
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-14

### H-04
- **Text (verbatim):** "within a single solid-state junction made of earth-abundant materials"
- **Location:** Sec. 3.3, p. 14
- **Type:** significance
- **Tier:** 1, a descriptive statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (the stack of Sec. 2 includes ITO and Au)
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-16

### H-05
- **Text (verbatim):** "thin film solar cells with light soaking persisting over several days and possibly weeks have been observed"
- **Location:** Sec. 4, p. 14
- **Type:** citation
- **Tier:** 1, a literature statement
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence (no reference)
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Artificial visual synapses combine sensing, memory and processing..." | background on the field, no claim of this paper; the novelty claim covering it is H-01 |
| Abstract 2: "We report here Se/ZnMgO thin film photodiodes in which the photocurrent at zero bias writes and reads..." | B-12, B-03 |
| Abstract 3: "At equal photon flux, 365 nm pulses increase the photocurrent by 38 %..." | B-02, B-04, B-08, B-09 |
| Abstract 4: "Spectrally resolved light soaking shows that short wavelengths potentiate..." | C-04, C-01, C-02, C-03 |
| Abstract 5: "The interesting property is therefore the photon energy-dependent competition..." | C-06 |
| Abstract 6: "Optical simulations show that both wavelengths are absorbed within the first tens of nanometres..." | D-03, D-04, E-07, E-08, E-09, E-10, E-13 |
| Abstract 7: "The devices also show relearning, their response is modulated by bending..." | F-01, F-02, F-03, F-06, G-03 |
| Conclusions 1: "We have shown that Se/ZnMgO thin film photodiodes behave as self-powered visual synapses..." | B-12, B-03 |
| Conclusions 2: "At equal photon flux, 365 nm pulses potentiate and 455 nm pulses depress..." | B-02, B-04, B-08, B-09 |
| Conclusions 3: "Spectrally resolved light soaking shows that short wavelengths potentiate while low-energy light erases, with a crossover photon energy which depends on the fabrication batch..." | C-04, C-06, D-03, D-04, D-05, A-05 |
| Conclusions 4: "The voltage-dependent electrical reset ... indicate that the stored state is a population of electrons trapped in interface defects..." | E-07, E-08, E-13 |
| Conclusions 5: "The devices show relearning, keep operating on flexible substrates, and a network built from the measured weight updates reaches 89 %..." | F-01, F-02, F-03, F-06, G-03 |
| Conclusions 6: "In conclusion, the metastable defect physics responsible for light soaking in thin film photovoltaics..." | H-03 |
| Limitations: "The retention, from minutes to tens of minutes..." | C-05, H-05 |

## Reading list for Phase 4

- [29] Lany and Zunger, Phys. Rev. B 72 (2005): theoretical basis of the oxygen-vacancy mechanism behind E-01, E-08, E-10, E-13.
- [10] Lany and Zunger, J. Appl. Phys. 100 (2006): basis for light soaking as an interface and bulk phenomenon (H-03, E-13).
- [22] Fujimura et al., Nano Energy 99 (2022): source of the fabrication and the piezopotential statement (A-01, F-03, F-05).
- [20] Zeng et al., Adv. Opt. Mater. 14 (2026) and [21] Wang et al., Appl. Phys. Lett. 128 (2026): main support for the novelty statement H-01 and Table 2 (H-02).
- [31] Janotti and Van de Walle, Phys. Rev. B 76 (2007): source of the vacancy transition level quoted in E-01.
- [S1] Todorov et al., Nat. Commun. 8 (2017): source of the Se parameters of Table S1 used in E-09, E-11.
