# Phase 1: Checklist and reference triage

Run note: no sub-agent tool was available in this session; Part A and Part B were written by the main agent.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique / method cards whose applies_when matches:

- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): resistance, mobility and carrier density are derived from transport data.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): measurements down to 1.2 K and claims based on a temperature dependence.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): Eq. 7 linear fit gives RS and ns/gamma; Bessel-series fit on He.
- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): lock-in in-phase/quadrature signals of a few uV with cross-talk subtraction.
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): claims rest on hysteresis between cooling and warming sweeps of Cc.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): three samples, one shown in detail.

Techniques with no card: the Sommer-Tanner capacitive-coupling (Corbino) method for surface-state electrons; electron-on-solid-substrate charging by thermionic emission; growth and annealing of solid rare-gas films. Ad hoc items below cover the first.

Cards considered and not selected: `vacuum-surfaces.md` (the paper makes no claim of a clean or contamination-free surface beyond saying no He gas was added; noted under P-24 instead), `phase-transitions.md` (crystallisation is noted but not claimed as a result).

### Items

| # | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2-5 available, and where? | C-AVAILABILITY 1 | All figures |
| P-2 | Is the analysis (Bessel-series model, Eq. 5 extraction, Eq. 7 fit) described in enough detail to repeat? | C-AVAILABILITY 2 | Secs. III, V |
| P-3 | Does each quantity have the same value wherever it appears (temperature ranges, ns, figure panels)? | C-CONSISTENCY 1 | Sec. III vs Fig. 2 caption; Sec. V |
| P-4 | Can derived numbers (ns from Eq. 2, C = 0.42 pF, V0 = 255 uV, mu = 94 m^2/Vs, vapour pressures) be recomputed from the values given? | C-CONSISTENCY 2 | Secs. III, V |
| P-5 | Does each figure show what the text says, with checkable axes? | C-CONSISTENCY 3 | Figs. 2-5 |
| P-6 | Is there a control in which the claimed effect should be absent (e.g. empty-cell or uncharged-neon signal)? | C-CONTROLS 1 | Secs. IV, V |
| P-7 | Are ordinary alternatives to the low-density interpretation tested by measurement (partial coverage, trapped/bulk charge, model failure, wrong vapour cross section)? | C-CONTROLS 3 | Secs. V, VI |
| P-8 | Is the evidence for the tier-3 claims (density 100x low; mobility 94 m^2/Vs) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Sec. V |
| P-9 | Is any headline supported by more than one independent kind of measurement? | C-EVIDENCE 2 | Abstract claims |
| P-10 | Does each conclusion in the abstract correspond to a body result stated no more strongly? | C-EVIDENCE 3 | Abstract, Sec. VI |
| P-11 | Does the mobility value lie far beyond earlier values, and does the paper account for it? | C-EVIDENCE 4 | Sec. V-VI |
| P-12 | Is each step from raw lock-in signal to R described (cross-talk subtraction, V0 choice, Eq. 5)? | C-PROCESSING 1 | Secs. III-V |
| P-13 | Is the unprocessed signal (before cross-talk subtraction) shown? | C-PROCESSING 2 | Figs. 2, 4 |
| P-14 | Do RS, ns/gamma, mu survive reasonable changes to V0/C, gamma, fit range and cross-talk? | C-PROCESSING 3 | Sec. V |
| P-15 | Is the number of independent samples stated, and is the one shown typical? | C-STATISTICS 1; T-REPRODUCIBILITY 1, 2 | Sec. V |
| P-16 | Are effect sizes given with uncertainties? | C-STATISTICS 2; C-UNCERTAINTY 1 | All quoted values |
| P-17 | Is the scatter in Fig. 5 inset consistent with the measurement noise? | C-STATISTICS 4 | Fig. 5 inset |
| P-18 | Are uncertainties from model inputs (as, b, gamma, C) propagated into ns and mu? | C-UNCERTAINTY 2 | Sec. V |
| P-19 | Are Cc, C0 and the gain chain calibrated and described? | C-UNCERTAINTY 3; T-LOW-NOISE 8 | Sec. II |
| P-20 | How is measured R converted to conductivity (geometric factor gamma), and does the neon sample meet the assumptions of the He-derived gamma? | T-TRANSPORT 2 | Secs. III, V |
| P-21 | Is linearity in excitation and independence of frequency shown? | T-TRANSPORT 6 | Secs. III, V |
| P-22 | Which thermometer, where, calibrated how; is the neon surface at that temperature? | T-CRYOGENICS 1, 2 | Secs. II, IV, V |
| P-23 | How long was the system left to settle at each temperature during the R(T) sweep and Cc sweeps? | T-CRYOGENICS 7; T-SAMPLE-ENV 3 | Secs. IV, V |
| P-24 | Are sweep direction, rate and the full thermal history stated for each data set, and is hysteresis shown vs rate? | T-SAMPLE-ENV 2, 3 | Sec. IV, Fig. 3 |
| P-25 | Is the Eq. 7 model justified, are fixed parameters (gamma, C, as, b) stated and varied, are residuals shown? | T-MODEL-FITTING 1, 4, 6 | Fig. 5 |
| P-26 | Are RS and ns/gamma independently determined by the fit, with uncertainties stated? | T-MODEL-FITTING 2, 7 | Fig. 5 inset |
| P-27 | Is the background/cross-talk at the reference frequency measured with the electrons absent, and why was the frequency chosen? | T-LOW-NOISE 2 | Secs. III, V |
| P-28 | Is the noise floor stated relative to the ~uV signals? | T-LOW-NOISE 4 | Figs. 2, 4 |
| P-29 | Is the lock-in phase reference stated and the out-of-phase component used? | T-LOW-NOISE 5 | Sec. V |
| P-30 | Are spreads between samples related to sample properties (thickness, anneal protocol)? | T-REPRODUCIBILITY 3, 4 | Sec. V |
| P-31 | Does the mobility comparison with earlier labs consider differences in method and assumed density? | T-REPRODUCIBILITY 6 | Secs. V-VI |
| P-32 | For the Sommer-Tanner method: is the lumped/distributed model appropriate given omega*R*C, and is the extracted R checked by fitting both in-phase and quadrature components? | ad hoc (benchmark: Iye, J. Low Temp. Phys. 40, 441 (1980), doi:10.1007/bf00119515; Mehrotra and Dahm, J. Low Temp. Phys. 67, 115 (1987), doi:10.1007/bf01070654) | Secs. II, V |
| P-33 | For the Sommer-Tanner method: is the electron density established independently of the transport fit (e.g. by screening, Hall or magnetoconductance)? | ad hoc (benchmark: Lea et al., Phys. Rev. B 55, 16280 (1997), doi:10.1103/physrevb.55.16280) | Sec. V |
| P-34 | For vapour-atom scattering: are the electron-atom cross section and wavefunction extent taken from an accepted source and is the formula valid in the regime? | ad hoc (benchmark: Saitoh, J. Phys. Soc. Jpn. 42, 201 (1977), doi:10.1143/jpsj.42.201) | Sec. V |

Ad hoc benchmarks are unverified judgement until checked in Phase 4/7.

Dropped card items: T-TRANSPORT 1, 3, 4, 5 (no galvanic contacts, no Hall data, no current-uniformity claim); T-CRYOGENICS 3, 5, 6 (no mK devices, no field); T-LOW-NOISE 7 (no harmonics); T-SAMPLE-ENV 1, 4, 5 (no field, strain or air exposure); T-MODEL-FITTING 5, 8; T-REPRODUCIBILITY 5, 7; C-CONTROLS 2 (no blinding expected in this kind of study; noted only); C-STATISTICS 3.

No user concerns (standard review).

## Part B: Reference triage

Record check: `scripts/verify_citations.py` was run on 34 references with DOIs or arXiv identifiers (found through the Crossref API). All 34 resolved and first author and year agree; volume and page compared by hand below. No correction or retraction notices were reported.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [25] Saitoh, JPSJ 42, 201 (1977) | Basis of a method: vapour-atom mobility formula; source of He numbers (b, A, Q) | Sec. III, Sec. V | matches | none | high |
| [29] Ebner and Punyanitya, PRA 19, 856 (1979) | Source of a number: e-Ne scattering length as = 0.38 A, which sets A and hence ns/gamma and mu | Sec. V | matches (title "Density-functional theory of simple classical fluids. II. Localized excess electron states") | none | high |
| [30] NIST WebBook, neon | Source of numbers: Antoine coefficients for Ne vapour pressure | Sec. V Eq. 6 | not checked by script (URL only); opened in Phase 4 | none | high |
| [14] Kajita, Surf. Sci. 142, 86 (1984) | Basis of a method (Matthiessen decomposition, "Following Ref. [14]"); comparison (earlier mobility on Ne) | Secs. I, V | matches | none | high |
| [17] Iye, JLTP 40, 441 (1980) | Basis of a method: lumped-element circuit | Sec. II | matches | none | medium |
| [19] Kovdrya et al., JLTP 91, 371 (1993) | Basis of a method: Bessel-series solution | Sec. III | matches | none | medium |
| [23] Sokolov, Rino, Studart, PRB 51, 11068 (1995) | Theoretical basis for T-dependent roughness scattering | Secs. I, VI | matches | none | medium |
| [7] Troyanovskii and Khaikin, Sov. Phys. JETP 54, 214 (1981) | Comparison (prior mobility; mu ~ T^-1) | Secs. I, V, VI | not checked (no identifier found) | unknown | medium |
| [21], [22], [37] | Comparison: prior mobility <= 10 m^2/Vs on solid substrates | Secs. I, VI | match | none | medium |
| [28] Acocella et al., PRB 61, 8753 (2000) | Source of a number: Delta rho/rho ~ 3e-2 for solid Ne 1.4-20 K | Sec. IV | matches | none | medium |
| [27] Harris-Lowe and Smee, PRA 2, 158 (1970) | Source of a number: He density variation | Sec. IV | mismatch: author printed "Harris-Lower" (record: Harris-Lowe) | none | low |
| [8] Kanai, Jin, Guo, PRL 132 (2024) | Background | Sec. I | mismatch: article number printed 025603, record 250603 | none | low |
| [33] Kono, Albrecht, Leiderer, JLTP (1991), p. 423 | Background (He gas to cool electrons) | Sec. VI | mismatch: volume printed 83, record 85 | none | low |

Background, low priority, records match unless noted: [1], [2] (year 2024 issue; online 2023), [4], [5], [9], [10], [11], [12], [13], [15], [16], [18], [20], [24], [26], [31], [32], [34], [35], [36], [38], [39]. Not checked (no identifier found): [3], [6], [7]. Mismatches: [8], [27], [33] as above.

### Incomplete or placeholder citations

- [3] author list contains "W. C. S." and "J. D" (apparently truncated names).
- [9] second author printed "S. X." (apparently truncated name).
- [30] is a bare URL with no title or access date.
- [35] author field formatting ("Classe, J. and Eschenr oder, K. and Weiss, G."); record is Classen, Eschenroeder, Weiss.
- Ref [34] (Shikin and Monarkha) has its year split across columns ("(1974)" on p. 9); not an error of content.

### Relevant work not cited

None named with confidence. (A source for the electron-neon scattering length from electron-swarm or beam experiments would be expected beside the density-functional paper [29]; this is checked in Phase 4/5 rather than asserted here.)
