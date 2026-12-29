# Methods deep-dive

## Topic 1: Controls on the illumination

**What the paper does.** Drives a raft with a 532 nm top-hat beam of radius 108 µm next to a lens (Secs. II, III). No run with a lens and no raft, and no laser-off baseline, is shown.

**What standard practice requires.** The passive object's response to the drive alone, on the same sample and power. Ref. 11 [C-002] ran a laser-heating test with a non-self-propelling particle inside a lens.

**Assessment.** Gap. In Fig. 1 the lens ends nearly centred on the beam. In Fig. 2 the lens speed at t = 0 is already up to 98 µm/s with no preceding baseline.

**Claims affected.** B-01, D-01, E-05, E-06.

**What would close it.** Raft-free illumination, laser-off tracking and beam position drawn on every trajectory.

## Topic 2: Reflection interferometry

**What the paper does.** Counts bright rings at h = mλ/(2n), λ = 630 nm, and reports profiles of the initial lenses (SI I); uses only the outer boundary during motion.

**What standard practice requires.** Thin-film conditions that include the phase change on reflection (Fresnel coefficients; derivation in claim A-03; reviewer's derivation, no outside source opened).

**Assessment.** Sound: fringe imaging resolves lens shape very well, and the four large lenses give angles within 0.06°. Gap: the fringe order is offset by half a ring (A-03), and the fringes recorded during motion are not used, which leads to C-02.

**Claims affected.** A-03, C-02.

**What would close it.** Corrected order assignment and h(r, t) for every event.

## Topic 3: Tracking, smoothing and derivatives

**What the paper does.** Raft centroid and lens boundary tracked; Savitzky-Golay "0.5 s" window; speeds by differentiation (Sec. II).

**Assessment.** Sound: calibration, sampling and resolution are stated and recompute. Gap: the window cannot act on 0.5 s data (A-05); only speed magnitudes are analysed.

**Claims affected.** A-04, A-05, B-02.

**What would close it.** Window in samples; vector velocities.

## Topic 4: Statistics and event selection

**What the paper does.** Five fixed-stage and two steering events; states that it assigns no transport probability.

**Assessment.** Sound as a demonstration that the events occur. Gap: no selection rule, no statement whether events (c)-(e) share a raft or lens, no null for the correlations.

**Claims affected.** A-06, B-02, D-02.

**What would close it.** Event log, and a surrogate test.

## Topic 5: Fluorescence and marginal oil

**What the paper does.** Nile Red images and intensity histograms with a surfactant-free comparison (SI III).

**Assessment.** Sound in including a surfactant-free control and in stating that no film or thickness is established. Gap: normalization undefined; no background-subtracted image comparison.

**Claims affected.** C-04.

**What would close it.** Definition of the normalization and a calibrated thin-film detection limit.

## Topic 6: Availability

**What the paper does.** Supplies SI figures; refers to three videos; no data or code statement.

**Assessment.** Gap: the videos were not available to this review and no trajectories are deposited.

**Claims affected.** A-01, A-06, D-01.

**What would close it.** Videos, trajectories and analysis scripts in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Calibration and uncertainty | complies for lengths; speeds resolution only | A-04; Topic 3 |
| P-3 | Light-only control, baseline | departs | Topic 1 |
| P-4 | Processing stated and consistent | departs | A-05; Topic 3 |
| P-5 | Evidence proportional to claims | departs | B-01, D-01, D-02, E-06 |
| P-6 | Numbers and figures agree | departs (Fig. S1 against Fig. 2 diameters) | A-03 |
| P-7 | Event selection and statistics | departs | Topic 4 |
| P-8 | Fringe condition phase shift | departs | A-03; Topic 2 |
| P-9 | Constant contact angle checked | departs | C-02 |
| P-10 | Marangoni estimate prefactor | departs | E-01, E-02 |
| P-11 | Direct heating separated | departs | B-01; Topic 1 |
| P-12 | Vector correlation with null | departs | B-02 |

## Effect on verdicts

No verdict changed.
