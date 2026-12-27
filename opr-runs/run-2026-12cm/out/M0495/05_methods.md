# Phase 5: Methods deep-dive

## Topic 1: Electron dose and imaging conditions

**What the paper does.** Dose series at 400, 767–4620, 1300 and 4200 e/Å²/s (Figs. 1–4); K3 camera for "selected low-dose observations" (§4).

**What standard practice requires.** Dose rate, total dose, camera and defocus for each image whose content is called intrinsic; separate variation of rate and total dose. Beam-driven change of tracks is documented elsewhere [C-008].

**Assessment.** Sound: before-and-after imaging of the same tracks at stated dose rates, a strong design that shows the effect directly. Gap: Figs. 6–8 state no conditions; Fig. 2 changes rate, total dose and magnification together.

**Claims affected.** A-04, A-05, A-08.

**What would close it.** A per-image table of conditions and a fresh-area series.

## Topic 2: Track sizing and morphology

**What the paper does.** Diameters of more than 100 tracks with Gaussian fits (Fig. 6); shapes judged by eye (Figs. 1, 8).

**What standard practice requires.** A stated measurement rule, the meaning of ±, and profiles against depth for a shape claim; matched path lengths when comparing materials [C-001].

**Assessment.** Sound: many tracks sized at normal incidence; oblique incidence exposes the whole path. Gap: no width profiles, no rule, ± undefined, oblique images at different ion energies. The indexed anatase spacing d(101) = 0.335 nm is about 5 % below the 0.352 nm expected from handbook lattice constants (recalled, not checked).

**Claims affected.** D-02, D-03, D-04, F-01.

**What would close it.** Width-against-depth profiles at matched length and ion velocity, and the calibration behind the indexed spacings.

## Topic 3: Surface hillocks

**What the paper does.** AFM heights before imaging; cross-section series; ABF, HAADF and EELS (Figs. 4, 5).

**What standard practice requires.** A protective cover and an independent height measurement.

**Assessment.** Sound: the carbon cover, AFM cross-check (10.5 nm against about 10 nm) and elemental maps. Gap: one hillock followed; its starting structure is invisible against carbon.

**Claims affected.** B-02, B-04.

**What would close it.** Several hillocks, first-exposure HAADF with FFT.

## Topic 4: Beam-mechanism estimates

**What the paper does.** Heating (Eq. 1), recoil energies (Eqs. 2, 3), a cross-section ratio.

**What standard practice requires.** Displacements per atom at the dose used [C-015, not opened: unverified judgement].

**Assessment.** Sound: recoil energies, threshold angle (95.8° recomputed) and cross section. Gap: the rarity argument omits fluence; Eq. 1 is about twice the uniform-disk result, without effect on the conclusion.

**Claims affected.** C-03, C-04.

**What would close it.** Displacement estimate per series and an 80 kV series.

## Topic 5: Molecular dynamics and crystallization kinetics

**What the paper does.** Matsui–Akaogi potential, thermal spikes at 60 and 120 nm, two-phase growth and free energies (§2.3, §4).

**What standard practice requires.** A check of the potential against measured relative stability and melting [C-002, C-003, C-009, C-010]; repeats; cell and boundary details.

**Assessment.** Sound: growth rates and free energies are computed from the same potential and the fits are reproducible. Gap: the rutile–anatase gap implied by Fig. 10c is about 0.07 eV/atom against about 0.009 eV/atom measured; cell size, boundaries, thermostat, repeats and interface orientation are absent; central pressures (Fig. 9e, tens of GPa at 20 ps, far higher at 0 ps) cannot be checked without them.

**Claims affected.** E-03, E-05, E-07, E-08, F-01.

**What would close it.** A second or validated potential and the set-up details.

## Topic 6: Data, code and supplementary material

**What the paper does.** Data on request; no code statement; Figs. S1–S4, Table S1 and cross sections cited.

**What standard practice requires.** Supplementary items supplied; data deposited [C-016, not opened: unverified judgement].

**Assessment.** Gap: none of the supplementary items is in the arXiv record.

**Claims affected.** A-07, E-08.

**What would close it.** Deposit the supplement, image series and simulation inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis and code detail | departs | Topics 2, 5 |
| P-3 | Same values everywhere | not enough detail to tell | Figs. 6–8; Table S1 absent; §4 lists a 16.0 MeV/u beam not evidently used |
| P-4 | Numbers recompute | complies | C-01, C-02, E-06 |
| P-5 | Figures match text | departs | A-04, B-02 |
| P-6 | Separate panels, separate data | complies | no repeated images noticed by eye |
| P-7 | Control comparison | complies | A-02, B-03 |
| P-8 | Guard against expectation | not enough detail to tell | no statement |
| P-9 | Alternatives tested | departs | A-04, F-01 |
| P-10 | Evidence for tier-3 claim | departs | A-04 |
| P-11 | Independent evidence | departs | B-05 is the main independent check |
| P-12 | Conclusions match results | departs | F-01, A-04 |
| P-13 | Values beyond limits | not enough detail to tell | E-05; Topic 5 |
| P-14 | Processing described | departs | E-03 |
| P-15 | Unprocessed data shown | complies | Fig. 9e shows raw traces |
| P-16 | Robust to processing | departs | E-03 |
| P-17 | Numbers of tracks and runs | departs | Topics 2, 3 |
| P-18 | Effect sizes with uncertainty | departs | D-02 |
| P-19 | Selection choices disclosed | departs | representative images, no rule |
| P-20 | Scatter as expected | complies | Figs. 5b, 6 |
| P-21 | Uncertainty defined | departs | D-02, B-05, E-06 |
| P-22 | Uncertainty propagated | departs | E-06 |
| P-23 | Calibration described | departs | §4 gives no magnification or dose calibration |
| P-24 | Dose and camera per image | departs | A-08 |
| P-25 | Displacements per atom | departs | C-03 |
| P-26 | Matched polymorph comparison | departs | F-01 |
| P-27 | Potential validated | departs | E-05 |
| P-28 | MD set-up stated | departs | Topic 5 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in `07_verification.md`.
