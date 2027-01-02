# 05 Methods deep-dive

## Topic 1: Crystals, flakes and contacts

**What the paper does.** Stoichiometric melt growth, powder XRD (Fig. 1a), exfoliated flakes about 1 µm thick pressed onto 100 nm Ni or Au leads (Sec. II).
**What standard practice requires.** Composition analysis if stoichiometry is claimed; contact resistance and I–V linearity; flake orientation for a direction-dependent effect.
**Assessment.** Sound for phase identification, and the pre-patterned lead approach gives two lead metals in the same layout. Gap: no orientation, composition analysis or contact data.
**Claims affected.** A-01, A-02, C-07, D-10.
**What would close it.** EBSD or Laue orientation of each flake; two- and four-terminal resistances.

## Topic 2: Transverse-voltage geometry

**What the paper does.** Current through two leads; voltage across the two neighbours of one current lead (Fig. 1b). A second configuration is described only as rotated by 90°.
**What standard practice requires.** A stated lead assignment with polarity, and a reciprocity (current/voltage exchange) or field-reversal separation of Hall and longitudinal parts [C-001].
**Assessment.** Gap. The probes sit where current is most non-uniform; the second configuration cannot be reconstructed; Rxy(H) for the same traces is described elsewhere as 20°-rotated and at 1.2 K [C-007].
**Claims affected.** B-01, B-05, B-06, B-07, B-09, C-03, C-07.
**What would close it.** Publish the pin table for every trace and measure R12,34 and R34,12 at both field directions.

## Topic 3: Field sweeps and signal processing

**What the paper does.** Lock-in at 100 Hz–10 kHz, "multiple curves averaging" (Sec. III).
**What standard practice requires.** Sweep rate, time constant, number of sweeps, any offset subtraction; repeat loops [C-001].
**Assessment.** Sound in that raw noisy traces appear unsmoothed and both sweep directions are shown; the waisted loop shape is hard to produce by lag alone. Gap: parameters and repeats not given.
**Claims affected.** B-02, A-03, D-08.
**What would close it.** State the parameters; show two consecutive loops and one at a slower rate.

## Topic 4: Second-harmonic controls

**What the paper does.** Au reference, two temperatures, V2ω_xx, field sweeps.
**What standard practice requires.** Current reversal, voltage-lead exchange, phase, frequency dependence, many lead combinations against rectification [C-005]; B-parity against thermoelectric voltage [C-006].
**Assessment.** The Au reference, V2ω_xx and field sweep are useful and well chosen. Gap: none of reversal, exchange or phase; Fig. 3 is not V ∝ I²; the field dependence is mostly even in B.
**Claims affected.** A-04, D-01, D-02, D-04, E-02.
**What would close it.** The listed tests on the Fig. 3 and Fig. 4 devices.

## Topic 5: Controls for spin polarization

**What the paper does.** Compares Ni-lead with Au-lead devices.
**What standard practice requires.** A test that changes the injected polarization alone (judgement, unverified benchmark; P-6).
**Assessment.** The comparison is informative and the contrast is large. Gap: different flakes, unknown number of devices, no Ni magnetometry.
**Claims affected.** C-04, C-06, D-06, E-05.
**What would close it.** Ni and Au leads on one flake; AMR of the Ni pattern; a barrier or nonmagnetic spacer control.

## Topic 6: Replication, uncertainty and availability

**What the paper does.** Shows one example per condition; no uncertainties; no data statement.
**What standard practice requires.** Number of devices and how examples were chosen; data availability.
**Assessment.** Gap.
**Claims affected.** D-06, D-08, D-10.
**What would close it.** Device table and deposited traces.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | phase and composition | departs (composition) | A-01; Topic 1 |
| P-2 | contact characterization | departs | A-02; Topic 1 |
| P-3 | controls and heating | not enough detail to tell | B-04, D-04; Topic 5 |
| P-4 | lead assignment, reciprocity | departs | B-05, B-07; Topic 2 |
| P-5 | sweep and averaging parameters | departs | B-02; Topic 3 |
| P-6 | independent injection or surface test | departs | C-04, C-05; Topic 5 |
| P-7 | 2ω artifact checks | departs | D-01; Topic 4 |
| P-8 | quadratic law fit | departs | D-02, D-03 |
| P-9 | device number and selection | departs | D-06; Topic 6 |
| P-10 | citations say what is claimed | departs in part | B-03, C-01, E-04 |
| P-11 | same data and conditions everywhere | departs | B-06 |
| P-12 | data availability | departs | Topic 6 |
| P-13 | uncertainties and calibration | departs | Topic 6 |

## Effect on verdicts

No verdict changed in Phase 5. (Phase 7 later lowered D-02; see `07_verification.md`.)
