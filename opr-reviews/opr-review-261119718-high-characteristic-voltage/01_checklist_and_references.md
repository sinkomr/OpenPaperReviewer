# Phase 1: Checklist and reference triage

Done in the main agent (no sub-agent tool was available in this session; see 07_verification.md).

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose "Applies when" line matches:

- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): resistance vs temperature and current-voltage characteristics are the main data.
- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): transition temperatures of film and junction and critical currents are assigned from resistance; items 1, 4 and 5 used.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): R and Iexc come from linear fits over a chosen window; IC(T) is extrapolated by a linear fit and compared with Eq. (2).
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): every junction result is from one device, and the headline compares it with earlier devices.
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): the IC(B) offset, the 90 vs 65 µA comparison and the "conservative" argument rest on the field at the sample, with and without a shield.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): the headline value is at 1.6 K; items 1 and 2 used.

Techniques with no card: Josephson-junction characterization as such (ICRN extraction, excess current, IC(B) patterns of planar junctions, Shapiro steps) and focused-ion-beam junction writing. Ad hoc items P-37 to P-41 cover them.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (fit windows, criteria, derivative smoothing) described well enough to repeat? | C-AVAILABILITY 2 | Secs. I, III-B |
| P-3 | Does each quantity have the same value everywhere (Tc 87 K vs Fig. 3a; junction transition 52(1) K vs Fig. 3b; plateau 3 Ω vs R 4.3–5 Ω; Iexc "below 5 percent")? | C-CONSISTENCY 1 | Abstract; Secs. III-A to III-C |
| P-4 | Can derived numbers be recomputed (ICR, Iexc/IC, γ, squares, hf/2e, fc)? | C-CONSISTENCY 2 | Secs. III-B to III-D |
| P-5 | Does each figure show what the text says (upturn in Fig. 3b; ICR in Fig. 4c)? | C-CONSISTENCY 3 | Figs. 3–6 |
| P-6 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 4a/6 |
| P-7 | Is there a comparison where the effect should be absent (unirradiated electrode; a lower- or higher-dose junction)? | C-CONTROLS 1 | Figs. 2, 3 |
| P-8 | Were steps taken against expectation shaping the data (choice of device shown)? | C-CONTROLS 2 | whole paper |
| P-9 | Is each ordinary alternative to the barrier/hopping interpretation tested by measurement? | C-CONTROLS 3 | Sec. III-B |
| P-10 | For tier-3 claims, is the evidence strong enough? | C-EVIDENCE 1 | none expected; see close-out |
| P-11 | Does more than one independent measurement support each headline claim? | C-EVIDENCE 2 | headline claims |
| P-12 | Does each conclusion match a specific result, stated no more strongly? | C-EVIDENCE 3 | Abstract; Sec. IV |
| P-13 | Does any value lie far beyond those reported by others, and is that accounted for? | C-EVIDENCE 4 | ICR 929 µV |
| P-14 | Is every processing step described? | C-PROCESSING 1 | dR/dT; fits |
| P-15 | Are unprocessed data shown for headline results? | C-PROCESSING 2 | Fig. 4a |
| P-16 | Do the features survive reasonable processing changes (fit window for R)? | C-PROCESSING 3 | Fig. 4b, 4c |
| P-17 | Is the number of independent devices stated? | C-STATISTICS 1 | whole paper |
| P-18 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | ICR, Iexc |
| P-19 | Are analysis choices (which device, which run) disclosed? | C-STATISTICS 3 | Figs. 4, 5 |
| P-20 | Is the scatter consistent with the measurement? | C-STATISTICS 4 | Figs. 4b, 5 |
| P-21 | Does each quantity carry an uncertainty? | C-UNCERTAINTY 1 | IC, R, ICR, Iexc |
| P-22 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | ICR |
| P-23 | Is calibration of each instrument described (voltage, temperature, field, microwave power)? | C-UNCERTAINTY 3 | Sec. II-C |
| P-24 | Which contacts carried current and sensed voltage; are contacts ohmic? | T-TRANSPORT 1 | Sec. II-C |
| P-25 | How was resistance converted to resistivity (geometry, thickness)? | T-TRANSPORT 2 | Fig. 2 |
| P-26 | What excitation was used, and is the result independent of it? | T-TRANSPORT 6 | Figs. 2, 3 (400 nA) |
| P-27 | Does resistance fall to zero within a stated resolution? | CL-SUPERCONDUCTIVITY 1 | Fig. 3b |
| P-28 | Which criterion defines each transition temperature, and do probes agree? | CL-SUPERCONDUCTIVITY 4 | Secs. III-A, III-B |
| P-29 | Is the criterion for the critical current stated? | CL-SUPERCONDUCTIVITY 5 | Sec. II-C |
| P-30 | Is the model form for each fit justified and the window shown not to matter? | T-MODEL-FITTING 1, 6 | R, Iexc fits; IC(T) extrapolation |
| P-31 | Are residuals or fit quality shown, and how are fit uncertainties obtained? | T-MODEL-FITTING 4, 7 | same |
| P-32 | How many devices were made and measured, and is the headline value typical or best? | T-REPRODUCIBILITY 1 | ICR 929 µV |
| P-33 | Does the paper state storage, ageing and time between fabrication and measurement, and whether properties change between runs? | T-REPRODUCIBILITY 4, 5 | Secs. II-B, III-C |
| P-34 | Was the remanent field measured or corrected, and are field histories between runs stated? | T-SAMPLE-ENVIRONMENT 1, 2 | Figs. 4, 5, 6 |
| P-35 | Is the comparison with other laboratories' values made with the same definitions? | T-REPRODUCIBILITY 6 | Sec. III-E |
| P-36 | Which thermometer gives the 1.6 K value, and is the sample at that temperature under bias? | T-CRYOGENICS 1, 2 | Fig. 4 |
| P-37 | Are IC and RN extracted in a way that is robust to the IV shape (for example an RCSJ fit including noise, as in [25]), and is the bias window for RN well above ICRN? | ad hoc; benchmark C-002 (Müller et al. 2019) | Secs. I, III-B |
| P-38 | Is the barrier's metallic or insulating character judged from the sign of dR/dT of the junction normal-state resistance, as in earlier He-FIB work? | ad hoc; benchmark C-001 (Cybart et al. 2015) | Secs. III-A, III-B |
| P-39 | Is a mechanism for IC(T) tested against a quantitative model (fit of IC(T) or R(T) to the proposed form), not only argued? | ad hoc; benchmark C-002 | Sec. III-B |
| P-40 | Is the Shapiro-step power dependence shown, and are half-integer steps looked for at several powers? | ad hoc; benchmark C-003 (Parachikunnumal et al. 2026) | Sec. III-D |
| P-41 | For a planar junction, is the IC(B) pattern compared with the expected planar (non-Fraunhofer) form and is the minimum floor explained? | ad hoc; benchmark C-002 | Sec. III-C |

Dropped card items: T-TRANSPORT 3–5 (Hall, carrier density, current uniformity in high-mobility samples: no Hall data); CL-SUPERCONDUCTIVITY 2, 3, 6 (shielding, heat capacity, phase identity: the paper does not claim a new superconductor); T-MODEL-FITTING 2, 3, 5, 8; T-REPRODUCIBILITY 2, 3, 7; T-SAMPLE-ENVIRONMENT 3, 4; T-CRYOGENICS 3–7 (no millikelvin, no thermometer in field claims).

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on 24 references with a DOI or arXiv identifier (found through Crossref and OpenAlex); all 24 match. No correction, expression of concern or retraction was reported on any record. Refs. [9] and [10] are books without identifiers (not checked).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [11] White et al., PRB 37, 3755 (1988) | source of a number: MIT "near 10 kΩ per square" (with [13]) | Sec. I; Sec. III-B | matches (doi:10.1103/PhysRevB.37.3755) | none | high |
| [13] Cybart et al., IEEE TAS 24 (2014) | source of the same number | Sec. I; Sec. III-B | matches (doi:10.1109/TASC.2014.2311400) | none | high |
| [12] Cybart et al., Nat. Nanotechnol. 10, 598 (2015) | basis of the method; first He-FIB junctions; comparison | Secs. I, III-E | matches (doi:10.1038/nnano.2015.76) | none | high |
| [25] Müller et al., PR Applied 11, 044082 (2019) | comparison: literature ICR values | Sec. III-E | matches (doi:10.1103/PhysRevApplied.11.044082) | none | high |
| [14] Cho et al., APL 113, 022604 (2018) | comparison; one of several supports for He-FIB technique | Secs. I, III-E | matches (doi:10.1063/1.5042105) | none | medium |
| [24] Parachikunnumal et al., APL 129, 012601 (2026) | supports the statement on Shapiro steps near fc; the same group's recent junctions (relevant to the earlier-value baseline) | Sec. III-D | matches (doi:10.1063/5.0319019) | none | medium |
| [21] Ambegaokar & Baratoff, PRL 10, 486 (1963) | theoretical basis: Eq. (2) | Sec. III-B | matches (doi:10.1103/PhysRevLett.10.486) | none | medium |
| [22] Ambegaokar & Halperin, PRL 22, 1364 (1969) | theoretical basis: γ | Sec. III-B | matches (doi:10.1103/PhysRevLett.22.1364) | none | medium |
| [23] Mott, Phil. Mag. 19, 835 (1969) | theoretical basis: variable-range hopping | Sec. III-B | matches (doi:10.1080/14786436908216338) | none | medium |
| [15], [26] | one of several supports; comparison | Secs. I, III-E | match | none | low |

Background, low priority: [1]–[8], [16]–[20]: records match (doi or arXiv:2511.19197 for [16]); [9], [10] books, not checked. None carries a notice.

### Incomplete or placeholder citations

- No placeholders. The earlier lab values "200 to 400 µV" (Abstract; Sec. III-B) carry no citation or data.
- The 1 nm barrier length (Sec. III-B) carries no citation.

### Relevant work not cited

- E. Y. Cho, H. Li, S. A. Cybart, "Direct-write ion beam irradiated Josephson junctions", arXiv:1906.10328 (2019) [C-004]: from the same laboratory, it takes the He-FIB barrier length to be 3 nm "based on our simulations", reports straggle of ~3 nm, and shows a 4 µm junction with temperature-independent R ≈ 5.6 Ω at the middle of the superconductor–insulator transition. A reader would expect it alongside the 1 nm length and the metal–insulator argument of Sec. III-B.
