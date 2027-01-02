# Checklist and reference triage

## Part A: Checklist

Techniques: 2PPE-ARPES (headline; ad hoc items below), 1PPE-ARPES (reference dispersion; no ad hoc items), Bridgman growth (none).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind Figs. 2-4 available? | C-AVAILABILITY | whole paper |
| P-2 | Are fits and integrations described well enough to repeat? | C-AVAILABILITY | Notes I, III |
| P-3 | Do node, DP, resonance and Δμ values carry uncertainties, and how were they obtained? | C-UNCERTAINTY | pp. 3-4, Figs. 3, 4 |
| P-4 | How are EF, work function and EDP calibrated? | C-UNCERTAINTY | Figs. 2, 4 |
| P-5 | Is there a measurement where the effect should be absent, and is it absent? | C-CONTROLS | Bi2Se3, 150 K |
| P-6 | Is each ordinary alternative to competition and to μ control tested? | C-CONTROLS | p. 4 |
| P-7 | Are normalization, integration windows and fit ranges stated? | C-PROCESSING | Figs. 4(d,e), S1 |
| P-8 | Do the features survive other processing choices (reference temperature, background form)? | C-PROCESSING | Figs. 4, S1 |
| P-9 | Is the evidence proportionate, and is each headline supported by independent lines? | C-EVIDENCE | abstract |
| P-10 | Do abstract and summary say no more than the results? | C-EVIDENCE | abstract, p. 5 |
| P-11 | Do values and statements agree between text, figures and supplement? | C-CONSISTENCY | all |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Figs. 2-4 |
| P-13 | How many samples, cleaves and temperature series? | C-STATISTICS | all |
| P-14 | Does scatter agree with quoted error bars, and do fits describe the data? | C-STATISTICS | Fig. 4(e) |
| P-15 | Is interference (coherence) shown by a lineshape, phase or time-resolved measurement? Benchmark: Ogawa et al., PRL 78, 1339 (1997) [C-002]; Eickhoff et al., PRL 107, 176804 (2011) [C-003] | ad hoc (2PPE) | abstract |
| P-16 | Are initial-, intermediate- and final-state features separated by the photon-energy slope (2, 1, 0), for each feature assigned? Benchmark: Sobota et al., PRL 111, 136802 (2013) [C-004] (2PPE of occupied and unoccupied states); the slopes follow from energy conservation | ad hoc (2PPE) | Figs. 2, 3 |
| P-17 | Is a temperature-driven band shift shown to be reversible and separated from adsorption and aging? Benchmark: Jiang et al., arXiv:1205.0032 [C-005] | ad hoc (ARPES) | Fig. 4 |

C-EVIDENCE item on values beyond established limits: applied to the size of the μ shift. No core card was dropped.

## Part B: Reference triage

Record check by identifier lookup (`verify_citations.py`, OpenAlex, Crossref). Identifiers were supplied by the reviewer because the reference list prints none. No correction or retraction was reported for any record looked up.

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [43] Schöttke 2026 | sole support for the unoccupied states of Bi2Te3 and Bi2Se3 | p. 3, Notes II, III | matches (doi:10.1103/skxr-hb16) | high |
| [48] Yamamoto 2011 | one of several for T-dependent μ; only one on these materials | p. 4 | matches (doi:10.2320/matertrans.E-M2011809) | high |
| [19]-[21] Güdde, Eickhoff, Cui | theoretical basis: interfering pathways | pp. 1, 2 | match | high ([20]), medium |
| [16], [17] Petek, Ogawa | basis: coherent sensitivity of 2PPE | p. 1 | match | medium |
| [42] Sobota 2013 | basis: resonant 2PPE probes intermediate states | p. 2 | matches | medium |
| [45]-[47] Ashcroft, Brouet, Song | support: μ shift with T | p. 4 | [46], [47] match; [45] textbook, not checked | medium |
| [41] Iwata 2024 | 1PPE instrument | p. 2 | matches | low |

Background, low priority: [1]-[15], [18], [22]-[41], [44] (a footnote), [49]-[51]. All with identifiers looked up match; no notices.

Incomplete or placeholder citations: none. [44] is a footnote in the reference list.

Relevant work not cited: Niesner et al., Phys. Rev. B 86, 205403 (2012), arXiv:1210.3281 [C-006], a 2PPE-ARPES and DFT study of the unoccupied states of Bi2Te3 and Bi2Se3, which a reader would expect beside [43].
