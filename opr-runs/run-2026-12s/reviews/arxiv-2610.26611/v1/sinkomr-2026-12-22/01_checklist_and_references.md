# Checklist and reference triage

## Part A: Checklist

Techniques: XRD/Rietveld, TEM/SAED/EDS, Raman, DFT charge density, magnetometry, P–E/J–E loops, nanogenerator testing. Ad hoc items are written for P–E loops, nanogenerator testing, XRD and magnetometry.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data and supplement available? | C-AVAILABILITY | data statement |
| P-2 | Is analysis described well enough to repeat (Rietveld, Raman fits, DFT)? | C-AVAILABILITY | Figs. 1, 2, 4 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Figs. 6, 7 |
| P-4 | Are calibrations and measurement-circuit impedances described? | C-UNCERTAINTY | devices |
| P-5 | Is there a control where the effect should be absent (PDMS only, unpoled/poled, reversed leads)? | C-CONTROLS | Fig. 7 |
| P-6 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Secs. on P–E, device |
| P-7 | Are processing steps (fits, deconvolution) described and robust? | C-PROCESSING | Figs. 1, 4 |
| P-8 | Is evidence proportionate and from independent methods? | C-EVIDENCE | headline claims |
| P-9 | Do conclusions match results? | C-EVIDENCE | abstract, conclusions |
| P-10 | Do values agree between text, tables and figures? | C-CONSISTENCY | all |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | power, Fig. 6 |
| P-12 | Are separate panels separate data? | C-CONSISTENCY | Figs. 3, 7 |
| P-13 | Number of independent samples stated? | C-STATISTICS | Figs. 6, 7 |
| P-14 | Is leakage separated from switching charge (PUND or compensation)? | ad hoc; the paper's own statement that PUND or compensation is needed | Fig. 6 |
| P-15 | Are piezoelectric and triboelectric outputs separated by measurement, with poling state controlled? | ad hoc; benchmark C-004 | Fig. 7 |
| P-16 | Is crystallite size from line width consistent with microscopy? | ad hoc; unverified judgement (Scherrer relation) | Figs. 1, 3 |
| P-17 | Is the paramagnetic moment consistent with the free-ion value? | ad hoc; unverified judgement (Curie law, derived in methods file) | Fig. 5 |

Dropped core-card questions: randomization and blinding (not relevant to single-specimen materials characterization).

## Part B: Reference triage

Record checks were made against Crossref and OpenAlex by bibliographic search and the record-lookup script (39 matched, 1 mismatch, 1 lookup failed for [45], which OpenAlex returned). No retraction flag was seen on the records opened.

| Ref | Role | Cited at | Record | Priority |
|---|---|---|---|---|
| [11] | strain enhances tetragonality | XRD, methods | matches | medium |
| [14] | method for charge-density analysis; strain | Fig. 2 text | matches | high |
| [23] | comparison value | Table 2 | matches | medium |
| [25] | local distortion persists | introduction | matches | medium |
| [28] | comparison row | Table 2 | matches | medium |
| [29] | hybrid piezo/tribo | introduction, device, Table 2 | matches | high |
| [34] | Raman assignments of HFO | Table 1 | matches | high |
| [39] | pseudo-ferroelectric loops | P–E discussion | matches | medium |
| [44] | comparison value | Table 2 | matches | high |
| [19] | size and chemical-pressure magnetism | magnetism | matches | low |

Background, low priority: [1]–[3], [5]–[10], [12], [13], [15]–[18], [20]–[22], [24], [26], [27], [32], [33], [35]–[38], [40]–[43], [45]. [4] not resolved by search (not checked). [30]: cited as D. H. Kim, B. Dudem, J. S. Yu, ACS Appl. Energy Mater. 2, 3705 (2019); no such record found (nearest: a 2018 ACS AMI paper), record mismatch / not found. [31]: cited article number 109319, record has 109264. [46]: "M. M. Hussain, Small (2025)" is incomplete; the Small 2025 record that fits has first author Syed Zubair Hussain.

Incomplete citations: [46]; [4] lacks a title (as do several). Uncited relevant work: none named.
