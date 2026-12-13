# Phase 1: Checklist and reference triage

No sub-agent tool was available in this run, so Part A was done in the main agent (see 07_verification.md).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

| Card id | Path | Why it applies |
|---|---|---|
| CL-SUPERCONDUCTIVITY | `references/checklists/physics/condensed-matter/superconductivity.md` | TC retained after patterning; switching currents; THz transition |
| T-TRANSPORT | `references/checklists/physics/condensed-matter/transport.md` | Four-terminal R(T), I-V, magnetoresistance |
| T-ELECTRON-MICROSCOPY | `references/checklists/physics/condensed-matter/electron-microscopy.md` | SEM and cross-sectional TEM dimensions and morphology |
| T-SCANNING-PROBE | `references/checklists/physics/condensed-matter/scanning-probe-microscopy.md` | AFM heights and lateral features |
| T-OPTICAL-SPECTROSCOPY | `references/checklists/physics/condensed-matter/optical-spectroscopy.md` | THz-TDS transmission and superfluid stiffness |
| T-THIN-FILM-GROWTH | `references/checklists/physics/condensed-matter/thin-film-growth.md` | Film thickness (ellipsometry), Si capping layer |
| T-QUANTUM-TRANSPORT | `references/checklists/physics/condensed-matter/quantum-transport.md` | Flux-periodic resistance oscillations (item 3 only) |
| T-IMAGE-ANALYSIS | `references/checklists/physics/methods/image-analysis.md` | Thresholded SEM images for ROC and subwire width |
| T-MODEL-FITTING | `references/checklists/physics/methods/model-fitting.md` | Logistic R(T) fits defining TC |
| T-REPRODUCIBILITY-ACROSS-SAMPLES | `references/checklists/physics/methods/reproducibility-across-samples.md` | One reference device, one field device, one THz sample, "representative" images |
| T-SAMPLE-ENVIRONMENT | `references/checklists/physics/methods/sample-environment.md` | Field at the sample, sweep direction |
| T-CRYOGENICS-THERMOMETRY | `references/checklists/physics/methods/cryogenics-thermometry.md` | TC comparisons between setups (items 1-2 only) |

Techniques used with no card: electron-beam lithography with proximity-effect correction, and reactive-ion etching (fabrication process development); vortex commensurability in patterned superconductors. Ad hoc items are written for the commensurability claims, which carry a headline. No ad hoc items are written for EBL/RIE: the fabrication claims are judged directly on the images shown.

Cards considered and not selected: CL-PERSISTENT-CURRENTS (no persistent-current claim), T-METASURFACES (no effective-medium parameter is assigned), T-MAGNETOMETRY (MPMS used only as a field and temperature platform), T-ANALYTICAL-EM (no EELS/EDX).

### Checklist

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is the analysis (image analysis, fits, THz extraction) described well enough to repeat? | C-AVAILABILITY 2 | Sec. III.A, II.C, III.E |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Film thicknesses, TC, chip labels, hole sizes |
| P-4 | Can derived numbers (H0, 3H0, percent changes, 2Δ) be recomputed? | C-CONSISTENCY 2 | Eq. (1), Sec. III.B, III.E |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 2-7 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 5(a) curves, Fig. 7(a,b) |
| P-7 | Is there a control in which the claimed effect should be absent? | C-CONTROLS 1 | Unpatterned reference (Fig. 5), pristine region (Fig. 7), uncapped half (Si test), uncorrected PEC |
| P-8 | Were representative images or devices chosen by a stated rule? | C-CONTROLS 2 / C-STATISTICS 3 | Figs. 1, 3, 4 |
| P-9 | Is each ordinary alternative to the headline interpretations tested by a measurement? | C-CONTROLS 3 | Vortex pinning (Fig. 6); stiffness reduction (Fig. 7e) |
| P-10 | Is the evidence proportionate to the claims? | C-EVIDENCE 1 | All headline claims |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Pattern transfer (SEM/TEM/AFM/transport); superconductivity (transport/THz) |
| P-12 | Does each abstract and conclusion statement match a result, no more strongly? | C-EVIDENCE 3 | "high pattern fidelity", "robust", "controls", "significantly improve" |
| P-13 | Does any value lie beyond an established limit? | C-EVIDENCE 4 | Isw, ρs, 2Δ |
| P-14 | Is each processing step described with parameters? | C-PROCESSING 1 | Median filter, threshold, contour plugin; THz averaging band |
| P-15 | Is unprocessed data shown alongside processed? | C-PROCESSING 2 | Fig. 2 (raw SEM shown); Fig. 7 |
| P-16 | Do features survive reasonable changes in processing parameters? | C-PROCESSING 3 | ROC metric; 0.3-0.6 THz averaging band |
| P-17 | Is the number of independent samples stated for each result? | C-STATISTICS 1 | 3 patterned vs 1 unpatterned; 1 field device; 1 THz chip; 1 TEM lamella |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | TC shifts, Isw, ROC differences, ρs ratio |
| P-19 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Fig. 6(b) error bars; Fig. 7(e) |
| P-20 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | All dimensions, TC, Isw, ρs ratio |
| P-21 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | H0 from pitch; area reduction estimate |
| P-22 | Is the calibration of each instrument described? | C-UNCERTAINTY 3 | SEM/TEM pixel scale, AFM z, MPMS field, THz |
| P-23 | Does the resistance fall to zero within a stated resolution with four terminals? | CL-SUPERCONDUCTIVITY 1 | Fig. 5 |
| P-24 | Which criterion defines each TC, and do probes agree? | CL-SUPERCONDUCTIVITY 4 | Midpoint (transport) vs onset (THz) |
| P-25 | Is the criterion for the switching current stated, and does the transition respond to field as expected? | CL-SUPERCONDUCTIVITY 5 | Fig. 5(b), Fig. 6(b) |
| P-26 | Which contacts carried current and sensed voltage; are they ohmic? | T-TRANSPORT 1 | Fig. 5, Fig. 6 |
| P-27 | How are geometry and the patterned length related to the measured resistance? | T-TRANSPORT 2 | RN comparison in Fig. 5(a) |
| P-28 | Does current flow uniformly between voltage contacts? | T-TRANSPORT 5 | Patterned strip with leads |
| P-29 | Was the excitation level stated and shown not to matter? | T-TRANSPORT 6 | 100 nA AC; I-V sweeps |
| P-30 | Is TEM specimen preparation described, and were features not introduced by it? | T-ELECTRON-MICROSCOPY 1 | FIB lamella of HSQ6 |
| P-31 | How many regions or features were measured, and how were they chosen? | T-ELECTRON-MICROSCOPY 5 | TEM 22/48 nm; SEM hole diameters; Fig. 3 fidelity |
| P-32 | For SEM dimensions: voltage, detector, coating and charging stated? | T-ELECTRON-MICROSCOPY 6 | Figs. 2, 3 (Au coating; charging in Fig. 3(d)) |
| P-33 | For AFM lateral sizes: tip radius and correction? | T-SCANNING-PROBE 1 | Fig. 4(b,c) |
| P-34 | For AFM heights of thin layers: mode and force stated, height independent of them? | T-SCANNING-PROBE 2 | 11-16 nm peaks; HSQ remaining estimate |
| P-35 | THz: reference, thicknesses, echoes, extraction formula and validity, frequency range above noise? | T-OPTICAL-SPECTROSCOPY 7 | Sec. III.E |
| P-36 | THz: model and frequency range for stiffness; dependence on cut-off? | T-OPTICAL-SPECTROSCOPY 8 | 0.3-0.6 THz averaging |
| P-37 | How was film thickness determined, and on which films? | T-THIN-FILM-GROWTH 2 | Ellipsometry; 5-7 nm values |
| P-38 | Is the signal from the film and not a substrate or cap layer changed by processing? | T-THIN-FILM-GROWTH 7 | Si cap; sapphire overetch |
| P-39 | Does the oscillation period agree with the enclosed area, with uncertainty, and is it separated from aperiodic structure? | T-QUANTUM-TRANSPORT 3 | Fig. 6 |
| P-40 | How were SEM images calibrated, and is the pixel size fine enough for the ROC differences? | T-IMAGE-ANALYSIS 3 | Fig. 2 metrics |
| P-41 | Did filtering create or alter features measured? | T-IMAGE-ANALYSIS 5 | 2-pixel median filter |
| P-42 | How was thresholding done, and validated? | T-IMAGE-ANALYSIS 6 | "automatically thresholded" |
| P-43 | How were fields of view chosen and how many analysed? | T-IMAGE-ANALYSIS 7 | ~100 openings per device; one device per strategy |
| P-44 | Is the fitted model justified and are residuals shown? | T-MODEL-FITTING 1, 4 | Logistic fit, Fig. 5(a) |
| P-45 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | TC values |
| P-46 | How many devices were made, measured, and showed the effect; best or typical? | T-REPRODUCIBILITY 1 | 18+6 chips; one field device; one THz chip |
| P-47 | Are replicates independent preparations? | T-REPRODUCIBILITY 2 | Three patterned devices on one chip |
| P-48 | Is spread between devices related to measured properties? | T-REPRODUCIBILITY 3 | TC, Isw, RN variation in Fig. 5 |
| P-49 | Is the field at the sample calibrated, remanent field considered? | T-SAMPLE-ENVIRONMENT 1 | MPMS fields up to ~2.5 T, H0 position |
| P-50 | Are sweep direction and rate stated, both directions shown? | T-SAMPLE-ENVIRONMENT 3 | Fig. 6 |
| P-51 | Which thermometer and where; does the sample follow it? | T-CRYOGENICS 1-2 | TC comparisons; THz cryostat vs transport |
| P-52 | Is commensurate vortex pinning distinguished from a field-periodic TC(H) (Little-Parks / wire-network fluxoid quantization), for example by parallel-field data, the TC(H) phase boundary, or the current dependence of the minima? Benchmark: Patel et al. 2007 [C-002]. | ad hoc | Fig. 6, Sec. III.D, abstract |
| P-53 | Is the matching field computed from the measured pitch with its uncertainty, and do the minima fall at the computed fields within that uncertainty? Benchmark: Thakur et al. 2009 [C-001]. | ad hoc | Eq. (1), Fig. 6 |
| P-54 | Are field-sweep directions compared for hysteresis, as a check on residual pinning? Benchmark: Thakur et al. 2009 [C-001]. | ad hoc | Fig. 6 |

Items dropped as not applicable: CL-SUPERCONDUCTIVITY 2, 3, 6 (no claim of a new superconductor; NbN is established); T-TRANSPORT 3, 4 (no Hall data); T-ELECTRON-MICROSCOPY 2, 3, 4 (no atomic-resolution or diffraction claims); T-SCANNING-PROBE 3-8 (no MFM/KPFM/PFM/C-AFM); T-OPTICAL-SPECTROSCOPY 1-6 (no absorption-edge, reflectance, KK or ellipsometry claims); T-THIN-FILM-GROWTH 1, 3-6, 8 (growth is from ref. 7 and not a claim here); T-QUANTUM-TRANSPORT 1, 2, 4-7; T-IMAGE-ANALYSIS 1, 2, 4, 8; T-MODEL-FITTING 2, 3, 5, 6, 8; T-REPRODUCIBILITY 4-7; T-SAMPLE-ENVIRONMENT 2, 4, 5; T-CRYOGENICS 3-7; C-CONTROLS 2 (merged into P-8); C-STATISTICS 3 partly merged into P-8.

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on all 34 references (DOIs found through Crossref by bibliographic query; ref. 8 by arXiv id). Result: 32 matches, 2 flagged mismatches (refs. 14 and 15, year only). No correction, expression of concern or retraction was reported on any record.

| Ref | Short citation | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| 7 | Incalza et al., Nano Lett. 26, 6848 (2026) | Basis of method: source and growth of the epitaxial NbN films | Sec. I, II.A | matches (doi:10.1021/acs.nanolett.6c00261) | none found | medium |
| 10 | Bose, Supercond. Sci. Technol. 36, 063003 (2023) | Theoretical basis: matching-field formula, Eq. (1); background on vortex pinning | Sec. I, III.D | matches (doi:10.1088/1361-6668/acc980) | none found | high |
| 11 | Thakur et al., Appl. Phys. Lett. 94, 262501 (2009) | Comparison: vortex matching in NbN antidot arrays | Sec. I | matches (doi:10.1063/1.3167771) | none found | high |
| 13 | Xu, Cao, Heath, Nano Lett. 10, 4206 (2010) | Comparison: Nb nanomesh, depairing current and TC retention | Sec. I | matches (doi:10.1021/nl102584j) | none found | medium |
| 24 | Yang and Berggren, JVST B 25, 2025 (2007) | Basis of method: salty development | Sec. I, II.A | matches | none found | medium |
| 28 | Nam et al., JVST B 27, 2635 (2009) | Basis of method: salty development | Sec. II.A | matches | none found | low |
| 26, 27 | Chen et al. (2006); Tatarintsev et al. (2020) | Basis of method: development temperature | Sec. II.A | matches | none found | low |
| 29 | Ocola, JVST B 27, 2569 (2009) | Basis of method: shape PEC | Sec. II.A | matches (doi:10.1116/1.3237135) | none found | low |
| 30 | Gorelick et al., Nanotechnology 21, 295303 (2010) | Basis of method: ODUS correction | Sec. II.A, III.A | matches | none found | medium |
| 31 | Zhang et al., Microelectron. Eng. 128, 59 (2014) | One of several supports: substrate-dependent HSQ adhesion | Sec. III.A | matches (doi:10.1016/j.mee.2014.05.027) | none found | medium |
| 32 | Radtke et al., Micromachines 10, 718 (2019) | One of several supports: Si interlayer promotes HSQ adhesion | Sec. III.A | matches (doi:10.3390/mi10110718) | none found | high |
| 33 | Glover and Tinkham, Phys. Rev. 108, 243 (1957) | Theoretical basis: thin-film transmission and the gap from the transmission maximum | Sec. III.E | matches (doi:10.1103/physrev.108.243) | none found | high |
| 34 | Nuss et al., Phys. Rev. Lett. 66, 3305 (1991) | Basis of method: complex conductivity from THz-TDS without Kramers-Kronig; ωG2 relation | Sec. III.E | matches (doi:10.1103/physrevlett.66.3305) | none found | high |

Background, low priority (records checked, all match except as noted): refs. 1, 2, 3, 4, 5, 6, 8 (arXiv:2603.20757, matches), 9, 12, 14 (year: cited 2023, record 2024 print / 2023 online; matches the online year), 15 (year: cited 2022, record 2023 print / 2022 online; matches the online year), 16, 17, 18, 19, 20, 21, 22, 23, 25.

### Incomplete or placeholder citations

None. All in-text superscripts resolve to entries 1-34. Sec. III.B cites "Fig. 2(c)" for the uniform ZEP array, where Fig. 3(c) is evidently meant (a figure cross-reference error, not a citation).

### Relevant work not cited

- Patel et al., "Origin of the matching effect in a superconducting film with a hole array", Phys. Rev. B 76, 020508(R) (2007), doi:10.1103/physrevb.76.020508 [C-002]. A reader would expect it because it addresses exactly the interpretation the paper adopts: it reports that resistance dips at matching fields near TC in Nb hole-array films come from hole-induced suppression of TC rather than enhanced pinning. Record confirmed through Crossref and OpenAlex; abstract read.
- The paper's own ref. 13 (Xu et al.) reports field-periodic oscillations of TC in a nanomesh (abstract), which is the same alternative mechanism; the paper cites ref. 13 only for the depairing current.
