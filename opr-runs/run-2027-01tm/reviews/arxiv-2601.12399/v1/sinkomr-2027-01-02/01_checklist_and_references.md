# 01 Checklist and reference triage

## Part A: Checklist

Techniques: Bitter decoration with Fe nanoparticles; SEM/optical imaging; Fourier filtering and binarization of images; magnetotransport (ρ, Hall). Ad hoc items are written for decoration, image analysis, domain interpretation and transport.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the results available? | C-AVAILABILITY | whole paper |
| P-2 | Are the analysis steps described well enough to repeat? | C-AVAILABILITY | p. 3 |
| P-3 | Do λ1, λ2, Hc, TC and thickness carry uncertainties with a stated origin? | C-UNCERTAINTY | pp. 1-3 |
| P-4 | Are image scale and field calibration described? | C-UNCERTAINTY | Figs. 2, 3; p. 2 |
| P-5 | Is there a control in which the two-scale pattern should be absent (other TC, thickness, material)? | C-CONTROLS | pp. 2, 4 |
| P-6 | Is each ordinary alternative for the two scales tested by measurement? | C-CONTROLS | p. 4 |
| P-7 | Is every processing step (filters, threshold) given? | C-PROCESSING | Fig. 3 |
| P-8 | Are raw and processed images shown together, and are features already visible in the raw? | C-PROCESSING | Fig. 3a-f |
| P-9 | Do features survive other filter and threshold choices? | C-PROCESSING | Fig. 3 |
| P-10 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE | abstract, p. 4 |
| P-11 | Does more than one independent measurement support each headline claim? | C-EVIDENCE | whole paper |
| P-12 | Do abstract and conclusions stay within the results? | C-EVIDENCE | abstract, Sec. IV |
| P-13 | Are samples and values the same everywhere (transport specimen vs decorated crystal; terms)? | C-CONSISTENCY | pp. 1-4 |
| P-14 | Can derived numbers be recomputed (λ ratio, λ from images)? | C-CONSISTENCY | p. 3, Fig. 3 |
| P-15 | Do figures show what the text says? | C-CONSISTENCY | Figs. 1-3 |
| P-16 | Do separately labelled panels show separate data? | C-CONSISTENCY | Figs. 2, 3 |
| P-17 | Are numbers of crystals, regions, runs and images stated? | C-STATISTICS | pp. 2-3 |
| P-18 | Is the choice of the regions shown disclosed, and is the majority behaviour shown? | C-STATISTICS | Fig. 2 |
| P-19 | Decoration: is the applied field small compared with the fields that move domain walls, and is the response of particle density to stray field discussed? | ad hoc; unverified judgement (ref [23] could not be opened) | p. 2 |
| P-20 | Domain imaging: is surface domain branching, expected in thick uniaxial ferromagnets, considered before a two-scale pattern is read as two magnetic subsystems? | ad hoc; benchmark: Kreyssig et al., arXiv:0901.3515 [C-001]; Tan et al., arXiv:1709.05007 [C-002] | p. 4 |
| P-21 | Image analysis: are power spectra shown, and are length scales read from them consistent with real space? | ad hoc; unverified judgement | p. 3 |
| P-22 | Is TC fixed by a thermodynamic or magnetization criterion, not only a ρ(T) maximum? | ad hoc; benchmark: Zverev et al., arXiv:2512.20137 [C-006], which compares ρ and χ values | p. 2 |

Dropped from the core cards: protection against expectation (blinding/randomization does not apply); effect sizes vs significance thresholds (no hypothesis tests); scatter vs counting statistics (no statistical data points); values beyond established limits is covered by P-14/P-22 (no value exceeds a limit).

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the DOIs linked in the PDF.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [17] Liu 2021 | antisites induce FM; no stacking faults | pp. 1, 4 | matches | none found | high |
| [19] Wimmer 2021 | TC 45-50 K by Mn enrichment | pp. 1, 3 | matches | none found | high |
| [21] Ge 2021 | prior FM imaging; comparison at lower TC | p. 1 | matches | none found | high |
| [22] Webb 2024 | prior imaging at lower TC | p. 1 | matches | none found | medium |
| [24] Zverev 2025 | source for ρ(T) | p. 2 | matches (arXiv) | none found | high |
| [28] Fijalkowski 2020 | indirect evidence for stratification | p. 4 | matches | none found | medium |
| [29] Grebenchuk 2025 | only prior sub-domain visualization; barrier mechanism | p. 4 | matches | none found | high |
| [30] Sass 2020 | near-surface modification | p. 4 | matches | none found | high |
| [31] Shikin 2020 | near-surface modification, exfoliation defects | p. 4 | matches | none found | high |
| [32] Rusinov 2021 | modified exchange, dipolar, anisotropy | p. 4 | matches | none found | medium |
| [15], [16] | A-type AFM ground state | p. 1 | match | none found | low |
| [18] Hu 2021 | antisites induce FM; stacking faults | pp. 1, 4 | matches | none found | medium |
| [23] Vinnikov 2019 | basis of method | pp. 1, 2 | matches | none found | medium (no open copy) |
| [26] Hubert & Schäfer 1998 | stripe/bubble domains in uniaxial ferromagnets | p. 2 | matches (record lists no authors) | none found | medium (no open copy) |

Background, low priority: [1]-[14], [20], [25], [27]. Records match except: [9] first author (record begins "Zhu", the paper prints "Y. Wang, J. Zhu, Y. Feng"); [27] is reported as a mismatch only because the registry stores the first author as "Tomoaki Sakurai" (same work).

Incomplete or placeholder citations: none.

Relevant work not cited: literature on surface domain branching in thick uniaxial ferromagnets (e.g. Kreyssig et al., arXiv:0901.3515, and references therein; Tan et al., arXiv:1709.05007). A reader would expect it because it is the standard reason for fine surface domains on top of coarse bulk domains. The paper's own ref [26] is the standard monograph on domain structure (not opened here).
