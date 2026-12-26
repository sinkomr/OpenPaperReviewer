# Phase 2: Claims registry

## Group A: Motivation and CPW platform

### A-01
- **Text (verbatim):** "A lumped element filter design is suitable not only for achieving a compact footprint but also for suppressing harmonics to reduce band-to-band crosstalk in a multiplexer."
- **Location:** Abstract, p. 1
- **Type:** interpretation
- **Tier:** 1, standard filter theory
- **Headline:** no
- **Evidence offered in the paper:** asserted; Fig. 5 for harmonics
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "microstrip-based bandpass filters require photolithography on both the strip and the ground layers to realize large series capacitances for lumped element filters, or require vias from the strip to the ground for distributed stub filters."
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [6]–[9]
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "350 GHz bandpass filters based on CPW stepped impedance resonators were demonstrated"
- **Location:** Sec. I, p. 1
- **Type:** citation
- **Tier:** 1, prior result
- **Headline:** no
- **Evidence offered in the paper:** citation
- **References cited for it:** [10]
- **Supplementary material:** not needed

### A-04
- **Text (verbatim):** "we present the design of on-chip bandpass filters based on coplanar waveguide geometry, which can be easily integrated into large-format multi-band detector arrays."
- **Location:** Abstract; also Sec. I and Sec. V
- **Type:** significance
- **Tier:** 2, practical advantage asserted for a new design
- **Headline:** yes
- **Evidence offered in the paper:** single-layer CPW argument (Sec. I)
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Group B: Lumped-element design and its limits

### B-01
- **Text (verbatim):** "The derived lumped element values are listed in Table I."
- **Location:** Sec. II-A, p. 2, Table I
- **Type:** model
- **Tier:** 1, standard synthesis
- **Headline:** no
- **Evidence offered in the paper:** Table I; method of [12]–[14]
- **References cited for it:** [12], [13], [14]
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-02
- **Text (verbatim):** "The properties of the CPW for series inductor and the shunt capacitor are summarized in Table II."
- **Location:** Sec. II-B, p. 2, Table II
- **Type:** model
- **Tier:** 1, transmission-line values
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (1), (2), Table II
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-03
- **Text (verbatim):** "The resulting series capacitances of the 35 µm-long IDCs are about 21 and 9 fF"
- **Location:** Sec. II-B, p. 3
- **Type:** model
- **Tier:** 1, simulated element value
- **Headline:** no
- **Evidence offered in the paper:** asserted (Sonnet)
- **References cited for it:** [16]
- **Supplementary material:** not needed

### B-04
- **Text (verbatim):** "we found that all three BPFs require shunt capacitances that exceed the values available from 35 µm-long CPW lines. In addition, these shunt capacitances cannot be adequately compensated even with the parasitic capacitances"
- **Location:** Sec. II-C, p. 3
- **Type:** comparison
- **Tier:** 1, table comparison
- **Headline:** no
- **Evidence offered in the paper:** Tables I, III
- **Depends on:** B-01, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-4

### B-05
- **Text (verbatim):** "for 150 GHz BPF, the large fractional bandwidth results in a required series capacitance that is too large to be realized even with a 52 µm-wide IDC."
- **Location:** Sec. II-C, p. 3
- **Type:** comparison
- **Tier:** 1, table comparison
- **Headline:** no
- **Evidence offered in the paper:** Tables I, III
- **Depends on:** B-01, B-03
- **Supplementary material:** not needed

### B-06
- **Text (verbatim):** "under the constraint of our 2 µm process rule, the CPW structure is unable to meet the requirements for lumped element BPF design."
- **Location:** Sec. II-C, p. 3; Abstract
- **Type:** interpretation
- **Tier:** 1, feasibility within stated limits
- **Headline:** yes
- **Evidence offered in the paper:** Tables I–III
- **Depends on:** B-04, B-05
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group C: Quasi-lumped design method

### C-01
- **Text (verbatim):** "we have established a design method for quasi-lumped element filters, in which the maximum element size is relaxed to a quarter wavelength"
- **Location:** Abstract; Sec. II-D
- **Type:** method
- **Tier:** 2, new procedure
- **Headline:** yes
- **Evidence offered in the paper:** Sec. II-D steps; Fig. 5; Table IV
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-16

### C-02
- **Text (verbatim):** "realized center frequency and bandwidth exhibit systematic shifts from the input values."
- **Location:** Sec. II-D step 3, p. 3
- **Type:** observation
- **Tier:** 1, design-loop behaviour
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-2

### C-03
- **Text (verbatim):** "An exhaustive parameter search can then be performed simply by cascading scattering matrices, significantly reducing computational cost as compared with full electromagnetic simulations."
- **Location:** Sec. II-D, p. 4
- **Type:** method
- **Tier:** 1, matrix cascading is cheaper than EM
- **Headline:** no
- **Evidence offered in the paper:** argument
- **Supplementary material:** not needed
- **Checklist items:** P-16

### C-04
- **Text (verbatim):** "achieving better bandpass performance and reduced crosstalk towards multiplexing."
- **Location:** Sec. II-D, p. 4
- **Type:** comparison
- **Tier:** 2, performance comparison
- **Headline:** no
- **Evidence offered in the paper:** asserted; no comparison shown
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group D: Designed filters and triplexer (simulation)

### D-01
- **Text (verbatim):** "We obtained quasi-lumped element design solutions for 8th-order BPFs at 150, 220, and 270 GHz."
- **Location:** Sec. III-A, p. 4; Abstract
- **Type:** model
- **Tier:** 2, new design
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 5, Table IV
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-17

### D-02
- **Text (verbatim):** "The in-band return losses are greater than 9 dB"
- **Location:** Sec. III-A, p. 4
- **Type:** quantity
- **Tier:** 1, read from simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-03
- **Text (verbatim):** "These nearly equal-ripple responses are consistent with the Chebyshev filter design."
- **Location:** Sec. III-A, p. 4
- **Type:** interpretation
- **Tier:** 1, response shape
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-04
- **Text (verbatim):** "No higher-order harmonics are observed up to 350 GHz."
- **Location:** Sec. III-A, p. 4
- **Type:** observation
- **Tier:** 1, read from simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-05
- **Text (verbatim):** "The size of each individual element does not exceed ∼ 70 µm, which corresponds to a quarter of the guided wavelength at 350 GHz."
- **Location:** Sec. III-A, p. 4
- **Type:** quantity
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Table IV
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-06
- **Text (verbatim):** "a low band-to-band crosstalk of less than −30 dB was achieved."
- **Location:** Sec. III-B, p. 4
- **Type:** model
- **Tier:** 2, multiplexer performance in simulation
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6b (circuit-level)
- **References cited for it:** [17]
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-16

### D-07
- **Text (verbatim):** "We showed the feasibility of a triplexer design by interconnecting the 150, 220, and 270 GHz BPFs optimized using the proposed method."
- **Location:** Sec. V, p. 6; Abstract
- **Type:** interpretation
- **Tier:** 2, feasibility of a new device
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 6
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-15, P-16

### D-08
- **Text (verbatim):** "The physical size of the triplexer shown in Fig. 6(a) is 2.4 mm × 1.1 mm, corresponding to 3.9λg × 1.8λg"
- **Location:** Sec. III-B, p. 4
- **Type:** quantity
- **Tier:** 1, arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a, Table IV
- **Supplementary material:** not needed
- **Checklist items:** P-4

### D-09
- **Text (verbatim):** "A comparison of the sizes of our triplexer with those reported in previous works is summarized in Table V."
- **Location:** Sec. III-B, p. 4, Table V
- **Type:** comparison
- **Tier:** 1, size benchmark
- **Headline:** no
- **Evidence offered in the paper:** Table V, visual estimates
- **References cited for it:** [7], [9]
- **Depends on:** D-08
- **Supplementary material:** not needed

### D-10
- **Text (verbatim):** "The relatively large size reflects the high filter order and the feature of quasilumped element design."
- **Location:** Sec. III-B, p. 4
- **Type:** interpretation
- **Tier:** 1, design attribution
- **Headline:** no
- **Evidence offered in the paper:** Table V
- **Depends on:** D-08
- **Supplementary material:** not needed

## Group E: Scaled-model experiment

### E-01
- **Text (verbatim):** "We also report on the measurement results of a scaled model of the bandpass filter, demonstrating the validity of our proposed filter design."
- **Location:** Abstract; Secs. I, IV
- **Type:** interpretation
- **Tier:** 2, experimental validation of a design method
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 7, 8
- **References cited for it:** [18]
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-13

### E-02
- **Text (verbatim):** "The bandpass response over 6.5–8.4 GHz and the steep cutoff are in good agreement with the design."
- **Location:** Sec. IV-C, p. 6
- **Type:** observation
- **Tier:** 1, direct comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **References cited for it:** [18]
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-12

### E-03
- **Text (verbatim):** "this passband is slightly narrower than that of the ideal 20× scaled design, because the wafer thickness (1 mm) is only 5× the original (200 µm) rather than the ideal 20×, as confirmed by simulations."
- **Location:** Sec. IV-C, p. 6
- **Type:** interpretation
- **Tier:** 1, simulation-based attribution
- **Headline:** no
- **Evidence offered in the paper:** simulations not shown
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-04
- **Text (verbatim):** "our preliminary experiment using a lossless ground instead of a lossy ground showed multiple resonances that disturb the intrinsic bandpass response."
- **Location:** Sec. IV-A, pp. 4–5
- **Type:** observation
- **Tier:** 1, control experiment
- **Headline:** no
- **Evidence offered in the paper:** data not shown
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-05
- **Text (verbatim):** "we normalized the transmittance of the BPF by that of the reference line and defined it as the relative transmittance. The reference line was assumed to have smooth and nearly lossless transmission characteristics."
- **Location:** Sec. IV-C, p. 6
- **Type:** method
- **Tier:** 1, normalization
- **Headline:** no
- **Evidence offered in the paper:** HFSS/EM estimate of reference loss
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-12, P-14

### E-06
- **Text (verbatim):** "Thanks to the β-Ta lossy ground, no significant resonances due to substrate modes were observed."
- **Location:** Sec. IV-C, p. 6
- **Type:** interpretation
- **Tier:** 1, design feature
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** E-04
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7

### E-07
- **Text (verbatim):** "The ripple in the passband is larger than expected, which may be caused by impedance mismatches or reflections at discontinuities such as wire bonds or connectors."
- **Location:** Sec. IV-C, p. 6
- **Type:** interpretation
- **Tier:** 1, hedged explanation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-08
- **Text (verbatim):** "This uncertainty does not affect the cutoff frequencies of the BPF."
- **Location:** Sec. IV-C, p. 6
- **Type:** interpretation
- **Tier:** 1, limited statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-09
- **Text (verbatim):** "While this additional process leads to over-etching of substrate silicon up to ∼ 460 nm, it is expected to have little impact on the performance of the scaled model."
- **Location:** Sec. IV-B, p. 5
- **Type:** interpretation
- **Tier:** 1, fabrication tolerance
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

## Group F: Conclusion on the demonstration

### F-01
- **Text (verbatim):** "8th-order Chebyshev BPF was experimentally demonstrated using a scaled model at 7.5 GHz. The measurement results show a bandpass response with a steep cutoff as predicted by simulation."
- **Location:** Sec. V, p. 6
- **Type:** observation
- **Tier:** 2, measured device response
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-11

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "An on-chip band-defining filter…" | background, no claim |
| Abstract 2: "In this paper, we present the design…" | A-04 |
| Abstract 3: "A lumped element filter design is suitable…" | A-01 |
| Abstract 4: "However, the coplanar waveguide geometry…" | B-04, B-05, B-06 |
| Abstract 5: "To overcome this limitation…" | C-01, D-05 |
| Abstract 6: "We achieved design solutions…" | D-01, D-07 |
| Abstract 7: "We also report on the measurement…" | E-01 |
| Conclusion 1: "We designed quasi-lumped element BPFs…" | D-01, B-06 |
| Conclusion 2: "Our efficient design method opens a way…" | C-01, C-03 |
| Conclusion 3: "We showed the feasibility of a triplexer…" | D-07 |
| Conclusion 4: "Moreover, an 8th-order Chebyshev BPF was experimentally…" | F-01 |
| Conclusion 5: "The measurement results show…" | F-01, E-02 |
| Conclusion 6: "This CPW-based BPF design will simplify…" | A-04 |

## Reading list

[12] (high priority), [10], [6], [7], [9], [17] (outside support for claims in groups A, B and D).
