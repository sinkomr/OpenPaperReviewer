# Methods deep-dive

## Topic 1: SS-PFM loop acquisition and what the loops measure

**What the paper does.** Off- and on-field DART SS-PFM at 0.5 Hz, 30 ms, 3 cycles; peak bias raised to 4.5 V and held (S4.2).

**What standard practice requires.** Tests that separate ferroelectric switching from electrostatic and injected-charge response, and attention to bias-window dependence [C-001, C-002].

**Assessment.** Gap. Holding one waveform for comparability is sound. No saturation, read-bias or AC-amplitude test; opposite chirality of on- and off-field loops is not discussed; amplitude calibration behind 'pm' is not described.

**Claims affected.** D-05, E-04.

**What would close it.** Bias-window series, cKPFM or read-bias check, stated calibration.

## Topic 2: Autonomous selection and stopping

**What the paper does.** One criterion and max/min/diverse per decision; deterministic pick; agent-decided stop; cap 25.

**What standard practice requires.** Comparison of a selection strategy with a baseline [C-009]; repeated trials of an LLM agent [C-003].

**Assessment.** Gap for stopping and benefit; sound in that picks, maps and waveform are recorded and the validity map's effect was ablated (Fig. 9B). The action space cannot request a joint condition on two criteria.

**Claims affected.** A-04, D-03, D-04, E-02.

**What would close it.** Repeated runs, random and max-min baselines, a joint-criterion action.

## Topic 3: Criterion construction and reproducibility

**What the paper does.** An agent writes code for scores; four repeats compared by name and pixel correlation (Table S4).

**What standard practice requires.** Report agreement of the quantity that drives decisions.

**Assessment.** Sound in reporting the low agreement openly and masking the artifact band. Gap: score definitions are not in the paper, and the autonomous run's criteria come from one draw.

**Claims affected.** A-04, B-05.

**What would close it.** Publish the generated code in the SI; show how picks change between code draws.

## Topic 4: Repeatability of loop review

**What the paper does.** 7 loops x 10 reviews; labels and keyword themes.

**What standard practice requires.** Text coding validated against the texts.

**Assessment.** Labels and confidence spread: sound. Keyword themes: gap (negation). Bias windows of the seven loops differ and are not stated.

**Claims affected.** C-02, C-04.

**What would close it.** Structured theme fields; acquisition table.

## Topic 5: Statistics of the structure-property trends

**What the paper does.** Correlations over 13 adaptively chosen sites in one frame (Fig. 9D, E).

**What standard practice requires.** Account for confounding and dependence between sites.

**Assessment.** Fig. 9E is reported correctly in the figure but not in the text; Fig. 9D's trend is confounded. No uncertainties on loop descriptors.

**Claims affected.** E-04, E-05.

**What would close it.** Designed or grid sampling; uncertainties from cycle-to-cycle scatter.

## Topic 6: Consistency and availability

**What the paper does.** Code on GitHub, data and notebook on Zenodo (p.20). Neither was read in this review: the Zenodo host was not reachable and the code repository was outside the session's scope.

**What standard practice requires.** Consistent labels and references.

**Assessment.** Deposit identifiers are given (sound). Slips: two sections numbered 2.2, no 3.3, references to nonexistent 'Section 2.3' and '2.2.1'; Sec. 3.5 cites Fig. 9D for what is 9F and 9E,F for 9D,E; S1 says the notebook reproduces Figures 3-8 of the main text although there is a Figure 9; Fig. 7E gives 18/14/68% where Note S1 gives 17/14/69%.

**Claims affected.** D-09.

**What would close it.** Editorial correction.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code deposits | not enough detail to tell | Topic 6 |
| P-2 | Analysis repeatable from text | departs | Topic 3; C-04 |
| P-3 | Uncertainties | departs | Topic 5 |
| P-4 | Amplitude calibration | departs | Topic 1 |
| P-5 | Baseline or null | departs | Topic 2; D-04 |
| P-6 | Rules protected from expectation | not enough detail to tell | C-04 |
| P-7 | Alternatives for headline reading | departs | E-02 |
| P-8 | Processing described | not enough detail to tell | Topic 3 |
| P-9 | Raw data shown | complies | Figs. 5, 8E |
| P-10 | Robust to thresholds | complies | E-01 |
| P-11 | Evidence for tier-3 claim | departs | E-02 |
| P-12 | Conclusions match results | departs | A-04, D-03, E-05 |
| P-13 | Internal consistency | departs | Topic 6; C-02, E-05 |
| P-14 | Numbers recomputable | complies | E-03, E-04; D-04 (0.41 not reproduced) |
| P-15 | Separate panels, separate data | complies | Figs. 5B, 8E |
| P-16 | Independent runs stated and enough | departs | A-04 |
| P-17 | Confounding and dependence | departs | E-04 |
| P-18 | Stopping rules disclosed | departs | D-03 |
| P-19 | Electrostatic and injection tests | departs | D-05 |
| P-20 | Saturation or bias window | departs | D-05 |
| P-21 | Selection against baseline | departs | Topic 2 |
| P-22 | Repeated trials of whole task | departs | A-04 |

## Effect on verdicts

No verdict changed.
