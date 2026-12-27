# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): I–V, R–T, Hall data.
- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): critical currents and Tc criterion (items 4 and 5 used; items on zero resistance, shielding and bulk signatures dropped because superconductivity of Nb is not itself claimed).
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): epitaxial CoPt by sputtering.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): epitaxy and φ-scan symmetry (item 8 used; powder/Rietveld items dropped).
- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): lock-in second-harmonic detection.
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): low-field and near-zero-field data, field history.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one device per orientation.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): cos 3θ curves on Fig. 1e, 2i, 2j.

Techniques with no card: the superconducting diode effect measurement itself (critical-current asymmetry, angular selection rules) and spin–orbit-torque switching. Ad hoc items below cover the diode measurement.

Dropped card items: T-TRANSPORT items 2–5 (no resistivity conversion, carrier density or mobility claimed); T-THIN-FILM-GROWTH items 2–5 and 8 (no claim on growth rate, in situ monitoring, stoichiometry transfer beyond nominal composition, strain, ALD); T-LOW-NOISE-ELECTRONICS items 1, 3–6, 8 (only harmonics matter here); T-SAMPLE-ENVIRONMENT items 4–5; T-REPRODUCIBILITY items 4–7; T-MODEL-FITTING items 2, 3, 5, 6, 8.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | All figures |
| P-2 | Is the analysis (Ic extraction, γ extraction) described well enough to repeat? | C-AVAILABILITY 2 | Fig. 2, 3 |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Fig. 2 vs Fig. 5; methods pulse widths |
| P-4 | Can derived numbers be recomputed from given values? | C-CONSISTENCY 2 | 0.7 Tc, η, on/off ratio |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 2h antisymmetry; Fig. 5b |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 2a–g |
| P-7 | Is there a control where the effect should be absent, shown to be absent? | C-CONTROLS 1 | Mirror-axis devices; Nb/Si control (S12) |
| P-8 | Were steps taken to stop expectations shaping the data? | C-CONTROLS 2 | Device selection |
| P-9 | Is every ordinary alternative to each headline interpretation tested by measurement? | C-CONTROLS 3 | Crystal vs fabrication asymmetry; vortex mechanism |
| P-10 | Is evidence for tier-3 claims strong enough? | C-EVIDENCE 1 | (no tier-3 claims; checked for tier 2) |
| P-11 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | SDE and SOT angular dependence |
| P-12 | Does each conclusion correspond to a body result, stated no more strongly? | C-EVIDENCE 3 | Abstract, conclusions |
| P-13 | Are values beyond established limits accounted for? | C-EVIDENCE 4 | Jc of Nb, γ |
| P-14 | Is each processing step described? | C-PROCESSING 1 | Ic extraction, γ at peak |
| P-15 | Is unprocessed data shown alongside processed? | C-PROCESSING 2 | I–V curves behind Fig. 2 |
| P-16 | Do features survive reasonable processing changes? | C-PROCESSING 3 | γ peak choice; Ic criterion |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | Devices per orientation |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | ΔIc(θ), η(θ) |
| P-19 | Are analysis choices (representative data) disclosed? | C-STATISTICS 3 | "representative" I–V |
| P-20 | Is scatter consistent with the measurement? | C-STATISTICS 4 | Fig. 2i residuals; Fig. 5e |
| P-21 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | Tc, Ic, ΔIc, η, γ |
| P-22 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY 2 | η, γ |
| P-23 | Is instrument calibration described? | C-UNCERTAINTY 3 | Field, temperature |
| P-24 | Are current/voltage contacts and their ohmicity stated? | T-TRANSPORT 1 | I–V, harmonics |
| P-25 | Excitation level and frequency, and independence of the result from them? | T-TRANSPORT 6 | Fig. 3 (133 Hz), I–V |
| P-26 | Which criterion defines Tc, and do probes agree? | CL-SUPERCONDUCTIVITY 4 | Fig. 1f |
| P-27 | Is the criterion for any critical current stated, and response to field shown? | CL-SUPERCONDUCTIVITY 5 | Ic in Fig. 1g, 2, 5 |
| P-28 | Are growth conditions sufficient to repeat? | T-THIN-FILM-GROWTH 1 | Methods |
| P-29 | Is interface abruptness / intermixing measured where a claim rests on the interface? | T-THIN-FILM-GROWTH 6 | CoPt/Nb interface boundary-condition mechanism |
| P-30 | Is the signal shown to come from the film and not the substrate? | T-THIN-FILM-GROWTH 7 | MgO vs Si control |
| P-31 | Is epitaxy/texture supported by more than a symmetric scan? | T-XRD 8 | φ scan (S1b) |
| P-32 | Is the lock-in signal shown with the sample response removed, and the reference frequency justified? | T-LOW-NOISE-ELECTRONICS 2 | Fig. 3 |
| P-33 | Is the harmonic shown not to come from heating, distortion or overload? | T-LOW-NOISE-ELECTRONICS 7 | Fig. 3 |
| P-34 | How was the field at the sample determined; was magnet remanence corrected? | T-SAMPLE-ENVIRONMENT 1 | "Field-free" data, Fig. 2 |
| P-35 | Is the full field/thermal history stated? | T-SAMPLE-ENVIRONMENT 2 | ±1 T initialization at 10 K; Fig. 5 cycles |
| P-36 | Are sweep direction and both directions shown? | T-SAMPLE-ENVIRONMENT 3 | Fig. 2 (+40 → −40 Oe only) |
| P-37 | How many devices were made/measured/showed the effect; best or typical? | T-REPRODUCIBILITY 1 | All orientations |
| P-38 | Are replicates independent preparations? | T-REPRODUCIBILITY 2 | 6 nm vs 8 nm samples |
| P-39 | Is the spread between devices related to measured properties? | T-REPRODUCIBILITY 3 | Ic varies ~30% between devices |
| P-40 | Is the fitted functional form stated and justified, with free parameters matched to the data? | T-MODEL-FITTING 1 | cos 3θ curves |
| P-41 | Are residuals shown, fit quality judged? | T-MODEL-FITTING 4 | Fig. 2i, 2j |
| P-42 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | Fig. 2i amplitude |
| P-43 | Is an edge/fabrication asymmetry, which by itself gives a diode response in thin-film strips once time reversal is broken, excluded for each orientation by more than one device per orientation or by a CoPt-containing control without C3v symmetry? | ad hoc; benchmark [C-003] | C-08, C-11 |
| P-44 | Is the diode polarity shown to reverse with the ferromagnet's magnetization, as expected if stray-field screening currents drive the vortex diode? | ad hoc; benchmark [C-004] | F-01, F-02 |
| P-45 | Is the threefold dependence tested on films whose structure and symmetry are characterized as in earlier work on the same CoPt system (φ scan, composition)? | ad hoc; benchmark [C-001] | A-01, A-02, B-02 |

## Part B: Reference triage

Record check: all 42 references were looked up with `scripts/verify_citations.py` (DOIs found through Crossref bibliographic search where the reference gave none; two arXiv ids). All 42 records **match** (first author, year and title; for refs 16, 33, 35 and 38 the automated title comparison failed on formatting and the titles were compared by hand and agree). Notices: Crossref lists a **correction** on ref 15 (doi:10.1002/adma.202312070) and on ref 18 (doi:10.1038/s41563-022-01340-z); both are background references here and the corrections were not opened.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 31 Liu et al., Nat. Nanotechnol. 16, 277 (2021) | One of two supports that A1-CoPt combines PMA with C3v symmetry; basis of the threefold SOT expectation | p. 3 | matches (doi:10.1038/s41565-020-00826-8) | none found | high |
| 32 Liu et al., Nat. Commun. 13, 3539 (2022) | Main support for C3v / field-free switching in Co30Pt70 single layers on MgO(111) | p. 3 | matches (doi:10.1038/s41467-022-31167-w) | none found | high |
| 29 Hou et al., Phys. Rev. Lett. 131, 027001 (2023) | Basis of the edge-barrier / Meissner-current model (Fig. 4) | pp. 3, 8, 12 | matches (doi:10.1103/PhysRevLett.131.027001) | none found | high |
| 30 Gutfreund et al., Nat. Commun. 14, 1630 (2023) | Basis for "diode polarity should be reversed when the CoPt magnetization is switched" | pp. 3, 8, 13 | matches (doi:10.1038/s41467-023-37294-2) | none found | high |
| 24 Li et al., Adv. Mater. 38, e11414 (2026) | Stray-field TRSB from perpendicular magnetization; Meissner superposition; closest alternative mechanism (geometric asymmetry + PMA) | pp. 2, 3, 6, 12, 13 | matches (doi:10.1002/adma.202511414) | none found | high |
| 17 He et al., Adv. Funct. Mater. 35, 2505766 (2025) | Second-harmonic method and vortex interpretation | pp. 2, 6, 8, 9, 11 | matches | none found | medium |
| 35 Itahashi et al., Sci. Adv. 6, eaay9120 (2020) | Definition of γ | p. 9 | matches | none found | medium |
| 36–39 | Vortex interpretation of γ(I,T) | pp. 9, 11 | match | none found | medium |
| 40–42 | GL boundary conditions | p. 11 | match | none found | medium |

Background, low priority (records checked, all match): 1–16, 18–23, 25–28, 33, 34. Corrections are listed on 15 and 18.

### Incomplete citations

None. Every in-text citation number has an entry. Supplementary items are cited but not supplied (see `00_extraction.md` §6).

### Relevant work not cited

None identified that a reader would specifically expect beyond what is cited; ref 29 (edge asymmetry from fabrication) and ref 24 (geometric asymmetry + PMA) are cited, and they are the works that frame the main alternative explanation.
