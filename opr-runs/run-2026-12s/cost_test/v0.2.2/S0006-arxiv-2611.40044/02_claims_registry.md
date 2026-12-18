# Phase 2: Claims registry

Page numbers are the paper's printed numbers. Claim ids follow the paper's own logic: samples, electronics and timing come first (Group A), then resolution and contrast (B), then the four demonstrations (C domain walls, D switching, E spin waves, F driven response and resonances), then outlook and significance (G).

Changes from the headline list in `00_extraction.md`: H-6 (the 640 m/s speed, here C-02) is not in the abstract and is not a headline claim; H-8 (non-reciprocal spin-wave emission, here E-04 and E-05) is not in the abstract and is not a headline claim; H-10 (the 30 : 1 advantage, here D-05) is not in the abstract either. Both stay in the registry as ordinary claims. H-11 (the forecast) is an opinion the abstract states as belief and is kept as an ordinary claim, G-10. The abstract's sentence about the 10 nm capability is B-03 and the synopsis sentence about the 10 nm length scale is B-04.

## Group A: Samples, electronics and timing

### A-01
- **Text (verbatim):** "We report the implementation of time resolution in soft-X-ray ptychography magnetic imaging at the HERMES beamline of synchrotron SOLEIL."
- **Location:** Abstract, p. 2
- **Type:** method
- **Tier:** 2, a new capability at an existing beamline that needs a demonstration with real dynamic data
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3–6, Sec. 2.1, 2.3, Table 1
- **References cited for it:** Butcher et al. 2025b (prior work), Finizio et al. 2018
- **Depends on:** A-03, A-04, C-01, D-02, E-01, F-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-9, P-10, P-13, P-25

### A-02
- **Text (verbatim):** "The measured resistivity was approximately 15 µΩ · cm."
- **Location:** Sec. 2.2, p. 7
- **Type:** quantity
- **Tier:** 1, ordinary material parameter (bulk permalloy is about 20 µΩ·cm; electrodeposited wires are typically higher)
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; Fig. 2c shows a sample "with resistance 5 Ω"
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-17

### A-03
- **Text (verbatim):** "The full width at half maximum of the X-ray bunches is 47 ps (18 ps root-mean-square, RMS) in the full filling mode."
- **Location:** Sec. 2.3, p. 9; Table 1
- **Type:** quantity
- **Tier:** 1, an accelerator parameter of the facility
- **Headline:** no
- **Evidence offered in the paper:** Table 1; asserted without measurement
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-17

### A-04
- **Text (verbatim):** "The pulse-to-pulse arrival-time jitter is on the order of a few ps RMS, so the effective time resolution is essentially set by the pulse width itself, in total on the order of 50 ps."
- **Location:** Sec. 2.3, p. 9
- **Type:** method
- **Tier:** 2, a performance figure the abstract's time-resolution claim rests on
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; no measurement of the electrical timing jitter, of the pulse generator edge at the sample or of the delay zero
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-25

### A-05
- **Text (verbatim):** "We demonstrated the monitoring of domain-wall dynamics and magnetization switching with sub-100 ps resolution"
- **Location:** Abstract, p. 2; Sec. 3.2, 3.3; Table 1
- **Type:** method
- **Tier:** 2, a performance claim for a new capability
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4; Table 1 (bunch FWHM 47 ps full filling, 89 ps 8-bunch); Sec. 2.3 and Sec. 3.5 ("50 ps")
- **Depends on:** A-03, A-04, C-02, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-14, P-25

### A-06
- **Text (verbatim):** "From the missing voltage (reflected and transmitted versus incoming) we evaluate the losses, which are in general a few percent at most."
- **Location:** Sec. 2.3, p. 9
- **Type:** method
- **Tier:** 1, routine electrical characterization
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 2c shows one trace set
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-07
- **Text (verbatim):** "The voltage of the transmitted signal, converted through the 50 Ω input of the oscilloscope, is used as a probe of the current flowing in the wire during an experiment."
- **Location:** Sec. 2.3, p. 9; Eq. (1)
- **Type:** method
- **Tier:** 1, routine electrical measurement
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1), Fig. 2; no calibration of the current at the wire at GHz frequencies (p. 17: "could not be quantified at higher frequencies")
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5, P-28

### A-08
- **Text (verbatim):** "The decrease of transmitted (or increase of reflected) current allows to estimate the rise of temperature of the sample, based on the temperature-dependent resistance of the wire."
- **Location:** Sec. 2.3, p. 9
- **Type:** method
- **Tier:** 1, a routine method
- **Headline:** no
- **Evidence offered in the paper:** asserted; no temperature values are reported
- **Depends on:** A-07
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-28

### A-09
- **Text (verbatim):** "For this diameter, the wires display a vortex state, consisting of longitudinal magnetization on the axis and an azimuthal tilt of magnetization at its periphery"
- **Location:** Sec. 2.2, p. 7
- **Type:** citation
- **Tier:** 1, taken from the authors' earlier work
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a, Fig. 5a (XMCD contrast across the width); Gómez-Cruz et al. 2026
- **References cited for it:** Gómez-Cruz et al. 2026
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-27

### A-10
- **Text (verbatim):** "The energy was set about 1 eV below the Fe L3 (707 eV) edge, as a balance between the dichroic response and transmission"
- **Location:** Sec. 2.1, p. 7
- **Type:** method
- **Tier:** 1, routine choice of operating point
- **Headline:** no
- **Evidence offered in the paper:** asserted; cites Neethirajan et al. 2024
- **References cited for it:** Neethirajan et al. 2024
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-27

### A-11
- **Text (verbatim):** "The distance between consecutive positions is chosen to provide sufficient X-ray beam overlap (30-50%) between neighboring illuminated areas, which is essential for a reliable ptychographic reconstruction."
- **Location:** Sec. 2.1, p. 6
- **Type:** method
- **Tier:** 1, routine ptychography practice
- **Headline:** no
- **Evidence offered in the paper:** asserted; no scan step, probe size or convergence information
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9, P-24

### A-12
- **Text (verbatim):** "Note that, as it is based on a 2D detector, ptychography cannot be combined with register-based fast-counting electronics to implement time resolution with arbitrary periods of patterns"
- **Location:** Sec. 1.4, pp. 5–6
- **Type:** method
- **Tier:** 1, a limit of the technique that follows from the detector
- **Headline:** no
- **Evidence offered in the paper:** asserted; contrast with STXM at SLS and BESSY, Finizio et al. 2018
- **References cited for it:** Finizio et al. 2018
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-13

### A-13
- **Text (verbatim):** "including a few with ptychography(Butcher et al., 2025b)"
- **Location:** Sec. 1.4, p. 5
- **Type:** citation
- **Tier:** 1, a statement of prior work
- **Headline:** no
- **Evidence offered in the paper:** the citation alone
- **References cited for it:** Butcher et al. 2025b
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group B: Spatial resolution

### B-01
- **Text (verbatim):** "First, the spatial resolution has been proven to be 10 nm, and is expected to further improve thanks to higher coherence at fourth-generation synchrotrons, and cameras with a larger number of pixels."
- **Location:** Sec. 1.4, p. 5
- **Type:** citation
- **Tier:** 1, a statement of established capability
- **Headline:** no
- **Evidence offered in the paper:** asserted; no reference in the sentence (Shapiro 2014, Hitchcock 2015, Pfeiffer 2018 precede it)
- **References cited for it:** none in the sentence
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-23

### B-02
- **Text (verbatim):** "Unlike conventional lens-based microscopy, the spatial resolution is not directly limited by the imaging optics, but is primarily determined by the maximum scattering angle collected by the detector, together with the coherence and stability of the experimental system"
- **Location:** Sec. 1.4, p. 5
- **Type:** citation
- **Tier:** 1, textbook property of ptychography
- **Headline:** no
- **Evidence offered in the paper:** cites Pfeiffer 2018
- **References cited for it:** Pfeiffer 2018
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-23

### B-03
- **Text (verbatim):** "Owing to the capability of ptychography to reach or exceed 10 nm spatial resolution, of acute relevance for nanomagnetism as comparable with the dipolar exchange length"
- **Location:** Abstract, p. 2; Sec. 1.2, p. 3
- **Type:** citation
- **Tier:** 1, established capability of the method plus a textbook length scale
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 1.2 (dipolar exchange length 3–7 nm, recomputed below), Sec. 1.4; no measurement of resolution in the paper's own images
- **References cited for it:** Shapiro et al. 2014, Hitchcock 2015, Pfeiffer 2018, Hubert & Schäfer 1999
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-23

### B-04
- **Text (verbatim):** "This opens opportunities for addressing unexplored aspects of magnetization dynamics at the 10 nm length scale."
- **Location:** Synopsis, p. 2
- **Type:** significance
- **Tier:** 2, a statement that the new capability reaches a length scale the earlier time-resolved methods did not
- **Headline:** yes
- **Evidence offered in the paper:** none of the dynamic images has a stated resolution; Sec. 2.1 gives zone plate, camera and pixel size but no distance, step or resolution estimate
- **Depends on:** B-03, A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-14, P-23

## Group C: Domain-wall dynamics

### C-01
- **Text (verbatim):** "As seen in the images, the DW moves following the oscillatory excitation, consistent with the effect of the Œrsted field."
- **Location:** Sec. 3.2, p. 12; Fig. 3a
- **Type:** observation
- **Tier:** 1, direct observation of an expected effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a (12 frames, 236 ps apart)
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-18

### C-02
- **Text (verbatim):** "From this series, the maximum velocity is determined to be v = 640 m/s, reached during around 500 ps when the DW is in its central position."
- **Location:** Sec. 3.2, p. 12; Fig. 3a
- **Type:** quantity
- **Tier:** 2, a new quantity from the new capability
- **Headline:** no (the abstract names DW dynamics, not a speed; the number is the main quantitative result of Sec. 3.2 and is kept as a key claim)
- **Evidence offered in the paper:** Fig. 3a; no method for locating the DW and no uncertainty
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-11, P-17, P-22

### C-03
- **Text (verbatim):** "Consistent with the expected effect of the Œrsted field, two consecutive DWs move along opposite directions."
- **Location:** Sec. 3.2, p. 12; Fig. 3b
- **Type:** observation
- **Tier:** 1, direct observation of an expected effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b (6 frames at 250 ps; guides to the eye)
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-18

### C-04
- **Text (verbatim):** "We believe that the unusually-high speed for field-driven DW motion under these two protocols arises from an exchange-spring effect between the DW at the wire periphery, and magnetization robustly lying along the longitudinal direction on the wire axis."
- **Location:** Sec. 3.2, p. 12
- **Type:** interpretation
- **Tier:** 2, a mechanism within an established framework
- **Headline:** no
- **Evidence offered in the paper:** asserted; "A more detailed analysis is provided elsewhere (Gómez-Cruz et al., 2026)"; no speed is given for Fig. 3b
- **References cited for it:** Gómez-Cruz et al. 2026
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-15

### C-05
- **Text (verbatim):** "Time-resolved imaging opens the possibility to directly track DW motion, unraveling the intimate features of the dynamics and providing a more reliable determination of DW speed."
- **Location:** Sec. 3.2, p. 12
- **Type:** significance
- **Tier:** 1, a general statement about the technique
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, discussion of bias in quasi-static speed estimates (p. 11–12)
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-06
- **Text (verbatim):** "The high spatial resolution of ptychography may help identifying fine changes in the internal structure of the DW during its dynamics, such as distortion and change of width."
- **Location:** Sec. 3.2, p. 12
- **Type:** significance
- **Tier:** 1, a stated possibility
- **Headline:** no
- **Evidence offered in the paper:** none shown; the sentence is hedged ("may help")
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group D: Fast switching of circulation

### D-01
- **Text (verbatim):** "we have determined that the threshold for switching circulation in large-magnetization modulations of these particular wires is 3 × 10^11 A/m²."
- **Location:** Sec. 3.3, p. 14
- **Type:** quantity
- **Tier:** 1, a threshold from static imaging that the authors have used before
- **Headline:** no
- **Evidence offered in the paper:** asserted; "static imaging before and after sending pulses" (Álvaro Gómez et al. 2022); no data shown
- **References cited for it:** Álvaro Gómez et al. 2022
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-16

### D-02
- **Text (verbatim):** "This series shows that switching of circulation at the modulation is achieved in a few hundreds of picoseconds (Figure 4)."
- **Location:** Sec. 3.3, p. 14; Fig. 4
- **Type:** observation
- **Tier:** 2, a new time-resolved observation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4 (8 frames at 100 ps)
- **Depends on:** A-04, A-05, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-6, P-8, P-25, P-26

### D-03
- **Text (verbatim):** "For instance, the width (measured along the wire axis) and magnitude of the contrast appear smaller during 200 ps, providing hints about the detailed switching mechanism."
- **Location:** Sec. 3.3, p. 14; Fig. 4
- **Type:** interpretation
- **Tier:** 2, an interpretation of a new observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4; no measurement of width or magnitude is shown
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-26

### D-04
- **Text (verbatim):** "Although switching has been reported for current pulses down to the nanosecond time scale, their real-time dynamics has not been reported so far."
- **Location:** Sec. 3.3, p. 14
- **Type:** citation
- **Tier:** 1, a statement about the literature
- **Headline:** no
- **Evidence offered in the paper:** asserted; cites Schöbitz 2019 and Álvaro Gómez 2022 for the switching
- **References cited for it:** Schöbitz et al. 2019, Álvaro Gómez et al. 2022
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

### D-05
- **Text (verbatim):** "In this particular case, the 8-bunch mode provides a 30 : 1 advantage."
- **Location:** Sec. 3.3, p. 14; Table 1
- **Type:** comparison
- **Tier:** 1, arithmetic from stated numbers
- **Headline:** no
- **Evidence offered in the paper:** the text before it: flux "reduced fivefold", process of interest "lasting less than 1 ns out of the ~ 150 ns"
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-17

## Group E: Spin waves

### E-01
- **Text (verbatim):** "spin-wave emission and propagation"
- **Location:** Abstract, p. 2; Sec. 3.4, Fig. 5
- **Type:** observation
- **Tier:** 2, imaging of spin-wave emission from a DW with a new setup
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5b–d; Sec. 3.4, p. 16
- **Depends on:** A-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-11, P-13, P-19, P-29

### E-02
- **Text (verbatim):** "Longitudinal cross-sections of the latter (Figure 5d) clearly show that the wave moves away from the DW by one wavelength 170 nm over one period, as expected for the emission of spin waves."
- **Location:** Sec. 3.4, p. 16; Fig. 5d
- **Type:** quantity
- **Tier:** 2, a quantitative result of the new capability
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5d (cross-sections of the difference images at six delays, with guide lines); no uncertainty, no noise level
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11, P-21, P-22, P-29

### E-03
- **Text (verbatim):** "SWs are seen on either sides of the DW, which can be understood as the Damon-Eshbach conditions are the same: both k and the circulation of azimuthal magnetization are switched to their opposite."
- **Location:** Sec. 3.4, p. 16
- **Type:** interpretation
- **Tier:** 2, an interpretation within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c,d; reasoning in the text
- **References cited for it:** Eshbach & Damon 1960, Damon & Eshbach 1961
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-29

### E-04
- **Text (verbatim):** "We believe that we are instead imaging the SWs arising from the neighboring DWs (say, labeled n − 2, n and n + 2), outside the field of view, and that no SW is emitted from one of two DWs."
- **Location:** Sec. 3.4, p. 16
- **Type:** interpretation
- **Tier:** 2, a new interpretation that needs a measurement for the second DW
- **Headline:** no
- **Evidence offered in the paper:** the observation that waves "seem to move towards the DW" for the neighbouring DW; no image of the neighbouring DW is shown
- **Depends on:** E-02, E-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-12, P-13, P-30

### E-05
- **Text (verbatim):** "We have confirmed with micromagnetic simulations using the TetraX software(Körber et al., 2021a) that a band gap is indeed open for one direction of propagation for a given set of magnetization circulation around the DW"
- **Location:** Sec. 3.4, p. 16
- **Type:** model
- **Tier:** 2, a simulation result not shown, to be published separately
- **Headline:** no
- **Evidence offered in the paper:** asserted; "A more detailed analysis will be provided elsewhere (Curci et al., 2027)"
- **References cited for it:** Körber et al. 2021a, Curci et al. 2027
- **Depends on:** none
- **Supplementary material:** fully needed, not available (no simulation results in the paper)
- **Checklist items:** P-12, P-30, P-31

### E-06
- **Text (verbatim):** "Only a few experimental reports have followed these predictions, all conducted on nanotubes with a hexagonal cross-section and magnetization at least partially azimuthal."
- **Location:** Sec. 3.4, p. 16
- **Type:** citation
- **Tier:** 1, a statement about the literature
- **Headline:** no
- **Evidence offered in the paper:** cites Körber 2021b and Giordano 2023
- **References cited for it:** Körber et al. 2021b, Giordano et al. 2023
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-07
- **Text (verbatim):** "First, it should allow to detect spin waves with wavelength down to 25 nm or so, which is comparable to that of SWs created by moving DWs in tubes in the so-called magnonic regime"
- **Location:** Sec. 3.4, p. 17
- **Type:** significance
- **Tier:** 1, a projection, hedged ("should")
- **Headline:** no
- **Evidence offered in the paper:** none in the paper's data (the observed wavelength is 170 nm); cites Yan et al. 2011
- **References cited for it:** Yan et al. 2011
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-23

## Group F: Driven response and resonances

### F-01
- **Text (verbatim):** "magnetic resonances, up to several GHz"
- **Location:** Abstract, p. 2; Sec. 3.5, Fig. 6
- **Type:** observation
- **Tier:** 2, imaging of a driven magnetic response at GHz frequencies
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6 (two frequencies, 704.404 and 2817.616 MHz); Sec. 3.5, pp. 17–18, which states "we could not track the phase of the excitations in this experiment" and that the response cannot be related to the resonance frequency
- **Depends on:** F-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-7, P-14, P-18, P-21

### F-02
- **Text (verbatim):** "We worked in the full-filling mode, feeding an ac current at a harmonic of fRF with a density of 2.2 × 10^10 A/m², which translates in an exciting Œrsted field of 1 mT at the periphery of the wire."
- **Location:** Sec. 3.5, p. 17
- **Type:** quantity
- **Tier:** 1, textbook relation B = µ0 J r / 2
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** A-07
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-17

### F-03
- **Text (verbatim):** "For each frequency the wire displays a black-white contrast across its width (Figure 6), reverting every half period or so, consistent with the expected response to the ac Œrsted field."
- **Location:** Sec. 3.5, pp. 17–18; Fig. 6
- **Type:** observation
- **Tier:** 1, direct observation of an expected effect
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 (two of up to eleven frequencies shown; no scale bar, no contrast scale)
- **Depends on:** F-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-18, P-21

### F-04
- **Text (verbatim):** "Nevertheless, we investigated dynamically up to the eleventh harmonic of the cavity radio-frequency, i.e., from 352.202 MHz to 3885.222 MHz."
- **Location:** Sec. 3.5, p. 17
- **Type:** quantity
- **Tier:** 1, arithmetic from f_RF
- **Headline:** no
- **Evidence offered in the paper:** f_RF = 352.202 MHz, p. 9
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-17

### F-05
- **Text (verbatim):** "the resonance frequency, expected to be around 3.7 GHz for this mode, based on micromagnetic simulations using TetraX."
- **Location:** Sec. 3.5, p. 18
- **Type:** model
- **Tier:** 2, a simulation result stated without its inputs
- **Headline:** no
- **Evidence offered in the paper:** asserted; the text says the actual mode "may however be lower"
- **References cited for it:** Körber et al. 2021a; Martin et al. 2026
- **Depends on:** none
- **Supplementary material:** fully needed, not available
- **Checklist items:** P-12, P-31

### F-06
- **Text (verbatim):** "The application of time-resolved ptychography to ferromagnetic resonance get its limits with the intrinsic time resolution of the technique, limited to 50 ps at most, largely related to the FWHM of the electron bunch (Table 1)."
- **Location:** Sec. 3.5, p. 18; Table 1
- **Type:** method
- **Tier:** 1, a stated limit that follows from the bunch length
- **Headline:** no
- **Evidence offered in the paper:** Table 1 (47 ps FWHM full filling; 89 ps and 98 ps for 8-bunch and single-bunch)
- **Depends on:** A-03, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17

## Group G: Outlook and significance

### G-01
- **Text (verbatim):** "Partial filling modes of synchrotrons are particularly relevant for the physical and heat-management time scales of spintronics."
- **Location:** Abstract, p. 2; Sec. 4.1, p. 18
- **Type:** significance
- **Tier:** 1, a reasoned argument from rest times and the thermal time scale
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 3.3 (8-bunch mode with a rest time for cooling), Sec. 4.1; no temperature or heat-decay measurement
- **Depends on:** D-02, D-05, A-08
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-28

### G-02
- **Text (verbatim):** "meaning a reduction of S/N ratio of only slightly above 2."
- **Location:** Sec. 4.1, p. 19
- **Type:** model
- **Tier:** 1, a square-root estimate
- **Headline:** no
- **Evidence offered in the paper:** "the reduction of flux in the 8-bunch mode is only fivefold with respect to full feeling"
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-17

### G-03
- **Text (verbatim):** "Hybrid filling modes are not suitable for ptychography, due to the present inability to gate the pixels of cameras at the microsecond time scale."
- **Location:** Sec. 4.1, pp. 18–19
- **Type:** method
- **Tier:** 1, a statement about the present camera
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-13

### G-04
- **Text (verbatim):** "Projections suggest that MBA designs can deliver a two to three order of magnitude increase in average spectral brightness over legacy sources"
- **Location:** Sec. 4.2, p. 19
- **Type:** citation
- **Tier:** 1, a general statement about fourth-generation sources
- **Headline:** no
- **Evidence offered in the paper:** asserted; Borland 2014 and Hettel 2014 cited earlier in the paragraph
- **References cited for it:** Borland et al. 2014, Hettel 2014
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-05
- **Text (verbatim):** "The SOLEIL II reference design, for instance, targets a natural bunch length of roughly 9 ps RMS, translating to a Gaussian profile of about 21 ps FWHM under baseline operating conditions"
- **Location:** Sec. 4.2, p. 20
- **Type:** citation
- **Tier:** 1, a design parameter from a conference paper
- **Headline:** no
- **Evidence offered in the paper:** cites Gubaidulin et al. 2024
- **References cited for it:** Gubaidulin et al. 2024
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-17

### G-06
- **Text (verbatim):** "has successfully demonstrated single-photon counting down to roughly 550 eV, enabling ptychographic imaging at the Fe L3 edge (707 eV)"
- **Location:** Sec. 4.2, p. 21
- **Type:** citation
- **Tier:** 1, a detector result taken from a publication
- **Headline:** no
- **Evidence offered in the paper:** cites Baruffaldi et al. 2025
- **References cited for it:** Baruffaldi et al. 2025
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-07
- **Text (verbatim):** "A raw, uncompressed stream from a 2048×2048 pixel detector operating at 1 kHz with 16-bit depth generates about 67 Gbit/s"
- **Location:** Sec. 4.2, p. 21
- **Type:** model
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** the inputs in the sentence
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-17

### G-08
- **Text (verbatim):** "pioneered continuous image acquisition and data streaming at rates up to 7.7 Gbit/s to a dedicated backend server"
- **Location:** Sec. 4.2, p. 21
- **Type:** citation
- **Tier:** 1, a performance figure from a publication
- **Headline:** no
- **Evidence offered in the paper:** cites Mokso et al. 2017
- **References cited for it:** Mokso et al. 2017
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-09
- **Text (verbatim):** "deliver high-speed frame modes reaching 40000 frames per second alongside event-driven detection capable of nanosecond-precision photon time-stamping"
- **Location:** Sec. 4.2, p. 21
- **Type:** citation
- **Tier:** 1, a performance figure from a publication
- **Headline:** no
- **Evidence offered in the paper:** cites Correa et al. 2024
- **References cited for it:** Correa et al. 2024
- **Depends on:** none
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-10
- **Text (verbatim):** "we believe that time-resolved ptychography magnetic imaging will prove to be very valuable in the coming years."
- **Location:** Abstract, p. 2
- **Type:** significance
- **Tier:** 1, a stated belief about the future
- **Headline:** no (an opinion marked as belief; the abstract's results do not depend on it)
- **Evidence offered in the paper:** asserted; the argument is the capability claims B-03 and A-01
- **Depends on:** A-01, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Synopsis 1: "The HERMES beamline at SOLEIL synchrotron now offers time resolution…" | A-01 |
| Synopsis 2: "This opens opportunities for addressing unexplored aspects…" | B-04 |
| Abstract 1: "We report the implementation of time resolution…" | A-01 |
| Abstract 2: "We demonstrated the monitoring of domain-wall dynamics…" | A-05, C-01, C-02, D-02, E-01, E-02, F-01, F-03 |
| Abstract 3: "Owing to the capability of ptychography to reach or exceed 10 nm…" | B-01, B-02, B-03, G-10 |
| Abstract 4: "Partial filling modes of synchrotrons are particularly relevant…" | G-01, D-05, G-02 |
| Sec. 4.1, conclusion on filling modes: "We believe that time-resolved ptychography combined with low-filling modes will bring new insights…" | G-10, G-01 |
| Sec. 4.2, conclusion on fourth-generation sources: "This influx of coherent photons opens new perspectives…" | G-04, G-05, G-06, G-07, G-08, G-09 |
| Sec. 3.2 conclusion: "Time-resolved imaging opens the possibility to directly track DW motion…" | C-05, C-06 |
| Sec. 3.3 conclusion: "Ptychography allows us to resolve not only the occurrence of switching…" | D-02, D-03, D-05 |
| Sec. 3.4 conclusion: "The high spatial resolution of ptychography provides several decisive advantages." | E-07, B-04 |
| Sec. 3.5 conclusion: "The technique therefore rather suited to the resonance of magnetization textures…" | F-06 |

## Reading list for Phase 4

High priority in Phase 1 (R-ids are those of `01_checklist_and_references.md`): Shapiro 2014 (R083), Pfeiffer 2018 (R076), Neethirajan 2024 (R070), Butcher 2025b (R012), Finizio 2018 (R032), Otálora 2016 (R072), Körber 2021b (R060), Giordano 2023 (R037).

Added because the registry shows them as the main outside support for a claim or as a benchmark that a verdict depends on: Bunk 2008 (R010; A-11), Baumgartner 2017 (R003; A-04, D-02 benchmark), Wintz 2016 (R096; E-02 benchmark), Schöbitz 2019 (R082; C-02, C-04, D-04), Gómez-Cruz 2026 PRB (R045; C-04), Baruffaldi 2025 (R002; G-06), Gubaidulin 2024 (R039; G-05), Mokso 2017 (R069; G-08), Correa 2024 (R015; G-09), Finizio 2026 (R031; the review of time-resolved STXM, for A-04 and A-12) and the Phase-1 benchmark Banterle 2013 (P-23). Stöhr 1998 (R088) and Körber 2021a (R059) are read if time allows. If the list cannot be finished, the synthesis will say which were not read.
