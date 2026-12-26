# Phase 2: Claims registry

## Group A: Material parameters and calibration

### A-01
- **Text (verbatim):** "we independently characterize the circuit components and transmission-line properties, extracting key material parameters and separating the device response from the surrounding cryogenic measurement chain."
- **Location:** Abstract, p. 1; III, App. B
- **Type:** method
- **Tier:** 1, standard on-wafer calibration
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2–4, 7; App. B
- **References cited for it:** [36]
- **Supplementary material:** not needed
- **Checklist items:** P-5

### A-02
- **Text (verbatim):** "A linear fit [Fig. 2(b)] gives L□k = 9.5 ± 0.2 pH per square."
- **Location:** III A, p. 4; Fig. 2(b)
- **Type:** quantity
- **Tier:** 1, routine extraction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a,b), Eqs. (1)–(3)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13

### A-03
- **Text (verbatim):** "L□k remains approximately constant down to millikelvin temperatures."
- **Location:** III A, p. 4; App. C
- **Type:** model
- **Tier:** 1, BCS behaviour well below Tc
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8, Eq. (C1)
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-04
- **Text (verbatim):** "For a dielectric thickness of d = 120 nm, this gives εr = 6.2 ± 0.3"
- **Location:** III A, p. 4; Fig. 2(d)
- **Type:** quantity
- **Tier:** 1, routine extraction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c,d), Eqs. (4), (5)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-13

### A-05
- **Text (verbatim):** "at the low end of the values from 6.3 to 7.2 reported for plasma-enhanced chemical vapor deposited (PECVD) SiNx, which decrease with increasing nitrogen content [37, 38]."
- **Location:** III A, p. 4
- **Type:** citation
- **Tier:** 1, literature comparison
- **Headline:** no
- **Evidence offered in the paper:** asserted from the references
- **References cited for it:** [37], [38]
- **Depends on:** A-04
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group B: Integrated passive components

### B-01
- **Text (verbatim):** "The low-pass and high-pass filters have −3 dB cutoff frequencies of 8.51 and 10.98 GHz, respectively, both within 2 % of the simulated values."
- **Location:** III B, p. 4; Fig. 3(a,b)
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a,b)
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-02
- **Text (verbatim):** "the measured insertion loss agrees on average with the mismatch loss −10 log10 (1 − |S11|²) to within 0.02 dB, indicating that impedance mismatch, rather than dissipation, accounts for the loss."
- **Location:** III B, p. 4
- **Type:** interpretation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a,b); the comparison itself is not plotted
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-03
- **Text (verbatim):** "The dc block [Fig. 3(c)] has a low-frequency cutoff of 0.68 GHz and a maximum insertion loss of 0.6 dB from 4 to 16 GHz."
- **Location:** III B, p. 4
- **Type:** quantity
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(c)
- **Supplementary material:** not needed
- **Checklist items:** P-14

### B-04
- **Text (verbatim):** "The insertion loss remains below 0.39 dB from 4 to 8 GHz through the low-pass branch ... and below 0.21 dB from 11 to 16 GHz through the high-pass branch ... with more than 26 dB isolation between the two bands."
- **Location:** III B, p. 5; Fig. 3(d)
- **Type:** model
- **Tier:** 1, EM simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(d), simulation only
- **Depends on:** A-02, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-05
- **Text (verbatim):** "we demonstrate a three-wave-mixing KI-TWPA based on a dispersion-engineered artificial transmission line with fully integrated on-chip diplexers and bias tees."
- **Location:** Abstract, p. 1; Sec. V
- **Type:** observation
- **Tier:** 2, new integration within a known architecture
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1, 5, 12
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10

## Group C: Artificial transmission line

### C-01
- **Text (verbatim):** "The cell inductance decreases by 3 % from 2 to 18 µm and lies on average 8 % below the simulation. The capacitance increases linearly with ℓ and lies on average 1 % above the simulation."
- **Location:** III C, p. 5; Fig. 4(a,b)
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a–d), App. D
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-02
- **Text (verbatim):** "The deviation of the model with EM-derived parameters is attributed to an overestimation of the cell inductance, likely because the model does not fully capture the actual geometry of the patterned trace near the center of the unit cell."
- **Location:** III C, p. 5
- **Type:** interpretation
- **Tier:** 1, explanation of a fabrication-model offset
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence for the geometric cause
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-03
- **Text (verbatim):** "The measured and modeled stopbands are centered at 8.71 and 8.74 GHz, respectively."
- **Location:** III C, p. 5; Fig. 4(e,f)
- **Type:** comparison
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(e,f)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-04
- **Text (verbatim):** "The fit gives χf = 0.66, larger than the ideal-stub value of 1/3, which corresponds to Lf = 354 and 117 pH for the unloaded and loaded cells, respectively."
- **Location:** III C, p. 5; Fig. 4(g)
- **Type:** quantity
- **Tier:** 1, effective fit parameter
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(g)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3

### C-05
- **Text (verbatim):** "resolving the contribution of the capacitor-finger inductance allows the circuit model to reproduce the measured dispersion and predict the phase-matching region."
- **Location:** V, p. 10
- **Type:** model
- **Tier:** 2, modelling claim underpinning design
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4(g), 5(a,b), 10
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-11

### C-06
- **Text (verbatim):** "the model predicts the linear degenerate phase-matching condition, k(ωp) = 2k(ωp/2), at ωp/2π = 10.96 GHz, compared with 12.48 GHz for the ideal-stub finger inductance."
- **Location:** III C, p. 5; App. E
- **Type:** model
- **Tier:** 1, calculation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 10, Eqs. (E1)–(E5)
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-07
- **Text (verbatim):** "we obtain scaling currents of I2* = 1.51 mA and I4* = 1.12 mA for the quadratic and quartic terms of the kinetic inductance"
- **Location:** III C, p. 6; App. F
- **Type:** quantity
- **Tier:** 1, standard extraction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11, Eq. (F1)
- **References cited for it:** [33]
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group D: Gain

### D-01
- **Text (verbatim):** "At 10 mK and an estimated input pump power of −47.5 dBm, we measure a mean true gain of 13.4 dB over a 1.63 GHz bandwidth"
- **Location:** Abstract; IV A, Fig. 5(c)
- **Type:** quantity
- **Tier:** 2, device performance
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(c,e), App. H
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-16

### D-02
- **Text (verbatim):** "The on-off gain exceeds the true gain by 16.81 dB, consistent with the insertion loss of the unpumped TWPA relative to the through line"
- **Location:** IV A, p. 7
- **Type:** quantity
- **Tier:** 1, bookkeeping
- **Headline:** no
- **Evidence offered in the paper:** Figs. 5(c), 6(a)
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### D-03
- **Text (verbatim):** "In this band, the simulated true gain agrees with the measured one within 0.4 dB rms."
- **Location:** IV A, p. 7; Fig. 5(c)
- **Type:** comparison
- **Tier:** 1, fit quality after adjustments
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(c), Table I
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-04
- **Text (verbatim):** "With these adjustments, the simulated map reproduces the measured one, including the position and extent of the gain region and the regions of negative on-off gain around it"
- **Location:** IV A, p. 7; Fig. 5(a,b)
- **Type:** comparison
- **Tier:** 1, qualitative comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a,b)
- **Supplementary material:** not needed
- **Checklist items:** P-14

### D-05
- **Text (verbatim):** "We attribute both adjustments to device-to-device variation between the short test line and the amplifier chip."
- **Location:** IV A, p. 6
- **Type:** interpretation
- **Tier:** 1, explanation of model adjustments
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-06
- **Text (verbatim):** "We estimate the pump-line attenuation by adjusting the pump power in the simulation to reproduce the measured gain profile at this pump frequency, which gives Ap = 51 ± 2 dB."
- **Location:** IV A, p. 7; Table I
- **Type:** method
- **Tier:** 1, model-based estimate
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(c), Table I
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-07
- **Text (verbatim):** "We attribute the low pump power to the 250-nm linewidth of the ATL, which yields a scaling current of I2* = 1.51 mA despite the modest sheet kinetic inductance compared with previously demonstrated KI-TWPAs [32, 33]."
- **Location:** V, p. 10
- **Type:** interpretation
- **Tier:** 2, design rationale
- **Headline:** no
- **Evidence offered in the paper:** C-07; comparison not quantified
- **References cited for it:** [32], [33]
- **Depends on:** C-07, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group E: Signal-to-noise and added noise

### E-01
- **Text (verbatim):** "and a mean signal-to-noise ratio improvement of 6.1 dB across the same band."
- **Location:** Abstract; IV B, Fig. 5(d)
- **Type:** quantity
- **Tier:** 2, device performance
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(d), Eqs. (10)–(12)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9

### E-02
- **Text (verbatim):** "We de-embed A to the TWPA input, giving A′ = 101.1±0.2 dB, which sets the reference plane for the input-referred added noise of the TWPA"
- **Location:** IV C, p. 8; App. I
- **Type:** method
- **Tier:** 2, calibration underlying the noise figure
- **Headline:** no
- **Evidence offered in the paper:** Figs. 12, 13
- **References cited for it:** [41]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5, P-17

### E-03
- **Text (verbatim):** "A qubit-based power calibration yields an added noise of 1.3 ± 0.1 photons near 5.5 GHz."
- **Location:** Abstract; IV C, Eq. (13)
- **Type:** quantity
- **Tier:** 2, noise performance
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(f), Eq. (13), App. I, J
- **Depends on:** E-02, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-17

### E-04
- **Text (verbatim):** "Both increase with Pp up to maxima of 14.8 and 7.5 dB at −47.5 dBm."
- **Location:** IV B, p. 8; Fig. 5(e)
- **Type:** observation
- **Tier:** 1, routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(e)
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group F: Insertion loss and TLS

### F-01
- **Text (verbatim):** "We measure an insertion loss of 16.8 dB at ωq/2π ≈ 5.5 GHz for the unpumped TWPA"
- **Location:** IV D, p. 8; Fig. 6(a)
- **Type:** observation
- **Tier:** 1, direct measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(a)
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-02
- **Text (verbatim):** "For comparison, we measure low-power loss tangents from 1.08 × 10−3 to 1.16 × 10−3 in lumped-element resonators with parallel-plate capacitors made from the same SiNx dielectric"
- **Location:** IV D, p. 8; App. K
- **Type:** quantity
- **Tier:** 1, standard resonator measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 14
- **Supplementary material:** not needed
- **Checklist items:** P-19

### F-03
- **Text (verbatim):** "The fitted exponent gives more gradual saturation than the β = 1 dependence of the standard tunneling model [42], as observed in planar resonators [44–46]."
- **Location:** IV D, p. 9
- **Type:** comparison
- **Tier:** 1, fit comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(b), Eq. (14)
- **References cited for it:** [42], [44], [45], [46]
- **Supplementary material:** not needed
- **Checklist items:** P-19

### F-04
- **Text (verbatim):** "The reduced loss and the increased critical power are both consistent with a pump-induced rise of the TLS temperature T"
- **Location:** IV D, p. 9
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(b), Eqs. (15), (16)
- **References cited for it:** [42], [47]
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-05
- **Text (verbatim):** "Our analysis identifies two-level-system-dominated dielectric loss as the primary limitation to the performance of our device."
- **Location:** Abstract; IV D; V
- **Type:** interpretation
- **Tier:** 2, attribution of the limiting mechanism
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 6(a,b), 14
- **Depends on:** F-01, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-19

## Group G: Power handling

### G-01
- **Text (verbatim):** "At a dc bias of 220 µA, the gain rises by 7 to 11 dB above its small-signal value before decreasing"
- **Location:** IV E, p. 9; Fig. 6(c)
- **Type:** observation
- **Tier:** 1, direct measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(c)
- **Supplementary material:** not needed
- **Checklist items:** P-14

### G-02
- **Text (verbatim):** "the lossless pump-depletion model predicts 1 dB of compression relative to the small-signal gain at P1dB ≈ Pp/(4G0) [14], about 26 to 29 dB above the input powers at which we observe the gain decrease or the gain drop abruptly."
- **Location:** IV E, p. 9
- **Type:** comparison
- **Tier:** 1, order-of-magnitude comparison
- **Headline:** no
- **Evidence offered in the paper:** formula and Fig. 6(c)
- **References cited for it:** [14]
- **Supplementary material:** not needed
- **Checklist items:** P-18

### G-03
- **Text (verbatim):** "GTLS reproduces the measured gain for Ps ≤ −110 dBm with root-mean-square deviations of 0.11, 0.15, and 0.39 dB at Pp = −48.5, −48.0, and −47.5 dBm, respectively"
- **Location:** IV E, p. 10; Fig. 6(c)
- **Type:** model
- **Tier:** 2, parameter-transfer test
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(c), Eqs. (17), (18)
- **Depends on:** F-04
- **Supplementary material:** not needed
- **Checklist items:** P-7

### G-04
- **Text (verbatim):** "At ωq, gain expansion consistent with TLS saturation sets the upper limit of the 1-dB linear operating range near Ps = −120 dBm."
- **Location:** IV E, p. 10
- **Type:** interpretation
- **Tier:** 1, direct reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6(c)
- **Depends on:** G-03
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group H: Context, novelty and outlook

### H-01
- **Text (verbatim):** "Kinetic-inductance traveling-wave parametric amplifiers (KI-TWPAs) enable broadband, near-quantum-limited amplification of microwave signals."
- **Location:** Abstract, p. 1
- **Type:** citation
- **Tier:** 1, established
- **Headline:** no
- **Evidence offered in the paper:** references in Sec. I
- **References cited for it:** [6], [17]–[21]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### H-02
- **Text (verbatim):** "three-wave-mixing operation requires a strong pump tone and an additional dc bias, typically combined with the signal using off-chip diplexers and bias tees, limiting performance and scalability."
- **Location:** Abstract, p. 1
- **Type:** citation
- **Tier:** 1, established
- **Headline:** no
- **Evidence offered in the paper:** Sec. I
- **References cited for it:** [21], [27]–[29]
- **Supplementary material:** not needed
- **Checklist items:** P-13

### H-03
- **Text (verbatim):** "what is, to our knowledge, the first demonstration of three-wave-mixing (3WM) gain in a KI-TWPA with on-chip diplexers and bias tees."
- **Location:** I, p. 2
- **Type:** significance
- **Tier:** 2, priority claim
- **Headline:** yes
- **Evidence offered in the paper:** asserted
- **References cited for it:** [21], [27]–[29]
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-10

### H-04
- **Text (verbatim):** "This connection between component characterization and amplifier performance provides a practical basis for designing and evaluating integrated TWPAs."
- **Location:** V, p. 10; abstract last sentence
- **Type:** significance
- **Tier:** 1, hedged outlook
- **Headline:** no
- **Evidence offered in the paper:** Secs. III, IV
- **Depends on:** C-05, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-11

### H-05
- **Text (verbatim):** "Replacing the SiNx film with a lower-loss dielectric offers a direct route to improving performance while retaining the integrated architecture. Amorphous silicon is a promising candidate, with low-power loss tangents approaching 10−5 [49, 50]."
- **Location:** V, p. 10
- **Type:** significance
- **Tier:** 1, outlook
- **Headline:** no
- **Evidence offered in the paper:** F-05
- **References cited for it:** [49], [50]
- **Depends on:** F-05
- **Supplementary material:** not needed
- **Checklist items:** P-11

### H-06
- **Text (verbatim):** "A higher sheet kinetic inductance would allow wider ATL features for the same target gain, potentially improving fabrication yield."
- **Location:** V, p. 10
- **Type:** model
- **Tier:** 1, design suggestion
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-11

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Kinetic-inductance traveling-wave…" | H-01 |
| Abstract 2: "However, three-wave-mixing…" | H-02 |
| Abstract 3: "Here, we demonstrate…" | B-05 |
| Abstract 4: "Using calibrated on-chip…" | A-01 |
| Abstract 5: "At 10 mK…" | D-01, E-01, D-06 |
| Abstract 6: "A qubit-based…" | E-03 |
| Abstract 7: "Our analysis identifies…" | F-05 |
| Abstract 8: "These results demonstrate…" | B-05, H-04 |
| Conclusion: "We demonstrate a NbTiN…" | B-05 |
| Conclusion: "At 10 mK, we obtain…" | D-01, E-01 |
| Conclusion: "We attribute the low pump power…" | D-07 |
| Conclusion: "Calibrated on-chip measurements…" and "In particular…" | A-01, C-05 |
| Conclusion: "Using the component measurements…" and "This connection…" | D-04, H-04 |
| Conclusion: "Dielectric loss…", "Despite the unpumped…" | F-05, E-03 |
| Conclusion: "Replacing the SiNx…", "Amorphous silicon…" | H-05 |
| Conclusion: "A higher sheet…" | H-06 |
| Conclusion: "The methods presented here provide…" | H-04 |

## Reading list (Phase 4)

[21], [29], [32], [33], [38], [41], and [14] (basis of G-02).
