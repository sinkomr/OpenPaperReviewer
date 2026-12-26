# Phase 5: Methods deep-dive

## Topic 1: Cryogenic position scanning

**What the paper does.** A MEMS mirror steers a ~100 µm, 625 nm spot over the back of the chip; continuous VNA-style and pulsed scans; randomised order; L-shaped and diagonal scans (II.B, III, App. A).

**What standard practice requires.** A demonstrated spot size and position calibration [C-003].

**Assessment.** Sound in design: randomised ordering, two geometries, a deliberate clamp/no-clamp asymmetry and a feedline/bare-silicon comparison. Gap: the clamp comparison is reported only as isotropy (the clamped arm reads slightly lower near the corners, which are at unequal distances), beam clipping at the holder is not quantified, and the scan settings differ between text and Table I.

**Claims affected.** A-01, A-03, B-04.

**What would close it.** A reflected- or transmitted-light map to mark where the holder clips the beam; a corrected table of settings.

## Topic 2: Energy estimator and calibration

**What the paper does.** Uses linearised δf_r/f_r peaks for position scans, ΔT through a gap-smeared f_r(T) lookup and fitted δ-deposit amplitudes for temperature data (III.B, V, App. E, F). One LED amplitude; no photon number.

**What standard practice requires.** Linearity in deposited energy, or an energy calibration from photon statistics [C-001].

**Assessment.** Gap, and the most consequential one. δf/f and ΔT give far-field ratios that differ by about 40% (App. E), and nothing shows which is proportional to energy.

**Claims affected.** B-02, C-06, E-02, E-03, E-06, E-09, F-03.

**What would close it.** LED-amplitude sweeps on- and off-KID at 10, 100 and 250 mK.

## Topic 3: Phonon Monte Carlo

**What the paper does.** G4CMP with diffuse reflection and per-surface absorption probabilities; six loss models and a (p_abs, p_loss) grid (III.C, App. B, C).

**What standard practice requires.** Loss parameters constrained by fitting to data over their plausible ranges [C-005].

**Assessment.** Trying several loss geometries is sound, and the paper states its best model is not unique. Gap: sink strengths are not varied without an added face loss, pair-breaking efficiency and re-emission are omitted, simulation statistics are not stated, and the Nb area in Table II does not match the volume in II.A. Note the paper's "p_abs" in Table III for the faces is a loss probability.

**Claims affected.** A-02, C-01, C-04, C-05, C-06.

**What would close it.** A scan over sink absorption probabilities and Nb area with and without face loss.

## Topic 4: Resonator characterisation

**What the paper does.** Joint fit of f_r(T) and Q_i(T) with Mattis-Bardeen and Dynes-broadened models (IV.A, App. D).

**What standard practice requires.** Stated fit quality and uncertainties.

**Assessment.** Sound: the broadened model fits with χ²_ν = 0.82 and uncertainties are given. The cause of the broadening is untested.

**Claims affected.** D-01, D-02, D-03.

**What would close it.** Tc, resistivity and field-dependence measurements.

## Topic 5: Pulse processing and fitting

**What the paper does.** Quality cuts with stated thresholds, low-pass filtering, non-linear S21 inversion, ring-up forward model, generalised least squares for correlated noise, two-component fits with up to three fall times (App. A, F).

**What standard practice requires.** Every step stated and features shown to survive processing choices.

**Assessment.** Much is sound and unusually explicit (forward-modelling the ring-up, correlated-noise weighting, pre-pulse baseline comparison, stated insensitivity to bin width). Gaps: the low-pass filter is unspecified; fit-window boundaries are stated to be arbitrary; the identification of the time constants with sensor and phonon processes carries the temperature-independence conclusion; no uncertainties are shown on the ratios of Fig. 7.

**Claims affected.** F-01, F-02.

**What would close it.** Propagated uncertainties and a global fit with a shared phonon time constant, reported with its χ².

## Topic 6: Heat-capacity modelling

**What the paper does.** ΔT = E_abs/C with C = C0 + C_pb, then plus a Schottky term (V.A, App. G).

**What standard practice requires.** An independent check of added terms against known physics [C-007].

**Assessment.** The unit conversions are right and the fit follows the points above 150 mK. Gaps: two or three free components fitted to one quantity from one device; TLS populations of unusual form and size; statements about where ΔT is constant and where the Schottky term dominates do not match Figs. 6 and 21.

**Claims affected.** E-03 to E-10.

**What would close it.** Films of different volume and area, and an energy sweep.

## Topic 7: Statistics, replication and availability

**What the paper does.** One device; two cooldowns; per-point error bars; cut fractions stated (App. A).

**What standard practice requires.** Replication shown, uncertainties on headline numbers, data availability.

**Assessment.** Gap: the second cooldown is not compared; ± 0.005 on 0.340 omits estimator and scan spread; no data or code availability statement.

**Claims affected.** A-04, B-02.

**What would close it.** A run-to-run overlay, an uncertainty budget and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code or analysis specified | not enough detail to tell | Topic 5 |
| P-3 | Uncertainties on headline values | departs | B-02, Topic 7 |
| P-4 | Uncertainties carried through | departs | B-02, C-06, E-06 |
| P-5 | Calibrations described | departs | Topic 2, E-06 |
| P-6 | Null comparisons | complies | B-04, Topic 1 |
| P-7 | Alternatives tested | departs | C-04, F-01 |
| P-8 | Randomisation, fixed analysis | not enough detail to tell | Topic 1 |
| P-9 | Processing described | complies | Topic 5 |
| P-10 | Raw with processed | complies | Topic 5 |
| P-11 | Robustness to processing | departs | B-02, F-03 |
| P-12 | Evidence for tier-3 claims | departs | E-09 |
| P-13 | Independent evidence | departs | C-05, E-09 |
| P-14 | Conclusions match results | departs | C-05, F-01, G-03 |
| P-15 | Values within known physics | departs | E-10 |
| P-16 | Same values everywhere | departs | A-02, A-03, D-02 |
| P-17 | Numbers recomputable | departs | G-04 (others agree) |
| P-18 | Figures match text | departs | B-04, E-04, E-08 |
| P-19 | Separate data differ | complies | B-03 |
| P-20 | Independent units stated | departs | A-04, Topic 7 |
| P-21 | Effect sizes with uncertainty | departs | B-02, F-02 |
| P-22 | Exclusion rules disclosed | complies | Topic 5 |
| P-23 | Scatter against errors | not enough detail to tell | Topic 5 |
| P-24 | Energy linearity | departs | Topic 2 |
| P-25 | Pair-breaking and re-emission in model | departs | Topic 3 |
| P-26 | Sink strength scanned | departs | C-04 |
| P-27 | TLS compared with standard model | departs | E-10 |

## Effect on verdicts

No verdict changed.
