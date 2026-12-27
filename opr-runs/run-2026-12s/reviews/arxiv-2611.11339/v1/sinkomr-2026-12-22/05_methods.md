# Methods deep-dive

## Topic 1: SJTM signal and its scaling

**What the paper does.** Takes zero-bias dI/dV (gJ) and the ±90 µV current (Im) as Josephson measures (Figs. 2, 3).

**What standard practice requires.** Phase-diffusive junctions give gJ, Im ∝ Ic² [C-003, C-004]; the conductance scaling is a standard check.

**Assessment.** Sound on Pb (quadratic gJ against GN). Gap on Bi-2223: the exponent against Iset is about 2.8, not 2 (B-05).

**Claims affected.** B-05

**What would close it.** gJ against measured GN on Bi-2223.

## Topic 2: Setpoint and normalisation of maps

**What the paper does.** Constant-current setpoint ±7 mV, 4 nA; maps raw current (Figs. 3, 4).

**What standard practice requires.** Josephson maps on cuprates are commonly normalised by RN² [C-004].

**Assessment.** Gap: no above-gap normal resistance is measured, and ED 6 at a fixed 150 mV setpoint cannot test amplitude variation. In the paper's favour, a constant-current setpoint tracks the Bi-period topograph and does not by itself create an O-sublattice pattern.

**Claims affected.** E-05 (a caveat; verdict unaffected)

**What would close it.** An RN(r) map and Im·RN² in the same field.

## Topic 3: Map processing and quantification

**What the paper does.** Shows current at +90, −90 µV and their difference as images with overlaid Cu balls.

**What standard practice requires.** Quantitative contrast with noise floor and offsets; data at claimed-zero sites visible.

**Assessment.** Sound: two bias signs agree and the difference suppresses offsets. Gap: no line cuts or site averages of the maps; balls cover the Cu pixels; inversion of the colour scale gives a diagonal/O ratio near 1/3 and a four-fold spread among O sites.

**Claims affected.** C-04, C-07

**What would close it.** Site-averaged values, line cuts and raw grids.

## Topic 4: Site assignment and registry

**What the paper does.** Places Cu under surface Bi; marks points by eye (Figs. 3, 4, ED 3, 4).

**What standard practice requires.** Registry to the topograph with stated drift correction.

**Assessment.** Sound within limits: marked points fit an ideal lattice to 0.03-0.05 nm rms and the map pattern is registered within ~0.04 nm. Point selection rule and drift correction are not stated.

**Claims affected.** C-01, C-02

**What would close it.** State selection and drift correction; show all spectra of a grid.

## Topic 5: Gap extraction and gap control

**What the paper does.** Polynomial background and double-Lorentzian fits; maps and site averages (ED 5, 6).

**What standard practice requires.** Reproducible fit description and spread.

**Assessment.** Sound for the purpose. The printed fit function is the only description of the peaks; fit uncertainties are not given.

**Claims affected.** A-04, D-01

**What would close it.** Not needed for any conclusion.

## Topic 6: Controls and alternatives

**What the paper does.** Pb/Si(111) tip calibration (ED 1, 2); gap-variation test.

**What standard practice requires.** A null case and a quantitative test of competing explanations.

**Assessment.** Gap: the Pb null is a good tip check but not like for like, and no calculation for sign-preserving pairing is made.

**Claims affected.** E-05, F-05 (a caveat; verdicts unaffected)

**What would close it.** Model maps for alternative gap symmetries; a like-lattice null.

## Topic 7: Sample, replication and data

**What the paper does.** One compound; three spectral regions and one map; data on request.

**What standard practice requires.** Tc of the crystal, numbers of crystals and tips, deposited data.

**Assessment.** Gap: none of the counts or Tc are given.

**Claims affected.** A-01, C-03

**What would close it.** Tc, counts, and a data repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and analysis availability | departs | Topic 7 |
| P-2 | uncertainties and calibration | departs | A-04; Topic 5 |
| P-3 | null where contrast absent | complies | ED 2; Topic 6 |
| P-4 | alternatives tested | departs | E-05 |
| P-5 | processing described and robust | not enough detail to tell | Topic 3 |
| P-6 | evidence in proportion | complies | E-05, F-05 |
| P-7 | conclusions match results | departs | C-07 |
| P-8 | consistency and separate data | departs | Map and point-spectrum currents differ, C-07; panels show separate data |
| P-9 | counts and selection rule | departs | Topics 4, 7 |
| P-10 | gJ against GN scaling | departs | B-05 |
| P-11 | RN normalisation | departs | Topic 2; E-05 |
| P-12 | lattice registry | complies | C-01, C-04; Topic 4 |
| P-13 | quantitative model comparison | departs | C-04, C-07, E-04 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 moved E-05 and F-05 to Supported (see 07_verification.md).
