# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. Dropped: the randomization/blinding item of C-CONTROLS as a verdict driver (kept as a note), and the figure-duplication item found no applicable repeated panels on inspection but is kept (P-9).

Techniques with ad hoc items: CPW resonator loss measurement; ToF-SIMS depth profiling; STEM-EDS/4D-STEM image analysis; wet S-passivation with lift-off fabrication.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and analysis code available? | C-AVAILABILITY | p.11 |
| P-2 | Do headline quantities carry uncertainties and are they propagated? | C-UNCERTAINTY | Table I, Qi, Tc |
| P-3 | Are calibrations described (power, thickness, image scale)? | C-UNCERTAINTY | p.21–24, Figs. 4–5 |
| P-4 | Is there a control that isolates each treatment variable? | C-CONTROLS | Figs. 2–6 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | Sec. II, III |
| P-6 | Are processing steps and thresholds described and shown robust? | C-PROCESSING | Figs. 2, 4, 5, S2, S4 |
| P-7 | Are conclusions no stronger than results? | C-EVIDENCE | Abstract, Sec. III |
| P-8 | Do independent methods support each headline claim? | C-EVIDENCE | Figs. 2, 4, 5 |
| P-9 | Are values, samples and figures consistent everywhere? | C-CONSISTENCY | whole paper |
| P-10 | What is the unit of replication, and how many per condition? | C-STATISTICS | all |
| P-11 | Is the loss split into power-dependent (TLS) and power-independent parts before interfaces are blamed or cleared? | ad hoc (McRae et al. 2020, C-011) | Fig. 6b |
| P-12 | Is the chip-to-chip and resonator-to-resonator scatter allowed for when conditions are compared? | ad hoc (McRae et al. 2020, C-011) | Fig. 6b |
| P-13 | Is loss from substrate, package or quasiparticles tested by a reference device, temperature or frequency dependence? | ad hoc (McRae et al. 2020, C-011) | Sec. III |
| P-14 | Are ToF-SIMS intensities treated as matrix-dependent and are isobaric interferences (e.g. 16O2 against 32S) addressed? | ad hoc (Murthy et al. 2022, C-012, for the technique's limits; the interference itself follows from isotopic masses) | Fig. 2 |
| P-15 | Are EDS intensity comparisons across samples quantified on a common scale? | ad hoc, unverified judgement | Tables III, IV |
| P-16 | Are the characterized films processed the same way as the resonator interfaces? | ad hoc, unverified judgement | App. C, E |

## Part B: Reference triage

Record check used `verify_citations.py` with identifiers found by Crossref bibliographic search (the paper prints none). All resolved records match by first author and year after two identifier corrections of the search result (refs. 11, 35); refs. 23 and 33 differ only by online-versus-issue year. Ref. 45 (thesis) not checked. Notice found: ref. 46 has a publisher correction dated 6 Dec 2024.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 25 Scigliuzzo 2020 | source of a number (10 µs); piezo loss in III-V | Sec. I | matches | none found | high |
| 20 Strickland 2024 | benchmark Qi 4e4 | Sec. I | matches | none | high |
| 27 Lee 2019 | basis of S-passivation recipe and its effect | Sec. I, II, App. E | matches | none | high |
| 41 Tao 1992 | S monolayer structure | App. E | matches | none | medium |
| 11 Pearton 1990 | milling damage in InP | Sec. II | matches | none | medium |
| 29 Frost 2000 | sputter roughening of InP | Sec. II | matches | none | medium |
| 22 Purkayastha 2026 | comparison T1 | Sec. I | matches | none | medium |
| 46 Baity 2024 | fit and photon-number method | App. G | matches | correction | medium |
| 47 Deng 2013 | CPZM fit method | App. G | matches | none | medium |

Background, low priority (records match): 1–10, 12–19, 21, 23, 24, 26, 28, 30–40, 42–44. Ref. 45: not checked.

Incomplete or placeholder citations: none found. "Supplemental Materials" is cited for grain analysis and is in the appendices.

Relevant work not cited: none that I can name with confidence.
