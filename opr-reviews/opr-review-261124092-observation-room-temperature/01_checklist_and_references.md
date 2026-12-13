# Phase 1: Checklist and reference triage

Part A was written in the main agent (no sub-agent: the paper is short and the card set small).

## Part A: Checklist

### Cards selected

Core (all): `plugin/skills/open-paper-reviewer/references/checklists/core/availability.md`, `plugin/skills/open-paper-reviewer/references/checklists/core/uncertainty.md`, `plugin/skills/open-paper-reviewer/references/checklists/core/controls.md`, `plugin/skills/open-paper-reviewer/references/checklists/core/processing.md`, `plugin/skills/open-paper-reviewer/references/checklists/core/evidence.md`, `plugin/skills/open-paper-reviewer/references/checklists/core/consistency.md`, `plugin/skills/open-paper-reviewer/references/checklists/core/statistics.md`.

Technique and claim cards:
- `plugin/skills/open-paper-reviewer/references/checklists/physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): claims a ferroic (antiferroelectric) ground state.
- `plugin/skills/open-paper-reviewer/references/checklists/physics/condensed-matter/phase-transitions.md` (CL-PHASE-TRANSITIONS): claims strain- and field-driven AFE-to-FE transitions and phase coexistence.
- `plugin/skills/open-paper-reviewer/references/checklists/physics/condensed-matter/vibrational-spectroscopy.md` (T-VIBRATIONAL-SPECTROSCOPY): Raman P1 mode used for phase identification.
- `plugin/skills/open-paper-reviewer/references/checklists/physics/condensed-matter/van-der-waals-materials.md` (T-VAN-DER-WAALS): exfoliated flakes, transfer, strain on nanowire, graphene contacts.
- `plugin/skills/open-paper-reviewer/references/checklists/physics/optics-photonics/nonlinear-optics.md` (T-NONLINEAR-OPTICS): SHG as the main probe.
- `plugin/skills/open-paper-reviewer/references/checklists/physics/condensed-matter/crystal-growth.md` (T-CRYSTAL-GROWTH): CVT growth; phase identity of crystals.
- `plugin/skills/open-paper-reviewer/references/checklists/physics/condensed-matter/scanning-probe-microscopy.md` (T-SCANNING-PROBE): AFM heights feeding the strain estimate.
- `plugin/skills/open-paper-reviewer/references/checklists/physics/methods/sample-environment.md` (T-SAMPLE-ENVIRONMENT): strain and electric field at the sample, hysteresis in bias sweeps, atmosphere.
- `plugin/skills/open-paper-reviewer/references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one flake, hybrid or device per experiment; ageing.
- `plugin/skills/open-paper-reviewer/references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): P1 peak fitting into two components; linear fit in Fig. 3g.
- `plugin/skills/open-paper-reviewer/references/checklists/physics/methods/image-analysis.md` (T-IMAGE-ANALYSIS): quantities from SHG and Raman maps.

Techniques with no card: incident-angle-dependent SHG microscopy and in-situ electro-optic SHG under bias (covered by ad hoc items P-37 to P-40).

### Items

| # | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the SHG maps, Raman maps and spectra available as data? | C-AVAILABILITY 1 | All figures |
| P-2 | Is the P1 peak-fitting and ratio-map analysis described well enough to repeat? | C-AVAILABILITY 2, C-PROCESSING 1 | Fig. 3d–g, Fig. S4 |
| P-3 | Do the period (~1.5 µm), peak positions, phase fractions (87%, 93%), strain (0.26%) and critical field (~20 kV/cm) carry uncertainties? | C-UNCERTAINTY 1–2 | p. 5, 8, 10, 12 |
| P-4 | Is the Raman shift axis calibrated and the resolution stated relative to the 5.7 cm-1 P1 splitting? | C-UNCERTAINTY 3, T-VIBRATIONAL-SPECTROSCOPY 2 | Fig. 3c |
| P-5 | Is there a control in which the effect should be absent: substrate, bare AgNW, unbiased device, positive bias? | C-CONTROLS 1 | Figs 2, 4, 5 |
| P-6 | How were the flakes, map points and representative positions S1–S7 chosen? | C-CONTROLS 2, C-STATISTICS 3, T-IMAGE-ANALYSIS 7 | Figs 1–3 |
| P-7 | For each headline interpretation, is each ordinary alternative excluded by a measurement (sub-spot 180° domains, paraelectric phase, degradation, strain, near-field enhancement, EFISH, heating, ion migration)? | C-CONTROLS 3 | Figs 2–5 |
| P-8 | Is the evidence for the tier-3 claim (stable intrinsic RT AFE) strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | H1, H3, H9 |
| P-9 | Does more than one independent kind of measurement identify the AFE phase (e.g. diffraction, STEM, polarization–field loops)? | C-EVIDENCE 2 | H1 |
| P-10 | Are abstract and conclusion statements matched to body results, with the same qualifications? | C-EVIDENCE 3 | Abstract, Conclusion |
| P-11 | Is any value beyond established limits (e.g. critical field vs theory) noted? | C-EVIDENCE 4 | p. 12 |
| P-12 | Does each quantity have the same value across text and figures (e.g. the 10 V threshold statements, Fig. 5f)? | C-CONSISTENCY 1, 3 | p. 11–12 |
| P-13 | Can Eq. (1) and 10 V / 5 µm = 20 kV/cm be recomputed? | C-CONSISTENCY 2 | p. 10, 12 |
| P-14 | Do figures show what the text says (stripes, correlation, two-fold pattern, hysteresis)? | C-CONSISTENCY 3 | Figs 1–5 |
| P-15 | Are any panels duplicated? | C-CONSISTENCY 4 | Figs 1–5 |
| P-16 | Are raw data and processing for SHG intensities (background, integration) shown? | C-PROCESSING 2–3 | Figs 2–5 |
| P-17 | How many independent flakes, hybrids and devices were measured; how many showed the effect? | C-STATISTICS 1, T-REPRODUCIBILITY 1–2 | All |
| P-18 | Is the scatter in Fig. 3g consistent with the measurement, and are all points shown? | C-STATISTICS 4 | Fig. 3g |
| P-19 | Is the AFE order shown to be static, long-range and of the bulk, not a surface layer or short-range? | CL-EXOTIC-GROUND-STATES 1–2 | H1 |
| P-20 | Is disorder, degradation or a secondary phase excluded as the origin of the SHG-silent, P1L-rich regions? | CL-EXOTIC-GROUND-STATES 2, 4 | Fig. 3 |
| P-21 | Is there structural evidence for the claimed symmetry (C2/c vs C2 vs C2/m), and switching evidence beyond SHG? | CL-EXOTIC-GROUND-STATES 5 | H1, H7 |
| P-22 | Is the order parameter (staggered polarization) measured by a probe that couples to it directly? | CL-PHASE-TRANSITIONS 1 | H1, H6, H7 |
| P-23 | Is the hysteresis in Fig. 5 shown to belong to the sample, with sweep rate and dwell stated? | CL-PHASE-TRANSITIONS 4, T-SAMPLE-ENVIRONMENT 3 | Fig. 5 |
| P-24 | Is the spatial phase coexistence characterised, and its origin (strain, composition) examined? | CL-PHASE-TRANSITIONS 7 | Figs 1, 3 |
| P-25 | Is laser heating excluded for Raman (power, spot, exposure) and for SHG at 10 mW? | T-VIBRATIONAL-SPECTROSCOPY 1, T-NONLINEAR-OPTICS 7 | Fig. 3, Fig. S5 |
| P-26 | Is the P1 two-component fit justified (lineshape, constraints, residuals, uncertainties)? | T-VIBRATIONAL-SPECTROSCOPY 3, T-MODEL-FITTING 1, 4, 7 | Fig. 3c, S4 |
| P-27 | Is the P1L band assigned to the AFE phase on a firm basis, and are competing assignments (degradation, strain, defect) excluded? | T-VIBRATIONAL-SPECTROSCOPY 4, 6 | Fig. 3 |
| P-28 | Is the I(P1H)/I(P1L) ratio a valid quantitative proxy (height vs area, same substrate, range of validity)? | T-VIBRATIONAL-SPECTROSCOPY 7 | Fig. 3f–g |
| P-29 | Are polarization geometries for Raman axis assignment stated and angular data shown? | T-VIBRATIONAL-SPECTROSCOPY 5 | Figs 1d, 4c, 5b |
| P-30 | Is the flake thickness determined, and are few-layer flakes shown? | T-VAN-DER-WAALS 1 | Fig. S3 |
| P-31 | Are bubbles, wrinkles and folds located in the hybrid and device? | T-VAN-DER-WAALS 4 | Figs 4d, 5b |
| P-32 | Is strain measured (e.g. Raman shift) rather than only estimated, and separated from other effects? | T-VAN-DER-WAALS 5, T-SAMPLE-ENVIRONMENT 4 | Fig. 4 |
| P-33 | Are contacts characterised and separated from the channel response? | T-VAN-DER-WAALS 6 | Fig. 5 |
| P-34 | Are processing history and air exposure stated, and is stability shown? | T-VAN-DER-WAALS 7, T-SAMPLE-ENVIRONMENT 5, T-REPRODUCIBILITY 5 | All |
| P-35 | Is the SHG signal shown to be SHG (wavelength, quadratic power dependence, polarization) and the substrate measured alone? | T-NONLINEAR-OPTICS 6 | Figs 2, 4, 5 |
| P-36 | Are pump parameters (pulse width, repetition rate, spot, intensity) at the sample stated? | T-NONLINEAR-OPTICS 4 | Methods |
| P-37 | Has electric-field-induced SHG (EFISH, χ(3)·E) been separated from a field-induced phase transition (e.g. by its linear-in-E amplitude, sign change with bias, absence of hysteresis)? | ad hoc; benchmark: R. W. Terhune, P. D. Maker, C. M. Savage, PRL 8, 404 (1962) | Fig. 5 |
| P-38 | Is the incidence-angle dependence corrected for instrumental collection efficiency and Fresnel factors? | ad hoc; benchmark: unverified judgement (standard practice in angle-resolved SHG) | Fig. 2 |
| P-39 | Are the AgNW near-field (plasmonic) enhancement and strain-gradient (flexoelectric) SHG excluded, e.g. by a control on a dielectric nanowire? | ad hoc; benchmark: ref. 45 of the paper (TiO2 nanowire, dielectric template) | Fig. 4 |
| P-40 | Is the magnitude of the induced SHG compared with that of FE regions, to estimate the converted fraction? | ad hoc; benchmark: none needed (logic) | Figs 4, 5 |
| P-41 | Were phase purity, composition and structure of the CVT crystals verified (XRD, EDS)? | T-CRYSTAL-GROWTH 3, 5, 8 | Fig. S1 |
| P-42 | Are AFM heights (bump t ≈ 92 nm vs wire 56 nm) consistent and interpreted with residue/tenting in mind? | T-SCANNING-PROBE 2 | Fig. 4e |

Dropped as not applicable: C-STATISTICS 2 (no significance tests); CL-EXOTIC-GROUND-STATES 3, 6, 7, 8 (no spin liquid, dielectric, density-wave or nematic claims); CL-PHASE-TRANSITIONS 2, 3, 5, 6 (no transition temperature, thermodynamics, exponents or QCP claimed); T-VIBRATIONAL-SPECTROSCOPY 8 (no IR); T-VAN-DER-WAALS 2, 3, 8 (no twisted or encapsulated stacks); T-NONLINEAR-OPTICS 1–3, 5 (no efficiency, coefficient, phase matching or χ(3) value claimed); T-SAMPLE-ENVIRONMENT 1–2 (no magnetic field or thermal history); T-REPRODUCIBILITY 6–7; T-MODEL-FITTING 2, 3, 5, 6, 8 (folded into P-26); T-IMAGE-ANALYSIS 1–6, 8 except as covered by P-6 and P-16; T-CRYSTAL-GROWTH 1–2, 4, 6–7 (CVT conditions are given; other items folded into P-41); T-SCANNING-PROBE 1, 3–8.

## Part B: Reference triage

Records checked with `scripts/verify_citations.py` on DOIs found through Crossref bibliographic queries (all 45 references). Summary: 44 match; ref. 28 reported as a mismatch on year only because the paper gives no year ("n/a"); the record (Advanced Science, 2026, doi:10.1002/advs.76461) otherwise agrees. Ref. 37 carries a correction notice (doi:10.1002/adfm.77390); no claim of the paper leans on it beyond background. No retractions found.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 41 Huang et al., APL 124, 111901 (2024), doi:10.1063/5.0195089 | Main support for assigning the 156 cm-1 P1L mode to the AFE phase, and for prior thermally induced AFE | p. 3, p. 7 | matches | none | high |
| 39 Chen et al., APL 126, 212102 (2025), doi:10.1063/5.0259650 | Support for P1H/P1L assignment and for strain tuning of the FE/AFE transition | p. 3, p. 7, p. 9 | matches | none | high |
| 45 Li et al., Nano Lett. 19, 4195 (2019), doi:10.1021/acs.nanolett.9b01933 | Source of the thin-film bending model, Eq. (1); also cited for a 156 cm-1 P1 mode in air-exposed NbOCl2 | p. 8, p. 10 | matches | none | high |
| 43 Ye et al., Nat. Commun. 14, 5911 (2023), doi:10.1038/s41467-023-41383-7 | Support for "NbOCl2 stabilizes in ferroelectric and antiferroelectric ordered states" | p. 4 | matches | none | high |
| 17 Jia et al., Nanoscale Horiz. 4, 1113 (2019), doi:10.1039/c9nh00208a | Theoretical basis: FE (C2) / AFE (C2/c) / PE structures | p. 4–5 | matches | none | high |
| 40 Mao et al., Chin. Phys. Lett. 43, 010703 (2026), doi:10.1088/0256-307x/43/1/010703 | Theoretical prediction of shear-strain RT AFE and of field-driven AFE-to-FE | p. 3, p. 11 | matches | none | high |
| 19 Guo et al., Nature 613, 53 (2023), doi:10.1038/s41586-022-05393-7 | Raman mode positions P1–P5; NbOCl2 nonlinear optics | p. 3, p. 5 | matches | none | medium |
| 28 Wang et al., Adv. Sci. (2026), doi:10.1002/advs.76461 | Ion-migration memristive switching, offered as a possible alternative for Fig. 5 | p. 3, p. 12 | mismatch (year missing in paper) | none | medium |
| 23 Zhang et al., Nano Lett. 26, 482 (2026), doi:10.1021/acs.nanolett.5c05345 | Method: axis determination from polarized Raman | p. 5 | matches | none | medium |
| 18 Liu et al., ACS Nano 17, 7170 (2023), doi:10.1021/acsnano.2c09267 | Prior evidence of FE in NbOCl2 | p. 3 | matches | none | medium |
| 42 Dansou et al., Phys. Rev. Mater. 9, 114001 (2025), doi:10.1103/sbcn-pkv4 | Background: photoinduced transitions in NbOX2 | p. 3 | matches | none | low |
| 26 Zhao et al., APL 128, 233104 (2026), doi:10.1063/5.0340636 | Method: CVT growth | p. 13 | matches | none | low |

Background, low priority (records checked, all match unless noted): refs 1–16, 20–22, 24, 25, 27, 29–38, 44. Ref. 37 carries a correction notice. Ref. 13's Crossref issue year is 2024 (online) versus 2025 in the paper (volume year); not an error of substance.

### Incomplete or placeholder citations

- Ref. 28 has no year, volume or pages ("Advanced Science n/a (n/a), e76461").
- Ref. 45 (MoS2/TiO2 nanowire SHG) is cited on p. 7–8 for "A P1 Raman mode at 156 cm-1 has been reported for NbOCl2 flakes after being placed in the air for several weeks"; its title gives no indication it concerns NbOCl2. To be checked in Phase 4.
- Ref. 33 (birefringent oxyhalides, J. Phys. Chem. C 2024) is cited for "electromechanical actuation" of antiferroelectrics (p. 3); the title does not match the statement. Background only.

### Relevant work not cited

- R. W. Terhune, P. D. Maker, C. M. Savage, "Optical harmonic generation in calcite", Phys. Rev. Lett. 8, 404 (1962), doi:10.1103/PhysRevLett.8.404 — the first observation of electric-field-induced SHG in a centrosymmetric crystal; a reader would expect EFISH to be discussed as an alternative for Fig. 5.
- R. K. Vasudevan et al., "Ferroelectric or non-ferroelectric: why so many materials exhibit 'ferroelectricity' on the nanoscale", Appl. Phys. Rev. 4, 021302 (2017), doi:10.1063/1.4979015 — on separating ferroic switching from electrochemical and charge-injection effects (card CL-EXOTIC-GROUND-STATES 5 benchmark).
