# Phase 2: Claims registry

## Group A: Architecture, electronics and cryogenics

### A-01
- **Text (verbatim):** "The instrument integrates scanning tunneling microscopy and spectroscopy, capacitance-based non-contact positioning, and radio-frequency noise measurement."
- **Location:** Abstract
- **Type:** method
- **Tier:** 1, standard techniques combined
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1-7
- **Supplementary material:** not needed
- **Checklist items:** P-7

### A-02
- **Text (verbatim):** "In the implemented configuration, a bandwidth of about 20 kHz was achieved at a gain of about 0.1 V/nA"
- **Location:** Sec. II; Fig. 4
- **Type:** quantity
- **Tier:** 1, routine electronics figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a,b)
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-03
- **Text (verbatim):** "The finite rise and fall times reflect the bandwidth limitation (about 20 kHz) of the first stage."
- **Location:** Caption of Fig. 4
- **Type:** interpretation
- **Tier:** 1, circuit attribution
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a,b)
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-04
- **Text (verbatim):** "Its resonance frequency is 9.88 MHz, and the equivalent load resistance excluding the tunnel resistance is about 33 kΩ."
- **Location:** Sec. II
- **Type:** quantity
- **Tier:** 1, circuit parameters
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a,c,d)
- **Supplementary material:** not needed
- **Checklist items:** P-9

### A-05
- **Text (verbatim):** "This approach moves the most sensitive amplification stage into the cryogenic region and thereby reduces the contribution of noise from the subsequent stages."
- **Location:** Sec. II
- **Type:** method
- **Tier:** 1, standard cryogenic amplification
- **Headline:** no
- **Evidence offered in the paper:** asserted; standard design
- **Supplementary material:** not needed

### A-06
- **Text (verbatim):** "a temperature of 4.2 K has been achieved at both the sample and the cryogenic gain stage"
- **Location:** Sec. II
- **Type:** observation
- **Tier:** 1, routine for a bath cryostat
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-07
- **Text (verbatim):** "the cryostat maintains its operating regime for up to 26 h using 1 liter of liquid 4 He"
- **Location:** Sec. II
- **Type:** quantity
- **Tier:** 1, cryostat hold time
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Group B: Positioning and imaging

### B-01
- **Text (verbatim):** "We developed protocols for capacitive search of a structure on a partially insulating substrate with micrometer-scale spatial resolution"
- **Location:** Sec. VIII
- **Type:** method
- **Tier:** 1, established technique applied
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(b)
- **References cited for it:** [24]
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-02
- **Text (verbatim):** "features about 2 µm wide could be reliably distinguished with the tip positioned about 1 µm above the sample"
- **Location:** Sec. III; Fig. 2(b.4)
- **Type:** observation
- **Tier:** 1, resolution figure
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b.4)
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-03
- **Text (verbatim):** "The capacitive scanning area using this technique can reach 20 mm2 with a typical scanning time of 2 to 30 min"
- **Location:** Sec. III
- **Type:** quantity
- **Tier:** 1, capability figure
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-04
- **Text (verbatim):** "Implementation on a fast input/output board [NI PCIe 5321, see Fig. 1(a)] reduced the feedback response time to below 20 µs"
- **Location:** Sec. III
- **Type:** quantity
- **Tier:** 1, control-loop figure
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-2

### B-05
- **Text (verbatim):** "it does not require fine tuning to the specifics of the surface to obtain a high-quality scan and substantially reduces the risk of damaging the tip"
- **Location:** Sec. III
- **Type:** method
- **Tier:** 1, standard touch/hopping mode advantage
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3(a,b)
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-06
- **Text (verbatim):** "The data of Figs. 3(a) and 3(b) demonstrate the possibility of topographical measurement of a test Au structure with artificial surface roughness exceeding 10 nm."
- **Location:** Sec. III
- **Type:** observation
- **Tier:** 1, routine imaging
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a,b)
- **Supplementary material:** not needed

### B-07
- **Text (verbatim):** "The lateral resolution of the instrument is at the nanometer scale, which is more than enough to resolve the typical grain size of various thermally evaporated metal films"
- **Location:** Sec. III; Abstract
- **Type:** method
- **Tier:** 2, imaging performance
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(b,c)
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-08
- **Text (verbatim):** "(c) grains of Au thin film on a glass substrate measured at 4.2 K."
- **Location:** Caption of Fig. 3
- **Type:** observation
- **Tier:** 1, routine image
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c)
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group C: Data processing and noise calibration

### C-01
- **Text (verbatim):** "The integer number of samples per sweep period allows complete periods to be identified within each subseries without sample-rounding phase error"
- **Location:** Sec. V
- **Type:** method
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Sec. IV
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-02
- **Text (verbatim):** "This acquisition regime makes it possible to record up to about 10 3 individual noise I–V traces per second and obtain high-quality shot-noise signals on a time scale of ∼ 10 3 s."
- **Location:** Sec. IV
- **Type:** method
- **Tier:** 1, throughput
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6, 7
- **Supplementary material:** not needed

### C-03
- **Text (verbatim):** "This removes sweeps affected by transient mechanical disturbances, short changes of the tip-sample distance, electrical interference, or tunneling instabilities"
- **Location:** Sec. V
- **Type:** method
- **Tier:** 1, data selection
- **Headline:** no
- **Evidence offered in the paper:** Eq. (4)
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10

### C-04
- **Text (verbatim):** "calibration algorithm for the noise chain based on a calibration transistor, which makes it possible to account for the dependence of the noise gain on the equivalent load resistance, the intrinsic current noise of the cryogenic amplifier, and the background contribution"
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, established calibration applied to STM
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. (5)-(9), Fig. 5
- **References cited for it:** [27], [28]
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-05
- **Text (verbatim):** "We developed protocols for capacitive search of a structure ... tip landing, capacitive and touch scanning, and full calibration of the noise chain."
- **Location:** Sec. VIII
- **Type:** method
- **Tier:** 2, absolute calibration is what a noise instrument is judged by
- **Headline:** yes
- **Evidence offered in the paper:** Sec. VI, Fig. 5; Sec. VII
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-4, P-11, P-12

### C-06
- **Text (verbatim):** "The background P bg is determined from the linear extrapolation of P diode (R ∥ ) toward R ∥ = 0, which works well for R ∥ < 200 Ω"
- **Location:** Sec. VI
- **Type:** method
- **Tier:** 1, routine extrapolation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(d)
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-07
- **Text (verbatim):** "allows one to extract the shot noise of the tunnel current even in a nonlinear transport regime using Eq. (9)"
- **Location:** Sec. VI
- **Type:** method
- **Tier:** 1, follows from the calibration
- **Headline:** no
- **Evidence offered in the paper:** Eq. (9), Fig. 7
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-08
- **Text (verbatim):** "The frequency-dependent noise spectral density measured with the spectrum analyzer is shown in Fig. 5(c) by symbols together with the theoretical fits"
- **Location:** Sec. VI
- **Type:** observation
- **Tier:** 1, routine spectra
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(c)
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group D: Noise and transport results, interpretation

### D-01
- **Text (verbatim):** "The linear dependence S I (V ) clearly demonstrates the shot-noise behavior"
- **Location:** Sec. VII; Fig. 6(c)
- **Type:** observation
- **Tier:** 1, expected for a tunnel junction
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6(b,c)
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-02
- **Text (verbatim):** "the obtained Fano factor F = 0.61 is considerably sub-Poissonian"
- **Location:** Sec. VII
- **Type:** quantity
- **Tier:** 2, departs from the expected F = 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(c)
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8, P-11

### D-03
- **Text (verbatim):** "The calibrated noise is fitted with an effective Fano factor F = 0.78, again somewhat below the Poissonian value (F = 1)."
- **Location:** Sec. VII; Fig. 7(c)
- **Type:** quantity
- **Tier:** 2, departs from the expected F = 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(c)
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-11

### D-04
- **Text (verbatim):** "Figure 7(a) shows highquality I–V curves obtained over a single ∼ 1.5 h-long run. The complete dataset was divided into six consecutive traces"
- **Location:** Sec. VII; Fig. 7
- **Type:** observation
- **Tier:** 1, stability demonstration
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(a,b)
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-05
- **Text (verbatim):** "in spite of the strongly nonlinear I–V shape, which comes from the gap in the density of states, the shot noise dependence is still linear, without any indication of gap-related features"
- **Location:** Sec. VII
- **Type:** observation
- **Tier:** 1, expected for single-electron tunneling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(a,c)
- **Supplementary material:** not needed

### D-06
- **Text (verbatim):** "This is not surprising for the d-wave symmetry of the order parameter in Bi 2 Sr 2 CaCu 2 O 8+δ , which results in a dominant contribution of single-particle tunneling over Andreev reflection at sub-gap energies."
- **Location:** Sec. VII
- **Type:** interpretation
- **Tier:** 1, standard argument
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** D-05
- **Supplementary material:** not needed

### D-07
- **Text (verbatim):** "We attribute this reduction to the effect of contamination at the tip apex, which results in a double-tunnel-junction (DTJ) behavior."
- **Location:** Sec. VII
- **Type:** interpretation
- **Tier:** 2, specific mechanism for an anomaly
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **References cited for it:** [2]
- **Depends on:** D-02, D-03
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-08
- **Text (verbatim):** "For such a DTJ one may expect 0.5 < F < 1, depending on the transparency ratio [2]."
- **Location:** Sec. VII
- **Type:** citation
- **Tier:** 1, textbook result
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [2]
- **Supplementary material:** not needed

### D-09
- **Text (verbatim):** "the exact value of the Fano factor is not important for local noise spectroscopy as long as the tunnel transport remains elastic [14]"
- **Location:** Sec. VII
- **Type:** citation
- **Tier:** 2, dismisses the anomaly for the intended use
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [14]
- **Supplementary material:** not needed

### D-10
- **Text (verbatim):** "The fact that the shot noise dependence remains linear up to voltages on the order of 100 mV in Fig. 7(b) clearly shows that inelastic processes are absent."
- **Location:** Sec. VII
- **Type:** interpretation
- **Tier:** 2, inference about transport
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7(c)
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-5

## Group E: Scope and significance

### E-01
- **Text (verbatim):** "an instrument that combines the capabilities of scanning tunneling microscopy, tunneling spectroscopy, and capacitive positioning, and is therefore suitable for local shot-noise measurements in the spirit of the Gramespacher and Büttiker proposal"
- **Location:** Sec. I
- **Type:** significance
- **Tier:** 2, the three-terminal use is the stated goal
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [19]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-02
- **Text (verbatim):** "The developed instrument paves the way for local noise spectroscopy of mesoscopic devices on partially insulating substrates at liquid 4 He temperatures."
- **Location:** Abstract; Sec. VIII
- **Type:** significance
- **Tier:** 2, forward-looking statement resting on the results
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 6, 7
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-7

### E-03
- **Text (verbatim):** "the data of Figs. 6 and 7 demonstrate the capabilities of the instrument in local transport and noise spectroscopy at the nanometer scale"
- **Location:** Sec. VII
- **Type:** significance
- **Tier:** 2, spatial resolution of noise
- **Headline:** no
- **Evidence offered in the paper:** Figs. 6, 7
- **Supplementary material:** not needed
- **Checklist items:** P-14

### E-04
- **Text (verbatim):** "recent progress in STM-based noise measurements still focuses on two-terminal shot noise of normal-superconductor tunnel junctions [20, 21]"
- **Location:** Sec. I
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [20], [21]
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "for a fixed bandwidth ∆f the signal-to-noise ratio can no longer be improved simply by increasing the averaging time"
- **Location:** Sec. I
- **Type:** method
- **Tier:** 1, background statement
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "A cryogenic noise tunneling microscope intended..." | A-01, B-07, E-02 |
| Abstract 2: "The instrument integrates..." | A-01 |
| Abstract 3: "We describe the architecture..." | A-01, C-04 |
| Abstract 4: "Examples of measurement results..." | D-01, D-03, D-04 |
| Abstract 5: "The developed instrument paves the way..." | E-02 |
| Conclusion 1: "We developed and tested..." | A-01, A-06 |
| Conclusion 2: "We developed protocols..." | B-01, C-05 |
| Conclusion 3: "Measurements on gold structures..." | E-02 |

## Reading list

[2], [14], [19], [20] (high); [21], [27], [28] (methods support); Bastiaans et al. 2018 (not cited by the paper; benchmark).
