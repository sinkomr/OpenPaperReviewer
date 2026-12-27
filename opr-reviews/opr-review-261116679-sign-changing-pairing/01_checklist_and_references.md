# Phase 1: Checklist and reference triage

Run in a single agent (no sub-agent tool was available in this session).

## Part A: Checklist

### Cards selected

- Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.
- `references/checklists/physics/condensed-matter/stm-sts.md` (T-STM-STS): all data are STM images, spectra and conductance maps, including QPI.
- `references/checklists/physics/condensed-matter/thin-film-growth.md` (T-THIN-FILM-GROWTH): films grown by MBE.
- `references/checklists/physics/methods/first-principles-evidence.md` (T-FIRST-PRINCIPLES-EVIDENCE): DFT supports the Fe-vacancy assignment (S4).
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): the DBS-QPI result rests on one defect in the main text (plus two in S16-S17).
- `references/checklists/physics/methods/image-analysis.md` (T-IMAGE-ANALYSIS): numbers extracted from Fourier-processed, symmetrized scanning-probe maps.
- `references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): the nonmagnetic claim rests on applied magnetic field; air transfer of samples.

Considered and not selected: CL-SUPERCONDUCTIVITY (the paper does not claim a new superconductor; Tc is cited from ref. 28), T-CRYOGENICS-THERMOMETRY (the 400 mK data are in the missing S6; energy resolution is covered by T-STM-STS item 5), T-ARPES (ARPES only cited).

Techniques with no card: phase-sensitive inference of pairing symmetry from impurity bound states and defect-bound-state QPI. Ad hoc items AH-1 to AH-4 below cover it.

### Items

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data behind main results available with an identifier? | C-AVAILABILITY 1 | Data availability p. 12 |
| P-2 | Is the analysis (phase-referenced FT, integration) described well enough to repeat, or is code available? | C-AVAILABILITY 2 | Methods Eqs. 1-3; Fig. 5 |
| P-3 | Same quantity, same value everywhere? | C-CONSISTENCY 1 | Integration window units; symmetry of ±4.4 meV states; bound-state energies |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | Zeeman splitting, defect densities, 20 meV shift |
| P-5 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1-5 |
| P-6 | Separate measurements show different data? | C-CONSISTENCY 4 | Figs. 2 and 5 (same defect?), Fig. 1e |
| P-7 | Control comparison where the effect should be absent? | C-CONTROLS 1 | 77 K normal-state maps (S9); defect-free regions |
| P-8 | Protection against expectation (selection of defects shown)? | C-CONTROLS 2 | Choice of defect for Fig. 5 |
| P-9 | Each ordinary alternative tested by a measurement? | C-CONTROLS 3 | Magnetic impurity in s++; form-factor origin of sign; setpoint effect |
| P-10 | Evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | "unambiguous evidence", plain s-wave ruled out |
| P-11 | Independent lines of evidence for headline? | C-EVIDENCE 2 | Bound states + field + DBS-QPI |
| P-12 | Conclusions no stronger than results? | C-EVIDENCE 3 | Abstract, Discussion |
| P-13 | Values beyond established limits? | C-EVIDENCE 4 | Gap and Tc values |
| P-14 | Every processing step described? | C-PROCESSING 1 | FFT symmetrization, background subtraction, phase referencing, centring |
| P-15 | Unprocessed data shown? | C-PROCESSING 2 | Figs. 4, 5 |
| P-16 | Robust to processing choices? | C-PROCESSING 3 | Integration windows (S15) |
| P-17 | Number of independent units stated? | C-STATISTICS 1 | 70 defects; 1 defect for DBS-QPI; number of films |
| P-18 | Effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 5i, Fig. 3g |
| P-19 | Analysis choices disclosed (defects shown, windows)? | C-STATISTICS 3 | Fig. 3g subset; window choice |
| P-20 | Scatter consistent with measurement? | C-STATISTICS 4 | Fig. 3g, Fig. 5i |
| P-21 | Uncertainties stated? | C-UNCERTAINTY 1 | Bound-state energies, Δ values |
| P-22 | Uncertainties propagated? | C-UNCERTAINTY 2 | Integrated g_pr |
| P-23 | Calibration described? | C-UNCERTAINTY 3 | Energy resolution (Pb, S5); lateral calibration |
| P-24 | Signal recorded and its reading as LDOS justified? | T-STM-STS 1 | All maps |
| P-25 | Tip and junction condition, multiple tips? | T-STM-STS 2 | Methods |
| P-26 | Surface identified, relation to bulk? | T-STM-STS 3 | Se-terminated monolayer |
| P-27 | Setpoint and acquisition mode reported; features robust to setpoint? | T-STM-STS 4 | Figs. 2, 5 (12 mV setpoint) |
| P-28 | Temperature and modulation stated; features resolved? | T-STM-STS 5 | Field dependence at 4.3 K and 400 mK |
| P-29 | Tip-induced band bending | T-STM-STS 6 | Dropped: metallic sample |
| P-30 | How energies were extracted, with uncertainty and spread? | T-STM-STS 7 | Bound-state energies, Fig. 3f |
| P-31 | Calibration, drift, processing before Fourier analysis? | T-STM-STS 8 | Figs. 4, 5 |
| P-32 | Growth conditions repeatable? | T-THIN-FILM-GROWTH 1 | Methods |
| P-33 | Thickness/monolayer coverage determined? | T-THIN-FILM-GROWTH 2 | Fig. 1a |
| P-34 | Composition measured or assumed? | T-THIN-FILM-GROWTH 4 | Se-rich growth, Se capping |
| P-35 | Signal from film not substrate? | T-THIN-FILM-GROWTH 7 | Dropped in effect: STM probes top layer; kept as not applicable |
| P-36 | DFT functional and settings stated and justified? | T-FIRST-PRINCIPLES-EVIDENCE 1 | S4 |
| P-37 | DFT structural model matches the defect; alternatives computed? | T-FIRST-PRINCIPLES-EVIDENCE 3 and 7 | Fe vacancy vs Se_Fe |
| P-38 | Yield: how many films and defects, typical vs best? | T-REPRODUCIBILITY 1 | Defects for Fig. 5 |
| P-39 | Independent preparations? | T-REPRODUCIBILITY 2 | Number of films |
| P-40 | Variation related to measured properties? | T-REPRODUCIBILITY 3 | Fig. 3 doping correlation |
| P-41 | Handling details (air transfer, anneal)? | T-REPRODUCIBILITY 4; T-SAMPLE-ENVIRONMENT 5 | Methods |
| P-42 | Comparison with other laboratories considers differences? | T-REPRODUCIBILITY 6 | Refs. 13, 21, 22 |
| P-43 | Drift, scan lines, probe shape in scanned images? | T-IMAGE-ANALYSIS 4 | Fig. 5 phase |
| P-44 | Processing that could create features (symmetrization, masking)? | T-IMAGE-ANALYSIS 5 | Fig. 4 |
| P-45 | Choice of fields of view and defects? | T-IMAGE-ANALYSIS 7 | Fig. 5, S16-S17 |
| P-46 | Magnetic field at the sample determined? | T-SAMPLE-ENVIRONMENT 1 | Fig. 1e-f, S6 |
| AH-1 | Does the field test discriminate a magnetic from a nonmagnetic scatterer at the stated resolution, and does the expected Zeeman behaviour of each scenario (shift for a spin-polarised state, splitting for a Kramers doublet) get compared with the data? Benchmark C-003, C-007. | ad hoc | B-02 to B-06, F-05 |
| AH-2 | Is spatial electron-hole asymmetry of a bound state specific to sign-changing gaps, or common to all Bogoliubov bound states including magnetic-impurity states in s-wave superconductors? Benchmark C-001, C-002. | ad hoc | C-08, C-10, C-11 |
| AH-3 | For DBS-QPI: is the defect centred precisely at the origin, are the q-regions tied to specific pocket pairs, and is the sign pattern compared with simulations for the competing gap and impurity scenarios? Benchmark C-005, C-009. | ad hoc | E-03, E-07 |
| AH-4 | Are mechanisms for nonmagnetic in-gap states in sign-preserving superconductors with incipient bands considered? Benchmark C-008. | ad hoc | C-11, F-02 |

Items dropped as plainly not applicable: T-STM-STS 6 (band bending; FeSe/STO is metallic), T-THIN-FILM-GROWTH 3, 5, 6, 8 (no RHEED, strain, interface or ALD claims), T-FIRST-PRINCIPLES-EVIDENCE 2, 4, 5, 6 (DFT only in missing S4; folded into P-36/P-37), T-REPRODUCIBILITY 5, 7, T-IMAGE-ANALYSIS 1, 2, 3, 6, 8, T-SAMPLE-ENVIRONMENT 2, 3, 4. P-29 and P-35 are kept in the list but are expected to be "not applicable".

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on all 37 references, with identifiers taken from the published article's metadata (nature.com) and arXiv ids for refs. 24-25.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [1] Balatsky et al., RMP 78, 373 (2006) | Theoretical basis for impurity bound states and their particle/hole components | Intro p. 1-2; p. 6 | matches | none | high |
| [13] Fan et al., Nat. Phys. 11, 946 (2015) | Comparison: plain s-wave in the same material | Intro p. 2-3; p. 8; Discussion | matches | none | high |
| [21] Liu et al., PRB 97, 024502 (2018) | Comparison; dumbbell defect identity; nonmagnetic adatoms | pp. 3, 4, 10 | matches | none | high |
| [24] Chi et al., arXiv:1710.09089 | Basis of DBS-QPI method | pp. 3, 8, 11 | matches | none | high |
| [25] Chi et al., arXiv:1710.09088 | Basis of DBS-QPI method and phase referencing | pp. 3, 8, 11 | matches | none | high |
| [26] Gu et al., PRB 98, 134503 (2018) | Method precedent; integration window; comparison | pp. 3, 8, 9 | matches | none | high |
| [31] Li et al., Nat. Phys. 8, 126 (2012) | Comparison: Zeeman shift of magnetic Fe vacancy | p. 5 | matches | none | high |
| [22] Liu et al., PRL 123, 036801 (2019) | Comparison: Pb adatom bound states | pp. 3, 10 | matches | none | medium (not read: no open copy found) |
| [23] Chen et al., PRB 94, 054524 (2016) | Weak scattering puts states near gap edge | p. 3 | matches | none | medium |
| [28] Yang et al., Nat. Commun. 10, 85 (2019) | Source of Tc = 60 K | p. 4 | mismatch: the paper gives "10, 1–7" with no article number; the DOI in the published article's metadata (10.1038/s41467-018-07882-8) resolves to a different paper; correct record found by title search: doi:10.1038/s41467-018-08024-w, article 85 | none | medium |
| [29] Huang et al., Nano Lett. 16, 4224 (2016) | Dumbbell defects identity | p. 4 | matches | none | medium |
| [33] Chi et al., PRB 94, 134515 (2016) | Comparison: pinned bound states in LiFeAs | p. 7 | matches | none | low |
| [35] Du et al., Nat. Phys. 14, 134 (2018) | Integration window of another work | p. 9 | matches | none | low |
| [37] Ge et al., Nano Lett. 19, 2497 (2019) | Further discrimination of s± vs d | p. 10 | matches | none | low |

Background, low priority: [2]-[4], [6]-[12], [14]-[20], [27], [30], [32], [34], [36]. Records match except: [5] Hirschfeld, C. R. Phys. 17, 197 (2016): year differs (record dated 2015 online) and the record carries an erratum, doi:10.1016/j.crhy.2016.06.001 (not relevant to any claim here); [6] first author printed as "Qing-Yan, W." while the record's first author is Q.-Y. Wang (citation-form error).

### Incomplete or placeholder citations

- [28] has no article number ("Nat. Commun. 10, 1–7 (2019)").
- [24], [25] are cited as preprints "ArXiv: 171009089 Cond-Mat" without the decimal point in the identifier.
- No "[ref]" placeholders; every in-text number has an entry.

### Relevant work not cited

- Gao et al., "In-gap bound states induced by a single nonmagnetic impurity in sign-preserving s-wave superconductors with incipient bands", PRB 96, 220507 (2017) [C-008]: argues that in FeSe-based systems with incipient bands, in-gap states from a single nonmagnetic impurity are "not the definitive evidences for the sign-changing order parameter". Directly addresses the paper's central inference and predates the published version.
- Sharma et al., npj Quantum Mater. 6, 7 (2021) [C-009]: discusses limits of single-impurity phase-resolved analysis (precise centring; bound-state regime). Postdates the 2020 published version but precedes this 2026 posting; listed for readers, not as an omission.

## Reading list for Phase 4 (provisional; fixed in Phase 2)

[1], [13], [21], [24]+[25] (read together), [26], [31].
