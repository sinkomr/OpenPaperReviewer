# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:
- `physics/condensed-matter/composition-analysis.md` (T-COMPOSITION-ANALYSIS): ICP-OES stoichiometry.
- `physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): Bi-flux growth, stoichiometric claim.
- `physics/condensed-matter/analytical-electron-microscopy.md`: SEM-EDX composition and inclusion.
- `physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): SQUID χ(T), M(H).
- `physics/condensed-matter/neutron-scattering.md` (T-NEUTRON-SCATTERING): ZEBRA magnetic structure.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): Hall resistivity, carrier density.
- `physics/condensed-matter/topological-semimetals.md` (CL-TOPOLOGICAL-SEMIMETALS): AHE attributed to Berry curvature.
- `physics/condensed-matter/phase-transitions.md`: claimed transition near 170/180 K, "first order change".
- `physics/condensed-matter/exotic-ground-states.md`: magnetic order, spin glass, symmetry lowering.
- `physics/methods/model-fitting.md`: model comparison Cmc′m′ vs C2′/c′ by χ²r.
- `physics/methods/reproducibility-across-samples.md`: one crystal per composition; comparison with literature Bc.
- `physics/methods/sample-environment.md`: coercive fields near zero field, remanent field, field history.
- `physics/methods/large-facilities.md`: ZEBRA data.

Techniques without a card: none that matter for the headline. The DFT the paper leans on is cited, not performed; `physics/methods/first-principles-evidence.md` was not selected because the paper runs no calculation.

Dropped card items (plainly not applicable): exotic-ground-states 3, 5, 6, 7, 8 (no spin liquid, ferroelectric, dielectric, density-wave or nematic claim); neutron-scattering 6, 7, 8 (no inelastic, absolute normalisation or SANS); composition-analysis 5 (no light elements); crystal-growth 2 (no solid-state reaction); topological-semimetals 1–4, 6, 7 (no node location, arcs, chiral anomaly, oscillations, nonlinear Hall or large MR claims); phase-transitions 5, 6 (no exponents or QCP); analytical-electron-microscopy 1, 2, 5–8 (EDX only supporting); sample-environment 4, 5; large-facilities 1; controls 2 (blinding is not practice in this field; noted only); statistics 2 (no significance tests).

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to repeat (refinement inputs, Hall conversion)? | C-AVAILABILITY 2 | neutron, transport |
| P-3 | Does each reported quantity carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | Bc, ρH, transition temperatures, moments |
| P-4 | Are uncertainties carried into derived quantities (x, occupancy, carrier density)? | C-UNCERTAINTY 2 | Tables I, S1–S3, S6 |
| P-5 | Is calibration of each instrument described (field, thermometry, ICP standards)? | C-UNCERTAINTY 3 | methods |
| P-6 | Is there a control comparison (undoped crystal measured the same way)? | C-CONTROLS 1 | AHE Bc comparison, χ(T) |
| P-7 | Is each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Bc reduction, symmetry lowering, Berry-curvature origin |
| P-8 | Is every processing step described (antisymmetrisation, peak fitting, corrections)? | C-PROCESSING 1 | transport, neutron |
| P-9 | Are unprocessed data available for headline results? | C-PROCESSING 2 | Figs. 3–5 |
| P-10 | Does each headline claim rest on independent lines of evidence? | C-EVIDENCE 2 | symmetry lowering, stabilisation |
| P-11 | Does each abstract/conclusion statement match a result in scope? | C-EVIDENCE 3 | abstract, conclusion |
| P-12 | Does any value exceed established benchmarks without comment? | C-EVIDENCE 4 | "record" Bc |
| P-13 | Is each quantity the same wherever it appears? | C-CONSISTENCY 1 | transition T, Bc, λ, Nakatsuji Bc |
| P-14 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Table S1/S3 means, occupancy, Bc ratios |
| P-15 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 3–5, S5 |
| P-16 | Do separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3b vs 4 |
| P-17 | Number of independent samples per result stated? | C-STATISTICS 1 | one crystal per x |
| P-18 | Exclusion rules and selection disclosed? | C-STATISTICS 3 | ICP runs excluded; crystals C, D omitted |
| P-19 | Scatter consistent with measurement? | C-STATISTICS 4 | ICP runs; Fig. 3a smooth curves |
| P-20 | Composition measured on the samples whose properties are reported? | T-COMPOSITION-ANALYSIS 1 | Table I |
| P-21 | Complete dissolution, blanks and reference material for ICP? | T-COMPOSITION-ANALYSIS 2 | Note 1 |
| P-22 | Emission lines and interferences stated? | T-COMPOSITION-ANALYSIS 3 | Note 1 |
| P-23 | Standards and matrix matching? | T-COMPOSITION-ANALYSIS 4 | Note 1 |
| P-24 | Sampled volume and homogeneity across points? | T-COMPOSITION-ANALYSIS 6; T-CRYSTAL-GROWTH 6 | ICP vs EDX |
| P-25 | Detection limit for "<LOD" Cr in x = 0? | T-COMPOSITION-ANALYSIS 7 | Table I |
| P-26 | Growth route fully reported? | T-CRYSTAL-GROWTH 1 | methods |
| P-27 | Competing phases along growth path checked (XRD/phase purity)? | T-CRYSTAL-GROWTH 3 | none shown except neutron at 473 K |
| P-28 | Flux residues and inclusions checked; could Bi inclusions affect properties? | T-CRYSTAL-GROWTH 4 | Fig. S2, Table S4 |
| P-29 | Single grain shown for anisotropic measurements? | T-CRYSTAL-GROWTH 7 | orientation-dependent χ, transport |
| P-30 | Which specimen was used for each measurement? | T-CRYSTAL-GROWTH 8 | ICP vs χ vs transport |
| P-31 | EDX quantification method and uncertainty stated; signals from the analysed feature? | AEM 3, 4 | Table S2, S4 |
| P-32 | Sample dimensions, orientation, moment extraction described? | T-MAGNETOMETRY 1 | Fig. 2, S4, S5 |
| P-33 | Holder background assessed? | T-MAGNETOMETRY 2 | small signals of x = 0 |
| P-34 | Normalisation to µB per site and its uncertainty? | T-MAGNETOMETRY 5 | Figs. 2, S5; moments in text |
| P-35 | Demagnetising field considered? | T-MAGNETOMETRY 6 | x ≥ 0.08 FM component |
| P-36 | Definition of transition temperatures from χ(T)? | T-MAGNETOMETRY 7; phase-transitions 1 | 290 K, 250/180/170 K, 40 K |
| P-37 | Magnetic origin of scattering shown (T dependence, form factor)? | T-NEUTRON 1 | Fig. 5a |
| P-38 | Symmetry analysis and all allowed models refined against the same data? | T-NEUTRON 2; model-fitting 5 | Table II |
| P-39 | Ordered moment normalisation, extinction, absorption? | T-NEUTRON 3, 4 | Table II |
| P-40 | Spurious scattering (Al holder, λ/2) excluded? | T-NEUTRON 5; large-facilities 4 | ZEBRA |
| P-41 | Terminal configuration and ohmic contacts? | T-TRANSPORT 1 | Note 3 |
| P-42 | Conversion of resistance to resistivity valid for the geometry? | T-TRANSPORT 2 | vdP on bulk rod |
| P-43 | Hall signal separated from offsets; raw signal shown? | T-TRANSPORT 3 | antisymmetrisation |
| P-44 | Carrier-density model assumptions tested? | T-TRANSPORT 4 | Note 4 |
| P-45 | Excitation, heating? | T-TRANSPORT 6 | not stated |
| P-46 | Intrinsic AHE distinguished from extrinsic by σxy–σxx scaling or calculation? | CL-TOPO-SEMIMETALS 5 | C-02, C-14 |
| P-47 | Order parameter coupling to the claimed transition measured? | phase-transitions 1 | x = 0.08 transition |
| P-48 | Transition vs crossover, given applied field couples to the order parameter? | phase-transitions 2 | 1000 Oe χ(T) |
| P-49 | Evidence for first order (jump, hysteresis, coexistence)? | phase-transitions 4 | "abrupt first order change" |
| P-50 | Transition width vs composition spread? | phase-transitions 7 | x = 0.08, 0.13 broad rise |
| P-51 | Order static, long-range, bulk (spin glass assignment)? | exotic-ground-states 1 | 40 K spin glass |
| P-52 | Order from main phase, not inclusions/clusters? | exotic-ground-states 2 | FM component in x ≥ 0.08 |
| P-53 | Disorder (Cr clustering, site mixing) quantified? | exotic-ground-states 4 | FM component, spin glass |
| P-54 | Model comparison criterion stated; residuals shown? | model-fitting 4, 5 | χ²r only |
| P-55 | Fixed parameters (domain fractions, µc) and their effect? | model-fitting 6 | Table II |
| P-56 | Number of samples, best vs typical? | reproducibility 1 | Bc 20 Oe from one crystal |
| P-57 | Spread between samples related to measured properties? | reproducibility 3 | x = 0.04 vs 0.05 |
| P-58 | Comparison with other labs against inter-lab spread? | reproducibility 6 | Fig. 3c |
| P-59 | Field at sample and remanent field corrected for low-field loops? | sample-environment 1 | Bc 20–84 Oe |
| P-60 | Field and thermal history stated for each data set? | sample-environment 2 | loops, exchange bias |
| P-61 | Sweep direction, range and rate stated? | sample-environment 3 | Figs. 3b, 4, S5 |
| P-62 | Instrument configuration, resolution, reduction software reported? | large-facilities 3, 6, 7 | ZEBRA |

No user concerns (standard review). No ad hoc items.

## Part B: Reference triage

Record check: run with `scripts/verify_citations.py` on all 32 references with a DOI or arXiv identifier (identifiers found through Crossref for references printed without one). Result: 32 matches; no correction, expression of concern or retraction reported on any record. Reference [23] (ZEBRA instrument paper, "To be published") has no identifier: not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] = [14] Nakatsuji et al., Nature 527, 212 (2015), doi:10.1038/nature15723 | Comparison/benchmark: Bc (text: 80 Oe; Fig. 3c: ~450 Oe), ρH magnitude, Mn excess stabilising IT-AFM, carrier density (SI Note 4), weak moment | pp. 1, 2, 3, 4, 5, 6; Fig. 3c; SI | matches (cited twice as [1] and [14]) | none | high |
| [10] Yano et al., Cryst. Growth Des. 24, 6124 (2024), doi:10.1021/acs.cgd.4c00104 | Comparison: prior Cr doping, Bridgman, Mn surplus, Bc (Fig. 3c), non-monotonic AHE | pp. 1, 3, 4; Fig. 3c | matches | none | high |
| [21] Park et al., J. Mater. Chem. C 13, 11869 (2025), doi:10.1039/d5tc00455a | Basis of method (Bi-flux gives stoichiometry), benchmark Bc (Fig. 3c), agreement of undoped data | pp. 2, 3; Fig. 3c | matches | none | high |
| [12] Zhang et al., arXiv:2610.09727 (2026) | Theoretical basis: x = 0.0417 AHC enhancement; coplanar convergence; Fermi-level tuning | pp. 1, 4, 6 | matches | none | high |
| [29] Liu et al., arXiv:2603.13718 (2026) | Theoretical basis: Mn on Sn site, induced net magnetisation | pp. 3, 4 | matches | none | medium |
| [11] Liu et al., J. Phys. D 53 (2020), doi:10.1088/1361-6463/ab6cd2 | Prior Cr doping with off-stoichiometry (3.1:0.9) | p. 1 | matches | none | medium |
| [22] Cederholm et al., PRB 113, 174437 (2026) | Bi-flux stoichiometry; undoped transition | pp. 2, 3 | matches | none | medium |
| [24] Qureshi, Mag2Pol, J. Appl. Cryst. 52, 175 (2019) | Basis of method (refinement) | p. 2; Table II | matches | none | low |
| [13] Zhang et al., Adv. Sci. (2026), Co-doped Mn3Sn | Comparison: T-dependent Bc | pp. 1, 5 | matches | none | low |
| [31] Gas et al., APL Mater. 13 (2025), doi:10.1063/5.0254918 | One of several supports: intrinsic Berry curvature | p. 4 | matches (verified via Crossref search; record found) | none | low |
| [17], [18] | Source of δ ranges for Bridgman crystals | p. 2 | matches | none | low |

Background, low priority (record checked, matches, no notice): [2]–[9], [15]–[20] other than above, [25]–[28], [30], [32]–[35]. [23] not checked (no identifier; "To be published").

### Incomplete or placeholder citations

- [1] and [14] are the same paper listed twice.
- [8] (Kuroda et al.) gives no venue; the record is Nature Materials 16, 1090 (2017), doi:10.1038/nmat4987.
- [23] is "To be published", with no authors.
- [5] gives pages "1–6" and no volume; [13] gives no volume or pages.

### Relevant work not cited

None named. (No specific uncited source was identified that a reader would expect and that could be verified in this run.)
