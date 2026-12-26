# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply; no card dropped). Ad hoc items were written for switching-rate spectroscopy and phase-slip fitting, for gate-leakage exclusion, and for the electromechanical simulation was not given separate items (it is covered by P-12).

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code or full analysis detail available? | C-AVAILABILITY | App. D |
| P-3 | Do headline quantities carry uncertainties, carried into derived ones? | C-UNCERTAINTY | Figs. 2-4 |
| P-4 | Are instruments and rate range calibrated and described? | C-UNCERTAINTY | App. A |
| P-5 | Is there a control where the effect should be absent? | C-CONTROLS | Figs. 2a, 4 |
| P-6 | Was measurement order randomized or otherwise protected against drift and expectation? | C-CONTROLS | Sec. II |
| P-7 | Is each ordinary alternative tested by measurement? | C-CONTROLS | Secs. II, App. B-C |
| P-8 | Are processing steps and exclusions described and robust? | C-PROCESSING | App. D |
| P-9 | Does the evidence match the size of each tier-3 claim, with independent lines? | C-EVIDENCE | Sec. III |
| P-10 | Do abstract and conclusion match results? | C-EVIDENCE | Abstract, III |
| P-11 | Do values exceed established limits? | C-EVIDENCE | Fig. 3 |
| P-12 | Are numbers and samples consistent everywhere and recomputable? | C-CONSISTENCY | all |
| P-13 | Do figures show what the text says, with separate data for separate measurements? | C-CONSISTENCY | Figs. 2-4 |
| P-14 | How many independent devices, and what is replication? | C-STATISTICS | Fig. 1 |
| P-15 | Are scatter and fit residuals consistent with counting errors? | C-STATISTICS | Figs. 2-3 |
| P-16 | Are fitted escape exponents stable to the choice of fixed and shared parameters? Benchmark: Aref et al. (C-004) | ad hoc | App. D |
| P-17 | Is the gate leakage measured with resolution matched to the rates that need explaining (tens of fA or lower)? Benchmark: Basset et al. (C-001) | ad hoc | App. B |
| P-18 | Are field emission and its polarity asymmetry assessed for the actual electrode geometry? Benchmark: Rocci et al. (C-002) | ad hoc | App. B, p. 6 |
| P-19 | Are non-leakage-current channels through the remaining solid (phonons) tested? Benchmark: Ritter et al. (C-003) | ad hoc | p. 2 |
| P-20 | Is the zero-gate switching in the expected phase-slip regime, with exponent compared with same-material wires? Benchmark: Aref et al. (C-004) | ad hoc | Fig. 3a |

## Part B: Reference triage

Record check by identifier lookup (`verify_citations.py`): 39 of 39 references with a DOI match (number 21 is a textbook without DOI, not checked). Notices: reference 36 (Forbes and Deane 2007) carries a correction (doi:10.1098/rspa.2008.3001); it supplies the Fowler-Nordheim constants, which were recomputed to the expected values. No retractions found.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 6 Basset | contrast: concave curves under gate; leakage-induced phase slips | pp. 1, 2, 5 | high |
| 8 Rocci | basis for leakage elimination; FN; symmetry | pp. 1, 4, 6 | high |
| 31 Ritter | polarity symmetry as benchmark | p. 6 | high |
| 15 Aref | b = 5/4 carried into quantum regime | p. 5 | high |
| 26 Khlebnikov | theory of b = 5/4 | p. 5 | high |
| 23 Murphy | a = 5/8; exponent table | pp. 4, 11 | high |
| 14 Sahu | phase slips in MoGe | pp. 1, 5 | medium |
| 1 De Simoni | ambipolar suppression | pp. 1, 6 | medium |
| 11, 12 Puglia | electrostatic control of phase slips | pp. 1, 2, 4 | medium |
| 3 Golokolenov | field emission scenario | pp. 1, 4 | medium |
| 25 Forbes et al. | field-enhancement models | pp. 4, 9 | medium |
| 22 Garg | Kramers form | p. 10 | medium |
| 34 Chirolli | crystalline-order proposal | p. 7 | medium |
| 13 Arutyunov | MoGe and intergrain coupling; QPS theory | pp. 1, 11 | medium |

Background, low priority: 2, 4, 5, 7, 9, 10, 16-21, 24, 27-30, 32, 33, 35-40.

Incomplete or placeholder citations: none found.

Relevant work not cited: Alegria et al., High-energy quasiparticle injection into mesoscopic superconductors (arXiv:2005.00584): quasiparticle injection by field emission across vacuum at currents below 0.1 nA (C-008). A reader would expect it in the field-emission discussion.
