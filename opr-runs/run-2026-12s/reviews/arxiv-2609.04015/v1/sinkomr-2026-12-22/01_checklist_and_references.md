# Checklist and reference triage

Techniques: DART-PFM imaging, switching-spectroscopy PFM (SS-PFM), LLM-agent control of an instrument. Ad hoc items are written for SS-PFM and for agentic autonomous experiments. No core card was dropped.

## Part A: Checklist

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code deposited with identifiers, and could they be read? | C-AVAILABILITY | p.20 |
| P-2 | Is the analysis (criterion scores, novelty, quality metrics) described well enough to repeat? | C-AVAILABILITY | Sec. 6 |
| P-3 | Are uncertainties given and carried through? | C-UNCERTAINTY | Tables S6, S11 |
| P-4 | Is the PFM amplitude calibration described? | C-UNCERTAINTY | Sec. 6.1 |
| P-5 | Is there a comparison in which the claimed benefit should be absent (scripted, random or fully agentic baseline)? | C-CONTROLS | Sec. 3.4 |
| P-6 | Were analysis choices protected from expectation (rules fixed in advance)? | C-CONTROLS | S3 |
| P-7 | Are ordinary alternatives for headline interpretations tested? | C-CONTROLS | Sec. 3.5 |
| P-8 | Are all processing steps described? | C-PROCESSING | Sec. 6 |
| P-9 | Are raw data shown or available? | C-PROCESSING | Figs. 5, 8E |
| P-10 | Do results survive reasonable changes of thresholds and parameters? | C-PROCESSING | Sec. 3.5 |
| P-11 | Is the strength of evidence in proportion to the tier-3 claim? | C-EVIDENCE | Sec. 3.5 |
| P-12 | Do conclusions match results, and is there a second line of evidence? | C-EVIDENCE | Abstract, Sec. 5 |
| P-13 | Are values and descriptions consistent between text, figures and SI? | C-CONSISTENCY | all |
| P-14 | Can quoted numbers be recomputed? | C-CONSISTENCY | Tables S10, S11 |
| P-15 | Do separate panels show separate data? | C-CONSISTENCY | Figs. 5, 8 |
| P-16 | Is the number of independent runs and sites stated, and enough? | C-STATISTICS | Sec. 6.3 |
| P-17 | Are effect sizes, confounders and dependence between sites handled? | C-STATISTICS | Fig. 9 |
| P-18 | Are stopping and selection rules disclosed? | C-STATISTICS | Sec. 6.2 |
| P-19 | Is SS-PFM hysteresis tested against electrostatic and charge-injection origins (on/off field, read bias, AC amplitude)? | ad hoc [C-001, C-002] | Sec. 3.2, 3.4 |
| P-20 | Are loops saturated, or is the dependence on bias window reported, before coercive voltages are compared? | ad hoc [C-001] | Sec. 3.4 |
| P-21 | Is an autonomous selection strategy compared with a simple baseline? | ad hoc [C-009] | Sec. 3.4 |
| P-22 | Is the reliability of the LLM agent evaluated over repeated trials of the whole task? | ad hoc [C-003] | Sec. 3.4 |

## Part B: Reference triage

Record checks by `verify_citations.py` where a DOI or arXiv id was supplied from the paper's details. No notices appeared on the records found.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 40 | one of three supports: LLM reasoning brittle | Sec. 1 | matches (arXiv 2024; cited as ICLR 2025) | medium |
| 41 | one of three supports: LLM run-to-run variation | Sec. 1 | matches | medium |
| 42 | one of three supports: LLM unsupported statements, planning limits | Sec. 1 | matches | medium |
| 23 | task-level evaluation and safety of agents | Sec. 1 | matches | medium |
| 50 | basis of the SS-PFM method | Sec. 3 | matches | medium |
| 49 | basis of DART-PFM | Sec. 3 | matches | medium |
| 45 | autonomous chemical research with LLMs | Sec. 1 | matches | low |

Background, low priority, record matches: 14, 15, 16, 17, 18, 21 (first author recorded as "M. Bran"), 24, 32, 34, 48, 51, 54. Background, low priority, not checked: 1-13, 19, 20, 22, 25-31, 33, 35-39, 43, 44, 46, 47, 52, 53.

Incomplete or placeholder citations: none found.

Relevant work not cited: Balke et al., ACS Nano 9, 6484 (2015), and Vasudevan et al., Appl. Phys. Rev. 4, 021302 (2017), [C-001, C-002], on non-ferroelectric origins of PFM hysteresis, which bear on any reading of the loops; Slautin et al., arXiv:2605.06839, [C-010], an LLM-evaluator loop for autonomous PFM, which a reader would expect beside the architecture claim.
