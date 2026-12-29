# Phase 5: Methods deep-dive

## Topic 1: In situ STEM irradiation and width measurement

**What the paper does.** 300 kV, 40 pA stationary probe in 10-30 s steps, imaged in HAADF between steps; widths with ±0.4 nm bars (Figs. 2, S16, S17).

**What standard practice requires.** Recorded probe position and drift, a stated width definition, and repeated runs. No outside benchmark was opened for this topic; it is this review's judgement.

**Assessment.** Sound: atomic-resolution images show the ribbon widening and collapsing, in three step-time series, by amounts well above the bars. Gap: how the probe was placed on a named site, its drift over 30 s, the imaging dose, the number of dislocations and attempts, and the origin of ±0.4 nm are not stated. Movies are not available.

**Claims affected.** B-02, B-03, C-01, F-01.

**What would close it.** Movies, probe coordinates per exposure, a count of attempts and outcomes.

## Topic 2: Controls

**What the paper does.** Relies on the reversal of the width change between the two ends; one beam-off pair (Fig. S8); cites others for broad-beam behaviour.

**What standard practice requires.** An exposure where the effect should be absent (C-CONTROLS).

**Assessment.** Gap: no imaging-only series, no off-core exposure at equal dose, no broad-beam comparison on the same core, no beam-current series.

**Claims affected.** A-08, C-01, E-04, E-05.

**What would close it.** These four exposures; the current series also tests the concurrency hypothesis.

## Topic 3: Selection and statistics

**What the paper does.** Shows single series and eight kinked end states.

**What standard practice requires.** Number of independent units and rule for choosing examples (C-STATISTICS).

**Assessment.** Gap: maxima are compared between runs of different length; the plateaus of 10 and 20 s runs overlap (3.1±0.4, 3.1±0.6 nm). The upper value of the 30 s run is a single frame.

**Claims affected.** B-02, D-07, D-09.

**What would close it.** Several dislocations per step time, equal durations, plateau means.

## Topic 4: Energetic model

**What the paper does.** Anisotropic elasticity plus a vacancy term; rmax(C); C(t) fitted with η and τ.

**What standard practice requires.** A climb force proportional to the defects absorbed per unit climb (this review's derivation, claim D-02).

**Assessment.** Sound: the elastic part (Ke 172 GPa, Ks 101 GPa, Burgers components) recomputes and gives an equilibrium width of 1.6-2 nm near the observed value. Gaps: the vacancy term holds no width and is not derived from defect conservation; the step length is not the average the structures imply; C0, A and T are unstated; the missing τ; Figs. 4B and S13 disagree.

**Claims affected.** D-01 to D-09.

**What would close it.** A per-step chemical work from atom conservation, all parameters stated, fit uncertainties.

## Topic 5: Beam-damage estimates

**What the paper does.** Maximum transfer energies (S8), heating (S9), sputtering (S10).

**What standard practice requires.** Relativistic kinematics and a displacement or sputtering dose for the exposure used; the Susi review notes that excitations can add to knock-on [C-013].

**Assessment.** Sound: the heating estimate. Gaps: transfer energies miscalculated (61 and 12 eV, not 44 and 9); sputtering evaluated at an imaging dwell, not the 10-30 s exposure; no threshold-integrated displacement cross-section, so the vacancy production behind Topic 4 is never computed from the beam.

**Claims affected.** E-02, E-04, E-07.

**What would close it.** Integrated cross-sections for N and Ga against stated thresholds, at the actual dose.

## Topic 6: Atomistic and DFT calculations

**What the paper does.** 96-atom fault cell, 984-atom clusters (DFT), 8,600-atom SW relaxations.

**What standard practice requires.** Converged settings stated and results reported.

**Assessment.** Cutoffs and meshes are stated for the DFT. Gaps: the SW results are not reported; their Burgers vector is given as half the full value; the cluster slope is used as a fault energy although it contains elastic interaction. No molecular dynamics is reported although the conclusion names it.

**Claims affected.** D-10, D-11.

**What would close it.** Report the energies; separate the interaction term.

## Topic 7: Availability and internal consistency

**What the paper does.** "All data are available in the main text or the supplementary materials."

**What standard practice requires.** Data and movies the text relies on (C-AVAILABILITY).

**Assessment.** Gap: movies S1-S6 are not posted; no code or width tables. Smaller inconsistencies: Fig. 2 caption times (300 s, 480 s) differ from panel labels (330 s, 420 s); beam-off time 10 min in text, 12 min in caption; S10 barrier in eV/nm² on the axis and eV in the caption; fig. S9 labels a relaxed spacing 1.81 Å and its caption 1.96 Å; fault vector indices differ between p. 2, S1 and S5; ref 32 year.

**Claims affected.** B-04, B-05.

**What would close it.** Post movies and width tables; correct the listed items.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data, code, movies available | departs | Topic 7; B-04, B-05 |
| P-2 | Values and units agree | departs | D-04, D-11, A-09; Topic 7 |
| P-3 | Derived numbers recompute | departs | D-02, D-03, D-08, E-02, E-07 |
| P-4 | Figures show what text says | departs | B-03, B-06, D-05 |
| P-5 | Controls present | departs | Topic 2 |
| P-6 | Alternatives tested | departs | C-03, E-04, E-09 |
| P-7 | Evidence proportional to generality | departs | F-01, F-02 |
| P-8 | Processing and selection described | not enough detail to tell | Topic 1 |
| P-9 | Number of dislocations and attempts | departs | Topic 3 |
| P-10 | Scatter against error bars | complies | Figs. 2I, S16H, S17H scatter by about the stated ±0.4 nm; claim D-09 |
| P-11 | Uncertainties propagated | departs | D-06, D-07 |
| P-12 | Damage evaluated at actual exposure | departs | E-02, E-07 |
| P-13 | Climb force tied to defects absorbed | departs | D-02, D-03 |
| P-14 | Probe position, drift, size recorded | not enough detail to tell | Topic 1; A-06 |

## Effect on verdicts

No verdict changed.
