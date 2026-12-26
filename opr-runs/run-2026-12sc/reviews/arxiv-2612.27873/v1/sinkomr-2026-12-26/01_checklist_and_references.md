# Checklist and reference triage

## Part A: Checklist

Techniques behind the headline claims: AC susceptibility (two-coil) in a cubic anvil cell; powder synchrotron XRD in a diamond anvil cell; inversion of an ab initio based scaling relation. Ad hoc items were written for all three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (Tc extraction, inversion for u) described well enough to repeat? | C-AVAILABILITY 2 | Figs. 1, 3; Eq. (1) |
| P-3 | Do the same quantities have the same values in abstract, text, figures and conclusion? | C-CONSISTENCY 1 | abstract, pp. 1–5 |
| P-4 | Can quoted numbers be recomputed from the figures? | C-CONSISTENCY 2 | p. 2, Figs. 1–3 |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–3 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Fig. 1 |
| P-7 | Is there a comparison in which the effect should be absent? | C-CONTROLS 1 | NCCO, p. 2 |
| P-8 | Were steps taken against expectation shaping the analysis (e.g. fit window)? | C-CONTROLS 2 | Fig. 3 |
| P-9 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | pp. 2–4 |
| P-10 | Is evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | dome |
| P-11 | Does an independent method support each headline claim? | C-EVIDENCE 2 | resistivity, SM |
| P-12 | Are conclusions stated no more strongly than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-13 | Is any value beyond established limits or best reports? | C-EVIDENCE 4 | whole paper |
| P-14 | Is each processing step (background, midpoint definition) described? | C-PROCESSING 1 | Fig. 1, 3 |
| P-15 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 1, Fig. S6 |
| P-16 | Do the features survive a different Tc criterion or fit range? | C-PROCESSING 3 | Fig. 3 |
| P-17 | Number of samples, runs and pressure loadings behind each result? | C-STATISTICS 1 | p. 2 |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | Tc, u, z_R |
| P-19 | Are exclusions and choices of shown data disclosed? | C-STATISTICS 3 | Fig. 1, 3 |
| P-20 | Is scatter consistent with stated errors? | C-STATISTICS 4 | Figs. 2, 3 |
| P-21 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | Tc, p, a, c, u |
| P-22 | Are uncertainties carried into derived u and fit curve? | C-UNCERTAINTY 2 | Fig. 3 |
| P-23 | Is pressure calibration described for each cell? | C-UNCERTAINTY 3 | p. 2 |
| P-24 | Is the hydrostaticity of the medium and cell established over the range used (Klotz et al. 2009 as the practice of characterizing media, C-010; grease is not among the media it covers)? | ad hoc (AC susceptibility under pressure) | p. 2 |
| P-25 | Are onset and midpoint both reported when transitions broaden, and the shielding fraction tracked? Benchmark: none verified; unverified judgement | ad hoc (AC susceptibility) | Figs. 1, 3 |
| P-26 | Is reproducibility shown on a second specimen or on decompression (as done for x = 0.17 in Rotundu et al. 2013, C-001)? | ad hoc (AC susceptibility) | p. 2 |
| P-27 | Are XRD patterns, refinement quality and possible minority phases (T phase) shown? Benchmark: Rotundu et al. 2013 (C-001) | ad hoc (XRD) | Fig. 2 |
| P-28 | Do XRD conditions (temperature, medium) match those of the Tc measurement? Benchmark: Zhao et al. 2026 (C-002) | ad hoc (XRD) | Fig. 2 |
| P-29 | Is the scaling relation validated for the class of material it is applied to, and is the inversion's uncertainty and branch stated? Benchmark: Schmid et al. 2023 (C-003) | ad hoc (scaling inversion) | Eq. (1) |

No core card was dropped as a whole.

## Part B: Reference triage

Record checks were run with verify_citations.py on 2026-12-25 over the 38 references with a DOI: 37 match; [31] is reported as a first-author mismatch, which is a given-name/family-name order difference in the registry record (Takemura, Kenichi). No retraction or correction was reported. [30] is the paper's own supplement and has no record.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [36] Rotundu 2013 | only prior high-pressure study of PCCO the paper discusses | p. 2 | matches | none found | high |
| [24] Schmid 2023 | theoretical basis of Eq. (1) | pp. 1, 3 | matches | none found | high |
| [26] Li 2019 | source of the factor 4 in Eq. (1) | pp. 1, 4 | matches | none found | high |
| [22] Yamamoto 2015 | supports cubic-cell hydrostaticity; Hg-cuprate numbers | pp. 1–3 | matches | none found | high |
| [20] Morée 2024 | scaling relation, supporting | pp. 1, 3 | matches | none found | medium |
| [21] Takeshita 2013 | Hg1223 number | p. 1 | matches | none found | medium |
| [23] Morée 2022 | method of ab initio Hamiltonians | p. 1 | matches | none found | medium |
| [27]–[29] | NCCO weak pressure dependence | pp. 1, 2 | match | none found | medium |
| [33]–[35] Wilhelm | T′→T transition pressures | p. 2 | match | none found | medium |
| [39] Morée & Amadon 2018 | U sensitivity to 4f occupation | p. 4 | matches | none found | medium |

Background, low priority: [1]–[19], [25], [31], [32], [37], [38] (only [31] differs, as above).

**Incomplete citations.** The reference list is complete. [30], the Supplemental Material, carries much of the method and was not available.

**Relevant work not cited.**
- J. Zhao et al., "Pressure-induced Lifshitz and quantum phase transitions in electron-doped cuprate superconductor" (arXiv:2512.11439; PNAS, doi:10.1073/pnas.2622416123): in Pr0.87LaCe0.13CuO4, Tc vanishes near 17.6 GPa and the Hall coefficient changes sign near 10 GPa. It bears directly on the two features reported here (C-002).
- J. T. Markert et al., Phys. Rev. Lett. 64, 80 (1990): Tc under pressure to about 2 GPa in Pr-, Nd-, Sm- and Eu-based electron-doped cuprates (C-011).
- Y. Dagan et al., Phys. Rev. Lett. 92, 167001 (2004): transport evidence for a quantum phase transition in Pr2−xCexCuO4 films near x = 0.165, a candidate mechanism in this compound (C-012).
