# 01 Checklist and reference triage

## A. Checklist

Techniques behind the headline: timing-jitter and latency measurement from oscilloscope traces (ad hoc), focused-spot spatial scanning (ad hoc), PCR and dark-count characterization with a current-carrying rail (ad hoc), TDGL plus two-temperature simulation (ad hoc).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available, or the analysis described well enough to repeat? | C-AVAILABILITY | p. 13–14 |
| P-2 | Do headline quantities carry uncertainties, and are instrument contributions calibrated? | C-UNCERTAINTY | jitter, delays, Fig. 5 |
| P-3 | Is there a comparison in which the claimed effect should be absent? (narrow wire, no rail, reversed rail) | C-CONTROLS | Figs. 2, 3, 5 |
| P-4 | Is each processing step (slew-rate correction, PCR subtraction, slew extraction) described and robust? | C-PROCESSING | Figs. 1, 2, 5 |
| P-5 | Is each headline claim backed in proportion, and are conclusions no stronger than results? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do values agree across abstract, text, captions, figures and listing? | C-CONSISTENCY | whole paper |
| P-7 | Is the number of devices and events stated? | C-STATISTICS | whole paper |
| P-8 | Is the instrument response function (laser, sync, scope, noise jitter) reported with the jitter? Benchmark: Korzh et al. 2020, doi:10.1038/s41566-020-0589-x (IRF reported) | ad hoc: timing | Fig. 1b |
| P-9 | Are threshold, bias, temperature and illumination position given for each jitter or delay histogram? Benchmark: Korzh et al. 2020 (bias-dependent latency) | ad hoc: timing | Figs. 1–3 |
| P-10 | Is the optical spot size measured and compared with the strip width? Benchmark: none verified; unverified judgement | ad hoc: spatial scan | Figs. 1c–3 |
| P-11 | Are jitter and dark counts scanned against rail current, so that an optimum is identified? Benchmark: Parzuchowski et al., arXiv:2601.15971 | ad hoc: rail | Figs. 3, 5 |
| P-12 | Is heating from the rail measured? Benchmark: Parzuchowski et al., arXiv:2601.15971 (reports about 120 mK) | ad hoc: rail | Fig. 5 |
| P-13 | Does the simulation include the measured conditions (rail, temperature, readout bandwidth)? Benchmark: unverified judgement | ad hoc: modelling | Fig. 4 |

No core card was dropped.

## B. Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| 14 Parzuchowski 2026 (Optica 13, 1649) | device, rail method, prior result | pp. 3, 7 | matches (DOI 10.1364/optica.599984 found by title) | none found | high |
| 24 Gurevich (arXiv:2602.02984) | theory of rail | p. 7 | matches | none found | high |
| 26 Vodolazov 2020 | support for latency mismatch in wide strips | p. 3 | matches | none found | high |
| 8 Korzh 2020 | lower bias current gives longer delay | pp. 8, 14 | matches | none found | high |
| 36 Sidorova 2017 | same statement as 8 | p. 8 | no DOI printed; opened as arXiv:1707.05643 | none found | medium |
| 22 Renema 2015 | non-uniform current with width | p. 2 | matches | none found | medium |
| 13 Vodolazov 2017; 32 Allmaras; 37 Vodolazov 2019; 38 Allmaras thesis | model basis | pp. 9, 14 | 13 matches; **32 mismatch**: cited as Nano Letters 19, 2685 with doi:10.1021/acs.nanolett.8b04746, which has no registry record; the work of that title is Phys. Rev. Applied 11, 034062 (2019), doi:10.1103/PhysRevApplied.11.034062; 37 matches; 38 not checked | 37 carries a publisher correction (2019) | medium |

Background, low priority: 1–7, 9–12, 15–21, 23, 25, 27–31, 33–35, 39–42. Records: 41 does **not** resolve (doi:10.1364/OPTICAQ.497555 has no record; the article is doi:10.1364/OPTICAQ.497675, "Superconducting wide strip photon detector with high critical current bank structure", so the printed title is also truncated). 29 was flagged on first-author surname form only (Zadeh / Esmaeil Zadeh). Notices: 16 carries publisher corrections (2022); 27 an erratum. No claim rests on them in a way the notices were seen to affect (notice contents not read). Phase 7: 42 matches; **34 not found**: the printed DOI doi:10.1038/s41566-019-0526-8 has no record, and no record of that title was found (Crossref, OpenAlex, web search).

**Incomplete citations:** none seen. Ref. 14 lacks a DOI.

**Relevant uncited work:** none named beyond what is cited. Ref. 14 is cited, but its jitter-versus-rail-current result on 20 µm WSi wires is not mentioned (see claim C-07).
