# Phase 1: Checklist and reference triage

## Part A: Checklist

**Cards selected.** All seven core cards (core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md). No technique or claim cards: "no technique cards installed (ablation)". Techniques used in the paper, all counted as techniques with no card: low-temperature scanning tunneling microscopy and spectroscopy with a superconducting (Pb) tip (Josephson scanning tunneling spectroscopy, JSTM); phase-diffusive Josephson tunneling analysis (Ivanchenko–Zil'berman); tight-binding plus Wannier-function calculation of the Josephson critical current. Concerns from intake: none (standard review).

**Dropped card items.**
- controls §2 (randomisation, blinding): not applicable to a physical scanning-probe measurement on a crystal.
- evidence §1 (strength of evidence for tier-3 claims): the registry holds no tier-3 claim (the d-wave interpretation is tier 2 because d-wave pairing in Bi2212 is established).

### Core card items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1–4 available, and does the paper say where? | availability §1 (core/availability.md) | whole paper; no availability statement |
| P-2 | Is analysis detail (map acquisition, calculation) enough to repeat? | availability §2 | Methods paragraph p. 2; calculation p. 4 |
| P-3 | Does each reported quantity (g0, gaps, Fig. 1d slope, peak heights) carry an uncertainty and a stated way of obtaining it? | uncertainty §1 (core/uncertainty.md) | Figs. 1d, 2c,d, 3 |
| P-4 | Are uncertainties carried into derived quantities (the quadratic scaling, O/Cu contrast)? | uncertainty §2 | Fig. 1d; Fig. 2 |
| P-5 | Is calibration described (bias, current, length scale, lock-in, tip gap)? | uncertainty §3 | Methods p. 2; Fig. 2c length scale |
| P-6 | Is there a control in which the zero-bias peak should be absent and is shown absent (other temperature, field, normal tip, non-superconducting region)? | controls §1 (core/controls.md) | Fig. 1 |
| P-7 | Is each ordinary alternative to the Josephson and d-wave interpretations tested by measurement, not only argued? | controls §3 | Figs. 1–4; pp. 2–5 |
| P-8 | Is every step from raw data to Figs. 1–3 described (feedback state, background, smoothing, registry)? | processing §1 (core/processing.md) | Figs. 1c, 2b, 3 |
| P-9 | Are unprocessed data shown or available for the headline results? | processing §2 | Figs. 2b, 3 |
| P-10 | Does the intra-unit-cell pattern survive reasonable changes in processing (e.g. baseline definition, setpoint)? | processing §3 | Figs. 2, 3 |
| P-11 | Does more than one independent kind of measurement support each headline claim? | evidence §2 (core/evidence.md) | whole paper |
| P-12 | Does each conclusion in the abstract and summary correspond to a result, stated no more strongly than it? | evidence §3 | Abstract; p. 5 summary |
| P-13 | Does any value lie beyond an established limit (e.g. Ic·R_N, g0 against the normal conductance)? | evidence §4 | Fig. 1c,d; Fig. 2 |
| P-14 | Does each quantity keep one value and units everywhere (g0 units, gaps, setpoints)? | consistency §1 (core/consistency.md) | Figs. 1–3 and text |
| P-15 | Can derived numbers be recomputed from the values given (R_J from setpoints, scaling, lattice constant)? | consistency §2 | Fig. 1 caption; Fig. 2 |
| P-16 | Does each figure show what the text says, with labelled axes, units and scale bars? | consistency §3 | all figures |
| P-17 | Are panels presented as separate measurements really different data (Fig. 2c against Fig. 3d; Fig. 2c B against Fig. 3g)? | consistency §4 | Figs. 2, 3 |
| P-18 | Is the number of independent units (crystals, tips, regions, maps) stated? | statistics §1 (core/statistics.md) | Methods; Figs. 2, 3 |
| P-19 | Are conclusions based on effect sizes with uncertainties (slope, contrast), not only on visual impression? | statistics §2 | Figs. 1d, 2 |
| P-20 | Are choices disclosed (how "selected" O sites and shown maps were chosen)? | statistics §3 | Fig. 3a,b; Fig. 2 |
| P-21 | Is the scatter in Fig. 1d and the profiles what the measurement should give? | statistics §4 | Figs. 1d, 2c,d |

### Ad hoc items (techniques with no card)

Benchmarks are sources opened in this run (their records are in `citations.json`).

| Item | Question | Source | Where | Benchmark |
|---|---|---|---|---|
| P-22 | Is the Josephson origin of the zero-bias peak established by controls beyond one scaling plot: temperature or field dependence, the I–V peak at finite voltage, other positions? | ad hoc (JSTM) | Fig. 1 | C-002 (Naaman et al.: peak at finite voltage in I–V, T and rf dependence) |
| P-23 | Is the Josephson contribution separated from the quasiparticle background, and is g0 defined that way? | ad hoc (JSTM) | p. 2 definition of g0; Fig. 2d | C-005 (SI: Josephson signal obtained by subtracting the conductance at ±140 µV from the zero-bias value) |
| P-24 | For a map in which g0 ∝ 1/R_J², is the junction conductance held fixed pixel by pixel, or are the data normalised, so that site-dependent normal conductance is not read as a Josephson modulation? | ad hoc (JSTM) | Fig. 2b | C-002 (E_J and Ic scale as 1/R_N) |
| P-25 | Is the registry of the CuO2 lattice against the BiO-surface topograph explained and its uncertainty given? | ad hoc (JSTM) | Fig. 2a,b | C-005 (SI: Bi atoms lie directly above Cu), C-004 |
| P-26 | Is the phase-diffusive condition (E_J ≪ kB T) evaluated for the junctions used? | ad hoc (JSTM) | p. 3 | C-002 (E_J formula, E_J ≈ kB × 1 K at 50 kΩ for Pb–Pb) |
| P-27 | Are the calculation inputs listed (tight-binding parameters, doping, Wannier function for each layer, tip model, gap), so it can be repeated? | ad hoc (calculation) | p. 4 | C-001 (lists doping, pairing strength, gaps, tip height), C-004 |
| P-28 | Are measured g0 (∝ Ic²) and calculated Ic compared on equal terms and quantitatively? | ad hoc (calculation) | Figs. 2, 4 | C-001 ("current JSTM technology can only measure |Ic(r)|") |
| P-29 | Is the statement that the pattern requires a sign-changing order parameter tested against a calculation or a control sample without sign change? | ad hoc (calculation) | pp. 4–5 | C-001 (analytic argument), C-005 (uniform signal in s-wave controls) |

## Part B: Reference triage

Record checks were made with `scripts/verify_citations.py` on a list of the 44 references that carry a DOI or arXiv identifier (DOIs located by Crossref search; output in the work folder), then by hand against volume and page in the Crossref record. All 44 `matches` (first author, year, title; volume and page agree with the paper's list). Not checked: [7] (book, no identifier), [43] (1969 Soviet journal, no DOI). The paper's list gives no titles, so the titles given to the script came from Crossref and title agreement is not an independent check; first author, year, journal, volume and page were compared with the paper's list. Notices: the script reported no correction, expression of concern or retraction on any of the 44 records. The published version of [38] is cited; this review read the arXiv v1 of the same work (C-001), which may differ from the published text.

| Ref | Role | Where cited | Record check | Priority |
|---|---|---|---|---|
| [38] Choubey and Hirschfeld, PRB 110, 184519 (2024) | theoretical basis of Eq. (1); the opposite-sign interference argument; the prediction of O-site maxima | p. 3 (intro), p. 3–4 (interference), p. 4 (Eq. 1) | matches | high |
| [31] Naaman, Teizer, Dynes, PRL 87, 097004 (2001) | basis of the phase-diffusive reading | p. 3 | matches | high |
| [43] Ivanchenko and Zil'berman (1969) | basis of g0 ∝ Ic² | p. 3 | not checked | high (cannot be opened) |
| [44] Drozdov et al., Nat. Commun. 9, 5210 (2018) | source of the tight-binding parameters (key input) | p. 4 | matches | high |
| [45] Choubey et al., PRB 96, 174523 (2017) | source of the Wannier functions (key input) | p. 4 | matches | high |
| [42] Liu et al., Chin. Phys. B 28, 077403 (2019) | sole support for the Pb-substitution statement about the sample | p. 2 | matches | high |
| [46] Wei et al., arXiv:2610.38421 (2026) | concurrent study; main outside comparison for the central observation | p. 5 note added | matches | medium; read (main outside check on the headline) |
| [32] Li et al., arXiv:2610.34382 (2026) | precedent for the method | p. 1 | matches | medium |
| [33], [34], [35] Kimura; Hamidian; Joo | prior JSTM on cuprates | p. 2 | matches | medium |
| [30] Šmakov et al.; [36], [37] Graham and Morr | JSTM theory | p. 2 | matches | medium |
| [14], [15]; [16]–[19]; [20]; [21]–[23]; [24]–[28] | one of several supports for the "d-wave is established" and twisted-junction statements | p. 1 | matches | medium (abstract read where available) |
| [39], [40], [41] | one of several supports for Pb-substitution statement | p. 2 | matches | low |
| [1]–[13], [29] | background | p. 1–2 | matches ([7] not checked) | low |

Reference [10] was inspected because Crossref returned a PRB 36 paper with the same authors and a similar title: the Z. Phys. B 68, 425 (1987) record cited by the paper exists and matches.

Incomplete or placeholder citations: none. Every in-text number has an entry. Ref. [44] is cited only for "parameters reported for Bi2212" and its record gives no indication that tight-binding parameters are its subject (abstract read only), see Phase 4.

Relevant work the paper does not cite that a reader would expect: none that this review can name from sources it opened and that changes an assessment. The published record of [38] and the concurrent study [46] are cited.
