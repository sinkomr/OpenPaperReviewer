# Checklist and reference triage

## Part A: Checklist

Techniques: (1) SAW delay-line transmission with VNA time gating; (2) SAW-driven FMR (magnetoelastic); (3) broadband FMR and Kittel fitting. Ad hoc items are written for (1)-(3). No core card is dropped; C-AVAILABILITY 2 (code) applies only to processing detail.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2-4 available? | C-AVAILABILITY 1 | p.11 |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY 2 | p.6 |
| P-3 | Do headline quantities carry uncertainties? | C-UNCERTAINTY 1 | Figs. 2-4 |
| P-4 | Are uncertainties carried into derived values (4πMeff, resonance fields)? | C-UNCERTAINTY 2 | p.5 |
| P-5 | Are VNA, field and FMR calibrations described? | C-UNCERTAINTY 3 | p.3-6 |
| P-6 | Is there a control where the effect should be absent, and is it absent? | C-CONTROLS 1 | Fig. 3(b), Fig. 4 |
| P-7 | Were steps taken against expectation-driven selection? | C-CONTROLS 2 | all |
| P-8 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | p.6-10 |
| P-9 | Is every processing step stated? | C-PROCESSING 1 | p.3, p.6 |
| P-10 | Are unprocessed data shown? | C-PROCESSING 2 | Figs. 3-4 |
| P-11 | Do features survive processing choices (gate window)? | C-PROCESSING 3 | p.3 |
| P-12 | Is the evidence proportionate to tier-3 claims? | C-EVIDENCE 1 | abstract |
| P-13 | Is there an independent second line of evidence? | C-EVIDENCE 2 | p.6-10 |
| P-14 | Do conclusions stay within results? | C-EVIDENCE 3 | p.10-11 |
| P-15 | Are values within established limits (passivity, velocity)? | C-EVIDENCE 4 | Figs. 1, 3, 4 |
| P-16 | Are samples and values the same everywhere? | C-CONSISTENCY 1 | all |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | p.3-9 |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-19 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Figs. 3-4 |
| P-20 | Is the number of independent devices or runs stated? | C-STATISTICS 1 | all |
| P-21 | Are effect sizes given with uncertainty? | C-STATISTICS 2 | Fig. 4 |
| P-22 | Are analysis choices (harmonic selection, field ranges) disclosed? | C-STATISTICS 3 | p.3, p.7-9 |
| P-23 | Is scatter consistent with the noise of the method? | C-STATISTICS 4 | Fig. 2(b), Fig. 4 |
| P-24 | Does the time gate contain the SAW transit time (delay length / velocity)? | ad hoc: benchmark Weiler et al. (C-002), Zhao et al. (C-001) | p.3 |
| P-25 | Is SAW-FMR shown by its field-angle dependence? | ad hoc: Weiler et al. (C-002), Dreher et al. (C-003) | p.3, p.6-9 |
| P-26 | Are frequencies consistent with wavelength and Rayleigh velocity? | ad hoc: Mueller et al. (C-004) | Fig. 1 |
| P-27 | Is the SAW-FMR field linewidth compared with film FMR? | ad hoc: Zhao et al. (C-001), Dreher et al. (C-003) | Figs. 2, 4 |
| P-28 | Is 4πMeff compared with the Co magnetization? | ad hoc: Beaujour et al. (C-005) | p.5 |

## Part B: Reference triage

Records were checked by DOI lookup (verify_citations.py): 29 of 30 entries matched; [8] differs only in the spelling of the first author (record: Azovtsev; printed: Azovtesev). The title of [25] is printed with "thin Ni films"; the record has "thick Ni films". Notices: [2] has an erratum (Phys. Rev. B 98, 099901, 2018; only its record was seen). [13] has a publisher's note.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [12] Zhao et al. 2020 | background for spin pumping; bears on novelty | p.2 | matches | high (same system and measurement) |
| [16] Cunha et al. 2015 | source of γ and of the Kittel equation | p.5 | matches | high |
| [27] McCurrie 1967 | source of 4πMeff | p.5 | matches | high |
| [28] Mosendz et al. 2010 | source of 4πMeff | p.5 | matches | high |
| [29] Silva et al. 2023 | source of 4πMeff (same work as [23]) | p.5 | matches | high |
| [30] Hoffmann 2013 | source of 4πMeff | p.5 | matches | high |
| [1] Weiler et al. 2011 | SAW-FMR basis | p.1-2 | matches | medium |
| [2] Dreher et al. 2012 | SAW-FMR theory | p.1 | matches; erratum | medium |
| [18] Holanda et al. 2014 | AM transfer statement | p.2 | matches | medium |
| [20] Mendes et al. 2021 | Einstein-de Haas statement | p.2 | matches | medium |
| [21], [22] | phonon generation by magnetostriction | p.2 | matches | medium |
| [23]-[26] | spin-phonon interconversion | p.2 | matches except title of [25] | medium |

Background, low priority, records checked: [3]-[11], [13]-[15], [17], [19]. [16]/[17] are the same work, as are [23]/[29].

Incomplete citations: none found as placeholders. "[1-12]" is cited for the power-dB relation.

Uncited work a reader would expect: none added. The closest prior work, [12], is already in the list.
