# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: all seven. No core-card item was dropped.

Techniques that matter to the headline: (1) temperature- and polarization-dependent Raman spectroscopy, (2) DFT band structure and DFPT phonons, (3) heat capacity and resistance. Ad hoc items were written for (1) and (2). (3) is routine here and has none.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis code available, or the analysis described well enough to rewrite? | C-AVAILABILITY | Raman fits, DFT |
| P-3 | Does each quantity carry an uncertainty, with its origin? | C-UNCERTAINTY | Tables S1–S3, Figs 5–7 |
| P-4 | Are uncertainties carried into derived quantities (the ratios)? | C-UNCERTAINTY | 5×, 3× ratios |
| P-5 | Is calibration described (Raman shift, temperature)? | C-UNCERTAINTY | Raman, Cp, R |
| P-6 | Is there a comparison in which the claimed effect should be absent? | C-CONTROLS | e–ph and anisotropy claims |
| P-7 | Were analysis choices protected against expectation? | C-CONTROLS | peak fitting |
| P-8 | Is each ordinary alternative tested by a measurement? | C-CONTROLS | mechanism claims |
| P-9 | Is the evidence proportionate to each tier-3 claim? | C-EVIDENCE | anisotropy, mechanism |
| P-10 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE | headline claims |
| P-11 | Does each abstract and conclusion statement match a result? | C-EVIDENCE | abstract, conclusion |
| P-12 | Does any value lie beyond an established limit? | C-EVIDENCE | 2Δ/k_BT ratio, λ |
| P-13 | Is each processing step described? | C-PROCESSING | baseline, normalization, fits |
| P-14 | Are unprocessed data shown or available? | C-PROCESSING | Raman |
| P-15 | Do the features survive other reasonable fit choices? | C-PROCESSING | N3 fits, Fano fits, ZF counts |
| P-16 | Same values everywhere? | C-CONSISTENCY | abstract, text, tables, figures |
| P-17 | Can quoted numbers be recomputed? | C-CONSISTENCY | ratios, fit curves |
| P-18 | Do figures show what the text says? | C-CONSISTENCY | Figs 3, 5, 7, S5 |
| P-19 | Are separate measurements shown by separate data? | C-CONSISTENCY | HO and VO spectra |
| P-20 | Is the number of samples stated? | C-STATISTICS | all measurements |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | ratios |
| P-22 | Are analysis choices (which modes, which windows) disclosed? | C-STATISTICS | mode selection |
| P-23 | Is the scatter consistent with the quoted error bars? | C-STATISTICS | Figs 6, 7 |
| P-24 | Does a given zone-centre mode have the same frequency and width in both polarization geometries, as group theory requires for a non-degenerate mode? Benchmark for the tensor selection rules: Loudon, Adv. Phys. 13, 423 (1964), doi:10.1080/00018736400101051; that frequency and width belong to the mode is the reviewer's textbook statement. | ad hoc (Raman) | N3, N6, N14–N19 |
| P-25 | Do the polarized intensities obey the selection rules of the stated geometry? Benchmark: same. | ad hoc (Raman) | Fig. 4, Fig. S2 |
| P-26 | Is one physically grounded anharmonic baseline (two-phonon decay) written correctly and used for all modes? Benchmark: Klemens, Phys. Rev. 148, 845 (1966), doi:10.1103/PhysRev.148.845. | ad hoc (Raman) | p. 9, Tables S2, S3 |
| P-27 | Is line asymmetry separated from overlapping peaks and fit-window effects? Benchmark: Fano, Phys. Rev. 124, 1866 (1961), doi:10.1103/PhysRev.124.1866, for the line-shape form; the overlap test itself is unverified judgement. | ad hoc (Raman) | Fig. S5 |
| P-28 | Are the phonon path, cell and supercell stated, and does the calculation sample the CDW wavevector? Benchmark: Hinuma et al., Comput. Mater. Sci. 128, 140 (2017), doi:10.1016/j.commatsci.2016.10.015. | ad hoc (DFT) | Fig. 3 |
| P-29 | Is a claim about e–ph coupling channels backed by computed e–ph matrix elements, linewidths or coupling strengths? (unverified judgement) | ad hoc (DFT) | abstract, Sec. 2.2–2.3 |
| P-30 | Is laser heating excluded (power stated, power test or anti-Stokes check)? (unverified judgement) | ad hoc (Raman) | all temperature series |

## Part B: Reference triage

Record checks used `verify_citations.py` on 61 of 62 entries after DOIs were found through Crossref (ref. 53 has no identifier and was not checked). The one lookup that failed (ref. 13, HTTP 429) matched its Crossref record. The script reported no correction or retraction on any record it looked up.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 20 Watson 2023 | basis of the "no nesting at q" premise | p. 2, p. 4 | matches (the list omits the journal name) | none found | high |
| 27 Yao 2024 | sole or main support for "FSN insufficient" and strong coupling; gate result | p. 2, p. 3 | matches | none found | high |
| 23 Dai 1992 | source of the 41 meV gap | p. 2 | matches | none found | high |
| 13 Liu 2023 | TCDW range, θ_D, transport agreement | pp. 1–5, 10 | matches | none found | high |
| 19 Fleming 1990 | q_CDW, 200 K fluctuations | p. 2, p. 8 | matches | none found | high |
| 48 Kuiri 2020 | form of the e–ph fit function | p. 9 | matches | none found | high |
| 39 Rawat 2024 | fit model; "strongly coupled" comparison | pp. 7–10 | matches | none found | high |
| 49 Tediosi 2009 | "strongly coupled" comparison | p. 10 | matches | none found | high |
| 46 Lazarević 2011 | analogy for intensity behaviour | p. 9 | matches (author list incomplete in the paper) | none found | medium |
| 2 Pandey 2020 | analogy for intensity behaviour | pp. 1, 8, 9 | year differs: cited 2019, record 2020 | none found | medium |
| 24 Spijkerman 1995 | two-distortion structure | p. 2 | matches | none found | medium |
| 11 Tu 2025 | anharmonicity destroys CDW | pp. 1, 9 | matches | none found | medium |
| 50 Song 2026 | analogy for directional anharmonicity | p. 10 | matches | none found | medium |
| 28 Zhao 2022 | mode assignment, b-axis indicator | pp. 3, 6, 7 | matches (repeated as ref. 62) | none found | medium |
| 21, 22 He 2018, 2017 | TCDW; earlier transport | p. 2 | matches | none found | medium |
| 51 Zhang 2022, 52 Inglesfield 1980 | BWF function; lattice dynamics and ICDW | p. 10 | matches | none found | medium |

Background, low priority: 1, 3–10, 12, 14–18, 25, 26, 29–35, 37, 38, 40–45, 47, 54–62. Ref. 36 (Sunshine and Ibers) matches in authors, title, volume and pages but is dated 2002 in the paper and 1986 in the record.

**Incomplete or irregular citations:** ref. 20 has no journal name; ref. 36 has the wrong year; refs 28 and 62 are the same work; ref. 46 lists "Petrovic" without initials.

**Relevant work not cited:** J. Lüdecke, M. Schneider, S. van Smaalen, J. Solid State Chem. 153, 152 (2000), doi:10.1006/jssc.2000.8766. A reader would expect it because the paper discusses the 2q distortion and its persistence to about 200 K: ref. 20 attributes that persistence to this work (ref. 21 cites it together with ref. 19), and ref. 22 attributes the 2q Ta modulation to it. Only its bibliographic record was reached here.
