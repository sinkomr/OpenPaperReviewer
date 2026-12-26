# Methods deep-dive

## Topic 1: Devices, fabrication and measurement

**What the paper does.** Shows a contact schematic and images of two R6G devices (Fig. S16). There is no section on fabrication or measurement.

**What standard practice requires.** Stacking identification, hBN thickness and alignment, n and D calibration, excitation and frequency, contact configuration and the device behind each figure, so results can be checked and repeated.

**Assessment.** Gap. None of these is stated. Alignment matters for B-04: a moiré potential is an alternative source of gaps with C ≠ ν.

**Claims affected.** B-04, D-02, D-03, E-02.

**What would close it.** A methods section and a device-by-figure table.

## Topic 2: Quantum Hall analysis and nCDW

**What the paper does.** Converts R∥, R⊥ to σ (Fig. 2), takes C from plateaus and computes nCDW = n − C B/Φ0 (p. 3), extrapolates with guide lines (Figs. 2e, M3).

**What standard practice requires.** Stated plateau tolerance, fitted trajectories with uncertainties [C-007 for plateau and re-entrance].

**Assessment.** Sound for the plateaus in Fig. 2 and S6c. Gaps: no uncertainties; guide-line extrapolation; nCDW not measured below ratio 2; one filling factor misstated; one labelled state not at an integer.

**Claims affected.** B-02, B-05, B-08, C-03, C-05.

**What would close it.** Tables of (n, B, C) per state with fits.

## Topic 3: Nonlinear transport

**What the paper does.** d.c.-biased differential resistance (Figs. 2f, 4, M5, M6, S4, S5).

**What standard practice requires.** Circuit described, threshold study, current-reversal symmetry; negative dV/dI can arise through circuit astability [C-002].

**Assessment.** Gap. Negative values in S5 occur for one current polarity and are absent at the pocket centres in Fig. 4b,c. Fig. 4c zero-bias dV⊥/dI (about 1.5 kΩ, n = 0.87, 2 T, D = 1005) does not match R⊥ ≈ 4.2 kΩ in the re-entrant stripe of Fig. 3b at the same n and B (panel label D = 1005, caption D = 990). 1.5 kΩ is h/17e², near ν = 18, not the h/6e² of Fig. 3b.

**Claims affected.** D-02, F-03, F-07.

**What would close it.** Both traces with device, contacts and D stated; signed colour scales; source–drain exchange.

## Topic 4: Temperature and field hysteresis

**What the paper does.** Compares warming and cooling R(T) (Figs. 2g,h, 3f, 4e,f) and forward and reverse B sweeps (M9b); control in Fig. S10.

**What standard practice requires.** Rate dependence and extrapolation to zero rate [C-014].

**Assessment.** Gap. No rates given; control traces vary too slowly to bound a small lag.

**Claims affected.** D-03, F-04, E-10.

**What would close it.** Rate series or point-by-point stabilized measurements.

## Topic 5: Superconductivity diagnosis

**What the paper does.** R∥ and R⊥ to zero, critical current, power-law V(I), field and density dependence.

**What standard practice requires.** The same, with contact-configuration checks and more than one device [C-004].

**Assessment.** Largely sound: several signatures, noise floor stated (±3 Ω, Fig. M8). Gaps: configuration and device not stated; T_BKT not given; continuity to B = 0 not mapped.

**Claims affected.** E-02, E-03, E-05, E-06.

**What would close it.** Low-field n–D maps; a second configuration.

## Topic 6: Band calculations

**What the paper does.** Continuum model at internal fields of 21 and 76.4 mV/nm.

**What standard practice requires.** Screening model linking them to the applied D.

**Assessment.** Gap: link not given.

**Claims affected.** A-01, A-03.

**What would close it.** Self-consistent electrostatics at the measured D.

## Topic 7: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** A repository or a stated reason.

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** Deposit of the map and sweep data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties carried through | departs | B-07, C-03, Topic 2 |
| P-3 | Calibration of n, D, T | departs | Topic 1 |
| P-4 | Controls where effects absent | complies | S7, S10; limits in D-03 |
| P-5 | Alternatives excluded by measurement | departs | B-04, D-04 |
| P-6 | Processing steps described | not enough detail to tell | M7/S15 criteria given; guide lines, B-08 |
| P-7 | Independent probes for headlines | departs | F-01, D-02 |
| P-8 | Conclusions within results | departs | G-01, G-04 |
| P-9 | Values consistent and recomputable | departs | B-02, E-03, F-03, F-07 |
| P-10 | Reused data identified | departs | G-01 |
| P-11 | Devices per result | departs | Topic 1 |
| P-12 | Plateau quantization tolerance | departs | B-01, B-05 |
| P-13 | NDR separated from circuit | departs | D-02, F-03 |
| P-14 | Hysteresis rate independence | departs | D-03 |
| P-15 | Superconductivity checks | not enough detail to tell | E-02 |
| P-16 | Field hysteresis versus domains | departs | E-10 |

## Effect on verdicts

One claim was added from this phase (F-07, the Fig. 4c / Fig. 3b mismatch).

| Topic | Claims affected | Verdict before | Verdict after | Changed in Phase 3 file |
|---|---|---|---|---|
| 3 | F-07 | (not registered) | Partially Supported, Major (Minor after Phase 7) | group_F.md |
