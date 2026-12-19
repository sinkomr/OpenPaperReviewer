# Phase 2: Claims registry

Quotes are taken from the `pdftotext` extraction of the PDF, so subscripts and spacing follow that extraction (for example "Ea /kB"). Checklist item numbers refer to `01_checklist_and_references.md`. No supplementary material exists, so every entry's supplementary line is "not needed".

## Group A: Samples and structure

### A-01
- **Text (verbatim):** "yielding an average ratio of Fe:Ni:Ga:Te = 26:23.2:16.7:34.1, consistent with the nominal stoichiometry of (Fe1−x Nix )3 GaTe2 , x = 0.45 ± 0.02"
- **Location:** Sec. II, p. 3; Fig. 1(a)
- **Type:** quantity
- **Tier:** 1: routine EDXS composition
- **Headline:** no
- **Evidence offered in the paper:** EDXS spectrum and table, Fig. 1(a); "a few randomly selected crystals"
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-16, P-17, P-20

### A-02
- **Text (verbatim):** "indicates a homogeneous distribution of Fe, Ni, Ga and Te throughout the crystal"
- **Location:** Sec. II, p. 3; Fig. 1(b)
- **Type:** observation
- **Tier:** 1: routine mapping claim
- **Headline:** no
- **Evidence offered in the paper:** EDXS elemental maps with 10 µm scale bars, Fig. 1(b)
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-18

### A-03
- **Text (verbatim):** "Only sharp (00l) diffraction peaks were observed, indicating that the crystals are oriented along the c-axis"
- **Location:** Sec. II, p. 3; Fig. 1(c)
- **Type:** observation
- **Tier:** 1: routine XRD
- **Headline:** no
- **Evidence offered in the paper:** out-of-plane XRD pattern, Fig. 1(c)
- **Supplementary material:** not needed
- **Checklist items:** P-18

### A-04
- **Text (verbatim):** "To further confirm the single-crystalline nature, x-ray diffraction (XRD) measurements were performed"
- **Location:** Sec. II, p. 3
- **Type:** method
- **Tier:** 1: routine
- **Headline:** no
- **Evidence offered in the paper:** the same out-of-plane XRD pattern, Fig. 1(c)
- **Depends on:** A-03
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-20

### A-05
- **Text (verbatim):** "Ni atoms are likely to be distributed over the Ni3 and Fe2 sites, with a possible contribution from the Fe1 site"
- **Location:** Sec. III.A, p. 3; Fig. 1(d)
- **Type:** citation
- **Tier:** 1: hedged structural statement taken from earlier work
- **Headline:** no
- **Evidence offered in the paper:** no measurement of its own; it follows "Previous studies on Ni-doped Fe3GaTe2"
- **References cited for it:** [37]
- **Supplementary material:** not needed
- **Checklist items:** P-8

## Group B: dc magnetization and Curie-Weiss analysis

### B-01
- **Text (verbatim):** "Both curves show a maximum around 45.5 K, below which they show a downfall and bifurcate from each other."
- **Location:** Sec. III.B, p. 3; Fig. 2
- **Type:** observation
- **Tier:** 1: routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 2 (ZFC and FC at 50 Oe)
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-30

### B-02
- **Text (verbatim):** "exhibits a small hysteresis with no indication of saturation up to 5 Tesla"
- **Location:** Sec. III.B, p. 3; Fig. 2 upper inset
- **Type:** observation
- **Tier:** 1: routine
- **Headline:** no
- **Evidence offered in the paper:** M(H) at 5 K, Fig. 2 upper inset
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-30

### B-03
- **Text (verbatim):** "indicates the possible existence of a spin-glass-like phase in Ni0.45 FGT with a spin-freezing temperature Tf ≃45.5 K"
- **Location:** Sec. III.B, p. 3; Abstract
- **Type:** interpretation
- **Tier:** 1: hedged ("possible"), routine low-field ZFC/FC reading
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 2
- **References cited for it:** [38]
- **Depends on:** B-01, B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-8, P-30

### B-04
- **Text (verbatim):** "C=3.402(3) emu mol−1 Oe−1 K and θCW =78.60(8) K"
- **Location:** Sec. III.B, p. 4; Fig. 2 lower inset
- **Type:** quantity
- **Tier:** 1: routine fit
- **Headline:** no
- **Evidence offered in the paper:** modified Curie-Weiss fit, Fig. 2 lower inset; fit range not stated
- **References cited for it:** [39]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-17

### B-05
- **Text (verbatim):** "The underlying magnetic interaction in this compound is found to be ferromagnetic."
- **Location:** Conclusion, p. 9; Sec. III.B, p. 4 ("suggests")
- **Type:** interpretation
- **Tier:** 1: routine reading of the sign of θCW
- **Headline:** no
- **Evidence offered in the paper:** sign of θCW, B-04
- **Depends on:** B-04
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-14

## Group C: ac susceptibility and dynamic scaling

### C-01
- **Text (verbatim):** "gradually shifts to higher temperature side with increase in frequency, i.e., Tf increases with f"
- **Location:** Sec. III.C, p. 4; Fig. 3(a)
- **Type:** observation
- **Tier:** 1: routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a), seven frequencies
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-24

### C-02
- **Text (verbatim):** "Such a frequency-dependent peak shift indicates the presence of a spin-glass state in Ni0.45 FGT."
- **Location:** Sec. III.C, p. 4
- **Type:** interpretation
- **Tier:** 1: standard inference in the field
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3(a)
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13, P-25

### C-03
- **Text (verbatim):** "relative shift of the freezing temperature δTf per decade of frequency in ac susceptibility is estimated to be 0.0072"
- **Location:** Abstract; Sec. III.C, p. 4; Eq. 1
- **Type:** quantity
- **Tier:** 1: routine
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(a), Eq. 1 with f1 = 1 Hz, f2 = 999 Hz
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-23, P-24

### C-04
- **Text (verbatim):** "Mydosh parameter δTf is found to be 0.0072, which is comparable to the values reported for canonical spin glasses such as AuMn (δTf =0.0045), CuMn (δTf =0.005), AgMn (δTf =0.006) and AuFe (δTf =0.01) [40–42]"
- **Location:** Sec. III.C, p. 4
- **Type:** comparison
- **Tier:** 1: routine comparison to tabulated values
- **Headline:** no
- **Evidence offered in the paper:** values quoted from [40]–[42]
- **References cited for it:** [40], [41], [42]
- **Depends on:** C-03
- **Supplementary material:** not needed
- **Checklist items:** P-25

### C-05
- **Text (verbatim):** "the τ0 and zν are obtained to be 2×10−13 s and 8.1 respectively"
- **Location:** Abstract; Sec. III.C, p. 4; Fig. 3(b); Eq. 2
- **Type:** quantity
- **Tier:** 2: a derived pair of fit parameters used to classify the material
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(b), linear fit of log τ against log t; TSG, uncertainties and fit method not given
- **References cited for it:** [41], [43]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-9, P-11, P-15, P-17, P-23, P-24

### C-06
- **Text (verbatim):** "generally zν lies between 4-12, while the τ0 is of the order of 10−12 -10−13 s for canonical spin glass and 10−7 -10−10 s for cluster glass systems [19, 44–47]"
- **Location:** Sec. III.C, p. 4
- **Type:** citation
- **Tier:** 1: standard ranges in the field
- **Headline:** no
- **Evidence offered in the paper:** citations only
- **References cited for it:** [19], [44], [45], [46], [47]
- **Supplementary material:** not needed
- **Checklist items:** P-25

### C-07
- **Text (verbatim):** "The obtained values of these characteristic parameters lie well within the range associated with a canonical spin glass."
- **Location:** Abstract; Sec. III.C, p. 4
- **Type:** comparison
- **Tier:** 2: the comparison that carries the classification
- **Headline:** no
- **Evidence offered in the paper:** C-03 to C-10
- **Depends on:** C-03, C-05, C-06, C-08, C-09, C-10
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8, P-14, P-25

### C-08
- **Text (verbatim):** "yields Ea /kB = 81 K and T0 = 43 K"
- **Location:** Abstract; Sec. III.C, p. 4; Fig. 3(c); Eqs. 3-4
- **Type:** quantity
- **Tier:** 2: a derived pair of fit parameters used to classify the material
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3(c), linear fit of Tf against 1/log(f0/f); f0, uncertainties and fit method not given
- **References cited for it:** [48]
- **Depends on:** C-01
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-9, P-11, P-23, P-24

### C-09
- **Text (verbatim):** "Ea /kB T0 is estimated to be 1.88, which again lies around the range 2-3, expected for canonical spin glasses [51, 52]"
- **Location:** Abstract (value); Sec. III.C, p. 4
- **Type:** comparison
- **Tier:** 1: routine comparison to a quoted range
- **Headline:** no
- **Evidence offered in the paper:** C-08
- **References cited for it:** [51], [52]
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-16, P-25

### C-10
- **Text (verbatim):** "α is obtained to be 0.055, which lies well within the expected range for spin glass systems [49, 50]"
- **Location:** Sec. III.C, p. 4
- **Type:** comparison
- **Tier:** 1: routine
- **Headline:** no
- **Evidence offered in the paper:** C-08 and Tf = 45.5 K
- **References cited for it:** [49], [50]
- **Depends on:** C-08
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17, P-25

## Group D: Relaxation, aging and power-law exponent

### D-01
- **Text (verbatim):** "Prominent step-like features at these halting temperatures are observed in Mstop ZF C"
- **Location:** Sec. III.D.1, p. 5; Fig. 4
- **Type:** observation
- **Tier:** 1: routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Supplementary material:** not needed
- **Checklist items:** P-18

### D-02
- **Text (verbatim):** "showing the time evolution and glassy dynamics of this system below Tf"
- **Location:** Sec. III.D.1, p. 5
- **Type:** interpretation
- **Tier:** 1: routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 4
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13

### D-03
- **Text (verbatim):** "The fitting yields M0 =0.045 and 0.047 emu/g, Mg =0.002 and 0.002 emu/g, τ =2797 and 3411 s, β=0.35 and 0.354 for tW =100 and 5000 s respectively."
- **Location:** Sec. III.D.2, p. 5; Fig. 5(a); Eq. 5
- **Type:** quantity
- **Tier:** 1: routine stretched-exponential fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 5(a); no uncertainties
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-11, P-18

### D-04
- **Text (verbatim):** "The stretching parameter β values match well with those reported for glassy systems [53, 54]."
- **Location:** Sec. III.D.2, p. 5
- **Type:** comparison
- **Tier:** 1: routine
- **Headline:** no
- **Evidence offered in the paper:** D-03, citations
- **References cited for it:** [53], [54]
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-25

### D-05
- **Text (verbatim):** "This denotes that the system is in non-equillibrium state, which continuously ages below the freezing temperature and retains a memory of the waiting time."
- **Location:** Sec. III.D.2, p. 6; Fig. 5(b); Conclusion, p. 9 ("aging phenomena")
- **Type:** interpretation
- **Tier:** 2: aging is a standard property that a careful paper shows with several waiting times
- **Headline:** no
- **Evidence offered in the paper:** S(t) from one ZFC relaxation, tw = 3000 s, maximum at 3000 s, Fig. 5(b); fits for tw = 100 and 5000 s, Fig. 5(a)
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-9, P-18, P-21, P-26

### D-06
- **Text (verbatim):** "the value of n is obtained to be 0.86, 0.865 and 0.853 respectively"
- **Location:** Sec. III.D.3, p. 6; Fig. 6; Eq. 6
- **Type:** quantity
- **Tier:** 1: routine power-law fit
- **Headline:** no
- **Evidence offered in the paper:** Fig. 6; TRM at 5, 10, 15 K and 50 Oe; no uncertainties
- **References cited for it:** [55]
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-9, P-11

### D-07
- **Text (verbatim):** "The analysis implies that n is almost independent of the measuring temperature and applied field."
- **Location:** Sec. III.D.3, p. 6; Fig. 6
- **Type:** observation
- **Tier:** 1: routine
- **Headline:** no
- **Evidence offered in the paper:** D-06, 25 Oe and 50 Oe at 10 K
- **Depends on:** D-06
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-21

### D-08
- **Text (verbatim):** "This is a signature of a canonical spin glass, in contrast to cluster spin glass , where n changes with changing the temperature and field [56]."
- **Location:** Sec. III.D.3, p. 6
- **Type:** interpretation
- **Tier:** 2: a classification test, new use of a nanoparticle-model exponent
- **Headline:** no
- **Evidence offered in the paper:** D-07; citation [56]
- **References cited for it:** [56], [55]
- **Depends on:** D-07
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-13, P-25, P-29

## Group E: Memory effects and temperature cycling

### E-01
- **Text (verbatim):** "This clearly indicates that Mmem F CW remembers the previous magnetic history [54, 57] and provides strong evidence of a prominent memory effect in this system."
- **Location:** Sec. III.D.4, p. 7; Fig. 7
- **Type:** observation
- **Tier:** 1: routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 7
- **References cited for it:** [54], [57]
- **Supplementary material:** not needed
- **Checklist items:** P-18

### E-02
- **Text (verbatim):** "shows a characteristic memory dip at the halting temperatures 10 and 25 K"
- **Location:** Sec. III.D.4, p. 7; Fig. 8
- **Type:** observation
- **Tier:** 1: routine protocol
- **Headline:** no
- **Evidence offered in the paper:** Fig. 8 (M_mem, M_ref and ΔM)
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-21, P-23, P-27

### E-03
- **Text (verbatim):** "both the FC and ZFC magnetizations attain the nearly same value, which it had just before the cooling"
- **Location:** Sec. III.D.4, p. 9; Figs. 9, 10
- **Type:** observation
- **Tier:** 1: routine
- **Headline:** no
- **Evidence offered in the paper:** Figs. 9(a)-(b), 10(a)-(b), single temperature 20 K, ΔT = −10 K
- **Supplementary material:** not needed
- **Checklist items:** P-18, P-19

### E-04
- **Text (verbatim):** "the memory effect in this material is quite robust below the freezing temperature"
- **Location:** Sec. III.D.4, p. 9; Fig. 10
- **Type:** interpretation
- **Tier:** 1: routine
- **Headline:** no
- **Evidence offered in the paper:** Figs. 9, 10, one temperature (20 K) and one ΔT (−10 K)
- **Depends on:** E-03
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### E-05
- **Text (verbatim):** "there is no memory effect in this compound with intermediate heating protocol"
- **Location:** Sec. III.D.4, p. 9; Fig. 11
- **Type:** observation
- **Tier:** 1: routine
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11, one temperature (20 K) and one ΔT (+10 K)
- **Supplementary material:** not needed
- **Checklist items:** P-18

### E-06
- **Text (verbatim):** "the intermediate heating rejuvenates the magnetic relaxation"
- **Location:** Sec. III.D.4, p. 9; Fig. 11
- **Type:** interpretation
- **Tier:** 2: a specific dynamical interpretation (rejuvenation, a restart of aging) within the standard framework
- **Headline:** no
- **Evidence offered in the paper:** Fig. 11 only
- **Depends on:** E-05
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-13, P-28

## Group F: Interpretation, classification and significance

### F-01
- **Text (verbatim):** "we establish the van der Waals magnet (Fe0.55 Ni0.45 )3 GaTe2 as a canonical spin glass system from comprehensive dc magnetization and ac susceptibility measurements"
- **Location:** Abstract; Sec. I, p. 2; Sec. III.C, p. 4; Conclusion, p. 9
- **Type:** interpretation
- **Tier:** 2: classification inside the established framework, which separates canonical from cluster glasses
- **Headline:** yes
- **Evidence offered in the paper:** C-03 to C-10, D-07 to D-08, B-05
- **Depends on:** B-03, C-02, C-03, C-05, C-07, C-08, C-09, D-07, D-08
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12, P-13, P-14, P-25

### F-02
- **Text (verbatim):** "The detailed non-equilibrium dynamics study, involving the magnetic relaxation and memory effect, further confirms the glassy behavior."
- **Location:** Abstract; Conclusion, p. 9
- **Type:** interpretation
- **Tier:** 1: "glassy behaviour" (slow, history-dependent dynamics) is a routine reading of such data
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 4 to 11
- **Depends on:** D-01, D-03, E-01, E-02, E-03
- **Supplementary material:** not needed
- **Checklist items:** P-13, P-14

### F-03
- **Text (verbatim):** "The memory effect in zero-field-cooled magnetization establishes that the glassy state arises from the cooperative spin-spin interaction and not from superparamagnetism."
- **Location:** Abstract; Sec. I, p. 2; Conclusion, p. 9; Sec. III.D.4, p. 7
- **Type:** interpretation
- **Tier:** 2: new result inside the framework; it excludes the main ordinary alternative
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 8; citation [58]
- **References cited for it:** [58]
- **Depends on:** E-02
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12, P-13, P-14, P-27

### F-04
- **Text (verbatim):** "The asymmetric response of magnetic relaxation with respect to negative and positive temperature cycle favors the hierarchical model of memory effects over the droplet model."
- **Location:** Abstract; Sec. I, p. 2; Sec. III.D.4, p. 9; Conclusion, p. 9
- **Type:** interpretation
- **Tier:** 3: takes a side in an open question about spin-glass models, from one sample, one temperature and one ΔT per sign
- **Headline:** yes
- **Evidence offered in the paper:** Figs. 9 to 11; protocol of [63]
- **References cited for it:** [59], [60], [61], [62], [63]
- **Depends on:** E-03, E-05, E-06, F-05
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12, P-13, P-28

### F-05
- **Text (verbatim):** "In the droplet model, the original spin configuration is restored when the system is cooled back to its initial temperature after a temporary heating"
- **Location:** Sec. III.D.4, p. 7
- **Type:** citation
- **Tier:** 2: statement of what a model predicts, on which F-04 rests
- **Headline:** no
- **Evidence offered in the paper:** citations only
- **References cited for it:** [59], [60]
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-28

## Group G: Context and novelty

### G-01
- **Text (verbatim):** "The glassy behavior in the doped (Nix Fe1−x )3 GaTe2 compound has so far been identified only from the frequency-dependent shift of ac susceptibility peak."
- **Location:** Sec. I, p. 2
- **Type:** significance
- **Tier:** 1: statement about the prior literature
- **Headline:** no
- **Evidence offered in the paper:** citation [35] stated earlier in the paragraph
- **References cited for it:** [35]
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

Abstract sentences are numbered in order.

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "We demonstrate the canonical spin-glass behavior…" | F-01, B-03 |
| Abstract 2: "The temperature-dependent dc magnetization exhibits…" | B-01, C-01, C-02 |
| Abstract 3: "The relative shift of the freezing temperature…" | C-03, C-04 |
| Abstract 4: "Dynamic scaling analysis of the frequency-dependent…" | C-05, C-08, C-09 |
| Abstract 5: "The obtained values of these characteristic parameters…" | C-07, C-06 |
| Abstract 6: "The detailed non-equilibrium dynamics study…" | F-02, D-01, D-03, D-05, E-01, E-02 |
| Abstract 7: "The memory effect in zero-field-cooled magnetization…" | F-03, E-02 |
| Abstract 8: "The asymmetric response of magnetic relaxation…" | F-04, E-03, E-05, E-06, F-05 |
| Conclusion 1: "We report the detailed structural and magnetic characterization…" | A-01 to A-05, B-01 to B-04 |
| Conclusion 2: "The underlying magnetic interaction…ferromagnetic." | B-05 |
| Conclusion 3: "The irreversibility observed in dc magnetization…" | B-01, B-03, C-02 |
| Conclusion 4: "Further, the relative shift in freezing temperature…" | F-01, C-03 to C-10 |
| Conclusion 5: "The non-equilibrium dynamics studies via magnetic relaxation…" | F-02, D-05, E-01 to E-04 |
| Conclusion 6: "The presence of memory effect in ZFC magnetization…" | F-03 |
| Conclusion 7: "The asymmetric magnetic relaxation response…" | F-04 |
| Introduction: "Interestingly Parkin et al. … glassy behavior in the doped (Nix Fe1−x)3GaTe2 … unexplored" | G-01 |
| Sec. III.D.2: "In spin glass systems, due to the aging phenomena…" | D-05 |

## Reading list for Phase 4

High priority from Phase 1: [58], [63], [62], [56], [40]–[42]. Main outside support for a headline or tier-3 claim: [58] (F-03), [63] and [62] (F-04), [56] (D-08). Added because a Major or Critical verdict now rests on them: Jönsson, Yoshino and Nordblad (arXiv:cond-mat/0203444); Sasaki et al., Comment (arXiv:cond-mat/0311264); Zheng and Zhang (arXiv:cond-mat/0403368); Vincent et al. (arXiv:cond-mat/9607224). Also read: [37] (A-05).
