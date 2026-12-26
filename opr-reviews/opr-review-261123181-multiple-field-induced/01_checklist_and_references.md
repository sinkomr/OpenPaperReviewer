# 01 Checklist and reference triage

Phase 1 was run in the main agent (no sub-agent tool was available in this session).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- T-CRYSTAL-GROWTH — `references/checklists/physics/condensed-matter/crystal-growth.md` (flux growth, phase purity)
- T-XRD — `physics/condensed-matter/xrd.md` (Rietveld refinement, lattice parameters)
- T-ANALYTICAL-EM — `physics/condensed-matter/analytical-electron-microscopy.md` (SEM-EDS composition)
- T-MAGNETOMETRY — `physics/condensed-matter/magnetometry.md` (χ(T), M(B), Curie–Weiss)
- T-SPECIFIC-HEAT — `physics/condensed-matter/specific-heat.md` (CP, γ, entropy, first-order peak)
- CL-PHASE-TRANSITIONS — `physics/condensed-matter/phase-transitions.md` (TN assignments, order of transitions, phase diagram)
- CL-EXOTIC-GROUND-STATES — `physics/condensed-matter/exotic-ground-states.md` (modulated/chiral structure, multiple magnetic phases)
- T-TRANSPORT — `physics/condensed-matter/transport.md` (ρ(T), RRR, MR)
- T-QUANTUM-OSCILLATIONS — `physics/condensed-matter/quantum-oscillations.md` (35 T MR, oscillation frequencies)
- T-MODEL-FITTING — `physics/methods/model-fitting.md` (Curie–Weiss, phonon background, γ fits)
- T-REPRODUCIBILITY-ACROSS-SAMPLES — `physics/methods/reproducibility-across-samples.md` (one crystal per measurement, comparison with other laboratories)

Considered and not selected: CL-TOPOLOGICAL-SEMIMETALS (the paper makes no claim of Weyl or Dirac states in these compounds from its own data; the family label is handled as a significance claim); T-CRYOGENICS-THERMOMETRY (0.35 K MR data carry no claim that depends on thermometry). Techniques with no card: the magnetocaloric effect derived from magnetization isotherms (ad hoc items below).

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the raw data available, and where? | C-AVAILABILITY 1 | all figures |
| P-2 | Is the analysis (Maxwell-relation integration, phonon subtraction, CW fits) described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | §III.B, §III.C |
| P-3 | Does each quantity have the same value everywhere (TN, ∆SM maximum, entropy fractions, moments)? | C-CONSISTENCY 1 | abstract, §III, Conclusion |
| P-4 | Can derived numbers (R ln16, R ln17, percentages, γ) be recomputed from what is given? | C-CONSISTENCY 2 | §III.C |
| P-5 | Does each figure show what the text says (field directions, θP signs, hysteresis, QO)? | C-CONSISTENCY 3 | Figs. 3–10 |
| P-6 | For each headline interpretation (first order, FM exchange along a, modulated structure, CEF), are ordinary alternatives tested? | C-CONTROLS 3 | §III.B, §III.C |
| P-7 | Do conclusions in abstract/Conclusion match body results without overstatement? | C-EVIDENCE 3 | abstract, §IV |
| P-8 | Is more than one independent measurement behind each headline (TN from χ, CP, ρ)? | C-EVIDENCE 2 | H2, H3 |
| P-9 | Does any value lie beyond an established limit (e.g. γ vs measured CP/T, entropy vs R ln(2J+1))? | C-EVIDENCE 4 | Fig. 7, Fig. 8 |
| P-10 | Do the features survive reasonable processing choices (phonon background model, CW fit range)? | C-PROCESSING 3 | Fig. 8, Figs. 3, 5 insets |
| P-11 | How many crystals and batches were measured; which crystal for which data? | C-STATISTICS 1, T-CRYSTAL-GROWTH 8, T-REPRODUCIBILITY 1–2 | all |
| P-12 | Do reported quantities carry uncertainties and their origin? | C-UNCERTAINTY 1–2 | TN, θP, µeff, γ, ∆SM, EDS |
| P-13 | Growth route complete (nominal ratio, flux removal, residual Al)? | T-CRYSTAL-GROWTH 1, 4 | §II |
| P-14 | Is the composition measured by a method with stated accuracy, and is homogeneity shown? | T-CRYSTAL-GROWTH 5–6, T-ANALYTICAL-EM 3 | §III.A |
| P-15 | Are the measured specimens single grains and oriented (Laue)? | T-CRYSTAL-GROWTH 7 | §II |
| P-16 | Are all peaks assigned, impurity limits stated, and the refined model (positions, occupancies, site disorder) shown? | T-XRD 1, 2, 6 | Fig. 2 |
| P-17 | Were lattice parameters calibrated against a standard? | T-XRD 4 | §III.A |
| P-18 | Sample mass, shape, mounting and demagnetisation stated for M and χ? | T-MAGNETOMETRY 1, 5, 6 | §II, Figs. 3–6 |
| P-19 | For θP and µeff, are fit range, field and protocol stated? Are anisotropic θP interpreted with CEF contributions in mind? | T-MAGNETOMETRY 7, T-MODEL-FITTING 1 | Figs. 3, 5 insets |
| P-20 | Heat capacity: instrument, sample mass, addenda stated? | T-SPECIFIC-HEAT 1–3 | §III.C |
| P-21 | Near the sharp first-order peak, how were data taken (relaxation analysis, heating/cooling)? | T-SPECIFIC-HEAT 4 | Fig. 7(b) |
| P-22 | How was the lattice contribution determined (nonmagnetic analogue vs model), over what range, and how sensitive is the entropy to it? | T-SPECIFIC-HEAT 7, 8 | Fig. 8 |
| P-23 | Is γ extracted from a range where only electronic and phonon terms contribute? | T-SPECIFIC-HEAT 7, T-MODEL-FITTING 1 | Fig. 7 insets |
| P-24 | What fixes the order of each transition (hysteresis, latent heat, coexistence), and is hysteresis shown? | CL-PHASE-TRANSITIONS 4 | H3, Fig. 11 |
| P-25 | Are transitions seen in a bulk thermodynamic quantity (CP) with matching TN? | CL-PHASE-TRANSITIONS 3 | Figs. 1, 3, 5, 7 |
| P-26 | Is the order parameter or symmetry change of each phase identified, or are phases labelled from anomalies only? | CL-PHASE-TRANSITIONS 1, CL-EXOTIC 1 | Fig. 11, "modulated/chiral" |
| P-27 | Is site disorder quantified, given a literature report of disordered DyAlGe/HoAlGe? | CL-EXOTIC 4 | §III.A |
| P-28 | Transport: contact configuration, current direction, geometry, symmetrisation? | T-TRANSPORT 1, 2, 6 | Fig. 1, Fig. 10 |
| P-29 | QO: oscillatory component vs 1/B, background, window, FFT shown? | T-QUANTUM-OSCILLATIONS 1 | §III.D |
| P-30 | High-field conditions (DC/pulsed, temperature) stated? | T-QUANTUM-OSCILLATIONS 8 | Fig. 10 |
| P-31 | Are results compared with values from other laboratories on the same compounds? | T-REPRODUCIBILITY 6 | TN, entropy, M(B) |
| P-32 | For −∆SM from the Maxwell relation across hysteretic first-order transitions, which branch was used, and could spurious spikes arise? (benchmark B1, unverified judgement until Phase 7) | ad hoc | Fig. 9 |
| P-33 | Are the temperature and field steps of the isotherms, and an error estimate for −∆SM, given? (benchmark B2) | ad hoc | Fig. 9 |
| P-34 | Is the reported maximum −∆SM captured inside the measured temperature range, and is the sign convention (positive −∆SM = conventional MCE) applied consistently in the interpretation? | ad hoc (B2) | Fig. 9, §III.C |
| P-35 | Is "significant" MCE supported by a quantitative figure of merit (refrigerant capacity) or comparison with benchmark materials? | ad hoc (B2) | abstract, §III.C |

Ad hoc benchmarks: B1 = Kun Xu et al., "An indirect magnetic approach for determining entropy change in first-order magnetocaloric materials", arXiv:1507.06133 (abstract opened); B2 = V. K. Pecharsky and K. A. Gschneidner Jr, "Magnetocaloric effect from indirect measurements: Magnetization and heat capacity", J. Appl. Phys. 86, 565 (1999), doi:10.1063/1.370767 (abstract opened). A third candidate (Noakes and Shenoy 1982, on crystal-field effects on de Gennes scaling) was dropped: its identifier could not be resolved.

Dropped card items: T-XRD 5, 7, 8 (no size/strain, phase fractions or films); T-SPECIFIC-HEAT 5, 6 (no ac calorimetry or DSC); T-TRANSPORT 3, 4 (no Hall data); T-QUANTUM-OSCILLATIONS 2–7 (no mass, Dingle, Berry-phase or dimensionality claims); CL-PHASE-TRANSITIONS 5, 6 (no exponents, no QCP); CL-EXOTIC 3, 5–8; T-ANALYTICAL-EM 1, 2, 5–8 (bulk SEM-EDS only); T-MAGNETOMETRY 2–4 (moments are large; contamination is not a plausible concern); T-MODEL-FITTING 5, 8; T-REPRODUCIBILITY 5, 7; C-CONTROLS 2; C-STATISTICS 2–4.

## Part B: Reference triage

`scripts/verify_citations.py` was run on the 48 references with a DOI or arXiv identifier: all 48 records match. One notice: ref [17] (Sanchez et al., Nat. Commun. 11, 3356) carries a correction (doi:10.1038/s41467-022-29127-5); no claim of this paper leans on it beyond background.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [25] Laha et al., PRB 112, 125155 (2025), GdAlGe | Source of a number (Gd analogue TN = 30 K for de Gennes comparison); support for "Dirac-like linear band dispersion" | §I; §III.B.1 | matches | none | high |
| [27] Slade et al., JMMM 656, 174537 (2026), RAlGe (R = Y, Gd–Tm, Lu) | Cited for transport consistency; also the main independent prior single-crystal data on DyAlGe and HoAlGe (comparison benchmark) | §I; §III.D | matches | none | high |
| [23] Wang et al., JALCOM 902, 163623 (2022), RAlGe (R = Dy, Ho) | Comparison for lattice parameters; structural type Cmcm | §I; §III.A | matches | none | high |
| [44] Pecharsky and Gschneidner, JMMM 200, 44 (1999) | Basis for interpreting sign of −∆SM as AFM dominance | §III.C | matches | none | medium |
| [26] Kumar et al., PRB 113, 174423 (2026), TbAlGe | Comparison (same structure, a-axis behaviour, phase diagram) | §III.A, §III.B, §III.E | matches | none | medium |
| [32] Bouvier et al., PRB 43, 13137 (1991); [33] Lipika et al., arXiv:2610.06732 | Basis of the phonon-background expression | §III.C | matches | none | medium |
| [31] Majumdar and Sampathkumaran, SSC 117, 645 (2001) | Support for CEF/anisotropic exchange explaining TN enhancement | §III.B | not checked (DOI truncated in PDF link) | — | medium |
| [43] Tishin and Spichkin, book (CRC 2016) | Basis of Maxwell-relation method | §III.C | not checked (no identifier) | — | low |
| [10] Klepp and Parthé, Acta Cryst. B 38, 1105 (1982) | Cited for "recent studies" correcting the structure of light RAlGe to I41md | §I | matches (record is a 1982 paper on RPtSi phases) | none | low (citation-form issue) |
| [5] Chang et al., PRB 97, 041104 (2018) | Basis of "RAlGe Weyl semimetal family" label | §I, abstract | matches | none | medium |

Background, low priority (records checked, all match): [1]–[4], [6]–[9], [11]–[14], [16], [17] (correction notice, see above), [19], [21], [22], [24], [28]–[30], [34]–[42], [45]–[47], [49], [50], [52]–[55]. Not checked (no identifier in the PDF): [15], [18], [20], [48], [51].

### Incomplete or placeholder citations

- Refs [54] and [55] are in the reference list but are not cited in the text.
- Ref [6] title contains a markup artefact ("na¡sub¿3¡/sub¿bi").
- Ref [10] is described as "recent studies" but is a 1982 paper on RPtSi.

### Relevant work not cited for the comparison it would support

- Ref [27] (Slade et al.) is cited, but only for transport. It reports single-crystal TN, Weiss temperatures, M(H) to 7 T, specific heat with a LuAlGe reference and magnetic entropy for both DyAlGe and HoAlGe. A reader would expect the present values (TN, entropy recovery, θP, metamagnetic fields) to be compared with it. Its full text (arXiv:2609.29794) was opened in this run.
