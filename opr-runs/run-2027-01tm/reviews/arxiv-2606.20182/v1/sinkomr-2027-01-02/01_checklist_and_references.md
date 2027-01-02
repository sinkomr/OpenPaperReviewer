# 01 Checklist and reference triage

## Part A: Checklist
Core cards used: all seven. Ad hoc items were written for three techniques: anomalous Hall scaling analysis, anomalous Nernst / thermoelectric analysis, and topological-band identification. Benchmarks are cited by citation id (see citations.json).

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data, code and raw field sweeps available? | C-AVAILABILITY | whole paper |
| P-2 | Do derived values carry uncertainties that include fit-range and systematic errors? | C-UNCERTAINTY | Figs. 1–3, pp.2–4 |
| P-3 | Are nulls or controls shown (zero-field offsets, field reversal, gradient reversal)? | C-CONTROLS | Figs. 1b, 3a |
| P-4 | Are background subtraction, antisymmetrization and extrapolation defined and stable to the choices made? | C-PROCESSING | pp.2–3 |
| P-5 | Is the evidence in proportion to each mechanism claim? | C-EVIDENCE | abstract, conclusion |
| P-6 | Do text, figures, equations and conclusion agree in values and units? | C-CONSISTENCY | whole paper |
| P-7 | Are fit parameters constrained by the number of points and parameters? | C-STATISTICS | Eqs. 3, 6, 7 |
| P-8 | Is σxx in the regime where an intrinsic reading of ρA ∝ ρxx^γ applies? (benchmark C-006, C-008) | ad hoc, AHE | p.2 |
| P-9 | Can the ρxx² term be separated from side jump, and is residual resistivity used for the skew term? (C-006, C-007) | ad hoc, AHE | Eq. 3 |
| P-10 | Do the fitted parameters reproduce the plotted data over the whole plotted range? (C-007) | ad hoc, AHE | Figs. 1f, 2a |
| P-11 | Do the Mott-relation power-law forms carry the right exponents? (C-002, C-003) | ad hoc, ANE | Eqs. 6, 7 |
| P-12 | Does αxy follow from the measured Sxy, Sxx, σ tensor, and does α/σ follow from α and σ? (C-002) | ad hoc, ANE | Figs. 3c, 3d |
| P-13 | Does the anomalous Nernst signal behave as required as T → 0, and is its size above the noise floor? (C-008, C-004) | ad hoc, ANE | Fig. 3 |
| P-14 | Is the Nernst geometry and sensitivity documented and consistent with earlier data on the material? (C-001) | ad hoc, ANE | Fig. 3 |
| P-15 | Is a nodal line shown by calculation or spectroscopy for this compound? (unverified judgement: standard practice) | ad hoc, topology | title, p.1 |

## Part B: Reference triage
Records were looked up in Crossref and checked with verify_citations.py (DOI identifiers). All 40 entries were found and match, with ref. [3] confirmed at doi:10.1103/physrevb.102.085147 (a first title search returned a different paper). The script reported no retraction or correction notices.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [19] Gangwar et al., JPCM (2024) | source of σxx, Sxx, sample, earlier Nernst data | pp.1–4 | matches | none found | high |
| [29] Chanda et al., PRB 107, L220403 | basis of Eqs. 5–7, comparison value | p.4 | matches | none found | high |
| [5] Chanda et al., PRB 106, 134416 | basis of Eqs. 5–7, comparison value | pp.1, 4 | matches | none found | high |
| [33] Xu et al., PRB 101, 180404 | basis of α/σ argument and benchmark | pp.4–5 | matches | none found | high |
| [37] Asaba et al., Sci. Adv. 7, eabf1467 | benchmark for α/σ range | p.4 | matches | none found | high |
| [32] Miyasato et al., PRL 99, 086602 | SrRuO3 data; scaling regimes | p.5 | matches | none found | medium |
| [1] Nagaosa et al., RMP 82, 1539 | AHE mechanisms | pp.1–2 | matches | none found | medium |
| [17] Ramos et al., PRB 90, 054422 | basis of Eqs. 6, γ criteria | pp.1, 4 | matches | none found | medium |
| [20] Dias et al., J. Phys. D 48, 295001 | magnetic moments | p.1 | matches | none found | medium |
| [15] Gangwar et al., PRB 111, 195106 | Mn3ZnC values | p.1 | matches | none found | medium |
| [27] Kan & Shimakawa, APL 115 | SrRuO3 Nernst value | p.4 | matches | none found | medium |
| [13], [22] | scaling method (supporting) | p.2 | matches | none found | medium |

Background, low priority, records matching: [2], [3], [4], [6], [7], [8], [9], [10], [11], [12], [14], [16], [18], [21], [23], [24], [25], [26], [28], [30], [31], [34], [35], [36], [38], [39], [40].

Incomplete citations: none; the Fe0.7Ga0.3 point in Fig. 3(e) has no reference in the caption or text. The title of [32] contains a typesetting artefact ("¡? format?¿").

Relevant work not cited: Tian, Ye and Jin, PRL 103, 087206 (2009), on separating intrinsic, skew and side-jump terms using residual resistivity (C-007).
