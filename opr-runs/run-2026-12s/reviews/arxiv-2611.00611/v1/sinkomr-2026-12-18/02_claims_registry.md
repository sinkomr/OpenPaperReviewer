# Phase 2: Claims registry

Paper: arXiv:2611.00611v1, "SeriesXRD". Pages are PDF pages. 27 claims in six groups. Tier 3 (exceptional) is not used: the paper claims a software workflow and its validation on one dataset, not a result that would change accepted understanding.

## Group A: Workflow design and method claims

### A-01
- **Text (verbatim):** "The program suppresses azimuthally localized diamond scattering, subtracts background, fits and tracks reflections between frames, matches known phases using pressure-dependent lattice parameters, subtracts confidently assigned contributions, and groups persistent unexplained reflections for follow-up as candidate sample-associated or unknown-phase features."
- **Location:** Abstract (p. 1); Sec. 2 (pp. 2–6); Fig. 1 (p. 3)
- **Type:** method
- **Tier:** 1, a description of what the software does, with standard components (pyFAI, SNIP, pseudo-Voigt, Birch–Murnaghan)
- **Headline:** yes
- **Evidence offered in the paper:** the description in Sec. 2, Fig. 1 (schematic), Fig. 2 (channel separation), Fig. 4 (outputs)
- **References cited for it:** [1], [4], [5], [6], [7]
- **Supplementary material:** partly needed; the repository (not reachable) holds the code and parameters
- **Checklist items:** P-2, P-9, P-28

### A-02
- **Text (verbatim):** "Their difference, … provides a measure of azimuthally localized scattering."
- **Location:** Sec. 2.1, Eq. (1) (p. 3)
- **Type:** method
- **Tier:** 1, a definition applied to two integrated channels
- **Headline:** no
- **Evidence offered in the paper:** Eq. (1); Fig. 2 (m, r, s for one frame)
- **Supplementary material:** not needed
- **Checklist items:** P-9, P-18

### A-03
- **Text (verbatim):** "the program also compares the mean and spot-suppressed channels and can revert to a less aggressive channel when suppression removes substantial sample intensity."
- **Location:** Sec. 2.1 (pp. 3–4); Sec. 4 (p. 9: "SeriesXRD tests for this failure mode and can switch fitting channels")
- **Type:** method
- **Tier:** 2, protects against the main way the diamond-suppression step could remove sample signal
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; no test case, no criterion, no record of whether it triggered in the UOTe series
- **Supplementary material:** partly needed; not available
- **Checklist items:** P-8, P-9, P-11

### A-04
- **Text (verbatim):** "This series-resolved treatment both reduces missed detections and provides the trajectories needed to distinguish persistent sample reflections from isolated artifacts."
- **Location:** Sec. 2.2 (p. 4)
- **Type:** comparison
- **Tier:** 2, a performance comparison with frame-by-frame fitting
- **Headline:** no
- **Evidence offered in the paper:** asserted without evidence; no frame-by-frame run is shown or counted for comparison
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-25

### A-05
- **Text (verbatim):** "Additional synthetic and labelled-pattern benchmarks of the ranker are provided with the software and Supplementary Material."
- **Location:** Sec. 2.3 (p. 5)
- **Type:** method
- **Tier:** 1, a pointer to benchmarks of an optional acceleration step
- **Headline:** no
- **Evidence offered in the paper:** points to the software and a Supplementary Material that was not supplied
- **Supplementary material:** fully needed; not available (no ancillary files on arXiv; repository host not reachable)
- **Checklist items:** P-1, P-2

## Group B: Dataset and experimental setup

### B-01
- **Text (verbatim):** "The end-to-end test comprises 1288 detector frames collected at the Advanced Photon Source with wavelength λ = 0.3066 Å. The series spans 22 pressures from 3.5 to 50.7 GPa and 56 spatial positions in the sample chamber."
- **Location:** Sec. 3.1 (p. 6); Abstract (p. 1)
- **Type:** observation
- **Tier:** 1, a description of the measurement
- **Headline:** no
- **Evidence offered in the paper:** stated only; Fig. 3 (p. 7) and Fig. 4b (p. 8) show pressures
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17

### B-02
- **Text (verbatim):** "Pressure was measured independently by ruby fluorescence and carried into the analysis as frame metadata."
- **Location:** Sec. 3.1 (p. 6)
- **Type:** method
- **Tier:** 1, standard practice
- **Headline:** no
- **Evidence offered in the paper:** stated only; the ruby scale and uncertainty are not given
- **Supplementary material:** not needed
- **Checklist items:** P-5, P-23

### B-03
- **Text (verbatim):** "The present count is approximately 48 of 1288 frames, or about 4%."
- **Location:** Sec. 3.1 (p. 6); Abstract (p. 1: "detectable UOTe diffraction in only approximately 4% of the frames")
- **Type:** quantity
- **Tier:** 1, a count with an arithmetic ratio
- **Headline:** no
- **Evidence offered in the paper:** stated only; no frame list, criterion or figure
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17, P-21

### B-04
- **Text (verbatim):** "The sample is orders of magnitude thinner than the X-ray path through the diamond anvils and pressure medium, and the spatial scan contains sample diffraction only near the flake."
- **Location:** Sec. 3.1 (p. 6); Intro (p. 2: "approximately 2 mm of diamond on each side of the cell and approximately 10 µm of pressure medium")
- **Type:** observation
- **Tier:** 1, a geometric ratio
- **Headline:** no
- **Evidence offered in the paper:** stated dimensions; the method used to measure the 30 nm thickness is not given
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17

## Group C: Agreement with the manual analysis and workload

### C-01
- **Text (verbatim):** "SeriesXRD recovered the sample-associated reflections identified in the original manual analysis"
- **Location:** Abstract (p. 1); Sec. 3.2 (p. 6: "The same sample reflections are identified at the same pressures in the two treatments"); Fig. 3 (p. 7)
- **Type:** comparison
- **Tier:** 2, a validation of the method against a manual result
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 3, stacked 1D patterns for a 28-frame subset at eight pressures from 1.0 to 9.8 GPa; nothing for the remaining pressures up to 50.7 GPa
- **Depends on:** B-01, B-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-13, P-18, P-19, P-25

### C-02
- **Text (verbatim):** "The automated analysis recovered the same sample-bearing frames as the prior manual inspection."
- **Location:** Sec. 3.2 (p. 6); Sec. 5 (p. 10: "SeriesXRD reproduced the sample-bearing frames selected by manual analysis")
- **Type:** comparison
- **Tier:** 2, a frame-level agreement over 1288 frames
- **Headline:** yes
- **Evidence offered in the paper:** asserted without evidence at frame level; no frame list, counts of agreeing and differing frames, or metric; Fig. 3 covers 28 frames
- **Depends on:** B-03
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-7, P-21, P-25

### C-03
- **Text (verbatim):** "reducing the corresponding phase-assignment and residual-analysis workflow from more than two months of researcher time to an overnight automated run."
- **Location:** Abstract (p. 1); Sec. 3.1, 3.5 (pp. 6, 9); Sec. 5 (p. 10)
- **Type:** comparison
- **Tier:** 2, a quantitative comparison of effort
- **Headline:** yes
- **Evidence offered in the paper:** asserted without evidence; no timings, hardware, run log, or breakdown of the manual effort
- **Depends on:** C-01, C-02
- **Supplementary material:** not needed
- **Checklist items:** P-26, P-28

## Group D: Full-series results

### D-01
- **Text (verbatim):** "Across the full series, 17 143 peaks were fitted, 14 395 passed quality criteria, and 90% of accepted peaks were assigned to known background or reference phases."
- **Location:** Abstract (p. 1); Sec. 3.3 (p. 7)
- **Type:** quantity
- **Tier:** 1, counts reported from the software's own output
- **Headline:** yes
- **Evidence offered in the paper:** Sec. 3.3 numbers; Fig. 4b
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-17

### D-02
- **Text (verbatim):** "Of these assignments, 6626 were attributed to the tungsten pressure marker and 6330 to tungsten from the gasket."
- **Location:** Sec. 3.3 (p. 7); Fig. 4b legend (p. 8)
- **Type:** quantity
- **Tier:** 1, counts, but the two groups are the same phase
- **Headline:** no
- **Evidence offered in the paper:** stated only; Fig. 4b legend uses "W" and "W (gradient)"
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-16, P-17, P-18

### D-03
- **Text (verbatim):** "Re-fitting after subtraction recovered 1569 additional peaks that had been obscured by the dominant known phases."
- **Location:** Sec. 3.3 (p. 7); Fig. 4a (p. 8); Sec. 5 (p. 10: "exposed additional weak reflections after subtraction and re-fitting")
- **Type:** observation
- **Tier:** 2, a count plus the interpretation that these are real peaks hidden by known phases
- **Headline:** yes
- **Evidence offered in the paper:** one frame at 15 GPa in Fig. 4a (one orange circle) and the counts
- **Depends on:** D-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-10, P-11, P-18

### D-04
- **Text (verbatim):** "These were linked into 187 tracks and grouped into 104 co-occurring clusters, of which 22 contained at least three tracks."
- **Location:** Sec. 3.3 (p. 7); Fig. 4c (p. 8)
- **Type:** quantity
- **Tier:** 1, counts from the software's output
- **Headline:** no
- **Evidence offered in the paper:** stated numbers; Fig. 4c shows eight clusters with a legend "n" that is not defined
- **Depends on:** D-03
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-18

### D-05
- **Text (verbatim):** "groups persistent unexplained reflections for follow-up as candidate sample-associated or unknown-phase features."
- **Location:** Abstract (p. 1); Sec. 2.4 (p. 5); Sec. 3.3 (p. 7: "a coherent set of reflections can be surfaced automatically"); Fig. 4c (p. 8)
- **Type:** interpretation
- **Tier:** 2, new analysis output interpreted as sample or unknown-phase features
- **Headline:** yes
- **Evidence offered in the paper:** Fig. 4c; the 22 clusters; no cluster is matched to a UOTe reflection of the manual analysis
- **Depends on:** D-03, D-04, C-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-12, P-14

### D-06
- **Text (verbatim):** "SeriesXRD therefore converts large, background-dominated diffraction series into a tractable set of phase assignments and coherent unexplained reflections while retaining a traceable record of each decision."
- **Location:** Abstract (p. 1); Sec. 3.5 (p. 9)
- **Type:** interpretation
- **Tier:** 2, summary claim built on D-01 to D-05
- **Headline:** yes
- **Evidence offered in the paper:** Secs. 3.3, 3.5; no example of the "record" is shown
- **Depends on:** D-01, D-03, D-05
- **Supplementary material:** not needed
- **Checklist items:** P-2, P-10, P-14

## Group E: Pressure consistency

### E-01
- **Text (verbatim):** "the diffraction-derived pressure agreed with the independent ruby measurement to a median absolute difference of 0.72 GPa over the 1036 frames below 20 GPa."
- **Location:** Sec. 3.4 (p. 7)
- **Type:** comparison
- **Tier:** 1, a standard cross-check of two pressure scales
- **Headline:** no
- **Evidence offered in the paper:** stated only; no plot, spread or ruby scale
- **References cited for it:** [8]
- **Depends on:** B-02
- **Supplementary material:** not needed
- **Checklist items:** P-3, P-4, P-22, P-23, P-24

### E-02
- **Text (verbatim):** "At higher pressures the two scales diverged, where both ruby uncertainty under nonhydrostatic conditions and the spatial separation between tungsten in the gasket and ruby in the sample chamber become relevant."
- **Location:** Sec. 3.4 (p. 7)
- **Type:** interpretation
- **Tier:** 1, an untested explanation of a stated discrepancy
- **Headline:** no
- **Evidence offered in the paper:** asserted; the size of the divergence is not given
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-4, P-8, P-24

### E-03
- **Text (verbatim):** "Without the constraint, 18% of tungsten fits differed from the recorded pressure by more than 5 GPa, and neon was assigned in more than ten times as many frames, often at pressures far from the measurement conditions. The pressure prior therefore acts as a physical rejection criterion against otherwise plausible positional coincidences."
- **Location:** Sec. 3.4 (p. 8)
- **Type:** interpretation
- **Tier:** 2, a causal reading of a with/without comparison
- **Headline:** no
- **Evidence offered in the paper:** two percentages and a ratio, no table or figure
- **Depends on:** E-01
- **Supplementary material:** not needed
- **Checklist items:** P-6, P-8, P-21

## Group F: Interpretation, scope and significance

### F-01
- **Text (verbatim):** "At low pressure, the UOTe diffraction contains reflections associated with a monoclinically distorted, supermodulated structure. With increasing pressure below 10 GPa, these reflections evolve into those of a monoclinic structure with restored translational symmetry."
- **Location:** Sec. 3.2 (p. 6); Fig. 3 caption (p. 7)
- **Type:** interpretation
- **Tier:** 2, a structural result about the sample
- **Headline:** no
- **Evidence offered in the paper:** none in this paper; "will be reported separately"; Fig. 3 shows unindexed 1D patterns
- **Supplementary material:** fully needed; the evidence is in a separate study not available
- **Checklist items:** P-1, P-14

### F-02
- **Text (verbatim):** "The low-pressure subset also establishes that the residual features are physically meaningful rather than arbitrary unassigned peaks."
- **Location:** Sec. 3.2 (p. 6)
- **Type:** interpretation
- **Tier:** 2, a validation of the residual output
- **Headline:** no
- **Evidence offered in the paper:** Fig. 3, with no marking of which peaks are the "residual features"
- **Depends on:** C-01, F-01
- **Supplementary material:** not needed
- **Checklist items:** P-8, P-18

### F-03
- **Text (verbatim):** "The principal benefit is therefore not simply faster peak fitting. It is the ability to reduce a large, sparse diffraction series to an auditable set of sample-associated and unexplained reflections that a scientist can inspect directly."
- **Location:** Sec. 5 (p. 10)
- **Type:** significance
- **Tier:** 2, a statement of the contribution that rests on the results
- **Headline:** no
- **Evidence offered in the paper:** rests on Secs. 3.2–3.5; no example of the auditable output
- **Depends on:** C-01, D-05, D-06
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-04
- **Text (verbatim):** "SeriesXRD is a screening and phase-assignment workflow, not a replacement for crystallographic refinement."
- **Location:** Sec. 4 (p. 9); Intro (p. 2); Sec. 2.5 (p. 5)
- **Type:** significance
- **Tier:** 1, a statement of scope
- **Headline:** no
- **Evidence offered in the paper:** the design and the paper's limitations section
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-05
- **Text (verbatim):** "Any diffraction experiment that produces a sequence of related patterns and contains repeated known contributions could in principle use the same approach, provided appropriate metadata and phase models are supplied."
- **Location:** Sec. 4 (p. 9)
- **Type:** significance
- **Tier:** 1, a hedged generality statement
- **Headline:** no
- **Evidence offered in the paper:** asserted; the paper says the validation is specific to high-pressure XRD
- **Supplementary material:** not needed
- **Checklist items:** P-14

### F-06
- **Text (verbatim):** "These tools are effective for individual patterns or for a series in which the user already knows which phases contribute to each frame. The remaining bottleneck is the series-level analysis"
- **Location:** Introduction (p. 1); Abstract (p. 1)
- **Type:** citation
- **Tier:** 2, a statement of the gap that motivates the work, resting on a characterization of existing tools
- **Headline:** no
- **Evidence offered in the paper:** characterization of pyFAI [1], DIOPTAS [2], GSAS-II [3] only; no other automated analysis work is cited
- **References cited for it:** [1], [2], [3]
- **Supplementary material:** not needed
- **Checklist items:** P-14

## Coverage

| Sentence: where it is, and its first words | Claim ids |
|---|---|
| Abstract 1: "High-pressure synchrotron X-ray diffraction increasingly produces…" | F-06 |
| Abstract 2: "This bottleneck is particularly severe for micron- and nanoscale samples…" | B-04, F-06 |
| Abstract 3: "We present SeriesXRD, an open-source workflow that analyzes diffraction as a series…" | A-01, A-04 |
| Abstract 4: "The program suppresses azimuthally localized diamond scattering…" | A-01, A-02, A-03, D-05 |
| Abstract 5: "We demonstrate the method on 1288 frames collected from a ∼ 30-nm-thick…" | B-01, B-04 |
| Abstract 6: "The dataset is strongly background dominated, with detectable UOTe diffraction…" | B-03 |
| Abstract 7: "SeriesXRD recovered the sample-associated reflections identified…" | C-01, C-02, C-03 |
| Abstract 8: "Across the full series, 17 143 peaks were fitted…" | D-01 |
| Abstract 9: "SeriesXRD therefore converts large, background-dominated diffraction series…" | D-05, D-06 |
| Sec. 5, para 1: "SeriesXRD addresses a practical bottleneck…" | F-06 |
| Sec. 5, para 2: "The 1288-frame UOTe test demonstrates the intended regime…" | B-03, B-04, C-02, D-01, D-03 |
| Sec. 5, para 2: "The original manual analysis required more than two months…" | C-03 |
| Sec. 5, para 3: "The principal benefit is therefore not simply faster peak fitting…" | F-03 |
| Sec. 4 scope paragraphs ("SeriesXRD is a screening and phase-assignment workflow…") | F-04, F-05, A-03 |

## Reading list for Phase 4

- [8] Dewaele, Loubeyre, Mezouar, Phys. Rev. B 70, 094112 (2004): high priority; the tungsten EOS behind E-01 to E-03.
- [2] Prescher and Prakapenka, High Pressure Res. 35, 223 (2015): medium priority; the main outside support for the gap statement F-06 (read at abstract level).
- Sources the review brings in: Shen et al. (2020) (ruby scale; E-01), Park et al. (2017) (prior automated work; F-06). Both are read at abstract level only and are listed as sources, not given deep-dive files, because no Critical or Major verdict rests on them.
