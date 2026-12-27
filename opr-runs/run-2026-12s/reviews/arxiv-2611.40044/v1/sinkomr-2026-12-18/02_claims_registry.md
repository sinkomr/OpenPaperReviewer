# Phase 2: Claims registry

Paper: arXiv:2611.40044v1. Quotes are from the paper's text; "…" marks a trimmed passage. References in square brackets are by author and year (the paper's list is unnumbered). 42 claims in 7 groups. Seven are marked headline: A-01, A-03, B-01, C-01, D-01, E-01 and F-01, which cover abstract sentences 1, 2 and 4. The sentence in abstract s.2 lists several demonstrations, so it is split by demonstration. The "10 nm" capability of Phase 0 headline item 5 is registered as A-04 and judged non-headline: it is a premise imported from the literature, not a result of this paper, and the sentence that uses it (abstract s.3) is a forecast (A-06).

## Group A: Implementation, timing and instrument performance

### A-01
- **Text (verbatim):** "We report the implementation of time resolution in soft-X-ray ptychography magnetic imaging at the HERMES beamline of synchrotron SOLEIL."
- **Location:** Abstract s.1; Secs. 2, 3; Figs. 3–6
- **Type:** method
- **Tier:** 2, a new capability at one beamline, within an established framework (stroboscopic soft X-ray imaging, ptychography)
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3–6 (time-resolved XMCD ptychography images); Sec. 2
- **References cited for it:** [Finizio 2018], [Butcher 2025b]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-25

### A-02
- **Text (verbatim):** "The pulse-to-pulse arrival-time jitter is on the order of a few ps RMS, so the effective time resolution is essentially set by the pulse width itself, in total on the order of 50 ps."
- **Location:** Sec. 2.3, p. 9
- **Type:** quantity
- **Tier:** 1, a standard accelerator figure used as the resolution estimate
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; Table 1 gives the bunch FWHM
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-26

### A-03
- **Text (verbatim):** "We demonstrated the monitoring of domain-wall dynamics and magnetization switching with sub-100 ps resolution"
- **Location:** Abstract s.2; Table 1; Figs. 3b, 4
- **Type:** method
- **Tier:** 2, instrument performance claim that needs the evidence a careful instrument paper shows
- **Headline:** yes
- **Evidence offered in the paper:** Table 1 (bunch FWHM 47, 89, 98 ps); Sec. 2.3; delay steps of 236, 250 and 100 ps in Figs. 3, 4
- **References cited for it:** [Finizio 2018]
- **Depends on:** A-02, B-01, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-26

### A-04
- **Text (verbatim):** "First, the spatial resolution has been proven to be 10 nm, and is expected to further improve thanks to higher coherence at fourth-generation synchrotrons, and cameras with a larger number of pixels."
- **Location:** Sec. 1.4, p. 5; abstract s.3
- **Type:** citation
- **Tier:** 1, established benchmark, but stated here without a reference
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence or citation
- **References cited for it:** none given; see C-001 (not cited by the paper)
- **Supplementary material:** not needed
- **Checklist items:** P-24

### A-05
- **Text (verbatim):** "First, it should allow to detect spin waves with wavelength down to 25 nm or so, which is comparable to that of SWs created by moving DWs in tubes in the so-called magnonic regime"
- **Location:** Sec. 3.4, p. 17
- **Type:** interpretation
- **Tier:** 1, a prospect, hedged with 'should'
- **Headline:** no
- **Evidence offered in the paper:** asserted; no resolution measurement in this paper
- **References cited for it:** [Yan 2011]
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-24

### A-06
- **Text (verbatim):** "we believe that time-resolved ptychography magnetic imaging will prove to be very valuable in the coming years"
- **Location:** Abstract s.3
- **Type:** significance
- **Tier:** 1, a forecast, hedged with 'we believe'
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-14

### A-07
- **Text (verbatim):** "In this particular case, the 8-bunch mode provides a 30 : 1 advantage."
- **Location:** Sec. 3.3, p. 14
- **Type:** model
- **Tier:** 1, arithmetic from stated numbers
- **Headline:** no
- **Evidence offered in the paper:** Sec. 3.3 (process of under 1 ns out of about 150 ns; fivefold lower flux, Table 1)
- **Supplementary material:** not needed
- **Checklist items:** P-17

### A-08
- **Text (verbatim):** "The RF frequency of the storage ring at SOLEIL is fRF = 352.202 MHz. Therefore, in the full filling mode the bunches of X-rays arrive every other TRF = 2.839 ns."
- **Location:** Sec. 2.3, p. 9; Table 1, p. 10
- **Type:** quantity
- **Tier:** 1, standard facility parameter
- **Headline:** no
- **Evidence offered in the paper:** stated; Table 1 repeats it (with f = 252.202 MHz)
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### A-09
- **Text (verbatim):** "The full width at half maximum of the X-ray bunches is 47 ps (18 ps root-mean-square, RMS) in the full filling mode."
- **Location:** Sec. 2.3, p. 9; Table 1
- **Type:** quantity
- **Tier:** 1, standard facility parameter
- **Headline:** no
- **Evidence offered in the paper:** stated, no source
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17


## Group B: Domain-wall motion (Sec. 3.2)

### B-01
- **Text (verbatim):** "As seen in the images, the DW moves following the oscillatory excitation, consistent with the effect of the Œrsted field."
- **Location:** Sec. 3.2, p. 12; Fig. 3a
- **Type:** observation
- **Tier:** 2, first time-resolved ptychographic tracking of a DW in this setup
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a: 12 frames at 236 ps over one period, dashed guide for the DW
- **References cited for it:** [Schöbitz 2019]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-18, P-25

### B-02
- **Text (verbatim):** "Consistent with the expected effect of the Œrsted field, two consecutive DWs move along opposite directions."
- **Location:** Sec. 3.2, p. 12; Fig. 3b
- **Type:** observation
- **Tier:** 1, qualitative direction of motion
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b: 6 frames at 250 ps, two dashed guides
- **References cited for it:** [Schöbitz 2019]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-18

### B-03
- **Text (verbatim):** "From this series, the maximum velocity is determined to be v = 640 m/s, reached during around 500 ps when the DW is in its central position."
- **Location:** Sec. 3.2, p. 12; Fig. 3a
- **Type:** quantity
- **Tier:** 2, a velocity that the paper uses to call the motion 'unusually-high'
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a only; no position-against-time data, no method, no uncertainty
- **References cited for it:** [Schöbitz 2019]
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-15, P-21

### B-04
- **Text (verbatim):** "We believe that the unusually-high speed for field-driven DW motion under these two protocols arises from an exchange-spring effect between the DW at the wire periphery, and magnetization robustly lying along the longitudinal direction on the wire axis."
- **Location:** Sec. 3.2, p. 12
- **Type:** interpretation
- **Tier:** 2, a mechanism for a speed beyond what is usual for field-driven motion
- **Headline:** no
- **Evidence offered in the paper:** asserted; refers to Gómez-Cruz 2026 (PRB)
- **References cited for it:** [Gómez-Cruz 2026 PRB]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-05
- **Text (verbatim):** "Time-resolved imaging opens the possibility to directly track DW motion, unraveling the intimate features of the dynamics and providing a more reliable determination of DW speed."
- **Location:** Sec. 3.2, p. 12
- **Type:** significance
- **Tier:** 1, general advantage of time-resolved imaging
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a, 3b
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-06
- **Text (verbatim):** "The high spatial resolution of ptychography may help identifying fine changes in the internal structure of the DW during its dynamics, such as distortion and change of width."
- **Location:** Sec. 3.2, p. 12
- **Type:** significance
- **Tier:** 1, a prospect, hedged with 'may'
- **Headline:** no
- **Evidence offered in the paper:** asserted; DW structure is not analysed in Fig. 3
- **Depends on:** A-04, B-01
- **Supplementary material:** not needed
- **Checklist items:** P-24

### B-07
- **Text (verbatim):** "Series of ptychography XMCD images of a nanowire with composition Fe70Ni30 and diameter 245 nm."
- **Location:** Fig. 3 caption, p. 13; Sec. 2.2, p. 7
- **Type:** observation
- **Tier:** 1, description of the sample shown
- **Headline:** no
- **Evidence offered in the paper:** Sec. 2.2 lists series 1 as Fe20Ni80 with Fe70Ni30 modulations, 245 nm; Fig. 5 calls the 245 nm wire Fe20Ni80
- **Supplementary material:** not needed
- **Checklist items:** P-16


## Group C: Fast magnetization switching (Sec. 3.3)

### C-01
- **Text (verbatim):** "This series shows that switching of circulation at the modulation is achieved"
- **Location:** Sec. 3.3, p. 14; Fig. 4
- **Type:** observation
- **Tier:** 2, first real-time image series of current-driven circulation switching, as the paper states
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4: 8 frames at 100 ps, 3 ns pulse of 3.6×10^11 A/m²
- **References cited for it:** [Álvaro Gómez 2022], [Schöbitz 2019]
- **Depends on:** A-01, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-18, P-25

### C-02
- **Text (verbatim):** "switching of circulation at the modulation is achieved in a few hundreds of picoseconds"
- **Location:** Sec. 3.3, p. 14; Fig. 4
- **Type:** quantity
- **Tier:** 2, a duration of a fast process that depends on timing and averaging
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 (100 ps steps)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-25, P-26

### C-03
- **Text (verbatim):** "the width (measured along the wire axis) and magnitude of the contrast appear smaller during 200 ps, providing hints about the detailed switching mechanism."
- **Location:** Sec. 3.3, p. 14; Fig. 4
- **Type:** interpretation
- **Tier:** 2, a mechanism inferred from fine image detail
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 (qualitative); no profile or noise estimate
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-25

### C-04
- **Text (verbatim):** "we have determined that the threshold for switching circulation in large-magnetization modulations of these particular wires is 3 × 1011 A/m2."
- **Location:** Sec. 3.3, p. 14
- **Type:** quantity
- **Tier:** 1, a measured threshold from static imaging
- **Headline:** no
- **Evidence offered in the paper:** asserted; static images and number of wires or pulses not shown
- **References cited for it:** [Álvaro Gómez 2022]
- **Supplementary material:** partly needed; not supplied
- **Checklist items:** P-3, P-10, P-20


## Group D: Spin waves (Sec. 3.4)

### D-01
- **Text (verbatim):** "We demonstrated the monitoring of … spin-wave emission and propagation"
- **Location:** Abstract s.2; Sec. 3.4, pp. 16–17; Fig. 5
- **Type:** interpretation
- **Tier:** 2, identifying a periodic contrast as emitted, propagating spin waves needs more than one image series
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5b–d (one frequency, 1056.61 MHz; six frames)
- **References cited for it:** [Wintz 2016], [Körber 2021b]
- **Depends on:** A-01, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-11, P-13, P-28

### D-02
- **Text (verbatim):** "Longitudinal cross-sections of the latter (Figure 5d) clearly show that the wave moves away from the DW by one wavelength 170 nm over one period, as expected for the emission of spin waves."
- **Location:** Sec. 3.4, p. 16; Fig. 5d
- **Type:** observation
- **Tier:** 2, a wavelength and phase progression read from hand-guided lines
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5d (cross-sections, 34 nm width average, 1% scale bar)
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-23, P-28

### D-03
- **Text (verbatim):** "We believe that we are instead imaging the SWs arising from the neighboring DWs (say, labeled n − 2, n and n + 2), outside the field of view, and that no SW is emitted from one of two DWs."
- **Location:** Sec. 3.4, p. 16
- **Type:** interpretation
- **Tier:** 2, a mechanism for the observed direction, resting on data not shown
- **Headline:** no
- **Evidence offered in the paper:** asserted; neighbouring DWs outside the field of view; no data shown
- **References cited for it:** [Otálora 2016]
- **Depends on:** D-02, D-04, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-28

### D-04
- **Text (verbatim):** "However, backward propagation is not possible as what is observed with an ac excitation is the phase velocity, which is always positive."
- **Location:** Sec. 3.4, p. 16
- **Type:** interpretation
- **Tier:** 1, a physical argument from textbook spin-wave theory
- **Headline:** no
- **Evidence offered in the paper:** argument only
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-28

### D-05
- **Text (verbatim):** "We have confirmed with micromagnetic simulations using the TetraX software … that a band gap is indeed open for one direction of propagation"
- **Location:** Sec. 3.4, p. 16
- **Type:** model
- **Tier:** 2, a simulation result on non-reciprocity that carries a substantial interpretation
- **Headline:** no
- **Evidence offered in the paper:** asserted; no simulation shown; 'provided elsewhere' (Curci et al. 2027)
- **References cited for it:** [Körber 2021a], [Curci 2027]
- **Supplementary material:** fully needed; not supplied
- **Checklist items:** P-2, P-3, P-10


## Group E: Domain response and resonance (Sec. 3.5)

### E-01
- **Text (verbatim):** "We demonstrated the monitoring of … magnetic resonances, up to several GHz."
- **Location:** Abstract s.2; Sec. 3.5, pp. 17–18; Fig. 6
- **Type:** observation
- **Tier:** 2, imaging a resonance requires amplitude or phase against frequency
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6 (two of eleven frequencies; six delays each); text p. 17–18
- **References cited for it:** [Martin 2026]
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-6, P-13, P-14, P-27

### E-02
- **Text (verbatim):** "For each frequency the wire displays a black-white contrast across its width (Figure 6), reverting every half period or so, consistent with the expected response to the ac Œrsted field."
- **Location:** Sec. 3.5, pp. 17–18; Fig. 6
- **Type:** observation
- **Tier:** 1, qualitative driven response
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6 (two frequencies shown)
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-22

### E-03
- **Text (verbatim):** "a density of 2.2 × 1010 A/m2, which translates in an exciting Œrsted field of 1 mT at the periphery of the wire."
- **Location:** Sec. 3.5, p. 17
- **Type:** quantity
- **Tier:** 1, standard Ampère-law estimate
- **Headline:** no
- **Evidence offered in the paper:** derived; no equation shown
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-17

### E-04
- **Text (verbatim):** "the resonance frequency, expected to be around 3.7 GHz for this mode, based on micromagnetic simulations using TetraX."
- **Location:** Sec. 3.5, p. 18
- **Type:** model
- **Tier:** 1, simulation value attached to a mode of a recent paper
- **Headline:** no
- **Evidence offered in the paper:** asserted; simulation not shown
- **References cited for it:** [Martin 2026]
- **Supplementary material:** partly needed; not supplied
- **Checklist items:** P-3, P-10

### E-05
- **Text (verbatim):** "Thus, frequencies larger than ∼ 5 GHz will be difficult to investigate."
- **Location:** Sec. 3.5, p. 18
- **Type:** method
- **Tier:** 1, a limit following from the pulse width
- **Headline:** no
- **Evidence offered in the paper:** reasoning from 'limited to 50 ps at most'
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-17


## Group F: Filling modes, outlook and significance

### F-01
- **Text (verbatim):** "Partial filling modes of synchrotrons are particularly relevant for the physical and heat-management time scales of spintronics."
- **Location:** Abstract s.4; Secs. 3.3, 4.1
- **Type:** significance
- **Tier:** 2, an argument about time scales and heating, with an example
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 3.3 (rest time, 8-bunch mode), Sec. 4.1; Figs. 3b, 4; temperature values not given
- **References cited for it:** [Finizio 2018]
- **Depends on:** A-07, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-14, P-17

### F-02
- **Text (verbatim):** "For instance, at SOLEIL the reduction of flux in the 8-bunch mode is only fivefold with respect to full feeling, meaning a reduction of S/N ratio of only slightly above 2."
- **Location:** Sec. 4.1, p. 19; Table 1
- **Type:** model
- **Tier:** 1, arithmetic from Table 1
- **Headline:** no
- **Evidence offered in the paper:** Table 1 (500 mA against 100 mA)
- **Supplementary material:** not needed
- **Checklist items:** P-17

### F-03
- **Text (verbatim):** "including a few with ptychography(Butcher et al., 2025b)"
- **Location:** Sec. 1.4, p. 5
- **Type:** citation
- **Tier:** 1, a literature statement
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [Butcher 2025b]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-04
- **Text (verbatim):** "ptychography cannot be combined with register-based fast-counting electronics to implement time resolution with arbitrary periods of patterns"
- **Location:** Sec. 1.4, pp. 5–6
- **Type:** method
- **Tier:** 1, a statement about the present camera type
- **Headline:** no
- **Evidence offered in the paper:** reasoning; compare with Sec. 4.2
- **References cited for it:** [Finizio 2018]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-05
- **Text (verbatim):** "The SOLEIL II reference design, for instance, targets a natural bunch length of roughly 9 ps RMS, translating to a Gaussian profile of about 21 ps FWHM under baseline operating conditions"
- **Location:** Sec. 4.2, p. 20
- **Type:** citation
- **Tier:** 1, a design parameter from a conference paper
- **Headline:** no
- **Evidence offered in the paper:** citation (Gubaidulin 2024); arithmetic
- **References cited for it:** [Gubaidulin 2024]
- **Supplementary material:** not needed
- **Checklist items:** P-17

### F-06
- **Text (verbatim):** "The EIGER-iLGAD detector, which merges a hybrid-pixel readout architecture with inverse low-gain avalanche diode sensors, has successfully demonstrated single-photon counting down to roughly 550 eV, enabling ptychographic imaging at the Fe L3 edge (707 eV)"
- **Location:** Sec. 4.2, p. 21
- **Type:** citation
- **Tier:** 1, a literature statement
- **Headline:** no
- **Evidence offered in the paper:** citation (Baruffaldi 2025)
- **References cited for it:** [Baruffaldi 2025]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-07
- **Text (verbatim):** "A raw, uncompressed stream from a 2048×2048 pixel detector operating at 1 kHz with 16-bit depth generates about 67 Gbit/s exclusive of metadata and network overheads."
- **Location:** Sec. 4.2, p. 21
- **Type:** quantity
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** derived
- **Supplementary material:** not needed
- **Checklist items:** P-17

### F-08
- **Text (verbatim):** "We believe that time-resolved ptychography combined with low-filling modes will bring new insights, revealing fine details in the inner structure of dynamic magnetization structures or localized resonance modes"
- **Location:** Sec. 4.1, p. 18
- **Type:** significance
- **Tier:** 1, a forecast, hedged with 'we believe'
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** A-04, F-01
- **Supplementary material:** not needed
- **Checklist items:** P-14


## Group G: Background statements imported from the literature

### G-01
- **Text (verbatim):** "Consequently, the dipolar exchange length has similar values in these materials, typically in the range 3 nm to 7 nm."
- **Location:** Sec. 1.2, p. 3; abstract s.3
- **Type:** quantity
- **Tier:** 1, textbook quantity
- **Headline:** no
- **Evidence offered in the paper:** derived from A ≈ 10^-11 J/m and Ms ≈ 10^6 A/m
- **References cited for it:** [Hubert & Schäfer 1999]
- **Supplementary material:** not needed
- **Checklist items:** P-17

### G-02
- **Text (verbatim):** "tuning the X-ray energy slightly below the absorption edge allows to sharply decrease absorption, while reasonably preserving magnetic scattering(Neethirajan et al., 2024)"
- **Location:** Sec. 1.4, p. 5; Sec. 2.1, p. 7
- **Type:** citation
- **Tier:** 1, a literature statement used to justify a method choice
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [Neethirajan 2024]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-03
- **Text (verbatim):** "their potential for reaching speed of several hundreds of m/s when driven by spin-transfer torque, along with the key role played by the Œrsted field(Schöbitz et al., 2019)"
- **Location:** Sec. 3.2, p. 11
- **Type:** citation
- **Tier:** 1, a literature statement
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [Schöbitz 2019]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-04
- **Text (verbatim):** "Non-reciprocal propagation of spin waves (SWs) in 3D nanosystems due to curvature has been predicted"
- **Location:** Sec. 3.4, p. 14
- **Type:** citation
- **Tier:** 1, a literature statement
- **Headline:** no
- **Evidence offered in the paper:** citation only
- **References cited for it:** [Otálora 2016]
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report the implementation of time resolution…" | A-01 |
| Abstract 2: "We demonstrated the monitoring of domain-wall dynamics…" | A-03, A-02, B-01, B-02, B-03, C-01, C-02, D-01, D-02, E-01, E-02 |
| Abstract 3: "Owing to the capability of ptychography to reach or exceed 10 nm…" | A-04, G-01, A-06 |
| Abstract 4: "Partial filling modes of synchrotrons are particularly relevant…" | F-01, A-07, F-02 |
| Synopsis: "The HERMES beamline at SOLEIL synchrotron now offers time resolution…" | A-01, A-03 |
| Sec. 3.2 conclusion: "Time-resolved imaging opens the possibility to directly track DW motion…" | B-05, B-06 |
| Sec. 3.3: "This series shows that switching of circulation…" | C-01, C-02, C-03, C-04 |
| Sec. 3.4: "The high spatial resolution of ptychography provides several decisive advantages…" | A-05, D-03, D-04, D-05 |
| Sec. 3.5 last paragraph: "The application of time-resolved ptychography to ferromagnetic resonance get its limits…" | A-02, E-05 |
| Sec. 4.1: "In contrast, low-filling modes offer a rest time…" and "We believe that time-resolved ptychography combined with low-filling modes…" | F-01, F-08, F-02 |
| Sec. 4.2 (fourth-generation facilities and detectors) | F-05, F-06, F-07 |

## Reading list

For Phase 4: [Butcher 2025a] (not cited by the paper; the main outside support for the 10 nm statement A-04, which is part of abstract s.3), [Butcher 2025b] (F-03, novelty context for A-01), [Neethirajan 2024] (G-02, a method choice), [Gómez-Cruz 2026 PRB] (B-04), [Schöbitz 2019] (G-03, B-01 context), [Baruffaldi 2025] (F-06), [Körber 2021b] (D-01 context). Not read in full: [Otálora 2016], [Finizio 2018], [Finizio 2026], [Gubaidulin 2024] (records only or not found); the statements that rest on them are marked unverified.
