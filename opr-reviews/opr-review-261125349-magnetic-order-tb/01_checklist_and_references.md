# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this session).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): claim of magnetic order and a density wave.
- `physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): transition temperatures TN, TN′, TDW.
- `physics/condensed-matter/neutron-scattering.md` (T-NEUTRON-SCATTERING): NPD magnetic peaks.
- `physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): VSM χ(T), m(H), Curie–Weiss.
- `physics/condensed-matter/xrd.md` (T-XRD): phase identification, lattice parameters, phase fractions.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): R(T), TDW.
- `physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): polycrystalline synthesis, phase purity, composition.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): different batches for NPD and VSM; comparisons with other laboratories.

Techniques with no card: high-pressure oxygen annealing (a sample-preparation step; covered by T-CRYSTAL-GROWTH items 1 and 5); molecular-field spin-flop analysis (handled under T-MAGNETOMETRY 7 and judged from the paper's own equations). No ad hoc items were needed.

Not selected: T-HIGH-PRESSURE (no measurements under pressure; "high pressure" refers to the O2 anneal), CL-SUPERCONDUCTIVITY (the Pr 3.4 K anomaly is explicitly not claimed as superconductivity), T-SPECIFIC-HEAT (no heat capacity measured), T-COMPOSITION-ANALYSIS (no composition measurement reported; the absence is item P-51).

### Items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | OSF link p. 1 |
| P-2 | Is the analysis described in enough detail to repeat? | C-AVAILABILITY 2 | NPD peak fitting, CW fits, TDW |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | TN, TN′, HSF, TCW, µeff, TDW, weight fractions |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | HE, HA, HSF–P |
| P-5 | Is calibration described? | C-UNCERTAINTY 3 | PXRD angle scale, VSM |
| P-6 | Is there a control in which the effect should be absent? | C-CONTROLS 1 | unsubstituted La3Ni2O7; Gd/Pr samples; annealed samples |
| P-7 | Protection against expectation | C-CONTROLS 2 | whole paper |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | impurity origin of MO; spin glass; texture in field |
| P-9 | Every processing step described? | C-PROCESSING 1 | χ0 subtraction; Gaussian fits; dR/dT |
| P-10 | Unprocessed data available? | C-PROCESSING 2 | Figs. 4, 5 |
| P-11 | Robustness to processing choices | C-PROCESSING 3 | χ0 and CW fit ranges; TDW definition |
| P-12 | Evidence in proportion to claim | C-EVIDENCE 1 | LRO claim |
| P-13 | Independent lines of evidence | C-EVIDENCE 2 | χ, m(H), NPD for MO |
| P-14 | Conclusions matched to results | C-EVIDENCE 3 | abstract, conclusions |
| P-15 | Values beyond established limits | C-EVIDENCE 4 | µeff vs free ion |
| P-16 | Same quantity, same value throughout | C-CONSISTENCY 1 | volume change; TN values |
| P-17 | Derived numbers recomputable | C-CONSISTENCY 2 | mol%, Ln fractions, Eqs. 1–3, dG ratios |
| P-18 | Figures show what the text says | C-CONSISTENCY 3 | Figs. 5, 7, 8 |
| P-19 | Separate measurements show different data | C-CONSISTENCY 4 | Figs. 3, 4, 8 |
| P-20 | Sample size and unit of replication | C-STATISTICS 1 | one sample per composition |
| P-21 | Effect sizes with uncertainties | C-STATISTICS 2 | TDW shifts; θ differences |
| P-22 | Analysis choices disclosed | C-STATISTICS 3 | fit ranges, peak window 28.25–31.50° |
| P-23 | Scatter fits the measurement | C-STATISTICS 4 | Fig. 5(c,d) |
| P-24 | Long-range static order vs short-range or freezing | CL-EXOTIC-GROUND-STATES 1 | NPD widths; spin-glass alternative |
| P-25 | Order belongs to the main phase | CL-EXOTIC-GROUND-STATES 2 | impurity exclusion |
| P-26 | Disorder that mimics order | CL-EXOTIC-GROUND-STATES 4 | La/Ln site disorder |
| P-27 | Density wave: static long-range modulation shown? | CL-EXOTIC-GROUND-STATES 7 | TDW from R(T) only |
| P-28 | Order parameter couples to the transition | CL-PHASE-TRANSITIONS 1 | NPD area vs T |
| P-29 | Transition vs crossover | CL-PHASE-TRANSITIONS 2 | χ shoulder; NPD onset |
| P-30 | Bulk thermodynamic signature, volume fraction | CL-PHASE-TRANSITIONS 3 | no specific heat |
| P-31 | Broadened transitions and inhomogeneity | CL-PHASE-TRANSITIONS 7 | gradual NPD onset |
| P-32 | Magnetic origin of scattering shown | T-NEUTRON-SCATTERING 1 | T and field dependence |
| P-33 | Magnetic structure model with symmetry analysis | T-NEUTRON-SCATTERING 2 | "incommensurate" |
| P-34 | Ordered moment size | T-NEUTRON-SCATTERING 3 | not reported |
| P-35 | Absorption (Dy, Gd) and sample composition | T-NEUTRON-SCATTERING 4 | Dy is a strong absorber |
| P-36 | Spurious scattering and background | T-NEUTRON-SCATTERING 5 | extra peaks; cryomagnet |
| P-37 | Moment from detector signal; mounting | T-MAGNETOMETRY 1 | VSM |
| P-38 | Holder background | T-MAGNETOMETRY 2 | VSM |
| P-39 | Normalisation and units | T-MAGNETOMETRY 5 | emu/mol |
| P-40 | Quantities from χ(T): definitions, ranges, protocol | T-MAGNETOMETRY 7 | Table S1 |
| P-41 | Phase identification | T-XRD 1 | Fig. 1, secondary phase |
| P-42 | Detection limit for absent phases | T-XRD 2 | "below the detection limit of PXRD" |
| P-43 | Lattice parameters: angular calibration | T-XRD 4 | Fig. 2(b) |
| P-44 | Refinement quality and model plausibility | T-XRD 6 | Figs. 2, 5; Table 1 |
| P-45 | Quantitative phase analysis accuracy | T-XRD 7 | Fig. 2(d) |
| P-46 | Contacts and terminal configuration | T-TRANSPORT 1 | four-probe pellets |
| P-47 | Geometry and conversion to resistivity | T-TRANSPORT 2 | normalized R only |
| P-48 | Excitation level and heating | T-TRANSPORT 6 | 10 µA |
| P-49 | Growth route and conditions reported | T-CRYSTAL-GROWTH 1 | Sec. 2.1 |
| P-50 | Completeness of reaction | T-CRYSTAL-GROWTH 2 | NiO traces |
| P-51 | Measured vs nominal composition (incl. oxygen) | T-CRYSTAL-GROWTH 5 | oxygen content estimated |
| P-52 | Which sample each measurement was made on | T-CRYSTAL-GROWTH 8 | NPD vs VSM batches |
| P-53 | Number of samples and independent preparations | T-REPRODUCIBILITY 1–2 | one per composition |
| P-54 | Comparison with other laboratories | T-REPRODUCIBILITY 6 | Table 1 vs [14]; [43], [44] |

Dropped card items: CL-EXOTIC-GROUND-STATES 3, 5, 6, 8 (no spin liquid, ferroelectric, dielectric or nematic claims); CL-PHASE-TRANSITIONS 4–6 (no claim on order, exponents or quantum criticality); T-NEUTRON-SCATTERING 6–8 (no inelastic or SANS data); T-MAGNETOMETRY 3, 4, 6 (bulk paramagnetic moments far above contamination and detection limits; no screening fraction); T-XRD 3, 5, 8; T-TRANSPORT 3–5 (no Hall or MR); T-CRYSTAL-GROWTH 3, 4, 6, 7 (no flux or single crystals); T-REPRODUCIBILITY 3–5, 7.

## Part B: Reference triage

Record check: identifiers were found for every reference by Crossref bibliographic search (and by hand for refs. [15], [18], [20], [24], [59], [60], [65], [79], [80], [82], [83], [53]), then checked with `scripts/verify_citations.py` (84 references; 80 matched on the first run, the 4 reported mismatches were resolved by hand as below).

### High and medium priority

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [14] Wang et al., PRX 14, 011040 (2024) | source of the La3Ni2O7 numbers in Table 1 and of TDW; sample "synthesized in the same way" | Intro; Sec. 3.4 Table 1; Sec. 3.5 | matches (doi:10.1103/PhysRevX.14.011040) | none found | high |
| [24] Wang et al., Nature 634, 579 (2024) | sol-gel synthesis route; θ for La2PrNi2O7 and La2.7Pr0.3Ni2O7; Pr gives no MO | Sec. 2.1; Sec. 3.4; Sec. 4 | matches (doi:10.1038/s41586-024-07996-8) | none found | high |
| [30] Feng et al., PRB 110, L100507 (2024) | Nd: unaltered TDW, no MO; χ0 value | Intro; Sec. 3.2; abstract statement on Nd | matches (doi:10.1103/PhysRevB.110.L100507) | none found | high |
| [31] Li et al., Nature 649, 871 (2026) | Sm: θ = 164.2(5)°, SC under pressure, no MO | Intro; Sec. 3.4; Sec. 4 | matches (doi:10.1038/s41586-025-09954-4) | none found | high |
| [43] Jiao et al., J. Supercond. Nov. Magn. 38, 151 (2025) | prior Tb-substituted study: ~4.5 K χ maximum; annealing preserved anomalies | Intro; Secs. 3.3, 3.5, 3.6 | matches (doi:10.1007/s10948-025-06989-6) | none found | high |
| [44] Jiang et al., PRB 113, 094513 (2026) | prior Tb x = 0.3 study: ~4.5 K peak and ~12 K shoulder, spin-glass interpretation | Intro; Sec. 3.3 | matches (doi:10.1103/xspw-t9zm) | none found | high |
| [55] Hill, J. Phys. C 19, 673 (1986) | Tb2O3 (2.42 K) and Tb4O7 (7.85 K) ordering temperatures for impurity exclusion | Sec. 3.3 | matches (doi:10.1088/0022-3719/19/5/007) | none found | medium |
| [56] Bonrath et al., Phys. Kondens. Mater. 4, 382 (1966) | Dy2O3 ordering at 1.2 K | Sec. 3.3 | matches (doi:10.1007/BF02422756) | none found | medium |
| [34] Zhang et al., J. Solid State Chem. 355, 125757 (2026) | HPHT O2 annealing creates secondary La3Ni2O7 phases | Intro; Secs. 3.1, 3.6 | mismatch: title. Cited as "Damage of bilayer structure in La3Ni2O7−δ induced by high pO2 annealing"; record title "Strong oxidizing annealing of bilayer La3Ni2O7-δ results in suppression of superconductivity under high pressure" (venue, volume, article number, first author agree) | none found | medium |
| [32] Zhang, Greenblatt, Goodenough, JSSC 108, 402 (1994) | oxygen vacancies at inner apical site; χ0 | Intro; Secs. 3.2, 3.5 | matches | none found | medium |
| [53] Moon et al., Phys. Rev. 176, 722 (1968) | Er2O3 ordering 3.4 K | Sec. 3.2 | matches when looked up as doi:10.1103/PhysRev.176.722 (Crossref search first returned a 1967 J. Appl. Phys. abstract by the same authors) | none found | low |
| [58]–[61] spin-flop references | molecular-field equations (1)–(3) | Sec. 3.3 | match | none found | medium (standard textbook relations) |

### Background, low priority

[1]–[13], [15]–[23], [25]–[29], [33], [35]–[42], [45]–[52], [54], [57], [62]–[84]: records checked; all match except as follows.
- [20] Ko et al., Nature 638, 935 (2025) and [22] Liu et al., Nat. Mater. 24, 1221 (2025) carry correction notices (doi:10.1038/s41586-026-10335-8 and doi:10.1038/s41563-025-02394-5). They are background (thin-film superconductivity) and no claim of this paper leans on them.
- [33] arXiv:2501.15929: the script flagged "year" only because the reference gives no year; the record (2025) is consistent.
- [40] cited as "arXiv e-prints, pp.arXiv-2508 (2025)", an incomplete identifier; a matching work by the same first author is published as Nat. Commun. 17, 9267 (2026), doi:10.1038/s41467-026-75922-9, under a different title. Background.
- [50] npj Quantum Mater. 11, 1: record matches (online 2025, volume 2026).
- [26] and [66] are the same paper (Khasanov et al., Nat. Phys. 21, 430 (2025)), listed twice.

### Incomplete or placeholder citations

- [40] incomplete arXiv identifier (above).
- [26]/[66] duplicate entries.
- No "[ref]" placeholders found. All in-text numbers 1–84 have entries.

### Relevant work not cited

None named. The paper cites the two earlier Tb-substitution studies ([43], [44]) that a reader would expect.
