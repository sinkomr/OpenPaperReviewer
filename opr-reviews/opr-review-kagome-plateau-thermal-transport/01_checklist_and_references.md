# Phase 1: Checklist and reference triage

Run note: this agent had no tool for spawning sub-agents, so Part A was done in the main context rather than by a card-selector sub-agent (SKILL.md allows a single-agent run).

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards:
- `references/checklists/physics/condensed-matter/thermal-transport.md` (T-THERMAL-TRANSPORT): steady-state κxx and thermal Hall κxy.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): Cernox thermometry below 4 K in fields up to 18 T, calibrated in field.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): all thermal data from one crystal; comparison with another laboratory's crystals.
- `references/checklists/physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): the paper draws conclusions about the low-energy excitations of a candidate quantum plateau/spin-liquid state.

Techniques without a card: none used by this paper lacks one. Magnetization (Fig. 1a) is reproduced from Ref. [22] and is not a measurement of this paper, so the magnetometry card was not selected; its use is checked through the reference deep-dive of [22]. The interpretation of field-dependent phonon scattering has no card; one ad hoc item is added below.

Items dropped as not applicable: T-THERMAL-TRANSPORT 2-5 and 8 (no Seebeck, 3ω, laser flash, electronic/lattice split or zT); T-CRYOGENICS-THERMOMETRY 3 (no electronic device) and 5 (RF heating of wiring is not a plausible issue for a ³He steady-state measurement at 0.4 K and is not raised by any claim); T-REPRODUCIBILITY-ACROSS-SAMPLES 5 and 7 (no ageing claim, no round robin); CL-EXOTIC-GROUND-STATES 1, 2, 5-8 (no claim of long-range order, ferroelectricity, density waves or nematicity); C-CONTROLS 2 (blinding is not standard for this kind of measurement).

### Items

| Item | Question (short) | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | no data statement |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY 2 | κ normalizations, calibration fits, antisymmetrization |
| P-3 | Same quantity, same value everywhere? | C-CONSISTENCY 1 | κ(18 T)/κ(14 T) in Fig. 2 vs Fig. 3; J, gap, Zeeman values vs sources |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | κ/T at 0.8 K; lead conductance ratio; κxy^2D/K0 vs tan θH; Zeeman energy |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Fig. 2 monotonicity at 0.58 K; Fig. 3(a) maxima; Fig. 1(a) "nearly fixed" M |
| P-6 | Separate measurements show different data? | C-CONSISTENCY 4 | Fig. 3(a) diamonds vs Fig. 3(b) diamonds (same sweeps presented twice, labelled as such) |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | 10 and 12 T curves in Fig. 3(a); fields below Hp |
| P-8 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | gap-opening scattering; calibration artefact; disorder |
| P-9 | Is evidence strong enough for the size of the claim? | C-EVIDENCE 1 | "anomalous", "cannot be readily explained" |
| P-10 | Independent lines of evidence? | C-EVIDENCE 2 | κ only; magnetization and specific heat from other crystals |
| P-11 | Conclusions matched to results? | C-EVIDENCE 3 | abstract and summary |
| P-12 | Values beyond established limits? | C-EVIDENCE 4 | κxy vs K0 |
| P-13 | Every processing step described? | C-PROCESSING 1 | normalizations, offsets, antisymmetrization |
| P-14 | Unprocessed data shown? | C-PROCESSING 2 | only normalized ratios in Figs. 2-3; absolute κ/T in Fig. 1(b) |
| P-15 | Robustness to processing choices? | C-PROCESSING 3 | choice of Hp = 14 T as reference |
| P-16 | Number of samples stated? | C-STATISTICS 1 | one crystal, two runs |
| P-17 | Effect sizes with uncertainties? | C-STATISTICS 2 | 2-4% effects with no error bars |
| P-18 | Analysis choices disclosed? | C-STATISTICS 3 | which temperatures shown in Fig. 2 |
| P-19 | Scatter consistent with measurement? | C-STATISTICS 4 | point-to-point scatter in Fig. 2 vs stated 1% |
| P-20 | Uncertainty stated? | C-UNCERTAINTY 1 | κxx none; κxy ±0.03 K0 |
| P-21 | Uncertainty carried through? | C-UNCERTAINTY 2 | calibration error into ΔT |
| P-22 | Calibration described? | C-UNCERTAINTY 3 | in-field Cernox calibration (Appendix) |
| P-23 | Heat-flow accounting, losses | T-THERMAL-TRANSPORT 1 | lead conductance estimate (Appendix) |
| P-24 | Thermal Hall: misalignment removal and residual uncertainty | T-THERMAL-TRANSPORT 6 | antisymmetrization; Fig. 4 |
| P-25 | Attribution of transverse/field-dependent signal to an excitation; phonons excluded? | T-THERMAL-TRANSPORT 7 | κxy constraint; κxx anomaly attribution |
| P-26 | Thermometer, calibration reference and range | T-CRYOGENICS-THERMOMETRY 1 | calibration below and above 1.5 K |
| P-27 | Sensor vs sample temperature | T-CRYOGENICS-THERMOMETRY 2 | silver-wire contacts, contact resistance not measured |
| P-28 | Self-heating of thermometers | T-CRYOGENICS-THERMOMETRY 4 | not stated |
| P-29 | Thermometers in a magnetic field | T-CRYOGENICS-THERMOMETRY 6 | Cernox magnetoresistance calibration |
| P-30 | Time to reach equilibrium | T-CRYOGENICS-THERMOMETRY 7 | not stated |
| P-31 | Yield, best vs typical specimen | T-REPRODUCIBILITY-ACROSS-SAMPLES 1 | one crystal |
| P-32 | Independent preparations | T-REPRODUCIBILITY-ACROSS-SAMPLES 2 | magnetization from same batch, not same crystal |
| P-33 | Characterisation on the sample showing the effect | T-REPRODUCIBILITY-ACROSS-SAMPLES 3 | M(H) and C(H) not on the transport crystal |
| P-34 | Preparation details | T-REPRODUCIBILITY-ACROSS-SAMPLES 4 | "hydrothermal method", no details |
| P-35 | Comparison with other laboratories | T-REPRODUCIBILITY-ACROSS-SAMPLES 6 | Hong et al. [36]; Zheng et al. [40] |
| P-36 | Positive evidence for the specific state, beyond absence of order | CL-EXOTIC-GROUND-STATES 3 | "low-energy degrees of freedom within the plateau" |
| P-37 | Disorder that mimics the claimed behaviour | CL-EXOTIC-GROUND-STATES 4 | OH/Br bond randomness in YCOB |
| P-38 | Is the spin-phonon scattering interpretation tested quantitatively (relaxation-rate or model analysis), rather than argued qualitatively? | ad hoc; benchmark: Hong et al. [36], which extracts τp/τps and fits activated and power-law forms (C-001) | gap-scenario argument, p. 3-4 |

## Part B: Reference triage

Records were checked with `scripts/verify_citations.py` on every reference that has a DOI or arXiv identifier (DOIs found through Crossref). All 40 such references returned "matches" for first author and year; titles were compared by hand where the paper gives none. No correction, expression of concern or retraction was reported on any record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [36] Hong et al., PRB 106, L220406 (2022) | comparison/benchmark; source of numbers (κ/T, 12% suppression, 1.4 K gap, 14-16 T evolution); main independent check of this paper's data | p. 2, p. 3, p. 4 | matches (doi:10.1103/PhysRevB.106.L220406) | none | high |
| [22] Suetsugu et al., PRL 132, 226701 (2024) | source of Fig. 1(a) data; plateau window, temperature robustness, centre near 19 T; basis of the "nearly fixed M" premise | p. 2, p. 3, p. 4 | matches (doi:10.1103/PhysRevLett.132.226701) | none | high |
| [40] Zheng et al., PRX 15, 021076 (2025) | sole support for the specific-heat comparison | p. 4 | matches (doi:10.1103/PhysRevX.15.021076) | none | high |
| [29] He, Yu, Li, PRL 133, 096501 (2024) | theoretical basis: chiral Z3 QSL with vanishing Chern number | p. 2, p. 5 | matches (doi:10.1103/PhysRevLett.133.096501) | none | medium |
| [11] Liu et al., PRB 105, 024418 (2022) | source of a number: interlayer spacing d = 0.60 nm; also J and disorder | p. 2, p. 5 | matches (doi:10.1103/PhysRevB.105.024418) | none | medium |
| [23] Jeon et al., Nat. Phys. 20, 435 (2024) | one of several supports for the 1/9 plateau | p. 2 | matches (doi:10.1038/s41567-023-02318-7) | none | low |
| [24] Zheng et al., PNAS 122, e2421390122 (2025) | one of several supports (quantum-oscillation interpretation) | p. 2 | matches (doi:10.1073/pnas.2421390122) | none | low |
| [14] Chen, Liao, Li, JPCM 37, 233002 (2025) | one of several supports for J and the material | p. 2 | matches (doi:10.1088/1361-648X/add9dc) | none | low |
| [41] Peroni et al., Nucl. Phys. B Proc. Suppl. 78, 573 (1999) | source of a number (manganin κ at 1 K) for the lead-loss estimate | Appendix | matches by Crossref search (doi:10.1016/S0920-5632(99)00606-4, "Thermal conductivity of manganin below 1 K"); verify script not run on it | none found | low |
| [37] Suetsugu et al., arXiv:2407.16208 | one of two supports for same-batch magnetization | p. 2 | matches | none | low |

Background, low priority (record checked, matches, no notices): [2]-[10], [12], [13], [15]-[21], [25]-[28], [30]-[35], [38], [39]. [1] (Springer book chapter) matches doi:10.1007/978-3-642-10589-0_10.

Incomplete or placeholder citations: none. The sentence "The small but finite slope within the plateau regime has been attributed to Dzyaloshinskii-Moriya interactions" (p. 3) carries no citation.

Relevant work not cited: none identified that a reader would specifically expect beyond what is cited. (The bond-randomness analysis of YCOB is in the cited Ref. [11]; the paper cites it for the interlayer spacing and the material but does not discuss the disorder it reports.)
