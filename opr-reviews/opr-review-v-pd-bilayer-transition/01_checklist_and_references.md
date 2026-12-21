# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this run; see `07_verification.md`).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose `applies_when` matches:

- `physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): Tc from resistance, critical fields.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): four-probe resistance, sheet resistance, current dependence.
- `physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): sputtered epitaxial films, strain, thickness.
- `physics/condensed-matter/xrd.md` (T-XRD): lattice parameter c from V(002).
- `physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): transition width, inhomogeneity, scaling collapse in T*.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): GL/WHH, Arrhenius, U0(H), Cooper-limit fits.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one film per thickness, comparison of two films.
- `physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): measurements at 1.9–4 K in field.

Techniques in the paper with no card: thermally activated flux flow / vortex-creep analysis; proximity-effect modelling of S/N bilayers; fluctuation conductivity analysis. Ad hoc items below cover the first two.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | Data availability statement |
| P-2 | Is the analysis code available or the analysis described well enough to repeat? | C-AVAILABILITY 2 | III, S1–S8 |
| P-3 | Does each quantity have the same value wherever it appears? | C-CONSISTENCY 1 | Abstract, text, tables, supplement |
| P-4 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | ξ(0), D, ρ, AL widths, η, Tc0, c, ε0d |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 2–6 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3(a)/(b), 6(b) |
| P-7 | Is there a comparison in which the effect should be absent? | C-CONTROLS 1 | 122 Å film as reference; shift-only curves |
| P-8 | Were steps taken against expectation shaping the analysis? | C-CONTROLS 2 | Choice of fit windows, Href |
| P-9 | Is each ordinary alternative to the headline interpretations tested by measurement? | C-CONTROLS 3 | Vortex activation vs slope correlation vs current-driven depinning; cap vs V-layer Tc suppression |
| P-10 | Is evidence for tier-3 claims strong enough? | C-EVIDENCE 1 | No tier-3 claims identified |
| P-11 | Does more than one independent kind of measurement support each headline? | C-EVIDENCE 2 | All headlines rest on transport plus XRD |
| P-12 | Do conclusions match specific results, stated no more strongly? | C-EVIDENCE 3 | Abstract and Sec. V |
| P-13 | Are any values beyond established limits? | C-EVIDENCE 4 | Tc, Hc2 vs Pauli limit |
| P-14 | Is each processing step described? | C-PROCESSING 1 | Rn, interpolation, fit windows |
| P-15 | Is unprocessed data shown? | C-PROCESSING 2 | Figs. 3, 4(a), 5 |
| P-16 | Do features survive changes of processing parameters? | C-PROCESSING 3 | Interpolation (S4), window (S5), Href, criteria |
| P-17 | Is the number of independent samples stated? | C-STATISTICS 1 | Two superconducting films |
| P-18 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS 2 | Widths, U0, η |
| P-19 | Are analysis choices disclosed? | C-STATISTICS 3 | Href = 10 mT, window 0.2Rn |
| P-20 | Does scatter match the stated measurement? | C-STATISTICS 4 | Fig. 3(c), Fig. 4(b) |
| P-21 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | c, R□, U0, onset |
| P-22 | Are uncertainties propagated into derived quantities? | C-UNCERTAINTY 2 | ε0d, d*, η, Tc0 |
| P-23 | Is calibration described? | C-UNCERTAINTY 3 | Thermometer, XRD angle scale, geometry factors |
| P-24 | Is the resistance shown to fall to zero within a stated resolution? | CL-SUPERCONDUCTIVITY 1 | 3 mΩ floor, R/Rn ≈ 2 × 10⁻³ |
| P-25 | Which criterion defines each Tc and critical field? | CL-SUPERCONDUCTIVITY 4 | Table I, II; S3 |
| P-26 | Is the response to field and current characterized and criteria stated; is a resistive Hc2 compared with a thermodynamic one? | CL-SUPERCONDUCTIVITY 5 | III A, Fig. 5 |
| P-27 | Which contacts carried current, and are contacts ohmic? | T-TRANSPORT 1 | II, S1, S5 |
| P-28 | How was resistance converted to sheet resistance, and do sample and contacts meet the formula's assumptions? | T-TRANSPORT 2 | S1, Table II |
| P-29 | Is the current distribution uniform, and is the result independent of contact pair? | T-TRANSPORT 5 | Edge vs diagonal rows |
| P-30 | Does the result depend on excitation current? | T-TRANSPORT 6 | 1 mA vs 0.01–0.1 mA, Fig. 5 |
| P-31 | Are growth conditions given in full? | T-THIN-FILM-GROWTH 1 | II |
| P-32 | How was thickness determined, on these films? | T-THIN-FILM-GROWTH 2 | XRR, Table I |
| P-33 | Was composition (here hydrogen content) measured on the films reported? | T-THIN-FILM-GROWTH 4 | NRA on a 73 Å film |
| P-34 | Is the strain state measured with both in-plane and out-of-plane parameters? | T-THIN-FILM-GROWTH 5 | c only; in-plane not measured |
| P-35 | Is interface intermixing (V/Pd) measured? | T-THIN-FILM-GROWTH 6 | Proximity coupling, interface distortion |
| P-36 | Was the 2θ scale calibrated and specimen displacement accounted for? | T-XRD 4 | c values |
| P-37 | Is a thin-film epitaxy claim supported by more than a symmetric scan? | T-XRD 8 | Coherence claim |
| P-38 | Is the transition width shown to be intrinsic or from a spread of Tc? | CL-PHASE-TRANSITIONS 7 | III B, III D |
| P-39 | For a scaling collapse, is the range, fixing of parameters, and sensitivity stated? | CL-PHASE-TRANSITIONS 5 | T* collapse, S from H50 |
| P-40 | Is the transition a sharp transition or a crossover given dimensionality? | CL-PHASE-TRANSITIONS 2 | BKT, 2D fluctuations |
| P-41 | Is the model form justified and the parameter count matched to the data? | T-MODEL-FITTING 1 | Arrhenius, U* ln(H0/H), Eq. (7) |
| P-42 | Are correlations between fitted parameters reported? | T-MODEL-FITTING 2 | Tc–S covariance; U*–H0 |
| P-43 | Are residuals shown? | T-MODEL-FITTING 4 | GL vs WHH rms; Arrhenius fits |
| P-44 | How are competing models compared? | T-MODEL-FITTING 5 | GL vs WHH; log vs power-law U0(H) |
| P-45 | Which parameters were fixed and how do results change? | T-MODEL-FITTING 6 | Tc0 = 5.4 K, θD, NPd/NV, Href |
| P-46 | How were fitted uncertainties obtained? | T-MODEL-FITTING 7 | Tables I, II |
| P-47 | How many samples were made and measured, and is the headline from a typical one? | T-REPRODUCIBILITY 1 | Five films, two superconducting |
| P-48 | Are replicates independent preparations? | T-REPRODUCIBILITY 2 | One film per thickness |
| P-49 | Is the variation between samples related to measured sample properties? | T-REPRODUCIBILITY 3 | c, RRR, R□ |
| P-50 | Sample history and ageing between growth and measurement? | T-REPRODUCIBILITY 5 | Not stated |
| P-51 | Which thermometer and calibration? | T-CRYOGENICS 1 | PPMS |
| P-52 | Is the sample at the thermometer temperature? | T-CRYOGENICS 2 | Stabilized set points |
| P-53 | Is thermometer magnetoresistance handled in field? | T-CRYOGENICS 6 | Up to 0.6 T |
| P-54 | How long was settling after each change? | T-CRYOGENICS 7 | Not stated |
| P-55 | Does the activated-flux-flow analysis satisfy the small-drive condition, comparing the work done by the current over a hop with the barrier and with kBT? | ad hoc; benchmark Kes et al. 1989 [22] (C-012), not opened: unverified judgement | III C, S5 |
| P-56 | Is the proximity-effect coupling estimated independently (interface resistance, layer thickness vs coherence length) rather than only fitted? | ad hoc; benchmark Fominov and Feigel'man 2001 [17] (C-001), opened | IV, Eq. (7) |

Dropped card items: CL-SUPERCONDUCTIVITY 2, 3, 6 (the paper does not claim a new superconductor; V is a known superconductor and the Al wires and Pd cap have no transition in the range studied); T-TRANSPORT 3, 4 (no Hall data); T-THIN-FILM-GROWTH 3, 7, 8 (no in situ monitoring claims, no substrate signal, no ALD); T-XRD 1–3, 5–7 (no phase ID, intensity, broadening, refinement or phase fractions); CL-PHASE-TRANSITIONS 1, 3, 4, 6; T-MODEL-FITTING 3, 8; T-REPRODUCIBILITY 4, 6, 7; T-CRYOGENICS 3, 4, 5.

## Part B: Reference triage

The references with identifiers (49 of 55 main-text references; the remainder are books, a thesis and a Soviet journal article) were checked with `scripts/verify_citations.py` against Crossref on 2026-12-12. All 49 matched (first author, year and title), and none carried a correction or retraction notice. Not checked: [1] (Master's thesis, no identifier; the host serving Uppsala theses could not be reached), [6], [7], [44] (books), [49] (Sov. Phys. JETP 1985, no DOI found). [29] is the Supplemental Material, which is included.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] Backlund, Master's thesis (2025) | Sole support: series description, misfit 1.6%, c of thicker films, Laue oscillations (coherence), sample scatter 0.055 Å, NRA hydrogen absence | I, II, IV, Fig. 1(b), Table I | not checked | none found | high |
| [10] Ishizuka et al., PRB 61, R3823 (2000) | Source of a number: dTc/dP of V | I, IV, S8 | matches | none | high |
| [15] de Gennes, RMP 36, 225 (1964) | Theoretical basis of Eq. (7) Cooper limit | I, IV | matches | none | high |
| [17] Fominov and Feigel'man, PRB 63, 094518 (2001) | Theoretical basis: interface resistance reduces coupling | I, IV | matches | none | high |
| [50] Radebaugh and Keesom, Phys. Rev. 149, 209 (1966) | Source of a number: bulk Tc 5.4 K | IV | matches | none | high |
| [51] Bolef et al., PRB 3, 4100 (1971) | Source of numbers: C11, C12, bulk modulus | IV, S8 | matches | none | high |
| [41] Feigel'man, Geshkenbein, Larkin, Physica C 167, 177 (1990) | Theoretical basis: plastic creep, U0 = U* ln(H0/H) | III C, S5 | matches | none | high |
| [18] Finkel'stein, Physica B 197, 636 (1994) | Basis of disorder Tc-suppression estimate | I, IV, S8 | matches | none | medium |
| [28] WHH, Phys. Rev. 147, 295 (1966) | Basis of WHH form | III A, S3 | matches | none | medium |
| [16] Biagi, Kogan, Clem, PRB 32, 7165 (1985) | Departures from WHH in S/N multilayers | III A | matches | none | medium |
| [35] Caprara et al., PRB 84, 014514 (2011) | Tc-distribution interpretation of tails | III B | matches | none | medium |
| [42] Fisher, PRB 22, 1190 (1980) | 2D vortex lattice and dislocation energies | III C, S5 | matches | none | medium |
| [40] Blatter et al., RMP 66, 1125 (1994) | ε0 definition | III C, S5 | matches | none | medium |
| [22] Kes et al., SST 1, 242 (1989); [21] Palstra et al., PRL 61, 1662 (1988) | Basis of TAFF Eq. (4) | III C | matches | none | medium |
| [23] Bardeen and Stephen, Phys. Rev. 140, A1197 (1965) | Flux flow widening of upper half | III B | matches | none | medium |
| [43] Aslamazov and Larkin (1968); [44] Larkin and Varlamov (book) | AL term Eq. (6) | III D | [43] matches; [44] not checked | none | medium |
| [45] Beasley, Mooij, Orlando, PRL 42, 1165 (1979); [46] Halperin and Nelson (1979) | BKT estimate | III D, S6 | matches | none | medium |
| [9] Wei et al., Nano Lett. 16, 2714 (2016) | Comparison: Josephson tunneling in Au/V | I | matches | none | medium |
| [49] Fogel' et al., Sov. Phys. JETP 61, 529 (1985) | Comparison: surface layer in thick V films | III D | not checked | not checked | low |
| [52] Ravensburg et al., PRM 8, L081401 (2024) | Analogy: interface distortion in Fe | IV | matches | none | low |

Background, low priority, all records matching where checked: [2]–[5], [8], [11]–[14], [19], [20], [24]–[27], [30]–[34], [36]–[39], [47], [48], [53]–[55]; books [6], [7], [44] not checked.

Incomplete or placeholder citations: [29] reads "See Supplemental Material at [URL will be inserted by publisher]"; the material is appended to the PDF, so nothing is missing. No "[ref]" placeholders.

Relevant uncited work: none named. (No specific source was identified that a reader would expect and that could be checked in this run.)
