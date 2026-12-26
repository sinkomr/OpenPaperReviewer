# Phase 1: Checklist and reference triage

## A. Checklist
Ad hoc items cover three techniques: endurance cycling with pulsed VT readout, charge-trapping/detrapping timing, and subthreshold-swing analysis.

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis detail available? | C-AVAILABILITY | Data statement |
| P-2 | Does each plotted condition match between text, captions and figures? | C-CONSISTENCY | Figs 3-10, S3-S5 |
| P-3 | Can quoted ratios be recomputed from the plots? | C-CONSISTENCY | Abstract, Figs 8, 9 |
| P-4 | Do panels presented as separate measurements show different data? | C-CONSISTENCY | Figs 3, 7, 8, 10, S3, S5 |
| P-5 | Is there a control where the artifact is absent (UR and BR agree)? | C-CONTROLS | p.3, Figs 5, S3 |
| P-6 | Are alternatives to the headline interpretation tested by measurement? | C-CONTROLS | Figs 5, 8, 10 |
| P-7 | Was run order randomized or stated for reused devices? | C-CONTROLS | Figs 8, S4, S5 |
| P-8 | Is more than one independent line of evidence given for partial switching? | C-EVIDENCE | Figs 5-10 |
| P-9 | Are conclusions stated no more strongly than results? | C-EVIDENCE | Abstract, Conclusions |
| P-10 | Are values beyond instrument limits accounted for? | C-EVIDENCE | VT vs sweep range |
| P-11 | Are VT criterion, sweep and endurance definition applied uniformly? | C-PROCESSING | Figs 3, 4, 7, S4 |
| P-12 | Are replicate numbers and spread shown? | C-STATISTICS | all endurance curves |
| P-13 | Is VT uncertainty or read noise stated? | C-UNCERTAINTY | all VT plots |
| P-14 | Is the switching under cycling pulses probed directly (switched charge, or a same-device recovery read)? | ad hoc; benchmark C-001 (switching restored after system delays) | mechanism claims |
| P-15 | Is the body connection of the devices stated, since it affects erase-after-program delay? | ad hoc; benchmark C-001 | Fig. 10 |
| P-16 | Are trapping effects separated by comparing uni- and bipolar cycling? | ad hoc; benchmark C-002 | Figs 4, 5 |
| P-17 | Are detrapping time constants measured where invoked? | ad hoc; benchmark C-006 | Figs 8, 10 |
| P-18 | Is SS extracted and tabulated rather than judged by eye? | ad hoc; unverified judgement | Figs 3, 5, 8, S3 |

No core card was dropped. There are no user concerns.

## B. Reference triage
Record checks were done with the record lookup on DOIs found through Crossref. No notices were seen on any checked record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [18] Phadke 2025 | prior result on delay and switching; mechanism | p.2, 9, 13, 17 | matches | high |
| [20] Yurchuk 2016 | prior opposite tD dependence | p.2, 13 | matches | medium |
| [28] Dahan 2024 (EDTM) | state reversal in same devices; low-T detrapping | p.8, 13 | matches | medium |
| [22] Kleimaier 2024 | unipolar cycling degrades less; device degradation | p.3, 9 | matches | medium |
| [19] Beyer 2024 | accumulating trapped charge | p.3, 6, 11 | matches | medium |
| [21] Zilberman 2025 (DRC) | partial switching mechanism | p.2, 13, S6 | matches | medium |
| [23] Gong & Ma 2018 | SS as trap generation | p.6 | matches | medium |
| [26] Chen 2019 | SS interpretation; BW-BR practice | p.6, 11, Table 1 | matches | medium |
| [27] Yurchuk 2014 | unipolar vs bipolar degradation | p.7, 9 | matches | low |
| [29] Senapati 2025 | BW-BR practice | p.11 | matches (published version also exists) | low |

Background, low priority, record not checked (no identifier in the list): [1]-[17], [24], [25], [30]-[42], [44]-[49].

- Placeholder citations: none. Refs. [29] and [43] carry the same DOI with different author strings, so one work is listed twice.
- Uncited work: none named.
