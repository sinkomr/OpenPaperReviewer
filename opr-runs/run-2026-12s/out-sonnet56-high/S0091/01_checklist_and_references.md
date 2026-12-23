# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: PLD growth; XRD (θ–2θ, pole figure); AFM topography; c-AFM; PFM spectroscopy; capacitor P–E/PUND; cross-sectional HAADF-STEM; Mn L3/L2 EELS; lattice-parameter mapping from STEM; EDS. Ad hoc items were written for c-AFM/AFM under bias, PFM spectroscopy, EELS valence analysis, STEM lattice mapping, XRD phase assignment and the electrochemical interpretation.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the headline results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (roughness, height, L3/L2, c-maps) described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | pp. 13–14 |
| P-3 | Do headline quantities carry uncertainties with a stated origin? | C-UNCERTAINTY 1 | pp. 5, 8, 10 |
| P-4 | Are calibrations given (AFM z, current amplifier, EELS valence, STEM distances)? | C-UNCERTAINTY 3 | pp. 13–14 |
| P-5 | Is there a control in which each effect should be absent (unbiased scan, other electrode, other polarity)? | C-CONTROLS 1 | Figs. 2–5 |
| P-6 | Was the choice of regions and films blind or ruled? | C-CONTROLS 2, C-STATISTICS 3 | pp. 5–10 |
| P-7 | Is each ordinary alternative to the headline interpretation tested by a measurement? | C-CONTROLS 3 | pp. 10–13 |
| P-8 | Is each headline claim supported by more than one independent measurement? | C-EVIDENCE 2 | whole paper |
| P-9 | Does each sentence of the abstract and conclusion match a result? | C-EVIDENCE 3 | pp. 1, 13 |
| P-10 | Do values lie beyond established limits (fields, current, lattice parameters, Mn ratios)? | C-EVIDENCE 4 | Figs. 2, 5, S5 |
| P-11 | Are samples and values the same in abstract, text, captions, figures and SI? | C-CONSISTENCY 1 | whole paper |
| P-12 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | pp. 3–4, 10 |
| P-13 | Do figures show what the text says? | C-CONSISTENCY 3 | all figures |
| P-14 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 1–5, S1–S7 |
| P-15 | Is the number of independent films, regions, devices and lamellae stated? | C-STATISTICS 1 | pp. 5, 13 |
| P-16 | Are differences (yield, L3/L2, lattice spread) judged with effect size and uncertainty? | C-STATISTICS 2 | pp. 5, 10, 13 |
| P-17 | Is the scatter consistent with the quoted error bars? | C-STATISTICS 4 | Figs. 4B, 5D, 5G |
| P-18 | c-AFM: are bias convention, scan rate, current range, tip and ambient stated, so that polarity and charge can be checked? | ad hoc, unverified judgement | p. 14, Fig. 2 |
| P-19 | c-AFM: is the current consistent in charge with the proposed Faradaic source? | ad hoc, first-principles charge balance (no outside benchmark) | Fig. 2K, p. 12 |
| P-20 | PFM: are ferroelectric loops separated from charge injection and electrostatics (drive-voltage dependence, off-field versus on-field, more than one point)? | ad hoc, benchmark Balke et al., ACS Nano 9, 6484 (2015), C-005 | Fig. 4C, D |
| P-21 | SPM in air: is the influence of the surface electrochemical state and environment addressed? | ad hoc, benchmark Kelley et al., Nat. Mater. 22, 1144 (2023), C-006 | Figs. 2–4 |
| P-22 | EELS: is the L3/L2 ratio calibrated against valence standards and its value plausible for La0.67Sr0.33MnO3? | ad hoc, benchmark Beekman and Aarts, arXiv:1102.4004, C-004 | Fig. 5D, G |
| P-23 | STEM/XRD: does the absolute c-parameter agree between methods? | ad hoc, XRD value from the paper | Fig. 5F, I; p. 3 |
| P-24 | Does the sign and size of the oxygen chemical expansion allow the proposed height change? | ad hoc, benchmark Yao et al., Nat. Commun. 8, 14544 (2017), C-001 | pp. 7, 10, 11 |
| P-25 | XRD: does the evidence separate a rhombohedral phase from a distorted orthorhombic one? | ad hoc, benchmark Yun et al., Nat. Mater. 21, 903 (2022), C-003 | p. 4 |

Core-card items dropped: C-PROCESSING 3 as a separate item (folded into P-2 and P-16, since no processing parameters are given to vary); C-UNCERTAINTY 2 (folded into P-3 and P-16).

## Part B: Reference triage

Record check: `verify_citations.py` on the 31 DOI-bearing entries gave 31 matches. Titles not found verbatim by the script for refs 4, 11, 26, 33, 34 (formatting of subscripts; first author and year agree).

### References the argument leans on

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 25 Nukala et al. 2021 | basis of the oxygen-exchange mechanism; support for morphology from phase changes | pp. 3, 12 | entry incomplete (no page range; link is the journal home page); looked up by doi:10.1126/science.abf3789: matches | none on the record | high |
| 34 Shao et al. 2024 | support for oxygen exchange across the interface | pp. 3, 12 | matches | none | high |
| 37 Varela et al. 2009 | basis of the L3/L2 valence method | p. 10 | matches | none | high |
| 8 Yun et al. 2022 | wake-up-free LSMO platform; phase and Pr context | pp. 2, 8 | matches | none | high |
| 10 Wei et al. 2018 | rhombohedral assignment from pole figure; wake-up free | pp. 4, 8 | matches (doi:10.1038/s41563-018-0196-0) | none on the record | high |
| 11 Nukala et al. 2020 | rhombohedral assignment; wake-up free | pp. 4, 8 | matches | none | medium |
| 30 Jiang et al. 2021; 31 Pešić et al. 2016 | wake-up background | p. 2 | matches | none | low |
| 33 Zhang et al. 2024 | oxygen redistribution under bias | p. 3 | matches | none | low |
| 35 Hong 2023; 36 He et al. 2021 | morphology and structural transitions under bias | p. 3 | matches | none | low |
| 14 Schroeder et al. 2022 | vacancies and leakage (one of several) | pp. 2 | matches | publisher correction, doi:10.1038/s41578-022-00443-y (C-012): two curves in its Fig. 5 were swapped | low |

Background, low priority (record matches unless noted): 1, 3, 4, 5, 6, 7, 9, 13, 15, 16, 17, 18, 19, 20, 21, 22, 24, 26, 28, 29, 30, 31, 32. Refs 12, 23 and 27 (DOIs broken over a line end) match. Not checked (no DOI): 2 (incomplete: no paper title, only the proceedings).

### Incomplete or duplicated citations

- Refs 1 and 7 are the same work; refs 16 and 32 are the same; refs 28 and 29 are the same.
- Ref 2 gives no paper title; ref 25 gives no title page range and a publisher home page as link.

### Relevant work not cited

- Balke et al., ACS Nano 9, 6484 (2015) (C-005): PFM hysteresis without ferroelectricity; bears on Fig. 4C, D.
- Kelley et al., Nat. Mater. 22, 1144 (2023) (C-006): PFM response of hafnia depends on the surface electrochemical state; bears on tip-biased measurements in air. The paper cites a News and Views (ref 35, C-013) but not this article.
