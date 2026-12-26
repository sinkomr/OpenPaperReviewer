# Methods deep-dive

## Topic 1: On-chip generation, sampling and launch-pulse characterisation
**What the paper does.** LT-GaAs switches, 300 K sliding-contact measurement on an identical sample, CPW reflection simulation (SI I-II).
**What standard practice requires.** Pulse width and timing at the point of use [C-001].
**Assessment.** Sound for the CPW pulse; gap for the pulse in the 2DEG at 4 K.
**Claims affected.** E-02, E-06, E-12.
**What would close it.** Measured transmitted width at 4 K.

## Topic 2: Background rejection and controls
**What the paper does.** Gate derivative, depletion-gate pinch-off, pump-power series, even/odd excitation (Figs. S11, S13, S14).
**What standard practice requires.** A reference in which the 2D path is cut [C-001].
**Assessment.** Sound. These are a clear strength.
**Claims affected.** B-01 to B-04.
**What would close it.** Nothing needed.

## Topic 3: Velocity extraction
**What the paper does.** Four-region transit model with assumed v_p2D, v_bulk and lengths; fringe assignment; τ and δ read from maps (SI IV).
**What standard practice requires.** Calibration constants with uncertainty [C-002] and several flight distances [C-003].
**Assessment.** Gap: constants taken from elsewhere without uncertainty; fringe times and δ extraction undescribed; one cavity assumed; error bars undefined. v_bulk (9.1×10^7 m/s) and the time zero from an unidentified background peak add a smaller offset of order 0.1-1 ps.
**Claims affected.** C-03, C-04, D-02, D-03, D-04, D-05.
**What would close it.** An error budget, raw extracted times, and a v_p2D measurement on the device.

## Topic 4: Dispersion model and dimensional consistency
**What the paper does.** Eqs. (8), (9).
**What standard practice requires.** A model that reproduces the magnitude with stated parameters [C-003].
**Assessment.** Gap: see D-01; Eq. (1) places k wrongly; λF is misprinted (D-06).
**Claims affected.** D-01, D-06, E-09.
**What would close it.** A channel-number transmission-line or self-consistent calculation.

## Topic 5: Sampling and statistics
**What the paper does.** One 4 K device; an identical sample at 300 K. Cooldowns and repeats not stated.
**What standard practice requires.** Stated replication and defined errors [C-002].
**Assessment.** Gap, minor for the qualitative control, which is seen in several data sets of one device.
**Claims affected.** D-03, D-04.
**What would close it.** State cooldowns/devices and define error bars.

## Topic 6: Availability and referencing
**What the paper does.** Zenodo placeholder; no code; reference numbers [1], [11], [13], [15], [17] each name two works.
**What standard practice requires.** A resolvable data record and an unambiguous bibliography.
**Assessment.** Gap.
**Claims affected.** E-14.
**What would close it.** Deposit data; renumber references.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | E-14; Topic 6 |
| P-2 | Uncertainties defined and propagated | departs | D-03; Topic 3 |
| P-3 | Signal-off control | complies | B-03; Topic 2 |
| P-4 | Alternative fringe cavities tested | departs | C-04 |
| P-5 | Processing steps described | departs | C-03; Topic 3 |
| P-6 | Evidence proportionate to claims | departs | E-02, E-13 |
| P-7 | Values consistent and recomputable | departs | D-01, D-06, E-07, A-06 |
| P-8 | Replication; scatter against errors | not enough detail to tell | D-04; Topic 5 |
| P-9 | Calibration velocity measured here | departs | D-02 |
| P-10 | More than one flight length | departs | D-03, D-05 |
| P-11 | Background handled and checked | complies | B-02; Topic 2 |
| P-12 | Pulse width after 2DEG | departs | E-02 |
| P-13 | Model reproduces magnitude | departs | D-01, E-09 |

## Effect on verdicts

No verdict changed.
