# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: gate capacitance / quantum-capacitance extraction (ad hoc items), magnetocapacitance (ad hoc items), Schrodinger-Poisson modelling (covered by core cards). Dropped core items: protection against expectation (C-CONTROLS 2; no allocation or blinding applies to a single-device sweep) and effect-size/threshold (C-STATISTICS 2; no significance tests).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | fits, derivatives |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY | R, splitting |
| P-4 | Are model-assumption uncertainties carried through? | C-UNCERTAINTY | C_Q, splitting |
| P-5 | Is instrument and geometry calibration described? | C-UNCERTAINTY | bridge, C_G, C_p |
| P-6 | Is there a control where the effect should be absent? | C-CONTROLS | V_BG = -60 V |
| P-7 | Are ordinary alternatives tested by measurement? | C-CONTROLS | step, feature B |
| P-8 | Is each processing step described? | C-PROCESSING | Fig. 3, 4 |
| P-9 | Are unprocessed data shown? | C-PROCESSING | Fig. 3, 4 |
| P-10 | Do features survive reasonable processing choices? | C-PROCESSING | fit, derivatives |
| P-11 | Is evidence proportionate to each claim? | C-EVIDENCE | headline claims |
| P-12 | Are there independent lines of evidence? | C-EVIDENCE | valley assignment |
| P-13 | Do abstract and conclusions match results? | C-EVIDENCE | abstract, p. 5 |
| P-14 | Are any values beyond established limits? | C-EVIDENCE | splitting |
| P-15 | Same values and conditions everywhere? | C-CONSISTENCY | figures vs text |
| P-16 | Can derived numbers be recomputed? | C-CONSISTENCY | p. 3-5 |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Fig. 2-4 |
| P-18 | Are separate measurements separate data? | C-CONSISTENCY | figures |
| P-19 | Are number of devices and unit of replication stated? | C-STATISTICS | whole paper |
| P-20 | Are data and point selection choices disclosed? | C-STATISTICS | fit windows, Fig. 4c |
| P-21 | Is scatter consistent with the measurement? | C-STATISTICS | Fig. 4c |
| P-22 | Is the geometric capacitance fixed or checked independently of the quantity extracted? | ad hoc, quantum capacitance; benchmark Luryi 1988 (ref. 21) for the series model and, as unverified judgement, the need for an independent C_G | Fig. 3 |
| P-23 | Is the sensitivity of C_Q to parasitic and geometric capacitance stated? | ad hoc, unverified judgement | Eq. 3-5 |
| P-24 | Are interaction corrections to the compressibility considered? | ad hoc; benchmark Eisenstein et al. 1994 (ref. 30) | C_Q values |
| P-25 | Is frequency independence shown, excluding channel-resistance artefacts? | ad hoc; benchmark Goodall et al. 1985 (ref. 28), unverified judgement | all capacitance data |
| P-26 | Are filling factors assigned from an independent density measurement? | ad hoc, unverified judgement | Fig. 2 |

## Part B: Reference triage

Record checks by identifier lookup (scripts/verify_citations.py); identifiers were found by the reviewer, since the paper prints none.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 16 Takashina 2006 | prior zero-field result; comparison for splitting | p. 1-4 | matches | none found | high |
| 33 Noborisaka 2014 | optical comparison for splitting | p. 4 | matches | none found | high |
| 15 Ouisse 1998 | SdH identification; comparison | p. 1-4 | matches | none found | high |
| 23 Khrapai 2003 | "spin and valley gaps" by capacitance | p. 2 | matches | none found | medium |
| 27 Niida 2009 | Zeeman splitting of upper valley | p. 3 | matches | none found | medium |
| 30 Eisenstein 1994 | peak explanation | p. 4 | matches | none found | medium |
| 31 Li 2011 | peak explanation | p. 4 | matches (arXiv copy read) | none found | medium |
| 21 Luryi 1988 | series model | p. 2 | matches | none found | medium |

Background, low priority: refs 1-14, 17-20, 22, 24-26, 28, 29, 32. Records match the reference text (ref. 4 matched through its arXiv preprint, year differs by preprint date). Ref. 3 carries a published correction notice (review article cited only for background). Ref. 5 was not checked by identifier (only its title was found through Crossref: doi:10.1021/acs.nanolett.5c03049).

- Incomplete or placeholder citations: none found.
- Relevant work not cited: K. Takashina et al., Phys. Rev. B 69, 161304 (2004), on valley splitting in SIMOX SiO2/Si/SiO2 wells in the quantum Hall regime (abstract read; it is the source ref. 16 cites for the earlier interface comparison).
