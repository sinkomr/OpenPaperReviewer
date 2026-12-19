# Phase 1: Checklist and reference triage

Phase 1 was done by the main agent (short paper; no card-selector sub-agent).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/topological-insulators.md` (CL-TOPOLOGICAL-INSULATORS): QSH edge transport is the subject.
- `references/checklists/physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): nonlocal resistances and edge-channel transport.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): resistance, resistivity, Corbino geometry factor, excitation.
- `references/checklists/physics/condensed-matter/field-effect-devices.md` (T-FIELD-EFFECT-DEVICES): gated devices, hysteresis, gate leakage.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): multiprobe fit, VRH fits, Arrhenius fits.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one device per dielectric; cross-wafer comparison.

Techniques with no card: gate training (charge-trap conditioning) of heterostructure gates; variable-range-hopping analysis (covered in part by T-MODEL-FITTING); k·p band-structure calculation of the inverted gap (not central; no ad hoc items written).

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 1–5, S1 and Table S1 available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the multiprobe fit (model, configurations, weights) described well enough to reimplement? | C-AVAILABILITY 2, C-PROCESSING 1 | S3 |
| P-3 | Does each quantity have the same value in abstract, text, figures, captions and SI (λ values, Gedges, ρb ratios)? | C-CONSISTENCY 1 | Figs. 1, 2, S1; abstract; p.5 |
| P-4 | Can derived numbers (100 %, 77 %, 300 %, ξ, g(0), R hop) be recomputed from the values given? | C-CONSISTENCY 2 | p.5, p.8, S5 |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 2–5 |
| P-6 | Is there a comparison in which the training effect should be absent, and is it absent there (e.g., untrained up-sweep vs down-sweep)? | C-CONTROLS 1 | Figs. 3, 4 |
| P-7 | For each headline interpretation (dielectric screening, trapped-charge rearrangement, puddle hopping), is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | p.5–6, p.9–10 |
| P-8 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | H1–H5 |
| P-9 | Does each conclusion in abstract and conclusions correspond to a body result, stated no more strongly? | C-EVIDENCE 3 | abstract, p.10–11 |
| P-10 | Is the unprocessed data (all local/nonlocal resistances, down-sweeps) shown alongside the fitted λ? | C-PROCESSING 2 | Fig. 2 |
| P-11 | Do λ, TM and Egap survive reasonable changes in processing (fit window, weighting, configuration subset)? | C-PROCESSING 3, T-MODEL-FITTING 6 | Figs. 2, 4c, 5 |
| P-12 | How many devices per condition, and is the unit of replication stated? | C-STATISTICS 1, T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | Hall bars, Corbino |
| P-13 | Are effect sizes given with uncertainties (λ differences, ρb ratios)? | C-STATISTICS 2, C-UNCERTAINTY 1 | p.5, p.8 |
| P-14 | Are choices of representative data disclosed (which Vg,min shown, which cooldown)? | C-STATISTICS 3 | Figs. 3–5 |
| P-15 | Do uncertainties carry through to derived quantities (λ from Ge; ξ from TM with assumed g, κ)? | C-UNCERTAINTY 2 | S3, S5 |
| P-16 | What fraction of conduction near the CNP is shown to come from the edges, and in which training states? | CL-TOPOLOGICAL-INSULATORS 4 | Fig. S1, Fig. 2 |
| P-17 | Do edge resistances in several contact geometries take the values the helical-edge model predicts? | CL-TOPOLOGICAL-INSULATORS 7 | S3, Fig. 1 |
| P-18 | Are nonlocal signals compared with classical spreading from the bulk, and are leakage and common-mode contributions excluded? | T-QUANTUM-TRANSPORT 5 | S3 |
| P-19 | Are contact configurations stated and contacts shown ohmic; is contact resistance in the two-terminal-type Corbino measurement accounted for? | T-TRANSPORT 1 | Corbino, p.6 |
| P-20 | Is the Corbino geometry factor correct and its assumptions met? | T-TRANSPORT 2 | p.6 |
| P-21 | Is the result shown independent of excitation current and frequency, with heating excluded at 2 K? | T-TRANSPORT 6 | S2, Fig. 5 |
| P-22 | Are forward and backward sweeps shown, with sweep rate and hold time stated? | T-FIELD-EFFECT-DEVICES 3 | Figs. 1–3, S2 |
| P-23 | Is gate leakage reported, and is it small compared with the measured currents, especially in the Corbino near the resistance maximum? | T-FIELD-EFFECT-DEVICES 4 | Corbino |
| P-24 | Is the functional form of each fit (multiprobe, VRH, Arrhenius) stated in full and justified? | T-MODEL-FITTING 1 | S3, S5, Fig. 4c |
| P-25 | Are fitted parameters (σb, Ge; ρ0, TM) correlated, and is each claim's parameter determined on its own? | T-MODEL-FITTING 2 | S3, Fig. 5 |
| P-26 | Are residuals shown; how is Mott preferred over ES? | T-MODEL-FITTING 4, 5 | Fig. 5, S5 |
| P-27 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | S3, Fig. 4c |
| P-28 | Are the compared devices independently prepared, and are differences other than the intended one (thickness, process, wafer) controlled? | T-REPRODUCIBILITY-ACROSS-SAMPLES 2, 3 | Hall bars A; Table S1 |
| P-29 | Is the sample history (thermal cycling, prior training at lower T) stated and its effect assessed? | T-REPRODUCIBILITY-ACROSS-SAMPLES 5 | Corbino temperature series |

Dropped card items: C-CONTROLS 2 (blinding; not standard in this field); C-EVIDENCE 1 and 4 (no tier-3 claim; no value beyond established limits: λ of several µm is within reported ranges for this platform); C-UNCERTAINTY 3 (no calibrated instrument beyond standard thermometry; not central); CL-TOPOLOGICAL-INSULATORS 1–3, 5, 6, 8 (no band-inversion, spin-texture, surface or QAH claims are made from these data); T-QUANTUM-TRANSPORT 1–4, 6, 7; T-TRANSPORT 3–5 (no Hall or magnetoresistance data); T-FIELD-EFFECT-DEVICES 1, 2, 5–8 (no mobility, threshold or electrolyte gating); T-MODEL-FITTING 3, 8 (weighting is stated; no instrument response); T-REPRODUCIBILITY-ACROSS-SAMPLES 4, 6, 7.

No user concerns (standard review). No ad hoc items.

## Part B: Reference triage

Record checks: all 63 main-text references and SI reference [7] (Yakimov et al.) were given DOIs from Crossref bibliographic search and run through `scripts/verify_citations.py` (summary: 63 matches; Ref. [60], a book, was not run). No correction, expression of concern or retraction was reported for any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [19] Benlemqwanssa et al., PR Applied 22, 064059 (2024) | Basis of method: multiprobe edge/bulk separation and λ = Ge·h/e² | p.2, p.4, S3 | matches (doi:10.1103/physrevapplied.22.064059) | none | high |
| [36] Huang, He, Skinner, Shklovskii, PRB 105, 054206 (2022) | Theoretical basis: puddle picture, decay length ħv/Δ, Coulomb disorder in narrow-gap 2D | p.2, p.6, p.7, p.9 | matches (doi:10.1103/physrevb.105.054206) | none | high |
| [63] Aleiner & Shklovskii, PRB 49, 13721 (1994) | Source of formulas: kB TES = 6.2e²/(κξ) and gate-screened g(0) = ακ/(e²d), α ≈ 0.1 | p.10, S5 | matches (doi:10.1103/physrevb.49.13721) | none | high |
| [60] Shklovskii & Efros, Electronic Properties of Doped Semiconductors (1984) | Source of formula kB TM = 13.8/(gξ²) | p.9, p.10, S5 | not checked (book, no DOI) | not checked | medium |
| [S7] Yakimov et al., PRB 61, 10868 (2000) | Criterion for screened Mott regime; R ≈ ⅓ξ(TM/T)^(1/3) | S5 | matches (doi:10.1103/physrevb.61.10868) | none | medium |
| [12] Meyer et al., Sci. Adv. 11, eadz2408 (2025) | Comparison/background: QSH in this platform at elevated T; hysteresis at high T | p.2, p.4, p.8 | matches (doi:10.1126/sciadv.adz2408) | none | medium |
| [21] Lunczer et al., PRL 123, 047701 (2019) | One of several supports: gate training improves QSH edges | p.2, p.4 | matches | none | medium |
| [44] Meyer et al., NJP 25, 023035 (2023) | One of several supports: gate training in TQWs, charge trapping | p.2, p.4, p.8 | matches | none | medium |
| [43] Shekhar et al., ACS AMI 14, 33960 (2022) | Source of number: HfO₂ permittivity 15–20 | p.2, p.3 | matches | none | medium |
| [50] Albertin & Pereyra, Microelectron. Eng. 77, 144 (2005) | Source of number: SiO₂/Si₃N₄ permittivity 5–6 | p.3 | matches | none | medium |
| [46] Meyer et al., Phys. Rev. B (2026) | One of several supports: electrostatic control of bulk/edge | p.2, p.8 | matches doi:10.1103/vj43-4lv3 (record: PRB 114, 305302 (2026)); paper's entry lacks volume and page | none | medium |
| [55] Jia et al., Nat. Commun. 13, 6046 (2022) | Sole support: dielectric screening weakens edge interactions in WTe₂ | p.6 | matches | none | medium |
| [47] Avogadri et al., PR Research 4, L042042 (2022) | Background/source: large inverted gap in InAs/GaInSb TQWs | p.2 | matches | none | low |
| [48] Meyer et al., PRB 104, 085301 (2021) | Growth/band structure of TQWs (SI ref [1]) | p.2, S1 | matches | none | low |

Background, low priority: [1]–[11], [13]–[18], [20], [22]–[35], [37]–[42], [45], [49], [51]–[54], [56]–[59], [61], [62]. All records match. Notes: [62] duplicates [25] (same work, page number missing in [62]); [53] is listed as Nat. Commun. 17, 171 (2025), which agrees with the Crossref record (issued 2025).

### Incomplete or placeholder citations

- [46] lacks volume and article number (record: PRB 114, 305302).
- [62] duplicates [25] and lacks a page number.
- Main text (p.9) refers to an ES localization-length estimate and ES fits "see also Supporting Information"; S5 contains no ES fit or numbers.

### Relevant work not cited

None named. (The paper cites the standard QSH, gate-training and VRH literature for this platform; no specific missing source was identified that a reader would clearly expect.)
