# Phase 1: Checklist and reference triage

Run in a single agent (no sub-agent tool was available in this session). Standard review; no user concerns.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:
- `physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper identifies the SC state by zero resistance and tunneling gaps and defines Tc, Tonset and Bc,∥.
- `physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): claim of a nematic (rotational-symmetry-breaking) state.
- `physics/condensed-matter/stm-sts.md` (T-STM-STS): planar tunneling spectra and zero-bias conductance read as DOS; the STM-specific items (tip, surface, band bending, scanner calibration) are dropped, the rest apply to a planar junction.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): four-probe Rxx used to locate SC, Tc, Tonset, Bc,∥.
- `physics/condensed-matter/van-der-waals-materials.md` (T-VAN-DER-WAALS): moiré trilayer device; twist angle, strain, homogeneity, dielectric environment.
- `physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): vector-magnet field at the sample and tilt compensation are central.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): ellipse fits give θN and η; linear fits give the slope anisotropy.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): the anisotropy rests on one device.
- `physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): temperature dependence of η down to 105 mK.
- `physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): lock-in dI/dV; anisotropies of 1–2% near the noise floor.

Cards considered and not selected: field-effect-devices (no transistor metrics are extracted; gating covered by van-der-waals item 8), phase-transitions (no transition order or critical exponents claimed; the onset of anisotropy at Tonset is covered by P-14), quantum-transport (no quantized or interference transport).

Techniques with no card: the phenomenological symmetry and Bogoliubov–de Gennes/Dynes modelling of in-plane-field response (no card; handled with ad hoc items P-35 and P-36).

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2–4 available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis (η extraction, ellipse fit, model code) described or available? | C-AVAILABILITY 2 | Figs. 2–5, Methods (missing) |
| P-3 | Do η and θN carry uncertainties, with a stated method? | C-UNCERTAINTY 1 | Figs. 2e, 3b, 3d, 4r |
| P-4 | Are uncertainties carried into derived quantities (θN from ellipse fit, slopes in Fig. 2h)? | C-UNCERTAINTY 2 | Figs. 2h, 4r |
| P-5 | Is the vector-magnet calibration described (tilt, B⊥ residual)? | C-UNCERTAINTY 3 | p. 6, Methods, ED Fig. 3 (missing) |
| P-6 | Is there a control in which the two-fold anisotropy should be absent, and is it shown absent? | C-CONTROLS 1 | Fig. 2d (B∥ = 0), Fig. 3b (T > Tonset) |
| P-7 | Was any blinding or pre-fixed analysis used? | C-CONTROLS 2 | whole paper |
| P-8 | Is each ordinary alternative (tilt residual, strain, inhomogeneity, normal-state nematicity, mirror-breaking orbital effects) tested by a measurement rather than argued? | C-CONTROLS 3 | pp. 6, 11–12, 13, 15 |
| P-9 | Are normalization and the η definition applied consistently, and is processing described? | C-PROCESSING 1 | Figs. 2d, 3a,c, 4b–q |
| P-10 | Are unprocessed G(V=0) values shown alongside normalized ones? | C-PROCESSING 2 | Figs. 2b,c,f vs 3a,c, 4 |
| P-11 | Do θN and η survive changes of fit function or angular range? | C-PROCESSING 3 | Fig. 4r |
| P-12 | Is the evidence for the tier-3 claims (intrinsic, multi-component, spontaneous symmetry breaking) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | Abstract, pp. 11–12 |
| P-13 | Does more than one independent kind of measurement support nematicity? | C-EVIDENCE 2 | whole paper |
| P-14 | Does each abstract/concluding statement match a specific result with the same scope? | C-EVIDENCE 3 | Abstract, p. 14–15 |
| P-15 | Are any values beyond established limits? | C-EVIDENCE 4 | — |
| P-16 | Same quantity, same value across text and figures (η, Tc, θN, B∥ of peak)? | C-CONSISTENCY 1 | pp. 6, 8, 11; Figs. 2–4 |
| P-17 | Can quoted numbers be recomputed (η = 13.3%, η ~ 7%, θN values)? | C-CONSISTENCY 2 | Figs. 2b, 4 |
| P-18 | Do figures show what the text says (Fig. 2a finite bias; Fig. 2e Bc,∥; Fig. 3d "fine features")? | C-CONSISTENCY 3 | Figs. 2a, 2e, 3d |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2b/2d/3a/3c at 0.7 T, 105–140 mK |
| P-20 | How many devices and runs; what is the unit of replication? | C-STATISTICS 1 | whole paper |
| P-21 | Are effect sizes compared with the noise floor? | C-STATISTICS 2 | Figs. 2d, 4 |
| P-22 | How were the gate voltages, fields and contact pairs shown chosen; are all data shown? | C-STATISTICS 3 | Fig. 4 |
| P-23 | Is the scatter consistent with measurement noise? | C-STATISTICS 4 | Figs. 2d, 3d, 4r |
| P-24 | Zero resistance within a stated resolution, and Tc / Tonset / Bc,∥ criteria stated? | CL-SUPERCONDUCTIVITY 1, 4 | Figs. 1d, 2e, 3b |
| P-25 | Response to field: are critical-field criteria stated and consistent between probes? | CL-SUPERCONDUCTIVITY 5 | Figs. 2e, 3d |
| P-26 | Is the anisotropy shown to arise spontaneously and not from strain, substrate, geometry or measurement setup? | CL-EXOTIC-GROUND-STATES 8 | pp. 11–12 |
| P-27 | Does the anisotropy belong to the bulk of the probed region and not a minority region or puddles? | CL-EXOTIC-GROUND-STATES 2 | Fig. 3d caption |
| P-28 | Is the measured quantity (planar-junction zero-bias dI/dV) justified as the sample DOS, including the role of the junction (Dynes broadening, probe)? | T-STM-STS 1 | pp. 3–5, 12 |
| P-29 | Are the junction's stability and independence from the measurement configuration shown (two contact pairs)? | T-STM-STS 2 (adapted to a planar junction) | Fig. 4r |
| P-30 | Are temperature and bias modulation amplitude stated, and are the ~0.1 meV features resolved? | T-STM-STS 5 | Figs. 1e, 2a |
| P-31 | Which contacts carry current/sense voltage for Rxx and for tunneling; excitation levels? | T-TRANSPORT 1, 6 | Figs. 1–4 |
| P-32 | Twist angle measured in the finished device, and its homogeneity and strain across the probed region? | T-VAN-DER-WAALS 2, 3 | not stated |
| P-33 | Is the dielectric/gating environment stated (single bottom gate, displacement field)? | T-VAN-DER-WAALS 8 | Fig. 1b |
| P-34 | How was the field at the sample determined, including remanence and tilt; field history? | T-SAMPLE-ENVIRONMENT 1, 2 | p. 6, ED Fig. 3 (missing) |
| P-35 | Are the ellipse-fit model and its parameter uncertainties stated and residuals shown? | T-MODEL-FITTING 1, 4, 7 | Fig. 4b–q |
| P-36 | Is the result reproduced in an independent device? | T-REPRODUCIBILITY-ACROSS-SAMPLES 1, 2 | whole paper |
| P-37 | Is the electron temperature in the device known at 105–300 mK? | T-CRYOGENICS-THERMOMETRY 3 | Figs. 2–4 |
| P-38 | Is the noise floor of the lock-in dI/dV stated and compared with 1–2% anisotropies? | T-LOW-NOISE-ELECTRONICS 4 | Fig. 4 |
| P-39 | Phenomenological model: are its assumptions (isotropic FS, uniform Dynes broadening, mirror symmetry, finite SOC) stated and tested against the device conditions? | ad hoc (benchmark: Sigrist & Ueda, Rev. Mod. Phys. 63, 239 (1991), ref. 1 of the paper; unverified judgement) | pp. 12–15 |
| P-40 | Does the model reproduce the observed shape and size of the anisotropy with parameters stated and constrained independently? | ad hoc (benchmark: Sigrist & Ueda 1991; unverified judgement) | Fig. 5, ED Figs. 4–5 (missing) |

Dropped card items: CL-SUPERCONDUCTIVITY 2, 3, 6 (shielding, thermodynamic signature, impurity phase: superconductivity of MATTG is not the claim and is established in the literature); CL-EXOTIC-GROUND-STATES 1, 3–7 (not about long-range magnetic/ferroic/density-wave order); T-STM-STS 3, 4, 6, 7, 8 (STM tip, surface, setpoint, band bending, scanner); T-TRANSPORT 2–5 (no resistivity conversion or Hall analysis claimed); T-VAN-DER-WAALS 1, 4–7 (layer number, bubbles, strain/doping separation, contacts, processing are not what any claim rests on beyond P-32/P-33); T-SAMPLE-ENVIRONMENT 3–5; T-MODEL-FITTING 2, 3, 5, 6, 8 (folded into P-35); T-REPRODUCIBILITY 3–7; T-CRYOGENICS 1, 2, 4–7; T-LOW-NOISE-ELECTRONICS 1–3, 5–8.

## Part B: Reference triage

Record checks: `scripts/verify_citations.py` was run on 54 references with a DOI or arXiv identifier (identifiers found through Crossref by bibliographic search; output kept in the run's scratch directory). Result: 54 matches. One notice: ref. 47 carries a correction (doi:10.1073/pnas.2507349122); its text could not be opened (publisher host not reachable from this session). Ref. 3 (book) and ref. 38 (JETP Lett., no DOI) were not checked. Ref. 8 is listed as 2025; the record's first-online year is 2024 (issue year 2025), not an error.

| Ref | Short citation | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| 36 | Park et al., Science 391, 79 (2026); preprint arXiv:2503.16410 | Main support for the nodal-gap interpretation (V-shape, linear-T, Volovik) and for the device platform | pp. 2, 3, 5 | matches | none found | high |
| 40 | Cao et al., Science 372, 264 (2021) | Comparison: rotational symmetry breaking in transport of MATBG, including rotation across the dome and orbital Zeeman | pp. 3, 11, 13 | matches | none found | high |
| 41 | Zhang et al., arXiv:2503.15767 (2025) | Background/comparison: nematicity in normal and SC states of a moiré flat band | p. 3 | matches | none found | high (bears directly on "not inherited from a normal-state nematic phase") |
| 47 | Wang et al., PNAS 120, e2307151120 (2023); preprint arXiv:2209.08204 | Sole support that heterostrain strongly affects DOS / Fermi surface (strain argument) | pp. 5, 12 | matches | correction (doi:10.1073/pnas.2507349122), content not read | high (carries a notice and a claim leans on it) |
| 46 | Vaglio et al., PRB 47, 15302 (1993) | Sole support for the inhomogeneity argument (anisotropy largest near Tc if inhomogeneous) | pp. 5, 12 | matches | none found | medium |
| 27 | Park et al., Nature 590, 249 (2021); preprint arXiv:2012.01434 | Background on MATTG SC; also the established source on displacement-field and mirror-symmetry dependence of MATTG, relevant to the mirror-symmetry assumption | p. 2 | matches | none found | medium |
| 37 | Kim et al., Nature 650, 592 (2026) | One of several supports for the double-V gap | p. 2 | matches | none found | medium |
| 33 | Kim et al., Nature 606, 494 (2022) | One of several supports for unconventional SC in TTG | p. 2 | matches | none found | low |
| 49, 50 | Dynes et al. 1984, 1978 | Basis of the Dynes broadening model | p. 12 | matches | none found | medium |
| 56 | Liu & Bernevig, PRB 111, L020502 (2025) | Theory: other nodal nematic triplet pairings in flat bands | p. 15 | matches | none found | low |
| 48 | Chakraborty & Fernandes, PRB 107, 195136 (2023) | Theory: strain pinning of Potts nematic | p. 12 | matches | none found | low |

Background, low priority (records match, no notices): refs. 1, 2, 4–7, 9–26, 28–35, 39, 42–45, 51–55. Not checked: ref. 3 (book, no identifier), ref. 38 (JETP Lett. 58, 457 (1993), no DOI).

### Incomplete or placeholder citations

- Methods and Extended Data Figs. 1–5 are cited throughout but absent from the PDF (not a citation error, but material the text depends on).
- No "[ref]" placeholders found. Ref. 46's printed entry is split across a page break in the PDF (cosmetic).

### Relevant work not cited

- No specific uncited source is asserted here as expected; in particular the review does not claim the paper omits a known measurement of normal-state anisotropy in MATTG beyond refs. 40 and 41, which it cites.
