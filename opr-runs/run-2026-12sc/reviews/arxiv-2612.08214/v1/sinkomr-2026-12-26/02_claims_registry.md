# Phase 2: Claims registry

E-07 appears in the abstract but is not marked headline: the paper offers it as a conditional estimate beside its headline value, the 82.1 ps upper bound (E-01, E-02).

## Group A: Device and optical design

### A-01
- **Text (verbatim):** "a 20 µm long U-shaped niobium-titanium nitride (NbTiN) nanowire absorbs the light guided in a silicon nitride waveguide"
- **Location:** Abstract; p. 2; Fig. 1a
- **Type:** method
- **Tier:** 1, established device geometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a SEM; design simulations
- **References cited for it:** [7], [33]
- **Supplementary material:** partly needed; not available

### A-02
- **Text (verbatim):** "For the optical measurements, light was launched into the waveguide through the grating coupler and taper."
- **Location:** p. 3; Abstract sentence 2
- **Type:** method
- **Tier:** 2, all optical figures rest on the light path
- **Headline:** yes
- **Evidence offered in the paper:** asserted; SEM of coupler; imaging optics described
- **Depends on:** A-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-4

### A-03
- **Text (verbatim):** "mode-solver simulations show that its two 10 µm long arms attenuate the fundamental transverse-electric (TE) mode at 532 nm by about 34 dB"
- **Location:** p. 2
- **Type:** model
- **Tier:** 1, routine mode simulation
- **Headline:** no
- **Evidence offered in the paper:** Sec. II, Fig. S1
- **References cited for it:** [33]
- **Supplementary material:** fully needed; not available

### A-04
- **Text (verbatim):** "according to finite-difference time-domain simulations, it also meets the phase-matching condition for 532 nm light incident at about 13.5°"
- **Location:** p. 2
- **Type:** model
- **Tier:** 1, grating equation
- **Headline:** no
- **Evidence offered in the paper:** Sec. III, Fig. S2; period in Fig. 1a
- **Supplementary material:** partly needed; not available

### A-05
- **Text (verbatim):** "It was designed for 585 nm, within the (580 ± 10) nm band that contains the zero-phonon lines of more than 85% of the quantum emitters engineered in few-layer hBN."
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1, imported statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [19]
- **Supplementary material:** not needed

## Group B: Transport characterization

### B-01
- **Text (verbatim):** "The switching currents are Ic = 13.8 and 11.4 µA, and the retrapping currents are Ir = 2.2 and 1.8 µA, respectively"
- **Location:** p. 3; Fig. 1b
- **Type:** quantity
- **Tier:** 1, routine transport
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-02
- **Text (verbatim):** "gives the normal-state resistance Rn = (363 ± 3) kΩ and the midpoint Tcr = (8.8 ± 0.1) K."
- **Location:** p. 3; Fig. 1c
- **Type:** quantity
- **Tier:** 1, routine fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### B-03
- **Text (verbatim):** "Because the retrapping current falls below the 1 µA probe current above 8.1 K, Tcr is a lower bound."
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 1, self-heating argument
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c, S3
- **Depends on:** B-02
- **Supplementary material:** partly needed; not available

### B-04
- **Text (verbatim):** "The fit gives I0 = (19.1 ± 0.2) µA and Tcsw = (8.2 ± 0.1) K."
- **Location:** p. 3; Fig. 1d
- **Type:** quantity
- **Tier:** 1, empirical fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1d
- **References cited for it:** [39]
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Group C: Counting, dark counts and efficiency

### C-01
- **Text (verbatim):** "A fit of PCR − DCR with the error-function sigmoid of the Fano-fluctuation model places the onset of the plateau, where the fit reaches 98% of its maximum, at 9.31 µA (0.67Ic)."
- **Location:** p. 4; Fig. 2
- **Type:** quantity
- **Tier:** 1, standard analysis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **References cited for it:** [40], [41]
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-12

### C-02
- **Text (verbatim):** "the photon count rate reaches a plateau at 0.67 times the switching current, indicating saturated internal detection efficiency"
- **Location:** Abstract; p. 5
- **Type:** interpretation
- **Tier:** 2, new device result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **References cited for it:** [36]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-12

### C-03
- **Text (verbatim):** "the dark count rate is at most 1 count/s up to 0.81 times the switching current"
- **Location:** Abstract; pp. 3, 5; Fig. 2
- **Type:** observation
- **Tier:** 2, device performance figure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-10

### C-04
- **Text (verbatim):** "The system detection efficiency, the plateau count rate divided by this photon flux, is 2.4 × 10−4."
- **Location:** p. 3; Abstract
- **Type:** quantity
- **Tier:** 2, device performance figure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2; stated power
- **Depends on:** A-02
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3, P-11

### C-05
- **Text (verbatim):** "The system detection efficiency is 2.4 × 10−4, limited mainly by the free-space coupling into the grating."
- **Location:** Abstract; p. 3
- **Type:** interpretation
- **Tier:** 2, attribution of a 36 dB loss
- **Headline:** yes
- **Evidence offered in the paper:** design argument; no loss measurement
- **Depends on:** C-04
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-5, P-13

### C-06
- **Text (verbatim):** "The simulated absorption of more than 99.9% of the fundamental TE mode and the saturated internal detection efficiency indicate that the on-chip detection efficiency is high"
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, efficiency not measured
- **Headline:** no
- **Evidence offered in the paper:** simulation and Fig. 2
- **Depends on:** A-03, C-02
- **Supplementary material:** fully needed for simulation; not available
- **Checklist items:** P-13

### C-07
- **Text (verbatim):** "At 4.5 K (supplementary Fig. S5; Ic = 11.25 µA, measured before the sweep) the plateau starts at 0.81Ic, where the DCR is already about 30 counts/s"
- **Location:** p. 4
- **Type:** observation
- **Tier:** 1, routine sweep
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **Supplementary material:** fully needed; not available

### C-08
- **Text (verbatim):** "the dark-corrected PCR (PCR − DCR) stays on the plateau up to 0.97Ic"
- **Location:** p. 3; Fig. 2
- **Type:** observation
- **Tier:** 1, visible in data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed

## Group D: Reset time and inductance

### D-01
- **Text (verbatim):** "Its 1/e decay time, the reset time, is τ = 1.78 ns with a statistical error of 0.005 ns."
- **Location:** p. 4; title; Abstract; Fig. 3
- **Type:** quantity
- **Tier:** 2, headline performance figure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3; window test
- **References cited for it:** [8], [30], [37], [42]
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-2, P-6

### D-02
- **Text (verbatim):** "Because the nanowire is short, its kinetic inductance is low, and the device resets in 1.78 ns"
- **Location:** p. 2
- **Type:** interpretation
- **Tier:** 2, recovery of the detector inferred from pulse shape
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **References cited for it:** [23]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-14

### D-03
- **Text (verbatim):** "They show the same 0.14 ns spread, so the spread reflects noise rather than a real variation of the reset time. The R2 selection changes the mean τ of the synthetic pulses by less than 0.01 ns"
- **Location:** p. 4
- **Type:** method
- **Tier:** 1, processing check
- **Headline:** no
- **Evidence offered in the paper:** synthetic-pulse test; Fig. S7
- **Depends on:** D-01
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-6

### D-04
- **Text (verbatim):** "The mean-pulse τ stays between 1.77 and 1.80 ns from 8.0 to 13.0 µA"
- **Location:** p. 4
- **Type:** observation
- **Tier:** 1, routine sweep
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6(c)
- **Supplementary material:** fully needed; not available

### D-05
- **Text (verbatim):** "with the load resistance RL = 50 Ω the measured τ corresponds to a total series inductance of 89 nH"
- **Location:** p. 4
- **Type:** model
- **Tier:** 1, L = τR
- **Headline:** no
- **Evidence offered in the paper:** τ and assumed load
- **References cited for it:** [23]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-06
- **Text (verbatim):** "the expected kinetic inductance is Lk ≈ ħRn/(πΔ) = 57 nH for Rn = 363 kΩ and Δ = 1.76kBTcr. Because Tcr is a lower bound, this is an upper bound"
- **Location:** p. 4
- **Type:** model
- **Tier:** 1, textbook formula
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1c values
- **References cited for it:** [43]
- **Depends on:** B-02, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-15

### D-07
- **Text (verbatim):** "The bias independence of τ supports a reset limited by kinetic inductance."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, mechanism assignment
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6(c)
- **Depends on:** D-04
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-5, P-7

### D-08
- **Text (verbatim):** "Its inductance per square is nonetheless high for NbTiN, as expected from its sheet resistance of about 1.8 kΩ per square (Rn/200)."
- **Location:** p. 4
- **Type:** quantity
- **Tier:** 2, unusual material value
- **Headline:** no
- **Evidence offered in the paper:** R(T) divided by 200 squares
- **Depends on:** B-02
- **Supplementary material:** partly needed (fabrication); not available
- **Checklist items:** P-15

### D-09
- **Text (verbatim):** "The low inductance of the short nanowire gives a reset time of 1.78 ns"
- **Location:** Abstract; pp. 4, 5
- **Type:** interpretation
- **Tier:** 2, causal attribution in the headline
- **Headline:** yes
- **Evidence offered in the paper:** τ = L/R estimate; 200 squares
- **References cited for it:** [23]
- **Depends on:** D-01, D-05, D-06, D-08
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-7, P-15

### D-10
- **Text (verbatim):** "about one-fifth of that reported for a waveguide-integrated NbTiN detector with a nanowire about 300 µm long"
- **Location:** Abstract; pp. 4, 5
- **Type:** comparison
- **Tier:** 1, ratio of two published values
- **Headline:** yes
- **Evidence offered in the paper:** 1.78 ns against 9.8 ns of [7]
- **References cited for it:** [7]
- **Depends on:** D-01
- **Supplementary material:** not needed

### D-11
- **Text (verbatim):** "The reset time is comparable to the 1.7 ns of a 45 µm long NbTiN waveguide detector at 1550 nm."
- **Location:** p. 4; p. 2
- **Type:** comparison
- **Tier:** 1, literature comparison
- **Headline:** no
- **Evidence offered in the paper:** citation; Table S1
- **References cited for it:** [37]
- **Depends on:** D-01
- **Supplementary material:** not needed

### D-12
- **Text (verbatim):** "It is longer than the 0.87 ns of a 20 µm long NbTiN nanowire on a Ta2O5 waveguide, which may reflect a lower sheet resistance of that film."
- **Location:** p. 4
- **Type:** comparison
- **Tier:** 1, literature comparison
- **Headline:** no
- **Evidence offered in the paper:** citation; Table S1
- **References cited for it:** [32]
- **Depends on:** D-01
- **Supplementary material:** not needed

### D-13
- **Text (verbatim):** "Two contributions explain why our reset time is only about one-fifth of that of Ref. 7, although its nanowire, also 100 nm wide, is about 15 times longer"
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, explanation with unmeasured terms
- **Headline:** no
- **Evidence offered in the paper:** argument only
- **References cited for it:** [7]
- **Depends on:** D-08, D-10
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Group E: Timing jitter

### E-01
- **Text (verbatim):** "The system timing jitter, 82.1 ps full width at half maximum"
- **Location:** Abstract; p. 5; Fig. 4a
- **Type:** quantity
- **Tier:** 2, headline performance figure
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a
- **Supplementary material:** not needed
- **Checklist items:** P-2

### E-02
- **Text (verbatim):** "Since nothing is subtracted, it is an upper bound on the detector jitter."
- **Location:** p. 5; Abstract
- **Type:** interpretation
- **Tier:** 1, follows from convolution
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a
- **Depends on:** E-01
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "The laser pulse, 72 ps full width at half maximum (FWHM), is the largest contribution to the measured jitter."
- **Location:** p. 5
- **Type:** quantity
- **Tier:** 1, manufacturer value
- **Headline:** no
- **Evidence offered in the paper:** manufacturer calibration
- **Supplementary material:** not needed
- **Checklist items:** P-3

### E-04
- **Text (verbatim):** "It decreases from 121.4 to 75.7 ps as the bias increases. The pulse height grows from about 107 to 170 mV"
- **Location:** p. 5; Fig. 4b
- **Type:** observation
- **Tier:** 1, standard behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, S9
- **References cited for it:** [28]
- **Supplementary material:** partly needed; not available

### E-05
- **Text (verbatim):** "Even at p = 73.675%, which for Poisson light corresponds to a mean of −ln(1 − p) = 1.33 photons per pulse that could each trigger a detection, first-photon timing does not narrow the histogram."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, departs from first-photon statistics for the stated pulse
- **Headline:** no
- **Evidence offered in the paper:** Fig. S10
- **Depends on:** E-03
- **Supplementary material:** fully needed for data; not available
- **Checklist items:** P-5, P-16

### E-06
- **Text (verbatim):** "Because the FWHM does not depend on the detection probability, the measurement is in the single-photon regime"
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 1, attenuated-laser regime
- **Headline:** no
- **Evidence offered in the paper:** Fig. S10
- **Depends on:** E-05
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-11

### E-07
- **Text (verbatim):** "assuming Gaussian profiles, removing the pulse width in quadrature leaves about 40 ps"
- **Location:** Abstract; p. 5; Fig. 4b
- **Type:** quantity
- **Tier:** 2, deconvolved value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4, S10
- **Depends on:** E-01, E-03
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-2, P-16

## Group F: Outlook and background

### F-01
- **Text (verbatim):** "The short reset time and low dark count rate are relevant for the time-resolved detection of visible photons guided or generated on a photonic chip."
- **Location:** Abstract; p. 5
- **Type:** significance
- **Tier:** 1, modest applicability statement
- **Headline:** no
- **Evidence offered in the paper:** C-03, D-01, E-01
- **References cited for it:** [49]
- **Depends on:** C-03, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8

### F-02
- **Text (verbatim):** "We expect similar timing at the 585 nm hBN emission"
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 1, small change of photon energy
- **Headline:** no
- **Evidence offered in the paper:** argument
- **References cited for it:** [28], [46]–[48]
- **Depends on:** E-01
- **Supplementary material:** not needed

### F-03
- **Text (verbatim):** "NbTiN SNSPDs have reached timing jitter below 10 ps and saturated internal detection efficiency."
- **Location:** p. 2
- **Type:** citation
- **Tier:** 1, imported statement
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [25], [36]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Waveguide-integrated superconducting…" (background) | A-01, F-01 |
| Abstract 2: "Here, we report…" | A-01, A-02 |
| Abstract 3: "At 3.6 K the photon count rate…" | C-02, C-03 |
| Abstract 4: "The low inductance…" | D-09, D-10, D-01 |
| Abstract 5: "The system detection efficiency…" | C-04, C-05 |
| Abstract 6: "The system timing jitter…" | E-01, E-02, E-03, E-07 |
| Abstract 7: "The short reset time…" | F-01 |
| Summary p. 5: "In summary, we have used…" | A-02, B-02 |
| Summary: "The photon count rate reaches…" / "The 20 µm long nanowire…" | C-02, C-03, D-10 |
| Summary: "The system timing jitter…" / "We expect similar timing…" | E-01, E-02, F-02 |
| Summary: "Resolving the intrinsic…" / "A lower operating temperature…" (future work, not judged) | — |
| Summary: "The device is a building block…" | F-01, C-06 |

## Reading list

[7], [23], [32], [37], [43], [44], and [33] (on-chip calibration practice and sheet resistance).
