# Phase 5: Methods deep-dive

## Topic 1: Preparation

**What the paper does.** Inspection, flash BCP (aim 4–6 µm) without rotation, 600 °C for 24 h, narrow-wand HPR (pp. 2–3).

**What standard practice requires.** Removal, baking and rinsing with achieved values reported [C-010].

**Assessment.** Sound choices with stated reasons. Gap: achieved removal, furnace pressure and test vacuum are not given, and there is no baseline test.

**Claims affected.** A-02, A-03.

**What would close it.** Frequency shift or wall-thickness change from BCP; vacuum records.

## Topic 2: Q0 measurement

**What the paper does.** 0-mode Q0 at two laboratories with an assumed 10 % uncertainty; G = 823 Ω from simulation (Fig. 6).

**What standard practice requires.** An uncertainty built from the coupling factors and power calibrations of the actual set-up, and the residual field at cooldown [C-010].

**Assessment.** The two-site repeat is a real strength. Gap: the uncertainty is taken from literature, so shape differences and the trapped-flux reading cannot be judged. Rs = 78–87 nΩ against a BCS estimate near 39 nΩ implies a residual of order 40–50 nΩ (derived here; the BCS figure is scaled from 1.3 GHz by f²).

**Claims affected.** C-01, C-02, C-04, D-08.

**What would close it.** Per-point error budget, Q0 against temperature, fluxgate data.

## Topic 3: Spectrum and lock

**What the paper does.** Stitched VNA sweeps at Fermilab, short sweeps at DESY, phase from two pickups (Figs. 4, 5).

**What standard practice requires.** Splitting from sweeps short against frequency drift.

**Assessment.** The phase comparison of the two pickups is clear and useful. Gap: no uncertainty on the splitting.

**Claims affected.** B-02, B-03, B-05, B-06.

**What would close it.** Repeated two-peak sweeps with a pressure log.

## Topic 4: The π-mode behaviour

**What the paper does.** Verbal description (p. 5) and two electron-based hypotheses tested only by simulation (§IV).

**What standard practice requires.** Time-resolved mode powers, an electron signature, and a test of parametric instability for two high-Q modes coupled through wall motion [C-005].

**Assessment.** Gap, the largest in the paper. The paper states that neither hypothesis is confirmed.

Order-of-magnitude estimate (derivation by this review; a hypothesis, not a finding about what happened). Stokes process: π photon → 0 photon + phonon. With coupling rate per displacement G = ωC/(2V^(1/3)) (units rad s⁻¹ m⁻¹; C, defined as in Eq. (A.3), is dimensionless), the single-mode threshold 4g₀²n/(κγ) = 1, g₀ = G·x_zpf, x_zpf² = ħ/(2MΩ), n = U/(ħω), κ = ω/Qs, γ = Ω/Qm gives

U_th = M Ω ω κ γ / (2G²) = 2 M Ω² V^(2/3) / (C² Qs Qm)   [kg · s⁻² · m² = J].

Inputs: M ≈ 4.4 kg (2 × 2.2 kg, the mass tabulated in [C-001] for one 2 mm-walled sphere of 0.102 m radius; assumed), V ≈ 8.9 L (both cells, since C is normalised over the cavity volume [C-008]), Ω = 2π·10.9 kHz, Qs ≈ 6.2e9 (Q0 = 1e10 with Qext = 1.6e10), Qm extrapolated beyond the measured 4.8 kHz.

| C | U_th at Qm = 1e3 | 3e3 | 1e4 |
|---|---|---|---|
| 0.01 | 2.9 J | 1.0 J | 0.29 J |
| 0.03 | 0.32 J | 107 mJ | 32 mJ |
| 0.1 | 29 mJ | 10 mJ | 2.9 mJ |
| 0.3 | 3.2 mJ | 1.1 mJ | 0.3 mJ |

Detuning δf of the mechanical mode from the splitting multiplies U_th by 1 + (2δf/Δf)², where Δf is the sum of the mechanical linewidth f_m/Qm and the 0-mode linewidth (0.34 Hz). At Qm = 3e3, Δf ≈ 4.0 Hz: about 26 at 10 Hz, 230 at 30 Hz, 2500 at 100 Hz. The result scales as C⁻² and roughly δf², so it is most sensitive to the two quantities not measured. Fig. 15 of [C-008] shows several hundred modes between 4 and 8 kHz, so a mode within some tens of hertz of 10.9 kHz is plausible but not shown. The model omits the split 0-to-π overlap for the real field flatness and helium loading. It would be ruled out if no wall signal at the splitting appears while the 0-mode grows, or if the onset does not move when the splitting is changed.

**Claims affected.** D-01, D-02, D-04, D-07.

**What would close it.** Watch the piezos (as sensors) at 10.9 kHz during π drive; change the splitting and repeat.

## Topic 5: Multipacting simulation

**What the paper does.** Time-domain tracking on ideal geometry with an automatic exponential-growth criterion (p. 7).

**What standard practice requires.** Stated code, secondary-yield curve, mesh, seed population, driven mode, trajectories [C-006].

**Assessment.** Reporting the negative result below 0.6 J and the ideal-geometry limitation is sound. Gap: inputs unstated; low-energy cases not reproduced.

**Claims affected.** D-05, D-06, D-07, D-09.

**What would close it.** Inputs, trajectories, π-mode runs.

## Topic 6: Mechanical Q

**What the paper does.** Piezo drive with 0-mode pumped, sideband ring-up in zero span, hand-set ton, fit of Eq. (1) (pp. 5–6).

**What standard practice requires.** Ring-up and ring-down, or a resonance-width fit, with repeats [C-002].

**Assessment.** Measuring in helium in the working frame is the right environment, and the order of magnitude is robust. Gap: the recorded ring-down is not analysed and disagrees with the fitted value for that mode by about 2.7 times; pulse length and grey points do not match the figure; stored energy is not stated.

**Claims affected.** F-02, F-04, F-05, F-08.

**What would close it.** Ring-down fits for each mode; a Lorentzian sweep as a third estimate.

## Topic 7: Pressure sensitivity

**What the paper does.** 12 h regression of 0-mode frequency on helium pressure (Fig. 7).

**What standard practice requires.** Slope with uncertainty.

**Assessment.** Sound; the correlation is tight over a wide pressure range.

**Claims affected.** E-01, E-02.

**What would close it.** Quote the fit uncertainty; correct the 18 mbar / 700 Hz wording.

## Topic 8: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** A statement of where data are.

**Assessment.** Gap: traces for Figs. 4–9 and the π-mode records would settle several points.

**Claims affected.** D-01, F-05.

**What would close it.** A data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 8 |
| P-2 | Uncertainties and calibration | departs | Topics 2, 3, 7; F-05 |
| P-3 | Controls for claimed effects | departs | A-03; Topic 4 |
| P-4 | Alternatives tested | departs | D-02, C-04, F-07 |
| P-5 | Processing described and robust | departs | B-03, F-05 |
| P-6 | Conclusions match results | departs | D-07, E-02 |
| P-7 | Internal consistency | departs | D-10, E-01, F-05 |
| P-8 | Repeats and scatter | not enough detail to tell | D-08, F-05 |
| P-9 | Rs against BCS plus residual | complies (value is high but physical) | A-03; Topic 2 |
| P-10 | Mechanical Q cross-checks | departs | F-01, F-05; Topic 6 |
| P-11 | Parametric instability excluded | departs | D-02; Topic 4 |
| P-12 | Multipacting tied to signature and energy | departs | D-04, D-07; Topic 5 |

## Effect on verdicts

No verdict changed.
