# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven apply). Ad hoc items cover two techniques: VUV transmission spectroscopy of irradiated crystals, and cryogenic irradiation with color-center kinetics.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available, and is the analysis repeatable? | C-AVAILABILITY | whole paper |
| P-2 | Do quantities carry uncertainties with stated origin, propagated into derived values? | C-UNCERTAINTY | Table I, Figs. 2–4 |
| P-3 | Are the spectrometer, PMT and dose calibrations described? | C-UNCERTAINTY | Sec. II |
| P-4 | Is there a control in which damage should be absent, for each irradiation campaign? | C-CONTROLS | DT, DC, UC |
| P-5 | Are ordinary alternatives to lattice damage tested (surface films, drift, spot overlap)? | C-CONTROLS | Figs. 2–4 |
| P-6 | Are the processing steps from raw spectra to plotted transmission described? | C-PROCESSING | Figs. 2–4 |
| P-7 | Is the evidence proportionate, with independent lines for headline claims? | C-EVIDENCE | abstract, conclusion |
| P-8 | Do abstract and conclusion match the body in scope (samples, temperatures, sources)? | C-EVIDENCE, C-CONSISTENCY | abstract, Sec. V |
| P-9 | Do samples, values and figures agree everywhere, and do derived numbers recompute? | C-CONSISTENCY | Table I, text |
| P-10 | How many independent samples stand behind each result, and was run order controlled? | C-STATISTICS | Table I |
| P-11 | Is the probed area matched to (inside) the irradiated spot, with the overlap known? | ad hoc (transmission spectroscopy); benchmark: geometry, no outside source | Sec. II, Fig. 4 |
| P-12 | Are reference and irradiated spectra taken on the same crystal, with repeatability measured? | ad hoc (transmission spectroscopy); benchmark: JCGM 100:2008 (card C-UNCERTAINTY) | Figs. 2–4 |
| P-13 | Is photo-induced carbon deposition separated from bulk damage? | ad hoc (VUV optics); benchmark: Yao-Leclerc et al., SOLEIL, doi:10.1117/12.886970 (abstract) | Figs. 3, 4 |
| P-14 | Are defects identified (absorption bands, annealing, luminescence) before a defect mechanism is assigned? | ad hoc (color-center kinetics); unverified judgement | Sec. IV |
| P-15 | Is the claimed immobility of a defect consistent with its jump rate or measured mobility at those temperatures? | ad hoc (color-center kinetics); benchmark: Arrhenius estimate; Letz and Parthier, arXiv:cond-mat/0607725 | Sec. IV |

Dropped from the cards: the image-duplication question of C-CONSISTENCY item 4 applies only to spectra (no repeated curves were seen apart from the shared reference lines); C-CONTROLS item 2 (blinding) is noted but carries no claim.

## Part B: Reference triage

Record checks used `verify_citations.py` with identifiers found by the reviewer (the paper prints none, except arXiv numbers).

| Ref | Role | Where | Record | Notices | Priority |
|---|---|---|---|---|---|
| [13] Zhang 2024 | source of number (comb power) | Intro, Sec. IV | matches | none | medium |
| [15] Ooi 2026 | zero-crossing temperature | Intro, IV, V | matches | none | medium |
| [17] Toscani De Col 2026 | power level; clock demonstration | Intro | matches | none | medium |
| [18] Huang 2026 | source of 5 µW | Intro, IV | matches | none | medium |
| [23] Rix thesis | basis of mechanism (barriers) | IV | not checked (host blocked) | — | high |
| [26] Higgins 2025 | zero-crossing temperature | Intro, IV | matches | none | high |
| [27] Schaden thesis | basis of "strongly reduced below 180 K" | II, IV | exists on reposiTUm (search result); full text blocked | — | high |
| [29] Guan 2025 | condensation on cooled crystals | III, V | exists (arXiv:2410.18134 read) | none found | medium |
| [31] Corning data sheet | 0.04 % bound | II | not found under the cited product name; sibling data sheet found by search | — | low |
| [33]–[35] STE, luminescence | mechanism | IV | match | none | medium |
| [37] Guan 2026 | quenching suppressed by cooling | V | arXiv:2505.03852 read | none found | high |
| [38] Schaden 2025 | quenching suppressed by cooling | V | matches | a correction is registered (content not opened) | high |
| [39] Guan 2026 | defects and quenching | V | matches | none | high |
| [21] Guesmi 2025 | single-photon absorption via defects | Intro, IV | matches | none | medium |
| [25] Beeks thesis, [28] Beeks 2023 | crystal properties | II | [28] matches; [25] host blocked | none | low |

Other references, background, low priority: [1]–[12], [14], [16], [19], [20], [22], [24], [30], [32], [34], [36]. Records confirmed for [1]–[13], [15]–[18], [20], [21], [26], [28], [33]–[35]. The DOI the reviewer first tried for [22], [24], [32] and [36] was wrong (reviewer's guess, not printed in the paper); title searches found the works. [14] and [19] not checked (no identifier).

Incomplete or placeholder citations: none seen.

Relevant uncited work: none added beyond the cited sources.
