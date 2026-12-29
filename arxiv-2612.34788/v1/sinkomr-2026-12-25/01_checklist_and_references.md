# Checklist and reference triage

## Part A: Checklist

Techniques: nanostructure DC/differential transport with polarity reversal (ad hoc items written), electrothermal finite-element simulation (ad hoc), hydrodynamic estimates (covered by core items).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data for the main results available? | C-AVAILABILITY | p. 9 |
| P-2 | Is the analysis (I–V reconstruction, bath correction) described well enough to repeat? | C-AVAILABILITY, C-PROCESSING | p. 3–4, Supp. I–III |
| P-3 | Is uncorrected data shown beside corrected data for the headline results? | C-PROCESSING | Figs. 3–6 |
| P-4 | Do the features survive reasonable changes of correction? | C-PROCESSING | Figs. 4, 6 |
| P-5 | Do reported quantities carry uncertainties, propagated into derived values? | C-UNCERTAINTY | Table I, Eq. (2) |
| P-6 | Are thermometer and electronics calibration described? | C-UNCERTAINTY | p. 4 |
| P-7 | Is there a control in which the effect should be absent, at matched conditions? | C-CONTROLS | Fig. 4, 5, 6 |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. III–IV |
| P-9 | Is the number of independent devices stated? | C-STATISTICS | all |
| P-10 | Does the scatter fit the stated error bars? | C-STATISTICS | Figs. 3, 4, 6 |
| P-11 | Do conclusions rest on effect sizes relative to uncertainty? | C-STATISTICS | Figs. 4, 6 |
| P-12 | Are samples, values and definitions the same everywhere? | C-CONSISTENCY | whole paper |
| P-13 | Can derived numbers be recomputed? | C-CONSISTENCY | Secs. II, IV |
| P-14 | Do figures show what the text says? | C-CONSISTENCY | Figs. 3–6 |
| P-15 | Are separate measurements shown with separate data? | C-CONSISTENCY | Figs. 5d, 6 |
| P-16 | Is each conclusion stated no more strongly than its result, with more than one line of evidence? | C-EVIDENCE | Sec. V |
| P-17 | Is a thermoelectric attribution tested by changing what a thermovoltage depends on (geometry on replicate devices, contacts, frequency) rather than by simulation alone? Benchmark: Nagata et al. (C-005), Zhang et al. (C-006), Terashima et al. (C-007) | ad hoc | Secs. III–IV |
| P-18 | Is the simulated temperature field checked against a quantity sensitive to it? Unverified judgement | ad hoc | Fig. 5 |
| P-19 | Are the doping level and Seebeck inputs of the model tied to the measured film? Benchmark: Obertelli et al. (C-002) | ad hoc | p. 6 |

No core card dropped. No tier-3 claim, so the tier-3 item of C-EVIDENCE and the limits item (P-16 covers) were not listed separately.

## Part B: Reference triage

Record checks were run with verify_citations.py on 2026-12-25 for [1]–[10], [12]–[33], [35]–[55], [57]–[66] and [68]; all match, and no correction or retraction was reported. ([5] matched after a wrong first lookup by this review was replaced.) Not checked: [11] (patent), [34], [69] (books), [56] (software), [67].

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [57] | source of Seebeck values in the model | p. 6 | matches | high |
| [58] | doping dependence of Seebeck coefficient | p. 7, 8 | matches | high |
| [39], [40] | precedent for thermoelectric attribution | p. 2, 8, 9 | matches | high |
| [47] | source of number (v_F, l_MR) | p. 3 | matches | medium |
| [12], [60], [61] | Reynolds-number and relaxation criteria | p. 7–8 | matches | medium |
| [35] | theoretical basis of Re | p. 3 | matches | medium |
| [62], [63] | basis and input of the inertial estimate | p. 8 | matches | high |
| [14] | comparison (GaAs drift velocity) | p. 8 | matches | medium |
| [48], [49] | benchmark for thermal boundary conductance | p. 4 | matches | medium |
| [50]–[54] | justification for 10 nm films and single valve | p. 5 | matches | medium |
| [41] | precedent, spurious thermoelectric signals | p. 2, 8 | matches | medium |

Background, low priority: [1]–[10], [13], [15]–[34], [36]–[38], [42]–[46], [55], [59], [64]–[69].

Incomplete citations in the text: none found.

Relevant work not cited: Terashima et al., arXiv:2502.08928 (C-007), a normal-state case of apparent nonreciprocity traced to Joule heating at contacts and the thermoelectric effect by correlating signals with contact resistance.
