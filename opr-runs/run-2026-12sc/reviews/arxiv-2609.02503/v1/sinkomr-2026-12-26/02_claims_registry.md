# Claims registry

## Group A: Premise: conventional evaluation

### A-01
- **Text (verbatim):** "a population estimate that converges to the correct answer however badly neighboring photon-number peaks overlap, so a detector can be certified as accurate even though any single trial may be more likely wrong than right"
- **Location:** Abstract, p. 1; p. 5
- **Type:** method
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** yes
- **Evidence offered in the paper:** Argument on p. 5 (two linearly independent Gaussian components)
- **Supplementary material:** not needed
- **Checklist items:** P-10

### A-02
- **Text (verbatim):** "The error probability of this single-event judgment is bounded below by the overlap of the peaks themselves and is not reduced by collecting more events."
- **Location:** Introduction, p. 2
- **Type:** method
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Asserted; follows from decision theory
- **Supplementary material:** not needed

### A-03
- **Text (verbatim):** "conventional fidelity is defined as the overlap between measured data and a theoretical model that accounts for detection-efficiency loss alone; finite energy resolution – single-shot misidentification caused by the overlap of adjacent peaks – enters neither the reference model nor the evaluation procedure."
- **Location:** Introduction, p. 2
- **Type:** significance
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Asserted; no reference is given for the "conventional" definition
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group B: Framework and fidelity definition

### B-01
- **Text (verbatim):** "it is physically required by the causal structure of the measurement – efficiency loss occurs upstream of the detector, and the energy-resolved response is determined solely by the photon number m that actually reaches the detector."
- **Location:** Constructing the Single-Shot POVM, p. 8
- **Type:** model
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Argument, p. 8; stated assumption
- **Supplementary material:** not needed

### B-02
- **Text (verbatim):** "by composing a resolution-driven confusion matrix, built directly from a detector's continuous energy response, with its conventional (efficiency-only) POVM, keeping the two origins of error structurally separate"
- **Location:** Abstract, p. 1; Eq. (6), p. 7
- **Type:** method
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Eq. (6), Figs. 1-2; TES application p. 20
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-11

### B-03
- **Text (verbatim):** "recombining them into a single-shot fidelity that reports, directly, the probability of correctly heralding a given photon number."
- **Location:** Abstract, p. 1; Eq. (7), p. 9
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Eq. (7): F_k := Pss(k|k)
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-12

### B-04
- **Text (verbatim):** "The single-shot fidelity Fk defined here is numerically identical to the fidelity of the same conditional photon-number-state generation process"
- **Location:** Introduction, p. 3; Interim Summary, p. 16
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Asserted, citing [7]
- **References cited for it:** [7]
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-12

## Group C: Efficiency and resolution

### C-01
- **Text (verbatim):** "under ideal resolution, Fk = η k , and however close η is to unity, Fk falls off exponentially as k grows. Even at η = 0.99, Fk drops to about 0.85 by k = 16."
- **Location:** p. 9; Fig. 3a
- **Type:** model
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Eq. (3), Fig. 3a
- **Supplementary material:** not needed

### C-02
- **Text (verbatim):** "σn grows gently (nearly linearly) with n, while the peak spacing µn+1 −µn itself also shrinks slightly"
- **Location:** p. 9-10
- **Type:** observation
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** no
- **Evidence offered in the paper:** "real TES calibration data", not shown
- **References cited for it:** [37]
- **Supplementary material:** not needed
- **Checklist items:** P-1

### C-03
- **Text (verbatim):** "degradation from resolution alone is of the same order of magnitude as degradation from detection efficiency alone."
- **Location:** p. 10; Fig. 3
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3a,b
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6

### C-04
- **Text (verbatim):** "resolution-driven degradation is never negligible in size, and leaving it unaddressed prevents reaching fidelities above roughly 90 %."
- **Location:** p. 10
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Cites Fig. 3
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-6

## Group D: Accept region

### D-01
- **Text (verbatim):** "The output value x observed for this event is statistically identical to the output-value distribution of an event in which truly k−1 photons were incident and detected without loss; nothing in x retains any trace that this event was originally k photons."
- **Location:** p. 12
- **Type:** model
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** yes
- **Evidence offered in the paper:** Argument under the factorisation of p. 8
- **Depends on:** B-01
- **Supplementary material:** not needed
- **Checklist items:** P-9

### D-02
- **Text (verbatim):** "resolution-driven misidentification can be converted into a heralded erasure by narrowing the accept region, trading generation rate for confidence."
- **Location:** Abstract, p. 1; Eqs. (8)-(12)
- **Type:** method
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** yes
- **Evidence offered in the paper:** Eqs. (8)-(12), Fig. 4
- **References cited for it:** [9-12], [13-15]
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-13

### D-03
- **Text (verbatim):** "In the calibrated model where σn grows with n, the next-lower neighboring peak (n − 1) is always narrower than peak n itself, so raising τ too far causes the accept region on that side to vanish entirely at a finite τ ∗"
- **Location:** pp. 13-14
- **Type:** model
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Asserted
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-04
- **Text (verbatim):** "any event that fails this condition against every neighboring candidate is rejected."
- **Location:** p. 12
- **Type:** method
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Text under Eq. (8)
- **Supplementary material:** not needed
- **Checklist items:** P-13

### D-05
- **Text (verbatim):** "Cn (τ ) = Rn,n (τ ) , (12) Yn (τ ) which represents the quality of output an application actually receives"
- **Location:** p. 13
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Eq. (12)
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-06
- **Text (verbatim):** "gives the number of confident reports of photon number n per unit time, the confident generation rate, Γn (τ ) = Rtrial × Yn (τ )"
- **Location:** p. 14, Eq. (13)
- **Type:** model
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Eq. (13)
- **Supplementary material:** not needed
- **Checklist items:** P-12

### D-07
- **Text (verbatim):** "Each curve terminates at the optimum point τ ∗ beyond which raising τ no longer helps (star)."
- **Location:** Fig. 5 caption, p. 15
- **Type:** method
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5
- **Supplementary material:** not needed
- **Checklist items:** P-7

## Group E: DV and CV requirements

### E-01
- **Text (verbatim):** "At n = 4, a resolution of FWHM1 ≲ 0.4 eV suffices to reach F4 = 0.99 as long as η ≳ 99.8 %."
- **Location:** p. 17; Fig. 6a
- **Type:** model
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6a
- **Depends on:** C-02
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-02
- **Text (verbatim):** "reaching the same F16 = 0.99 requires simultaneously FWHM1 ≲ 0.2 eV and η ≳ 99.9 %"
- **Location:** p. 17-18; Fig. 6b
- **Type:** model
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6b
- **Supplementary material:** not needed
- **Checklist items:** P-6

### E-03
- **Text (verbatim):** "DV architectures relax the requirement on resolution once detection efficiency is secured, whereas CV architectures require both detection efficiency and resolution to be simultaneously excellent"
- **Location:** p. 17
- **Type:** interpretation
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6
- **References cited for it:** [16-19]
- **Supplementary material:** not needed

## Group F: Cross-detector evaluation

### F-01
- **Text (verbatim):** "Fk falls from F1 = 94.2 % to F16 = 76.1 %"
- **Location:** p. 20; Fig. 7
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7 points only
- **References cited for it:** [37]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-2, P-3, P-4, P-5

### F-02
- **Text (verbatim):** "it dips to 74.5 % at k = 15 before recovering, a fluctuation we attribute to statistical scatter in the real calibration data rather than to any physical mechanism."
- **Location:** p. 20
- **Type:** interpretation
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Asserted
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-3

### F-03
- **Text (verbatim):** "the efficiency-only ceiling at the same η = 99 % is η 16 ≈ 85.1 %, so resolution alone accounts for roughly 9 percentage points of additional fidelity loss at k = 16"
- **Location:** p. 20
- **Type:** quantity
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Subtraction 85.1 - 76.1
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-11

### F-04
- **Text (verbatim):** "Ding et al. report a multiplexed SNSPD with detection efficiency 98 % and M = 32 [31]."
- **Location:** p. 19
- **Type:** citation
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Citation
- **References cited for it:** [31]
- **Supplementary material:** not needed
- **Checklist items:** P-8

### F-05
- **Text (verbatim):** "97.5 % at one photon, approximately 87 % at two photons, 73 % at three photons, and 40 % at four photons"
- **Location:** p. 19
- **Type:** citation
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Citation
- **References cited for it:** [31]
- **Supplementary material:** not needed

### F-06
- **Text (verbatim):** "The inability of the multiplexed SNSPD to reach the high-photon-number regime traces to an unrecoverable theoretical ceiling set by detection efficiency alone"
- **Location:** Conclusion, p. 24
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** pp. 19, 22
- **References cited for it:** [31]
- **Depends on:** F-04
- **Supplementary material:** not needed
- **Checklist items:** P-11

### F-07
- **Text (verbatim):** "this reconstruction uses only the count of events within each fixed threshold region, not the continuous shape of the underlying response distribution – the same simplification that, in a separate part of their analysis, Schapeler et al. find “significantly underestimates” misidentification"
- **Location:** pp. 19-20
- **Type:** citation
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Citation
- **References cited for it:** [33]
- **Supplementary material:** not needed

### F-08
- **Text (verbatim):** "the rising-edge-timing SNSPD's inability to do so, while currently limited by peak overlap, is amenable to quantitative improvement through adjustment of the accept region, as we demonstrated using real data."
- **Location:** Conclusion, p. 24; p. 20
- **Type:** interpretation
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7 triangles, k = 1-3
- **References cited for it:** [33]
- **Depends on:** D-02
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-14

### F-09
- **Text (verbatim):** "narrowing the decision region for one-photon events – at the cost of 6 % of the yield – improves the misidentification probability roughly 14-fold, from 0.14 % to 0.01 % [33]."
- **Location:** p. 21
- **Type:** citation
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Citation
- **References cited for it:** [33]
- **Supplementary material:** not needed

### F-10
- **Text (verbatim):** "This improvement, from baseline to the level reached after sacrificing yield, independently confirmed for two architecturally distinct detectors – the TES and the rising-edge-timing SNSPD"
- **Location:** p. 21; also p. 22; Fig. 7
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7 solid against open markers
- **References cited for it:** [33]
- **Depends on:** B-02, D-02
- **Supplementary material:** not needed
- **Checklist items:** P-10, P-14

### F-11
- **Text (verbatim):** "at n = 1 the misidentification probability of 1.61 % at τ = 1 (no rejection) – i.e., the resolution-driven component of F1 = 94.2 % above – improves roughly 16-fold, to 0.10 %, at the cost of 14.9 % of the yield."
- **Location:** p. 21
- **Type:** model
- **Tier:** 1, standard model, citation or arithmetic
- **Headline:** no
- **Evidence offered in the paper:** Calculated from unshown fits
- **Depends on:** F-01
- **Supplementary material:** not needed
- **Checklist items:** P-1, P-13

### F-12
- **Text (verbatim):** "at the single-photon point k = 1 the multiplexed SNSPD (measured value 97.5 %) slightly exceeds our TES (measured value 94.2 %), with the rising-edge-timing SNSPD (measured value 87.1 %) close behind."
- **Location:** Summary, p. 21
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **References cited for it:** [31], [33]
- **Depends on:** F-01, F-05
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-5, P-10

### F-13
- **Text (verbatim):** "which detector is preferable switches sharply between the low-photon-number regime demanded by DV architectures and the high-photon-number regime demanded by CV architectures."
- **Location:** Conclusion, p. 24; p. 22
- **Type:** comparison
- **Tier:** 2, new result within an established framework
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 7
- **Depends on:** F-12
- **Supplementary material:** not needed
- **Checklist items:** P-7, P-10

## Group G: Novelty and generality

### G-01
- **Text (verbatim):** "it also puts energy-resolving detectors such as transition-edge sensors – whose efficiency and resolution contributions have not previously been disentangled – on equal footing with multiplexed click-based detectors for the first time."
- **Location:** Abstract, p. 1
- **Type:** significance
- **Tier:** 3, claim of priority
- **Headline:** yes
- **Evidence offered in the paper:** Asserted; no literature search or comparison shown
- **Supplementary material:** not needed
- **Checklist items:** P-8

### G-02
- **Text (verbatim):** "it applies wherever a detector's output retains any gradient of confidence about the true photon number."
- **Location:** Conclusion, p. 24
- **Type:** significance
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Three examples, built in three different ways
- **Supplementary material:** not needed
- **Checklist items:** P-10

### G-03
- **Text (verbatim):** "A detector based on multiplexing many on/off elements (an MSPD), by contrast, has already compressed its determination into a single integer, and this room for rejection is absent in principle."
- **Location:** p. 14
- **Type:** model
- **Tier:** 2, new result within an established framework
- **Headline:** no
- **Evidence offered in the paper:** Argument about collisions
- **References cited for it:** [31]
- **Supplementary material:** not needed
- **Checklist items:** P-9

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "Photon-number-resolving (PNR) detectors are central…" | A-03, E-03 (context sentence) |
| Abstract 2: "Yet the fidelity conventionally reported…" | A-01, A-03 |
| Abstract 3: "We close this gap by composing…" | B-02, B-03 |
| Abstract 4: "This separation exposes a stark asymmetry…" | D-01, D-02 |
| Abstract 5: "Because the resulting fidelity is defined identically…" | G-01 |
| Abstract 6: "Applying the framework to real calibration data…" | F-01, F-12, F-13 |
| Abstract 7: "Presupposing neither a detector principle…" | G-02 |
| Conclusion: "This work identifies a gap…" | A-03, B-02, B-03 |
| Conclusion: asymmetry, hard and soft limits | D-01, D-02 |
| Conclusion: "which detector is preferable switches sharply…" | F-13 |
| Conclusion: MSPD ceiling; SNSPD accept region | F-06, F-08, F-10 |
| Conclusion: "This framework presupposes neither…" | G-02 |
| Conclusion: "We plan to extend…" (plan, no claim) | none needed (statement of future work) |

## Reading list

[7], [31], [33], [37], [6], [19], [13], [15], [17], and two works the paper does not cite (Humphreys et al. 2015; Jonsson and Bjork 2019).
