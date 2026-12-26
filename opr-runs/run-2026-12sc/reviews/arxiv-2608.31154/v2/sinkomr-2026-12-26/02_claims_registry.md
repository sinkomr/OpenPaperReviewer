# Claims registry

## Group A: Circuit, bias and averaging

### A-01
- **Text (verbatim):** "Here we instead engineer it using a dc-voltage-biased SQUID, such that these parasitic terms average out."
- **Location:** Abstract, p. 1; expanded p. 2
- **Type:** interpretation
- **Tier:** 2, new result within the dynamical-averaging framework of ref. [53]
- **Headline:** yes
- **Evidence offered in the paper:** Sec. on Eq. (2); Fig. 4c; self-Kerr bound (S VIII F)
- **References cited for it:** [53]
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-4, P-8, P-12

### A-02
- **Text (verbatim):** "At finite bias, however, this inductive detuning is one of the terms modulated at ωJ and averages to zero in the rotating frame, so the memory and buffer frequencies become flux-independent"
- **Location:** p. 2
- **Type:** observation
- **Tier:** 2, direct test of the averaging argument
- **Headline:** no
- **Evidence offered in the paper:** Asserted; Fig. 2a for the buffer
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-4

### A-03
- **Text (verbatim):** "an on-chip four-stage stepped-impedance bandstop filter sets the output coupling of the buffer mode b (ωb /2π = 7.56 GHz) to a large rate κb /2π = 85±5 MHz"
- **Location:** p. 2; Fig. S6
- **Type:** method
- **Tier:** 1, standard circuit design and linewidth measurement
- **Headline:** no
- **Evidence offered in the paper:** Fig. S6, Table S1
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-3

### A-04
- **Text (verbatim):** "it both limits the leakage rate of memory photons into the line to 2π × 1 kHz"
- **Location:** p. 2; Fig. S9
- **Type:** quantity
- **Tier:** 1, routine reflectometry
- **Headline:** no
- **Evidence offered in the paper:** Fig. S9
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-2

### A-05
- **Text (verbatim):** "We show that proper filtering reduces it to values that do not affect multi-photon dissipation engineering."
- **Location:** Introduction, p. 1
- **Type:** interpretation
- **Tier:** 2, a stated condition for the approach to be useful
- **Headline:** no
- **Evidence offered in the paper:** σJ ≪ κb; Fig. 2b; Fig. 4c inset
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-8, P-13

### A-06
- **Text (verbatim):** "so that bias-voltage noise should not inhibit the engineered dissipation [53]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 2, imports the validity condition from theory
- **Headline:** no
- **Evidence offered in the paper:** σJ/2π = 1.5 MHz ≪ κb/2π = 85 MHz
- **References cited for it:** [53]
- **Depends on:** A-05
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-8

## Group B: Photon swaps

### B-01
- **Text (verbatim):** "We activate the conversion of one, two, or four photons of a high-Q mode into a single photon of a lossy mode."
- **Location:** Abstract; Fig. 2c-e
- **Type:** observation
- **Tier:** 2, multi-photon swaps by dc bias, higher order than usual
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2c-e: absorption lines following ωJ = ±(nωa − ω)
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-9, P-10

### B-02
- **Text (verbatim):** "The separation 2g1 reaches 2g1 /2π ≈ 85 MHz."
- **Location:** Fig. 2a caption
- **Type:** quantity
- **Tier:** 1, avoided-crossing splitting
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2a
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-9

### B-03
- **Text (verbatim):** "yields a swap rate g1 c /2π = 4.8 MHz and a Josephson-frequency linewidth σJ /2π = 1.5 MHz."
- **Location:** p. 3; Fig. 2b
- **Type:** quantity
- **Tier:** 2, sets the calibration of g1 and the noise
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2b fit to Eq. (S7)
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-9, P-11

### B-04
- **Text (verbatim):** "This measured rate agrees both with the value"
- **Location:** p. 3
- **Type:** comparison
- **Tier:** 1, consistency check
- **Headline:** no
- **Evidence offered in the paper:** Formula sqrt(κbσJ/√(8π)) and design g1
- **Depends on:** B-03
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-9

### B-05
- **Text (verbatim):** "We find g1 /2π = 3 ± 1 MHz, g1 /2π = 6 ± 1 MHz"
- **Location:** Fig. S8 caption
- **Type:** quantity
- **Tier:** 2, independent check of g1 versus flux
- **Headline:** no
- **Evidence offered in the paper:** Fig. S8
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-9, P-14

### B-06
- **Text (verbatim):** "confirming the conversion of probe photons into 2 and 4 memory photons."
- **Location:** p. 3
- **Type:** interpretation
- **Tier:** 2, identification of higher-order process
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2d, 2e
- **Depends on:** B-01
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-10

### B-07
- **Text (verbatim):** "however, its effect on the buffer spectroscopy is masked by a bright 1-photon swap between the buffer and the 3/4-wavelength mode of the memory resonator"
- **Location:** p. 3
- **Type:** observation
- **Tier:** 1, explains an omitted order
- **Headline:** no
- **Evidence offered in the paper:** not shown
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-15

## Group C: Two-photon dissipation dynamics

### C-01
- **Text (verbatim):** "we observe that n̄(τ ) decays exponentially at the intrinsic one-photon rate κa = (3.1 ± 0.1 µs)−1"
- **Location:** p. 3; Fig. 3c
- **Type:** quantity
- **Tier:** 1, routine lifetime
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-2

### C-02
- **Text (verbatim):** "measurement for 2eV = h × 0.77 GHz, away from any resonant process"
- **Location:** Fig. 3 caption
- **Type:** method
- **Tier:** 1, choice of control point
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-6

### C-03
- **Text (verbatim):** "collapsing the coherent state toward the manifold spanned by |0⟩ and |1⟩ within about 50 ns"
- **Location:** p. 3
- **Type:** observation
- **Tier:** 1, time scale of the dynamics
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3b, 3c
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-7

### C-04
- **Text (verbatim):** "which fits the measured decay with an effective two-photon loss rate κ2 /2π = 0.48 MHz."
- **Location:** p. 4; Fig. 3c
- **Type:** quantity
- **Tier:** 2, headline rate, though not in abstract
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3c, Eq. (4)
- **Depends on:** C-05
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-2, P-7

### C-05
- **Text (verbatim):** "The single photon loss rate κa /2π = (1.1 µs)−1 is independently extracted from the evolution of the photon number parity"
- **Location:** p. 4; S VII B; Fig. 4b
- **Type:** quantity
- **Tier:** 2, input to all later fits
- **Headline:** no
- **Evidence offered in the paper:** Fit of W(0,τ) to the coherent-state expression
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-5

### C-06
- **Text (verbatim):** "they do not appear because strong dephasing induced by the coupling to a spurious mode discussed below prevents their appearance."
- **Location:** p. 4
- **Type:** interpretation
- **Tier:** 2, explains absence of a signature
- **Headline:** no
- **Evidence offered in the paper:** Fig. S15 model
- **Depends on:** D-05
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-8

### C-07
- **Text (verbatim):** "the fitting gives a maximum swap rate g2 max /2π = 18.2 ± 0.5 MHz."
- **Location:** p. 5; Fig. 4a; S VIII B
- **Type:** quantity
- **Tier:** 2, main device parameter
- **Headline:** no
- **Evidence offered in the paper:** Joint fit of 29 traces
- **Depends on:** C-05
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-2, P-11

### C-08
- **Text (verbatim):** "In this regime, the two amplitudes coincide and match the prediction computed from g2 max ."
- **Location:** p. 5; Fig. 4b
- **Type:** comparison
- **Tier:** 2, validates the simple dissipator
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4b
- **Depends on:** C-07, C-05
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-7, P-11

## Group D: Parasitic loss, dephasing and Kerr

### D-01
- **Text (verbatim):** "We attribute the extra loss rate κa to parasitic 1-photon swap between the memory and modes of the buffer line at ωa ± ωJ [55]."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, mechanism behind a main limitation
- **Headline:** no
- **Evidence offered in the paper:** EJ² slope in Fig. 4b; S VII C
- **Depends on:** C-05
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-5, P-12

### D-02
- **Text (verbatim):** "yields Re[Z(ωa ± ωJ )] = 1.8 Ω, which is consistent with our electromagnetic simulations [55]."
- **Location:** p. 5
- **Type:** comparison
- **Tier:** 1, consistency statement
- **Headline:** no
- **Evidence offered in the paper:** Fig. S11, S12
- **Depends on:** D-01
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-12

### D-03
- **Text (verbatim):** "We find that adding 3 periods to the filter should decrease the loss rate by at least 3 orders of magnitude"
- **Location:** p. 5; Fig. S12
- **Type:** model
- **Tier:** 2, basis for the outlook
- **Headline:** no
- **Evidence offered in the paper:** Fig. S12
- **Depends on:** D-01
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-12

### D-04
- **Text (verbatim):** "can be explained by the ac-Stark shift induced by the coupled modes of the environment when they are driven by the dc-voltage-biased SQUID."
- **Location:** p. 5
- **Type:** interpretation
- **Tier:** 2, mechanism of the dominant parasitic
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c and inset
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-8, P-12

### D-05
- **Text (verbatim):** "A perturbative model is able to reproduce the memory spectroscopy (Fig. 4c)."
- **Location:** p. 5
- **Type:** model
- **Tier:** 1, fit to spectroscopy
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-12

### D-06
- **Text (verbatim):** "At zero EJ , we measure an upper bound of K/2π < 3 kHz for the self-Kerr rate."
- **Location:** p. 5
- **Type:** quantity
- **Tier:** 2, baseline for the Kerr claim
- **Headline:** no
- **Evidence offered in the paper:** Table S1 method name only
- **Supplementary material:** fully needed; not available
- **Checklist items:** P-4

### D-07
- **Text (verbatim):** "shows that the self-Kerr rate does not visibly increase when EJ rises as expected for dc-voltage-biased junctions [55]."
- **Location:** p. 5; S VIII F
- **Type:** interpretation
- **Tier:** 2, test of the central advantage
- **Headline:** no
- **Evidence offered in the paper:** Fig. S16, one flux
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-4

### D-08
- **Text (verbatim):** "the first two splittings correspond to the single- and two-photon driving of a well-identified standing wave mode"
- **Location:** p. 5; Fig. 4c
- **Type:** interpretation
- **Tier:** 2, identification of a spurious mode
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4c, S IV B
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-12

## Group E: Significance and imported statements

### E-01
- **Text (verbatim):** "used it to engineer state-of-the-art single and two-photon loss rates for the memory"
- **Location:** Conclusion, p. 5
- **Type:** comparison
- **Tier:** 3, claims the best published performance
- **Headline:** yes
- **Evidence offered in the paper:** no comparison given
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-1, P-16

### E-02
- **Text (verbatim):** "We characterize the two-photon dissipation by Wigner tomography"
- **Location:** Abstract
- **Type:** method
- **Tier:** 2, main measurement
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 3, 4, S14, S15
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-2, P-7

### E-03
- **Text (verbatim):** "establishing dc-biased junctions as a resource for reservoir engineering"
- **Location:** Abstract
- **Type:** significance
- **Tier:** 2, new capability
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 2-4
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-7

### E-04
- **Text (verbatim):** "a viable route to cat-qubit stabilization"
- **Location:** Abstract; p. 2
- **Type:** significance
- **Tier:** 3, would need coherence-preserving stabilization
- **Headline:** yes
- **Evidence offered in the paper:** Outlook with proposed fixes
- **References cited for it:** [53]
- **Depends on:** A-01, D-04
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-13, P-16

### E-05
- **Text (verbatim):** "the ability of the dc-bias approach to reach high-order processes that are difficult to isolate with pumped couplers [37]."
- **Location:** p. 3
- **Type:** citation
- **Tier:** 1, background comparison
- **Headline:** no
- **Evidence offered in the paper:** ref. [37]
- **References cited for it:** [37]
- **Supplementary material:** partly needed; included in the PDF
- **Checklist items:** P-16

### E-06
- **Text (verbatim):** "the 2-to-1 photon conversion rate can be as large as g2 /2π ≈ 70 MHz."
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** refs. [50, 52]
- **References cited for it:** [50], [52]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### E-07
- **Text (verbatim):** "A different mechanism based on quasiparticle tunneling was shown to activate dissipation of packets of n photons at rates beyond 100 MHz in a lossy resonator [49]"
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** ref. [49]
- **References cited for it:** [49]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### E-08
- **Text (verbatim):** "Recent proposals [53, 54] have identified the Cooper pair tunneling approach as a way to generate multi-photon dissipation and eventually stabilize cat qubits"
- **Location:** p. 1
- **Type:** citation
- **Tier:** 1, background
- **Headline:** no
- **Evidence offered in the paper:** refs. [53, 54]
- **References cited for it:** [53], [54]
- **Supplementary material:** not needed
- **Checklist items:** P-16

### E-09
- **Text (verbatim):** "a dc-voltage bias is more easily scaled than a microwave drive."
- **Location:** p. 1
- **Type:** significance
- **Tier:** 2, practical advantage claimed
- **Headline:** no
- **Evidence offered in the paper:** asserted
- **Supplementary material:** not needed
- **Checklist items:** P-15

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Multi-photon dissipation – a key resource…" | A-01 (background half of the same argument) |
| Abstract 2: "Here we instead engineer it…" | A-01 |
| Abstract 3: "We activate the conversion…" | B-01 |
| Abstract 4: "We characterize the two-photon dissipation…" | E-02, E-03, E-04 |
| Conclusion 1: "we have demonstrated a circuit… state-of-the-art…" | E-01, B-01 |
| Conclusion 2: "The small nonlinearity inherited…" | D-07, E-04 |
| Conclusion 3: "Improving the bias circuitry would suppress…" | D-04, D-08 (proposal, not a result) |
| Conclusion 4: "A bias setup based on the dc-Josephson effect…" | A-05 (proposal) |
| Conclusion 5: "Finally, adding a two-photon drive…" | E-04 (proposal) |

## Reading list for Phase 4

[53], [37], [49], [50], [54], and, as benchmarks for E-01, Marquet et al. ([38]), Réglade et al. and Lescanne et al. ([25]).
