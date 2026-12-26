# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter to the headline: powder XRD, SEM/EDS, diffuse-reflectance optics (Tauc, Urbach), absorption/PLE with crystal-field analysis, EPR. Ad hoc items are written for EDS, reflectance band-gap analysis, lanthanide f-f assignment, crystal-field analysis and EPR.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis (including the crystal-field code) available? | C-AVAILABILITY | p. 26 |
| P-2 | Same samples and values everywhere? | C-CONSISTENCY 1 | all |
| P-3 | Can derived numbers be recomputed from the paper's inputs? | C-CONSISTENCY 2 | Tables 2, 4, Figs. 3, 9 |
| P-4 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3, 10, 11, 13 |
| P-5 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 14, 10, 6 |
| P-6 | Is there a control where each claimed Ho/Cr effect should be absent? | C-CONTROLS 1 | abstract |
| P-7 | Are ordinary alternatives tested for each interpretation? | C-CONTROLS 3 | 3.4-3.10 |
| P-8 | Does more than one independent line support each headline? | C-EVIDENCE 2 | all |
| P-9 | Do conclusions match results? | C-EVIDENCE 3 | abstract, 4 |
| P-10 | Do values lie beyond established limits? | C-EVIDENCE 4 | Eg, Table 2 |
| P-11 | Is every processing step (reflectance conversion, fit windows) described? | C-PROCESSING 1, 3 | 3.4, 3.5 |
| P-12 | Is the number of independent samples and measurements stated? | C-STATISTICS 1 | Fig. 4, all |
| P-13 | Does the scatter fit the measurement? | C-STATISTICS 4 | Fig. 3 |
| P-14 | Do quantities carry uncertainties, propagated? | C-UNCERTAINTY 1, 2 | Tables 1, 4 |
| P-15 | Are instruments calibrated/described? | C-UNCERTAINTY 3 | 2 |
| P-16 | Are EDS results compared with nominal composition and detection limits? | ad hoc (benchmark: the paper's nominal formula; detection-limit figure is unverified judgement) | 3.2 |
| P-17 | Are band gaps from both samples extracted by the same rule and compared with accepted values? | ad hoc (benchmark: ZnAl2O4 gap, C-005) | 3.4 |
| P-18 | Do f-f assignments match known Ho3+ level positions, and are they absent in the Ho-free sample? | ad hoc (benchmark: C-001) | 3.7 |
| P-19 | Does the crystal-field fit have fewer parameters than data, and predict an untested level correctly? | ad hoc (benchmark: Cr3+ R line in ZnAl2O4, C-002) | 3.6 |
| P-20 | Are EPR lines compared with the known Cr3+ spectrum of the host before invoking new centres? | ad hoc (benchmark: C-002) | 3.10 |

Core-card items dropped: C-CONTROLS 2 (blinding/randomization) and C-STATISTICS 2, 3 in their significance-testing sense; C-PROCESSING 2 is folded into P-11.

## Part B: Reference triage

Records were looked up with Crossref and checked with `verify_citations.py` (DOIs found by bibliographic search). No correction, concern or retraction was reported for any record checked.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [5] Elhamdi 2023, J. Lumin. | prior x=0.05 values; support for band broadening | 1, 3.1, 3.6, Table 4 | DOI resolves (J. Lumin. 263, 119968); Crossref search rate-limited | medium |
| [11] Elhamdi 2023, Dalton Trans. | prior Cr:ZnAl2O4 phosphor | 1 | DOI 10.1039/d3dt00969f | medium |
| [19] Fang 2002 | Raman mode literature | 3.3 | matches | medium |
| [22] Kalyanaraman 2016 | broad gap → optoelectronics | 3.4 | matches | high |
| [27] Motloung 2018 | 367 nm assignment | 3.6 | matches | medium |
| [39] Menon 2017 | other spinels' Dq, B; x=0.05 row of Table 5 | Tables 4, 5 | matches | medium |
| [40] Seeber 1994 | h formula | 3.6 | matches | high |
| [41] Jørgensen 1963 | k = 0.21 | 3.6 | book; search returned a book review, not checked | medium |
| [42] Mguedla 2021 | Ho3+ level assignments | 3.7 | matches | high |
| [43] Lorenzi 2006 | EPR g values of Cr:ZnAl2O4 | 3.10 | year printed as "200" (record: 2006) | high |
| [44] Zhang 2018 | "additional emission centers" | 3.10 | matches | high |
| [45] Popa 2013 | no Ho3+ EPR at room temperature | 3.10 | matches | medium |

Background and method references, low priority: [1]-[4], [6]-[10], [12]-[18], [20], [21], [23]-[26], [28]-[38].
Records not matching as printed: [1] (search returned a different 2007 paper; not checked), [16] (printed year 2020, record 2022), [24] (first author printed "Ram", record "Rai"), [43] (year). [10] is flagged by the script on first author only (name order). [15] is printed as vol. 139 (2015) 1-6; record vol. 44, 121-128. [13] pages printed "294-30" (record 294-301). [21] not checked (search rate-limited).

Incomplete or placeholder citations: "[ref precedent]" in Table 4.

Uncited work a reader would expect: none is required beyond the benchmarks used (C-001, C-002).
