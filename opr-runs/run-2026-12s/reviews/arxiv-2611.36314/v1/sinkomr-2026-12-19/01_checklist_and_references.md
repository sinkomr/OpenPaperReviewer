# Phase 1: Checklist and reference triage

## Part A: Checklist

Sources: the seven core cards (C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS), no user concerns (standard review, automated run), and ad hoc items for four techniques the headline rests on.

Techniques the paper uses: (1) electrical (S21) readout of a single-IDT LiNbO3 SAW device at one frequency; (2) seed-mediated ZIF-8@ZIF-67 synthesis and its characterization by SEM and XRD; (3) VOC gas-sensing exposure and response reporting; (4) power-law (Freundlich-motivated) fitting of response against concentration; plus RF figure-of-merit extraction (k²_eff, Q). Ad hoc items were written for the first four; the RF figures of merit are covered under item P-25.

No core-card item was dropped: every card applies to this empirical paper. P-7 (blinding) is expected to be answered "not applicable" for an instrument readout with no human scoring.

### Core cards

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind Figs. 2b, 3 and Tables I, II available, and does the paper say where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to redo it: baseline definition, averaging, fit weighting, error-bar definition, concentration axis? | C-AVAILABILITY 2 | Eqs. 1-3, Fig. 3 |
| P-3 | Does each headline quantity (beta, A, S(1 ppm), fold-changes, k²_eff, Q, phase shifts) carry an uncertainty and a stated way of obtaining it? | C-UNCERTAINTY 1 | Table I, II, abstract, p. 2-4 |
| P-4 | Are uncertainties carried into derived quantities (fold-changes, S(1 ppm), the 4.3 ppm crossover)? | C-UNCERTAINTY 2 | abstract, p. 3-4 |
| P-5 | Is the calibration of the readout (VNA) and, separately, of the vapour concentration described? | C-UNCERTAINTY 3 | Sec. II.C |
| P-6 | Is there a control in which the effect should be absent: bare device exposed to the same VOC, blank N2 switch, solvent-residue check? | C-CONTROLS 1 | Sec. II.C, Fig. 3 |
| P-7 | Were order of exposure, device assignment and analysis protected against expectation (randomized concentration order, fixed analysis)? | C-CONTROLS 2 | Sec. II.C |
| P-8 | For the interpretation (electrical loading, dielectric polarization, charge redistribution), is each ordinary alternative (mass or viscoelastic loading, frequency shift of the dip, capacitance of the film, conductivity, offset or drift, kinetics) tested by a measurement? | C-CONTROLS 3 | Sec. III.B, abstract |
| P-9 | Is every processing step between raw S21 and the plotted R described (baseline choice, averaging, absolute value, dB to linear, fit)? | C-PROCESSING 1 | Eq. 1, Fig. 3 |
| P-10 | Are the unprocessed S21 time traces for the key results shown or available? | C-PROCESSING 2 | Fig. 3, Table II |
| P-11 | Do the exponents survive reasonable changes in processing: fit range, an additive offset, weighting, the absolute-value rectification? | C-PROCESSING 3 | Table I |
| P-12 | Is the evidence for each tier-2 claim at the level a careful paper in the field shows (replicates, controls, uncertainties)? | C-EVIDENCE 1 | headline claims |
| P-13 | Does more than one independent kind of measurement support each headline claim (e.g. frequency shift, impedance, gravimetric uptake alongside S21)? | C-EVIDENCE 2 | headline claims |
| P-14 | Does each concluding statement correspond to a specific result stated no more strongly than that result? | C-EVIDENCE 3 | abstract, Sec. III.B, IV |
| P-15 | Is any quoted or plotted value outside an established limit or far beyond others' best values? | C-EVIDENCE 4 | Table I, k²_eff |
| P-16 | Are the same samples named, with the same numbers and units, in abstract, text, tables, figures and conclusion? | C-CONSISTENCY 1 | beta, fold-changes, Table I vs II vs Fig. 3 |
| P-17 | Can the quoted statistics and derived numbers be recomputed from the values given? | C-CONSISTENCY 2 | S(1 ppm), fold-changes, 4.3 ppm, 0.316 mW, 3.3 ns |
| P-18 | Does each figure show what the text says, with labelled axes, units, scale bars? | C-CONSISTENCY 3 | Figs. 1-3 |
| P-19 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 1, 2b |
| P-20 | Is the number of independent units (devices, coating batches, exposure cycles) behind each result stated? | C-STATISTICS 1 | Fig. 3, Tables I-II |
| P-21 | Are conclusions based on effect sizes with uncertainties rather than on bare numbers? | C-STATISTICS 2 | abstract, Table I |
| P-22 | Are analysis choices (data shown, exclusions, fit window, which points) disclosed? | C-STATISTICS 3 | Fig. 3 |
| P-23 | Does the scatter fit the measurement: no larger than error bars say, and no smaller than noise allows? | C-STATISTICS 4 | Fig. 3 |

### Ad hoc items

**Technique 1: electrical (S21) readout of a single-IDT SAW device.** Benchmark: Devkota et al. [C-004] (opened in full: SAW sensor with ZIF-8; mass-loading analysis; on-chip uncoated reference delay line to remove environmental effects), and Fan et al. [C-009] (abstract: surface conductivity changes the acoustic wave velocity, so electrical loading is a recognised separate channel).
- P-24 (ad hoc): Is the sensing response separated into acoustic (frequency or velocity shift, loss) and electrical (static capacitance, conductivity) contributions, e.g. by frequency-resolved spectra or an equivalent-circuit fit under exposure? Applies to Sec. III.B.
- P-25 (ad hoc): Is an uncoated or reference device used to remove temperature, flow and cable effects, and are the RF figures of merit (k²_eff, Q) derived by a stated procedure? Applies to Sec. II.D, Fig. 2b.
- P-26 (ad hoc): Are the two devices compared at the same operating point relative to their own S21 minimum, and is the coating mass matched or measured, so that amplitude differences can be assigned to the material? Applies to Table II, the fold-changes. Benchmark: [C-004] reports that SAW sensitivity increased with film thickness (100 to 300 nm), abstract and full text.

**Technique 2: core-shell MOF synthesis and characterization.** Benchmark: Tang et al., JACS 137, 1572 (2015) [C-011] (abstract opened: core-shell ZIF-8@ZIF-67 prepared by seed-mediated growth). The abstract does not say how the shell was verified, so the requirement in P-27 is an unverified judgement.
- P-27 (ad hoc, unverified judgement): Is a shell shown by a spatially resolved composition measurement (EDS or similar mapping, cross-sectional TEM), given that ZIF-8 and ZIF-67 are isostructural and diffract at the same angles? Applies to Fig. 1, claim A-01.
- P-28 (ad hoc): Are yield, Zn:Co ratio and shell thickness reported, given the reagent amounts in Sec. II.A? Applies to Sec. II.A.

**Technique 3: VOC gas-sensing exposure and reporting.** Benchmark: Matavž et al. [C-001] (opened in full: ppm-level VOC sensing with a ZIF-8 film, with mixtures and water vapour) and [C-004] (reversibility, repeatability, calibration curves).
- P-29 (ad hoc): Is the vapour concentration generated, calibrated and verified, with uncertainty, down to the lowest point? Applies to Sec. II.C.
- P-30 (ad hoc): Are response and recovery time, reversibility, repeatability and baseline noise (detection limit) reported? Applies to Fig. 3 and the "real-time monitoring" claim.
- P-31 (ad hoc): Is selectivity tested against interferents, mixtures and humidity before "discrimination" is claimed? Applies to the discrimination claim.

**Technique 4: power-law fitting and the Freundlich analogy.** Benchmark: none that I opened in full; the method is standard least-squares fitting and the item is an unverified judgement.
- P-32 (ad hoc, unverified judgement): Are fit uncertainties on beta stated, and does the fit window and form (offset, saturation) allow the exponent to be interpreted? Applies to Table I.
- P-33 (ad hoc, unverified judgement): At the partial pressures used (a few Pa or less, relative pressure p/p0 of order 1e-6 to 1e-4), is equilibrium uptake in the Henry's-law regime, so that a strongly sublinear response signals something other than isotherm curvature? Applies to Sec. III.A.

## Part B: Reference triage

Record check by `verify_citations.py` on the 12 references (11 DOIs given; the DOIs of [10], [11], [12] were found by a Crossref search and are not in the paper) plus hand check. Results: 12 of 12 records exist; 11 match; [6] was flagged by the script on first author because the record gives "Li Fan" and the paper "L. Fan": same surname and initial, so I treat it as matching. No correction, retraction or expression of concern was reported for any record by the lookup. Notices were not searched on the publishers' pages.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [1] Peng et al., ACS Sens. 2023 | background (review of MOF-coated gas-sensing devices) | p. 1 | matches | none reported | low |
| [2] Matavž et al., Nat. Commun. 2025 | one of several supports for the motivating statement that adsorption capacity does not give discrimination; also a prior route to single-sensor VOC discrimination by kinetics | p. 1 | matches | none reported | high (I designate it: it is the paper's cited basis for its motivation, and it supplies an alternative explanation) |
| [3] Paschke et al., ACS Sens. 2017 | one of several supports: MOF-coated SAW detection at ppm | p. 1 | matches | none reported | medium |
| [4] Devkota et al., Nanoscale 2018 | support: ZIF-8 on SAW for CO2, CH4; benchmark for ad hoc items | p. 1 | matches | none reported | medium |
| [5] Zhou et al., ACS Sens. 2025 | background: acetone detection by graphene/SiO2 SAW | p. 1 | matches | none reported | low |
| [6] Fan et al., IEEE TUFFC 2011 | theoretical basis: electrical loading and acoustoelectric coupling affect SAW propagation | p. 1 | matches (hand check) | none reported | medium |
| [7] Chappanda et al., Sensors 2018 | one of several supports: adsorption in MOF changes dielectric polarization, capacitance, charge distribution | p. 1 | matches | none reported | medium |
| [8] Kong et al., ACS AEM 2024 | sole support: "the ZIF-8@ZIF-67 interface may further influence this electrical response" | p. 1 | matches | none reported | high |
| [9] Prashanthi et al., Nano Lett. 2015 | sole support: adsorption-induced capacitance change related to equivalent charge modulation | p. 1, 4 | matches | none reported | high |
| [10] Hobday et al., Nat. Commun. 2018 | source of numbers (11.6 Å cavity, 3.4 Å window) and of the multiple-adsorption-site argument | p. 3 | matches | none reported | high |
| [11] Fairen-Jimenez et al., JACS 2011 | support for linker-rotation flexibility | p. 3 | matches | none reported | medium |
| [12] Gee et al., JPCC 2013 | support: alcohol accessibility in ZIF-8 | p. 3 | matches | none reported | medium |

Incomplete or placeholder citations in the text: none; every in-text number [1] to [12] has an entry. References [10], [11] and [12] are given without DOIs; the records were found anyway.

Relevant work not cited: Tang et al., J. Am. Chem. Soc. 137, 1572 (2015), doi:10.1021/ja511539a [C-011]. A reader would expect a citation for the seed-mediated route to core-shell ZIF-8@ZIF-67 that the paper uses; no synthesis reference is given for it. Its abstract (opened) reports the preparation of core-shell ZIF-8@ZIF-67 by seed-mediated growth.

Reference list for Phase 4: [8], [9], [10] (high) and [2] (designated). I also read [3], [4], [6], [7], [11], [12] at the level my access allowed and record them in `04_references/`; [1] and [5] are background and were checked at the record and abstract level only.
