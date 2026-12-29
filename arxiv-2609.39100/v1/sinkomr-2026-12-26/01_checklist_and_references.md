# Phase 1: Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Dropped: C-CONSISTENCY 4 is folded into P-9 (no figure is presented twice as separate data); C-CONTROLS 2 (blinding) does not apply to instrument commissioning.

Techniques that matter to the headline: (1) channel-yield counting from resonator tuning, tracking and I–V curves; (2) noise spectral estimation and quadrature subtraction of TES current noise. Ad hoc items were written for both.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code for the yield and noise results available? | C-AVAILABILITY | whole paper |
| P-2 | Do headline numbers carry uncertainties, propagated through subtractions and fits? | C-UNCERTAINTY | §6 |
| P-3 | Is each calibration (IQ rotation, resistance scaling, temperatures) described? | C-UNCERTAINTY | §5, §6 |
| P-4 | Is there a control where the claimed noise source should be absent? | C-CONTROLS | §6.2 |
| P-5 | Are ordinary alternatives for each interpretation tested? | C-CONTROLS | §6 |
| P-6 | Is every processing step (spectral estimation, subtraction, fits, cuts) described and robust? | C-PROCESSING | §5, §6 |
| P-7 | Does each abstract and conclusion statement match a result in the body? | C-EVIDENCE | Abstract, §7 |
| P-8 | Do values agree between abstract, text and figures, and can they be recomputed? | C-CONSISTENCY | whole paper |
| P-9 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1–13 |
| P-10 | Are selection and exclusion rules (modules, scans, channels) stated, with their effect? | C-STATISTICS | §6 |
| P-11 | Is the yield's denominator stated, and are omitted modules and dark channels accounted for? | ad hoc; benchmark: Satterthwaite et al. 2024, which gives per-UFM yields against deployed TESs [C-004] | §6.1 |
| P-12 | Is the yield definition the same as that of the target it is compared with? | ad hoc; benchmark: Harrington et al. 2026, target stated in operating detectors [C-006] | §6.1 |
| P-13 | Is readout NEI compared with both parts of the requirement, white level and knee? | ad hoc; benchmark: McCarrick et al. 2021 [C-002] | §6.3 |
| P-14 | Does the quadrature subtraction of two spectra leave a statistical residue, and is it quantified? | ad hoc; unverified judgement (checked here by simulation) | §6.2 |
| P-15 | Is bias-line noise assessed as a common mode across a bias line? | ad hoc; benchmark: Yu et al. 2023, bias-line noise couples directly into the detector signal [C-008] | §6.2 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the 39 references with a DOI or arXiv identifier (33 matched; 6 flagged, all explained below).

| Reference | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| Simons Observatory Collaboration 2019 | source of the 70%/80% yield criteria and knee requirement | §6.1, §6.2, §6.3.2 | matches (flag is collaboration authorship) | none found | high |
| McCarrick et al. 2021 | source of the 65 pA/√Hz target; module design | §3, §6.3.2 | matches | none found | high |
| Dutcher et al. 2026 | support for resonator-Q explanation | §4, §6.3.2 | matches | none found | high |
| Satterthwaite et al. 2026 | support: thermal drift of coax is not a systematic | §4, §6.3.1 | matches | none found | medium |
| Dober et al. 2021 | support for multiplexing factor comparison | §1, §3 | matches | none found | medium |
| Yu et al. 2023 | SMuRF basis; bias-noise status | §3, §5, §6.2 | matches | none found | medium |
| Moore et al. 2022 | URH design | §3 | matches (no DOI copy; arXiv:2207.13737) | none found | low |
| Satterthwaite et al. 2024 | earlier yield and readout-noise measurement of the same system | §1 | matches | none found | high (added: same quantities, different values) |
| Harrington et al. 2026 | yield definition contrasted with this work | §6.1 | matches | none found | medium |

Background, low priority (records match unless noted): Bhandarkar 2025; Cortés 2020; DES 2026; DESI 2025a, 2025b (flag: cited as collaboration); Dicker 2018; Duff 2024; Dutcher 2024 (the DOI given, 10.21203/rs.3.rs-3547073/v1, is a 2023 preprint record while the entry cites the 2024 journal volume and pages); Galitzki 2024; Gudmundsson 2021; Haridas 2024; Harrington 2020; Harris 2020; Healy 2020, 2022; Henderson 2018; Hensley 2022; Hunter 2007; Irwin & Lehnert 2004; Ivezić 2019; Lashner 2024; Parshley 2018; Sathyanarayana Rao 2020; Sierra 2025; Silva-Feaver 2022; Simons Observatory 2025, 2026; Wang 2022; Xu 2020; Zhu 2021 (a correction, doi:10.3847/1538-4365/ac2e95, is on the record; the paper cites it only for the cooling system). Not checked (no DOI or arXiv identifier): Anthropic 2026; Mates 2011; Silva-Feaver 2023.

Incomplete or placeholder citations: none seen.

Relevant work not cited: none named. (Satterthwaite et al. 2024 is cited, but its 57.3 pA/√Hz readout median is not compared with the present 68.1.)
