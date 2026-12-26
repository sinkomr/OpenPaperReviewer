# Checklist and reference triage

## Part A: Checklist

Techniques: swept-frequency microwave transmission of a superconducting resonator; circle or line-shape analysis to get Q; electrothermal (Rothwarf-Taylor) modelling and fitting. Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available or the analysis repeatable? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties, carried through to fit parameters? | C-UNCERTAINTY | Figs.6, 8b, Table 1 |
| P-3 | Is calibration (power reference, transmission normalisation) described? | C-UNCERTAINTY | Sec.3 |
| P-4 | Are there controls that separate quasiparticle heating from other power effects? | C-CONTROLS | Sec.3 |
| P-5 | Are processing steps described (background, rotation, Q extraction)? | C-PROCESSING | Figs.5-8 |
| P-6 | Does each headline claim have evidence in proportion, and conclusions match results? | C-EVIDENCE | Abstract, Sec.4 |
| P-7 | Do plotted values respect established limits (model bounds, thermal quasiparticle theory)? | C-EVIDENCE | Fig.8b, Table 1 |
| P-8 | Are values, axis labels and figure content consistent with the text? | C-CONSISTENCY | all figures |
| P-9 | Are sample size and fit choices disclosed? | C-STATISTICS | Sec.3 |
| P-10 | Is the line-shape asymmetry and background removed or modelled before extracting Q? | ad hoc; benchmark Khalil et al. (2012), Probst et al. (2015) | Figs.5, 8 |
| P-11 | Is the complex-plane data compared point by point with the model, not only peak values? | ad hoc; benchmark Probst et al. (2015) | Fig.8a |
| P-12 | Is power on chip (not at the VNA) stated, and local heating of chip and stages considered? | ad hoc; benchmark de Visser et al. (2010), unverified judgement for the stage-heating part | Sec.3 |
| P-13 | Is the fitted thermal quasiparticle density compared with BCS expectation? | ad hoc; benchmark Thomas et al. (2020), Eq.62 | Table 1 |
| P-14 | Is the model's line shape able to produce the measured traces? | ad hoc; unverified judgement (internal logic) | Fig.7a |

No core card was dropped. Items on randomisation and blinding do not apply to a single-device sweep.

## Part B: Reference triage

| Ref | Role | Where | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [20] Thomas et al. 2020 | theoretical basis (same quartic) | pp.3-4 | matches | none found | high |
| [26] Sun et al. 2026 | basis of model; temperature degradation | p.3, p.8 | matches | none found | high |
| [15] Guruswamy et al. 2015 | basis of generation term | p.3 | matches | none found | high |
| [9] de Visser et al. 2010 | heating picture | p.2 | matches | none found | medium |
| [10] Goldie and Withington 2012 | indirect pair breaking | p.2 | matches | none found | medium |
| [23] Mattis and Bardeen 1958 | thermal quasiparticle theory | pp.3, 8 | matches | none found | medium |
| [16], [28], [29] | support "similar temperature-dependent degradation" | p.8 | matches ([29] DOI found by title-less author search) | none found | medium |
| [6] Swenson et al. 2013 | reactive nonlinearity | p.2 | matches | none found | low |

Background, record matches (low): [1], [2], [3], [4], [5], [7], [8], [11], [12], [14], [17], [18], [19], [22], [24], [25], [27]. Not checked (no DOI or arXiv identifier): [13], [21]. The first DOI tried for [8] and for [24] was this review's own guess and was wrong; the records above were then found by title search.

Incomplete citations: [21] and [29] are thin (no article number for [29]); no placeholders.

Uncited relevant work: Khalil et al. is cited as [22] for Eq.1 but its asymmetry treatment is not applied. Probst et al. (2015), arXiv:1410.3365, on calibrating and circle-fitting complex resonator data, would be expected for Fig.8.
