# Phase 1: Checklist and reference triage

This phase was run by the main agent; no sub-agent tool was available in this run (see `07_verification.md`).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

| Id | Path | Why it applies |
|---|---|---|
| CL-PHASE-TRANSITIONS | `references/checklists/physics/condensed-matter/phase-transitions.md` | Claims of a quantum critical point, critical exponents, scaling collapse, a phase boundary |
| CL-SUPERCONDUCTIVITY | `references/checklists/physics/condensed-matter/superconductivity.md` | Resistive transitions, critical fields, "superconducting side" of an SIT |
| T-TRANSPORT | `references/checklists/physics/condensed-matter/transport.md` | Sheet resistance, magnetoresistance isotherms, Hall measurements mentioned |
| T-THIN-FILM-GROWTH | `references/checklists/physics/condensed-matter/thin-film-growth.md` | Sputtered films; thickness and composition claims |
| T-ELECTRON-MICROSCOPY | `references/checklists/physics/condensed-matter/electron-microscopy.md` | SEM morphology and grain-size claims (Fig. 1(b) inset, Fig. S1) |
| T-XRD | `references/checklists/physics/condensed-matter/xrd.md` | Scherrer grain size stated in Methods |
| T-ANALYTICAL-EM | `references/checklists/physics/condensed-matter/analytical-electron-microscopy.md` | EDX composition claim ("Same composition…") |
| T-CRYOGENICS-THERMOMETRY | `references/checklists/physics/methods/cryogenics-thermometry.md` | Data to 0.3 K; low-temperature downturn of the boundary rests on the lowest temperatures |
| T-MODEL-FITTING | `references/checklists/physics/methods/model-fitting.md` | Activated-scaling fits for Bc*, fixed νψ |
| T-SAMPLE-ENVIRONMENT | `references/checklists/physics/methods/sample-environment.md` | Field at the sample, mT-scale critical field, field orientation |
| T-REPRODUCIBILITY-ACROSS-SAMPLES | `references/checklists/physics/methods/reproducibility-across-samples.md` | One film per thickness; thickness series |

Techniques with no card: two-coil mutual-inductance superfluid stiffness (data not in this paper; taken from Ref. [32]); finite-size / activated scaling analysis of SIT data (partly covered by CL-PHASE-TRANSITIONS item 5–6; ad hoc items added below); profilometry thickness (covered by T-THIN-FILM-GROWTH item 2).

### Items

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is the scaling analysis described in enough detail (temperature groups, crossing selection, T0) to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | Eqs. 1–3, Figs. 3–4, missing Figs. S2–S3 |
| P-3 | Does each quantity (Bc*, normal-state Rsq of a given film, thickness ranges) have one value throughout? | C-CONSISTENCY 1 | Text p. 9 vs Fig. 3(b,c); Fig. 1 vs Figs. 2, 4 |
| P-4 | Does each figure show what the text says (Fig. 4 panel (h), crossing points, "downward turn")? | C-CONSISTENCY 3 | Figs. 3, 4 |
| P-5 | Are panels presented as the same sample (13 nm in Fig. 2(a) vs 2(c)) actually the same data set or sample? | C-CONSISTENCY 4 | Fig. 2 |
| P-6 | Is there a control in which the anomaly should be absent (e.g. thicker film, other field orientation) and is it shown absent? | C-CONTROLS 1 | 13 nm B∥ (Fig. 2(a,b)); >13 nm films |
| P-7 | Is every ordinary alternative to the anomalous QGS interpretation (field-dependent re-entrant upturn, heating, remanent field, inhomogeneity, classical Hc2 crossings) tested by measurement? | C-CONTROLS 3 | Figs. 3(a), 4(c,g) |
| P-8 | Does each conclusion in abstract and summary correspond to a specific result, no stronger than it? | C-EVIDENCE 3 | Abstract; Summary p. 13 |
| P-9 | Does more than one independent kind of measurement support each headline claim (e.g. Js, SOI)? | C-EVIDENCE 2 | Superfluid stiffness, SOI claims |
| P-10 | Do the features the claim rests on survive reasonable processing changes (choice of isotherm pairs, temperature groups)? | C-PROCESSING 3 | Fig. 3, 4 crossing points and zν |
| P-11 | Is unprocessed data (raw scaling collapses) shown for the headline results? | C-PROCESSING 2 | Missing Figs. S2–S3 |
| P-12 | How many samples per thickness were measured and how many showed the effect? | C-STATISTICS 1, T-REPRODUCIBILITY 1–2 | All films |
| P-13 | Do Bc*, zν and crossing fields carry uncertainties, and how were they obtained? | C-UNCERTAINTY 1–2, T-MODEL-FITTING 7 | Figs. 3–4 |
| P-14 | Is the field calibration and orientation of the sample stated? | C-UNCERTAINTY 3, T-SAMPLE-ENVIRONMENT 1 | Methods; "parallel/perpendicular to the transport current" |
| P-15 | Is the transition followed toward zero temperature over a wide enough range, with the critical point fixed independently, and are rare-region/disorder effects distinguished? | CL-PHASE-TRANSITIONS 5–6 | Figs. 3–4 |
| P-16 | Is the width of the crossing region intrinsic or from a spread of local Tc/Hc2 (inhomogeneity)? | CL-PHASE-TRANSITIONS 7 | MCP interpretation |
| P-17 | Does the resistance reach zero (within a stated resolution) on the "superconducting side"? | CL-SUPERCONDUCTIVITY 1 | 11 nm (Fig. 4(e)), 12 nm (Fig. 4(a)) |
| P-18 | Is the criterion for each critical field stated, and do different probes agree? | CL-SUPERCONDUCTIVITY 4–5 | Crossing-field definition |
| P-19 | Are current and voltage contacts, geometry and the conversion to Rsq stated? | T-TRANSPORT 1–2 | Methods |
| P-20 | What excitation current was used, and is the result independent of it (heating)? | T-TRANSPORT 6, T-CRYOGENICS 3 | Low-temperature points |
| P-21 | Were Hall data separated from offsets and shown? | T-TRANSPORT 3–4 | Methods mentions Hall bars; no data |
| P-22 | Are growth conditions repeatable and was thickness calibrated for 9–15 nm films? | T-THIN-FILM-GROWTH 1–2 | Methods |
| P-23 | Was composition measured on the film with a method suited to a thin layer on Si? | T-THIN-FILM-GROWTH 4, T-ANALYTICAL-EM 1, 3, 4 | "Same composition…" (EDX) |
| P-24 | For SEM grain-size claims, how many grains/regions were measured, with what imaging conditions? | T-ELECTRON-MICROSCOPY 5–6 | Fig. 1(b) inset; Fig. S1; "30–50 nm" |
| P-25 | Was instrumental broadening removed and size/strain separated for Scherrer sizes, and are the values shown? | T-XRD 5, 8 | Methods |
| P-26 | Is the thermometer calibrated and is the sample at the thermometer temperature below 1 K, including in field? | T-CRYOGENICS 1, 2, 6 | 0.3–1 K data |
| P-27 | Is the model justified, are fixed parameters (νψ = 0.6) varied, residuals shown, and parameters determined by the data? | T-MODEL-FITTING 1, 2, 4, 6 | Eq. 3 fits |
| P-28 | Was the remanent field measured or corrected for low-field data? | T-SAMPLE-ENVIRONMENT 1 | 11 nm film, Bc* = 1.8 mT |
| P-29 | Are field-sweep direction, rate and hysteresis stated? | T-SAMPLE-ENVIRONMENT 2–3 | Rsq(B) isotherms |
| P-30 | Is the spread between thicknesses related to measured sample properties (Rsq, grain size, composition)? | T-REPRODUCIBILITY 3 | "Tuning with thickness" |
| P-31 | How long after growth and in what storage were films measured; do properties age? | T-REPRODUCIBILITY 5 | Rsq differences between figures |
| P-32 | Do crossing points at the highest temperatures reflect the classical (mean-field) Bc2(T) line rather than quantum criticality, i.e. is the temperature range low enough relative to Tc? | ad hoc; benchmark: Xing et al., Science 350, 542 (2015), Ref. [17]; Wang et al., Rep. Prog. Phys. 87, 014502 (2024), Ref. [27] | Fig. 3(a), 4(c,g) |
| P-33 | Is 2D scaling justified (thickness vs ξ, or vs dephasing length), given 2D IRQCP exponents are used? | ad hoc; benchmark: Ref. [27]; Kovács & Iglói, PRB 82, 054437 (2010), Ref. [46] | Abstract, Eq. 3 |
| P-34 | Is a downturn of Bc(T) at low T shown by more than a couple of points and checked against measurement artefacts, as in the earlier anomalous-QGS reports? | ad hoc; benchmark: Liu et al., Nat. Commun. 10, 3633 (2019), Ref. [28] | Fig. 3(a), 4(c,g) |
| P-35 | Is an anomalous-QGS attribution (fluctuations vs SOI) supported by an independent measure of SOI and of fluctuations? | ad hoc; benchmark: Ref. [28]; Wang et al., Sci. Adv. 10, eadp1402 (2024), Ref. [29] | Discussion, Summary |

Ad hoc benchmarks are references of the paper itself; they are checked in Phase 4 and Phase 7.

Card items dropped as not applicable: C-CONTROLS 2 (blinding is not practised in this field; noted only); C-EVIDENCE 1 and 4 (no tier-3 claims; no value beyond an established limit); C-STATISTICS 2–4 (no significance tests; scatter not assessable without error bars, folded into P-13); CL-PHASE-TRANSITIONS 1–4 (order parameter, bulk thermodynamics, order of transition: no thermodynamic claim beyond transport; noted as limits); CL-SUPERCONDUCTIVITY 2, 3, 6 (no magnetisation or heat capacity; superconductivity of Nb–Sn is not in question); T-TRANSPORT 5; T-THIN-FILM-GROWTH 3, 5–8; T-ELECTRON-MICROSCOPY 1–4; T-XRD 1–4, 6–7; T-ANALYTICAL-EM 2, 5–8; T-CRYOGENICS 4, 5, 7; T-MODEL-FITTING 3, 5, 8; T-SAMPLE-ENVIRONMENT 4–5; T-REPRODUCIBILITY 4, 6, 7.

## Part B: Reference triage

Record checks were done in one batch with `scripts/verify_citations.py` on the 47 references that have a DOI (identifiers located through Crossref). All 47 records match the reference text on first author and year; the script reports no correction or retraction on any of them. References [2] (Sachdev, book) and [37] (Tinkham, book) have no identifier and are marked not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [28] Liu et al., Nat. Commun. 10, 3633 (2019), anomalous QGS in Pb films | Comparison/benchmark; one of the two prior anomalous-QGS reports; SOI attribution | Intro p. 2; Discussion p. 11 | matches (doi:10.1038/s41467-019-11607-w) | none | high |
| [29] Wang et al., Sci. Adv. 10 (2024), LAO/KTO(110) | Comparison/benchmark; second prior anomalous report | Intro p. 2; Discussion p. 11 | matches (doi:10.1126/sciadv.adp1402); article number printed as "1402", record has eadp1402 | none | high |
| [32] Poojary et al., J. Alloys Compd. 1058, 186937 (2026) | Source of numbers: Js, coherence length, composition, granularity, disorder-driven insulating crossover | Intro p. 3; Results p. 5; Discussion p. 12; Methods | matches (doi:10.1016/j.jallcom.2026.186937) | none | high |
| [45] Del Maestro et al., PRL 101, 035701 (2008) | Source of exponents ν = 1.2, ψ = 0.5 ("2D IRQCP") | Results p. 9 | matches | none | high |
| [46] Kovács & Iglói, PRB 82, 054437 (2010) | Source of exponents ν = 1.2, ψ = 0.5 | Results p. 9 | matches | none | high |
| [17] Xing et al., Science 350, 542 (2015) | Method benchmark for QGS analysis; example of conventional QGS | Intro p. 2 | matches | none | medium |
| [27] Wang et al., Rep. Prog. Phys. 87, 014502 (2024) | Review; background for QGS hallmarks; used for "Bc diverging as T → 0" | Intro p. 2 | matches | none | medium |
| [44] Goldman, IJMPB 24, 4081 (2010) | Basis of method: scaling form Eq. 1 | Results p. 8 | matches | none | medium |
| [39] Raychaudhuri & Dutta, JPCM 34, 083001 (2022) | Theoretical basis: phase fluctuations when Js ~ gap | Results p. 5; Discussion p. 12 | matches | none | medium |
| [47], [48] granular Al | One of several supports for fluctuation enhancement in granular films | Discussion p. 12 | matches | none | low |
| [41], [42], [43] re-entrance in granular films | One of several supports for re-entrance | Results p. 6 | matches | none | low |

Background, low priority (record checked; all match, no notices): [1], [3]–[16], [18]–[26], [30], [31], [33]–[36], [38], [40], [49]. Not checked (books, no identifier): [2], [37].

### Incomplete or placeholder citations

- [42]: venue printed as "Sci. Technol." (the record is Superconductor Science and Technology).
- [29]: article number printed as "1402"; record has eadp1402.
- The theory of "Larkin et al." (Discussion p. 11) is named in the text but has no reference number or entry.
- "Competing interests: Submission of a competing interests statement is required for all content of the journal." is a template placeholder, not a statement.
- Figures S1–S3 and "supplementary information" are cited but not supplied.

### Relevant work not cited

No specific omission is asserted. A bibliographic search (OpenAlex, "anomalous quantum Griffiths") in this run returned only Refs. [28], [29] and this paper under that name; whether other non-monotonic QGS boundaries exist is checked in Phase 4 through the review [27] and the two anomalous-QGS papers.
