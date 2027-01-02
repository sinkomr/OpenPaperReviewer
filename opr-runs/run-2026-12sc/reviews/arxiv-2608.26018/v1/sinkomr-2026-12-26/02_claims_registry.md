# Phase 2: Claims registry

## Group A: architecture and model

### A-01
- **Text (verbatim):** "we introduce and experimentally realize a noise-biased qubit in a standard transmon-readout resonator circuit, one of the most common superconducting architectures, by only adding a single microwave tone."
- **Location:** Abstract, p.1
- **Type:** significance
- **Tier:** 2, new realization within circuit QED
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1-4, Table I
- **Supplementary material:** partly needed, available
- **Checklist items:** P-10, P-12

### A-02
- **Text (verbatim):** "to date, most experimental realizations of noise-biased qubits have relied on specialized circuit elements [32–34]"
- **Location:** p.1
- **Type:** citation
- **Tier:** 1, context statement
- **Headline:** no
- **Evidence offered in the paper:** references
- **References cited for it:** [32], [33], [34]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "This activates a four-wave mixing process that converts two pump photons into one transmon photon at the |e⟩ - |f⟩ frequency ωa −α, and one cavity photon at ωb −2χ"
- **Location:** p.2
- **Type:** model
- **Tier:** 1, standard parametric process
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1b, SI IV.A, Fig. 2b
- **Supplementary material:** partly needed, available

### A-04
- **Text (verbatim):** "In the adiabatic elimination limit ggain ≪ κb , the transmon-cavity dynamics reduce to an engineered gain with rate κgain = 8g2gain /κb [35, 36] and linewidth κb"
- **Location:** p.2
- **Type:** model
- **Tier:** 1, standard adiabatic elimination
- **Headline:** no
- **Evidence offered in the paper:** SI IV.B, Eqs. (S66)-(S71)
- **References cited for it:** [35], [36]
- **Supplementary material:** partly needed, available

### A-05
- **Text (verbatim):** "The large anharmonicity of the transmon ensures that the gain acts selectively on the |e⟩ - |f⟩ transition without coupling the computational states"
- **Location:** p.2
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. (S69)
- **Supplementary material:** partly needed, available

### A-06
- **Text (verbatim):** "The conceptual speed limit of this gate is set by the detuning to the nearest unwanted transition. For the |g⟩ - |f⟩ encoding, this is 2/α = 1.85 ns"
- **Location:** p.4
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed

## Group B: calibration

### B-01
- **Text (verbatim):** "The measurement data (open circles) at each ggain agree well with a master equation simulation (solid line) which takes the predicted ggain and other independently measured system parameters as input, leaving the readout contrast as the only free parameter per trace."
- **Location:** p.2-3, Fig. 2c-e
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2c-e, S8
- **Supplementary material:** partly needed, available
- **Checklist items:** P-11

### B-02
- **Text (verbatim):** "saturation in the readout contrast above the |f⟩-value can be attributed to leakage to higher transmon levels"
- **Location:** p.3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2c, 2e
- **Supplementary material:** partly needed, available
- **Checklist items:** P-25

### B-03
- **Text (verbatim):** "To obtain the interaction strength ggain = λ |δωac ge |/2, we measure the pump-induced shift of the |g⟩ - |e⟩ transition δωac ge as a function of Ap and ωgain"
- **Location:** p.2, SI V.A
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S5
- **Supplementary material:** fully needed, available
- **Checklist items:** P-23

### B-04
- **Text (verbatim):** "the prediction based on the |g⟩ - |e⟩ shift is closer to the Floquet value than the one based on the |e⟩ - |f⟩ shift."
- **Location:** SI V.A, p.29
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** fully needed; no data shown

### B-05
- **Text (verbatim):** "a Lorentzian centered at ωp = ωgain with a full width at half maximum of κb ."
- **Location:** SI V.C, Eq. (S79), p.29
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. (S79)
- **Supplementary material:** fully needed, available
- **Checklist items:** P-24

### B-06
- **Text (verbatim):** "This agreement indicates that the engineered gain arises from the adiabatic elimination of the cavity mode, with the cavity linewidth setting both the frequency selectivity of the gain and the bandwidth over which the relaxation time is enhanced."
- **Location:** SI V.C, p.30, Fig. S7
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S7
- **Depends on:** B-05
- **Supplementary material:** fully needed, available
- **Checklist items:** P-24

## Group C: relaxation

### C-01
- **Text (verbatim):** "engineer a frequency-selective gain channel that counteracts single-photon loss errors between the computational states."
- **Location:** Abstract, p.1
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3c, 3d, S7
- **Depends on:** A-04
- **Supplementary material:** partly needed, available
- **Checklist items:** P-7, P-11

### C-02
- **Text (verbatim):** "Firstly, T1g,f rise as ggain increases in both the measurement (circles and diamonds) and simulation (dashed and solid lines)."
- **Location:** p.3, Fig. 3c
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** partly needed, available

### C-03
- **Text (verbatim):** "Both measurement and simulations also initially follow a simple analytical expression (dotted line)"
- **Location:** p.3, Eq. (3)
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** partly needed, available

### C-04
- **Text (verbatim):** "Secondly, the measured T1g,f reach a maximum and start to decrease for large ggain ."
- **Location:** p.3, Fig. 3c
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** not needed
- **Checklist items:** P-5

### C-05
- **Text (verbatim):** "At ggain /2π = 133 kHz, we measure T1f = (2.22 ± 0.06) ms and T1g = (1.67 ± 0.34) ms (Fig. 3d)."
- **Location:** p.3, Fig. 3d
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d
- **Supplementary material:** not needed
- **Checklist items:** P-21

### C-06
- **Text (verbatim):** "Here, our simulation yields T1g = T1f = 3 ms. This value is mainly limited by thermal excitation from |g⟩ to |e⟩, which the gain process converts into bit flips."
- **Location:** p.3
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** SI V.D.3, Fig. S9
- **Supplementary material:** partly needed, available

### C-07
- **Text (verbatim):** "This indicates that thermal excitations also constrain our experimental relaxation times."
- **Location:** p.3; also p.5 ("We have identified nth,a as a significant limitation") and SI p.32 ("dominant limitation")
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** simulation-data agreement, Figs. 3c, S9a
- **Depends on:** C-06
- **Supplementary material:** fully needed, available
- **Checklist items:** P-9, P-25, P-27

### C-08
- **Text (verbatim):** "We attribute the difference between the experimental and simulated values to noise processes not included in our model, such as additional pump-induced heating or multi-photon transitions [37, 38]."
- **Location:** p.3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [37], [38]
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-09
- **Text (verbatim):** "Note that the latter is expected to affect the computational states differently, which could explain the measured difference between T1f and T1g at large ggain ."
- **Location:** p.3
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** not needed

### C-10
- **Text (verbatim):** "Instead, we find that there is only a small difference in the extracted values, justifying the use of a single-exponential fit for the full range of ggain in Fig. 3c of the main text."
- **Location:** SI III.D, p.22, Table S3
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Table S3
- **Supplementary material:** fully needed, available
- **Checklist items:** P-4, P-16

### C-11
- **Text (verbatim):** "this measurement was not interleaved and the resonance condition has a small detuning in the calibration. This explains the different relaxation times in Fig. S7 compared with those of the main text."
- **Location:** SI V.C, p.30
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** fully needed, available

## Group D: coherence

### D-01
- **Text (verbatim):** "The measured T2gf drops sharply with ggain , while T2Egf decreases more slowly"
- **Location:** p.4, Fig. 3e
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3e
- **Supplementary material:** not needed

### D-02
- **Text (verbatim):** "In principle, the engineered gain should not degrade coherence times since it acts on the |g⟩ - |f⟩ superposition only after single-photon loss has already collapsed the superposition into |e⟩."
- **Location:** p.4
- **Type:** model
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. (S33), SI V.D.4
- **Supplementary material:** partly needed, available

### D-03
- **Text (verbatim):** "Therefore, T2gf will be significantly impacted by low-frequency decoherence processes, such as qubit frequency shifts induced by drifts in gain-pump amplitude."
- **Location:** p.4
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SI V.E, Fig. S10
- **Supplementary material:** partly needed, available

### D-04
- **Text (verbatim):** "This supports our conclusion that low-frequency noise processes acting over multiple days degrade the measured T2gf ."
- **Location:** p.5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S10
- **Depends on:** D-03
- **Supplementary material:** fully needed, available

### D-05
- **Text (verbatim):** "This T2gf therefore likely underestimates the coherence time relevant for QEC applications, where calibration steps can be interleaved to counteract slow frequency drifts."
- **Location:** p.5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S10 (median 22.9 µs)
- **Depends on:** D-04
- **Supplementary material:** partly needed, available

### D-06
- **Text (verbatim):** "almost all individual values, including the median, lie below the κfϕ obtained from the signal averaged across all 84 runs (orange circles)."
- **Location:** SI V.E, p.34
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S10a
- **Supplementary material:** fully needed, available

### D-07
- **Text (verbatim):** "repeating the same analysis procedure for relaxation times, echo coherence times, and gate fidelities yields no significant difference between the median and 84-run averaged result."
- **Location:** SI V.E, p.35
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** fully needed; no data shown

## Group E: control and gates

### E-01
- **Text (verbatim):** "The oscillations are well-described by RO Amp. ∝ cos(π(Agf /Aπ )2 )"
- **Location:** p.4, Fig. 4a
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 4a, S6; Eqs. (S73)-(S78)
- **Supplementary material:** partly needed, available

### E-02
- **Text (verbatim):** "Regardless of the value of the engineered gain, the Rabi oscillation amplitude and period remain the same, showing that the engineered gain does not affect the |g⟩ - |f⟩ transition."
- **Location:** SI V.B, p.29
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6b
- **Supplementary material:** fully needed, available

### E-03
- **Text (verbatim):** "we measure F = 99.58 ± 0.01 % at ggain /2π = 133 kHz"
- **Location:** p.5, Fig. 4c
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Supplementary material:** not needed; protocol not given anywhere
- **Checklist items:** P-26

### E-04
- **Text (verbatim):** "Therefore, the numbers reported here are lower bounds of the coherence-limited fidelities."
- **Location:** p.5
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted (gates not optimized)
- **Depends on:** E-03
- **Supplementary material:** not needed

### E-05
- **Text (verbatim):** "Furthermore, we show that this qubit is compatible with fast, high-fidelity operations."
- **Location:** Abstract, p.1; p.5
- **Type:** observation
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** E-03
- **Supplementary material:** not needed

## Group F: figures of merit and limits

### F-01
- **Text (verbatim):** "We demonstrate an order-of-magnitude enhancement in relaxation time compared to the |g⟩ - |e⟩ encoding"
- **Location:** Abstract, p.1; Table I
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3d, Table I
- **Depends on:** C-05
- **Supplementary material:** partly needed, available

### F-02
- **Text (verbatim):** "conceding only a factor-of-two decrease in the echo-coherence time."
- **Location:** Abstract, p.1; Table I
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3f, Table I
- **Supplementary material:** partly needed, available

### F-03
- **Text (verbatim):** "As a consequence, loss errors are strongly suppressed compared to dephasing errors, generating a qubit with an engineerable noise bias."
- **Location:** p.2
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, Table I
- **Depends on:** F-01, F-02
- **Supplementary material:** not needed

### F-04
- **Text (verbatim):** "Note that these figures of merit are moreover in situ tuneable via ggain . For example, smaller ggain values trade a lower noise bias for higher coherence and gate fidelities."
- **Location:** p.5
- **Type:** observation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Figs. 3c, 3e, 4c
- **Supplementary material:** not needed

### F-05
- **Text (verbatim):** "this is not a fundamental constraint of our scheme, as thermal populations as low as ≈ 0.1% have been reported in literature [47]."
- **Location:** p.6
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** reference
- **References cited for it:** [47]
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "At larger ggain values, our numerical simulations show that the process will off-resonantly drive the |g⟩ - |e⟩ and |f⟩ - |h⟩ transitions leading to a reduction in T1g,f"
- **Location:** p.6
- **Type:** model
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9b
- **Supplementary material:** fully needed, available

## Group G: outlook and ancilla simulations

### G-01
- **Text (verbatim):** "it can be used as a noise-biased ancilla qubit for fault-tolerant error detection, where the engineered gain can suppress ancilla decay errors from propagating into the logical qubit"
- **Location:** p.6
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** SI VI
- **References cited for it:** [50], [51]
- **Supplementary material:** fully needed, available
- **Checklist items:** P-12

### G-02
- **Text (verbatim):** "the |g⟩ - |f⟩ encoding results in a two-fold increase in the interaction strength as compared to the |g⟩ - |e⟩ encoding, reducing the impact of decoherence during error-correction protocols."
- **Location:** p.6
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-12

### G-03
- **Text (verbatim):** "no such no-go theorem exists for multi-level systems like the one we use here. Such a gate could therefore be enabled via an additional transmon level"
- **Location:** p.6
- **Type:** citation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [53]
- **Supplementary material:** not needed

### G-04
- **Text (verbatim):** "Such a scheme is predicted to achieve exponential suppression of bit flips in n, while the phase-flip rate increases only linearly [50]."
- **Location:** p.6
- **Type:** citation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** reference
- **References cited for it:** [50]
- **Supplementary material:** not needed

### G-05
- **Text (verbatim):** "this repetition scheme reduces both B3 and E3 below the values of a single stabilizer measurement with an undriven ancilla transmon, which demonstrates a clear advantage of the gain-stabilized ancilla."
- **Location:** SI VI.B.1, p.39; restated for the cat code p.40 and in SI VI.B.4 p.43
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. S12, S13
- **Supplementary material:** fully needed, available
- **Checklist items:** P-28

### G-06
- **Text (verbatim):** "The common mechanism behind all three improvements is the suppression of ancilla loss errors by the engineered gain, which prevents these errors from propagating to the logical qubit."
- **Location:** SI VI.B.4, p.43
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Figs. S11-S14
- **Depends on:** G-05
- **Supplementary material:** fully needed, available
- **Checklist items:** P-28

### G-07
- **Text (verbatim):** "while the error-detection infidelity E stays above it because of the reduced Ramsey coherence time T2gf of the gain-engineered transmon."
- **Location:** SI VI.B.4, p.43
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. S11b
- **Supplementary material:** fully needed, available

### G-08
- **Text (verbatim):** "Our results open a path towards using this system as a simple building-block for hardware-efficient quantum error detection and correction schemes."
- **Location:** Abstract, p.1
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Table I, Fig. 4, SI VI
- **Depends on:** C-01, F-01, E-05
- **Supplementary material:** partly needed, available

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1-3: "The interaction between a qubit…" (background) | A-02 |
| Abstract 4: "Here, we introduce and experimentally…" | A-01 |
| Abstract 5: "We encode the qubit…" | C-01, A-05 |
| Abstract 6: "We demonstrate an order-of-magnitude…" | F-01, F-02 |
| Abstract 7: "Furthermore, we show…" | E-05 |
| Abstract 8: "Our results open a path…" | G-08 |
| Summary (p.5): "engineered gain can be used to autonomously correct loss errors…" | C-01 |
| Summary: "This process can strongly increase the qubit noise-bias…" | F-03, E-05 |
| Summary: "these figures of merit are moreover in situ tuneable…" | F-04 |
| Outlook (p.5-6): limits and improvements | C-07, F-05, F-06 |
| Outlook (p.6): ancilla and data qubit uses, extensions | G-01, G-02, G-03, G-04 |

## Reading list

[47], [53], [50], [51], [32]-[34], [35], [36], [40], [41], [45], [39], [37].
