# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- CL-SUPERCONDUCTIVITY `references/checklists/physics/condensed-matter/superconductivity.md` (claim of pressure-induced superconductivity)
- T-HIGH-PRESSURE `references/checklists/physics/condensed-matter/high-pressure.md` (DAC transport and XRD)
- T-TRANSPORT `references/checklists/physics/condensed-matter/transport.md` (resistance, Hall)
- T-XRD `references/checklists/physics/condensed-matter/xrd.md` (ambient and high-pressure XRD, Rietveld)
- CL-EXOTIC-GROUND-STATES `references/checklists/physics/condensed-matter/exotic-ground-states.md` (cluster spin glass; CDW suppression)
- CL-PHASE-TRANSITIONS `references/checklists/physics/condensed-matter/phase-transitions.md` (absence of structural transition; critical slowing-down exponent; Hall sign reversal as "electronic reconstruction")
- T-CRYSTAL-GROWTH `references/checklists/physics/condensed-matter/crystal-growth.md` (CVT crystals, phase purity)
- T-COMPOSITION-ANALYSIS `references/checklists/physics/condensed-matter/composition-analysis.md` (x = 0.089 stated)
- T-MAGNETOMETRY `references/checklists/physics/condensed-matter/magnetometry.md` (MPMS ac susceptibility)
- T-MODEL-FITTING `references/checklists/physics/methods/model-fitting.md` (critical slowing-down, GL, Birch-Murnaghan fits)
- T-REPRODUCIBILITY-ACROSS-SAMPLES `references/checklists/physics/methods/reproducibility-across-samples.md` (one composition, unstated number of runs; comparison with another laboratory's pristine data)
- T-CRYOGENICS-THERMOMETRY `references/checklists/physics/methods/cryogenics-thermometry.md` (3He measurements below 4 K)

Techniques without a card: ac susceptibility specifically (covered in part by T-MAGNETOMETRY); no ad hoc items were needed because the headline techniques (DAC transport, lab HP-XRD) have cards.

Dropped as plainly not applicable: T-HIGH-PRESSURE item 7 (no magnetisation in a pressure cell); T-XRD items 5, 7, 8 (no size/strain, no phase fractions, no thin film); CL-EXOTIC-GROUND-STATES items 3, 5, 6, 8 (no spin liquid, ferroelectric, dielectric or nematic claim); CL-PHASE-TRANSITIONS items 3, 4, 6 (no thermodynamic or quantum-critical claim); T-CRYSTAL-GROWTH items 2, 3, 4, 7; T-COMPOSITION-ANALYSIS items 2-7 (composition measured in [37], technique not stated here); T-MODEL-FITTING items 3, 5, 8; T-REPRODUCIBILITY items 3, 4, 5, 7; T-CRYOGENICS items 3, 4, 5, 7; T-MAGNETOMETRY items 2, 3, 4, 6; CL-SUPERCONDUCTIVITY none dropped.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is analysis described well enough to repeat? | C-AVAILABILITY 2 | fits, Tc criterion |
| P-3 | Same quantity, same value throughout? | C-CONSISTENCY 1 | Tc, pressures, c-axis values |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | 2.1 % expansion, ξ(0), τ0 |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-6 | Separate measurements show different data? | C-CONSISTENCY 4 | Fig. 2 panels |
| P-7 | Control comparison where the effect should be absent? | C-CONTROLS 1 | pristine comparison; nonmagnetic intercalant |
| P-8 | Protection against expectation? | C-CONTROLS 2 | whole paper |
| P-9 | Ordinary alternatives tested by measurement? | C-CONTROLS 3 | pair breaking; filamentary SC; Hall sign |
| P-10 | Evidence in proportion to claim tier? | C-EVIDENCE 1 | headline claims |
| P-11 | Independent lines of evidence for headline claims? | C-EVIDENCE 2 | SC (transport only) |
| P-12 | Conclusions no stronger than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-13 | Values beyond established limits acknowledged? | C-EVIDENCE 4 | Hc2 vs Pauli limit |
| P-14 | Each processing step described? | C-PROCESSING 1 | Hall antisymmetrization, XRD integration, Tc criterion |
| P-15 | Unprocessed data available? | C-PROCESSING 2 | Hall, XRD |
| P-16 | Robust to processing choices? | C-PROCESSING 3 | Tc criterion, TSG choice |
| P-17 | Number of independent samples stated? | C-STATISTICS 1 | DAC runs, crystals |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | Tc, Hc2, τ0, zν′ |
| P-19 | Analysis choices (representative data) disclosed? | C-STATISTICS 3 | selected pressures in Fig. 2 |
| P-20 | Scatter consistent with measurement? | C-STATISTICS 4 | Fig. 1(d), Fig. 3(d,e) |
| P-21 | Uncertainty stated for each quantity? | C-UNCERTAINTY 1 | Tc, pressure, lattice parameters |
| P-22 | Uncertainty propagated? | C-UNCERTAINTY 2 | ξ(0), c/a |
| P-23 | Calibration described? | C-UNCERTAINTY 3 | pressure, thermometry |
| P-24 | Zero resistance within stated resolution? | CL-SUPERCONDUCTIVITY 1 | Fig. 2(b,c) |
| P-25 | Shielding fraction / flux expulsion? | CL-SUPERCONDUCTIVITY 2 | absent (acknowledged p. 12) |
| P-26 | Bulk thermodynamic signature? | CL-SUPERCONDUCTIVITY 3 | absent |
| P-27 | Tc definition and agreement between probes? | CL-SUPERCONDUCTIVITY 4 | 90 % criterion |
| P-28 | Response to field and current? | CL-SUPERCONDUCTIVITY 5 | Fig. 2(c) |
| P-29 | Which phase superconducts? | CL-SUPERCONDUCTIVITY 6 | Re gasket, inhomogeneous regions |
| P-30 | Pressure gauge and scale? | T-HIGH-PRESSURE 1 | Methods p. 5 |
| P-31 | Diamond Raman edge calibration range and checks? | T-HIGH-PRESSURE 2 | [40] |
| P-32 | Pressure at measurement temperature? | T-HIGH-PRESSURE 3 | low-T transport |
| P-33 | Medium and hydrostatic limit? | T-HIGH-PRESSURE 4 | c-BN |
| P-34 | Pressure distribution across sample? | T-HIGH-PRESSURE 5 | megabar transport |
| P-35 | Leads, insulation, current paths in the cell? | T-HIGH-PRESSURE 6 | Re gasket, Pt leads |
| P-36 | Terminal configuration and contacts? | T-TRANSPORT 1 | van der Pauw |
| P-37 | Conversion to resistivity? | T-TRANSPORT 2 | R in Ω only under pressure |
| P-38 | Hall offsets separated? | T-TRANSPORT 3 | antisymmetrization |
| P-39 | Hall model (single carrier) tested? | T-TRANSPORT 4 | "dominant carriers" |
| P-40 | Current distribution / homogeneity? | T-TRANSPORT 5 | megabar sample |
| P-41 | Excitation level and heating? | T-TRANSPORT 6 | not stated |
| P-42 | Every peak assigned, reference identified? | T-XRD 1 | Fig. 1(a), Fig. 3 |
| P-43 | Detection limit for absent phases/superlattice? | T-XRD 2 | "no superlattice", "no new peaks" |
| P-44 | Preferred orientation / particle statistics? | T-XRD 3 | DAC powder |
| P-45 | Angular calibration for lattice parameters? | T-XRD 4 | c-axis 12.32 Å; HP lattice parameters |
| P-46 | Refinement fit and model plausibility shown? | T-XRD 6 | Fig. 3(b,c), Fig. S1 |
| P-47 | Freezing static/bulk, not only probe-time effect? | CL-EXOTIC 1 | spin glass |
| P-48 | Signal from main phase, not clusters/secondary phase? | CL-EXOTIC 2 | "cluster" spin glass |
| P-49 | Disorder quantified? | CL-EXOTIC 4 | Mn disorder |
| P-50 | CDW claim: modulation shown? | CL-EXOTIC 7 | CDW suppressed (Fig. 1(b)) |
| P-51 | Order parameter that changes at transition? | CL-PHASE-TRANSITIONS 1 | structural; "electronic reconstruction" |
| P-52 | Transition or crossover? | CL-PHASE-TRANSITIONS 2 | Hall sign; c/a |
| P-53 | Critical exponent fit range and robustness? | CL-PHASE-TRANSITIONS 5 | zν′ |
| P-54 | Broadened transition: intrinsic or inhomogeneous? | CL-PHASE-TRANSITIONS 7 | broad SC transitions |
| P-55 | Growth route reported? | T-CRYSTAL-GROWTH 1 | refers to [37] |
| P-56 | Composition measured, not nominal? | T-CRYSTAL-GROWTH 5 / T-COMPOSITION 1 | x = 0.089 |
| P-57 | Homogeneity within crystal and batch? | T-CRYSTAL-GROWTH 6 | Mn distribution |
| P-58 | Which sample each measurement used? | T-CRYSTAL-GROWTH 8 | all figures |
| P-59 | Model form and parameter count justified? | T-MODEL-FITTING 1 | slowing-down, GL, EOS |
| P-60 | Correlated parameters? | T-MODEL-FITTING 2 | TSG/τ0/zν′; V0/B0/B0′ |
| P-61 | Residuals shown? | T-MODEL-FITTING 4 | Fig. 3(b,c) |
| P-62 | Fixed parameters disclosed? | T-MODEL-FITTING 6 | TSG fixed by extrapolation |
| P-63 | How fitted uncertainties obtained? | T-MODEL-FITTING 7 | EOS ± values |
| P-64 | Number of samples, best vs typical? | T-REPRODUCIBILITY 1 | DAC runs |
| P-65 | Independent preparations? | T-REPRODUCIBILITY 2 | crystals |
| P-66 | Comparison with other laboratories' values? | T-REPRODUCIBILITY 6 | pristine 2H-TaS2 from [8, 9, 11] |
| P-67 | Thermometer and calibration below 4 K? | T-CRYOGENICS 1 | 3He insert |
| P-68 | Sample vs sensor temperature in DAC? | T-CRYOGENICS 2 | DAC in 3He |
| P-69 | Thermometer magnetoresistance in field? | T-CRYOGENICS 6 | Hc2 data to 4 T |
| P-70 | From detector signal to moment, mounting? | T-MAGNETOMETRY 1 | ac susceptibility |
| P-71 | Normalisation and units? | T-MAGNETOMETRY 5 | χ′ in emu/(g Oe) |
| P-72 | Quantities from T-dependent curves defined? | T-MAGNETOMETRY 7 | Tf, TSG |

## Part B: Reference triage

The paper's 48 references were checked with `scripts/verify_citations.py` (identifiers found through Crossref bibliographic search). 45 records with a DOI or arXiv id: all `matches` (first author, year, and title where given). [21] carries two correction notices (doi:10.1038/s41563-020-0776-7, doi:10.1038/s41563-019-0553-7); it is background only. [34] (Abrikosov-Gor'kov, Sov. Phys. JETP 12, 1243 (1961)) has no DOI: not checked. [42] (Mydosh, book) not checked. [41] is the supplemental-material placeholder.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [9] Dong et al., Adv. Mater. 34, 2103168 (2022) | comparison/benchmark: pristine 2H-TaS2 high-pressure SC-I, SC-II at ~86 GPa, structural modification, Hall; basis of Fig. 4 inset and Fig. S3 | pp. 3, 7, 9, 10-12 | matches | none | high |
| [37] Li et al., J. Am. Chem. Soc. 148, 13644 (2026) | source of samples, composition, spin-glass ground state, ambient Hall sign, TEM 2H assignment | pp. 3-7 | matches | none | high |
| [11] Freitas et al., Phys. Rev. B 93, 184512 (2016) | comparison: pristine 2H-TaS2 Tc under pressure (low/intermediate range) | p. 3, p. 11 | matches | none | high |
| [8] Zhao et al., Phys. Rev. B 101, 134506 (2020) | comparison: pristine 2H-TaS2 under pressure | p. 3, p. 11 | matches | none | medium |
| [44] Kumar et al., Phys. Rev. B 102, 184414 (2020) | source of "typical range for cluster spin glass" | p. 7 | matches | none | medium |
| [40] Akahama & Kawamura, J. Appl. Phys. 100, 043516 (2006) | basis of pressure calibration | p. 5 | matches | none | medium |
| [34] Abrikosov & Gor'kov (1961) | theoretical basis of pair breaking | p. 3 | not checked (no identifier) | not checked | medium |
| [38] DIOPTAS, [39] GSAS-II, [48] Birch | method basis | pp. 5, 10 | matches | none | low |
| [31], [45]-[47] | electronic topological transition as possible scenario | p. 9 | matches | none | low |

Background, low priority: [1]-[7], [10], [12]-[33], [35], [36], [43]; all records match; [21] carries correction notices (background only); [42] not checked (book, no identifier).

### Incomplete or placeholder citations

- [41] "See Supplemental Material at http://link.aps.org/supplemental/xxxxxx" is a placeholder URL; the supplement was not supplied.

### Relevant work not cited

- K. E. Wagner et al., "Tuning the charge density wave and superconductivity in CuxTaS2", Phys. Rev. B 78, 104520 (2008), arXiv:0808.2147 (C-005). It reports how a nonmagnetic intercalant at similar concentrations changes Tc of 2H-TaS2 at ambient pressure, which is the natural control for separating magnetic pair breaking from intercalation disorder and charge transfer. A reader would expect it in the discussion of E-02.
