# Claims registry

## Group A: Line concept, inductance and heat load

### A-01
- **Text (verbatim):** "We tune and control the qubit over its full frequency range"
- **Location:** Abstract; Sec. IV, Fig. 4
- **Type:** observation
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a,b
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-7

### A-02
- **Text (verbatim):** "with a mutual inductance more than ten times larger than in conventional setups"
- **Location:** Abstract; Sec. II, IV
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Flux period, Fig. 4a; simulated 65 pH
- **References cited for it:** [47], [48], [49]
- **Supplementary material:** not needed
- **Checklist items:** P-2

### A-03
- **Text (verbatim):** "The flux period gives M = 62.6 pH, in agreement with the simulated value, so that one flux quantum requires 33 µA on chip"
- **Location:** Sec. IV; App. E
- **Type:** quantity
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a; App. E current referral
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-6

### A-04
- **Text (verbatim):** "Relative to it, the XYZ line reduces the power dissipated in biasing the SQUID with Φ0 by nearly three orders of magnitude"
- **Location:** Sec. II, Fig. 2a
- **Type:** model
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a, P = I^2 x 50 ohm
- **References cited for it:** [44]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-05
- **Text (verbatim):** "reducing the bias current and heat load"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Sec. II, Fig. 2a; no heat measurement
- **Depends on:** A-03, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-8

### A-06
- **Text (verbatim):** "This is what allows the line to carry 20 dB more attenuation without significant heating, see App. E."
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** cites App. E
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group B: On-chip filter and drive

### B-01
- **Text (verbatim):** "a spiral inductor fed directly by a 50 Ω line would limit T1 to a simulated value of around 1 µs"
- **Location:** Sec. II
- **Type:** model
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** simulation
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-02
- **Text (verbatim):** "raises the simulated T1 limit of the qubit coupled to the line above 140 µs across the tuning range"
- **Location:** Sec. III; App. F
- **Type:** model
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** circuit simulation; App. F
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-9

### B-03
- **Text (verbatim):** "At 4 K, corrected for cable loss, the filters show an insertion loss below 1.6 dB up to 1 GHz and a stop-band transmission of −29.2 dB, varying by at most 1.5 dB between 4 GHz and 6 GHz"
- **Location:** Sec. III, Fig. 2b
- **Type:** quantity
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b (one of three filters)
- **Supplementary material:** not needed
- **Checklist items:** P-7

### B-04
- **Text (verbatim):** "we therefore tune this mode’s frequency above all qubit and readout-resonator frequencies"
- **Location:** Sec. III
- **Type:** method
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b; Table I
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-05
- **Text (verbatim):** "Between 4.31 GHz and 5.71 GHz the amplitude falls by 14 %, the same change as for the simulated coupling of the line to the qubit."
- **Location:** Sec. IV, Fig. 4b
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Supplementary material:** not needed
- **Checklist items:** P-6

### B-06
- **Text (verbatim):** "The line shows no resonances in the drive band, and the qubit can be driven with a similar drive power at all achievable qubit frequencies."
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b, ten frequencies
- **Depends on:** B-05
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group C: Thermal noise and coherence

### C-01
- **Text (verbatim):** "attenuate the shared line through the cryostat by 41 dB at DC and 66 dB at a typical qubit frequency of 5 GHz, as for a standard drive line"
- **Location:** Sec. I
- **Type:** comparison
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a,d; App. D
- **References cited for it:** [8]
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-02
- **Text (verbatim):** "We measure a residual excited-state population of 3.86(19) % at 4.30 GHz, an effective temperature of 64 mK, comparable to that of qubits with similar frequencies in devices with two control lines per qubit"
- **Location:** Sec. IV
- **Type:** comparison
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** value in text; method not described
- **References cited for it:** [34], [36], [57]
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-03
- **Text (verbatim):** "we estimate that the line accounts for at most a fifth of this population"
- **Location:** Sec. IV; App. D
- **Type:** model
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** App. D estimate from simulated T1 limits
- **References cited for it:** [84]
- **Depends on:** B-02, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-04
- **Text (verbatim):** "We obtain median values of T1 = 47.4 µs, T2∗ = 53.0 µs and T2e = 78.1 µs for the former and T1 = 33.5 µs, T2∗ = 36.1 µs and T2e = 50.9 µs for the latter."
- **Location:** Sec. IV; App. F, Fig. 8b,c
- **Type:** quantity
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8b,c; 57 and 119 repetitions
- **Supplementary material:** not needed
- **Checklist items:** P-7

### C-05
- **Text (verbatim):** "Across the tuning range, T1 lies between 24 µs and 36 µs, with a mean quality factor of Q = ωT1 = 1.0(1) × 10⁶"
- **Location:** App. F, Fig. 8a
- **Type:** quantity
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8a, 18 bias points
- **Depends on:** C-04
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-06
- **Text (verbatim):** "coherence and flux noise comparable to conventionally wired qubits"
- **Location:** Abstract; Sec. IV; Sec. V
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** medians of one qubit compared with [45] and literature ranges
- **References cited for it:** [45]
- **Depends on:** C-04, C-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10

### C-07
- **Text (verbatim):** "so decay into the strongly coupled line is not the dominant loss"
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** T1 comparison with [45]; simulated limit
- **References cited for it:** [45]
- **Depends on:** B-02, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group D: Gates and flux pulses

### D-01
- **Text (verbatim):** "achieve single-qubit gate errors of 6 × 10⁻⁴"
- **Location:** Abstract; Sec. IV, Fig. 5a
- **Type:** quantity
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5a RB
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-02
- **Text (verbatim):** "The error lies between the 5.0 × 10⁻⁴ and 7.4 × 10⁻⁴ of the 3D-integrated device of Ref. 45"
- **Location:** Sec. IV
- **Type:** comparison
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** values from [45]
- **References cited for it:** [45]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-11

### D-03
- **Text (verbatim):** "decoherence alone accounts for 4.4 × 10⁻⁴, or 73 %, of the error per gate"
- **Location:** App. E
- **Type:** model
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** T1 = 46.3 us, T2e = 60.8 us
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-04
- **Text (verbatim):** "This is comparable to the 0.1 % reported for a conventional flux line [60], so the XYZ line is compatible with these flux pulses."
- **Location:** Sec. IV; App. E
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** cryoscope of one 100 ns pulse
- **References cited for it:** [60]
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Group E: Flux noise

### E-01
- **Text (verbatim):** "The slopes give the amplitude √AΦ of the flux noise spectral density AΦ/|f| at 1 Hz: 6.9(2) µΦ0/√Hz from Ramsey and 6.4(2) µΦ0/√Hz from Hahn echo measurements"
- **Location:** Sec. IV; App. G, Fig. 5b
- **Type:** quantity
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b linear fits
- **References cited for it:** [72]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### E-02
- **Text (verbatim):** "It gives 9.2(5) µΦ0/√Hz from Ramsey measurements and 7.5(3) µΦ0/√Hz from Hahn echo measurements"
- **Location:** Sec. IV; App. G
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** same analysis of the [45] device
- **References cited for it:** [45]
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-3

### E-03
- **Text (verbatim):** "so the strong coupling of the XYZ line adds no measurable flux noise"
- **Location:** Sec. IV; App. G
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** comparison of two devices
- **References cited for it:** [45]
- **Depends on:** E-01, E-02
- **Supplementary material:** not needed
- **Checklist items:** P-3

### E-04
- **Text (verbatim):** "The Johnson noise of the attenuators of the line, a white flux noise of 0.013 µΦ0/√Hz at the SQUID, would alone limit the dephasing time to 28 µs at our largest flux sensitivity, where we measure 6.2 µs"
- **Location:** Sec. IV; App. G
- **Type:** model
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** App. D temperature, App. G formula
- **References cited for it:** [8]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group F: Crosstalk

### F-01
- **Text (verbatim):** "DC flux crosstalk below 3 × 10⁻⁴"
- **Location:** Abstract; Sec. IV; App. H, Fig. 9a,b
- **Type:** quantity
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 9a,b
- **Supplementary material:** not needed
- **Checklist items:** P-7

### F-02
- **Text (verbatim):** "well below the 2 × 10⁻³ to 7 × 10⁻² typical of devices with conventional flux lines"
- **Location:** Sec. IV
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** literature range
- **References cited for it:** [47], [78], [79], [80]
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

### F-03
- **Text (verbatim):** "while suppressing flux crosstalk and thermal noise from room temperature at the qubit frequency"
- **Location:** Abstract; Sec. V "lower flux crosstalk"
- **Type:** interpretation
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** DC values on one pair; no control
- **References cited for it:** [49]
- **Depends on:** F-01, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5

### F-04
- **Text (verbatim):** "Pulsed flux crosstalk, measured with net-zero flux pulses, is below 9.6 × 10⁻⁶ with 95 % confidence"
- **Location:** Sec. IV; App. H, Fig. 9c,d
- **Type:** quantity
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 9c,d
- **References cited for it:** [58]
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-12

### F-05
- **Text (verbatim):** "The bound lies more than an order of magnitude below the medians, 3.2 × 10⁻⁴ and 4.6 × 10⁻⁴, of the crosstalk matrices reported for 60 ns net-zero flux pulses"
- **Location:** App. H2
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** literature medians
- **References cited for it:** [36], [80]
- **Depends on:** F-04
- **Supplementary material:** not needed
- **Checklist items:** P-12

### F-06
- **Text (verbatim):** "We obtain −44.8(9) dB for QB2 driven through the line of QB3 and −46.5(9) dB for the reverse, see App. H, below the −37(4) dB reported for the processor of Ref. 49"
- **Location:** Sec. IV; App. H3
- **Type:** comparison
- **Tier:** 2, new result in an established framework
- **Headline:** no
- **Evidence offered in the paper:** Rabi-rate ratios
- **References cited for it:** [49]
- **Supplementary material:** not needed
- **Checklist items:** P-12

### F-07
- **Text (verbatim):** "This indicates that positioning the filter elements on the carrier chip minimizes the capacitance to the qubits on the other chip sufficiently."
- **Location:** Sec. IV
- **Type:** interpretation
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** crosstalk values
- **Depends on:** F-06
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group G: Significance

### G-01
- **Text (verbatim):** "The approach reduces the number of control lines per flux-tunable qubit from two to one"
- **Location:** Abstract; Sec. V
- **Type:** significance
- **Tier:** 2, new result in an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7b; Sec. IV
- **Depends on:** A-01, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### G-02
- **Text (verbatim):** "suppressing flux crosstalk and thermal noise from room temperature at the qubit frequency"
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 1, standard method or value
- **Headline:** yes
- **Evidence offered in the paper:** 66 dB; App. D
- **References cited for it:** [8]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-2

### G-03
- **Text (verbatim):** "The line needs no new room-temperature electronics, cryostat wiring or fabrication steps"
- **Location:** Sec. V
- **Type:** method
- **Tier:** 1, standard method or value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7b, App. C, D
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1-4: background on scaling, line budget, drive and flux lines | A-05 (context only) |
| Abstract 5: "We combine both in one line..." | A-01, A-02, A-05 |
| Abstract 6: "To protect the qubit from decay..." | B-02, B-03, C-07 |
| Abstract 7: "We tune and control the qubit..." | A-01, D-01, C-06, E-02, F-01 |
| Abstract 8: "The approach reduces the number..." | G-01, F-03, G-02, G-03 |
| Conclusion 1: "We have demonstrated full control..." | A-01, C-01, G-01 |
| Conclusion 2-3: "Two elements make this possible..." | A-02, A-04, A-05, A-06 |
| Conclusion 4: "The on-chip filter terminated..." | B-02, B-03 |
| Conclusion 5: "This stop-band transmission is flat..." | B-05, B-06 |
| Conclusion 6: "Controlled only through this line..." | D-01, D-02, C-06, E-02, F-03 |
| Conclusion 7: "The line needs no new..." | G-03, G-01 |
| Conclusion 8-9: "Natural extensions include..." | outlook, no claim |

## Reading list for Phase 4

[45], [49], [8], [36], [80], [60], [39], [26], [78], [79], [48].
