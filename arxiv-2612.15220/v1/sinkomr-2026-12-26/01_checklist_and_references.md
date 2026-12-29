# 01 Checklist and reference triage

## Part A: Checklist

Techniques: P-SNSPD waveform readout, CNN classification trained on synthetic data, coherent-state detector tomography, optical power calibration. Ad hoc items were written for tomography and for P-SNSPD/synthetic-data readout.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, or the analysis reproducible from the text? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties, propagated from calibration and model assumptions? | C-UNCERTAINTY | Sec. III.C |
| P-3 | Are the calibrations (photon number, efficiency) described and sufficient? | C-UNCERTAINTY | Sec. III.A |
| P-4 | Is there a control comparison, and are alternatives tested by measurement? | C-CONTROLS | Sec. III.C |
| P-5 | Are processing steps described and results robust to the choices (thresholds, reference model, regularizer)? | C-PROCESSING | Sec. III, App. A |
| P-6 | Does each headline claim have evidence in proportion, and do conclusions match results? | C-EVIDENCE | Abstract, Sec. IV |
| P-7 | Do values agree across text, figures and appendices; can derived numbers be recomputed? | C-CONSISTENCY | whole paper |
| P-8 | Are independent units, repeats and interval meanings stated? | C-STATISTICS | Sec. III, App. B |
| P-9 | Is the tomography reported with positivity/completeness constraints, regularization and a goodness of fit? (benchmark: Lundeen et al., C-008) | ad hoc | Sec. II.C, III.C |
| P-10 | Is the synthetic waveform model, including linear superposition, validated against measured multi-photon waveforms? (benchmark: Stasi et al. 2025, C-001, on current redistribution and amplitude behaviour) | ad hoc | Sec. II.B, App. A |
| P-11 | Is the peak-amplitude baseline set as well as it could be for long pulses? (benchmark: Stasi et al. 2025, C-001, threshold calibration) | ad hoc | Sec. III.C |
| P-12 | Is the measured response compared with the forward model using a measured efficiency? (benchmark: Stasi et al. 2023, C-002) | ad hoc | Sec. III.C |

No core card was dropped.

## Part B: Reference triage

Record checks by scripts/verify_citations.py with DOIs found through Crossref, and arXiv for [11]. [29] matched by OpenAlex and Europe PMC.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [27] Stasi et al. 2025 | device, dead time, design uniformity, PNR efficiency, afterpulsing | Secs. I, II.A, III.A, III.C | matches | none found | high |
| [26] Stasi et al. 2023 | PNR efficiencies for short pulses | Sec. I | matches | none found | medium |
| [34] Lundeen et al. 2009 | basis of tomography | Secs. I, II.C | matches | none found | high |
| [28] Arnbak et al. 2019 | pulses longer than 1 ns in squeezing experiments | Sec. I | matches | none found | medium |
| [29] Madsen et al. 2022 | same | Sec. I | matches | none found | medium |
| [30] Xu et al. 2026 | same | Sec. I | matches | none found | medium |
| [13] Lee et al. 2021 | PNR discrimination matters | Sec. I | matches | none found | medium |
| [12] Provazník et al. 2020 | same | Sec. I | matches | none found | low |

Background, low priority, record checked and matching: [1]-[11], [14]-[25], [31]-[33], [35] ([32] matched through Crossref: Nature Communications 17, 8705 (2026); the reference list gives no volume or article number).

Incomplete citations: [32] lacks volume and article number.

Uncited related work: Kuijf et al., arXiv:2511.13475 (full-trace principal-component readout of SNSPD photon number), relevant to simpler full-waveform baselines (C-009).
