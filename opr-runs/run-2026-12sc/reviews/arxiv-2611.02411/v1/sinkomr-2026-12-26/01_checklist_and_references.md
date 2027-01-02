# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: N-S tunnelling spectroscopy in a gated hybrid nanowire (ad hoc items written); gate-map/gate-cross-talk analysis (covered by the same items); MBE growth (no items: no claim is about growth quality).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available and complete enough to redo the figures? | C-AVAILABILITY | Data statement |
| P-2 | Do quoted quantities (Δ, g, fields, ranges) carry uncertainties and an extraction rule? | C-UNCERTAINTY | Figs. 1-3 |
| P-3 | Is instrument correction (bias offset, series resistance) described? | C-UNCERTAINTY, C-PROCESSING | all dI/dV |
| P-4 | Is there a control where robust ZBPs should be absent, and is it informative? | C-CONTROLS | weak coupling, device 2 |
| P-5 | Are ordinary alternatives (trivial Andreev states, quasi-Majoranas, disorder) tested by measurement? | C-CONTROLS | ZBPs |
| P-6 | Is each conclusion stated no more strongly than its result? | C-EVIDENCE | abstract, conclusion |
| P-7 | Do values agree between figures and sections for the same conditions? | C-CONSISTENCY | Δ, field ranges |
| P-8 | Are the number of devices and the selection of gate settings disclosed? | C-STATISTICS | all |
| P-9 | Is the zero-bias pinning quantified against peak width, temperature and excitation (position, width, height versus B and gate)? | ad hoc; benchmark C-016 (Pan and Das Sarma 2020) | Figs. 2, 3 |
| P-10 | Are dot-induced or disorder-induced coalescing states considered for every "robust" peak? | ad hoc; benchmark C-015 (Liu et al. 2017) | Figs. 2, 3 |
| P-11 | Is gap "hardness" given as a number (subgap over above-gap conductance)? | ad hoc; benchmark C-017 (Takei et al. 2013) | Fig. 1 |
| P-12 | Is the gate action on µ separated from its action on coupling? | ad hoc; benchmark C-005 (de Moor et al. 2018) | Figs. 1, 2, S6 |

No core card dropped. Statistical significance testing does not apply.

## Part B: Reference triage

Record check: `verify_citations.py` on DOIs rebuilt from the printed journal, volume and article numbers (the list prints no DOIs). 60 matched; [13], [45] mismatches came from DOIs the reviewer built wrongly and are not errors in the paper; [12] differs only in how the collective author is registered; [40], [57] year flags arise from text parsing; [46], [50], [53] have no registry record under the built DOI (not checked); [71] is a DataCite DOI, opened directly.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [3] Mourik 2012 | III-V benchmark; background | p.1; onset comparison implicitly | matches | none | high |
| [7] Gül 2018 | source for "g typically <10" | p.3 | matches | correction (10.1038/s41565-024-01602-8) | high |
| [31] Vaitiekėnas 2018 | gate-tunable coupling in InAs-Al | p.1, p.2 | matches | none | high |
| [32] de Moor 2018 | gate-tunable coupling in InSb-Al | p.1, p.2 | matches | none | high |
| [42] Gao 2024 | sole support: interlayer and ZBPs; no-interlayer gap | p.2, p.4 | matches | none | high |
| [17] Prada 2012 | theory for non-robust then robust ZBPs | p.3 | matches | none | medium |
| [4] Deng 2016 | method (CP gate line), g comparison | p.3, p.4 | matches | none | medium |
| [63], [64], [65] | robustness as indicator | p.4 | matches | none | medium |
| [66], [67] | crossover and gap visibility | p.4 | matches | none | medium |
| [52] Zhang 2026 | orbital g enhancement | p.3 | not checked (no DOI built) | none found | low |
| [59] Winkler 2017 | orbital g | p.3 | matches | none | low |
| [60], [61] | orbital g | p.3 | matches | [60]: expression of concern (10.1126/science.abl5286) and erratum [61] | low (one of four supports) |

Background, low priority: [1,2,5,6,8-16,18-30,33-41,43-51,53-58,62,68-70]. Notices found among them: [11] correction, [22] correction. None carries a claim alone.

Incomplete or placeholder citations: none. [62] is a footnote, not a work.

Relevant work not cited: none that changes a claim.
