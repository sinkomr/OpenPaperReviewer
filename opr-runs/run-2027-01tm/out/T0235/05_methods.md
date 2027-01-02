# Phase 5: Methods deep-dive

## Topic 1: Laser ARPES acquisition and momentum calibration
**What the paper does.** 6.6 eV laser ARPES, DA30, 1 meV resolution, cleaved at 40 K (Sec. II).
**What standard practice requires.** Stated measurement temperature, momentum conversion and a symmetry check of Fermi-surface maps (reviewer judgement from geometry).
**Assessment.** Sound: high-resolution spectra with sharp surface states. Gap: the k_x and k_y extents of Fig. 1a-c differ by about 1.4; "k/π" has no stated length unit; momentum zero differs between panels (Fig. 1d, 3a, 3e, 3f); Fig. 1e, f have unlabelled energy axes on a scale different from 1d.
**Claims affected.** C-01.
**What would close it.** Calibrated k axes, labelled energies, a common scale.

## Topic 2: Surface stability after cleaving
**What the paper does.** States vacuum pressure; gives no time since cleave.
**What standard practice requires.** Control of time-dependent surface doping; Jiang et al. report about 100 meV shifts from UV-assisted hydrogen adsorption in a related crystal, and otherwise no significant aging for more than two weeks in good vacuum [C-008].
**Assessment.** Gap.
**Claims affected.** C-03, C-04, C-10.
**What would close it.** Time stamps, a first-spectrum and last-spectrum comparison.

## Topic 3: Peak and width analysis
**What the paper does.** EDC peak positions (Fig. 2a, b), Fermi calipers (Fig. 2c), Lorentzian MDC fits (Figs. 4, 5).
**What standard practice requires.** Fit model, background, range, uncertainties, and a statement of which spectrum each plotted value comes from.
**Assessment.** Gap. Values at 40% and 50% Te agree between figures; the 24% values do not (C-07), and the left-right width order differs between Fig. 4 and Fig. 5a (D-03).
**Claims affected.** C-07, C-08, D-03, D-04.
**What would close it.** A table of every spectrum with E_D, Δk and widths with uncertainties.

## Topic 4: Composition
**What the paper does.** EDS, eight readings per growth (Table I).
**What standard practice requires.** The composition of the measured pieces, in the formula's variable.
**Assessment.** Partly sound: the table is given in full, with its scatter. Gap: "% Te" is atomic percent; x = 0.39, 0.67, 0.83; the text names x = 0.5 for the Te-rich crystal; composition of the ARPES and transport pieces not given.
**Claims affected.** B-01, F-03.
**What would close it.** EDS on each measured piece, quoted as x.

## Topic 5: Resistivity measurement
**What the paper does.** Shows ρ(T) from about 1-3 K to 300 K (Fig. 6). No experimental description at all.
**What standard practice requires.** Geometry, thickness, contacts, current, linearity checks; for surface conduction, a separation of channels by thickness, Hall, oscillations or gating, as in Ren et al. [C-012] and Kushwaha et al. [C-011].
**Assessment.** Gap, and the largest one.
**Claims affected.** E-04, E-08, E-11, F-01, F-02.
**What would close it.** A methods paragraph, thickness series at 2 K, Hall data.

## Topic 6: Replication and uncertainty
**What the paper does.** Two spots per composition (Fig. 3); one transport curve each.
**What standard practice requires.** Number of cleaves and crystals, error bars.
**Assessment.** Showing two spots is sound practice and it is what reveals the spread; no uncertainties anywhere.
**Claims affected.** C-08, C-10, D-03.
**What would close it.** Several cleaves and crystals per composition.

## Topic 7: Data availability
**What the paper does.** Raw data said to be at Harvard Dataverse.
**Assessment.** Stating a repository is sound; its contents could not be checked here (host blocked).
**Claims affected.** B-03.
**What would close it.** Opening the deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and analysis availability | not enough detail to tell | Topic 7; B-03 |
| P-2 | uncertainties and calibration | departs | Topics 3, 6 |
| P-3 | controls and alternatives | departs | D-04, F-01 |
| P-4 | processing described | departs | Topic 3 |
| P-5 | evidence matches conclusions | departs | F-01, F-02 |
| P-6 | agreement across paper | departs | C-07, D-03, E-05, F-03 |
| P-7 | independent samples stated | departs | Topic 6 |
| P-8 | surface aging controlled | not enough detail to tell | Topic 2 |
| P-9 | Fermi-map symmetry | departs | C-01 |
| P-10 | surface and bulk separated | departs | Topic 5; F-01 |
| P-11 | transport geometry given | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
