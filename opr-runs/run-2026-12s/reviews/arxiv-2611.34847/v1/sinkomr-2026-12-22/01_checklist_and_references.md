# Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Dropped as not applicable: randomization/blinding (C-CONTROLS 2), significance thresholds (C-STATISTICS 2), image duplication beyond trace comparison (C-CONSISTENCY 4 kept only for spectra).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis steps available? | C-AVAILABILITY | whole paper |
| P-2 | Does each headline number carry an uncertainty that includes systematics? | C-UNCERTAINTY | V, VI, Table II |
| P-3 | Are calibration quantities (N, D) consistent with their inputs? | C-UNCERTAINTY | IV |
| P-4 | Are there null controls for each effect? | C-CONTROLS | IV, V, VI |
| P-5 | Are ordinary alternatives for the capped/uncapped contrast tested? | C-CONTROLS | VI |
| P-6 | Is every processing step stated and repeatable? | C-PROCESSING | IV, VI, VII |
| P-7 | Do features survive other processing choices (window, reference, fit range)? | C-PROCESSING | V, VI |
| P-8 | Do abstract and conclusions state no more than the results? | C-EVIDENCE | abstract, VIII |
| P-9 | Do any values cross physical limits (passivity, causality)? | C-EVIDENCE | Figs. 4, 6 |
| P-10 | Do values agree across text, figures and tables, and recompute? | C-CONSISTENCY | all |
| P-11 | Do figures show what captions say? | C-CONSISTENCY | Figs. 5, 6, 8 |
| P-12 | Is the number of independent samples stated and sufficient? | C-STATISTICS | VI |
| P-13 | Is sample-reference substrate thickness mismatch quantified and corrected? | ad hoc (THz-TDS), benchmark C-012 | IV-VII |
| P-14 | Is the phase of the transfer function validated (sign convention, Kramers-Kronig)? | ad hoc (THz-TDS), benchmark C-012 | Fig. 6 |
| P-15 | Does the reference structure match the layer it is meant to remove? | ad hoc (THz-TDS), unverified judgement | V, VI |

Techniques: THz-TDS transmission and thin-film conductivity extraction (ad hoc items written); MBE growth and capping (no ad hoc items: the paper's claims do not rest on growth characterization that it reports).

## Part B: Reference triage

DOIs for the records below were looked up with `verify_citations.py`.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| 12 Hoefer 2015 | shunt of Te cap, decapping | I, V | matches | high |
| 33 Okuyama 2017 | Te crystalline, 1.5 % compression | II D, V | not checked (my DOI guess was wrong; search result gives the paper) | medium |
| 18 do Prado 2025 | uncapped vs capped SnTe; contact diffusion | I, VI | matches | medium |
| 38 Inoch 2025 | MnBi2Te4 capping; growth system | IV, VI | matches | medium |
| 27 Katsidis 2002 | existing multilayer formalism | I, II | matches | medium |
| 1 Grischkowsky 1990 | method; GaAs N = 3.595 | I, II | matches | medium |
| 31 Richter 1977, 32 LaForge 2010 | phonon modes | II, III | matches | low |
| 10, 11, 13, 14, 16 | introduction: decapping, oxidation, contacts | I | match | low |
| 2, 5, 9, 19, 28, 34 | background | I, III | match | low |

Background, low priority, record not checked (no identifier in the paper): 3, 4, 6, 7, 8, 15, 17, 20-26, 29, 30, 35, 36, 37, 39. No notices were found on the records checked; retraction status of unchecked records is unknown.

Incomplete or placeholder citations: none seen. "Commonly used construction" (I) and "intuitive construction" carry no citation.

Relevant uncited work: Salehi et al. 2015 studied capped and uncapped Bi2Se3 films with DC and THz probes (C-002); a reader would expect it beside the claim that a capped/uncapped experimental demonstration was missing.
