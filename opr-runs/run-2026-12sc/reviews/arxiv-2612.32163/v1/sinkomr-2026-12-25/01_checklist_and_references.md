# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: availability, uncertainty, controls, processing, evidence, consistency, statistics. Dropped items: protection against expectation (blinding) - digital logic tests against a fixed truth table; effect sizes against thresholds (no significance tests); robustness to processing choices (no data processing beyond amplification is described).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | p. 9 |
| P-2 | Do measured and simulated numbers carry uncertainty or a stated spread? | C-UNCERTAINTY | margins, energies |
| P-3 | Is there a like-for-like comparison (same process, same function) behind each energy ratio? | C-CONTROLS | Fig. 3b |
| P-4 | Are output waveforms compared with the expected result for every input, with inputs shown? | C-CONTROLS | Figs. 2h, 3d, 4c |
| P-5 | Are the processing and acquisition steps of the waveforms described? | C-PROCESSING | Figs. 2h, 3d, 4c |
| P-6 | Does each abstract and conclusion statement trace to a result of the same scope? | C-EVIDENCE | abstract, conclusions |
| P-7 | Do values beyond known limits appear, and are they accounted for? | C-EVIDENCE | beta_c ~890 beyond fmax |
| P-8 | Do numbers recompute, and do figures show what the text says? | C-CONSISTENCY | all |
| P-9 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 2h, 3d, 4c |
| P-10 | How many chips and runs stand behind each demonstration? | C-STATISTICS | Figs. 2-4 |
| P-11 | Is the baseline circuit of the energy comparison specified? (benchmark: ref 33, C-005) | ad hoc: energy simulation | p. 5-6 |
| P-12 | Are thermal noise and fabrication spread considered for energy and errors? (benchmark: Herr 2025, C-002) | ad hoc: AQFP energy | p. 5-6 |
| P-13 | Is operation shown at or near the frequency of the energy claim? (benchmark: MANA, C-010; ref 40, C-007) | ad hoc: AQFP testing | pp. 5-7 |
| P-14 | Is energy measured, or only simulated, and is this said? (benchmark: ref 40, C-007) | ad hoc: AQFP testing | pp. 5-7 |
| P-15 | For a processor demonstration, which functions run on chip and which are emulated? (benchmark: MANA, C-010) | ad hoc: processor demonstration | p. 7 |

Techniques with ad hoc items: numerical energy simulation of AQFP circuits; low-temperature functional testing; processor demonstration.

## Part B: Reference triage

Record checks were made with scripts/verify_citations.py on 2026-12-25 for the entries with identifiers (identifiers found by Crossref search where the paper gives none).

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 21 | thermal noise does not change mean dissipation; typical parameters | pp. 1, 5 | high |
| 23 | prior reversible full adder; irreversible > 100 kBT | pp. 1, 2, 5 | medium |
| 27 | RQFP is reversible, sub-kBT | pp. 1, 2 | high |
| 28 | erasure costs alpha*fop + kBT ln2; weak-coupling buffers | pp. 1, 2, 5 | high |
| 32 | data erasure as an irreversible process | p. 2 | medium |
| 33 | energy method; irreversible > 100 kBT | pp. 2, 5 | medium |
| 34 | reversible gates dissipate at finite frequency | p. 2 | medium |
| 40 | ten input vectors; averaging; prior adder | pp. 5-7 | high |
| 43 | Rsg/Rn > 15 at 15 kA/cm2, basis of the 12% figure | pp. 5, 8 | high |
| 29-31 | earlier reports of quasi-reversible design by the same group | p. 2 | medium (not accessible) |

Background, low priority (not individually checked; 2, 15 and 16 had record checks only, see below): 1-20, 22, 24-26, 35-39, 41, 42, 44-49.

Incomplete citations: none found; refs 29-31 are a report, a conference talk and a thesis, the first two without a persistent identifier.

Relevant work not cited: C. L. Ayala et al., MANA AQFP microprocessor, IEEE J. Solid-State Circuits (2021), doi:10.1109/JSSC.2020.3041338 - an earlier AQFP microprocessor with register file, ALU, branching at 100 kHz and a high-speed breakout up to 2.5 GHz (abstract read; C-010). A reader would expect it in the microprocessor section.

### Record checks

- matches: 15, 16, 21, 23, 26, 27, 28, 32, 33, 34, 40, 43 (and the uncited MANA paper). No correction or retraction notice was reported by the script for any of them.
- not found: 2 (doi:10.71468/P1WC7Q; the lookup returned no record. It supports background only; this is not evidence that the report does not exist).
- not checked: all other entries (no identifier given; background).
