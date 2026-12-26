# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: XPS peak fitting with attenuation correction; X-ray reflectometry model fitting. Ad hoc items were written for both.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis inputs available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | XPS fits, reflectivity fits |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | Tables 3, 4; Fig. 6 |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | Table 3 |
| P-5 | Is calibration (energy scale, reflectometer) described? | C-UNCERTAINTY | p. 5 |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS | 0% samples, Cr/C mirror |
| P-7 | Are ordinary alternatives to headline interpretations tested? | C-CONTROLS | C 1s trends, σ, localization |
| P-8 | Is every processing step described? | C-PROCESSING | backgrounds, fits |
| P-9 | Do conclusions survive reasonable fit choices? | C-PROCESSING | Table 3, Table 4 |
| P-10 | Is evidence matched to each conclusion, with independent support? | C-EVIDENCE | conclusions |
| P-11 | Are any values beyond established limits? | C-EVIDENCE | Fig. 6 |
| P-12 | Same samples and values everywhere? | C-CONSISTENCY | abstract, text, listing |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | Eqs. (1)-(2), Table 3, Fig. 6 |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1, 4, 5 |
| P-15 | Is the number of independent samples stated? | C-STATISTICS | three mirrors |
| P-16 | Are effect sizes given with uncertainties? | C-STATISTICS | reflectance, σ |
| P-17 | XPS: are N 1s and C 1s assignments limited to what binding energy can resolve? (benchmark: Artyushkova 2020, ref. [27]) | ad hoc | Figs. 1-5 |
| P-18 | XPS: is attenuation correction applied with stated mean free paths and to a well-defined intensity? (benchmark: Tanuma et al. 2003, ref. [70], TPP-2M accuracy) | ad hoc | Eqs. (1)-(2), Table 3 |
| P-19 | XRR: are model, fitted versus fixed parameters, resolution and scaling reported, so the fit can be rebuilt? (benchmark: refnx paper, ref. [22], which describes bounds, priors and co-refinement) | ad hoc | Table 4, Fig. 6 |
| P-20 | XRR: are parameter correlations and non-unique solutions examined? (unverified judgement) | ad hoc | Table 4 |

Dropped: the blinding and randomization part of C-CONTROLS (not usual for thin-film spectroscopy); separate-data check found no repeated panels (kept inside P-14).

## Part B: Reference triage

Record check by `verify_citations.py` on the 68 references with DOIs, run in this session: 65 match; [39] differs in year (cited 2019, registry 2018); [33] and [67] were reported not found because the SICI DOIs were cut at "<", and both were then resolved directly at Crossref. [28], [53], [56] have no DOI: not checked. No retraction or correction notice was reported by the script.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [12] | comparison for the 18% result | p. 2, 18 | matches | high |
| [19] | passivation does not interact with Cr | p. 3 | matches | medium |
| [50] | basis for Cr2N/CrN phase assignment | p. 10 | matches | high |
| [27] | N 1s interpretation | p. 13, 14 | matches | high |
| [62], [63], [66] | C 1s/N 1s assignments | p. 13-14 | matches | medium |
| [7] | Cr/C mirrors; contrast loss on Cr nitriding | p. 2, 11 | matches | medium |
| [11] | carbide formation in Cr/C | p. 2, 9 | matches | medium |
| [47], [48] | formation energies | p. 9-10 | matches | medium |
| [57] | density of a-CNx | p. 11 | matches | medium |
| [70], [71] | TPP-2M mean free paths | p. 16 | matches | medium |
| [22] | fitting software | p. 5 | matches | medium |
| [26], [29] | C 1s assignments, Cr 2p fitting | p. 6, 14 | matches | low |

All other references ([1]-[6], [8]-[10], [13]-[18], [20], [21], [23]-[25], [28], [30]-[46], [49], [51]-[56], [58]-[61], [64], [65], [67]-[69]): background or table entries, low priority.

Incomplete or placeholder citations: none. The reference group "[23,63,66]" is highlighted in the PDF (p. 14), which looks like a drafting mark. Relevant uncited work: none named.
