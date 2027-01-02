# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards: all seven apply. Items on biological blinding or image duplication are kept only where they make sense for STM data. Techniques: (T1) scanning tunnelling spectroscopy, (T2) MHz shot-noise spectroscopy with an STM, (T3) Fano-factor discrimination of sub-gap states. Ad hoc items written for T2 and T3; T1 is covered by the core cards.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available or described enough to redo? | C-AVAILABILITY | data statement, Supplement |
| P-2 | Do quantities carry uncertainties whose origin is stated? | C-UNCERTAINTY | Figs. 2c,f; 3g–i |
| P-3 | Are calibration and model uncertainties carried into F*? | C-UNCERTAINTY | F* extraction |
| P-4 | Is there a case where the effect should be absent, shown absent? | C-CONTROLS | calibration, outside gap, in-gap null |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Discussion |
| P-6 | Is each processing step (fit, normalisation) described? | C-PROCESSING | noise fit |
| P-7 | Does each headline claim have independent lines of evidence? | C-EVIDENCE | defects #A, #B |
| P-8 | Are conclusions stated no more strongly than the results? | C-EVIDENCE | abstract, conclusions |
| P-9 | Are samples, values and figures consistent and recomputable? | C-CONSISTENCY | text vs Figs. 2, 3 |
| P-10 | Number of independent defects, and how chosen? | C-STATISTICS | five-defect claim |
| P-11 | Is scatter consistent with the stated error bars? | C-STATISTICS | Figs. 2, 3 |
| P-12 | Is the noise model validated at V = 0, where only thermal and circuit terms remain, and where F* = 1 is expected? | ad hoc T2; benchmark Massee et al. 2018 (arXiv:1806.00372) | Fig. 2b,e |
| P-13 | Is the dynamical-resistance correction and its accuracy given for low junction resistance? | ad hoc T2; benchmark Massee et al. 2018 | F* extraction |
| P-14 | Is F* defined, and are the transparency, linewidth and bias conditions for the expected Majorana value met and shown? | ad hoc T3; benchmark Perrin et al. (arXiv:2011.06893) | criterion |
| P-15 | Is the effect of quasiparticle relaxation (lifetime) on F* modelled for the states measured? | ad hoc T3; benchmark Thupakula et al. (arXiv:2111.04749) | interpretation |

## Part B: Reference triage

Records with DOIs constructed from the printed journal, volume and page were checked with `verify_citations.py`: [16], [22], [28], [31], [32], [44], [45], [47], [48], [49], [52] match; no notices reported. [34] was not checked against a registry record (the DOI tried was not found; the work was opened as arXiv:2310.06030, whose title differs from the published one).

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [44] Perrin et al. | theoretical basis of the diagnostic | p. 1 | matches | high |
| [48] Thupakula et al. | basis for F* behaviour of YSR states | pp. 1, 3 | matches | high |
| [49] Ohnmacht et al. | same | p. 1 | matches | high |
| [31] Ge et al. | prior noise study, comparison | p. 1 | matches | high |
| [45] Massee et al. | basis of the noise method | p. 2 | matches | medium |
| [32] Chatzopoulos et al. | tip electric field shifts YSR states | p. 2 | matches | medium |
| [34] Uldemolins et al. | same | p. 2 | not checked | medium |
| [52] Ronen et al. | Poissonian quasiparticle tunnelling | p. 2 | matches | low |

Background, low priority, not checked beyond the reference list (no identifiers printed): [1]–[15], [17]–[21], [23]–[27], [29], [30], [33], [35]–[43], [46], [51], [53]; [16], [22], [28], [47] match.

Incomplete citations: [50] gives a placeholder Supplemental Material URL.

Relevant uncited work: none named (a web search found no experimental noise study of a near-zero YSR state beyond those cited; the search was not exhaustive).
