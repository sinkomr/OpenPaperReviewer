# Phase 1: Checklist and reference triage

Run in a single agent: this session had no tool for spawning sub-agents, so card selection was done directly (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (always): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards (their `applies_when` matches):

| Card | Path | Why |
|---|---|---|
| CL-SUPERCONDUCTIVITY | `references/checklists/physics/condensed-matter/superconductivity.md` | claims about zero resistance, transition temperatures, probe-dependent Tc, critical currents |
| T-TRANSPORT | `references/checklists/physics/condensed-matter/transport.md` | all main evidence is four-terminal resistance in vdP and circular-electrode geometries |
| T-ELECTRON-MICROSCOPY | `references/checklists/physics/condensed-matter/electron-microscopy.md` | ADF-STEM image of a disrupted region at a step (Fig. 2g; Figs S1, S2) |
| T-SCANNING-PROBE | `references/checklists/physics/condensed-matter/scanning-probe-microscopy.md` | AFM topography gives step direction and terrace widths (Figs 2b, 5a–d) |
| T-THIN-FILM-GROWTH | `references/checklists/physics/condensed-matter/thin-film-growth.md` | PLD films; property attributed to film–substrate structure |
| T-XRD | `references/checklists/physics/condensed-matter/xrd.md` | XRD used to claim "comparable or even better crystallinity" (Fig. S5) |
| T-REPRODUCIBILITY-ACROSS-SAMPLES | `references/checklists/physics/methods/reproducibility-across-samples.md` | correlation rests on one device; terrace-width trend on one sample per width |
| T-IMAGE-ANALYSIS | `references/checklists/physics/methods/image-analysis.md` | terrace widths from AFM autocorrelation; L_strain from STEM lattice-rotation maps |

Considered and not selected: T-CRYOGENICS-THERMOMETRY (data reach ~2 K but no claim depends on sub-4 K thermometry beyond "reaches zero"; handled under P-10); T-MONTE-CARLO-INFERENCE (simulations are deterministic finite-element calculations, not Monte Carlo); T-MODEL-FITTING (no fit parameters are extracted); T-ANALYTICAL-EM (no EELS/EDS shown in the main text).

Technique with no card: finite-element / resistor-network modelling of anisotropic inhomogeneous superconducting films (Figs 3, 4, S3, S4). Ad hoc items P-31 to P-33 below.

### Items

| Id | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs 1–5 available beyond "upon reasonable request"? | C-AVAILABILITY 1 | Data statement |
| P-2 | Is the simulation code or a precise description of the two-region model and the finite-element model available? | C-AVAILABILITY 2 | Figs 3, 4, S3, S4 |
| P-3 | Does each quantity (Tc ~40 K, step heights, L_strain, ξab, terrace widths) have one value throughout? | C-CONSISTENCY 1 | text p.3–4, figures |
| P-4 | Can derived numbers be recomputed (step-height mismatch, ratio of L_strain to ξab, terrace width vs miscut)? | C-CONSISTENCY 2 | p.3, p.4 |
| P-5 | Do the figures show what the text says (single vs two-step; zero resistance; angle of resistivity maximum vs step direction; axes labelled)? | C-CONSISTENCY 3 | Figs 1, 2d–e, 5 |
| P-6 | Do panels presented as separate samples/measurements show distinct data (e.g. Fig. 2d vs Fig. 4a)? | C-CONSISTENCY 4 | Figs 2d, 4a, 4c |
| P-7 | Is there a control in which the effect should be absent (e.g. current along steps; substrate without steps; films on LAO) and is it shown absent? | C-CONTROLS 1 | Figs 2, 5; p.5 |
| P-8 | Is each ordinary alternative to step-induced weak links (oxygen inhomogeneity, cracks, twin/domain walls, secondary phases, contact/geometry artefacts, thickness gradients) tested by measurement? | C-CONTROLS 3 | headline interpretation |
| P-9 | Does more than one independent kind of measurement support each headline claim; are conclusions stated no more strongly than results? | C-EVIDENCE 2, 3 | abstract, summary |
| P-10 | Does resistance reach zero within a stated resolution where "reaches zero resistance" is claimed? | CL-SUPERCONDUCTIVITY 1 | Fig. 5e–g |
| P-11 | Is the Tc criterion defined, and do probes on the same sample agree (transport vs mutual inductance)? | CL-SUPERCONDUCTIVITY 4 | p.4–5 mutual-inductance argument |
| P-12 | Does a field- or current-dependence test the weak-link (Josephson) character of the lower transition? | CL-SUPERCONDUCTIVITY 5 | weak-link interpretation |
| P-13 | Is the phase that superconducts, and the phase that does not (secondary (La,Pr)2NiO4), identified? | CL-SUPERCONDUCTIVITY 6 | p.3, Fig. S2a |
| P-14 | Which contacts carry current and sense voltage for each curve; are contacts ohmic? | T-TRANSPORT 1 | Figs 1, 2, 4, 5 |
| P-15 | How was resistance converted to "resistivity" for an anisotropic, inhomogeneous sample in vdP / circular geometry? Do the vdP assumptions hold? | T-TRANSPORT 2 | all ρ(T)/ρ(60 K) plots |
| P-16 | Is current distribution addressed; does the result depend on which contact pairs are used? | T-TRANSPORT 5 | Figs 2, 4 |
| P-17 | Excitation current and its independence, given weak links with low Ic? | T-TRANSPORT 6 | all transport |
| P-18 | Specimen preparation (FIB) and whether disrupted regions could be preparation artefacts | T-ELECTRON-MICROSCOPY 1 | Fig. 2g |
| P-19 | Is contrast interpretation (disrupted registry, misfit structure) supported by imaging conditions or simulation? | T-ELECTRON-MICROSCOPY 3 | Fig. 2g, S1 |
| P-20 | How many step regions, from how many specimens, were examined, and how were they chosen? | T-ELECTRON-MICROSCOPY 5; T-IMAGE-ANALYSIS 7 | Fig. 2g, S1, S2 |
| P-21 | AFM lateral measurements: tip, scan conditions, and how terrace widths were extracted from autocorrelation maps | T-SCANNING-PROBE 1; T-IMAGE-ANALYSIS 4 | Figs 2b–c, 5a–d |
| P-22 | Growth conditions, thickness and substrate miscut given for the samples shown? | T-THIN-FILM-GROWTH 1, 2 | Methods (refs 3, 18) |
| P-23 | Strain state measured on the samples whose properties are compared (Fig. 5)? | T-THIN-FILM-GROWTH 5 | Fig. 5, S5 |
| P-24 | Is "comparable or even better crystallinity" supported by more than a symmetric scan? | T-XRD 8 | Fig. S5 |
| P-25 | How many samples were made and measured; are the shown ones typical? | T-REPRODUCIBILITY 1; C-STATISTICS 1, 3 | Figs 1, 2, 5; "frequently observe" |
| P-26 | Are the four Fig. 5 samples independent growths differing only in miscut, or do other variables (composition, thickness, anneal, AFM after extra anneal) also differ? | T-REPRODUCIBILITY 2, 3 | Fig. 5 |
| P-27 | Do quantities carry uncertainties (terrace widths, L_strain, ξab)? | C-UNCERTAINTY 1 | p.3–4, Fig. 5 |
| P-28 | Are normalization and processing (ρ/ρ(60 K), autocorrelation) described? | C-PROCESSING 1 | all figures |
| P-29 | When comparing with literature two-step transitions (Fig. 1a), are differences in samples and conditions stated? | T-REPRODUCIBILITY 6 | Fig. 1a, p.4 |
| P-30 | Do the features claimed survive processing choices (polar-plot temperature 20 K; normalization temperature)? | C-PROCESSING 3 | Fig. 2e |
| P-31 | Are the inputs to the network/finite-element model (ρ(T) of A and B, widths, geometry) stated and independently constrained rather than tuned to each dataset? | ad hoc; benchmark: Tsurumaki & Hiroi, Phys. Rev. B 80, 220505 (2009) [C-004] uses measured step geometry to model anisotropy | Figs 3, 4, S3, S4 |
| P-32 | Does the model test discriminating predictions (e.g. scaling with electrode separation, angle dependence) rather than only reproducing qualitative shapes? | ad hoc; same benchmark [C-004] (unverified judgement beyond what C-004 shows) | Fig. 4c,d |
| P-33 | Is an alternative inhomogeneity geometry (random patches, not step-aligned) also modelled to show it fails? | ad hoc; unverified judgement | Figs 3, 4 |

Dropped card items that plainly do not apply: C-CONTROLS 2 (blinding; not customary for this kind of transport study, noted only); C-EVIDENCE 1 and 4 (no tier-3 claims, no values beyond established limits); C-STATISTICS 2, 4; C-UNCERTAINTY 2, 3; CL-SUPERCONDUCTIVITY 2, 3 (bulk superconductivity of the films is not at issue); T-TRANSPORT 3, 4 (no Hall); T-ELECTRON-MICROSCOPY 2, 4, 6; T-SCANNING-PROBE 2–8; T-THIN-FILM-GROWTH 3, 4, 6, 7, 8; T-XRD 1–7; T-REPRODUCIBILITY 4, 5, 7; T-IMAGE-ANALYSIS 1, 2, 3, 5, 6, 8.

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on all 38 references (all have a DOI or arXiv identifier): 38 matches. Notices found: ref 1 Author Correction (doi:10.1038/s41586-026-10335-8, 2026-03-31); ref 3 Author Correction (doi:10.1038/s41563-025-02394-5, 2025-10-10); ref 28 Publisher Correction (doi:10.1038/s41467-018-06960-1). No retractions or expressions of concern.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 1 Ko et al., Nature 2025 | source of a number (ξab ~2–3 nm; "several nanometers"); one of several supports for ubiquity of two-step; first report | p.2, p.3, p.4, Fig. 1a | matches | Author Correction | high |
| 3 Liu et al., Nat. Mater. 2025 | basis of method (growth, anneal, transport); supports low Jc and mutual-inductance onset lower than transport | p.2, p.4, Methods, Fig. 1a | matches | Author Correction | high |
| 29 Bhatt et al., Nature 2026 | main outside support that disrupted regions at steps exist ("also seen") and that local structure/strain strongly affects superconductivity | p.3, p.4 | matches | none | high |
| 30 Tsurumaki & Hiroi, PRB 2009 | comparison/benchmark: step-induced weak links in ultrathin YBCO | p.3, p.5 | matches | none | high |
| 15 Zhou et al., Natl Sci Rev 2026 | one of two supports for mutual-inductance onset below transport onset; one of several for two-step | p.4, Fig. 1a | matches | none | medium |
| 34 Tarn et al., Adv. Mater. 2026 | comparison: no two-step on LaAlO3 at ambient | p.5 | matches | none | medium |
| 35 Osada et al., Commun. Phys. 2025 | comparison: no two-step on LAO/NGO under pressure | p.5 | matches | none | medium |
| 4 Hao et al., Nat. Mater. 2025 | one of two supports for low Jc; one of several for two-step | p.2, p.4 | matches | none | medium |
| 36 Wang et al., Physica C 1995; 37 Cantoni et al., PRB 2005 | YBCO planes recover continuity beyond ~7 bilayers | p.5 | matches | none | medium |
| 13 Ji et al., arXiv 2025 | alternative (spin-glass) explanation the paper argues against | p.2 | matches | none | medium |
| 20 Han et al., arXiv 2026 | inhomogeneity/granular explanation | p.2 | matches | none | low |
| 11 Shi et al., Adv. Mater. 2026 | thickness relaxation suppresses SC | p.5 | matches | none | low |
| 32 Bourgeois et al., PRB 2003 | inverse proximity effect | p.4 | matches | none | low |
| 33 Hu et al., Nat. Commun. 2024 | domain length scale in infinite-layer nickelates | p.4 | matches | none | low |
| 31 Kim et al., Nano Lett. 2021 | step compensation by secondary phase in Sr2RuO4 | p.3 | matches | none | low |

Background, low priority (records match; no notices except ref 28's publisher correction): 2, 5, 6, 7, 8, 9, 10, 12, 14, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 38.

Incomplete or placeholder citations: none. All in-text numbers 1–38 have entries. Fig. 1a cites 1–4, 10–15, 17, 19–21, while the text on p.2 cites 1–4, 10–22 for the repeated observation; refs 16, 18 and 22 are not replotted in Fig. 1a (not an error, noted).

Relevant work not cited: none named with enough confidence to verify in this run. (Earlier literature on step-induced anisotropic critical currents in YBCO on vicinal substrates is represented by refs 30, 36, 37.)
