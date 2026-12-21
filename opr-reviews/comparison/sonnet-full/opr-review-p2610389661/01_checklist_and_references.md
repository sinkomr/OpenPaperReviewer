# Phase 1: Checklist and reference triage

Sub-agents were not available in this run; Part A and Part B were written by the same agent that ran the other phases.

## Part A: Checklist

### Cards selected

Paths are relative to `references/checklists/`.

- Core (all seven): `core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`.
- `physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): the paper reports resistive superconducting onsets.
- `physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): items 1 and 2 (long-range order; order belongs to the main phase and most of the sample) apply to the claim that magnetic order and superconductivity coexist.
- `physics/condensed-matter/high-pressure.md` (T-HIGH-PRESSURE): diamond-anvil and Paris-Edinburgh data throughout. Items 7 (magnetisation) not applicable.
- `physics/condensed-matter/neutron-scattering.md` (T-NEUTRON-SCATTERING): powder neutron diffraction and an ordered moment. Items 6 to 8 (inelastic, absolute spectral weight, SANS) not applicable.
- `physics/condensed-matter/xrd.md` (T-XRD): single-crystal XRD structure refinement and symmetry assignment. Items 3, 5, 7, 8 (powder-specific or film items) not applicable.
- `physics/condensed-matter/transport.md` (T-TRANSPORT): four-probe resistivity. Items 3 and 4 (Hall) not applicable.
- `physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): flux/melt growth and the statement that all measurements are on one batch.
- `physics/methods/large-facilities.md` (T-LARGE-FACILITIES): SOLEIL and ILL data.
- `physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): the headline combines results from different crystals and runs.
- `physics/methods/model-fitting.md` (T-MODEL-FITTING): Rietveld magnetic fits, the T^2 resistivity fits and the IAD analysis.

### Cards considered and dropped

- `physics/condensed-matter/phase-transitions.md`: no transition temperature or critical behaviour is claimed; the structural transition is covered by T-XRD and the magnetic order by the exotic-ground-states items.
- `physics/condensed-matter/inelastic-x-ray-scattering.md` (T-INELASTIC-X-RAY) and `x-ray-absorption.md`: the paper uses non-resonant Kβ emission, which is neither RIXS/IXS nor absorption; handled by ad hoc items below.
- `physics/condensed-matter/magnetometry.md`, `nmr-musr.md`: no magnetometry, NMR or muon data in the paper (their absence matters for the coexistence claim and is raised under P-9).
- `physics/methods/cryogenics-thermometry.md`: temperatures are 2 K and above and no claim rests on thermometry.
- `physics/methods/first-principles-evidence.md`: no calculation is made; calculations of others are only cited.

### Techniques with no card

Fe Kβ x-ray emission spectroscopy with the integrated absolute difference (IAD) analysis. Ad hoc items P-31 to P-34 follow.

### Items

**Core cards**

- P-1 (C-AVAILABILITY 1). Are the data behind the main results available, and where? XES and transport data are "on request"; CCDC and ILL deposits exist for diffraction. Applies to all results.
- P-2 (C-AVAILABILITY 2). Is the analysis described well enough to repeat? Applies to the IAD analysis, the neutron refinement strategy and the Fermi-liquid fits.
- P-3 (C-CONTROLS 1). Is there a comparison where the effect should be absent, shown absent? Applies to the XES reference (FeS2, S = 0), the pressures without superconductivity (5.5 and 9.8 GPa) and the ambient-pressure points.
- P-4 (C-CONTROLS 2). Were steps taken against expectation shaping the data (pre-fixed analysis, blinding)? Applies to the choice of pressures and of the XES window.
- P-5 (C-CONTROLS 3). Is every ordinary alternative to each headline interpretation tested by a measurement? Applies to the orbital-selective interpretation and to coexistence versus phase separation.
- P-6 (C-EVIDENCE 1). For tier-3 claims, is the evidence strong enough to exclude ordinary explanations? Applies to the orbital-selective mechanism and to coexistence.
- P-7 (C-EVIDENCE 2). Does more than one independent kind of measurement support each headline claim? Applies to H-1 to H-4.
- P-8 (C-EVIDENCE 3). Does each conclusion in the abstract match a specific result in the body, stated no more strongly? Applies to "revealing that the two coexist", "evidence for orbital-selective delocalization" and "nearly 80%".
- P-9 (C-EVIDENCE 4). Is any value beyond established limits or far from values reported by others, and is it accounted for? Applies to the pressure of superconductivity (7.5 to 8.2 GPa) and Tc 22 K against earlier reports.
- P-10 (C-PROCESSING 1). Is every processing step described? Applies to XES normalization, IAD window, background and the conversion to S/S0; neutron background subtraction and wavelength rescaling.
- P-11 (C-PROCESSING 2). Is unprocessed data shown or available for headline results? Applies to XES spectra and neutron patterns.
- P-12 (C-PROCESSING 3). Do features survive reasonable changes in processing? Applies to IAD (energy window 7050 to 7060 eV) and to the fit range of the magnetic refinement (2theta up to 35 degrees).
- P-13 (C-STATISTICS 1). Is the number of independent samples stated for each result? Applies to every technique.
- P-14 (C-STATISTICS 2). Are conclusions based on effect sizes with uncertainties? Applies to the moments, S/S0 and the resistance drops.
- P-15 (C-STATISTICS 3). Are analysis choices and the selection of data to show disclosed? Applies to the pressures measured and the "guide to the eye" lines in Fig. 3b.
- P-16 (C-STATISTICS 4). Is the scatter what the measurement should give? Applies to the XES points in Fig. 3b.
- P-17 (C-UNCERTAINTY 1). Does each quantity carry an uncertainty, with its origin? Applies to pressures, moments, S/S0, A, Tc.
- P-18 (C-UNCERTAINTY 2). Are uncertainties carried into derived quantities? Applies to the superconducting range "6.5 ± 1 to 9.0 ± 0.8 GPa" and to the comparison of ordered and local moments.
- P-19 (C-UNCERTAINTY 3). Is the calibration of each instrument and gauge described? Applies to the pressure gauges and the S0 scale.
- P-20 (C-CONSISTENCY 1). Same quantity, same value everywhere? Applies to moments (1.4 versus 1.3 versus "1.3 to 1.5"), Tc (22 versus 24 K), pressures.
- P-21 (C-CONSISTENCY 2). Can derived numbers be recomputed? Applies to the percentages from XES, the superconducting range, the cell volumes and A.
- P-22 (C-CONSISTENCY 3). Do figures show what the text says? Applies to Figs. 1 to 4 and S1 to S3.
- P-23 (C-CONSISTENCY 4). Do separate measurements show separate data? Applies to the XRD, neutron and XES cell or pressure scales.

**Technique and claim cards**

- P-24 (CL-SUPERCONDUCTIVITY 1 and 4). Does resistance fall to zero, and what criterion defines each Tc? Applies to Fig. 4b.
- P-25 (CL-SUPERCONDUCTIVITY 2 and 3). Is there shielding or a bulk thermodynamic signature and a volume fraction? Applies to the superconductivity at 7.5 and 8.2 GPa.
- P-26 (CL-SUPERCONDUCTIVITY 5 and 6). Does the transition move in field and current, and which phase superconducts? Applies to the resistive drops.
- P-27 (CL-EXOTIC-GROUND-STATES 1 and 2). Is the order static, long-range and a property of most of the sample, and is it the same sample that superconducts? Applies to H-1 and H-4.
- P-28 (T-HIGH-PRESSURE 1 and 3). Which gauge and calibration, and was pressure determined at the temperature of the effect? Applies to the ruby-at-room-temperature transport pressures and the Pb marker.
- P-29 (T-HIGH-PRESSURE 4 and 5). Is each medium hydrostatic over the range used, and how large are pressure gradients? Applies to Daphne 7373 and ethanol-methanol at 7 to 10 GPa and to the Paris-Edinburgh sample volume.
- P-30 (T-HIGH-PRESSURE 6). Are leads, insulation and current paths in the DAC described? Applies to the transport cell (insulation of the CuBe or other gasket is not stated).

**Ad hoc (Fe Kβ XES with IAD)** Benchmark sources are in the reference list below and go through Phase 7.

- P-31 (ad hoc). Is the Kβ' satellite or IAD shown to track the local spin in this chemical environment (covalent Fe-S, under strong compression), and are changes in covalency or ligand field excluded as the cause? Benchmark: Lafuerza et al., Inorg. Chem. 59, 12518 (2020), which examines the chemical sensitivity of Kβ and IAD; Vankó et al., J. Phys. Chem. B 110, 11647 (2006) on the Kβ' spin sensitivity (unverified judgement unless opened).
- P-32 (ad hoc). Is the IAD scale anchored (reference compounds of known spin, a stated conversion of S/S0 to µB), so that XES values can be compared with an ordered moment from neutrons? Benchmark: Lafuerza et al. (2020), as above.
- P-33 (ad hoc). Were the measurement temperature and the sample magnetic state the same for XES and for the probe it is compared with? Applies to 300 K XES against 10 to 20 K neutron data. Benchmark: ordering temperatures from refs. 9 and 24 (see Part B).
- P-34 (ad hoc). Are spectra checked for radiation damage and are pressure and gasket background effects on a 10 keV emission measurement addressed? Applies to the DAC XES. Benchmark: none that was opened; an unverified judgement.

**Large-facility, XRD, neutron, transport, growth, reproducibility and fitting cards**

- P-35 (T-NEUTRON 1 and 2). Is the scattering shown to be magnetic and is the stripe model tested against alternatives? Applies to the single reflection near 30 degrees at 5.5, 7.7 and 2 GPa.
- P-36 (T-NEUTRON 3 and 5). How was the moment normalised (which nuclear reflections), and is background (cell, anvils, Pb) separated from the magnetic peak? Applies to Table S2 and Fig. S2.
- P-37 (T-XRD 1 and 6). Is the symmetry change shown by quantified reflections and is the refined model plausible (Table S1: Rint, wR, S)? Applies to Fig. 1 and Table S1.
- P-38 (T-XRD 4). Are lattice parameters and volumes consistent across experiments given the pressure scale? Applies to Table S1 against Table S2.
- P-39 (T-TRANSPORT 1, 2 and 6). Contacts, geometry factor, excitation level and heating at low temperature. Applies to Fig. 4 and Fig. S3.
- P-40 (T-CRYSTAL-GROWTH 1, 5 and 8). Growth details, measured composition, and which specimen each measurement used. Applies to the single-batch statement; Fe excess in the charge (1:2.05:3).
- P-41 (T-REPRODUCIBILITY 1 to 3). How many crystals and runs, and is variability between samples (including non-superconducting samples reported by others) addressed? Applies to all headline results.
- P-42 (T-LARGE-FACILITIES 3, 4 and 7). Resolution, background and instrument configuration. Applies to D1B against D20 patterns rescaled to a common wavelength, and to XES resolution.
- P-43 (T-MODEL-FITTING 1, 4 and 7). Is the quadratic model justified, are residuals shown, and are parameter uncertainties given? Applies to Fig. S3 and to the Rietveld magnetic fits (R(mag)).

## Part B: Reference triage

Record checks were run with `scripts/verify_citations.py` on the 44 reference entries with the DOIs found for them (one list; output in the work folder), then by hand for entries the script flagged. Result: 43 records exist; ref. 18 has no record at the DOI its volume and page imply (Crossref 404); ref. 16's record at the cited volume and page is a different paper (see below). No notices (correction, concern, retraction) were reported by the script for any record. Records were not checked for the six SI references beyond those that duplicate main-text references.

### References the argument leans on

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 9 Takahashi et al., Nat. Mater. 14, 1008 (2015) | Source of ambient magnetic properties, insulator-to-metal transition and superconductivity in BaFe2S3; comparison for pressure scale; quoted for "Tc ≈ 24 K" | Intro p. 2; Results p. 3, 4; Methods p. 7 | matches | none found | high |
| 24 Chi et al., PRL 117, 047003 (2016) | Source of the TN anomaly and the moment jump near 1 GPa that the structural transition is said to explain; "previous studies limited to low pressure" | Results p. 2; Discussion p. 6 | matches | none found | high |
| 22 Zheng et al., Commun. Phys. 5 (2022) | Source for BaFe2Se3 ordered moment under pressure, the "reduction of local moment without proportional suppression of order" and the Se versus S comparison | Intro p. 2; Discussion p. 6 | matches | none found | high |
| 16 Caron et al., "Magnetic order in the iron-based spin-ladder compound BaFe2S3", PRB 85, 180405(R) (2012) | Source of TN, moment and synthesis route | Intro p. 2; Methods p. 7 | mismatch: the record at PRB 85, 180405(R) is Caron et al., "Orbital selective magnetism in the spin-ladder iron selenides Ba1-xKxFe2Se3" | none found | high (source of numbers) |
| 11 Yamauchi et al., PRL 115, 246402 (2015) | Prior transport under pressure; source of a 24 K superconducting phase | Intro p. 2 (as a pair with 9, 10) | matches (metadata only) | an erratum exists for this paper (PRL 116, 159901, noted in Crossref); not opened | medium |
| 28 Vankó et al., J. Phys. Chem. B 110, 11647 (2006) | Basis of "Kβ' intensity scales with the local spin moment" | Results p. 3 | matches | none found | high (basis of method) |
| 29 Lafuerza et al., Inorg. Chem. 59, 12518 (2020) | Basis of the covalency caveat on IAD | Results p. 3; Discussion p. 6 | matches | none found | high (basis of method) |
| 27 Rueff et al., PRB 63, 132409 (2001) | IAD method | Methods p. 7 | matches | none found | medium |
| 40 Strässle et al., PRB 90, 014101 (2014) | Pb equation of state used for the neutron pressure | Methods p. 6 | matches (title states a range up to 8.9 GPa) | none found | high (source of a key number, pressure) |
| 39 Shen et al., High Press. Res. 40, 299 (2020) | Ruby scale | Methods | matches | none found | medium |
| 44 Klotz et al., J. Phys. D 42, 075413 (2009) | Hydrostatic limit of Daphne 7373 | Methods p. 7 | matches | none found | medium |
| 18 Nambu et al., PRB 92, 054520 (2015) | One of several supports for "close to an orbital-selective Mott phase" | Intro p. 2 | not found: no Crossref record at the DOI implied by the volume and page | none | low |
| 10 Ying et al., PRB 95, 241109 (2017) | Prior pressure work on BaFe2Se3 (superconductivity, XES) | Intro | matches | a publisher's note exists (PRB 96, 159903); not opened | low |
| 23 Oubaid et al., Front. Phys. 21, 055201 (2026) | Ambient structure (Pb21m) and sample characterization, by the same group | Results p. 2; Methods p. 6 | matches (record lists no authors) | none found | medium |
| 32 Craco and Leoni, PRB 101, 245133 (2020) | Theory cited for "weakly correlated electrons become increasingly itinerant" in the selenide | Discussion p. 5 | matches | none found | low |

Background references checked and listed on one line: 1 to 8, 12 to 15, 17, 19 to 21, 25, 26, 30, 31, 33 to 38, 41 to 43 have records that match; they are background or technique-description references (low priority). The one exception, ref. 16, is above; ref. 18 not found is above.

### Incomplete or placeholder citations

None found in the text. Two reference-list issues: ref. 16 (record mismatch) and ref. 18 (no record). Reference 23 is cited for "STEM/EDX" and the Pb21m structure, but its content was not accessible in this run.

### Relevant work not cited

- Materne et al., "Bandwidth controlled insulator-metal transition in BaFe2S3: A Mössbauer study under pressure", Phys. Rev. B 99, 020505 (2019), arXiv:1810.11269. A reader would expect it because it follows the local magnetic order of BaFe2S3 to 9.9 GPa (order up to 7.5 GPa, absent at 9.9 GPa), which is the pressure range the paper says earlier work did not reach.
- Zheng et al., "Gradual enhancement of stripe-type antiferromagnetism in the spin-ladder material BaFe2S3 under pressure", Phys. Rev. B 98, 180402 (2018). It is cited in the SI (ref. [6]) but not in the main text, where it is the relevant pressure-dependent neutron work next to ref. 24.
- Sun et al., "Nonsuperconducting electronic ground state in pressurized BaFe2S3 and BaFe2S2.5Se0.5", Phys. Rev. B 101, 205129 (2020), arXiv:2003.10970. It reports high-quality BaFe2S3 samples that did not become superconducting under pressure, which bears on sample dependence.

These sources go through verification in Phase 7 (C-004, C-005, C-006).

### Reading list for Phase 4

Refs 9, 24, 22, 16, 29, 28 (high priority), 40 (high), 11 (medium; only metadata reachable), plus the three uncited sources above where they bear on a verdict. Refs 27, 39, 44 and 23 were not reachable in full text or not needed for a verdict and are marked accordingly.
