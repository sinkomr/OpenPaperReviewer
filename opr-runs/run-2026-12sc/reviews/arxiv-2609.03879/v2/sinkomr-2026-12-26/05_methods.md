# Phase 5: Methods deep-dive

## Topic 1: Cavity quality factor measurement

**What the paper does.** Joint scalar Fano fit of S21, S11 and S22 at 8 T (p. 16, Supplementary Note); field sweep in Fig. 2a.

**What standard practice requires.** A stated fit model with attention to line asymmetry [C-010], the field history, and uncertainties.

**Assessment.** Sound for the fit: weak coupling, three channels, consistent linewidth arithmetic. Gap: the sweep shows Q0 lower by about 15% while ramping than after a hold at 8 T, which the text does not say; no temperature or power is given for these data; no ring-down check.

**Claims affected.** C-01, B-04.

**What would close it.** State field history, temperature and drive power; add a ring-down measurement.

## Topic 2: Rutile surface resistance and geometry factors

**What the paper does.** Grutile = 104.8 Ω for two tape endplates; fits above 1 or 2 T; Gcavity = 446.7 Ω (pp. 8, 15–16).

**What standard practice requires.** A systematic error on Rs, about 10% for this method in [C-007], and a described geometry model.

**Assessment.** Gap: only fit covariance is quoted; values depend on the fitted zero-field reference; G = 446.7 Ω is above the closed-pillbox 367 Ω for 42 × 90 mm and its model is not described. Q0 itself is unaffected.

**Claims affected.** B-01, B-02, B-04.

**What would close it.** Uncertainty budget, fit-range test and the simulated geometry with participation by surface.

## Topic 3: Controls for loss attribution

**What the paper does.** Compares four cavities that differ in several properties at once (Table 2) and states the cause of each limit.

**What standard practice requires.** One variable changed at a time, or a loss budget checked by measurement.

**Assessment.** Gap. No gap width, gap scan, matched delaminated and non-delaminated pair, or GdBCO surface resistance is reported. The zero-field 22.3 µΩ is not divided among channels.

**Claims affected.** A-07, A-08, C-05, C-06, C-07, D-03.

**What would close it.** A matched pair, a gap-width series, and rutile measurements of each tape.

## Topic 4: Noise calibration

**What the paper does.** Y-factor with a 70 to 150 mK source, then spectrum comparison (pp. 17–18).

**What standard practice requires.** The same, with an uncertainty, as in [C-001].

**Assessment.** Sound method and a consistent noise budget. Gap: no uncertainty on Tsys; the 3% used in the limit is smaller than the 16 in 204 mK of [C-001].

**Claims affected.** D-05, F-05.

**What would close it.** Tsys against frequency with error bars.

## Topic 5: Baseline removal, candidates and limits

**What the paper does.** Dual Savitzky–Golay filter, windows 181 and 161, efficiency 52% from Monte Carlo; 3.718σ threshold; rescans (pp. 20–21).

**What standard practice requires.** Filter attenuation quantified by simulation or injection and carried into the limit [C-009].

**Assessment.** Mostly sound: attenuation is simulated and applied, raw and processed spectra are shown (Fig. 4), and the grand spectrum is near unit Gaussian. My rough sensitivity estimates agree with the limit (F-03). Gaps: no uncertainty on the efficiency, no hardware injection, rescans not shown, four markers visible for five candidates.

**Claims affected.** F-01, F-03, F-05.

**What would close it.** Efficiency with uncertainty, rescan spectra, limit data.

## Topic 6: Scan-rate comparison

**What the paper does.** Ratios of parameters between the 2020 copper set-up and the HTS set-up (Table 4).

**What standard practice requires.** Matched conditions, or material and design factors kept apart [C-006].

**Assessment.** The arithmetic is correct and every factor is tabulated, which lets a reader separate them. Gap: the headline bundles volume, form factor, field, noise and Q, against a comparator with a degraded Q and one run with poor thermal contact [C-001].

**Claims affected.** E-02, E-03.

**What would close it.** A copper twin of the Architecture B cavity, or a split statement of the factors.

## Topic 7: Availability

**What the paper does.** Data and code on reasonable request (p. 21).

**What standard practice requires.** Deposited data for the main results.

**Assessment.** Gap: the limit curve and Q(B) data are not deposited.

**Claims affected.** F-03, C-01.

**What would close it.** A public repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties on headline values | departs | Topics 1, 4, 6 |
| P-3 | Calibrations described | not enough detail to tell | Topic 4 |
| P-4 | Control isolating delamination | departs | A-07; Topic 3 |
| P-5 | Loss attributions tested | departs | Topic 3 |
| P-6 | Processing described and robust | not enough detail to tell | Topic 5 |
| P-7 | Evidence in proportion | departs | A-07, E-02 |
| P-8 | Conclusions within results | departs | E-03, G-01 |
| P-9 | Internal consistency | departs | 8.3 against ∼8.4 in listing; β range |
| P-10 | Figures match text | departs | four markers in Fig. 4c; C-01 hold |
| P-11 | Number of devices | complies | Table 2, one of each |
| P-12 | Data exclusions disclosed | complies | B-01 |
| P-13 | Field history of Q0 | departs | C-01; Topic 1 |
| P-14 | Geometry factors and participation | departs | B-04; Topic 2 |
| P-15 | Rs systematic uncertainty | departs | B-01, B-02 |
| P-16 | Filter attenuation measured | complies | Topic 5 (simulation) |
| P-17 | Matched scan-rate comparison | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
