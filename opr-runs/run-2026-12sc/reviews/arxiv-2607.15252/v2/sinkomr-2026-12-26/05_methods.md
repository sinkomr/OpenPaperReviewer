# Phase 5: Methods deep-dive

## Topic 1: Fitting and model parameters

**What the paper does.** Red curves in Figs. 2d, 2f and maps in Fig. 3 from linear response (pp. 3-4, SI IV).

**What standard practice requires.** Printed parameters regenerate the curve; free parameters, temperature, impedance and errors are stated.

**Assessment.** gap: Cr as printed gives mHz (B-03); T, Z, fit procedure and errors absent; Fig. 2f fit at Rt below RK, outside the stated validity (p. 13) [C-001].

**Claims affected.** B-02, B-03, B-07

**What would close it.** Release fit code and parameters.

## Topic 2: Scanning gate measurement and identification of Coulomb blockade

**What the paper does.** Tip-voltage maps and sweeps at several heights (Figs. 1, 2, S6, S10).

**What standard practice requires.** Periodicity tracked against position and a competing mechanism discriminated.

**Assessment.** Sound: rings, many periods, height dependence, a TLS in the same view for contrast.

**Claims affected.** A-01, A-02, A-05

**What would close it.** Nothing essential.

## Topic 3: Power and temperature dependence

**What the paper does.** Figs. 2b, S7, S8.

**What standard practice requires.** Response versus photon number down to the single-photon level; fitted width versus temperature.

**Assessment.** gap: loss modulation unresolved at low power; widths not extracted versus T; S8 does not follow the thermal model, the lifetime-broadening explanation does not fit the fitted Rt, and only one defect has temperature data.

**Claims affected.** B-09, B-10, B-11

**What would close it.** Averaged low-power loss; FWHM(T).

## Topic 4: Fourier separation of defects

**What the paper does.** Detrend, window, DFT, whitening (SI VIII). Steps are described well.

**What standard practice requires.** Harmonics tested quantitatively before counting; raw and processed data shown.

**Assessment.** Sound description; gap in the harmonic test: S14 peaks in 1:2:3 ratio and no plot of the ratios against position.

**Claims affected.** D-01

**What would close it.** Ratios versus position for each labelled peak.

## Topic 5: Sample characterisation and identification of grains

**What the paper does.** XRR, XRD, AFM, SEM, EDS on Nb on Si (SI VII).

**What standard practice requires.** Characterisation tied to the defects measured, including the NbN device.

**Assessment.** gap: no spatial correlation, nothing on NbN, one electrostatic simulation with a silicon substrate.

**Claims affected.** C-01, C-04, C-05

**What would close it.** Per-defect size estimate; TEM of oxide.

## Topic 6: Statistics, sampling and comparison with TLS

**What the paper does.** Three resonators, several defects (p. 5).

**What standard practice requires.** Scanned area, null regions, counts of both defect kinds.

**Assessment.** gap: none listed, no TLS count, no single-photon loss budget, no qubit.

**Claims affected.** D-02, D-03, D-07

**What would close it.** Scan log and loss budget.

## Topic 7: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data and code deposited or reason given.

**Assessment.** gap.

**Claims affected.** A-06, C-07

**What would close it.** Deposit raw sweeps, fit and Fourier code, thermal-cycling and Tc data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | Topic 7 |
| P-2 | uncertainties on fits and sizes | departs | Topic 1; C-04 |
| P-3 | condition with effect absent | complies | A-02, C-10 |
| P-4 | alternatives tested | departs | C-01, D-01 |
| P-5 | processing described | complies | Topic 4 |
| P-6 | conclusions match results | departs | D-03, D-07, D-08 |
| P-7 | consistent, recomputable values | departs | B-03, B-06, B-08 |
| P-8 | sampling for 'common' | not enough detail to tell | D-02, D-03 |
| P-9 | parameters give response | departs | B-02, B-03 |
| P-10 | width versus temperature | departs | B-10, B-11 |
| P-11 | single-photon loss | departs | B-09, D-07 |
| P-12 | harmonics excluded | not enough detail to tell | D-01 |

## Effect on verdicts

No verdict changed.
