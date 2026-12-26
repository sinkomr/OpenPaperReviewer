# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that matter: polarised neutron reflectometry (PNR) with XRR, XRD, SQUID-VSM, XMCD-PEEM with FFT analysis, polar MOKE, AFM. Ad hoc items are written for PNR/XRR, XRD, magnetometry and domain imaging. No dropped core card; C-CONTROLS item 2 (blinding, randomisation) is folded into P-6 as it applies only to image selection.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Do figures show what the text says, with readable axes and scales? | C-CONSISTENCY 3 | Figs. 1-4, S1-S3 |
| P-2 | Do quoted quantities carry uncertainties with a stated origin, carried through? | C-UNCERTAINTY 1-3 | Ms, domain width |
| P-3 | Does each conclusion correspond to a result, including function claims? | C-EVIDENCE 3 | Abstract, Sec. 4 |
| P-4 | How many independent samples, anneals and fields of view; what dwell time? | C-STATISTICS 1 | all |
| P-5 | Can derived numbers be recomputed from stated inputs? | C-CONSISTENCY 2 | 21 %, 31 %, FFT widths |
| P-6 | Are there controls and nulls, shown, for each headline interpretation, and is image selection stated? | C-CONTROLS 1-3 | barrier, annealing effect |
| P-7 | Is each headline interpretation supported by an independent measurement that could exclude the ordinary alternative? | C-EVIDENCE 1-2 | interfaces, DMI, barrier |
| P-8 | PNR: are fixed or shared parameters justified, priors and posteriors given, and goodness of fit acceptable? | ad hoc (benchmark C-011) | Sec. 3.2, S1.2 |
| P-9 | XRD: are before/after comparisons on the same piece, normalised, with a consistent structural model? | ad hoc (unverified judgement) | Sec. 3.1, S3 |
| P-10 | Are literature constants applied with correct units and conditions? | C-EVIDENCE 4 | S2, α |
| P-11 | Magnetometry: are anisotropy relations and energies stated correctly? | ad hoc (unverified judgement) | Eq. (1) |
| P-12 | Is a mechanism parameter (DMI, Ki) measured in the state it is used to explain? | ad hoc (unverified judgement) | Sec. 3.3 |
| P-13 | Domain imaging: field history, number of images, processing and errors stated? | ad hoc (unverified judgement); C-PROCESSING 1-3 | Fig. 4 |
| P-14 | Skyrmion identification: is chirality or winding established? | ad hoc (unverified judgement) | Fig. 4 |
| P-15 | Are data, code and supplementary material available with identifiers? | C-AVAILABILITY 1-2 | p. 6, p. 8 |
| P-16 | Do separate panels show separate data; does scatter fit the noise? | C-CONSISTENCY 4, C-STATISTICS 4 | Figs. 1-4 |

## Part B: Reference triage

Record check by `verify_citations.py` on the DOIs found for 20 references: all matched, no retraction or correction reported by the lookup. Identifiers were found through Crossref because the paper prints none.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [8] | barrier precedent; stability | Sec. 3.2, 4 | matches | medium |
| [12] | barrier precedent; stability | Sec. 3.2, 4 | matches | medium |
| [24] | sample growth, terrace imprint, prior work | Sec. 1, 2, 3.1 | matches | high (method basis) |
| [25] | SOT result | Sec. 1 | matches (arXiv, opened) | medium |
| [31], [32] | damage onset near 200 °C | Sec. 1, 4 | matches | medium |
| [39] | barrier precedent | Sec. 3.2, 4 | matches | medium |
| [41], [42] | annealing aids skyrmions | Sec. 3.3 | matches | medium |
| [43] | mechanism: sharpening and DMI | Sec. 3.3 | matches | high |
| [44], [45] | prior TI skyrmion work | Sec. 4 | matches | medium |
| [29], [30], [33], [35], [36] | annealing background | Sec. 1, 4 | matches | low |
| [47] (Cafaro, listed as supplement ref. [3]) | Bi2Se3 vapour pressure | S2 | matches (10.1021/je00035a026) | medium |

Background, low priority, not record-checked (no identifier printed; not looked up): [1]-[7], [9]-[11], [13]-[23], [26]-[28], [34], [37], [38], [40], [46], [48]-[51].

Incomplete citations: [46] has "DOI:tbc"; [47] has "[URL will be inserted by publisher]"; the reference [38] tag (v1.0.0) and URL (v1.0.2b1) differ. The figure and sketch label the magnetic layer Co while the text says CoB. No uncited work is named.
