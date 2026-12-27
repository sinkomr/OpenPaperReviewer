# Phase 1: Checklist and reference triage

## A. Checklist

Techniques behind the headline: Coulomb-blockade transport, scanning-SET potential mapping with gate compensation, rf reflectometry, NC-AFM. Ad hoc items were written for the first three; NC-AFM is used only for routine topography. No core card was dropped.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or described enough to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties, propagated, with calibration described? | C-UNCERTAINTY | p. 3-5, 7-8 |
| P-3 | Are there null or control measurements for the main results? | C-CONTROLS | Fig. 2, 3 |
| P-4 | Is each processing step (subtraction, offset, fit) described and robust? | C-PROCESSING | Fig. 2, 6 |
| P-5 | Are conclusions stated no more strongly than the results, with independent support? | C-EVIDENCE | abstract, conclusions |
| P-6 | Do values agree everywhere, can they be recomputed, do figures show what the text says? | C-CONSISTENCY | whole paper |
| P-7 | Is the number of devices, scans and fits stated? | C-STATISTICS | whole paper |
| P-8 | Is the resonator bandwidth the FWHM of the reflected-power dip? (benchmark: Vigneau et al. 2023, C-001) | ad hoc | Fig. 3b |
| P-9 | Are SNR, resolution bandwidth and modulation amplitude given for the sideband sensitivity? (C-001) | ad hoc | App. III |
| P-10 | Is the lever arm valid over the gate range used to convert compensation voltage to potential? (unverified judgement) | ad hoc | p. 4 |
| P-11 | Is the tip-sample height determined independently of the model it is used to test? (unverified judgement) | ad hoc | p. 4 |
| P-12 | Are thermometry fits in the thermally broadened regime the formula assumes? (benchmark: Beenakker 1991, C-002) | ad hoc | Fig. 6b |
| P-13 | Is a sensitivity computed with signal gain and noise taken at the same frequency? (unverified judgement) | ad hoc | p. 3, 8 |

## B. Reference triage

Record checks: DOIs were not printed in the paper; they were found in this run and checked with Crossref or OpenAlex.

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 19 Brenning 2006 | novelty statement about cantilever SETs | p. 1 | matches | none | high |
| 20 Su 2016 | same | p. 1 | matches | none | high |
| 22 Vigneau 2023 | basis of sensitivity formulae, rf background | p. 3-8 | matches | none | high |
| 28 Schöllhorn 2003 | support for substrate loss | p. 5 | matches | none | medium |
| 29 Pappas 2011 | support for AlOx loss | p. 5 | matches | none | medium |
| 30 Beenakker 1991 | basis of temperature fit | p. 7 | matches | none | medium |
| 24 Thomas 2020 | diamond pattern, NW QD | p. 2-3 | matches | none | medium |
| 25 Forrer 2023 | basis of coating method | p. 3, 7 | matches | none | medium |

Background, low priority: 1-18, 21, 23, 26, 27, 31-34. Refs. 1-15, 17, 19-22, 24, 26, 27, 29-33 match their records; 16, 18, 23, 25, 28 were located under the DOIs 10.1063/5.0103597, 10.1063/5.0158196, 10.1088/1361-6528/aaf7ab, 10.1063/5.0127665, 10.1109/TED.2003.810466. Ref. 26 (Burkard) carries a correction notice on its record; no claim leans on it. Ref. 34 (a technical report without DOI) not checked.

Incomplete or placeholder citations: none found.

Relevant work not cited:
- Wagner et al., "Scanning Quantum Dot Microscopy", PRL 115, 026101 (2015) [C-009]: quantitative potential imaging with a quantum dot on an AFM tip.
