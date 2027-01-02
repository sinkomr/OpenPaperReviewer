# 01 Checklist and reference triage

## Part A: Checklist

Core cards (all apply):

| Item | Source | Question | Where |
|---|---|---|---|
| P-1 | C-AVAILABILITY | Are the data behind Figs. 3–5 available? | Data availability, videos |
| P-2 | C-AVAILABILITY | Is the code or analysis detail enough to repeat? | Methods, Code availability |
| P-3 | C-UNCERTAINTY | Do coverage, rate, velocity and peak positions carry uncertainties and calibration? | Figs. 3, 5 |
| P-4 | C-CONTROLS | Is there a comparison where the effect should be absent (no sulfur, no NaCl, no laser)? | Fig. 5 |
| P-5 | C-CONTROLS | Were analysis choices fixed before seeing the result? | Segmentation |
| P-6 | C-CONTROLS | Are ordinary alternatives tested by measurement? | Na2W2O7, clustering |
| P-7 | C-PROCESSING | Is every processing step described and its effect shown? | Fig. 3, Fig. 5, S8 |
| P-8 | C-EVIDENCE | Does each abstract and conclusion statement match a result? | Abstract, Conclusion |
| P-9 | C-EVIDENCE | Is there more than one independent line for each headline claim? | all |
| P-10 | C-CONSISTENCY | Same values in text, captions, figures and supplement; can derived numbers be recomputed? | all |
| P-11 | C-CONSISTENCY | Do separately labelled panels show what their captions say? | S3, S4, Fig. 3 |
| P-12 | C-STATISTICS | Number of independent runs and unit of replication stated? | all |
| P-13 | C-STATISTICS | Is scatter consistent with the measurement; are plotted points raw? | Fig. 3d, 3e, S5 |

Ad hoc items. Techniques: automated CVD with agent interface (no items, core cards suffice), image segmentation, embedding clustering, hot-stage Raman, ex situ Raman layer assignment.

| Item | Question | Benchmark |
|---|---|---|
| P-14 (ad hoc, segmentation) | Is the mask compared with a manual reference using an overlap metric? | Taha and Hanbury 2015 [C-014] |
| P-15 (ad hoc, hot-stage Raman) | Are quoted high-temperature peak positions consistent with known WS2 temperature shifts? | Huang et al. 2016 [C-013]; Lee et al. 2026 [C-012] |
| P-16 (ad hoc, layer assignment) | Are E2g/A1g positions consistent with monolayer reference values, with 2LA(M) separated? | Liu et al. 2018 [C-010]; Yang et al. 2025 [C-001] |
| P-17 (ad hoc, phase assignment) | Is an intermediate identified from more than one band, against reference spectra at temperature? | unverified judgement; Wang et al. 2017 [C-002] is the reference study (abstract only) |
| P-18 (ad hoc, clustering) | Is the embedding result compared with a trivial baseline such as mean intensity or dark-pixel fraction? | unverified judgement |

## Part B: Reference triage

All 44 references with a DOI or arXiv identifier were looked up with `verify_citations.py` (identifiers found by Crossref bibliographic search where the paper prints none): 44 match, no correction or retraction was reported by the lookup. Ref. 27 carries a publisher correction note on its PubMed Central page (not read). Ref. 23 (web page) has no identifier and was not checked.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 44 Wang (Na2W2O7 Raman) | sole basis of the assignment | p. 16 | high |
| 9 Li; 40 Lei | support for the intermediate being unsettled | p. 3–4, 16 | high |
| 11 Yang | velocity benchmark; salt transport | p. 3, 12 | high |
| 24–27 | velocity benchmarks | p. 12 | medium |
| 28, 45 | WS2 Raman assignment | p. 13, 17 | medium |
| 41–43 | WO3 Raman assignment | p. 16 | medium |
| 10, 39 | dimetalate and molybdate intermediates | p. 16 | medium |
| 22, 38 | basis of embedding method | p. 14 | medium |
| 6 | MoO2 intermediate | p. 3 | low |

Background, low priority, records match: 1–5, 7, 8, 12–21, 29–37.

Incomplete or placeholder citations: none found. Relevant uncited work: none that a claim depends on. Ref. 11, which the paper cites for salt halos and a growth rate, also reports a Na2W2O7 Raman signature in a resolidified salt particle (not mentioned in the paper).
