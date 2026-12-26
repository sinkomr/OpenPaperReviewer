# Methods deep-dive

## Topic 1: flow delivery and velocity scale
**What the paper does.** Syringe pump; Poiseuille profile; ũ averaged over the cell height (pp. 2-3).
**What standard practice requires.** A stated flow-rate to velocity conversion that matches the plotted axis. No outside source needed.
**Assessment.** Gap. The profile and the restriction to the central region are sound. The plotted ũ exceeds the stated maximum by about 1.5 (A-01), and no pump calibration or flow-rate tolerance is given.
**Claims affected.** A-01, C-03, C-04.
**What would close it.** A table of flow rate, ū, ũ and H for every point.

## Topic 2: tracking and velocity processing
**What the paper does.** trackpy, trajectories over 20 s, frame-to-frame velocities (pp. 2, 5).
**What standard practice requires.** Localisation error and any smoothing stated, so that noise can be compared with the step per frame.
**Assessment.** Gap. At 4x a gliding step is about 0.03 px per frame; the narrow PDFs imply processing that is not described. Mean drift is robust; angular statistics and Fig. 2B depend on it.
**Claims affected.** B-03, B-05, B-06, B-07.
**What would close it.** Noise floor from immobile cells; A values against lag time.

## Topic 3: controls
**What the paper does.** Zero-flow references before and after each series; dark and light protocol; a narrow-band blue light (pp. 2, 5).
**What standard practice requires.** A condition where the effect should be absent, for each main result.
**Assessment.** Sound for population drift and anisotropy (zero and low flow give isotropy). Gap for the ciliary cycle: no high-magnification reference without flow. Flow reversal and viscosity variation would be good to have.
**Claims affected.** A-04, D-01, D-03, E-02.
**What would close it.** 40x imaging at zero and sub-threshold flow.

## Topic 4: statistics and selection
**What the paper does.** Bootstrap over trajectories (p. 5).
**What standard practice requires.** Numbers of cells, chips and cultures; rule for representative examples.
**Assessment.** Gap. No counts anywhere; Figs. 1C and 4 are single examples; Fig. 2A error bars are undefined; the bootstrap bars described for Fig. 3 are not visible. The many independent flow settings in Figs. 2A and 3B give a consistent trend, which is a strength.
**Claims affected.** C-01, D-01, D-02, D-05.
**What would close it.** A table of sample sizes and cycle counts.

## Topic 5: force estimate
**What the paper does.** Unbounded-fluid Stokes drag with R ≈ 5 µm (Eq. 9).
**What standard practice requires.** Near-wall shear-drag coefficient for a body at a surface [C-004].
**Assessment.** Gap. The correction is about 1.8 at H = 100 µm; R's uncertainty is omitted.
**Claims affected.** C-04, C-05, E-01.
**What would close it.** Recompute with the wall coefficient and stated R range.

## Topic 6: availability
**What the paper does.** "Data and software will be made publicly available on Zenodo after acceptance" (p. 5).
**What standard practice requires.** Data and code with an identifier.
**Assessment.** Gap at this version.
**Claims affected.** none.
**What would close it.** Deposit of tracks, movies of Fig. 4 and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and propagation | departs | C-04, Topic 4 |
| P-3 | Velocity calibration consistency | departs | A-01, Topic 1 |
| P-4 | No-effect comparison | departs | Topic 3 (complies for population) |
| P-5 | Alternatives tested | departs | D-03, E-01 |
| P-6 | Processing described | departs | Topic 2 |
| P-7 | Evidence matches claim | departs | D-04, E-02 |
| P-8 | Internal consistency | departs | A-01, C-02, C-05 |
| P-9 | Sample sizes and selection | departs | Topic 4 |
| P-10 | Localisation noise | not enough detail to tell | B-03 |
| P-11 | Near-wall drag correction | departs | C-04 |
| P-12 | Flow effect versus spontaneous reattachment | departs | D-01, D-03 |
| P-13 | Comparison with known gliding speed | departs | D-05 |
| P-14 | Ciliary mechanosensing | complies | E-01 (named, not tested) |

Smaller items: "(REF)" placeholder (p. 4); light 470 ± 10 nm (p. 2) against 470 ± 2 nm, FWHM 10 ± 2 nm (p. 4); Fig. 3A labelled per degree although the flat level 0.16 ≈ 1/(2π) is per radian; "Farez" for Fares (p. 3).

## Effect on verdicts
No verdict changed.
