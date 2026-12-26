# Phase 1: Checklist and reference triage

No sub-agent tool was available in this session, so Part A was written by the main agent.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:

- `references/checklists/physics/condensed-matter/magnetometry.md` (T-MAGNETOMETRY): SQUID on an oriented ensemble.
- `references/checklists/physics/condensed-matter/magnetic-imaging.md` (T-MAGNETIC-IMAGING): SNVM imaging; its Kerr-contrast item is applied to RMCD.
- `references/checklists/physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): claim of ferrimagnetic order.
- `references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): ordering temperatures.
- `references/checklists/physics/condensed-matter/van-der-waals-materials.md` (T-VAN-DER-WAALS): exfoliated, h-BN-encapsulated flakes.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): harmonic and exponential fits.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): single flakes, degradation.
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): coercive fields, ZFC, remanent field.

Techniques without a dedicated card: reflective magnetic circular dichroism (RMCD) microscopy (covered partly by the Kerr item of the magnetic-imaging card; no ad hoc items were added because every standard-practice point needed is covered by that item and by the sample-environment card), Raman, PXRD and AFM thickness (all in missing SI; not headline-bearing).

Dropped items: magnetic-imaging 3 (no field-to-magnetization reconstruction is attempted; its absence is discussed under item 2), 4, 6; exotic-ground-states 3, 5, 6, 7, 8; phase-transitions 4, 5, 6; van-der-waals 2, 3, 5, 6; model-fitting 2, 3, 6, 8; reproducibility 2, 4, 6, 7; sample-environment 4. None applies to this paper's claims.

### Items

| Item | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Data for main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Analysis described well enough to repeat? | C-AVAILABILITY 2 | fits, Hc extraction |
| P-3 | Same quantity, same value throughout? | C-CONSISTENCY 1 | ordering temperatures, Fig. 3a vs 3b |
| P-4 | Derived numbers recomputable? | C-CONSISTENCY 2 | M(θ) fit, ratio 1.5, 16.5 K |
| P-5 | Figures show what the text says? | C-CONSISTENCY 3 | Figs. 3c, 3d, 4c, 4d |
| P-6 | Separate measurements show different data? | C-CONSISTENCY 4 | Fig. 2, 3c, 4d panels |
| P-7 | Control where effect should be absent? | C-CONTROLS 1 | SNVM above T_order, RMCD off-flake |
| P-8 | Protection against expectation? | C-CONTROLS 2 | data selection (excluded points) |
| P-9 | Alternatives tested, not argued? | C-CONTROLS 3 | edge contrast, ordering-temperature differences |
| P-10 | Tier-3 evidence strength | C-EVIDENCE 1 | no tier-3 claims |
| P-11 | Independent lines of evidence per headline? | C-EVIDENCE 2 | ferrimagnetism, edge coercivity |
| P-12 | Conclusions no stronger than results? | C-EVIDENCE 3 | abstract, conclusion |
| P-13 | Values beyond established limits? | C-EVIDENCE 4 | ordering temperatures vs literature |
| P-14 | Every processing step described? | C-PROCESSING 1 | SQUID background, RMCD background, SNVM |
| P-15 | Unprocessed data shown? | C-PROCESSING 2 | all |
| P-16 | Robust to processing choices? | C-PROCESSING 3 | T_ord definition, Hc fit range |
| P-17 | Sample size and unit of replication | C-STATISTICS 1 | flakes, ensemble |
| P-18 | Effect sizes with uncertainties | C-STATISTICS 2 | T comparisons |
| P-19 | Analysis choices disclosed | C-STATISTICS 3 | fit-range exclusion, outlier points in Fig. 2a |
| P-20 | Scatter consistent with measurement | C-STATISTICS 4 | Fig. 3d |
| P-21 | Uncertainty stated for each quantity | C-UNCERTAINTY 1 | all fitted values |
| P-22 | Uncertainty propagated | C-UNCERTAINTY 2 | 16.5 K, ratio 1.5 |
| P-23 | Calibration described | C-UNCERTAINTY 3 | SQUID, RMCD field, SNVM |
| P-24 | Detector signal to moment; mounting | T-MAGNETOMETRY 1 | ensemble mounting, centring |
| P-25 | Substrate/holder background | T-MAGNETOMETRY 2 | sapphire, PPC |
| P-26 | Magnetic contamination | T-MAGNETOMETRY 3 | ensemble |
| P-27 | Signal above detection limit | T-MAGNETOMETRY 4 | 10 Oe ZFC |
| P-28 | Normalization to per-formula-unit | T-MAGNETOMETRY 5 | moment size vs ferrimagnetic model |
| P-29 | Demagnetizing field and shape | T-MAGNETOMETRY 6 | anisotropy ratio |
| P-30 | Definitions for quantities from M(T) | T-MAGNETOMETRY 7 | T_ord, T_peak |
| P-31 | NV–sample distance and resolution | T-MAGNETIC-IMAGING 1 | SNVM |
| P-32 | Sensed component and calibration | T-MAGNETIC-IMAGING 2 | SNVM iso-B |
| P-33 | Magneto-optical geometry; non-magnetic contrast removed | T-MAGNETIC-IMAGING 5 | RMCD |
| P-34 | Conditions at sample; probe influence | T-MAGNETIC-IMAGING 7 | laser heating in RMCD/SNVM |
| P-35 | Long-range order vs freezing | CL-EXOTIC-GROUND-STATES 1 | ferrimagnetic order |
| P-36 | Order from the main phase | CL-EXOTIC-GROUND-STATES 2 | surface/oxidized layers |
| P-37 | Disorder mimicking the state | CL-EXOTIC-GROUND-STATES 4 | glassy dynamics, partial oxidation |
| P-38 | Order parameter named and measured | CL-PHASE-TRANSITIONS 1 | ferrimagnetic sublattices |
| P-39 | Transition vs crossover | CL-PHASE-TRANSITIONS 2 | T_ord, T_RMCD in field |
| P-40 | Bulk thermodynamic signature | CL-PHASE-TRANSITIONS 3 | ordering temperature |
| P-41 | Broadened/inhomogeneous transitions | CL-PHASE-TRANSITIONS 7 | 25 / 52 / 70 / 87 K spread |
| P-42 | Thickness/layer number determination | T-VAN-DER-WAALS 1 | 58 and 55 nm |
| P-43 | Bubbles, wrinkles, clean probed region | T-VAN-DER-WAALS 4 | RMCD/SNVM flakes |
| P-44 | Processing history and air exposure | T-VAN-DER-WAALS 7 | oxidation |
| P-45 | Encapsulation stated | T-VAN-DER-WAALS 8 | h-BN |
| P-46 | Model choice justified | T-MODEL-FITTING 1 | 2θ+4θ, exponential Hc(T) |
| P-47 | Residuals shown | T-MODEL-FITTING 4 | Fig. 2a,b; 3d |
| P-48 | Model comparison criterion | T-MODEL-FITTING 5 | 2θ vs 2θ+4θ |
| P-49 | Fitted uncertainties | T-MODEL-FITTING 7 | all fits |
| P-50 | Yield; best vs typical specimen | T-REPRODUCIBILITY 1 | single flakes |
| P-51 | Sources of sample variation | T-REPRODUCIBILITY 3 | ordering temperatures |
| P-52 | Ageing and degradation | T-REPRODUCIBILITY 5 | oxidation after cycling |
| P-53 | Remanent field of magnet | T-SAMPLE-ENVIRONMENT 1 | 10 Oe ZFC, RMCD loops |
| P-54 | Thermal/field history, FC/ZFC | T-SAMPLE-ENVIRONMENT 2 | Fig. 2d–f |
| P-55 | Sweep direction and rate | T-SAMPLE-ENVIRONMENT 3 | loops, SNVM series |
| P-56 | Atmosphere and exposure | T-SAMPLE-ENVIRONMENT 5 | air-sensitive flakes |

## Part B: Reference triage

The paper's 54 references were looked up through Crossref (bibliographic queries) and then checked with `scripts/verify_citations.py`: 52 match, 2 mismatch (minor), no correction or retraction notices reported.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [36] Wang et al., Chem. Mater. 2021 | Basis of the material, synthesis, structure, prior easy-axis result, "glassy spin dynamics" | p. 2, 3, 5 | matches (doi:10.1021/acs.chemmater.1c02670) | none | high |
| [37] Sun et al., ACS Mater. Lett. 2026 | Source of powder Tc ≈ 25 K and of exfoliation/dry-transfer method | p. 2, 3, 5, 7 | matches (doi:10.1021/acsmaterialslett.6c00096) | none | high |
| [38] DeGayner et al., JACS 2017 | Support for Tc enhancement by ligand reduction in related frameworks | p. 2 | matches | none | medium |
| [39] Jeon et al., JACS 2015 | Cited with [38] for Tc enhancement by ligand reduction | p. 2 | matches | none | medium |
| [19] Lobo-Checa et al., Nat. Commun. 2024 | Prior XMCD evidence of order in an on-surface 2D MOF (described as ferrimagnetic) | p. 2 | matches | none | medium |
| [32] Neziri et al., Adv. Sci. 2025 | As [19] | p. 2 | mismatch: first author recorded as "Isufi Neziri" | none | medium |
| [52] Thiel et al., Science 2019 | NV-microscopy precedent for imaging 2D magnets | p. 6 | matches | none | medium (method benchmark for the edge-contrast interpretation) |
| [21] López-Cabrelles et al., Nat. Chem. 2018 | Prior antiferromagnetic order in thin MOF flakes | p. 2 | matches | none | low (context) |
| [47], [48] Vértesy et al. | Basis of the exponential Hc(T) form | p. 5 | matches | none | low (empirical form only) |
| [41], [42], [43], [44] | Explanations for outlier points and the fourfold term | p. 3–4 | [42] mismatch: year cited 2018, record 2019 (vol. 55 is 2019) | none | low |
| [50], [51] | SNVM iso-B method | p. 6 | matches | none | low |

Background, low priority: [1]–[18], [20], [22]–[31], [33]–[35], [40], [45], [46], [49], [53], [54]. All records match (for [22] Crossref returned the ChemRxiv preprint of the same title; the JACS record was not separately confirmed). Ref. [7] is cited as 2021 (issue year); its online date is 2020, which the script accepted.

### Incomplete or placeholder citations

None. All in-text numbers 1–54 have entries.

### Relevant work not cited

None that this run could name with a verified source. The paper's own ref. [39] (opened at abstract level) is relevant beyond the use the paper makes of it: it reports that solvation alone changes the ordering temperature of a closely related iron–chloranilate framework from 26 to 80 K, which bears on the spread of ordering temperatures in this paper (see C-08, B-10).

### Reading list for Phase 4 (fixed in Phase 2)

[36], [37], [38], [39], [19], [32], [52].
