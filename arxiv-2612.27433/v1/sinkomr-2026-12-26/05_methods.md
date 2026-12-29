# Phase 5: Methods deep-dive

## Topic 1: Single-shot EUV-pump, electron-probe diffraction

**What the paper does.** 25 nm, 50 fs FEL pulses pump; 100 keV, about 10 fC bunches probe; each shot is on fresh material with a pristine reference (p. 2).

**What standard practice requires.** Referencing each destructive shot and knowing pump, probe and timing.

**Assessment.** Sound in design: fresh-spot referencing and laser-derived photoemission timing are strengths. Gaps: bunch length is simulated (A-02); the stated sub-10 fs jitter omits RF and voltage terms (A-01).

**Claims affected.** A-01, A-02, F-02.

**What would close it.** A measured cross-correlation and delay drift.

## Topic 2: Fluence, absorbed energy and probed regions

**What the paper does.** Gaussian profiles from YAG images, 28 uJ, incident fluence equated with absorbed energy over 20 nm, three region estimates (SI 1.3).

**What standard practice requires.** A measured absorbed energy density and a probe small compared with the pump, or a model of the whole average that reproduces the data.

**Assessment.** Gap. The probe (sigma 77 um) is 2.3 times wider than the pump (34 um), so the signal mixes vaporising, molten, coexisting and cold material. Melting is placed at 1/37 of peak fluence, where Gaussian wings are least certain. The stated fractions do not fit the measured Bragg losses (B-01). The c-Au foil (15 nm) is assigned fractions computed for 20 nm.

**Claims affected.** B-01, B-02, C-02, D-01, D-02.

**What would close it.** A probe smaller than the pump or annular excitation; damage-spot imaging.

## Topic 3: Controls and alternative explanations

**What the paper does.** Compares c-Au with p-Au; simulates suppression of the acoustic mode.

**What standard practice requires.** A condition in which the claimed effect must be absent: here c-Au pumped below melting. Coherent breathing can modulate single-crystal Bragg intensity through the deviation parameter [C-002].

**Assessment.** Gap. No sub-melting run, fluence series or tilt series is reported. The simulated suppression test tests the model, not the data.

**Claims affected.** D-01, D-02, D-03, D-06.

**What would close it.** A fluence series on c-Au including below-threshold shots.

## Topic 4: Fitting, sampling and statistics

**What the paper does.** Exponential plus damped-sine fits with fixed phases; S(q) fit with fixed frequency; fit errors as error bars; 10-20 shots per delay.

**What standard practice requires.** Free nuisance parameters or a stated reason, repeat scans, and sampling below half the period.

**Assessment.** Partly sound: model comparison by chi2 and AIC is shown, and a free refit of the plotted intensity also finds 7-8 ps (C-03). Gaps: 4-10 ps spacing after 10 ps; no repeat scans; phases imposed (C-04); peak-to-peak frequency spread exceeds quoted errors (C-05).

**Claims affected.** C-03, C-04, C-05, C-08, D-04, D-05.

**What would close it.** Repeated dense delay scans with shot-resolved uncertainties.

## Topic 5: Simulation and its comparison with data

**What the paper does.** TTM-MD on a 20 nm c-Au cell, diffraction along qz, lateral cooling added after 27 ps.

**What standard practice requires.** Matching the measured geometry, thickness and probed average before claiming reproduction.

**Assessment.** The simulation is described in detail and supports a mechanism in principle (E-01). It agrees with the data only qualitatively: period and oscillation size differ (E-02). Its electronic-temperature-independent potential is a stated limitation.

**Claims affected.** E-01, E-02, E-03, D-03.

**What would close it.** A forward model of the measured signal summed over the fluence distribution.

## Topic 6: Consistency and availability

**What the paper does.** Text, tables and SI give parameters; no data or code statement.

**Assessment.** Gaps: pulse energy 35 uJ (p. 2) and 28 uJ delivered (SI p. 8; the difference may be transmission, not stated); zone axis [130] called 18.4 deg from the [100] normal, which holds for [310] by cubic relabelling (cosmetic); holes "comparable to the FWHM" against a 182 um complete-melting diameter; no raw data, code or delay list.

**Claims affected.** B-01.

**What would close it.** Deposit frames, delay list and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties carried through | departs | C-05, C-06, B-01 |
| P-3 | Calibration of pump, timing | departs | Topics 1, 2 |
| P-4 | Null control | departs | Topic 3 |
| P-5 | Alternatives tested | departs | D-01 |
| P-6 | Processing described, robust | not enough detail to tell | C-04, C-08 |
| P-7 | Evidence matches tier-3 claims | departs | D-01, D-02 |
| P-8 | Conclusions match results | departs | F-01, D-03, D-04 |
| P-9 | Internal consistency | departs | A-01, Topic 6 |
| P-10 | Replication and scatter | departs | Topic 4 |
| P-11 | Intensity budget | departs | B-01, D-01 |
| P-12 | Non-melting Bragg modulation | departs | D-01 |
| P-13 | Delay sampling | departs | Topic 4 |
| P-14 | Simulation matches observables | departs | E-02 |

## Effect on verdicts

No verdict changed.
