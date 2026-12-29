# Phase 1: checklist and reference triage

Techniques that matter to the headline claims: in-air heavy-ion irradiation with in-situ current monitoring; J–V parameter extraction; C–V profiling; fitting of current transients; leakage-conduction model fitting. Ad hoc items are written for the last four.

## Part A: checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available in a stated repository? | C-AVAILABILITY | Data statement |
| P-2 | Are the analyses (fits, parameter extraction) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | Figs. 2, 4 |
| P-3 | Does each derived quantity carry an uncertainty or a repeatability estimate? | C-UNCERTAINTY | n, ΦB, Ron, N, τ, R^2 |
| P-4 | Are instruments, C–V frequency, ε_r and extraction constants stated? | C-UNCERTAINTY | p. 4–5 |
| P-5 | Is there a control in which the effect should be absent (dummy channel, unbiased or unirradiated diode, beam without device)? | C-CONTROLS | Fig. 3 |
| P-6 | Are ordinary alternatives for each headline interpretation tested by measurement? | C-CONTROLS | pp. 6–9 |
| P-7 | Do fitted features survive changes of window and model? | C-PROCESSING | Fig. 4 |
| P-8 | Is the strength of evidence in proportion to the mechanism claimed? | C-EVIDENCE | Fig. 5 |
| P-9 | Does more than one kind of measurement support each headline claim? | C-EVIDENCE | whole paper |
| P-10 | Do abstract and summary stay within the body's results? | C-EVIDENCE | p. 1, pp. 10–11 |
| P-11 | Same samples and values everywhere? | C-CONSISTENCY | text, Figs. 1–3 |
| P-12 | Do quoted derived numbers follow from the plotted data? | C-CONSISTENCY | Figs. 2a, 2g, 4 |
| P-13 | Do figures show what the text says, with correct labels? | C-CONSISTENCY | Figs. 1–5 |
| P-14 | How many independent devices stand behind each result? | C-STATISTICS | whole paper |
| P-15 | Is scatter in keeping with the measurement, and are calculated curves marked? | C-STATISTICS | Figs. 2–4 |
| P-16 | Is the apparent doping profile and its integral taken from reverse bias, over identical limits before and after? Benchmark: C–V doping profiles used for carrier removal in McGlone et al. [C-002]. | ad hoc (C–V) | Fig. 2g |
| P-17 | Is the measured beam-on current compared with the charge the ions can create? Benchmark: unverified judgement. | ad hoc (in-situ current) | Fig. 3 |
| P-18 | Are two-exponential times compared with other decay laws and fitted with free parameters? Benchmark: unverified judgement. | ad hoc (transients) | Fig. 4 |
| P-19 | Is a leakage mechanism identified with temperature-dependent I–V, not the R^2 ranking at one temperature alone? Benchmark: unverified judgement; Bu et al. [C-009] used I–V–T. | ad hoc (conduction fits) | Fig. 2f |
| P-20 | Are several devices measured per condition? Benchmark: Ai et al. analysed at least ten electrodes per fluence [C-001]. | ad hoc (radiation damage) | whole paper |

No core card was dropped. The randomization/blinding question of C-CONTROLS does not apply to a single-device experiment.

## Part B: reference triage

Record checks by identifier (verify_citations.py, 2026-12-27). The paper prints no DOIs; DOIs were found by title search.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 24 (Zhang 2025, Kr ions) | nearest prior work on TAT leakage after heavy ions | p. 2 | matches | none found | high |
| 25 (Ai 2021, Ta ions) | nearest prior work on degradation and carrier removal | p. 2 | matches | none found | high |
| 19 (Gui 2025, Kr ions, 100 V) | single-event/leakage background at the same bias | p. 2 | matches | none found | medium |
| 23 (McGlone 2023, protons) | radiation-induced defects | p. 2 | matches | none found | medium |
| 26, 27 | basis of single-exponential model | p. 8 | 26 found under doi:10.1063/1.5091663; 27 matches | none found | medium |
| 28, 29 | basis of double-exponential model | p. 8 | match | none found | medium |
| 16 (Chen 2022) | cited with [15] for leakage, carrier removal, failure under irradiation | p. 2 | matches; printed as a web-page title with "(n.d.)", no authors | none found | medium |
| 21, 22 | single-event burnout background | p. 2 | match | none found | low |
| 1, 9, 11, 15 | background | p. 2 | match | none found | low |

Background, low priority, record not checked: 2–8, 10, 12–14, 17, 18, 20.

Incomplete citations: ref 16 (no authors, journal volume or year as printed). Ref 16 also concerns a perovskite–electrode contact under light, not energetic-particle damage.

Relevant work not cited: none named.
