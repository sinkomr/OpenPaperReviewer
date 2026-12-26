# Claims registry

## Group A: Device: voltage standard and filter

### A-01
- **Text (verbatim):** "With a plasma frequency of approximately 1.5 GHz, this junction facilitates quantized voltage spikes across the 4 µV to 50 µV range required for biasing the ICTA."
- **Location:** p. 2; S2 A
- **Type:** quantity
- **Tier:** 1, design value
- **Headline:** no
- **Evidence offered in the paper:** Ic ≈ 3 µA, C ≈ 40 pF, formula in S2 A
- **Supplementary material:** partly needed; available
- **Checklist items:** P-11

### A-02
- **Text (verbatim):** "we find the first spike (n = 1) remains robust for RF powers between −65 dBm and −40 dBm, yielding a maximal critical current of 1.5 µA."
- **Location:** p. 2
- **Type:** observation
- **Tier:** 1, routine dc characterisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. S1(b)
- **Supplementary material:** partly needed; available
- **Checklist items:** P-12

### A-03
- **Text (verbatim):** "The filter exhibits approximately 50 dB stop-band rejection, except for a sharp parasitic resonance near 10 GHz"
- **Location:** p. 2
- **Type:** quantity
- **Tier:** 1, device characterisation
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2(e)
- **Supplementary material:** partly needed; available
- **Checklist items:** P-12

### A-04
- **Text (verbatim):** "Experimentally, the filter provides an average isolation of ∼ 50 dB, reaching ∼ 65 dB at 12 GHz"
- **Location:** S2 B; Fig. S2 caption
- **Type:** quantity
- **Tier:** 1, single measured value
- **Headline:** no
- **Evidence offered in the paper:** Fig. S2(e)
- **Supplementary material:** partly needed; available
- **Checklist items:** P-10, P-12

### A-05
- **Text (verbatim):** "increasing the RF drive power broadens this range, enhancing the device’s resilience to voltage bias fluctuations"
- **Location:** p. 2
- **Type:** observation
- **Tier:** 1, known Shapiro-step behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4; Fig. S1(b)
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group B: Gain and noise, voltage standard off and on

### B-01
- **Text (verbatim):** "Under these conditions, the amplifier yields a maximum gain of 13 dB across a bandwidth of approximately 80 MHz (red curve in Fig. 2(c)) and an input-referred noise of ∼ 1.5 photons (purple curve)."
- **Location:** p. 3; Fig. 2(c)
- **Type:** quantity
- **Tier:** 1, routine measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c)
- **Supplementary material:** partly needed; available
- **Checklist items:** P-3, P-6

### B-02
- **Text (verbatim):** "Across the first Shapiro step–spanning approximately 11.95 GHz to 12.05 GHz–the signal frequency corresponding to the gain maximum becomes independent of the applied voltage fdc, indicating that the JVS rigidly locks the Josephson frequency to fJVS."
- **Location:** p. 3; Fig. 2(b)
- **Type:** interpretation
- **Tier:** 2, central operating principle
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(b)
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-03
- **Text (verbatim):** "no particular feature signalling phase-dependent amplification is observed at exact degeneracy fS = fdc/2. This is expected when the phase ϕdc is sufficiently noisy to drift by more than 2π during the measurement time"
- **Location:** p. 2–3; S4 A
- **Type:** interpretation
- **Tier:** 1, textbook phase averaging
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(a,c); S4 A
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6

### B-04
- **Text (verbatim):** "The resulting low-phase-noise architecture yields a 14-dB enhancement in averaged gain"
- **Location:** Abstract; p. 3; Fig. 2(c,d)
- **Type:** comparison
- **Tier:** 2, new result within the ICTA framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c,d)
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6

### B-05
- **Text (verbatim):** "the stabilized gain (averaged over 10 traces with different squeezing angles) increases significantly to 27 dB (orange curve), while the bandwidth contracts to below 5 MHz."
- **Location:** p. 3; Fig. 2(d)
- **Type:** quantity
- **Tier:** 1, value read from a trace
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(d)
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-12

### B-06
- **Text (verbatim):** "and better quantum-limited noise performance."
- **Location:** Abstract; p. 3; Fig. 2(c,d)
- **Type:** comparison
- **Tier:** 2, new result within the ICTA framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c,d)
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4

### B-07
- **Text (verbatim):** "decreasing it from ∼ 1.5 photons shown in Fig. 2(c)) to an average of ∼ 1 photon."
- **Location:** p. 3
- **Type:** quantity
- **Tier:** 1, read from a trace
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(c,d)
- **Supplementary material:** not needed
- **Checklist items:** P-10

### B-08
- **Text (verbatim):** "we further show a non-averaged noise trace (purple curve in Fig. 2(d)) that approaches 0.5 photons at the degeneracy point, coinciding with the constructive-gain condition"
- **Location:** p. 3; Fig. 2 caption
- **Type:** interpretation
- **Tier:** 2, reaching a quantum limit would need quadrature-resolved evidence
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2(d)
- **Depends on:** B-06
- **Supplementary material:** partly needed; available
- **Checklist items:** P-9, P-18

## Group C: Phase sensitivity and transfer of the phase reference

### C-01
- **Text (verbatim):** "the degenerate response (orange curves) spans ±17 dB and closely matches the expected profile of a perfect degenerate parametric amplifier"
- **Location:** p. 4; Fig. 3(b,c)
- **Type:** comparison
- **Tier:** 2, first phase-resolved response of this device type
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b,c); Eqs. S16–S17
- **Depends on:** B-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-12

### C-02
- **Text (verbatim):** "while the non-degenerate gain remains constant at ∼ 7 dB for all input phases"
- **Location:** p. 4; Fig. 3 caption
- **Type:** quantity
- **Tier:** 1, value read from a trace
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(b)
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-03
- **Text (verbatim):** "Critically, the phase reference enables the first observation of phase-sensitive gain and sqeezing in a dc-biased amplifier."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 3, priority claim
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 5
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-04
- **Text (verbatim):** "demonstrate that this reference is coherently transferred to an inelastic Cooper-pair tunneling amplifier (ICTA) via the superconducting order parameter."
- **Location:** Abstract; conclusion
- **Type:** interpretation
- **Tier:** 2, expected from circuit theory, new as a demonstration
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4, 5(c–e), S5
- **Depends on:** B-02
- **Supplementary material:** partly needed; available
- **Checklist items:** P-6, P-7

### C-05
- **Text (verbatim):** "with the squeezing angle being precisely tunable via the bias-induced dc current."
- **Location:** Conclusion
- **Type:** observation
- **Tier:** 2, useful control knob
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3(a), 5(c–e)
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

### C-06
- **Text (verbatim):** "Using the designed series inductance L = 10 nH of the low-pass filter, we obtain a slope of ∆fdc = 500 MHz per full phase turn, closely matching the experimental data."
- **Location:** p. 4
- **Type:** comparison
- **Tier:** 2, the stated mechanism of the angle control
- **Headline:** no
- **Evidence offered in the paper:** equation on p. 4; Fig. 3
- **Depends on:** C-05
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-17

### C-07
- **Text (verbatim):** "The observed frequency periodicity ∆fdc = 0.5 GHz is consistent with a current-induced inductive phase drop of 2π across the series inductance of the JVS."
- **Location:** Fig. 4 caption
- **Type:** interpretation
- **Tier:** 2, mechanism of the modulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(b,d)
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-17

### C-08
- **Text (verbatim):** "This interpretation is corroborated by semi-classical numerical simulations which reproduce the observed gain modulations"
- **Location:** p. 4; S4 B
- **Type:** model
- **Tier:** 2, supports the mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **Supplementary material:** partly needed; available
- **Checklist items:** P-7, P-12

### C-09
- **Text (verbatim):** "At lower JVS RF power, and therefore lower leaked RF power, we thus conclude that the phase reference is dominantly transferred by the superconducting order parameter."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, separates the two channels
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 5, S5
- **Depends on:** C-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-7

## Group D: Phase-space measurements and squeezing

### D-01
- **Text (verbatim):** "corresponding to a phase-sensitive gain of 17 dB"
- **Location:** p. 5; Fig. 5(b)
- **Type:** quantity
- **Tier:** 1, derived from histograms
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a,b)
- **Supplementary material:** partly needed; available
- **Checklist items:** P-11

### D-02
- **Text (verbatim):** "we observe enhanced gain and noise performance and, most importantly, phase-sensitive operation of the ICTA with generation of vacuum-noise squeezing."
- **Location:** p. 2; p. 5; Abstract
- **Type:** observation
- **Tier:** 3, priority claim resting on a small difference
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5(f,g)
- **Depends on:** C-01
- **Supplementary material:** partly needed; available
- **Checklist items:** P-13, P-15, P-19

### D-03
- **Text (verbatim):** "This corresponds to a small but significant variance reduction of (2.8 ± 0.6) % in the squeezed quadrature"
- **Location:** p. 5
- **Type:** quantity
- **Tier:** 3, significance of the squeezing rests on it
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(f); 25,600 points
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-19

### D-04
- **Text (verbatim):** "Even for perfect sqeezing we would expect a reduction of 0.5 N ≈ 3.33 % with N ≈ 15 the noise photon number of the HEMT amplifier"
- **Location:** p. 5
- **Type:** model
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** S3 B calibration
- **Supplementary material:** partly needed; available
- **Checklist items:** P-4

### D-05
- **Text (verbatim):** "we observe a transition toward phase-preserving behavior and a reduction in squeezing, which we attribute to increased phase noise as the JVS voltage-locking weakens."
- **Location:** p. 5; Fig. 5(e)
- **Type:** interpretation
- **Tier:** 2, mechanism without a noise measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(e)
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group E: Context and outlook

### E-01
- **Text (verbatim):** "robust injection locking requires Josephson junctions with high Josephson energies and has so far prevented experimental implementation of multi-photon parametric interactions in JP [18, 22, 24, 25]."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [18], [22], [24], [25]
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "JP devices so far have not been used for applications requiring phase-coherent operation, such as phase-sensitive amplification and cat-code stabilization [13, 17, 18, 21]."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [13], [17], [18], [21]
- **Supplementary material:** not needed

### E-03
- **Text (verbatim):** "it remains remarkably stable across several millimeters of on-chip circuitry"
- **Location:** Conclusion
- **Type:** interpretation
- **Tier:** 2, stability is a property needing time data
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 5
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-3

### E-04
- **Text (verbatim):** "By reconciling clean, Kerr-free nonlinearities with phase-coherent drive, our architecture establishes a robust platform for high-purity parametric processes in superconducting circuits."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, outlook beyond the data
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3, 5, S6
- **Depends on:** C-04
- **Supplementary material:** partly needed; available
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Parametric interactions are foundational…" | background, E-04 |
| Abstract 2: "Josephson Photonics (JP) avoids…" | E-01, E-02 |
| Abstract 3: "Here, we overcome this limitation…" | B-02, C-04 |
| Abstract 4: "The resulting low-phase-noise architecture…" | B-04, B-06 |
| Abstract 5: "Critically, the phase reference enables…" | C-03, D-02 |
| Abstract 6: "By reconciling clean, Kerr-free…" | E-04 |
| Summary 1: "In summary, we have demonstrated…" | C-03, C-04 |
| Summary 2: "Using the inelastic Cooper-pair tunneling amplifier…" | C-04, C-05, E-03 |
| Summary 3: "This architecture thereby brings together…" | E-04 |

## Reading list

[16], [20], [13], [22] (high); [18], [28], [17], [11] (medium).
