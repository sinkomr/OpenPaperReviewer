# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: constant-current STM topography, spatial (geometric-phase type) lock-in analysis, STS line spectroscopy, tip-pulse manipulation. Ad hoc items are written for the lock-in analysis, STS and manipulation.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis code available? | C-AVAILABILITY | Data statement |
| P-2 | Do derived numbers carry uncertainties and a noise floor? | C-UNCERTAINTY | Figs. 1f, 3 |
| P-3 | Is the calibration behind the field axis given and carried through? | C-UNCERTAINTY | App. B |
| P-4 | Are controls shown for the headline effects (before image, second crystal batch, polarity)? | C-CONTROLS | Figs. 1, 4; App. A |
| P-5 | Are ordinary alternatives tested by a measurement? | C-CONTROLS | Discussion |
| P-6 | Is each processing step described and robust? | C-PROCESSING | Figs. 2, 3 |
| P-7 | Is the evidence for tier-3 claims strong enough, and conclusions matched to results? | C-EVIDENCE | Abstract, Discussion |
| P-8 | Do values, symbols, units and figure references agree? | C-CONSISTENCY | whole paper |
| P-9 | Are numbers of trials, sites, tips and samples stated? | C-STATISTICS | Figs. 1f, 4 |
| P-10 | Is the lock-in displacement field corrected for drift and scan distortion before it is read as atomic motion? (benchmark: Lawler et al., Nature 466, 347, who correct picometre-scale drift from the topograph; C-009) | ad hoc | Fig. 3 |
| P-11 | Is the lock-in phase shown to be insensitive to changes of intra-cell contrast? (unverified judgement) | ad hoc | Fig. 3 |
| P-12 | Are spatial differences in dI/dV checked for the setpoint (tip-height) effect? (benchmark: Kohsaka et al., Science 315, 1380; C-010) | ad hoc | Fig. 2 |
| P-13 | Are field, bias energy, current and power varied independently to identify the control variable? (unverified judgement) | ad hoc | Fig. 1f |

No core card was dropped.

## Part B: Reference triage

Records were checked by DOI (scripts/verify_citations.py): all 38 resolve to the cited work and no notice was reported. The one flag, [1] (record year 2022, cited 2023), is an online-versus-issue year.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [3] Fei 2018 | FE switching; field-driven sliding | intro | matches | high |
| [4] Yang 2018 | 72 pm sliding for reversal | Discussion | matches | high |
| [14] Sie 2019 | 2.2 pm topological transition; optical sliding | intro, Discussion | matches | high |
| [31] Dai 2015 | τ and onset density | Discussion, App. E | matches | high |
| [13] Sharma 2019 | bulk FE control | intro | matches | medium |
| [22] Kim 2017 | stacking against charge | intro | matches | medium |
| [6] Soluyanov 2015, [8] Lin 2017 | Weyl points at 55 meV | Results, Discussion | matches | medium |
| [26] Li 2016, [28] Zhang 2017 | agreement of spectra | Results | matches | medium |
| [23] Lawler 2010, [24] Hÿtch 1998 | lock-in method | Results | matches | medium |

Background, low priority, records match: [1], [2], [5], [7], [9]–[12], [15]–[21], [25], [27], [29], [30], [32]–[38].

No placeholder citations. No uncited work is proposed.
