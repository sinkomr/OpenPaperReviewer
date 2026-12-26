# Checklist and reference triage

## Part A: Checklist

Techniques: (1) microwave ESR with superconducting planar resonators; (2) line-shape fitting in a metal; (3) millikelvin thermometry under microwave drive; (4) mean-field modelling. Ad hoc items written for 1–3.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code or a repeatable description given? | C-AVAILABILITY | background, fits |
| P-3 | Does each reported quantity carry an uncertainty with its origin? | C-UNCERTAINTY | g, ΔB, a, model parameters |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY | Fig. 3d, 4d, SM model |
| P-5 | Are field, frequency and temperature calibrations described? | C-UNCERTAINTY | SM |
| P-6 | Is there a comparison where the effect should be absent (empty resonator, reference sample)? | C-CONTROLS | ESR signal, background |
| P-7 | Are ordinary alternatives to headline interpretations tested? | C-CONTROLS | g → 2, matching, AF shift |
| P-8 | Is every processing step described well enough to repeat? | C-PROCESSING | Q(B) to g, ΔB |
| P-9 | Are unprocessed data shown for headline results? | C-PROCESSING | Figs. 2a, S3 |
| P-10 | Do the features survive other background and line-shape choices? | C-PROCESSING | AF g and ΔB |
| P-11 | Is the evidence proportionate for tier-3 claims? | C-EVIDENCE | matching, loss of quasiparticles |
| P-12 | Does more than one line of evidence support each headline claim? | C-EVIDENCE | whole paper |
| P-13 | Does each conclusion match a result, no more strongly? | C-EVIDENCE | pp. 4–5 |
| P-14 | Does any value lie beyond established limits? | C-EVIDENCE | g values |
| P-15 | Are values the same everywhere (text, figures, SM)? | C-CONSISTENCY | g(AF), axes |
| P-16 | Can quoted derived numbers be recomputed? | C-CONSISTENCY | 1.68 GHz, 3.72, T1 |
| P-17 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2–4 |
| P-18 | Do panels presented as separate measurements show separate data? | C-CONSISTENCY | Fig. 4d |
| P-19 | Is the number of independent samples stated? | C-STATISTICS | one crystal |
| P-20 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | matching, a vs A |
| P-21 | Are analysis choices (offsets, fit ranges, shown data) disclosed and justified? | C-STATISTICS | Fig. 4d, fits |
| P-22 | Does the scatter match the stated uncertainties? | C-STATISTICS | Figs. 3, 4 |
| P-23 | For lines whose width approaches the resonance field, are both circular components of the drive field included? Benchmark: Johnston, arXiv:1808.05436 [C-006] | ad hoc (line shape) | 1.5 GHz, AF phase |
| P-24 | Is the absence of microwave heating shown for the modes and temperatures used? Benchmark: unverified judgement | ad hoc (thermometry) | SM, Fig. S2 |
| P-25 | Is the field-dependent background of the resonator and sample losses characterized independently of the ESR line? Benchmark: the SM's own statement that both exist | ad hoc (resonator ESR) | SM |

No core card item was dropped. There are no user concerns.

## Part B: Reference triage

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] Wölfle & Abrahams 2015 | theory for T^(3/4) and Zeeman renormalization | p. 4–5, SM | matches | none found | high |
| [55] Hu, Chen, Si 2024 | theory basis of "loss of quasiparticles" | p. 5 | matches | none found | high |
| [53] Kutuzov 2008 | source of g = 3.777 | p. 5 | matches | none found | high |
| [42] Wölfle & Abrahams 2009 | expectation T², constant g | p. 4 | matches | none found | high |
| [46] Scheffler 2013 | basis of method | p. 2 | matches | none found | high |
| [51] Yang 2023 | comparison, critical slowing down | p. 4–5 | matches | none found | medium |
| [34] Sichelschmidt 2003 | first ESR, log g, single-ion Kondo | p. 2, 5 | matches | none found | medium |
| [44] Sichelschmidt 2010 | cited for resistivity cross section | p. 5 | matches | none found | medium |
| [17] Gegenwart 2002 | A(B), T_PFL | p. 4 | matches | none found | medium |
| [43] Schaufuss 2009 | earlier ESR at higher field | p. 2 | matches | none found | low |
| [47] Förster 2010, [48] Fazlizhanov 2026 | ordered-state ESR comparison | p. 3 | [47] matches; [48] not checked by script | none found | medium |
| [54] Wiemann 2015 | broadband ESR | p. 5 | matches | none found | low |
| [56] Ishida 2002 | NMR fluctuations | p. 5 | matches | none found | medium |

Background, low priority: [1]–[9], [11]–[16], [18]–[33], [35]–[41], [49], [50], [52], [57]–[59]. Records looked up for [1], [3], [5], [21], [35] match; the rest were not checked.

- No placeholder citations found. SM reference numbers restart at [1], so "[21]" in the SM is main-text [10].
- Relevant work not cited: none that the argument depends on. For the protection of the uniform spin resonance from Fermi-liquid renormalization, see Maiti, Imran and Maslov, arXiv:1510.02534 [C-005].
