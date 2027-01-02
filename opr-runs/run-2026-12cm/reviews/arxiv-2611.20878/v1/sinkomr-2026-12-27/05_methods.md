# Phase 5: Methods

## Topic 1: Laser writing and magneto-optical imaging
**What the paper does.** 800 nm, 3 ps pulse trains; fluence, pulse number and initial state varied (Figs. 1b, S2, helicity figure).
**What standard practice requires.** Repeats per condition and spot size for a fluence value; helicity or initial-state reversal.
**Assessment.** Sound for a qualitative phase diagram with an initial-state control. Gap: one exposure per condition, no spot size or fluence uncertainty.
**Claims affected.** A-03. **What would close it.** Switching probabilities and beam profile.

## Topic 2: Lorentz TEM and its simulation
**What the paper does.** Fresnel tilt and azimuth series at −15 mm; PyLorentz simulations at −100 µm (Methods p. 7).
**What standard practice requires.** Untilted and tilted imaging [C-006, C-007]; simulation at the experimental conditions.
**Assessment.** The untilted-plus-tilted design is sound and is the right test. Gap: simulations do not match defocus, size, Ms or thickness; no noise or detection limit.
**Claims affected.** B-03 to B-07. **What would close it.** Matched simulations with a stated bound on Bloch fraction.

## Topic 3: Domain-wall creep measurement of DMI
**What the paper does.** Four fields of one sign, one bubble, 33 mT, 0.1 s (Fig. S3).
**What standard practice requires.** Both field signs, polarity reversals, several Hz, repeats; symmetry-axis analysis [C-002]; awareness of non-DMI asymmetry [C-008].
**Assessment.** Gap: does not determine a field value; no reversal test of the sign and an incompletely stated convention; speeds not reconcilable with images.
**Claims affected.** C-02 to C-05. **What would close it.** A full v(Hx, Hz) data set with displacements.

## Topic 4: Film characterization and parameters
**What the paper does.** One hysteresis loop (Fig. S1); Ms, Δ taken from a different film [C-001]; D for simulation attributed to a source without it.
**What standard practice requires.** Ms and anisotropy of the measured stack.
**Assessment.** Gap: every quantitative DMI and threshold statement rests on borrowed values.
**Claims affected.** C-06, D-01, D-02, D-03. **What would close it.** Magnetometry, anisotropy field and an independent D.

## Topic 5: Image processing
**What the paper does.** Background subtraction, Gaussian filter (σ = 3), line correction, polynomial background.
**What standard practice requires.** Parameters stated; features visible without aggressive processing.
**Assessment.** Largely sound: steps are named and domains are large compared with the filter. Gap: polynomial order not given.
**Claims affected.** none.

## Topic 6: Statistics, uncertainty and availability
**What the paper does.** Two uncertainties (B_DMI, D) with no derivation; no domain counts; no data or code statement.
**What standard practice requires.** Counts, error analysis, data access [checklist cards].
**Assessment.** Gap.
**Claims affected.** B-01, C-02, C-03, C-05. **What would close it.** A counts table, raw images and analysis script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties carried through | departs | C-03, D-01; Topic 6 |
| P-3 | Control where effect absent | departs | A-02, C-01, E-05 |
| P-4 | Ordinary alternatives tested | departs | E-03, C-04 |
| P-5 | Processing described and robust | not enough detail to tell | Topic 5 |
| P-6 | Evidence matches strong wording | departs | E-03, E-04, D-05 |
| P-7 | Values consistent everywhere | departs | A-05, D-03, C-06, C-07 |
| P-8 | Derived numbers recomputable | departs | D-01, D-02, C-02 |
| P-9 | Independent domains counted | departs | B-01, C-05 |
| P-10 | DMI from symmetry axis | departs | C-03 |
| P-11 | Non-DMI asymmetry considered | departs | C-03, C-04 |
| P-12 | Néel test with sensitivity | departs | B-02, B-05 |
| P-13 | Simulations match experiment | departs | B-03, B-06 |
| P-14 | Repeats define determinism | departs | A-03 |

Also noted: the Results say ~40 mT and the Fig. 4 caption ~50 mT for the symmetric-expansion pulse; two supplementary figures are numbered S3; the sample is called a trilayer in Methods and [Co/Pt]3 elsewhere.

## Effect on verdicts
No verdict changed.
