# Phase 1: Checklist and reference triage

Done by the main agent (no sub-agent tool was available in this run; see 07_verification.md).

## Part A: Checklist

### Cards selected

- Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`
- `references/checklists/physics/condensed-matter/transport.md` (current-voltage characteristics)
- `references/checklists/physics/methods/cryogenics-thermometry.md` (dilution-refrigerator measurements; electron temperature)
- `references/checklists/physics/methods/low-noise-electronics.md` (µV and nA signals, harmonics)
- `references/checklists/physics/methods/model-fitting.md` (BCS fits for the gaps)
- `references/checklists/physics/methods/reproducibility-across-samples.md` (two devices, representative traces)

Considered and not selected: `condensed-matter/thermal-transport.md` (no Seebeck or thermal-conductivity measurement), `condensed-matter/superconductivity.md` (no claim that a material superconducts), `condensed-matter/quantum-transport.md` (no quantization, interference or shot noise).

Techniques with no card: nonlinear (bipolar) thermoelectricity in superconducting tunnel junctions, and negative-differential-resistance voltage amplifiers. Ad hoc items AH-1 to AH-3 cover them.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | All figures |
| P-2 | Is the analysis described well enough to repeat (gain fit, LTHD, rd smoothing)? | C-AVAILABILITY 2 | App. A4 |
| P-3 | Does each quantity have the same value everywhere (heating power; gains)? | C-CONSISTENCY 1 | Abstract vs Fig. 1(c), Fig. 4 |
| P-4 | Can derived numbers be recomputed (gains, PH, RT·A, gap ratio, Tc)? | C-CONSISTENCY 2 | Secs. II, App. A-B |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1-8 |
| P-6 | Do separate measurements show different data? | C-CONSISTENCY 4 | Figs. 3, 4, 8 |
| P-7 | Is there a control in which the effect should be absent (no heating)? | C-CONTROLS 1 | Fig. 6 (PH = 0) |
| P-8 | Protection against expectation (selection of representative traces) | C-CONTROLS 2 | Figs. 3, 4, 8 |
| P-9 | Are ordinary alternatives to the thermoelectric interpretation tested (offsets, leakage of heater current, Josephson remnants)? | C-CONTROLS 3 | Fig. 1(c), 6 |
| P-10 | Is the evidence proportionate to the size of each claim? | C-EVIDENCE 1 | Headline claims |
| P-11 | Do independent lines of evidence support the headline (direct VT vs reconstructed; second device)? | C-EVIDENCE 2 | Figs. 3-8 |
| P-12 | Are conclusions stated no more strongly than the results? | C-EVIDENCE 3 | Abstract, Sec. III |
| P-13 | Any values beyond established limits (e.g. critical current vs Ambegaokar-Baratoff)? | C-EVIDENCE 4 | p. 3 |
| P-14 | Is every processing step described (smoothing, reconstruction, folding)? | C-PROCESSING 1 | Fig. 1(c), App. A4 |
| P-15 | Is unprocessed data shown alongside processed? | C-PROCESSING 2 | Fig. 1(c) vs Fig. 6 |
| P-16 | Do features survive processing choices (cubic smoothing for rd)? | C-PROCESSING 3 | Fig. 5(a) |
| P-17 | Sample size and unit of replication (devices, runs, cycles) | C-STATISTICS 1 | Device A, B |
| P-18 | Effect sizes with uncertainties | C-STATISTICS 2 | Gains |
| P-19 | Analysis choices disclosed (which points shown; LTHD noise cut) | C-STATISTICS 3 | Fig. 5(b) |
| P-20 | Scatter consistent with the measurement | C-STATISTICS 4 | Fig. 5(a), 7 |
| P-21 | Each quantity carries an uncertainty and its origin | C-UNCERTAINTY 1 | RT, Rseries, PH, gaps |
| P-22 | Uncertainties propagated (RL,eff, divider into G and x) | C-UNCERTAINTY 2 | Eq. A2, Fig. 5 |
| P-23 | Calibration of instruments described (divider, amplifiers) | C-UNCERTAINTY 3 | App. A2 |
| P-24 | Terminal configuration and contacts (what VT senses; Rseries) | T-TRANSPORT 1 | Fig. 1(a), App. A2 |
| P-25 | Excitation level, heating and thermoelectric offsets | T-TRANSPORT 6 | Fig. 6 (PH = 0 offset) |
| P-26 | Thermometer and temperature scale for bath temperatures | T-CRYOGENICS 1 | 25-700 mK |
| P-27 | Sample at thermometer temperature | T-CRYOGENICS 2 | Fig. 2, 4 |
| P-28 | Electron temperature in devices measured or assumed | T-CRYOGENICS 3 | Hot/cold electrode temperatures |
| P-29 | Filtering and thermalization of lines | T-CRYOGENICS 5 | App. A2 |
| P-30 | Thermometry in magnetic field | T-CRYOGENICS 6 | In-plane field |
| P-31 | Settling time after changes of heater power or temperature | T-CRYOGENICS 7 | Fig. 6, Fig. 4 |
| P-32 | Grounding and ground loops (floating heater circuit) | T-LOW-NOISE 1 | Fig. 1(a) |
| P-33 | Input impedance, loading and bandwidth of readout | T-LOW-NOISE 3 | App. A2 |
| P-34 | Noise floor of the chain compared with signal | T-LOW-NOISE 4 | 1 µV input, nA currents |
| P-35 | Filter settings, sampling, settling of stepped acquisition | T-LOW-NOISE 6 | App. A4 |
| P-36 | Harmonics not produced by source or electronics | T-LOW-NOISE 7 | LTHD |
| P-37 | Calibration of the gain chain; peak vs rms stated | T-LOW-NOISE 8 | Gain values |
| P-38 | Model form for the gap fits justified | T-MODEL-FITTING 1 | Eq. B3 for bilayer |
| P-39 | Correlated parameters (Δ1, Δ2 from VΣ, Vm) | T-MODEL-FITTING 2 | Eq. B2 |
| P-40 | Residuals and goodness of fit | T-MODEL-FITTING 4 | Fig. 2(b) |
| P-41 | Fixed parameters (Tc,2 tied to Δ2) | T-MODEL-FITTING 6 | App. B |
| P-42 | How fitted uncertainties were obtained | T-MODEL-FITTING 7 | Gap values |
| P-43 | Yield; best vs typical device | T-REPRODUCIBILITY 1 | Devices A, B |
| P-44 | Independent preparations or same chip | T-REPRODUCIBILITY 2 | Device B |
| P-45 | Sources of variation between devices related to measured properties | T-REPRODUCIBILITY 3 | RT, areas |
| P-46 | Ageing, thermal cycling, history | T-REPRODUCIBILITY 5 | Measurements |
| AH-1 | Is the temperature bias (TH) estimated, or the heated I-V compared with the tunnelling model (Eq. B1), to tie the absolute negative conductance to bipolar thermoelectricity? | ad hoc; benchmark [17] (C-002), [14] (C-003) | Fig. 1(c), 6 |
| AH-2 | Is a unique, stable load-line operating point shown across the input excursion? | ad hoc; benchmark [24] (C-001) | Eq. 1, Fig. 1(c) |
| AH-3 | For an amplifier claim, are the standard figures of merit given: gain, compression, distortion, input-referred noise, bandwidth, power dissipation? | ad hoc; benchmark [24] (C-001) | Sec. II end, Sec. III |

Dropped as plainly not applicable: T-TRANSPORT 2-5 (resistivity geometry, Hall effect, Hall model, current distribution), T-CRYOGENICS 4 (thermometer self-heating; no claim rests on a fine bath-temperature value), T-LOW-NOISE 2 and 5 (lock-in reference pickup and phase; no lock-in used), T-MODEL-FITTING 3, 5, 8 (weighting, model comparison, instrument response), T-REPRODUCIBILITY 4, 6, 7 (preparation details beyond those given, interlaboratory and round-robin comparisons).

## Part B: Reference triage

`scripts/verify_citations.py` was run on the 24 references with an identifier (DOIs found through Crossref bibliographic queries; arXiv ids as printed): 24 matches, no correction, expression of concern or retraction reported. Ref. [3] has online year 2018 and issue year 2019; it matches. [7] and [26] are books without identifiers: not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [24] Trupiano, De Simoni, Giazotto, arXiv:2603.23400 (2026) | Theoretical basis: amplifier proposal, gain formula (Eq. A4), gap ratio 0.5, LTHD definition, 100 MHz cutoff | pp. 2, 3, 4, 5, 8, 9 | matches | none found | high |
| [17] Germanese et al., Nat. Nanotechnol. 17, 1084 (2022) | Comparison: range of gap ratios for optimal bipolar thermoelectric performance; prior experimental bipolar thermoelectricity | pp. 1, 3 | matches | none found | high |
| [14] Marchegiani, Braggio, Giazotto, PRL 124, 106801 (2020) | Theoretical basis of nonlinear bipolar thermoelectricity and Eq. B1 | pp. 1, 9 | matches | none found | high |
| [25] Hijano et al., APL 122, 242603 (2023) | Basis of the S/I/NS configuration statement | p. 2 | matches | none found | medium |
| [15] Marchegiani et al., PRB 101, 214509 (2020) | One of several supports for bipolar power generation | p. 1 | matches | none found | medium |
| [16] Antola et al., arXiv:2607.23262 (2026) | One of several supports for bipolar power generation | p. 1 | matches | none found | low |
| [19] Antola et al., arXiv:2611.33041 (2026) | Cu trap design; thermoelectric memory | pp. 1, 2, 3 | matches | none found | low |
| [20] Giaever, Megerle, Phys. Rev. 122, 1101 (1961) | NDR in quasiparticle tunnelling (background) | p. 1 | matches | none found | low |
| [1] Curry et al., Sci. Rep. 9, 16976 (2019) | Background: amplifiers at the mixing chamber; cooling budget | p. 1 | matches | none found | low |

Background, low priority, records match with no notices: [2], [3], [4], [5], [6], [8], [9], [10], [11], [12], [13], [18], [21], [22], [23]. Not checked (books, no identifier): [7], [26].

### Incomplete or placeholder citations

None. Every bracketed number has an entry; reference [24] ends with a split URL that is complete across the page break.

### Relevant work not cited

None identified with confidence. An arXiv search (export.arxiv.org API, abstracts containing "bipolar" and "thermoelectric", 50 results, 2026-12-12) found no earlier experimental report of voltage amplification by bipolar thermoelectricity; the proposal [24] is cited.

### Reading list for Phase 4

[24], [17], [14] (high); [25] (medium, read because it is short and the S/I/NS statement rests on it alone).
