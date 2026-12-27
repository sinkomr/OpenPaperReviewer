# Phase 1: Checklist and reference triage

This phase was done in the main agent (no sub-agent tool was available in this run; see `07_verification.md`).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper reports and compares Tc values from resistance under illumination and field.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): four-probe R–T and I–V are the main data.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): every headline claim rests on a transition temperature measured while optical power is deposited on the sample; the card's item on sensor vs sample temperature is the central question.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one film per thickness, single sweeps; history-dependent light effects.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): PLD growth, thickness, strain, oxygen content.
- `references/checklists/physics/condensed-matter/xrd.md` (T-XRD): phase identification, c-axis parameter, orientation fraction.
- `references/checklists/physics/condensed-matter/electron-microscopy.md` (T-ELECTRON-MICROSCOPY): TEM/STEM for thickness and crystalline quality.
- `references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): the paper presents a "superconducting phase diagram" with "domes" and discusses transition broadening.

Techniques without a card: optical illumination of a cryogenic sample with a CW visible laser (power calibration, absorbed power, heating). Items for it are added below as `ad hoc`. The "Laser characterization" card was considered and not selected: the paper makes no claim about a laser's own properties.

### Dropped card items

- C-CONTROLS 2 (blinding/randomisation) kept only as a note on measurement ordering (P-6); formal blinding is not standard in this field.
- CL-SUPERCONDUCTIVITY 2 and 3 (magnetisation, heat capacity): YBCO's superconductivity is not in question; the claims are about shifts of the resistive transition. Kept as a note in P-9 only.
- T-TRANSPORT 3, 4, 5 (Hall, carrier density, current uniformity in high-mobility samples): no Hall data.
- T-CRYOGENICS-THERMOMETRY 3, 4, 5 (electron temperature in mK devices, thermometer self-heating, RF heating): measurements are at 40–300 K.
- T-REPRODUCIBILITY-ACROSS-SAMPLES 6, 7 (interlaboratory comparison, round robin).
- T-THIN-FILM-GROWTH 3, 6, 8 (RHEED, interface abruptness, ALD).
- T-XRD 3, 5, 6 (preferred orientation for powders, size/strain broadening, refinement).
- T-ELECTRON-MICROSCOPY 2, 3, 4, 6 (dose, image simulation, diffraction, SEM).
- CL-PHASE-TRANSITIONS 1, 3, 4, 5, 6 (order parameter, thermodynamics, order, exponents, QCP): the "phase diagram" is a plot of a resistive Tc against a drive parameter; no new phase is claimed.

### Checklist

| Id | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2–5 available, beyond "upon reasonable request"? | C-AVAILABILITY 1 | Data statement, p. 12 |
| P-2 | Is the analysis (Tc criteria, Rn temperature, derivative smoothing) described well enough to repeat? | C-AVAILABILITY 2; C-PROCESSING 1 | Figs. 1g, 2d, 2g, 3c, 4 |
| P-3 | Does each Tc and Rn value carry an uncertainty, and is the laser power density calibration described (Fig. S2)? | C-UNCERTAINTY 1, 3 | Figs. 2–3, Fig. S2 |
| P-4 | Is there a control in which the claimed photo-effect should be absent (e.g., heater-only shift of equal power, light blocked but laser on, repeated dark sweep)? | C-CONTROLS 1 | Figs. 2–4 |
| P-5 | Is each ordinary alternative (bolometric heating / sample–thermometer offset; irreversible oxygen change; sample history; contact heating) tested by a measurement rather than argued? | C-CONTROLS 3 | Mechanism, p. 10–11 |
| P-6 | Is the order of the power/wavelength steps disclosed, and could ordering or drift produce the non-monotonic shape? | C-CONTROLS 2; C-STATISTICS 3 | Figs. 2g, 3c |
| P-7 | Does more than one independent kind of measurement support the double dome? | C-EVIDENCE 2 | H-1 |
| P-8 | Do abstract and summary statements ("key insights", "genuine nonequilibrium dynamics", "thickness-tunable") correspond to results stated no more strongly? | C-EVIDENCE 3 | Abstract, p. 10–11 |
| P-9 | Is each Tc criterion stated, with transition width, and are values consistent across figures and text? | CL-SUPERCONDUCTIVITY 4; C-CONSISTENCY 1 | Figs. 1g, 2, 3, text |
| P-10 | Does the transition respond to field as expected, is the field orientation stated, and is a dark in-field reference shown? | CL-SUPERCONDUCTIVITY 5; T-SAMPLE-ENVIRONMENT (not selected; field orientation only) | Fig. 4 |
| P-11 | Contact configuration, bias current, and current-independence of R–T stated? | T-TRANSPORT 1, 6 | Methods, Fig. S1 |
| P-12 | Sample geometry and resistivity given, so the two "300 nm" and two "15 nm" data sets can be compared? | T-TRANSPORT 2; C-CONSISTENCY 1 | Figs. 1f, 2b, 2e, 3b |
| P-13 | Where is the thermometer, what is the thermal path to the film, and is the sample shown to be at the thermometer temperature under illumination? | T-CRYOGENICS-THERMOMETRY 2 | All illuminated data |
| P-14 | Are settling times stated and do swept data agree with fixed-T or opposite-direction sweeps (Fig. S5)? | T-CRYOGENICS-THERMOMETRY 7 | Fig. S5 |
| P-15 | Is the field-induced change in thermometry addressed (9 T data)? | T-CRYOGENICS-THERMOMETRY 6 | Fig. 4 |
| P-16 | How many films were made and measured per thickness; are the illuminated data from one film each; was any result repeated? | T-REPRODUCIBILITY 1, 2 | Figs. 2–4 |
| P-17 | Are the films characterised (structure, Tc) the same ones measured under light? | T-REPRODUCIBILITY 3 | Fig. 1 vs Figs. 2–3 |
| P-18 | Are post-growth oxygenation, storage, ageing and light-exposure history given; are reversible and irreversible changes separated? | T-REPRODUCIBILITY 4, 5 | Methods; mechanism |
| P-19 | Are growth conditions complete (fluence, rate, cooling and oxygen anneal)? | T-THIN-FILM-GROWTH 1 | p. 3 |
| P-20 | Is thickness measured on the films reported? | T-THIN-FILM-GROWTH 2; T-ELECTRON-MICROSCOPY 1, 5 | Fig. 1b,c |
| P-21 | Is the oxygen content (δ) measured on the film, or inferred? | T-THIN-FILM-GROWTH 4 | "optimally doped" |
| P-22 | Is strain measured with in- and out-of-plane parameters, or inferred from c alone? | T-THIN-FILM-GROWTH 5; T-XRD 4 | c-axis claim, p. 3 |
| P-23 | Is a substrate contribution excluded by a measurement? | T-THIN-FILM-GROWTH 7 | "rather than substrate" claims |
| P-24 | Are all XRD peaks assigned correctly, with the detection limit for secondary phases and a non-symmetric scan for epitaxy? | T-XRD 1, 2, 8 | Fig. 1e |
| P-25 | Is the c-axis volume fraction (99.95 %) derived with an assessed accuracy? | T-XRD 7 | Suppl. Note 1 |
| P-26 | Is transition broadening (Fig. 4, 9 T) shown to be intrinsic rather than from inhomogeneity (a-axis grains, thickness gradient)? | CL-PHASE-TRANSITIONS 7 | Fig. 4 |
| P-27 | Is "phase diagram"/"dome" language justified by a transition boundary, or is it a curve of Tc vs drive? | CL-PHASE-TRANSITIONS 2 | Fig. 5 |
| P-28 | Is the absorbed optical power (reflectance, transmission, absorption depth) stated for each wavelength and thickness, and are "constant power" comparisons made at equal absorbed power or equal photon flux? Benchmark: Richards, J. Appl. Phys. 76, 1 (1994), doi:10.1063/1.357128, for the bolometric response of a film biased in its resistive transition. | ad hoc | Fig. 2b–d, Figs. 2e–3 |
| P-29 | Is the expected steady-state temperature rise of the film estimated from incident power, spot area and the thermal conductance to the holder, and compared with the Tc shifts? Benchmark: Richards (1994), as above. | ad hoc | Figs. 2g, 3c, p. 10–11 |
| P-30 | Do Rn and Tc shift together as a rigid shift of R(T) along T (the signature of a sample-temperature offset), and is this tested? Benchmark: Richards (1994), as above. | ad hoc | Figs. 2c–g, 3c–d |
| P-31 | Is reversibility under illumination shown (dark R–T before and after; up and down power sweeps), given that light-induced oxygen ordering in YBCO is persistent? Benchmark: Nieva et al., Appl. Phys. Lett. 60, 2159 (1992), doi:10.1063/1.107069. | ad hoc | Figs. 2–3 |

No user concerns (standard review).

## Part B: Reference triage

A JSON list of all 23 references with DOIs found via Crossref was run through `scripts/verify_citations.py`: 23 matches, no correction or retraction notice on any record (output kept in the run's scratch directory). The DOIs were added by this review; the paper's reference list gives none.

| Ref | Short | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|---|
| 3 | Cava et al., Physica C 156, 523 (1988) | Source of a number (optimal δ = 0.07, Tc 92 K; δ > 0.55 non-superconducting) | p. 2, p. 10 | matches (doi:10.1016/0921-4534(88)90015-9) | none | medium |
| 7 | Hartman et al., Phys. Rev. Mater. 3, 114806 (2019) | Source of a number (vacancy formation energies 1.35–1.91 eV) and theoretical basis for the 900 nm conjecture and the "visible light can excite vacancies" premise | p. 2, p. 10 | matches; cited with only the first author, no article number (record: 7 authors, article 114806) | none | high |
| 9 | Markowitsch et al., Physica C 405, 173 (2004) | Sole outside support for Dome I ("slight increase of Tc with laser power ... 1 to 4 mW") and one of several for photo-enhanced Tc | p. 2, p. 10 | matches (doi:10.1016/j.physc.2004.01.023) | none | high |
| 10 | Federici et al., PRB 52, 15592 (1995) | One of several supports (photoinduced superconductivity) | p. 2 | matches | none | low |
| 11 | Markowitsch et al., SuST 22, 034011 (2009) | One of several supports | p. 2 | matches | none | low |
| 14 | Tolpygo et al., PRB 53, 12462 (1996) | Cited for "oxygen vacancy formation (in the visible laser range)" and for phonon modes | p. 2, p. 11 | matches (doi:10.1103/PhysRevB.53.12462) | none | medium |
| 15, 16 | Hussey (2008); Solovjov et al. (2019) | Basis of method (T* from deviation from linearity) | p. 4 | match | none | low |
| 17 | Tafuri & Kirtley (2005) | One of several supports (weak links → hysteretic I–V) | p. 6 | matches | none | low |
| 18, 19 | Il'in et al. (2005); Stockhausen et al. (2012) | Comparison (hot spots in wires) | p. 7 | match | none | low |
| 20 | Yang et al., Sci. Rep. 5, 11504 (2015) | Sole support for "no photovoltaic effect → low oxygen defect concentration" | p. 7 | matches | none | medium |
| 21 | Li et al., J. Appl. Phys. 80, 2929 (1996) | Source of a key number (532 nm penetration depth 70–80 nm), on which the two-hump interpretation rests | p. 9 | matches (doi:10.1063/1.363148) | none | high |
| 22 | Kadin et al., PRL 65, 3193 (1990) | One of two supports (photon-induced vortex–antivortex pairs) | p. 9, p. 10 | matches | none | medium |
| 23 | Walko et al., SuST 7, 246 (1994) | One of two supports (same) | p. 9, p. 10 | matches | none | medium |

Background, low priority: refs 1, 2, 4, 5, 6, 8, 12, 13 — all records match; no notices.

### Incomplete or placeholder citations

- Ref 7 is given as "S.T. Hartman, ... Phys. Rev. Mater. 3(11), (2019)": one author of seven and no article number (114806).
- The text cites "Figs. 4(a) and S6" for the 9 T data of the 300 nm film, while the supplementary list describes Fig. S6 as I–V classification; Fig. S7 (R–T of 300 nm films) is never cited in the text.
- "PDF card PDF card 97-064-7653" (duplicated words) for Y2O3.
- "(in the visible laser range14)" cites Tolpygo (1996), a study of displacement energies under electron irradiation, for oxygen vacancy formation by visible light (to be checked in Phase 4).

### Relevant work not cited

- P. L. Richards, "Bolometers for infrared and millimeter waves", J. Appl. Phys. 76, 1 (1994), doi:10.1063/1.357128 (record confirmed via Crossref in this run). A film held in its resistive transition and illuminated is a bolometer; the review literature on high-Tc transition-edge bolometers is the standard reference for estimating the temperature rise from absorbed power and thermal conductance, which is the main alternative to the paper's interpretation.
- J. F. Nieva et al., "Photoinduced enhancement of superconductivity", Appl. Phys. Lett. 60, 2159 (1992), doi:10.1063/1.107069 (record confirmed via Crossref). An early report of persistent photo-enhanced Tc in oxygen-deficient YBCO films, relevant to the paper's Dome I and to whether light-induced changes are persistent (history-dependent).
