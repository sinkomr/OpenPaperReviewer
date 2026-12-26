# Phase 5: Methods deep-dive

## Topic 1: Solution preparation and solute properties

**What the paper does.** Lipid stocks mixed by volume; sucrose 6.846 g in 500 mL called 0.2 M; PEG dissolved in that buffer; ∂γ/∂c and ∆c entered as constants (p. 16; SI p. 8).
**What standard practice requires.** A recipe that reproduces the stated concentration, and measured or cited surface tension; sucrose raises the surface tension of water [C-001, C-002].
**Assessment.** Gap: recipe gives 0.04 M; slope has the wrong sign and size; Π for sucrose is off by 1000.
**Claims affected.** A-01, C-07, C-08, D-03, D-04, D-05.
**What would close it.** Osmometry and tensiometry of each buffer; PEG in water alone.

## Topic 2: GISAXS

**What the paper does.** Scanning GISAXS during drying with a microbeam, beam parked off the droplet, two scans (p. 6, p. 18). Geometry, energy, detector and distance are stated.
**What standard practice requires.** Peak indexing in direct and reflected channels, a second order for a lamellar assignment, and separation of position and time (unverified judgement).
**Assessment.** The measurement is well documented and P1 is clear. Gaps: one film type, one order, position and time confounded, growth law over a factor of 1.6 in time.
**Claims affected.** B-02, B-03, B-04, B-05, B-06.
**What would close it.** Fixed-position time series, two incident angles, a ring-free control film.

## Topic 3: Hydration imaging and controls

**What the paper does.** Fluorescence time-lapse of droplets and a PDMS well; pure water, PEG, pure POPC controls (pp. 8–10; SI).
**What standard practice requires.** Controls that change one variable, matched films and magnification, replicate counts, and separation of driving forces; myelins grow from hydration stress and can also be driven by strong flow [C-003].
**Assessment.** Sound: the pure-POPC control is matched and shown (S5). Gaps: water control at low magnification on a different-looking film; PEG data not shown and containing sucrose; well comparison confounds time with evaporation; no replicate numbers anywhere.
**Claims affected.** C-06, C-07, C-08, C-09, E-02.
**What would close it.** Saturated-humidity versus ambient droplets on matched films, with n.

## Topic 4: Particle tracking and stress estimate

**What the paper does.** PTV of fluorescent beads, vectors split into inward and outward (Fig. 4i, S4); wall stress from µU/h (Eq. 2).
**What standard practice requires.** Tracer size, frame interval, focal depth, signed radial velocity and a noise floor (unverified judgement); buoyancy convection considered for binary droplets [C-007]; force compared with a measured threshold [C-005].
**Assessment.** Gap on all points; Fig. 5b curves do not follow Eq. (2).
**Claims affected.** C-10, D-01, D-02, D-06, D-07, E-01.
**What would close it.** u_r(r, z) with noise measurement; flow on/off at fixed water activity.

## Topic 5: Quantitative image analysis

**What the paper does.** ImageJ/Fiji measurement of areas, lengths and vesicle diameters (p. 19).
**What standard practice requires.** Stated segmentation criteria, n, and agreement between plotted values and images.
**Assessment.** Gap: Fig. 6b disagrees with Fig. 6a by about 2× in length and 6× in area; n absent in Figs. 4f and 7f.
**Claims affected.** C-03, F-01, G-04.
**What would close it.** Raw frames and measurement tables.

## Topic 6: Availability

**What the paper does.** No data or code statement; videos cited but not in the arXiv record.
**What standard practice requires.** Data and videos accessible (core card C-AVAILABILITY).
**Assessment.** Gap.
**Claims affected.** C-04, D-01, D-02.
**What would close it.** Deposit videos, tracks and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | A-05, B-05; Topic 5 |
| P-3 | Inputs carried into derived values | departs | D-05, D-06 |
| P-4 | Single-variable controls | departs | Topic 3 |
| P-5 | Alternatives tested by measurement | departs | E-01, E-02 |
| P-6 | Processing steps described | not enough detail to tell | D-02; Topic 4 |
| P-7 | Conclusions match results | departs | E-01, E-02 |
| P-8 | Independent lines for headlines | departs | E-01, E-03 |
| P-9 | Internal consistency of values | departs | A-01, D-03, D-06, F-01 |
| P-10 | Sample numbers stated | departs | Topics 3, 5 |
| P-11 | Surface-tension slope sourced | departs | D-04 |
| P-12 | PTV above diffusion, depth stated | not enough detail to tell | D-02 |
| P-13 | Lamellar indexing | departs | B-02, B-04 |
| P-14 | Driving force separated | departs | E-01, E-03 |
| P-15 | Force compared with threshold | departs | D-07 |

## Effect on verdicts

No verdict changed in Phase 5. Later changes are in 07_verification.md.
