# Checklist and reference triage

## Part A: Checklist

Core cards applied: C-AVAILABILITY, C-CONSISTENCY, C-CONTROLS, C-EVIDENCE, C-PROCESSING, C-STATISTICS, C-UNCERTAINTY. Dropped: blinding/randomization (bench electronics), image duplication.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code obtainable? | C-AVAILABILITY | p.16 |
| P-2 | Do the abstract, text, tables and figures agree, and do derived numbers recompute? | C-CONSISTENCY | all |
| P-3 | Is there a control or null for each effect (reference chain, source off, image attribution)? | C-CONTROLS | Secs. 6-7 |
| P-4 | Is each conclusion no stronger than its result? | C-EVIDENCE | abstract, Secs. 8-9 |
| P-5 | Are processing steps (normalisation, estimator, fit window) described? | C-PROCESSING | Sec. 6, 7.6 |
| P-6 | How many independent units (tones, channels, boards, sessions) stand behind each result? | C-STATISTICS | Sec. 7 |
| P-7 | Do headline quantities carry uncertainties including systematic parts, and is level calibration described? | C-UNCERTAINTY | Secs. 6.3, 7 |
| P-8 | Is leakage characterised over tone positions within a channel, not one position? | ad hoc (polyphase filter banks); unverified judgement | Sec. 7.4 |
| P-9 | Is each decimation after the channel filter checked for aliasing within the channel passband? | ad hoc (multirate DSP); Price [C-009]; second-generation readout practice [C-004] | Sec. 4.4 |
| P-10 | Is the hardware tested in every operating state the design has (both overlap states)? | ad hoc (oversampled PFB); unverified judgement | Secs. 4, 7 |
| P-11 | Are interleaving spurs separated from channelizer leakage by a test that discriminates them? | ad hoc (time-interleaved ADCs); Liu et al. [C-007] | Sec. 7.4 |
| P-12 | Is noise or SNR also measured with the signal present? | ad hoc (ADC characterization); unverified judgement | Sec. 7.5 |

Techniques listed: polyphase filter bank, multirate decimation, time-interleaved ADC, HLS/RTL implementation (no ad hoc item written for the last).

## Part B: Reference triage

| Ref | Role | Where | Record | Priority |
|---|---|---|---|---|
| [12] Smith 2021 | main comparison; source of 8-tap baseline, -60 dB | abstract-level comparison, Secs. 1-4, 8 | matches | high |
| [17] Smith 2024 | comparison; 4 taps; phase noise, images, crosstalk | Secs. 1, 2, 8 | matches | high |
| [18] Smith thesis | 4-tap complete readout | Secs. 1, Table 3 | not checked (URL only) | medium |
| [3] McHugh 2012 | prior architecture; -147 dBc/Hz | Secs. 2, 8 | matches | high (novelty) |
| [8] Fruitwala 2020 | 1 MS/s rate; 4 taps | Secs. 2, 4.4 | matches | high |
| [13] Yu 2023 | 8 taps, 100 dB | Sec. 2 | matches | medium |
| [22] Bracken 2022 | prior measured response | Secs. 2, 8 | matches (arXiv) | medium |
| [29] Ferreyro 2023 | prior isolation | Secs. 2, 8 | matches | medium |
| [30] Liu 2021 | interleaving spurs | Sec. 2, 7.4 | matches | medium |
| [37] AMD DS926 | SNR limit (-151 dBFS/Hz) | abstract, Sec. 6.2 | not checked (URL only) | high |
| [20] Hernández 2026 | prior presentation of topology and two rules | Secs. 1, 4.3 | matches | medium |

Background, low priority (records match by identifier lookup): [2]-[7], [9]-[11], [14]-[16], [19], [21], [23]-[25], [27], [28], [31]-[33], [35], [36], [38], [39]. [32] matches as doi:10.1016/j.measurement.2025.117075. [1] is a thesis DOI that the lookup did not find in its registry (not checked further). [26], [34], [37], [40] have no identifier: not checked. No notices were reported by the lookup.

Incomplete citations: none found. Relevant uncited work: none named.
