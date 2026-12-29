# Phase 5: Methods

## Topic 1: Readout calibration and current budget

**What the paper does.** Δv = Rs ΔI through a SQUID; L = 9.8 nH from noise; Rs = 21.4 mΩ (Figs. 3(b), 5) and 2.13 mΩ (Fig. 5).

**What standard practice requires.** Stated gain, Rs and uncertainties, and a check that signals respect current conservation.

**Assessment.** Gap. The decay time matches L/Rs (sound), and the Φ0 areas at two shunts agree within about 7 % (sound). The largest pulses exceed Ib (claim C-05); Fig. 4(d) has about 19 steps where 3 µA allows 14. Rs for Figs. 4, 6, 8 is not stated.

**Claims affected.** C-05, B-01.

**What would close it.** Per-figure Rs, the pulse-height estimator, and raw traces of the largest events.

## Topic 2: What flux quantization can and cannot show

**What the paper does.** Identifies area Φ0 with a traversing vortex pair (Sec. III A).

**What standard practice requires.** A vortex-specific control.

**Assessment.** Gap. Circuit of Fig. 2(a): with ΔI the current diverted to the shunt, v = L dΔI/dt + Rs ΔI. Integrate from before the pulse to after it, ΔI = 0 at both ends: ∫Rs ΔI dt = ∫v dt. By the Josephson relation ∫v dt = Φ0 Δφ/2π [V s = Wb]. If the film ends superconducting at the same current, Δφ = 2πn. So the area is nΦ0 for any transient. If the dissipative interval td is much shorter than L/Rs (0.46–4.6 µs), Rs ΔI barely drains during it and the peak current is nΦ0/L, so the heights form a comb too. The result assumes the film recovers fully and behaves as one lumped two-terminal element.

**Claims affected.** B-03, C-01, C-02, F-03.

**What would close it.** Field, width or edge dependence, or GHz-bandwidth time resolution.

## Topic 3: Counting statistics

**What the paper does.** g(2) of step counts against Ib and Tb (Fig. 7); distribution at one point (Fig. 8).

**What standard practice requires.** A definition of g(2), uncertainties, and the relation between step count and photon number.

**Assessment.** Gap. Let each of N detected photons (Poisson, mean λ) give m steps, independent, and k = Σm. Then <k> = λ<m>, and <k(k−1)> = λ(<m²> − <m>) + λ²<m>². So g(2) = <k(k−1)>/<k>² = 1 + (<m²> − <m>)/(λ<m>²). Since <m²> ≥ <m>², g(2) ≥ 1 + (1 − 1/<m>)/λ. With <m> = 3.22 and λ = 0.77 the bound is 1.90; at λ = 7.6 it is 1.09. The counts of Fig. 8(a) give 1.93 with zero-step records included (1.05 without them; that estimator is bounded by a quarter of the largest count, so it cannot produce the values near 120 in Fig. 7(a)). The photon-level g(2) of 0.97 reproduces (sound).

**Claims affected.** E-02, E-03, E-04.

**What would close it.** Publish counts and the g(2) formula.

## Topic 4: Pulse integration and decomposition

**What the paper does.** Averages pulses per peak and integrates; fits two exponentials (Eq. 3); at 98 mK uses peak 3 divided by 3 (Sec. III A).

**What standard practice requires.** Selection windows, fit ranges, constraints and residuals.

**Assessment.** Gap. Fit windows are not given; the data show structure between the two exponentials. The text says first-peak statistics at 98 mK were insufficient, yet Fig. 6(b) shows a single-step averaged pulse at 98 mK without saying how it was built.

**Claims affected.** B-05, B-06.

**What would close it.** State event counts, windows and residuals.

## Topic 5: Controls, nulls and calibration of photon number

**What the paper does.** µin and η = 76 % (from TES mode); no light-off data shown.

**What standard practice requires.** Dark-count record, µin calibration, efficiency measured in the operating mode.

**Assessment.** Partly sound: at 3 µA, 98 mK the zero-step fraction 0.46 equals exp(−0.77), which argues for small dark counts and a consistent ηµin there. Gap elsewhere: Fig. 4 has far more zero-step records than exp(−3.8) = 0.02 would give, so internal efficiency is well below one at those points and is not discussed.

**Claims affected.** E-02, E-06, F-04.

**What would close it.** µin = 0 records and efficiency against bias.

## Topic 6: Availability

**What the paper does.** No data or code statement; one device.

**What standard practice requires.** A statement of availability.

**Assessment.** Gap; it matters here because E-03 and C-05 could be settled from raw counts.

**Claims affected.** E-03, C-05.

**What would close it.** Deposit pulse records and analysis code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | calibrations and uncertainties | departs | Topic 1; F-01 |
| P-3 | nulls and controls | departs | Topic 5 |
| P-4 | processing described | not enough detail to tell | Topic 4 |
| P-5 | evidence matches claim strength | departs | C-01, F-02, F-03 |
| P-6 | internal consistency | departs | C-06, E-01, E-04, B-06 |
| P-7 | sample sizes and estimators | departs | Topic 3 |
| P-8 | current budget | departs | Topic 1; C-05 |
| P-9 | quantization identifies carrier | departs | Topic 2 |
| P-10 | g(2) of multi-step counts | departs | Topic 3; E-03 |
| P-11 | assignment quantified | departs | E-05 |

## Effect on verdicts

No verdict changed.
