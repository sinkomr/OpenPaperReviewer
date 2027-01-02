# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Card item "protection against expectation" (randomization, blinding) does not apply to a device spectroscopy study and is dropped; "separate measurements, separate data" is kept.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is analysis code available or the analysis described well enough to rewrite? | C-AVAILABILITY 2 | Methods |
| P-3 | Same samples, conditions and values everywhere? | C-CONSISTENCY 1 | abstract, text, figures |
| P-4 | Can quoted numbers and equations be recomputed or checked? | C-CONSISTENCY 2 | p.5, p.20 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs 2–4, ED |
| P-6 | Are separately presented measurements distinct data? | C-CONSISTENCY 4 | ED Figs 4, 5, 8 |
| P-7 | Is there a control in which the claimed effect is absent (BI spectra, BLG)? | C-CONTROLS 1 | Figs 2, 3 |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | p.11–12 |
| P-9 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | LAF claims |
| P-10 | More than one independent line of evidence per headline claim? | C-EVIDENCE 2 | all |
| P-11 | Do abstract and conclusion match the results' scope and strength? | C-EVIDENCE 3 | abstract, conclusion |
| P-12 | Any value beyond established limits or far from prior values, and is it discussed? | C-EVIDENCE 4 | gap, temperature scale |
| P-13 | Is every processing step described with parameters? | C-PROCESSING 1 | Methods |
| P-14 | Are unprocessed data shown for the headline results? | C-PROCESSING 2 | ED Figs 4, 7 |
| P-15 | Do features survive reasonable processing choices? | C-PROCESSING 3 | second-derivative extraction, reference |
| P-16 | Number of devices, cooldowns, spectra stated? | C-STATISTICS 1 | Methods |
| P-17 | Effect sizes with uncertainties? | C-STATISTICS 2 | gap, branch energies |
| P-18 | Selection and exclusion choices disclosed? | C-STATISTICS 3 | 50% threshold, representative spectra |
| P-19 | Is scatter consistent with measurement noise? | C-STATISTICS 4 | spectra, Fig 3d |
| P-20 | Are headline values given with uncertainties? | C-UNCERTAINTY 1 | 21 meV |
| P-21 | Are uncertainties propagated (fits, model assumptions)? | C-UNCERTAINTY 2 | ED Fig 6, HF |
| P-22 | Is calibration described (D, n, temperature, energy axis)? | C-UNCERTAINTY 3 | Methods |

Ad hoc items (benchmarks are sources opened in this run, listed with their citation ids):

| Item | Question | Technique | Benchmark | Where |
|---|---|---|---|---|
| P-23 | Is the photocurrent spectrum shown to track absorption (normalization, raw data, broadening vs a known-gap reference)? | FTIR photocurrent spectroscopy | Yang et al., Science 375, 1295 (2022) [C-011] | Methods, ED 4–6 |
| P-24 | Is beam heating or the true sample temperature addressed? | FTIR photocurrent spectroscopy | Han et al., Nat. Nanotechnol. 19, 181 (2024), temperature scale of the same state [C-001] | Fig 2g |
| P-25 | Are edge-state candidates excluded by transport, and spin order probed by field dependence? | dual-gated transport | Zhang et al., PRL 106, 156801 (2011) [C-003]; Liu et al., Nat. Nanotechnol. 19, 188 (2024) [C-002] | pp.11, 20 |
| P-26 | Are the theory parameters (dielectric constant, broadening) justified and their sensitivity shown? | Hartree–Fock | Lee et al., PRB 112, 235160 (2025) [C-010] | pp.19–20 |

Techniques listed: FTIR photocurrent spectroscopy, dual-gated transport, Hartree–Fock/tight-binding modelling; ad hoc items written for all three. Fabrication and stacking identification (near-field IR, Raman) are routine; no items.

## Part B: Reference triage

Record checks by `verify_citations.py` (2026-12-26). "matches" means first author, year and title agree.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 26 Han 2024 | prior CI/pentalayer; thermal gap comparison | pp.3, 6, 7 | matches | none | high |
| 30 Zhang 2011 | theoretical basis of state classification | pp.3, 11, 14, 20 | matches | none | high |
| 25 Liu 2024 | prior tetralayer LAF | pp.3 | matches | correction (doi:10.1038/s41565-024-01604-6) | medium |
| 38 Zhang 2012 | basis of HF/LAF splitting | pp.12, 19, 20 | matches | none | medium |
| 29 Zhang 2010 | basis of two-band model | p.17 | matches | none | medium |
| 12, 24, 54 | gap-versus-layer comparison | p.7 | matches | none | medium |
| 53 Shi 2020 | thermal activation gap | p.7 | matches | none | medium |
| 55 Liu 2025 | STM gap comparison | p.7 | not checked by script (no DOI given to it) | not checked | high |
| 46 Yang 2022 | broadening in correlated insulators; method | pp.4, 6 | matches | none | medium |
| 51, 52 | gap shrinks with temperature | p.6 | 51 matches; 52 not checked by script | none found for 51 | medium |

Background, low priority: 1–11, 13–23, 27, 28, 31–37, 39–45, 47–50, 56–67. Records checked by script for 1, 3, 31, 32, 33, 34, 35, 39, 45, 47, 48, 49, 50, 56, 59: all match except ref. 32, whose arXiv record is dated 2025 while the reference says 2026. The others were not checked.

Incomplete citations: ref. 57 and ref. 61 lack article numbers. Ref. 56 appears in the list but no citation of it was found in the text.

Relevant uncited work: none identified with a specific source that a reader would need.
