# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: gate training with hysteresis analysis; multiprobe (local and nonlocal) edge/bulk separation fitted for Ge and σb; Corbino-disk bulk resistance; Arrhenius activation-gap extraction; variable-range-hopping (Mott/ES) analysis; band-structure calculation (not part of the evidence). Ad hoc items were written for the first five. No user concerns (standard review, automated run). No core-card item was dropped: all seven cards apply (C-PROCESSING applies because fitted and normalised quantities are shown).

### Core cards

| Id | Question (short) | Source | Applies where |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; no statement found |
| P-2 | Is the analysis code available or the analysis precise enough to repeat? | C-AVAILABILITY 2 | multiprobe fit (p. 4, SI S3), Arrhenius and hopping fits |
| P-3 | Does each headline quantity carry an uncertainty and a stated origin? | C-UNCERTAINTY 1 | λ (Fig. 2), ρb ratios (Figs. 3–4), Egap (Fig. 4c), TM, ρ0 (Fig. 5), ξ |
| P-4 | Are uncertainties carried into derived quantities (percent gains, ξ)? | C-UNCERTAINTY 2 | 100 %/77 %, ×4, ξ ≈ 300–400 nm |
| P-5 | Is the calibration of the measurement described (thermometry, current, lock-in at high impedance)? | C-UNCERTAINTY 3 | SI S2 |
| P-6 | Is there a comparison in which the effect should be absent? | C-CONTROLS 1 | dielectric comparison; training vs sweep direction |
| P-7 | Were expectation-shaping steps controlled (ordering, blinding, pre-fixed analysis)? | C-CONTROLS 2 | choice of "optimum" cycle; fit windows |
| P-8 | Is each ordinary alternative to each headline interpretation tested by measurement? | C-CONTROLS 3 | dielectric attribution; helical vs parasitic edge; gap vs disorder |
| P-9 | Is each processing step (fit weighting, normalisation, CNP definition) described? | C-PROCESSING 1 | pp. 4, 6, 8; SI S3 |
| P-10 | Is unprocessed data shown alongside processed for the headline results? | C-PROCESSING 2 | Fig. 1 (raw R) vs Fig. 2 (fit); Fig. 3 |
| P-11 | Do the features survive reasonable changes of processing parameters (fit window, configurations)? | C-PROCESSING 3 | Fig. 4c window; 4 vs 8 configurations; Fig. 5 range |
| P-12 | Is the evidence for tier-3 claims stronger than for routine ones? | C-EVIDENCE 1 | H1, H7 |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | edge λ (multiprobe only); bulk (Corbino; Hall-bar fit) |
| P-14 | Is each conclusion in abstract and conclusion traceable to a result, stated no more strongly? | C-EVIDENCE 3 | abstract; conclusion p. 10–11 |
| P-15 | Does any value lie beyond an established limit or far beyond others' best values? | C-EVIDENCE 4 | λ = 7.8 µm; Egap ≈ calculated gap |
| P-16 | Are the same samples/values named and equal everywhere? | C-CONSISTENCY 1 | devices, gaps, λ, percentages across abstract, text, SI |
| P-17 | Can quoted derived numbers be recomputed from stated inputs? | C-CONSISTENCY 2 | 100 %, 77 %, ×4, 300 %, 120 %, 60 %, ξ, Gb/Gedges |
| P-18 | Do figures show what the text says, with readable axes? | C-CONSISTENCY 3 | Figs. 2–5, S1 |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 3 vs Fig. 4 vs Fig. 5 (different cooldowns) |
| P-20 | Is the number of independent units (devices, cooldowns) stated? | C-STATISTICS 1 | one Hall bar per dielectric; one Corbino |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | λ differences, percent gains |
| P-22 | Are analysis choices (which cycle is "optimum", fit window, which states are compared) disclosed? | C-STATISTICS 3 | "optimum", "mean down-sweep", Vg,min = −0.5 V curve in Fig. 4b |
| P-23 | Does scatter match the measurement (error bars neither too large nor too small)? | C-STATISTICS 4 | Fig. 2 bands (± 0.1 vs ± 0.9 µm); Fig. 4c bars |

### Ad hoc items (technique-specific)

| Id | Question | Technique | Benchmark | Applies where |
|---|---|---|---|---|
| P-24 | Does the multiprobe fit use enough distinct configurations and state its sensitivity floor, so that "homogeneous" edges and "negligible" bulk are resolved rather than assumed? | multiprobe separation | Ref. [12] (45 resistances, two fit parameters; bulk of "approx. 2 MΩ/sq" to ">100 MΩ/sq" quoted in its SI) | Fig. S1, Table S1, p. 4 |
| P-25 | Is the fitted edge conductance shown to be helical (length independence, quantization in short devices, field or temperature dependence), or could part of it be a parasitic non-helical edge channel? | edge λ | Ref. [46] (interprets a 6→8 µm increase of λ = Gedge R_K as "more simply" an additional parasitic edge channel); Ref. [12] | pp. 4–5, Fig. S1 |
| P-26 | When a gap is read from an Arrhenius slope, is the factor of two (activation energy = half the gap) stated, is the fit in the intrinsic-activation regime, and is the fit uncertainty reported? | activation-gap extraction | Ref. [36] (activation energy equals half the gap only in the highest-temperature regime) | Fig. 4c |
| P-27 | Over what range of the exponent does the data discriminate Mott from Efros–Shklovskii hopping, and do conclusions about ξ depend on the choice? | VRH analysis | Ref. [36] (ES hopping between puddles at the lowest temperatures) | Fig. 5, SI S5 |
| P-28 | Are devices with different dielectrics compared at equal electrostatic training state (field/charge) and with comparable thickness, deposition and device count? | gate training / dielectric comparison | unverified judgement: no source opened for a standard (Ref. [44] describes the training method for one dielectric) | Figs. 1–2 |
| P-29 | Is contact resistance, source-current heating and lock-in phase at multi-MΩ sheet resistance addressed in the Corbino measurement? | Corbino disk | unverified judgement (logic of the measurement; no source opened) | p. 6, SI S2 |

## Part B: Reference triage

Record checks were done with `verify_citations.py` on the references that have a DOI or arXiv identifier (identifiers I looked up myself in this run through Crossref/arXiv; the paper prints none). 12 records match; the single "mismatch" ([44], year 2022 vs 2023) is the arXiv preprint year against the published year and is not an error; one identifier I tried for [45] was not found and [45] is therefore "not checked". Records [4], [5], [37], [41], [42] etc. (2026) were not looked up. No notice (correction, concern, retraction) was returned for any record that was looked up.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [19] Benlemqwanssa 2024 (multiprobe) | basis of the method that produces every λ and σb | p. 4, SI S3 [2] | matches (doi:10.1103/PhysRevApplied.22.064059) | none found | high |
| [12] Meyer 2025 (Sci. Adv.) | platform; gate training and hysteresis at elevated T; benchmark for 77 K | pp. 2, 8 | matches (arXiv:2509.22185) | none found | high |
| [46] Meyer 2026 (PRB, in press) | dual-gate bulk/edge suppression; λ interpretation | pp. 2, 3, 8 | matches (arXiv:2607.19051) | none found | high |
| [36] Huang 2022 | theoretical basis of the puddle-hopping interpretation and decay-length estimate | pp. 2, 8, 9 | matches (doi:10.1103/PhysRevB.105.054206) | none found | high |
| [21] Lunczer 2019 | prior gate training; basis of "shift ... consistent with charge trapping" | pp. 2, 3 | matches (doi:10.1103/PhysRevLett.123.047701) | none found | medium |
| [44] Meyer 2023 (NJP) | training raises quantum scattering time in the same system | pp. 2, 3, 8 | matches (arXiv:2205.04828; preprint year 2022) | none found | medium |
| [55] Jia 2022 | dielectric screening weakens interactions in WTe₂ (claim p. 5) | p. 5 | matches (arXiv:2209.10422) | none found | medium |
| [43] Shekhar 2022 | source of εr ≈ 15–20 for HfO₂ (enters κ = 17.4) | pp. 2, 3 | matches (doi:10.1021/acsami.2c06176) | none found | medium |
| [50] Albertin 2005 | source of εr ≈ 5–6 for SiO₂/Si₃N₄ | p. 3 | matches (doi:10.1016/j.mee.2004.10.002) | none found | medium |
| [59], [60], [61], [63] Mott 1969; Shklovskii–Efros 1984; Efros–Shklovskii 1975; Aleiner–Shklovskii 1994 | theory behind VRH laws and g(0) | pp. 8–9, SI S5 | [61], [63] match; [59], [60] books/old papers not looked up | none found | medium (not read: textbook results) |

Background, low priority (record checked where an identifier was found): [1]–[3], [6]–[11], [13]–[18], [20], [22]–[24], [26]–[35], [37]–[42], [45], [47]–[49], [51]–[54], [56]–[58]. Mismatches or records not found: [45] (identifier not located; "not checked"), [62] is a duplicate entry of [25] (same PRL, record lacks the article number). Recent references ([4], [5], [37], [41], [42], dated 2026) were not looked up.

Incomplete or placeholder citations: [46] is cited as "Phys. Rev. B (2026)" with no volume or page (an arXiv version exists); [62] duplicates [25]; SI reference [7] (Yakimov 2000) and SI [6] (= main [63]) are used for g(0) and R. No "[ref]" placeholders.

Relevant work not cited: none named with enough specificity to list.

## Reading list for Phase 4

[12], [19], [36], [46] (high), and [44], [55] and [21] (medium, read because their statements are applied directly to the claims at pp. 2–3 and 5). [19] and [21] are paywalled: the full text could not be opened.
