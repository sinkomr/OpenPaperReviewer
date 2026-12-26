# Phase 2: claims registry

## Group A: Power, gain and dynamic range

### A-01
- **Text (verbatim):** "the QARC dissipates approximately three orders of magnitude less power than readout chains containing semiconductor amplifiers"
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2, a large engineering gain within an established approach
- **Headline:** yes
- **Evidence offered in the paper:** Sec. I estimates; Fig. 5
- **References cited for it:** [10], [26]
- **Depends on:** A-02, A-03
- **Supplementary material:** not needed
- **Checklist items:** P-12, P-19

### A-02
- **Text (verbatim):** "Requiring -40 dBm of pump power at the KTWPA input places pump dissipation at the 3 K stage at 10 µW."
- **Location:** Sec. I, p. 2
- **Type:** quantity
- **Tier:** 1, arithmetic on attenuator values
- **Headline:** no
- **Evidence offered in the paper:** the 40 dB attenuation budget in the sentence before; Fig. 5
- **References cited for it:** [7]
- **Supplementary material:** not needed
- **Checklist items:** P-19

### A-03
- **Text (verbatim):** "our KTWPAs dissipate approximately 120 nW of dc power and 90 nW of rf power at their mounting stage."
- **Location:** Sec. I, p. 1
- **Type:** quantity
- **Tier:** 1, estimate from resistance, current and loss
- **Headline:** no
- **Evidence offered in the paper:** stated assumptions (0.5 Ohm, 0.5 mA, 1 dB/GHz, -40 dBm)
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-04
- **Text (verbatim):** "This yields βKTWPA ∼ 0.3, which is more than an order of magnitude higher than HEMTs [26]."
- **Location:** Sec. I, p. 3 (Abstract: "higher output-power-to-total-power ratio")
- **Type:** comparison
- **Tier:** 2, a new efficiency comparison
- **Headline:** yes
- **Evidence offered in the paper:** Eq. (1), OP1 from [7], 200 nW
- **References cited for it:** [7], [26]
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-19, P-20

### A-05
- **Text (verbatim):** "This amount of gain takes the QL of 0.5 quanta (0.24 K at 5 GHz) and amplifies it above 300 K."
- **Location:** Sec. I, p. 2
- **Type:** quantity
- **Tier:** 1, unit conversion
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-12

### A-06
- **Text (verbatim):** "the QARC maintains an input compression point of -93 dBm"
- **Location:** Abstract; Fig. 2(c)
- **Type:** quantity
- **Tier:** 1, routine measurement
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2(c)
- **Supplementary material:** not needed
- **Checklist items:** P-3

### A-07
- **Text (verbatim):** "which exceeds that of many contemporary Josephson-junction-based parametric amplifiers."
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 1, a modest comparison
- **Headline:** yes
- **Evidence offered in the paper:** asserted
- **Depends on:** A-06
- **Supplementary material:** not needed

### A-08
- **Text (verbatim):** "This is the minimum IP1 achievable by the QARC and will increase should the QARC be operated at a GBP-optimized tuning"
- **Location:** Fig. 2 caption
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** one measurement at 6.5 GHz
- **Supplementary material:** not needed

## Group B: Noise extraction method

### B-01
- **Text (verbatim):** "resulting in η = 0.8 (see Appendix B)."
- **Location:** Sec. III.A, p. 5
- **Type:** quantity
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** [7] mismatch; Fig. 6
- **References cited for it:** [7]
- **Supplementary material:** not needed
- **Checklist items:** P-11, P-17

### B-02
- **Text (verbatim):** "the y-intercept of the resulting fit to Eq. (12) yields the excess noise."
- **Location:** Sec. III.A, p. 5; App. B
- **Type:** method
- **Tier:** 2, the noise numbers rest on it
- **Headline:** no
- **Evidence offered in the paper:** Eqs. (12), (B1)-(B3); Fig. 4(a,b)
- **References cited for it:** [3], [5], [7]
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-5, P-16, P-17

### B-03
- **Text (verbatim):** "Of the free parameters not directly addressed by the statistical treatment, η plays the biggest role in determining uncertainty and is propagated separately."
- **Location:** Sec. III.B, p. 6
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Eq. (B7) and text
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-11

### B-04
- **Text (verbatim):** "thus we conclude the HAC method is a robust statistical uncertainty estimator."
- **Location:** App. B, p. 10
- **Type:** method
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** block-bootstrap comparison
- **Supplementary material:** not needed
- **Checklist items:** P-3

## Group C: Noise results with SNTJ

### C-01
- **Text (verbatim):** "adding noise of less than 2 quanta over a 1 GHz bandwidth."
- **Location:** Abstract
- **Type:** quantity
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(a)
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-10

### C-02
- **Text (verbatim):** "provides sufficient gain that a cryogenic semiconductor follow-on amplifier can be eliminated without degradation of the system noise."
- **Location:** Abstract
- **Type:** comparison
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-9

### C-03
- **Text (verbatim):** "With the QARC we obtain nearly 2 GHz of bandwidth where the mean excess noise is also 5 quanta or less."
- **Location:** Sec. III.C, p. 6
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed

### C-04
- **Text (verbatim):** "The semi-QARC tuning demonstrates nearly 5 GHz of bandwidth where the system excess noise is below 5 quanta."
- **Location:** Sec. III.C, p. 6
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed

### C-05
- **Text (verbatim):** "we demonstrate nearly 5 GHz of bandwidth where the readout chain system excess noise is below 2 quanta."
- **Location:** Sec. V, p. 8
- **Type:** observation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-11

### C-06
- **Text (verbatim):** "This is the first time an amplifier chain omitting a cryogenic semiconductor amplifier has operated this near to the QL over these bandwidths."
- **Location:** Sec. III.C, p. 6
- **Type:** significance
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **References cited for it:** [35]-[39] (Sec. I)
- **Supplementary material:** not needed

### C-07
- **Text (verbatim):** "the amplifier chain operates at the KTWPA added noise intrinsic limit of Nult sys,ex = 0.8 ± 0.7 quanta."
- **Location:** Sec. III.C, p. 6
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11

### C-08
- **Text (verbatim):** "the flattening of the QARC excess noise between approximately 6 GHz and 7.5 GHz to the same ultimate noise level as the semi-QARC"
- **Location:** Sec. III.C, p. 6
- **Type:** comparison
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Supplementary material:** not needed

### C-09
- **Text (verbatim):** "With this tuning the QARC achieves a competitive system excess noise with the semi-QARC over the QARC’s ∼2 GHz 3 dB bandwidth"
- **Location:** Sec. V, p. 8
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-10
- **Text (verbatim):** "we observe that the total KTWPA gain is only barely sufficient to overwhelm the WAMP added noise over much of its bandwidth."
- **Location:** Sec. III.C, p. 6
- **Type:** interpretation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed

### C-11
- **Text (verbatim):** "we can conclude that the ripple in Nsys,ex for the semi-QARC is due to intermodulation distortion or spurious frequency conversion."
- **Location:** Sec. III.C, p. 6
- **Type:** interpretation
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** argument from gain sufficiency
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group D: Nanowire noise source

### D-01
- **Text (verbatim):** "just as in the SNTJ case, the high bias limit is independent of this factor – making the MR noise source an effective SNTJ-alternative."
- **Location:** Sec. IV, p. 8
- **Type:** method
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Eq. (20), Fig. 4
- **References cited for it:** [52]
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-02
- **Text (verbatim):** "The y-intercept yields the semi-QARC excess noise of 1.0 quanta at 7 GHz with this tuning."
- **Location:** Fig. 4 caption
- **Type:** quantity
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(a,b), Eq. (B7)
- **Depends on:** B-02, D-01
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-18

### D-03
- **Text (verbatim):** "our preliminary analysis shows that the two noise sources provide consistent results over the semi-QARC bandwidth."
- **Location:** Sec. V, p. 9 (Sec. IV: "excellent agreement in the ultimate system noise")
- **Type:** comparison
- **Tier:** 2
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4(c)
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-10

### D-04
- **Text (verbatim):** "in the shot-noise regime, where the length is below the electron mean free path."
- **Location:** Sec. IV, p. 8
- **Type:** citation
- **Tier:** 1
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed

## Group E: Implications

### E-01
- **Text (verbatim):** "omission of semiconductor amplifiers reduces the burden on the cryogenic cooling system by orders of magnitude and improves the scalability and orbital-feasibility of nQL readout chains."
- **Location:** Sec. V, p. 9
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Sec. I estimates
- **Depends on:** A-01
- **Supplementary material:** not needed
- **Checklist items:** P-19

### E-02
- **Text (verbatim):** "These results show nQL performance is accessible in readout chains without semi-conductor follow-on amplifiers inside the cryostat."
- **Location:** Sec. V, p. 8
- **Type:** significance
- **Tier:** 2
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3
- **Supplementary material:** not needed

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Multi-stage cryogenic readout chains…" | background |
| Abstract 2: "Unfortunately, for highly-scaled…" | background |
| Abstract 3: "Here we demonstrate a readout chain…" | E-02 |
| Abstract 4: "This quantum-amplifier-based…" | C-02 |
| Abstract 5: "Due to the ultra-low dissipation…" | A-01, A-04, C-01 |
| Abstract 6: "In addition, by leveraging…" | A-06, A-07 |
| Sec. V 1-4: motivation and setup | background |
| Sec. V: "With the semi-QARC tuned…" | C-05 |
| Sec. V: "We then compare this…" / "With this tuning…" | C-09, C-07 |
| Sec. V: "These results show…" | E-02 |
| Sec. V: "Further, omission…" | E-01 |
| Sec. V: "Additionally, we use…" / "We measure…" / "This demonstrates…" | D-01, D-03 |

## Reading list

[7], [5], [24], [3] (high); [52], [18], [36], [26] (medium).
