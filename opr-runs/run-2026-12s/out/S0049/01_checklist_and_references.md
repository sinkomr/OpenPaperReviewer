# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: ambient XRD; ambient ρ(T); ac susceptibility with a critical slowing-down analysis; megabar DAC resistance measurements in a solid medium (van der Pauw, PPMS and ³He cryostat); Hall resistance in the DAC; Hc2(T) from a G-L form; high-pressure powder XRD with Rietveld and Birch–Murnaghan fits. Ad hoc items were written for the four that carry a headline: DAC transport (P-24 to P-26), Hall resistance (P-27), the ac-susceptibility freezing analysis (P-28), high-pressure XRD (P-29). None was written for the ambient XRD and ambient ρ(T) (routine), or the Hc2 fit (covered by C-UNCERTAINTY).

Core cards dropped: C-CONTROLS item 2 (protection against expectation: randomization and blinding do not apply to a measurement of one crystal's resistance and lattice parameter), and C-EVIDENCE item 1 (no claim is tier 3).

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; no statement found |
| P-2 | Is the analysis described well enough to repeat (Rietveld model, Tc criterion, Hall fit, EOS fit)? | C-AVAILABILITY 2 | Figs. 2–3, pp. 5, 7, 9–10 |
| P-3 | Does each reported quantity carry an uncertainty and how was it obtained (Tc, Hc2, α, lattice parameters, T_SG, τ0, zν′, pressure)? | C-UNCERTAINTY 1 | Figs. 1–4 |
| P-4 | Are uncertainties carried into derived quantities (ξ from Hc2, c/a, B0)? | C-UNCERTAINTY 2 | p. 7, pp. 9–10 |
| P-5 | Is the calibration of each instrument described (pressure scale, thermometry in the DAC, temperature at the sample)? | C-UNCERTAINTY 3 | p. 5 |
| P-6 | Is there a comparison in which the claimed effect (suppression of SC-I by Mn) should be absent, and is it shown there? | C-CONTROLS 1 | pristine comparison, Fig. 4 inset |
| P-7 | For each headline interpretation (magnetic pair breaking; electronic reconstruction; Mn "reshapes" the phase diagram), is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | pp. 11–12 |
| P-8 | Is each step between raw and plotted data described (Hall antisymmetrization, Tc criterion, Rietveld background, integration)? | C-PROCESSING 1 | pp. 5, 7, 9 |
| P-9 | For the headline results, is the unprocessed data shown alongside the processed version (raw XRD images, raw R(T))? | C-PROCESSING 2 | Figs. 2–3 |
| P-10 | Do the features claimed (Tc onset near 100 GPa; c/a upturn above ≈ 75 GPa; Hall sign change) survive reasonable changes in processing (Tc criterion, background, refinement)? | C-PROCESSING 3 | Figs. 2b, 3d, 4 |
| P-11 | Does more than one independent kind of measurement support each headline claim (e.g., superconductivity: zero resistance, field dependence, magnetic shielding)? | C-EVIDENCE 2 | H1, H3, H7 |
| P-12 | Does each conclusion in the abstract and conclusions correspond to a specific result, stated no more strongly than that result? | C-EVIDENCE 3 | abstract; Sec. IV |
| P-13 | Does any quoted or plotted value lie beyond an established limit or far from values reported by others? | C-EVIDENCE 4 | Tc, Hc2, B0, c/a |
| P-14 | Are the same samples and values given everywhere (x = 0.089; pressures; Tc 3.25 K; Hc2)? | C-CONSISTENCY 1 | all |
| P-15 | Can the derived numbers be recomputed from the values given (2.1%, ξ, EOS, α)? | C-CONSISTENCY 2 | pp. 5, 7, 10 |
| P-16 | Does each figure show what the text and captions say (axes, panel order, labels)? | C-CONSISTENCY 3 | Figs. 1–4 |
| P-17 | Where two panels are presented as separate measurements, do they show different data (Fig. 2d against Fig. 4 α; Fig. 3d against 3e)? | C-CONSISTENCY 4 | Figs. 2d, 4, 3d,e |
| P-18 | For each result, is the number of independent samples stated and what counts as one (crystals, DAC runs)? | C-STATISTICS 1 | all high-pressure data |
| P-19 | Are conclusions based on effect sizes with uncertainties, not only on thresholds (Tc trend, c/a change)? | C-STATISTICS 2 | Figs. 3d, 4 |
| P-20 | Are the choices affecting the result (which pressures are shown, 90% criterion, fit ranges) fixed or disclosed? | C-STATISTICS 3 | Figs. 2, 4 |
| P-21 | Is the scatter what the measurement should give (Hall data above 60 GPa; Fig. 1d points on the fit line)? | C-STATISTICS 4 | Figs. 1d, 2d |
| P-24 | (ad hoc, DAC transport) Is the pressure read at the temperature of measurement, with an uncertainty, on a scale appropriate for the pressure range? Benchmark: the paper's own scale [40], C-001. | ad hoc | p. 5 |
| P-25 | (ad hoc, DAC transport) Does the paper address the nonhydrostatic stress of a solid medium on the pressure dependence of Tc, with a reference run in the same medium? Benchmark: Klotz et al., C-002. | ad hoc | p. 5; p. 11 |
| P-26 | (ad hoc, DAC transport) Is superconductivity shown by zero resistance, a field-dependent shift of the transition, and a statement of the volume fraction or of the limit on it? Unverified judgement: no source was opened for this item. | ad hoc | pp. 7, 12 |
| P-27 | (ad hoc, Hall) Is the sign of a van der Pauw Hall slope in a DAC interpreted with the caveat that a multiband metal does not map the sign to dominant electron-type or hole-type carriers, and with the magnetic state of the sample at the measuring temperature considered? Unverified judgement: no source was opened for this item. | ad hoc | pp. 7–8, 11 |
| P-28 | (ad hoc, spin glass) Does the freezing analysis separate a cluster glass from a canonical spin glass or a superparamagnet by more than the fit parameters (dc ZFC/FC, memory, aging), and are fit uncertainties given? Benchmark: critical slowing-down formalism, Hohenberg and Halperin [43], C-003. | ad hoc | p. 6, Fig. 1c,d |
| P-29 | (ad hoc, XRD) Is the sensitivity of the XRD to weak extra reflections stated, are lattice-parameter uncertainties given, and are EOS parameters in a sensible range (Birch [48], C-004)? | ad hoc | pp. 9–10 |

The ids P-22 and P-23 are unused (reserved when dropping items).

## Part B: Reference triage

Record checks used `verify_citations.py` on the DOIs of the references listed below. The paper gives no DOIs, so I supplied the ones I found by Crossref search; a match on first author, year and title means the DOI belongs to the cited work. No notice was reported on any of them.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [9] Dong et al., Adv. Mater. 34, 2103168 (2022) | comparison and benchmark; source of the key numbers for pristine 2H-TaS2 (SC-II near 86 GPa; structural modification; hole density; Fig. 4 inset) | pp. 3, 7, 9, 10, 11, 12 | matches | none | high |
| [37] Li et al., JACS 148, 13644 (2026) | source of the sample (composition series, x = 0.089, TEM on x = 0.282, magnetic ground states) | pp. 3–6, 8 | matches (DOI 10.1021/jacs.5c19623) | none | high |
| [8] Zhao et al., PRB 101, 134506 (2020), [11] Freitas et al., PRB 93, 184512 (2016) | one of several supports for the pristine SC-I behavior | pp. 3, 11 | matches (both) | none | medium |
| [34] Abrikosov and Gor'kov, Sov. Phys. JETP 12, 1243 (1961) | theoretical basis for magnetic pair breaking | p. 3 | not checked (no DOI) | not checked | medium |
| [40] Akahama and Kawamura, J. Appl. Phys. 100, 043516 (2006) | basis of the pressure scale | p. 5 | matches | none | medium |
| [44] Kumar et al., PRB 102, 184414 (2020) | source for the "typical range" of τ0 and zν′ for cluster glasses (a double-perovskite oxide) | p. 6 | matches | none | medium |
| [42] Mydosh, Spin Glasses (1993); [43] Hohenberg and Halperin, RMP 49, 435 (1977) | basis of the critical slowing-down relation | p. 6 | [43] matches; [42] book, not checked | none | low (method formula) |
| [31] Miao et al., PRL 136, 146501 (2026); [45] Feng et al.; [46] Polian et al.; [47] Qi et al. | cited for a possible electronic topological transition behind a c/a anomaly | p. 9 | [31] matches; [45]–[47] not checked | none | low |
| [48] Birch, Phys. Rev. 71, 809 (1947); [38] DIOPTAS; [39] GSAS-II | method/software | pp. 5, 10 | matches (all three) | none | low |

Background references, low priority: [1]–[4], [5]–[7], [10], [12]–[33], [35], [36]. Records checked and matching for [10], [12], [15], [16]; the rest were not checked (no identifier given by the paper). None found with a mismatch or a notice.

Other citations of note: [41] is a placeholder supplement link ("http://link.aps.org/supplemental/xxxxxx"); it is a citation with no usable target. There are no "[ref]" placeholders in the text. All reference numbers 1–48 appear in the list.

Relevant uncited work: I can name no specific source I could verify and would expect the paper to cite, so I list none.
