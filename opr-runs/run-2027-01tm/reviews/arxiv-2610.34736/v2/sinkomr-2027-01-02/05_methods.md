# Phase 5: Methods deep-dive

## Topic 1: Growth and annealing

**What the paper does.** One two-step recipe: D022 at 250 C from a Mn5Ge target, then 1 h at 500 C (Sec. II).

**What standard practice requires.** A claim of optimisation needs a parameter series and replication.

**Assessment.** Sound as a recipe with stated powers, rates and pressure. Gap: no series, no direct-growth control, film count not stated, anneal ambient and ramps not stated.

**Claims affected.** A-01, A-02, A-05.

**What would close it.** Anneal-temperature series, direct D019 growth control, repeat films.

## Topic 2: Diffraction and reflectivity

**What the paper does.** RHEED, theta-2theta, phi-scans, a two-peak fit, XRR fits (Figs. 1, S1-S3, S11).

**What standard practice requires.** Stated azimuths and calibration, uncertainty propagation, physical bounds on fit parameters [C-004 shows a comparable analysis].

**Assessment.** Sound: the phi-scan epitaxy and the agreement of D019 lattice constants with published films [C-004]. Gaps: as-grown phase cannot be fixed by theta-2theta alone; RHEED relation printed inverted; caption value 7.57 Å; underestimated uncertainties; Scherrer constant and instrument width missing; XRR density 12% above the X-ray density.

**Claims affected.** B-01 to B-08, C-04, C-05.

**What would close it.** Corrected values, bounded XRR refit, rocking curves.

## Topic 3: Electron microscopy and EDX

**What the paper does.** HAADF/LAADF, 4D-STEM classification with simulation overlays, EDX line cuts.

**What standard practice requires.** Stated classification settings and EDX quantification.

**Assessment.** Sound: two phases imaged directly, and the before/after comparison with class correlations. Gaps: algorithm and EDX quantification not stated; one lamella per state.

**Claims affected.** C-02, C-03, C-06.

**What would close it.** Method details and a calibrated composition.

## Topic 4: Magnetometry and background subtraction

**What the paper does.** SQUID-VSM loops and M(T), "carefully subtracting the diamagnetic substrate contribution" (Sec. III D).

**What standard practice requires.** A measured blank, a stated procedure, and attention to spurious signals from substrates and handling [C-010].

**Assessment.** Gap. No blank, no raw data, no procedure, no statement of which volume normalises M. The film's linear slope (37-41 emu/cm3/T) is about 25-40 times bulk [C-001, C-002]. As an order-of-magnitude estimate, assuming 0.5 mm sapphire with volume susceptibility about -1.7e-6 (cgs) and a 32 nm film: substrate contribution = -1.7e-6 × 1e4 Oe × (0.5e-3 m / 32e-9 m) ≈ -270 emu/cm3 per tesla, about 7 times the film's slope. Both inputs are assumptions; a thinner substrate scales it down in proportion.

**Claims affected.** E-01, E-02, E-07, E-08, E-13, D-01, D-04.

**What would close it.** Blank Ru/sapphire loops, raw data, the subtraction, and the specimen area and thickness.

## Topic 5: Sample identity and thickness

**What the paper does.** Labels 40 nm (Figs. 1, 3, 4, 5, S2, S12) and 50 nm (Fig. S13); XRR fits 32.1 and 31.5 nm; Fig. S4 scales to about 43 nm and Fig. 3b to about 41 nm.

**What standard practice requires.** One thickness per film, and a statement of which film each measurement used.

**Assessment.** Gap: a ratio of up to 1.36 between values, not discussed. It enters every emu/cm3 and μB/Mn value.

**Claims affected.** B-08, C-04, E-02, E-03.

**What would close it.** A sample table linking films to measurements and thicknesses.

## Topic 6: Exchange bias

**What the paper does.** Field-cooled loops at ±26 mT on one 50 nm film (Fig. S13).

**What standard practice requires.** Loop-centre definition, cooling history, zero-field-cooled reference, remanent-field correction.

**Assessment.** Gap: the quoted 8 mT is twice the centre shift; no zero-field-cooled loop.

**Claims affected.** E-10, E-11, E-12.

**What would close it.** Those measurements and the definition.

## Topic 7: Availability

**What the paper does.** Says the analysis scripts are publicly available, without a location. No data statement.

**What standard practice requires.** A location for data and code.

**Assessment.** Gap.

**Claims affected.** None.

**What would close it.** A repository with raw magnetometry, XRR, XRD and 4D-STEM data and scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code location | departs | Topic 7 |
| P-2 | Same values and samples | departs | Topic 5; B-06 |
| P-3 | Derived numbers recompute | departs | B-05, B-07, D-03, E-10 |
| P-4 | Figures match text | departs | B-03, E-10 |
| P-5 | Controls and blanks | departs | Topics 1, 4 |
| P-6 | Alternatives measured | departs | E-01, D-04 |
| P-7 | Independent support for headlines | not enough detail to tell for growth; departs for magnetic order | A-04, E-01 |
| P-8 | Conclusions match results | departs | E-08, C-05 |
| P-9 | Values against established ones | departs | E-13, E-05, C-04 |
| P-10 | Processing described | departs | Topic 4 |
| P-11 | Replication | departs | Topic 1 |
| P-12 | Scatter and uncertainties | not enough detail to tell | single values, B-07 |
| P-13 | Uncertainty propagation | departs | B-05, E-02 |
| P-14 | Substrate background | departs | Topic 4 |
| P-15 | Scherrer and XRR physical | departs | B-08, C-04 |
| P-16 | Exchange-bias definition | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
