# Claims registry

## Group A: Hyperfine addressability

### A-01
- **Text (verbatim):** "When performing electron spin resonance (ESR) driving, the resonant frequency of the electron spin is conditioned on the nuclear spin state"
- **Location:** p.2–3, Eq. (1)
- **Type:** model
- **Tier:** 1, textbook spin Hamiltonian
- **Headline:** no
- **Evidence offered in the paper:** Hamiltonian, Eq. (1)
- **References cited for it:** [13]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-02
- **Text (verbatim):** "The HF value of a 1-phosphorus (1P) in bulk is well-established at 117.5 MHz, [19] and the measured values range from 96.9 MHz to 116.6 MHz for ion-implanted 1P donors"
- **Location:** p.3
- **Type:** citation
- **Tier:** 1, literature values
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [19], [9], [20]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "∆fd ≥ 10 MHz is necessary to achieve a crosstalk error rate below 1%"
- **Location:** p.3–4, Eq. (2)
- **Type:** model
- **Tier:** 1, one-line formula
- **Headline:** no
- **Evidence offered in the paper:** Eq. (2)
- **References cited for it:** [21]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-04
- **Text (verbatim):** "Based on the range of A3P derived from the tight-binding method, [17] we adopt a HF coupling difference of ∆A = 300 MHz"
- **Location:** p.4
- **Type:** citation
- **Tier:** 1, input value
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [17]
- **Supplementary material:** not needed

### A-05
- **Text (verbatim):** "The estimated maximum of 30 qubits represents an upper bound for addressability solely provided via the randomness of HF."
- **Location:** p.4, Eq. (3)
- **Type:** model
- **Tier:** 2, sets the baseline the micromagnet is compared with
- **Headline:** no
- **Evidence offered in the paper:** Eq. (3)
- **Depends on:** A-03, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-14

### A-06
- **Text (verbatim):** "the probability of forming a 3P cluster can be tuned to above 70% by optimizing the STM lithographic window, while clusters with fewer than two or more than three phosphorus atoms occur extremely rarely"
- **Location:** p.4
- **Type:** citation
- **Tier:** 1, cited simulation result
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [22]
- **Supplementary material:** not needed

### A-07
- **Text (verbatim):** "this number is readily achievable in practice for two reasons. Firstly, Eq. (2) is derived for rectangular pulses; employing a Gaussian pulse allows crosstalk to be suppressed … Secondly, the HF Stark coefficient can be varied from 1.0 MHz/(MV m−1) to 11.2 MHz/(MV m−1)"
- **Location:** p.4
- **Type:** interpretation
- **Tier:** 2, feasibility of the baseline
- **Headline:** no
- **Evidence offered in the paper:** argument
- **References cited for it:** [21], [9]
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group B: Architecture and design targets

### B-01
- **Text (verbatim):** "the micromagnets (especially their corners) can be largely ensured to have no spatial overlap with these structures, thereby preventing the induction of surface irregularities in the micromagnets"
- **Location:** p.5
- **Type:** method
- **Tier:** 1, layout argument
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1, layer thicknesses in text
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "the data qubits are nuclear spin qubits, while the electron spins are used only as ancilla qubits. Consequently, the impact of electron spin dephasing on the nuclear spin data qubits is indirect and mitigated."
- **Location:** p.5
- **Type:** interpretation
- **Tier:** 2, bears on usability of a large gradient
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-03
- **Text (verbatim):** "we can mitigate the negative impact of introducing magnetic field gradients on spin qubits by combining with dynamical decoupling techniques"
- **Location:** p.6
- **Type:** citation
- **Tier:** 1, standard technique
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [27], [28]
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "We may use AΣ = 654 MHz as the median for estimation, which corresponds to a magnetic field shift of ∆B0 = AΣ /γe ≈ 23.4 mT."
- **Location:** p.6
- **Type:** quantity
- **Tier:** 1, design input
- **Headline:** no
- **Evidence offered in the paper:** range from [29]
- **References cited for it:** [29]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### B-05
- **Text (verbatim):** "a magnetic field gradient of approximately 0.45 mT/nm is required to achieve a 654 MHz Larmor frequency shift between adjacent units"
- **Location:** p.6
- **Type:** model
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** 13 nm spacing, 4 columns
- **References cited for it:** [7], [11]
- **Depends on:** B-04
- **Supplementary material:** not needed

### B-06
- **Text (verbatim):** "this magnetic field gradient can shift the Larmor frequency between different columns within the same cluster group by approximately 163.5 MHz"
- **Location:** p.6
- **Type:** model
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** arithmetic
- **Depends on:** B-05
- **Supplementary material:** not needed

### B-07
- **Text (verbatim):** "To overcome this problem, we propose introducing on-chip micromagnets that generate a magnetic field gradient … shifting the resonant frequency of each electron or nucleus confined to the cluster according to its position."
- **Location:** p.5
- **Type:** interpretation
- **Tier:** 2, central mechanism of the proposal
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Group C: Simulation and optimization

### C-01
- **Text (verbatim):** "significant magnetic field gradients are predominantly generated at the corners of the micromagnets"
- **Location:** p.7, Fig. 2c
- **Type:** model
- **Tier:** 1, magnetostatics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2
- **Supplementary material:** not needed
- **Checklist items:** P-10

### C-02
- **Text (verbatim):** "the gradient of By along the y-direction is negligible in our proposed architecture (see Supplementary information for details)"
- **Location:** p.7
- **Type:** model
- **Tier:** 1, magnetostatics
- **Headline:** no
- **Evidence offered in the paper:** supplementary information (not supplied)
- **Supplementary material:** fully needed, not available (recomputed instead)
- **Checklist items:** P-10

### C-03
- **Text (verbatim):** "the effective magnetic field gradient range increases monotonically with L, W , and T , albeit with diminishing growth rates"
- **Location:** p.7
- **Type:** model
- **Tier:** 1, parameter sweep
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a–c
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### C-04
- **Text (verbatim):** "The dependence of this lateral range on the micromagnet length (L), width (W ), thickness (T ), and gap (G) is examined for panels (a), (b), (c), and (d), respectively."
- **Location:** Fig. 3 caption (the plotted ranges)
- **Type:** quantity
- **Tier:** 2, the optimization data
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### C-05
- **Text (verbatim):** "the dependence on G is non-monotonic: the range first increases and then decreases, reaching a maximum at G = 0.2 µm"
- **Location:** p.7
- **Type:** model
- **Tier:** 1, parameter sweep
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d
- **References cited for it:** [31]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10

### C-06
- **Text (verbatim):** "These parameters yield an effective gradient range of approximately 222 nm along the x-axis"
- **Location:** p.7–8
- **Type:** quantity
- **Tier:** 2, main design result
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2c, 3
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10, P-11

### C-07
- **Text (verbatim):** "simulations demonstrate that a lateral range of 231 nm is attained on the qubit plane, within which the magnetic field gradient reaches a minimum of 0.45 mT/nm"
- **Location:** p.10, Conclusion
- **Type:** quantity
- **Tier:** 1, restates the body
- **Headline:** no (a restatement; the body value in C-06 carries the headline)
- **Evidence offered in the paper:** body
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-8

### C-08
- **Text (verbatim):** "the number of addressable spin qubits can be further enhanced by increasing the thickness of the micromagnets"
- **Location:** p.8
- **Type:** model
- **Tier:** 1, parameter trend
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Depends on:** C-03
- **Supplementary material:** not needed

### C-09
- **Text (verbatim):** "Through micromagnetic simulations to optimize micromagnet geometry"
- **Location:** abstract; p.6
- **Type:** method
- **Tier:** 2, determines what the simulations can show
- **Headline:** no
- **Evidence offered in the paper:** Magpylib description, p.6
- **References cited for it:** [30], [31]
- **Supplementary material:** not needed
- **Checklist items:** P-11

## Group D: Fabrication and measurement

### D-01
- **Text (verbatim):** "a cobalt micromagnet with measured dimensions: L = 1.216(1) µm, W = 0.811(13) µm, G = 0.280(7) µm, and a deposited thickness of 100 nm"
- **Location:** Fig. 4 caption
- **Type:** observation
- **Tier:** 1, routine SEM
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### D-02
- **Text (verbatim):** "held at 8000 mT for 5 minutes at room temperature to ensure that the Co micromagnet magnetization is fully saturated"
- **Location:** p.8
- **Type:** method
- **Tier:** 1, field far above shape anisotropy
- **Headline:** no
- **Evidence offered in the paper:** procedure
- **References cited for it:** [36], [37]
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "NV centers were located approximately 350 nm above the Co micromagnet to avoid fluorescence quenching induced by large stray fields"
- **Location:** p.8
- **Type:** method
- **Tier:** 1, measurement setting
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [38]
- **Supplementary material:** partly needed, not available
- **Checklist items:** P-3, P-13

### D-04
- **Text (verbatim):** "We obtained all three magnetic field components (Bx , By , and Bz ) using the method reported in Ref. [40]"
- **Location:** p.9
- **Type:** method
- **Tier:** 1, standard reconstruction
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b–d
- **References cited for it:** [40]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6

### D-05
- **Text (verbatim):** "these results using bilinear interpolation are in general agreement with micromagnetic simulations, as shown in Fig. 4(b)"
- **Location:** p.9; also conclusion "Measurements of the micromagnets are in general agreement with simulation results"
- **Type:** comparison
- **Tier:** 2, the only experimental test
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b–d
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4, P-7, P-8, P-10

### D-06
- **Text (verbatim):** "we can indirectly infer that the magnetic field distribution at the qubit location is also generally consistent with the simulation results"
- **Location:** p.9
- **Type:** interpretation
- **Tier:** 2, carries measurement to qubit plane
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4 and magnetostatics
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-7

### D-07
- **Text (verbatim):** "the experimental results exhibit a non-ideal local distribution and a smaller strength of the stray magnetic field, which may be attributed to the following factors"
- **Location:** p.9
- **Type:** interpretation
- **Tier:** 2, explains the discrepancy
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [30], [41]
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-11

### D-08
- **Text (verbatim):** "These inhomogeneity-inducing factors affect the addressability to a certain extent, since the strength of the magnetic field gradient at certain positions may fail to meet the design specifications."
- **Location:** p.9
- **Type:** interpretation
- **Tier:** 2, states the consequence for the design
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Group E: Scalability and significance

### E-01
- **Text (verbatim):** "the micromagnets enable a broader addressable frequency range compared to the addressing scheme based solely on variations in hyperfine (HF) interactions"
- **Location:** abstract
- **Type:** comparison
- **Tier:** 2, central design claim
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 2, Fig. 2
- **Depends on:** B-07
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-14

### E-02
- **Text (verbatim):** "facilitating the integration of over 120 atomic spin qubits"
- **Location:** abstract; p.8 "independent addressability of over 120 phosphorus atoms"; conclusion "addressability of over 120 qubits"
- **Type:** interpretation
- **Tier:** 2, main scaling claim
- **Headline:** yes
- **Evidence offered in the paper:** 222 nm range ÷ 52 nm unit
- **Depends on:** C-06, A-05
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-12, P-14

### E-03
- **Text (verbatim):** "enabling frequency multiplexing with a single microwave antenna, which greatly reduces the overhead of fan-out addressing lines"
- **Location:** abstract; p.8
- **Type:** interpretation
- **Tier:** 2, main architectural claim
- **Headline:** yes
- **Evidence offered in the paper:** asserted
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-14

### E-04
- **Text (verbatim):** "This design is further validated via magnetic measurements, which generally align with our micromagnetic simulations."
- **Location:** abstract; p.10
- **Type:** significance
- **Tier:** 2, validation claim
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-05
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-05
- **Text (verbatim):** "These results establish a critical foundation for the development of scalable silicon quantum computing with atomic qubits."
- **Location:** abstract; p.10
- **Type:** significance
- **Tier:** 2, significance statement
- **Headline:** no
- **Evidence offered in the paper:** whole paper
- **Supplementary material:** not needed

### E-06
- **Text (verbatim):** "it would be feasible to realize a scalable, fault-tolerant quantum computer integrating millions of qubits"
- **Location:** p.8
- **Type:** significance
- **Tier:** 3, far beyond any demonstration
- **Headline:** no
- **Evidence offered in the paper:** citations to coupling and shuttling work
- **References cited for it:** [33], [34], [35]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Phosphorus donors in silicon are one…" | A-02 (background) |
| Abstract 2: "However, a key bottleneck…" | A-05 |
| Abstract 3: "Here, we present a scalable…" | B-07, B-01 |
| Abstract 4: "By generating magnetic field…" | E-01 |
| Abstract 5: "Through micromagnetic simulations…" | C-09, C-06, E-02, E-03 |
| Abstract 6: "This design is further validated…" | E-04 |
| Abstract 7: "These results establish…" | E-05 |
| Conclusion: "simulations demonstrate that a lateral range of 231 nm…" | C-07 |
| Conclusion: "By leveraging the variations in HF… Stark effect…" | A-07, E-02, E-03 |
| Conclusion: "Measurements of the micromagnets…" | D-05, E-04 |
| Conclusion: "This work establishes a critical foundation…" / "Broader integration…" | E-05, E-06 |

## Reading list

[31], [29], [17], [22], [11], [21], [9], [27]; [13] and [40] as time allows.
