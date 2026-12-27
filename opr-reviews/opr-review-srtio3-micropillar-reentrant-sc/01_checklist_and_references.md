# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run; see `07_verification.md`).

## Part A: Checklist

### Cards selected

Core (always): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose "Applies when" line matches:

| Card id | Path | Why it applies |
|---|---|---|
| CL-SUPERCONDUCTIVITY | `references/checklists/physics/condensed-matter/superconductivity.md` | Claims a higher and lower Tc and enhanced/suppressed superconductivity from diamagnetic shielding. |
| CL-PHASE-TRANSITIONS | `references/checklists/physics/condensed-matter/phase-transitions.md` | Assigns transition temperatures; argues about proximity to a ferroelectric quantum critical point; claims a domain (ferroelastic) reorientation. |
| T-MAGNETIC-IMAGING | `references/checklists/physics/condensed-matter/magnetic-imaging.md` | Scanning SQUID susceptometry is the measurement. |
| T-SAMPLE-ENVIRONMENT | `references/checklists/physics/methods/sample-environment.md` | Claims rest on the stress/strain at the sample, applied with a home-built cantilever "strain device". |
| T-CRYOGENICS-THERMOMETRY | `references/checklists/physics/methods/cryogenics-thermometry.md` | Dilution-refrigerator data; Tc values; sample in mechanical contact with the SQUID chip, pulse tube switched off. |
| T-REPRODUCIBILITY-ACROSS-SAMPLES | `references/checklists/physics/methods/reproducibility-across-samples.md` | All results come from one SrTiO3 pillar and one Ti pillar. |
| T-LOW-NOISE-ELECTRONICS | `references/checklists/physics/methods/low-noise-electronics.md` | AC susceptibility by mutual inductance (lock-in style detection); near-Tc signals magnified x90–x200 are close to the noise floor. |

Considered and not selected: T-HIGH-PRESSURE (no pressure cell; uniaxial stress is covered by T-SAMPLE-ENVIRONMENT item 4); CL-EXOTIC-GROUND-STATES (the paper explicitly does not claim ferroelectric order); T-ELECTRON-MICROSCOPY (SEM is used only for morphology, "no deformation", not for structure; covered ad hoc below); T-MAGNETOMETRY (bulk SQUID/VSM magnetometry, not used); T-SCANNING-PROBE (no AFM-type data).

Techniques used with no card: focused-ion-beam micropillar fabrication and micropillar compression (micromechanics). Ad hoc items below.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability, p. 12 |
| P-2 | Is the analysis (extraction of extrema, zero reference) described well enough to repeat? | C-AVAILABILITY 2 / C-PROCESSING 1 | Fig. 4a, p. 7 |
| P-3 | Does each quantity have the same value wherever it appears (suppression %, enhancement %, Tc)? | C-CONSISTENCY 1 | pp. 6–8, Fig. 4 caption |
| P-4 | Can derived numbers (percentages, strain) be recomputed from the values given? | C-CONSISTENCY 2 | pp. 5–8 |
| P-5 | Does each figure show what the text says (Fig. 2, 3, 4a, S1)? | C-CONSISTENCY 3 | Figs. 2–4, S1 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 2, Fig. 3 panels |
| P-7 | Is there a control in which the claimed effect should be absent, and is it absent there? | C-CONTROLS 1 | Ti pillar, Fig. 3 |
| P-8 | Were steps taken against expectation shaping the data (ordering, choice of representative curves)? | C-CONTROLS 2 | Fig. 2 (one curve per T) |
| P-9 | Is each ordinary alternative to the domain-reorientation interpretation tested by a measurement? | C-CONTROLS 3 | pp. 9–10 |
| P-10 | Is the evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | domain reorientation, QC-model support, reconciliation |
| P-11 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | all headline claims |
| P-12 | Does each conclusion correspond to a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract, summary |
| P-13 | Does any value lie beyond established limits (e.g. susceptibility gain beyond the geometric Meissner limit)? | C-EVIDENCE 4 | 400% enhancement at 13 mK |
| P-14 | Is unprocessed data shown alongside processed values? | C-PROCESSING 2 | Fig. 2 vs Fig. 4a |
| P-15 | Do features survive reasonable processing choices (choice of "local maximum" etc.)? | C-PROCESSING 3 | Fig. 4a |
| P-16 | Is the number of independent samples stated? | C-STATISTICS 1 | one pillar each |
| P-17 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | all quantities |
| P-18 | Are analysis choices (which curves shown, which runs) disclosed? | C-STATISTICS 3 | "compressed many times" |
| P-19 | Is the scatter consistent with the measurement noise? | C-STATISTICS 4 | Fig. 2 instability |
| P-20 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | stress, Tc, % changes |
| P-21 | Are uncertainties carried into derived quantities (stress from force/area, strain)? | C-UNCERTAINTY 2 | p. 5 |
| P-22 | Is the calibration of each instrument described (cantilever, SQUID susceptibility scale, thermometer)? | C-UNCERTAINTY 3 | p. 5 |
| P-23 | Is shielding expressed as a volume fraction with stated geometry and field? | CL-SUPERCONDUCTIVITY 2 | Fig. 2, 4a |
| P-24 | Which criterion defines each Tc and do probes agree? | CL-SUPERCONDUCTIVITY 4 | Tc ≈ 380, 250, >405 mK |
| P-25 | Does the paper show the claimed phase (the pillar), not surrounding material, carries the signal? | CL-SUPERCONDUCTIVITY 6 | pillar vs base |
| P-26 | Is the order parameter of the claimed transition (here: domain orientation) measured directly? | CL-PHASE-TRANSITIONS 1 | domain reorientation |
| P-27 | Is the hysteresis expected of a first-order/ferroelastic switching shown and attributed to the sample? | CL-PHASE-TRANSITIONS 4 | loading/unloading |
| P-28 | Is inhomogeneity (strain gradients, partial domain states) considered for broadened behaviour? | CL-PHASE-TRANSITIONS 7 | unstable region |
| P-29 | Are sensor-to-sample distance and the region contributing to the signal established? | T-MAGNETIC-IMAGING 1 | contact geometry |
| P-30 | How is the susceptibility signal calibrated and what does it represent? | T-MAGNETIC-IMAGING 2 | Φ0/A units |
| P-31 | Does the paper show the probe (contact, field coil current) does not change the state it reports? | T-MAGNETIC-IMAGING 7 | contact heating |
| P-32 | How was the strain in the sample determined, as distinct from the applied displacement; how were zero and uniformity established? | T-SAMPLE-ENVIRONMENT 4 | stress calibration, ~0.1% |
| P-33 | Are both sweep directions (load and unload) shown and hysteresis discussed? | T-SAMPLE-ENVIRONMENT 3 | Fig. 2 |
| P-34 | Is the sample at the thermometer's temperature during the measurement (contact with SQUID chip, pulse tube off)? | T-CRYOGENICS-THERMOMETRY 2 | p. 5 |
| P-35 | What thermometer and calibration give the quoted temperatures? | T-CRYOGENICS-THERMOMETRY 1 | Fig. 2 labels |
| P-36 | How long was allowed for equilibrium after each change? | T-CRYOGENICS-THERMOMETRY 7 | ~3 min window |
| P-37 | How many samples were made/measured/showed the effect? | T-REPRODUCIBILITY 1 | one STO pillar |
| P-38 | Do replicates come from independent preparations? | T-REPRODUCIBILITY 2 | none |
| P-39 | Does the sample change with repeated measurement (cycling)? | T-REPRODUCIBILITY 5 | "compressed many times" |
| P-40 | When comparing with other labs' results, are sample/condition differences stated? | T-REPRODUCIBILITY 6 | Pfeiffer, Herrera comparison |
| P-41 | Which lock-in output (X, Y, R) is plotted and what is the out-of-phase signal? | T-LOW-NOISE-ELECTRONICS 5 | Fig. 2 |
| P-42 | Is the noise floor compared with the signals near Tc? | T-LOW-NOISE-ELECTRONICS 4 | 405 mK panel, x200 |
| P-43 | Is the crystallographic orientation of the pillar axis stated (required for any c-axis argument)? | ad hoc (micropillar compression practice) [benchmark: Uchic et al., Science 305, 986 (2004), ref. 45 of the paper] — unverified judgement | p. 3–4 |
| P-44 | Is the FIB-damaged surface layer (ion implantation, amorphization) considered for a 6 μm pillar, and its effect on superconductivity/strain? | ad hoc [benchmark: Giannuzzi & Stevie, Micron 30, 197 (1999), ref. 85 of the paper] — unverified judgement | p. 3–4 |
| P-45 | Is pillar alignment / contact flatness (misalignment, bending, stress concentration at the top) addressed for the stress calculation? | ad hoc [benchmark: Uchic et al. 2004, ref. 45] — unverified judgement | p. 5 |
| P-46 | Is load–unload elasticity shown directly (stress–strain or displacement data, not only post-mortem SEM)? | ad hoc [benchmark: Li et al., PNAS 118, e2025255118 (2021), ref. 72] — unverified judgement | Fig. 1b |

Card items dropped as not applicable: CL-SUPERCONDUCTIVITY 1 (zero resistance), 3 (thermodynamic signature), 5 (field/current response) — the paper does not claim a new superconductor, and superconductivity of Nb:SrTiO3 is established; these are noted only where they bear on Tc definition. CL-PHASE-TRANSITIONS 2, 5, 6 (no critical-exponent or quantum-critical scaling claims from data). T-MAGNETIC-IMAGING 3–6 (no reconstructions, no electron/Kerr/X-ray imaging). T-SAMPLE-ENVIRONMENT 1, 2, 5 (no applied DC field, no FC/ZFC, vacuum environment). T-CRYOGENICS-THERMOMETRY 3–6 (no electrical device, no field). T-REPRODUCIBILITY 3, 4, 7. T-LOW-NOISE-ELECTRONICS 1–3, 6–8 (no detail given; folded into P-41/P-42 and P-22).

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` after finding DOIs through Crossref bibliographic search (90 identifiers; 86 matched on the first pass; the three mismatches were wrong DOIs from the search, corrected by re-search to records that match: [53] doi:10.1016/0038-1098(70)90725-8, [63] doi:10.1039/c9nh00188c, [86] doi:10.1088/0022-3727/40/3/028; [40] arXiv:1801.08121 matches apart from the year, which the reference does not give). [70] (DOI 10.2314/IWPMA_31) resolves to a TIB library record; [75] matches OSTI record doi:10.2172/918300.

Notices: Crossref lists an **Erratum** to [4] (Phys. Rev. Lett. 117, 219901 (2016), doi:10.1103/PhysRevLett.117.219901). No retraction or expression of concern found on any record.

| Ref | Short citation | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| [4] | Edge et al., PRL 115, 247002 (2015) | Theoretical basis: QC model; "strict prediction" that tuning away from QCP suppresses SC; c-axis compressive strain reduces coupling | pp. 2, 9, 12 | matches | Erratum PRL 117, 219901 (2016) | high |
| [11] | Dunnett et al., PRB 97, 144506 (2018) | Theoretical basis: strain dependence of soft-mode SC (c-axis compression vs tension) | pp. 2, 9 | matches | none | high |
| [37] | Herrera & Sochnikov, JSNM 33, 191 (2020) | Source of carrier concentration 6.4×10^19 cm^-3; prior uniaxial compression result on the same material | pp. 2, 4, 10, 11 | matches | none | high |
| [39] | Pfeiffer & Schooley, JLTP 2, 333 (1970) | Comparison: prior stress experiments; enhancement/suppression; Pfeiffer's view on domain switching; samples HR33, Nb20 | pp. 2, 10, 11 | matches | none | high |
| [42] | Pfeiffer & Schooley, PRL 19, 783 (1967) | Comparison: suppression under stress | p. 2 | matches | none | medium |
| [41] | Hameed et al., Nat. Mater. 21, 54 (2022) | Comparison: cited as compression enhancing Tc | p. 2 | matches | none | medium |
| [65] | Müller et al., SSC 8, 549 (1970) | Basis: domains align under dozens of MPa; small samples monodomain; 0.3 mm vs mm thick | pp. 9, 11 | matches | none | high |
| [66] | Chang, JAP 43, 3591 (1972) | Basis: domains align with c-axis perpendicular to stress | p. 9 | matches | none | high |
| [72] | Li et al., PNAS 118, e2025255118 (2021) | Basis: micropillar domain alignment parallel to axis, reorienting under compression | p. 9 | matches | none | high |
| [91] | Uwe & Sakudo, PRB 13, 271 (1976) | Source of number: ~100 MPa induces ferroelectricity | p. 12 | matches | none | medium |
| [64] | Kityk et al., PRB 61, 946 (2000) | Support: domains mobile at low temperatures | p. 9 | matches | none | medium |
| [59] | Kalisky et al., Nat. Mater. 12, 1091 (2013) | Support: domains mobile at low T | p. 9 | matches | none | low |
| [54] | Lytle, JAP 35, 2212 (1964) | Source of number: c/a = 1.00056 | p. 8 | matches | none | low |
| [52], [53] | Wang et al. JACerS (2026); Rehwald SSC (1970) | Source of number: Young's modulus ~100 GPa | p. 5 | matches | none | medium |
| [73], [74] | Wang et al. APL (2013); Lu et al. SSC (2014) | Source of number: Poisson's ratio 0.24 | p. 9 | matches | none | low |
| [75], [76] | Kerley (2003); Dewaele et al. PRB (2015) | Source: Ti α–ω transition ~10 GPa | p. 10 | matches | none | low |
| [77] | Thiemann et al., PRB 97, 214516 (2018) | Ti is a conventional BCS superconductor | p. 10 | matches | none | low |
| [78] | Gao et al., Nat. Commun. 5, 3801 (2014) | Support: PZT domains pinned at interface, mobile near free surfaces | p. 10 | matches | none | medium |
| [79] | El-Awady et al., JMPS 57, 32 (2009) | Cited with [78] for PZT domain mobility near free surfaces | p. 10 | matches | none | medium (possible misplacement) |
| [80], [81] | Weinberger & Cai (2008); Nix & Lee (2011) | Support: surface dislocation mechanisms in micropillar plasticity | p. 10 | matches | none | low |
| [45] | Uchic et al., Science 305, 986 (2004) | Method basis: micropillars (cited for "superelastic microstructure known as a micropillar") | p. 3 | matches | none | low |
| [47] | Bedard et al., AIP Adv. 15, 035112 (2025) | Method basis: scanner | p. 4 | matches | none | low |
| [24] | Koonce et al., Phys. Rev. 163, 380 (1967) | Comparison: "typical" Tc ~380 mK | p. 7 | matches | none | low |
| [17], [36] | Franklin et al. PRB (2021); Herrera et al. PRM (2019) | Comparison: tensile strain enhances Tc | p. 2 | matches | none | medium |
| [38], [40] | Coak et al. PRB (2019); Rowley et al. arXiv:1801.08121 | Comparison: hydrostatic pressure suppresses Tc | p. 2 | matches | none | low |

Background, low priority (records checked; all match unless noted): [1]–[3], [5]–[10], [12]–[16], [18]–[23], [25]–[35], [43], [44], [46], [48]–[51], [55]–[58], [60]–[63], [67]–[71], [82]–[90], [92]. None carries a notice.

### Incomplete or placeholder citations

- [2] and [25] are the same work (Ngai, PRL 32, 215 (1974)), listed twice.
- [79] (El-Awady et al., dislocation "weakest-link" plasticity of micropillars) is cited together with [78] for "domains ... remaining mobile near free surfaces" in PbZrxTi1-xO3 films; from its title it concerns dislocation plasticity, not ferroelectric domains, and it may belong with [80,81]. To be checked in Phase 4.
- Text p. 7 refers to "Fig. 1" for the local minimum of the susceptibility amplitude; Fig. 2 is meant.
- No citation placeholders.

### Relevant work not cited

- Measurements of the London penetration depth / superfluid density of Nb-doped SrTiO3 would be expected, because the size of a superfluid-density-driven change in the diamagnetic signal of a 6 μm pillar depends on λ relative to the pillar radius. A specific source (e.g. Collignon et al., PRB 96, 224506 (2017), on lower critical field and superfluid density of Nb:SrTiO3) is named here from recollection and is **not verified** in this run; it is not used as a basis for any verdict.
