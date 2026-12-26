# Phase 1: Checklist and reference triage

No sub-agent tool was available in this run (the tool set offered no in-session sub-agent launcher), so Part A and Part B were both done in the main agent.

## Part A: Checklist

### Cards selected

Core cards (all): `references/checklists/core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.

Technique and claim cards:

- CL-SUPERCONDUCTIVITY, `references/checklists/physics/condensed-matter/superconductivity.md`: the paper reports a higher Tc, transition widths and field dependence.
- T-TRANSPORT, `references/checklists/physics/condensed-matter/transport.md`: four-point R(T), sheet resistance, RRR.
- T-XRD, `references/checklists/physics/condensed-matter/xrd.md`: GI-XRD phase identification, lattice parameters, FWHM, texture.
- T-PHOTOELECTRON-SPECTROSCOPY, `references/checklists/physics/condensed-matter/photoelectron-spectroscopy.md`: XPS depth profiling, O/Ti, N/Ti, C/Ti.
- T-THIN-FILM-GROWTH, `references/checklists/physics/condensed-matter/thin-film-growth.md`: PEALD TiN films and a post-growth anneal.
- T-MODEL-FITTING, `references/checklists/physics/methods/model-fitting.md`: Boltzmann sigmoid fits for Tc and ΔT; Gaussian peak fits for XRD.
- T-REPRODUCIBILITY-ACROSS-SAMPLES, `references/checklists/physics/methods/reproducibility-across-samples.md`: each annealing temperature appears to rest on one sample.
- T-CRYOGENICS-THERMOMETRY, `references/checklists/physics/methods/cryogenics-thermometry.md`: Tc and mK-scale widths measured in a sweeping PPMS.

Considered and not selected: T-COMPOSITION-ANALYSIS (composition comes only from XPS, covered by the XPS card), T-ELECTRON-MICROSCOPY (SEM used only for thickness), T-SAMPLE-ENVIRONMENT (no hysteresis or field-cooling claim), CL-PHASE-TRANSITIONS (the transition is a known superconducting one; covered by the superconductivity card).

Techniques with no card: rapid thermal annealing itself (process); kinetic-inductance estimation from Rs and Tc; the qualitative Williamson–Hall analysis in GI geometry (partly under T-XRD 5). Ad hoc items P-39 to P-41 cover these.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and where? | C-AVAILABILITY 1 | "Data will be made available on request", p. 10 |
| P-2 | Is the analysis described well enough to repeat (fits, XPS quantification, conversions)? | C-AVAILABILITY 2 | §2, §3 |
| P-3 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY 1 | Tc, ΔT, Rs, RRR, lattice parameters, FWHM, O/Ti |
| P-4 | Are uncertainties carried into derived quantities? | C-UNCERTAINTY 2 | 25%, 32%, 0.9%, 50%; kinetic inductance |
| P-5 | Is calibration described (thermometry, XRD angle scale, XPS energy scale)? | C-UNCERTAINTY 3 | §2 |
| P-6 | Is there a control where the effect should be absent (e.g. as-deposited piece put through the same handling without the high-temperature step; repeat of a single condition)? | C-CONTROLS 1 | Annealing series |
| P-7 | Were steps taken against expectation bias (order of measurement, blind analysis)? | C-CONTROLS 2 | Whole paper |
| P-8 | Is each ordinary alternative to the mechanism tested by a measurement (stress relaxation, grain growth, N vacancy change, substrate/interface reaction, post-anneal oxidation)? | C-CONTROLS 3 | §3.2–3.3 |
| P-9 | Is each processing step described (sigmoid fit, Gaussian fits, XPS background and sensitivity factors)? | C-PROCESSING 1 | §3.1–3.3 |
| P-10 | Are unprocessed data shown for the headline results? | C-PROCESSING 2 | Figs. 1(a), 2(a), 3(a–d) |
| P-11 | Do the features survive reasonable changes in processing (Tc criterion, ΔT from fit vs data)? | C-PROCESSING 3 | Fig. 1(b) |
| P-12 | Is the evidence for any tier-3 claim strong enough? | C-EVIDENCE 1 | None of the claims is tier 3 |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Mechanism claims |
| P-14 | Does each concluding statement match a result, no stronger? | C-EVIDENCE 3 | Abstract vs body: (111) orientation, kinetic inductance, "result in" |
| P-15 | Does any value lie beyond established limits without comment? | C-EVIDENCE 4 | Tc 3.0 K for ALD TiN; lattice parameter below 4.240 Å |
| P-16 | Does each quantity have one value throughout? | C-CONSISTENCY 1 | ΔT 15 vs 17 mK; Rs 7.1 vs figure |
| P-17 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | 25%, 32%, 0.9%, 50%, 6 at.% |
| P-18 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1–3 vs text |
| P-19 | Do panels presented as separate measurements show different data? | C-CONSISTENCY 4 | Fig. 1(a), 3(a–d) traces |
| P-20 | Is the number of independent samples per condition stated? | C-STATISTICS 1 | Whole annealing series |
| P-21 | Are effect sizes given with uncertainties? | C-STATISTICS 2 | "two pronounced increases in Tc" |
| P-22 | Are choices of what is shown disclosed (representative curves, the 20 nm film at 600 °C only)? | C-STATISTICS 3 | Fig. 1, Fig. S4 |
| P-23 | Is the scatter what the measurement should give? | C-STATISTICS 4 | Smooth trends with no error bars in Figs. 1(b,c), 3(e) |
| P-24 | Does R fall to zero within a stated resolution, with four terminals? | CL-SUPERCONDUCTIVITY 1 | Fig. 1(a) |
| P-25 | Which criterion defines each Tc (zero field and in field), and is it applied consistently? | CL-SUPERCONDUCTIVITY 4 | Fig. 1(b,d) |
| P-26 | Does the transition move with field, and is the criterion for critical field stated? | CL-SUPERCONDUCTIVITY 5 | Fig. 1(d), "magnetic-field tolerance" |
| P-27 | Is the phase that superconducts the claimed one (no secondary phase)? | CL-SUPERCONDUCTIVITY 6 | GI-XRD; 400 °C extra peak |
| P-28 | Which contacts and geometry were used, and are contacts ohmic? | T-TRANSPORT 1 | §2 "four-point configuration" |
| P-29 | How was R converted to sheet resistance (geometry factor), and at what temperature is Rs quoted? | T-TRANSPORT 2 | Fig. 1(c) |
| P-30 | Is the excitation level shown not to affect the result (1 µA)? | T-TRANSPORT 6 | §2 |
| P-31 | Is every observed peak assigned, against an identified reference entry? | T-XRD 1 | Fig. 2(a) |
| P-32 | For "no secondary phases", is the detection limit stated? | T-XRD 2 | §3.2, §4 |
| P-33 | Where conclusions rest on relative intensities, were preferred orientation and grain statistics controlled? | T-XRD 3 | (111) texture claim |
| P-34 | Was the angular scale calibrated, and were displacement, refraction and transparency handled for lattice parameters? | T-XRD 4 | Fig. 2(b) |
| P-35 | Was instrumental broadening removed, and how were size and strain separated? | T-XRD 5 | Fig. 2(c), Fig. S5 |
| P-36 | For a thin film, is a texture/phase claim supported by more than one scan geometry? | T-XRD 8 | (111) orientation |
| P-37 | How were XPS atomic ratios quantified (sensitivity factors, background), and how was the energy scale referenced? | T-PES 2, 5 | Fig. 3(e) |
| P-38 | Is the result shown not to be an artefact of Ar+ sputtering (preferential N loss, reduction) or of re-adsorption; and is the sample's air-exposure history given? | T-PES 6, 7 | §2, §3.3 |
| P-39 | Is the kinetic inductance estimate given with its formula (e.g. dirty-limit BCS Lk = ħRs/πΔ) and inputs? | ad hoc (benchmark: Annunziata et al. 2010, doi:10.1088/0957-4484/21/44/445202) | Abstract |
| P-40 | Is "magnetic-field tolerance" expressed as a critical field or slope dHc2/dT with an extrapolation (e.g. WHH)? | ad hoc (benchmark: Werthamer, Helfand, Hohenberg 1966, doi:10.1103/PhysRev.147.295) | Fig. 1(d) |
| P-41 | In GI geometry, is residual stress (reflection-dependent tilt ψ) separated from composition when interpreting lattice-parameter changes? | ad hoc (benchmark: same principle as T-XRD 4; no separate source verified) | Fig. 2(b) |
| P-42 | Is the growth (precursor, plasma, temperature, GPC, thickness) given well enough to repeat, and is thickness measured on the reported films? | T-THIN-FILM-GROWTH 1, 2 | §2 |
| P-43 | Was the composition (O, N) measured on the films that were transported? | T-THIN-FILM-GROWTH 4 | XPS samples vs transport samples |
| P-44 | Is the signal shown to be from the film and not a substrate/interface reaction (Si at 900 °C)? | T-THIN-FILM-GROWTH 7 | §3.2 "no silicide" |
| P-45 | Is the ALD saturation shown? | T-THIN-FILM-GROWTH 8 | §2 (process from vendor recipe) |
| P-46 | Are fitted models stated in full, and do fitted widths exceed resolution? | T-MODEL-FITTING 1, 8 | Boltzmann fit for ΔT; Gaussian XRD fits |
| P-47 | How were fit uncertainties obtained? | T-MODEL-FITTING 7 | Tc, ΔT, peak positions |
| P-48 | How many samples were made and measured per condition, and are pieces from one wafer? | T-REPRODUCIBILITY 1, 2 | Whole series |
| P-49 | Are sample-to-sample variations related to wafer position or thickness? | T-REPRODUCIBILITY 3 | 4-inch wafer |
| P-50 | How long after RTA were samples measured, and how stored? | T-REPRODUCIBILITY 5 | XPS O content |
| P-51 | Which thermometer, calibration and thermal lag apply to the PPMS sweeps at ±0.5 K/min, given widths of 15–35 mK? | T-CRYOGENICS 1, 2, 7 | Fig. 1(a,b) |
| P-52 | In field, is the thermometer magnetoresistance handled? | T-CRYOGENICS 6 | Fig. 1(d) |

Dropped card items that do not apply: CL-SUPERCONDUCTIVITY 2–3 (no claim of new superconductivity; magnetization and heat capacity optional for a known superconductor — noted, not held against the paper); T-TRANSPORT 3–5 (no Hall data or magnetoresistance analysis); T-PES 1 (conductive film), 3 (no peak fitting claimed; Ti 2p analysed qualitatively), 8 (no UPS); T-XRD 6–7 (no refinement or phase fractions); T-THIN-FILM-GROWTH 3, 5 (in-plane), 6 (no claims on interface abruptness); T-MODEL-FITTING 2–6 (no model comparison); T-REPRODUCIBILITY 6–7; T-CRYOGENICS 3–5 (not a mesoscopic device, not mK).

## Part B: Reference triage

`scripts/verify_citations.py` was run on all 35 references (all have DOIs): 35 records match, none carries a correction, expression of concern or retraction notice in Crossref.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] Peng et al., AIP Adv. 10, 055113 (2020) | Main support for "oxygen in the TiN lattice lowers Tc"; also tunability | §1 p. 2; §3.3 pp. 8–9 | matches | none | high |
| [22] Baeva et al., SUST 37, 105017 (2024) | Support for disorder → transition width; disorder lowers Tc; consistency with transport | §1 p. 2; §3.1 p. 5; §3.1 p. 6 | matches | none | high |
| [25] Shin et al., JAP 95, 356 (2004) | Source of the reference lattice parameter 4.240 Å | §3.2 p. 6 | matches | none | high |
| [26] Yen et al., JAP 38, 2268 (1967) | Second source of 4.240 Å (a Nb–Ti–N ternary paper) | §3.2 p. 6 | matches | none | high |
| [33] Lu & Lo, J. Eur. Ceram. Soc. 22, 1367 (2002) | Support for oxygen removal by annealing → more stoichiometric TiN | §3.3 p. 8 | matches | none | high |
| [35] Kruhlov et al., APL Mater. 14 (2026) | Theoretical basis: disorder-enhanced Coulomb repulsion suppresses Tc in strongly disordered TiN | §3.3 p. 8 | matches | none | high |
| [23] Driessen et al., PRL 109, 107003 (2012) | Disorder and spatial inhomogeneity in TiN | §3.1 p. 5 | matches | none | medium |
| [21] Xue et al., APL 129, 032604 (2026) | Oxygen in ALD TiN lowers Tc (2.53 K); comparison | §1 p. 2; §3.3 p. 8 | matches | none | medium |
| [28] Patsalas et al., Surf. Coat. Technol. 125, 335 (2000) | Stacking/twin faults shift and broaden TiN peaks | §3.2 p. 6 | matches | none | medium |
| [27] Zintler et al., ACS Omega 7, 2041 (2022) | Composition-dependent lattice spacing, stacking faults at grain boundaries | §3.2 p. 6 | matches | none | medium |
| [32] Kuznetsov et al., JESRP 58, 169 (1992) | Re-adsorption of O on sputtered TiN in vacuum | §3.3 p. 8 | matches | none | medium |
| [24] Kearney et al., Thin Solid Films 661, 78 (2018) | Annealing changes TiN resistivity | §3.1 p. 6 | matches | none | medium |
| [12] Patsalas & Logothetidis, JAP 90, 4725 (2001) | Scattering sources in nanocrystalline TiN; substrate choice | §1; §3.1 | matches | none | medium |
| [29] Williamson & Hall (1953) | Basis of the Williamson–Hall method | §3.2 | matches | none | medium |
| [30], [31] Jaeger & Patscheider (2012); Greczynski & Hultman (2016) | Ti 2p overlapping contributions | §3.3 | matches | none | medium |
| [34] Wang et al., Surf. Interfaces 36 (2023) | Oxidation at TiN grain boundaries (first-principles) | §3.3 | matches | none | low |

Background, low priority, all records match with no notices: [1]–[8], [11], [13]–[20]. Reference [9] (Badie et al., JVST A 41, 032401, 2023; record matches) appears in the list but is not cited anywhere in the text.

### Incomplete or placeholder citations

- No placeholders. [9] is listed but never cited. [35] is given without volume page/article number ("APL Mater. 14 (2026)"); the DOI resolves. [26] is a paper on Nb–Ti–N, Nb–Hf–N and Nb–V–N ternary systems cited for the stoichiometric TiN lattice parameter; whether it reports that value is checked in Phase 4.
- Text refers to Figs. S2, S4, S5 of a Supporting Information that is not supplied.

### Relevant work not cited

- A source for the kinetic-inductance relation used for the "estimated sheet kinetic inductance" (e.g. Annunziata et al., Nanotechnology 21, 445202 (2010), doi:10.1088/0957-4484/21/44/445202), since the abstract reports such an estimate with no formula. Verified in Phase 7.
- A source for extracting Hc2(0) from the slope near Tc (Werthamer, Helfand and Hohenberg, Phys. Rev. 147, 295 (1966), doi:10.1103/PhysRev.147.295), since "magnetic-field tolerance" is claimed. Verified in Phase 7.
