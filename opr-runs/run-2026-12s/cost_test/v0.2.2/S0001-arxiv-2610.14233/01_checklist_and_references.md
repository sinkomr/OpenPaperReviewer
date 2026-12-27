# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: PLD growth with post-deposition anneal; XRD, Raman, XPS, SEM-EDS; Hall-bar transport (ρxx(T), single-carrier Hall analysis); low-field magnetoconductance fitted with the HLN weak-antilocalization (WAL) model; power-law fit of Lφ(T); Kohler and extended-Kohler scaling of the high-temperature MR; a fit of a resistivity minimum to a granular-metal form. Ad hoc items were written for the four that carry the headline: the HLN analysis, the phase and composition identification, the Hall analysis and the extended-Kohler scaling. No ad hoc items were written for growth or for XPS (not headline; XPS is supplementary only).

### Core cards

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | whole paper; data statement missing |
| P-2 | Is the analysis described well enough to repeat (fit procedures, L_e, n_T)? | C-AVAILABILITY 2 | Eqs. (1)–(2), pp. 8–10; Table I |
| P-3 | Does each reported quantity carry an uncertainty with its derivation? | C-UNCERTAINTY 1 | Lφ, 2α, L_so, n, μ, n_T; Figs. 3–4, Table I |
| P-4 | Are uncertainties carried into derived quantities (n3D from thickness, L_e, L_so)? | C-UNCERTAINTY 2 | p. 6, p. 10 |
| P-5 | Is calibration described (thermometry, field, thickness, EDS)? | C-UNCERTAINTY 3 | Sec. II |
| P-6 | Is there a comparison in which the claimed effect should be absent (buffer alone; unannealed film; other substrate)? | C-CONTROLS 1 | WAL claims, Figs. 3–4 |
| P-7 | Were randomisation, blinding or a fixed analysis protocol used or disclosed? | C-CONTROLS 2 | fits, choice of n_T; likely not applicable to blinding, but analysis choices are not stated |
| P-8 | For each headline interpretation, is every ordinary alternative tested by a measurement? | C-CONTROLS 3 | surface vs bulk WAL; Te vs SnTe phase; V_Sn vs other doping |
| P-9 | Is each processing step between raw data and plotted result described (ΔG = 1/R_s(B) − 1/R_s(0), symmetrisation, fit window)? | C-PROCESSING 1 | p. 10; Figs. 3, 5 |
| P-10 | Is unprocessed data shown next to processed data for the key results? | C-PROCESSING 2 | Figs. 3, 5 |
| P-11 | Do the features survive other fit windows or parameter choices? | C-PROCESSING 3 | HLN fits with free β; n_T collapse window |
| P-12 | Is the evidence for exceptional claims stronger than for routine ones? | C-EVIDENCE 1 | title and abstract claims |
| P-13 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | composition (EDS only in supplement), phase, WAL origin |
| P-14 | Does each conclusion in the abstract and conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | title; abstract last sentence; conclusion |
| P-15 | Does any plotted or quoted value lie beyond an established limit or the range of others? | C-EVIDENCE 4 | 2α values; Te:Sn ratio against hole density; Le |
| P-16 | Are samples and values the same everywhere (abstract, text, figures, supplement)? | C-CONSISTENCY 1 | Lφ, L_so, 125 K minimum, ρ values in Figs. 2b–c |
| P-17 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY 2 | RRR, μ = R_H/ρ, B_tr, L_e, Eq. (1) vs fit curves |
| P-18 | Do figures show what the text says (axes, units, labels)? | C-CONSISTENCY 3 | Figs. 1b, 2, 3, 5 |
| P-19 | Are panels shown as separate measurements actually different data? | C-CONSISTENCY 4 | Fig. 3a–c; Fig. 5 rows; Fig. 2c vs 2b |
| P-20 | Is the number of independent samples stated, and what counts as one? | C-STATISTICS 1 | one film per annealing temperature |
| P-21 | Are effects reported as sizes with uncertainties, not only as differences? | C-STATISTICS 2 | Lφ and 2α differences between films |
| P-22 | Are analysis choices (fit range, excluded data, which curves shown) disclosed? | C-STATISTICS 3 | Fig. 3 fit window; n_T collapse window; "approximate collapse" |
| P-23 | Is scatter consistent with the measurement (noise floor, number of points)? | C-STATISTICS 4 | MR noise in Fig. 5 b–d, f–h, j–l; 2α(T) scatter |

No core item was dropped.

### User concerns

None (standard review).

### Ad hoc items

| Item | Question | Technique | Benchmark | Where |
|---|---|---|---|---|
| P-24 | Does Eq. (1) as printed, with the reported α, Lφ and β, reproduce the plotted ΔG(B), and are the field range, B_tr/B_max and parameter uncertainties and correlations (α–β) stated? | HLN analysis | HLN 1980 (not opened); Akiyama 2016 [18], whose fit equation and α = −0.5 per channel were read (C-001) | pp. 8–10, Fig. 3 |
| P-25 | Is the WAL shown to be two-dimensional and to come from surface states (tilted-field scaling, thickness series, gating), or is a 2D bulk contribution not excluded, given n ≈ 3–5.5 × 10²⁰ cm⁻³ in 50 nm films? | HLN analysis | Akiyama 2016 [18] (C-001, thickness and carrier-density optimisation); Assaf 2014 [19] (C-003); Taskin 2014 [17] (C-007, bulk holes 10²⁰–10²¹ cm⁻³) | Sec. III, Figs. 3–4 |
| P-26 | Is parallel conduction and WAL from the Bi2Te3 buffer (or the interface) excluded? | HLN analysis; sample design | He et al. (C-006): a 2D WAL component (α = −0.39, Lφ = 331 nm) in a 50 nm MBE Bi2Te3 film on GaAs/ZnSe after subtraction of a 3D term; it shows that Bi2Te3 can give WAL, not the size for a 10 nm evaporated buffer | Sec. II, Figs. 3–4 |
| P-27 | Is the exponent p of Lφ ∝ T^−p fitted over a range wide enough, and does it discriminate 2D from 3D electron–electron dephasing and electron–phonon dephasing? | dephasing analysis | Lin and Bird 2002 [64] (not opened; unverified judgement) | Fig. 3d, p. 10 |
| P-28 | Can the observed XRD peaks and Raman peaks be assigned to SnTe, Bi2Te3 and elemental Te unambiguously (peak positions listed, laser power stated)? | XRD, Raman | Manjón et al. 2021 (C-005): first-order modes of trigonal Te at 92, 121 and 140 cm⁻¹ | Fig. 1b, 1c |
| P-29 | Is the EDS composition quantitative (accuracy, interaction volume at 15 kV for a 50 nm film on a Bi2Te3 buffer), and is it consistent with the Hall carrier density? | SEM-EDS | None obtained: unverified judgement (no standard source was opened) | p. 5, Fig. S2 (not supplied) |
| P-30 | Is the 3D carrier density and resistivity based on a measured thickness for each annealed film? | Hall and ρxx | None needed: this is a matter of definition (ρ = R_s t, n3D = B/(e R_xy t)) | pp. 3, 6 |
| P-31 | Is the extended-Kohler scaling used as in the cited source, and does the collapse test the model or follow from the freedom in n_T? | Kohler scaling | Xu et al. 2021 [69] (C-004) | pp. 11–14, Fig. 5, Table I |

## Part B: Reference triage

The reviewer reported a record check with `verify_citations.py` on a list of 17 references (identifiers found through Crossref and arXiv search), all of which matched the reference text. The list was not saved in the review folder and Phase 7 did not repeat that check, so the "matches" entries below for [30], [53], [64] and [67] are unverified here; the records of the sources in `citations.json` were re-checked in Phase 7. Reference [5] (Hsieh et al.): Crossref lists a correction, doi:10.1038/ncomms2844, a corrigendum to the original article (opened in Phase 7); it is background and no claim leans on it. Titles of [17] were compared by hand (matches).

### References a claim, number or method leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [10] Hikami–Larkin–Nagaoka 1980 | theoretical basis of the WAL analysis | Eq. (1), pp. 8–10 | matches | none found | high (not accessible: paywalled; the HLN formula was read as quoted in [18] and [65]) |
| [18] Akiyama et al., Nano Res. 9, 490 (2016) | basis for α = 0.5 per channel and valley-coupling interpretation; comparison | pp. 8, 10 | matches | none found | high |
| [19] Assaf et al., APL 105, 102108 (2014) | basis of effective single-carrier model; source of 2α and Lφ benchmarks; carrier-density range | pp. 6, 8–10 | matches | none found | high |
| [65] Akiyama et al., J. Phys. Conf. Ser. 568, 052001 (2014) | comparison for 2α | p. 10 | matches (arXiv:1408.4226 opened) | none found | high |
| [22] Li et al., Crystals 12, 773 (2022) | comparison of n, μ, 2α and p | pp. 6, 10 | matches | none found | high (MDPI host not reachable from this run; access only to the bibliographic record) |
| [69] Xu et al., Phys. Rev. X 11, 041029 (2021) | basis of extended Kohler scaling | pp. 12–13 | matches | none found | high |
| [38] Sugai et al. 1977 and [39] Ahmed et al. 2021, [40], [41] | assignment of Raman modes | p. 5, Fig. 1c | [39] to [41] with DOIs not looked up; [38] has no DOI in the list (a Crossref search for it was rate-limited and not repeated); not checked | not checked | medium |
| [53] Beloborodov et al., RMP 79, 469 (2007), [51], [52] | basis of the granular-metal interpretation of the 125 K minimum | pp. 7–8 | [53] matches; [51], [52] not checked | none found for [53] | medium |
| [62], [63], [64] | dephasing exponents | p. 10 | [64] matches; [62] not found by the rate-limited search; [63] not checked | none found for [64] | medium |
| [67] Nakamichi et al., JPSJ 95, 063703 (2026) | cited for the condition Lφ ≫ L_so | p. 10 | matches | none found | medium: the title (phase-coherence scaling in a Dirac semimetal) suggests a different system; not opened |
| [30], [31], [32] | prior PLD work on SnTe (novelty) | pp. 2–3 | [30] matches; [31], [32] no DOI looked up | none found for [30] | medium |
| [17] Taskin et al. 2014 | background and benchmark for bulk carriers | cited at p. 2 only through [16–20]; not individually leaned on | matches | none found | low (opened as C-007) |
| [47] Wei et al. 2018 | p-type doping by native Sn vacancies | p. 6 | not checked | not checked | low |

### Background references (low priority)

[1]–[9], [11]–[16], [20]–[21], [23]–[29], [33]–[37], [43]–[46], [48]–[50], [54]–[61], [66], [68]: background or source of a standard value. Records that were checked and match: [1], [4], [5], [7], [11], [59] (with the correction notice on [5] named above). Not checked (no identifier given and not looked up): the remainder. None was found not to match or not to exist.

### Incomplete or placeholder citations

- [42], the supplementary material, reads "[URL will be inserted by the publisher]".
- Reference list entries carry no DOIs.
- [11] has "Science (1979)" in the venue, which is the year of the journal's volume series rather than the article year (353, 274, 2016); cosmetic.
- No in-text citation lacks a list entry.

### Relevant work not cited

- Bi2Te3 films can show WAL (He et al., arXiv:1008.0141, C-006: a 2D component with α = −0.39, Lφ = 331 nm in a 50 nm MBE film on GaAs/ZnSe, after subtracting a 3D term). A reader would expect such work cited, because the SnTe films here sit on a 10 nm Bi2Te3 layer; no outside work on the WAL of the buffer layer is cited.
- Studies of the Raman spectrum of elemental Te in telluride films (for example Manjón et al., arXiv:2102.11580, C-005, which reports peaks of trigonal Te at 92, 121 and 140 cm⁻¹ in laser-damaged As2Te3 and attributes anomalous bands of many tellurides to Te precipitates) are not cited; the paper assigns peaks at 91, 119 and 139 cm⁻¹ to SnTe.
- The claim in the introduction that only three PLD reports on SnTe exist could not be checked against a systematic search; see claim G-04.
