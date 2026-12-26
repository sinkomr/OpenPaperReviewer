# Phase 5: Methods deep-dive

## Topic 1: Electrical probe and temperature scale

**What the paper does.** Uses motors as generators and a capacitor as energy store; defines kT = <E_K>; κ = α²C/J (p. 2).

**What standard practice requires.** State J and how the bath temperature is obtained [C-001, C-004].

**Assessment.** Sound idea: the energy is read directly as a voltage, with no calibration of force or position. Gap: J, κ and the measurement of kT_H and kT_L are not given. The lines of Fig. 4a correspond to κkT_H ≈ 9.34e-9 J; with α and C1 this gives J ≈ 4.2e-8 kg m² if kT_H = 2.16e-6 J, which agrees with the estimate m a²/12 ≈ 4.2e-8 kg m² for a 2 cm × 2 cm × 0.4 mm steel blade (rotor inertia neglected). The scale is therefore plausible.

**Claims affected.** A-05, B-06, C-09.

**What would close it.** State J, the estimator of kT and its uncertainty.

## Topic 2: Energy accounting of the compression

**What the paper does.** Discharges C2 through R_Z and recharges C1 from a source; sets W = (1−λ)U_L/λ (p. 3).

**What standard practice requires.** Work from the source's measured voltage and current; all dissipation listed (reviewer's judgement).

**Assessment.** Gap: the source energy is at least 1.5 U_L at λ = 0.5 (2.0 U_L drawn at the output voltage), not U_L; no current is recorded.

**Claims affected.** A-09, B-02, B-05, B-07.

**What would close it.** A current-sense resistor at the output of G, or a lossless charge-recovery step with its efficiency measured.

## Topic 3: Averages and their consistency

**What the paper does.** Plots four means per state with error bars and theory lines (Fig. 4a), and a ratio with error bars (Fig. 4b).

**What standard practice requires.** Means from a common data set; identities as checks; defined uncertainties.

**Assessment.** Sound: a wide range of temperature ratios, both signs of heat flow, lines with no visible offset. Gap: the plotted means break the exact identity <Q_H> = −<Q_L>/λ, <Q_L> exceeds <W> at r ≈ 0.91, the Fig. 4b points differ from the Fig. 4a ratios, and error bars are undefined.

**Claims affected.** B-06, B-07, D-01.

**What would close it.** Recompute all panels from one set of per-cycle records and release them.

## Topic 4: Distributions and model curves

**What the paper does.** Histograms at r = 0.87 with curves from a stretched exponential (Fig. 5).

**What standard practice requires.** Stated parameters, counting errors, curve equal to the stated formula.

**Assessment.** Fig. 5a curves follow Eqs. (12), (14), (15) with μ = 1.5 (reviewer's numerical check) and the histograms support them. Fig. 5b's curve is not Eq. (16)'s distribution; Eq. (17) lacks a factor 1/λ; μ is unstated; no error bars; one ratio; the blade energy distribution itself is not shown.

**Claims affected.** C-01, C-05, C-07, C-08, C-09.

**What would close it.** Show p(E_k); replot Fig. 5b; repeat at two or three ratios.

## Topic 5: Availability and replication

**What the paper does.** No data or code statement; "thousands of cycles" with no count per state.

**What standard practice requires.** Data and cycle numbers (C-AVAILABILITY, C-STATISTICS).

**Assessment.** Gap. Histogram levels in Fig. 5a suggest about 2.7e3 cycles for the heats (reviewer inference).

**Claims affected.** B-06, C-05, C-09.

**What would close it.** Release per-cycle voltages; state N.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 5 |
| P-2 | Uncertainties defined and calibration | departs | Topics 3, 4; B-06 |
| P-3 | Null condition and alternatives | departs (no equal-bath or swap control; optional) | A-01 |
| P-4 | Processing steps described | departs | Topics 3, 4 |
| P-5 | Conclusions match results | departs | D-01, D-05 |
| P-6 | Figures, equations, text agree | departs | B-06, B-07, C-06, C-07, C-08 |
| P-7 | Cycle numbers and scatter | not enough detail to tell | Topic 5 |
| P-8 | Temperature defined and measured | not enough detail to tell | Topic 1 |
| P-9 | Work measured from source | departs | Topic 2; A-09 |
| P-10 | Electrical and mechanical times | not enough detail to tell | A-05 |
| P-11 | Efficiency statistic and normalization | departs | C-07 |
| P-12 | Parameters fixed independently | not enough detail to tell | C-09 |

## Effect on verdicts

No verdict changed.
