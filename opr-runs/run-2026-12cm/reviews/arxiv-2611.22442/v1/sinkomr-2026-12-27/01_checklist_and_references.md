# Phase 1: Checklist and reference triage

## Part A: Checklist
| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | Figs. 2–4 |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | dM/dH peaks |
| P-3 | Do fields and widths carry uncertainties with a stated origin? | C-UNCERTAINTY | Figs. 3, 4 |
| P-4 | Are uncertainties carried into W, D and percentages? | C-UNCERTAINTY | p. 4–5 |
| P-5 | Are field, pickup and temperature calibrations described? | C-UNCERTAINTY | Methods |
| P-6 | Is there a control separating sweep rate from specimen, temperature and instrument? | C-CONTROLS | Discussion |
| P-7 | Are alternatives to each headline interpretation tested by measurement? | C-CONTROLS | Discussion |
| P-8 | Is each processing step between pickup voltage and M described? | C-PROCESSING | Fig. 2 |
| P-9 | Do features survive reasonable processing choices? | C-PROCESSING | Fig. 2b |
| P-10 | Is evidence proportionate and conclusions no stronger than results? | C-EVIDENCE | Abstract, Conclusions |
| P-11 | Is each headline supported by more than one independent measurement? | C-EVIDENCE | all |
| P-12 | Are values the same in text, figures and captions? | C-CONSISTENCY | Figs. 2–4 |
| P-13 | Can quoted numbers be recomputed? | C-CONSISTENCY | pp. 4–5 |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Fig. 2 |
| P-15 | Are separate measurements shown with separate data? | C-CONSISTENCY | Fig. 2 |
| P-16 | Is the number of independent specimens and shots stated? | C-STATISTICS | all |
| P-17 | Is scatter consistent with the noise of the method? | C-STATISTICS | Fig. 2b |
| P-18 | STC magnetometry: is pickup compensation and background removal shown? Benchmark: Takeyama et al. 2012, doi:10.1143/JPSJ.81.014702 [C-013] | ad hoc | Methods, Fig. 2 |
| P-19 | Microsecond pulses: is self-heating (eddy, hysteresis, magnetocaloric) quantified? Benchmark: Kihara et al. 2021 [C-002], which uses thin plates to limit eddy heating and measures temperature directly | ad hoc | Methods |
| P-20 | Sweep-rate analysis: are several rates on the same specimen and temperature used to extract kinetics? Benchmark: Xu et al. 2013 [C-003] | ad hoc | Discussion |

Techniques: single-turn-coil pulsed magnetometry, nondestructive pulsed magnetometry (re-used data), thermal-activation modelling. Ad hoc items were written for the first and third. Dropped: blinding and randomization parts of C-CONTROLS (not applicable); image-duplication check beyond P-15.

## Part B: Reference triage
Record check by `verify_citations.py`: 32 of 33 references match their DOI records; [28] (Kocks, Argon, Ashby 1975) has no identifier and was not checked. No correction or retraction was reported for any.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [19] Kihara 2020 | source of all ND data; M* interpretation | pp. 2–8 | matches | high |
| [22] Umetsu 2013 | model and exponents p, q | p. 6 | matches | high |
| [23] Xu 2013 | sweep-rate framework | pp. 3, 6 | matches | high |
| [30] Pfeuffer 2020 | delay in Ni-Mn-In | p. 7 | matches | medium |
| [29] Xu 2013 NiCoMnAl | composition dependence of H_µ | p. 7 | matches | medium |
| [31–33] | modulated paths lower the barrier | p. 9 | match | medium |
| [20] Konoplyuk 2018 | reduced hysteresis with 14M | p. 9 | matches | medium |
| [14], [18] | introduction examples | p. 2 | match | low |

Background, low priority, records match: [1–13], [15–17], [21], [24–27]; [28] not checked.

Incomplete citations: none. Relevant work not cited: no method reference is given for the single-turn-coil magnetization technique; a reader would expect one such as Takeyama et al., J. Phys. Soc. Jpn. 81, 014702 (2012) [C-013].
