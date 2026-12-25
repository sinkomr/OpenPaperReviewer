# 01 Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: dc magnetization, ac susceptibility, R(T) and V(I) transport with I_c extraction, SEM metrology, and a Josephson-network model. Ad hoc items were written for ac susceptibility, I_c(H) interference, the Cu-Nb system and the model.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | fits, field extraction |
| P-3 | Is there a comparison sample or condition where the effect should be absent? | C-CONTROLS | oscillations, double transition |
| P-5 | Is each ordinary alternative tested by measurement? | C-CONTROLS | 3D JJ array |
| P-6 | Does each quantity carry an uncertainty? | C-UNCERTAINTY | critical fields, period, sizes |
| P-7 | Are uncertainties carried into derived values? | C-UNCERTAINTY | xi, lambda, kappa, E_J |
| P-8 | Is the calibration described? | C-UNCERTAINTY | field, Hall sensor |
| P-9 | Same samples and values everywhere? | C-CONSISTENCY | abstract, text, figures, listing |
| P-10 | Can derived numbers be recomputed? | C-CONSISTENCY | Eqs. 5-26, 46-62 |
| P-11 | Do figures show what the text says? | C-CONSISTENCY | all figures |
| P-12 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 1-18 |
| P-13 | Is the evidence proportionate to tier-3 claims? | C-EVIDENCE | oscillations |
| P-14 | Is there more than one independent line of evidence? | C-EVIDENCE | Josephson coupling |
| P-15 | Do conclusions match shown results? | C-EVIDENCE | abstract, conclusion |
| P-16 | Does any value exceed established limits? | C-EVIDENCE | sizes, densities, xi, mass |
| P-17 | Is every processing step described? | C-PROCESSING | characteristic fields, I_c |
| P-18 | Are unprocessed data shown? | C-PROCESSING | I_c(H) |
| P-19 | Do features survive other processing choices? | C-PROCESSING | V criterion, exponent |
| P-20 | Is the number of samples stated? | C-STATISTICS | grain statistics, superconducting data |
| P-22 | Are analysis choices disclosed? | C-STATISTICS | T_cJ labels, fit exponent |
| P-23 | Does the scatter fit the measurement? | C-STATISTICS | M(H), V(I) |
| P-24 | Is I_c(H) plotted with field step well below the period, and is the period read from data? | ad hoc; unverified judgement | Sec. III |
| P-25 | Is the intergranular transition identified by its dependence on ac amplitude or a loss peak? | ad hoc; benchmark C-009 (abstract: intergranular chi' and chi'' studied against ac amplitude) | Figs. 3-6 |
| P-26 | Is a percolating Nb network excluded as the origin of zero resistance in Cu-Nb? | ad hoc; benchmark C-002 | Figs. 14-18 |
| P-27 | Does the measured period agree with an independently measured junction area, including penetration depth? | ad hoc; unverified judgement | Eqs. 57-62 |

Dropped: C-CONTROLS item 2 (blinding) and C-STATISTICS item 2 (significance thresholds), which do not apply.

## Part B: Reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [16] de Almeida et al., Cocoon Effect | sole source for preparation, SEM images and grain statistics | Sec. I, II.I, III | mismatch: cited DOI is truncated; record found as SSRN 10.2139/ssrn.4797006 and arXiv:2309.06385 | none found | high |
| [23] Rosenblatt et al. (and a-f) | theoretical basis of the I_c(H) model | Sec. III | [23d], [23f] match | none found | high |
| [24] Roberge and Fihey | solubility | Sec. II.I | matches | none found | high (bears on the main alternative) |
| [34] Wen et al. | Josephson origin of double transitions; exponential critical-state model | p. 9, p. 29 | matches | none found | medium |
| [47] Bean and Livingston | basis for the "Bean model" | p. 29 | matches | none found | medium |
| [18] Kulkarni et al. | intrinsic Josephson effect; also "Shown in Ref. [18]" for SEM photos | p. 2, p. 7-8 | record matches a fuel-cell anode paper | none found | medium |
| [46] Araujo-Moreira et al. | critical-state models | p. 29 | matches | none found | low |

Background, low priority. Checked by identifier and matching: [3]-[8], [17]. Located by bibliographic search: [11], [14], [20], [21], [25], [39]. Not checked: [1], [2], [9], [10], [12], [13], [15], [19], [22], [26]-[33], [35]-[38], [40]-[45].

### Incomplete or placeholder citations

- "Ref. [XX]" stands for the Cu20 phase diagram, the I_c(H) diagram and the fitted curve (p. 30-33).
- "Ref. [18]" and "Ref. [16]" are given where figures of this paper are expected (p. 7-8, 33).
- "figure 26", "graph 25", "graph 15" and "graphic of the 5 and 6" do not exist in the paper.
- [44] (Lawrence and Doniach, a layered-superconductor model) is cited for the granular-network Hamiltonian, Eq. 27; recalled, not opened.

### Relevant work not cited

None named. The paper's own [23] and [24] already carry the most relevant prior work.
