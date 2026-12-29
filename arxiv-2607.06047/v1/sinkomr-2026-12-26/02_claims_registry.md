# Claims registry

## Group A: Device and mechanism

### A-01
- **Text (verbatim):** "Gold nanowires, co-fabricated atop NbTiN superconducting nanowires within the same lithographic footprint"
- **Location:** Abstract; Results, fabrication paragraph; Fig. 2a,d
- **Type:** method
- **Tier:** 1, standard lift-off and hard-mask etch
- **Headline:** yes
- **Evidence offered in the paper:** Process description; top-view SEM (Fig. 2a,d, 4a)
- **Supplementary material:** not needed

### A-02
- **Text (verbatim):** "Gold nanowires ... act as polarization-selective plasmonic metamaterials inducing resonant absorption in the NbTiN."
- **Location:** Abstract
- **Type:** interpretation
- **Tier:** 2, new device mechanism within established plasmonics
- **Headline:** yes
- **Evidence offered in the paper:** FDTD absorption (Fig. 2b,e); reflection spectra (Fig. 2c,f); count rates (Fig. 3c,d)
- **Depends on:** B-01, B-02, B-04, B-06
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-6, P-12

## Group B: Optical response: simulation and reflection

### B-01
- **Text (verbatim):** "The S-shaped device shows differential absorption between helicities, reaching 15% for |L⟩ compared to 5% for |R⟩ at 1550nm, achieving a circular polarization visibility of ≈0.5"
- **Location:** Results, first paragraph; Fig. 2b
- **Type:** model
- **Tier:** 1, routine electromagnetic simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b
- **Supplementary material:** not needed
- **Checklist items:** P-2

### B-02
- **Text (verbatim):** "a peak absorption of 44% at 1550nm for the preferred axis"
- **Location:** Results, second paragraph; Fig. 2e
- **Type:** model
- **Tier:** 1, routine simulation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e
- **Supplementary material:** not needed
- **Checklist items:** P-2

### B-03
- **Text (verbatim):** "yielding a linear-polarization visibility of ≈0.4 (Fig. 2e)"
- **Location:** Results, second paragraph; Fig. 2e
- **Type:** quantity
- **Tier:** 1, ratio of two plotted values
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2e labels 44% (H) and 25% (V)
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-2

### B-04
- **Text (verbatim):** "The measured curves for |R⟩ and |L⟩ diverge around 1550nm, with the |L⟩ reflection dipping significantly below |R⟩, consistent with preferential absorption of the left-handed component."
- **Location:** Results, first paragraph; Fig. 2c
- **Type:** observation
- **Tier:** 2, measured optical response of the new device
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c dashed curves
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-3

### B-05
- **Text (verbatim):** "The measured and simulated spectra show close agreement across the telecom C-band confirming that the FDTD model accurately captures the plasmonic near-field coupling mechanism"
- **Location:** Results, first paragraph; Fig. 2c
- **Type:** comparison
- **Tier:** 2, validation of the model that carries the mechanism
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2c
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-12

### B-06
- **Text (verbatim):** "|H⟩ and |V⟩ exhibit a clear and sustained separation across the telecom band, with the |H⟩ reflection remaining consistently lower than |V⟩ near 1550nm"
- **Location:** Results, second paragraph; Fig. 2f
- **Type:** observation
- **Tier:** 2, measured optical response
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f dashed curves
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-3

### B-07
- **Text (verbatim):** "The measured and simulated spectra are in good agreement, with minor deviations attributable to fabrication imperfections such as edge roughness and dimensional tolerances"
- **Location:** Results, second paragraph; Fig. 2f
- **Type:** interpretation
- **Tier:** 1, routine explanation
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2f
- **Depends on:** B-06
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Group C: Electrical and counting performance

### C-01
- **Text (verbatim):** "At 3 K, we measure 𝑅𝑚 = 4.1 𝑘Ω."
- **Location:** Single photon counting performance, first paragraph
- **Type:** quantity
- **Tier:** 1, a single resistance value
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-02
- **Text (verbatim):** "Both exhibit nearly identical electrical transients (Fig. 3a), with peak amplitudes of ~100mV, rise time <1ns, and exponential decay constants of 6-7 ns."
- **Location:** Single photon counting performance; Fig. 3a
- **Type:** comparison
- **Tier:** 1, routine pulse comparison
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a (one trace each)
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-4

### C-03
- **Text (verbatim):** "The unchanged decay dynamics indicate that 𝐿𝑚≪𝐿𝑘 and that the metallic branch does not distort the reset process."
- **Location:** Single photon counting performance; Fig. 3a
- **Type:** interpretation
- **Tier:** 2, circuit inference
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-4

### C-04
- **Text (verbatim):** "comparable DCR for both the M-SNSPD (𝜇= 7.12 ± 3.4 counts) and the reference SNSPD (𝜇= 9.60 ± 3.8 counts), demonstrating that the metallic overlayer introduces no measurable excess dissipation or thermal hotspots"
- **Location:** Single photon counting performance; Fig. 3b
- **Type:** comparison
- **Tier:** 2, noise performance of the hybrid
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b, one device of each kind
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-4, P-13

### C-05
- **Text (verbatim):** "while retaining the high-count rates and low dark count rates of conventional SNSPDs"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, performance claim for the hybrid detector
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3a-d
- **Depends on:** C-02, C-04
- **Supplementary material:** not needed
- **Checklist items:** P-13

### C-06
- **Text (verbatim):** "the count rate follows Malus’s law 𝑅(𝜃) = 𝐴+ 𝐶 𝑐𝑜𝑠2(𝜋/𝑃∙(𝜃−𝜙0)), with 𝐴= 36.8kHz, 𝐶= 27.1kHz, 𝑃= 90.0°, yielding a visibility of ≈ 0.27"
- **Location:** Single photon counting performance; Fig. 3c
- **Type:** quantity
- **Tier:** 2, measured polarization response
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-4

### C-07
- **Text (verbatim):** "The count rate maxima and minima coincide with |H⟩ and |V⟩, confirming a projective measurement onto the geometrically defined linear polarization basis."
- **Location:** Single photon counting performance; Fig. 3c
- **Type:** interpretation
- **Tier:** 2, defines what the pixel measures
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Depends on:** C-06
- **Supplementary material:** not needed
- **Checklist items:** P-9

### C-08
- **Text (verbatim):** "is well described by 𝑅(𝜃) = 𝐴+ 𝐵cos(4𝜃+ 𝜙4) + 𝐶sin (2𝜃+ 𝜙2) , with 𝐴= 39.7 kHz, 𝐵= 3.2kHz, 𝐶= 19.3kHz"
- **Location:** Single photon counting performance; Fig. 3d
- **Type:** quantity
- **Tier:** 2, measured polarization response
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d
- **Supplementary material:** not needed
- **Checklist items:** P-1

### C-09
- **Text (verbatim):** "yields a circularity of |𝐶|/(|𝐵| + |𝐶|) ≈ 0.86, confirming dominant circular dichroism and a strong preferential response to |L⟩ over |R⟩."
- **Location:** Single photon counting performance; Fig. 3d
- **Type:** interpretation
- **Tier:** 2, characterizes the chiral pixel axis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3d fit
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Group D: Tomography experiment

### D-01
- **Text (verbatim):** "U-shaped wires provide linear polarization selectivity, while S-shaped meanders distinguish circular polarization"
- **Location:** Abstract; Fig. 3c,d
- **Type:** observation
- **Tier:** 2, central device result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3c,d
- **Supplementary material:** not needed
- **Checklist items:** P-6

### D-02
- **Text (verbatim):** "By arranging them into a four-pixel array we realize simultaneous projection onto four polarizations"
- **Location:** Abstract; Polarization state tomography; Fig. 4a
- **Type:** method
- **Tier:** 2, the integrated polarimeter
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4a SEM; Fig. 4b,c
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-9, P-10

### D-03
- **Text (verbatim):** "whose measurement axes are distributed across the Poincaré sphere with a condition number κ ≈ 3.23"
- **Location:** Polarization state tomography, first paragraph; Fig. 5d
- **Type:** quantity
- **Tier:** 2, sets the noise penalty of the array
- **Headline:** no
- **Evidence offered in the paper:** asserted; used in Fig. 5d
- **Depends on:** C-06, C-08
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-9

### D-04
- **Text (verbatim):** "demonstrate continuous polarization state tomography with an ensemble average fidelity exceeding 98%"
- **Location:** Abstract; Fig. 4b
- **Type:** quantity
- **Tier:** 2, headline performance number
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4b
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-7, P-8, P-9

### D-05
- **Text (verbatim):** "As counts accumulate, all reconstructions converge toward the true state."
- **Location:** Polarization state tomography; Fig. 4b
- **Type:** observation
- **Tier:** 1, qualitative behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b light traces
- **Supplementary material:** not needed
- **Checklist items:** P-1

### D-06
- **Text (verbatim):** "At short integration times, the individual fidelity traces (light blue) fluctuate widely, reflecting the broad likelihood landscape when few photons have been detected."
- **Location:** Polarization state tomography; Fig. 4b
- **Type:** interpretation
- **Tier:** 2, explains the convergence behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-5

### D-07
- **Text (verbatim):** "Average number of detected photons"
- **Location:** Fig. 4b, top axis (1.5×10³, 1.5×10⁶, 2.6×10⁶)
- **Type:** quantity
- **Tier:** 2, sets the photon budget of the demonstration
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-5

### D-08
- **Text (verbatim):** "Convergence is faster for states aligned with the more informative pixel axes and slower for states that fall near the weakest measurement direction"
- **Location:** Polarization state tomography; Fig. 4b
- **Type:** interpretation
- **Tier:** 2, links behaviour to Fisher information
- **Headline:** no
- **Evidence offered in the paper:** none shown per state
- **Supplementary material:** not needed
- **Checklist items:** P-5

### D-09
- **Text (verbatim):** "The real and imaginary parts of the reconstructed density matrix ρout closely match those of the input state ρin in both amplitude and phase"
- **Location:** Polarization state tomography; Fig. 4c
- **Type:** observation
- **Tier:** 2, the single-state demonstration
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-3

### D-10
- **Text (verbatim):** "The resulting fidelity of 99.57% confirms that near-unity polarization-state tomography is achievable at the millisecond timescale without any external polarizing optics."
- **Location:** Polarization state tomography; Fig. 4c
- **Type:** interpretation
- **Tier:** 2, speed claim
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c, one state
- **Depends on:** D-04, D-09
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group E: Modelling of measurement limits

### E-01
- **Text (verbatim):** "With one pixel removed (three detector configuration), fidelity plateaus near 83%, regardless of how many photons are accumulated. With two pixels removed, it plateaus near 73%."
- **Location:** Discussion of Fig. 5c
- **Type:** model
- **Tier:** 2, necessity of four pixels
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c (one curve each, to 125 ms)
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-11

### E-02
- **Text (verbatim):** "The full four-pixel configuration has no blind spot, and its fidelity continues to improve with photon number until it converges to near unity."
- **Location:** Discussion of Fig. 5c
- **Type:** observation
- **Tier:** 2, completeness
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5c, Fig. 4b
- **Depends on:** D-04
- **Supplementary material:** not needed
- **Checklist items:** P-7

### E-03
- **Text (verbatim):** "Three regimes emerge. At low photon counts the reconstruction is shot noise dominated; fidelity is largely insensitive to visibility"
- **Location:** Discussion of Fig. 5a
- **Type:** model
- **Tier:** 1, standard estimation behaviour
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5a; analytical framework in Supplementary Information
- **Supplementary material:** fully needed; not available (no arXiv ancillary files)
- **Checklist items:** P-14

### E-04
- **Text (verbatim):** "Despite lower visibility, detector B achieves a 46% higher Fisher information rate, allowing a ~31% reduction in integration time"
- **Location:** Discussion of Fig. 5b
- **Type:** model
- **Tier:** 1, arithmetic of a figure of merit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5b
- **Supplementary material:** not needed
- **Checklist items:** P-2

### E-05
- **Text (verbatim):** "To achieve near-perfect reconstruction with our basis (𝜅 = 3.23), a factor of approximately 3.5 more photons are required compared to the theoretically optimal tetrahedral basis (𝜅 = 1.73)"
- **Location:** Discussion of Fig. 5d
- **Type:** model
- **Tier:** 2, cost of the chosen basis
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5d
- **Supplementary material:** not needed
- **Checklist items:** P-2

### E-06
- **Text (verbatim):** "all three cases confirming the expected 𝑉−2 scaling"
- **Location:** Discussion of Fig. 5d
- **Type:** model
- **Tier:** 1, expected scaling
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5d
- **Supplementary material:** not needed
- **Checklist items:** P-2

## Group F: Prior work, conclusions and outlook

### F-01
- **Text (verbatim):** "All single photon detection technologies currently lack the intrinsic capability of polarization state discrimination."
- **Location:** Main, first paragraph
- **Type:** citation
- **Tier:** 2, novelty framing
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-15

### F-02
- **Text (verbatim):** "are only limited to linear polarimetry leveraging the absorption anisotropy brought about by the geometry of the nanowire design [7-11]."
- **Location:** Main, first paragraph
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** refs [7-11]
- **References cited for it:** [7-11]
- **Supplementary material:** not needed
- **Checklist items:** P-15

### F-03
- **Text (verbatim):** "All current metamaterials solutions, where the plasmonic resonators were added on top of stand-alone single photon detectors, including SNSPDs, have focused on increasing absorption and improving overall efficiency [16,17]"
- **Location:** Main, second paragraph
- **Type:** citation
- **Tier:** 2, novelty framing
- **Headline:** no
- **Evidence offered in the paper:** refs [16,17]
- **References cited for it:** [16,17]
- **Supplementary material:** not needed
- **Checklist items:** P-15

### F-04
- **Text (verbatim):** "Our four-pixel array demonstrates that complete, high-fidelity quantum state tomography can be achieved on-chip without the need for extrinsic, lossy, or mechanically unstable polarizing optics."
- **Location:** Discussion
- **Type:** significance
- **Tier:** 2, main conclusion
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-02, D-04
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-8

### F-05
- **Text (verbatim):** "the underlying principle of near-field mode shaping is generalizable. Future iterations could focus on spectral, spatial or orbital angular momentum degrees of freedom"
- **Location:** Discussion
- **Type:** significance
- **Tier:** 1, outlook
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-6

### F-06
- **Text (verbatim):** "The ability to tune the metallic branch’s impedance and thermal properties offers a path toward optimizing detector jitter and reset times without compromising optical selectivity."
- **Location:** Discussion
- **Type:** significance
- **Tier:** 2, proposed benefit
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-13

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1-2: "Light polarization is a primary…" | F-01 (background sentences; no testable result) |
| Abstract 3-4: "This is typically achieved…" | F-01, F-02 |
| Abstract 5: "Here we break convention…" | A-01, A-02, D-02, F-04 |
| Abstract 6: "Gold nanowires, co-fabricated…" | A-01, A-02 |
| Abstract 7: "U-shaped wires provide…" | D-01, C-05 |
| Abstract 8: "By arranging them…" | D-02, D-04 |
| Abstract 9: "Our approach opens new avenues…" | F-05, F-06 |
| Discussion: "We have demonstrated a hybrid…" | A-02, C-05 |
| Discussion: "By engineering the measurement operator…" | D-01, D-02 |
| Discussion: "Our four-pixel array demonstrates…" | F-04 |
| Discussion: "While this demonstration focused…" | F-05 |
| Discussion: "Furthermore, the integration…" | F-06 |
| Discussion: "As integrated quantum photonic circuits… / This platform provides…" | F-05 (outlook) |


## Reading list for Phase 4

[16], [17] (sole support of a framing claim), [7]-[11] (support of F-02), prior-work source arXiv:2005.09820, [12]/tomography benchmark.
