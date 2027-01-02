# Claims registry

## Group A: Setup and circuit model

### A-01
- **Text (verbatim):** "The total attenuation is ∼ 54 dB, which effectively filters out hot photons generated at room temperature."
- **Location:** Sec. II, p. 1
- **Type:** method
- **Tier:** 1, standard wiring
- **Headline:** no
- **Evidence offered in the paper:** Fig. 1a
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "To analyze the circuit behavior near its resonance frequency (ω0 ), we make a rough approximation by neglecting the the bias-tee section"
- **Location:** Sec. II, p. 2
- **Type:** method
- **Tier:** 1, routine approximation
- **Headline:** no
- **Evidence offered in the paper:** Eqs. 1–2
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-12

### A-03
- **Text (verbatim):** "Lspiral = 605 nH also differs from our designed value of 389 nH because the inductance of the bonding wire that connects the spiral inductor to the device is included in Lspiral"
- **Location:** Sec. III, p. 3
- **Type:** interpretation
- **Tier:** 2, explains a 36% parameter difference
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-8

### A-04
- **Text (verbatim):** "Cparasitic = 0.75 pF was extracted based on independent characterization."
- **Location:** Sec. II, p. 2
- **Type:** quantity
- **Tier:** 1, circuit parameter
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3

### A-05
- **Text (verbatim):** "we find that Rdissipation = 4 kΩ agrees qualitatively well with our results in terms of the dip variation for G between 0 and 2e 2 /h."
- **Location:** Sec. III, p. 3
- **Type:** model
- **Tier:** 2, basis of the loss value
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7, Fig. 2b
- **Depends on:** A-03, A-04
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-06
- **Text (verbatim):** "The simulated circuit impedance at the resonance frequency is Zl = 125.2−5.9i (Ω), assuming that the device is pinched off."
- **Location:** Sec. III, p. 3
- **Type:** model
- **Tier:** 1, circuit calculation
- **Headline:** no
- **Evidence offered in the paper:** circuit of Fig. 1b
- **Supplementary material:** not needed

### A-07
- **Text (verbatim):** "We attribute the small dip to impedance mismatch caused by Cparasitic and Rdissipation ."
- **Location:** Sec. III, p. 3
- **Type:** interpretation
- **Tier:** 2, mechanism of the small dip
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group B: NS device: rf response at zero field

### B-01
- **Text (verbatim):** "This dip corresponds to the resonance of the LCR circuit, with a resonance frequency of 241.1 MHz."
- **Location:** Sec. III, p. 3
- **Type:** quantity
- **Tier:** 1, direct reading
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,b
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "As VSG becomes more positive, the dip becomes smaller and eventually disappears."
- **Location:** Sec. III, p. 3
- **Type:** observation
- **Tier:** 1, direct observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a,b
- **Supplementary material:** not needed

### B-03
- **Text (verbatim):** "This rf evolution arises from the gate-tunable Rdevice in the LCR circuit."
- **Location:** Sec. III, p. 3
- **Type:** interpretation
- **Tier:** 2, circuit mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2, Eq. 2, Fig. 7
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-04
- **Text (verbatim):** "We find that a polynomial expression up to (Vrf )6 can give precise and satisfactory fit"
- **Location:** Appendix A, p. 7
- **Type:** method
- **Tier:** 1, empirical fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d, Eq. A1
- **Supplementary material:** not needed
- **Checklist items:** P-3

### B-05
- **Text (verbatim):** "In resistive sensing, the resonance frequency barely changes, whereas the sharpness of the resonance dip varies as the device conductance is tuned."
- **Location:** Sec. V, p. 5
- **Type:** observation
- **Tier:** 1, direct observation
- **Headline:** no
- **Evidence offered in the paper:** Figs. 2b, 5c
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Group C: Comparison with dc transport

### C-01
- **Text (verbatim):** "The transport and rf measurements agree reasonably well."
- **Location:** Sec. III, p. 4
- **Type:** comparison
- **Tier:** 2, validates the conversion
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c,d
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-14

### C-02
- **Text (verbatim):** "(Fig. 3(b)) requires only 39 min, an order of magnitude faster than the traditional dc measurement."
- **Location:** Sec. III, p. 4
- **Type:** comparison
- **Tier:** 1, rf speed-up is established in the field
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a,b
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Group D: Magnetic field

### D-01
- **Text (verbatim):** "As By increases, the resonance shifts toward lower frequency."
- **Location:** Sec. IV, p. 4
- **Type:** observation
- **Tier:** 1, direct observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **Supplementary material:** not needed

### D-02
- **Text (verbatim):** "We attribute this shift to the increase in kinetic inductance of the superconducting spiral inductors, as the magnetic field reduces the Cooper-pair density."
- **Location:** Sec. IV, p. 4
- **Type:** interpretation
- **Tier:** 2, mechanism
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** D-01
- **Supplementary material:** not needed

### D-03
- **Text (verbatim):** "The cavity resonance is fully suppressed at By = 0.7 T. Notably, up to 0.3 T, the shape of the resonance dip remains nearly unchanged."
- **Location:** Sec. IV, p. 4
- **Type:** observation
- **Tier:** 1, direct observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4a
- **Supplementary material:** not needed

### D-04
- **Text (verbatim):** "The mapping barely changes for fields below 0.4 T."
- **Location:** Sec. IV, p. 5
- **Type:** observation
- **Tier:** 2, calibration transfer in field
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-6

### D-05
- **Text (verbatim):** "Furthermore, the feasibility of rf reflectometry is verified under finite magnetic fields where zero-energy modes can emerge."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, feasibility in the operating field range
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **References cited for it:** [22], [23]
- **Depends on:** D-03
- **Supplementary material:** not needed

### D-06
- **Text (verbatim):** "the resonance dip barely changes up to 1 T for both Bz and Bx , as shown in Figs. 8(a) and 8(d). This behavior is also evident from the Vrf versus G mapping"
- **Location:** Appendix D, p. 7
- **Type:** observation
- **Tier:** 1, supplementary check
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-9

## Group E: PbTe field-effect device: resistive sensing

### E-01
- **Text (verbatim):** "the resonance here is deeper, reaching 10 dB for G = 3.14 × 2e2 /h (see the pink curve in Fig. 5(c)). The sharper resonance is due to improved impedance matching."
- **Location:** Sec. V, p. 5
- **Type:** interpretation
- **Tier:** 2, mechanism of deeper dip
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b–d
- **Supplementary material:** not needed

### E-02
- **Text (verbatim):** "We calculate the circuit impedance at the resonance frequency (f = 167 MHz) to be 27.9 − 2.7i (Ω) for G = 3 × 2e2 /h."
- **Location:** Sec. V, p. 5
- **Type:** model
- **Tier:** 1, circuit calculation
- **Headline:** no
- **Evidence offered in the paper:** circuit parameters listed
- **Supplementary material:** not needed
- **Checklist items:** P-9

### E-03
- **Text (verbatim):** "The simulation qualitatively captures the experimental results in Fig. 5(c)."
- **Location:** Sec. V, p. 5
- **Type:** comparison
- **Tier:** 1, qualitative
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c,d
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group F: PbTe field-effect device: capacitive sensing

### F-01
- **Text (verbatim):** "The resonance frequency shifts by ∼ 1.2 MHz when VG is scanned from 0.0 V to 2.0 V"
- **Location:** Sec. V, p. 6
- **Type:** observation
- **Tier:** 1, direct observation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5f,g
- **Supplementary material:** not needed

### F-02
- **Text (verbatim):** "This accumulation layer shortens the effective spacing between the capacitor plates and increases the capacitance."
- **Location:** Sec. V, p. 6
- **Type:** interpretation
- **Tier:** 2, mechanism of the capacitive signal
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-5, P-16

### F-03
- **Text (verbatim):** "the resonance continues to shift toward higher frequencies even after the device is pinched off. We attribute this behavior to gate-induced charges in the CdTe substrate."
- **Location:** Sec. V, p. 6
- **Type:** interpretation
- **Tier:** 2, explains shift below pinch-off
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5f,h
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-16

### F-04
- **Text (verbatim):** "The conduction band of CdTe is only 0.3 eV above that of PbTe"
- **Location:** Sec. V, p. 6
- **Type:** citation
- **Tier:** 1, literature value
- **Headline:** no
- **Evidence offered in the paper:** asserted without reference
- **Supplementary material:** not needed
- **Checklist items:** P-8

### F-05
- **Text (verbatim):** "This value is comparable with the capacitance of the PbTe device estimated using a parallel plate model CPbTe = ϵA/d = 4.8 fF."
- **Location:** Sec. V, p. 6
- **Type:** comparison
- **Tier:** 2, validates the size of the signal
- **Headline:** no
- **Evidence offered in the paper:** parallel-plate estimate
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-8

### F-06
- **Text (verbatim):** "our rf circuit can differentiate a capacitance change of ∼1 fF, sufficient for parity readout"
- **Location:** Sec. V, p. 6
- **Type:** significance
- **Tier:** 2, sensitivity sufficient for parity readout
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5f
- **References cited for it:** [33]
- **Depends on:** F-05
- **Supplementary material:** not needed
- **Checklist items:** P-13

### F-07
- **Text (verbatim):** "The conductance fluctuations are not correlated with the resonance frequencies during the VG scan."
- **Location:** Sec. V, p. 6
- **Type:** observation
- **Tier:** 1, direct comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5f,h
- **Supplementary material:** not needed

### F-08
- **Text (verbatim):** "We demonstrate the compatibility of the rf technique, including both ... capacitive sensing, with these nanowires."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, demonstration of a second sensing mode
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5e–h
- **Depends on:** F-01, F-02
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-16

## Group G: Headline and framing claims

### G-01
- **Text (verbatim):** "We report the implementation of radio-frequency (rf) reflectometry on selective-area-grown PbTe-Pb nanowire devices on a CdTe substrate."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, first use on this materials stack
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 1–4
- **Supplementary material:** not needed

### G-02
- **Text (verbatim):** "We demonstrate the compatibility of the rf technique, including both resistive ... sensing, with these nanowires."
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, resistive sensing works
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2, 3, 5b–d
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-7

### G-03
- **Text (verbatim):** "The effect of dielectric loss from the CdTe substrate is quantitatively characterized."
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2, a claimed quantitative materials result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7, Sec. III
- **Depends on:** A-05
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-4, P-12

### G-04
- **Text (verbatim):** "Our results establish the fast control of PbTe quantum devices, paving the way for their applications in topological quantum computation."
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, claims control capability
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2–5
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-7

### G-05
- **Text (verbatim):** "PbTe and PbTe-Pb nanowires can now exhibit transport properties superior to those of InAs and InSb nanowires."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** citations
- **References cited for it:** [19], [20], [21]
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We report the implementation…" | G-01 |
| Abstract 2: "These nanowires are predicted…" | background theory statement, refs. 1–2; not a claim of this paper |
| Abstract 3: "We demonstrate the compatibility…" | G-02, F-08 |
| Abstract 4: "The effect of dielectric loss…" | G-03, A-05 |
| Abstract 5: "Furthermore, the feasibility…" | D-05 |
| Abstract 6: "Our results establish the fast control…" | G-04 |
| Conclusion 1: "To summarize…" | G-01 |
| Conclusion 2: "For resistive sensing…" | C-02 |
| Conclusion 3: "The effect of the CdTe substrate is quantified…" | G-03 |
| Conclusion 4: "For capacitive sensing, a gate-tunable cavity shift is observed." | F-01 |
| Conclusion 5: "We further demonstrate the compatibility…" | D-05 |
| Conclusion 6: "Our results enable radio-frequency experiments…" | G-01, G-04 |

## Reading list

Refs. 29, 33, 34 (high); 21 and 23 with 22 (main outside support for G-05 and D-05). Sources brought in by the review for a Contradicted verdict or Major severity: PbTe/CdTe band offset; bond-wire inductance.
