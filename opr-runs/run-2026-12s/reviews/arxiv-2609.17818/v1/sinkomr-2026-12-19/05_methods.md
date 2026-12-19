# Phase 5: Methods deep-dive

## Topic 1: Charge-sensing entropy through the Maxwell relation, single sensor, finite temperature step

**What the paper does.** Measures G along a straight path in the (V_LP, V_RP) plane with and without heating, averages, fits sums of tanh steps plus a linear background, and integrates ΔN/Δθ along the path (pp. 5–7, 11–13; Supplementary Notes 5, 6). Heating currents of 10 nA (Figs. 3, 4) or 20 nA (Fig. 5(a)) are driven with opposite polarity through two QPCs, and heat reaches the dot reservoir through an indirect chamber (Fig. 1(a); Supplementary Note 4). The temperature step is about 0.25–0.3 K from T_e,0 ≈ 0.2 K.

**What standard practice requires.** A Maxwell-relation derivative taken at nearby temperatures (a few tens of mK in refs. 4 and 8) [C-002, C-003]; a heating scheme that does not shift the reservoir potential [C-002]; equilibrium of the system with the reservoir, which is harder with closely spaced microstates [C-002]; a sensor signal that follows the quantity in the Maxwell relation, with unequal sensitivities treated explicitly [C-001].

**Assessment.** Gap, with sound parts. Sound: the balanced heating scheme is tested against an unbalanced one (Fig. S4(c), (d)); each far-detuned transition is normalised by its own step height (Fig. S5), which makes Fig. 3 insensitive to sensor asymmetry; the DQD derivation of Eq. (2) is correct (B-01); Γ is far below k_B T_e (A-07); integer degeneracies are recovered in three data sets to about 0.1 k_B. Gaps: (a) the protocol is tested numerically only for equal sensor sensitivities, while the sensor is stated to be asymmetric (B-02; my calculation gives errors of 0.06–0.5 k_B in ε-resolved cuts for 20–50 % asymmetry); (b) with ΔT/T ≈ 1.3, the estimator returns the average of S(T) over [T_e,0, T_e,1], not S at T̄_e; for J ≈ k_B T this changes Ω by about 4 % (2.48 against 2.59, D-03), small against the other effects but not zero; (c) T_e,L and T_e,R differ by about 0.1 K at 20 nA (A-03).

**Claims affected.** B-02, D-03, E-01, E-02, E-03, F-01.

**What would close it.** The measured sensor-amplitude ratio for each gate setting and the Fig. 5 extraction repeated with it; a temperature-step series (for example 10, 20 nA) at the J ≈ k_B T setting of Fig. 4(f); T_e,L and T_e,R for each heating current.

## Topic 2: Thermometry and the temperature that enters the comparison

**What the paper does.** T_e = α θ/k_B from the thermal broadening of the sensor step, checked against Coulomb-blockade thermometry on a single dot (Fig. S2: 187.7 ± 0.4 mK and 188 ± 5 mK); T_e(I_heat) in Fig. 1(c); the average k_B T̄_e ≈ 40 µeV is used throughout (pp. 7–10).

**What standard practice requires.** An independent thermometer in the configuration and temperature range used [C-003, C-002]; a temperature for each theory curve.

**Assessment.** Gap. The cross-check is at base temperature with a single-dot lever arm (39.7 meV/V) different from the DQD lever arms (54–76 meV/V, Table S1); the broadening-to-temperature conversion at 0.3–1 K is checked only by the quadratic law below 10 nA. The stated T̄_e is not reproduced by the paper's own temperatures (A-06: 30 against 40 µeV). The Joule-heating law departs from quadratic above 10 nA, which the paper notes and explains.

**Claims affected.** A-05, A-06, D-03, F-01.

**What would close it.** T_e,0 and T_e,1 with uncertainty for each data set, and one independent high-temperature check (Coulomb-blockade width at 0.5 K) in the DQD configuration.

## Topic 3: Lever arms and the δ-axis trajectory

**What the paper does.** The lever-arm matrix α_ij is solved from bias-triangle vertices (Eq. S1), and α_δ, α_ε follow (Eqs. S2, S3, Table S1).

**What standard practice requires.** Lever arms with uncertainties, since the trajectory V_RP(V_LP) that keeps ε fixed is set by them.

**Assessment.** Sound in algebra, with a gap in uncertainty. All twelve derived values α_δ, α_ε in Table S1 reproduce from the four measured entries to rounding. No uncertainty is given, and there is no entry for Fig. 3 or Fig. 4(g–i) (the latter explained). A 5 % error in the slope of the trajectory shifts ε across a trace by (α_RR − α_LR) × ΔV_RP × 0.05 ≈ 34 meV/V × 15 mV × 0.05 ≈ 25 µeV for the Fig. 4(c) range (estimate), which is comparable to k_B T_e.

**Claims affected.** A-05, E-02, F-01.

**What would close it.** Uncertainties on Table S1 and a check that ε stays constant along the trace (for example from the charge-transition lines).

## Topic 4: Tunnel-coupling extraction

**What the paper does.** t_c from a fit of n_L(ε) to Eq. (S5) with T_e from the broadening (Supplementary Note 3); values from 6.5 ± 8.2 µeV to 390 µeV.

**What standard practice requires.** A stated uncertainty and the recognition that t_c ≲ k_B T_e cannot be resolved by this fit.

**Assessment.** Sound at large t_c (210.2 ± 9.3 µeV; 86.4 µeV with a thermal-only curve shown in Fig. S3(g)), gap at small t_c. The weak-tunnelling value (6.5 ± 8.2 µeV) is consistent with zero, and the Fig. 5 values 6.9, 14.4 and 33.7 µeV have no uncertainty, though the theory peaks in Fig. 5(c) depend on t_c through 2√2 t_c against k_B T̄_e.

**Claims affected.** D-01, E-01, E-03, F-01.

**What would close it.** Uncertainties on the three Fig. 5 values and a theory band for the two-electron peak that carries them.

## Topic 5: Data processing and uncertainty

**What the paper does.** Cold and hot traces are averaged separately; each is fitted by Eq. (S10); the neighbouring step and the background are subtracted; N_i is normalised by the step height; ΔN is integrated with Eq. (S11); the entropy of the two steps is summed; in Fig. 5 the "local minimum" in the N_tot = 1 or 2 region is taken at each ε.

**What standard practice requires.** The number of averaged sweeps, error bars on the entropy, and robustness to fit windows and background form [C-003].

**Assessment.** Gap. The steps are written out (S5, S6) and raw and processed data are shown for the key trace (Fig. 3(b), S5(a)). No uncertainty is given on any ΔS; the scatter of Fig. 5 (±0.2 in ln Ω, with some points below ln 1 in Fig. 5(c)) is the only noise estimate; the number of sweeps, the sweep rate and the choice of the minimum are not stated; the one robustness test is the 10/20 nA comparison (Fig. S6). The systematic scale seen in Fig. S6 (a four-state plateau at ln 4.45) is about 0.1 k_B.

**Claims affected.** E-01, E-02, E-03, E-04, F-01.

**What would close it.** Error bars from repeated sweeps, and the Fig. 5 minima recomputed with different fit windows.

## Topic 6: Comparison with the Hubbard model

**What the paper does.** Gibbs entropy of a two-site Hubbard model with one level per dot, N_tot ≤ 2 (Methods p. 12); a single-level model for the merged dot.

**What standard practice requires.** Stated parameters with their sources; uncertainty propagation; a measure of fit.

**Assessment.** Gap. The model is simple and appropriate and reproduces the counts. Parameters are given only for the simulation of Fig. 2 (E_C = 3 meV, E_Cm = 0.3 meV, t_c = 6.5 µeV), not for the curves compared with data (Q-2); E_C, E_Cm are not stated to have been measured; the J = 58 µeV of Fig. 4(f) needs E_C − E_Cm = 3.05 meV.

**Claims affected.** D-03, E-03, F-01, F-02.

**What would close it.** A table of all parameters of every theory curve, with the measurement that fixed each.

## Topic 7: Equilibrium and state-content assumptions

**What the paper does.** Assumes the DQD is in thermal equilibrium with the reservoirs and that each dot has one orbital level and a spin-1/2 (pp. 7, 9, 12); supports this by Γ ≪ k_B T_e (Supplementary Note 2) and, for one setting, bias spectroscopy (Supplementary Note 1).

**What standard practice requires.** Evidence for equilibrium (absence of non-equilibrium features such as the Pauli-blockade triangles of ref. 23 [C-001]) and for the absence of low-lying orbital states.

**Assessment.** Sound in part. The data show no triangle-like features and the plateaus sit at equilibrium counts in all data sets, and both leads are heated, as in the configuration in which ref. 23 reports the triangles to vanish. The bias range searched for excited states is not stated, and the (0,2) singlet–triplet splitting is taken from other devices (A-08). No sweep-rate test is shown.

**Claims affected.** A-07, A-08, E-03.

**What would close it.** The bias range for each setting and a sweep-rate dependence at one setting.

## Topic 8: Availability and reproducibility

**What the paper does.** Gives device and measurement details in Methods and the Supplementary Notes. No data, code, acknowledgement or contribution statements. One device.

**What standard practice requires.** Data for the main figures with an identifier or a stated reason for withholding; the analysis scripts or a description that allows re-implementation (checklist card C-AVAILABILITY).

**Assessment.** Gap for data and code; sound for description of the extraction.

**Claims affected.** none directly.

**What would close it.** A data and code statement and the number of devices and cooldowns.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data for the main figures available | departs | Topic 8 |
| P-2 | Analysis described well enough to redo | complies | Topic 5; Supplementary Note 6 |
| P-3 | Uncertainty on headline quantities | departs | F-01; Topic 5 |
| P-4 | Uncertainty carried into derived quantities | departs | A-06; Topics 2, 3 |
| P-5 | Calibration described | complies | A-02; Topics 2, 3 |
| P-6 | Control or benchmark comparison | complies | C-01; D-04; B-05 |
| P-7 | Theory fixed before comparison | not enough detail to tell | F-01; Topic 6 |
| P-8 | Alternatives tested by measurement | departs | B-02; A-08; Topic 7 |
| P-9 | Every processing step described | departs | Topic 5 |
| P-10 | Raw and processed data together | complies | Topic 5; Fig. S5, S6 |
| P-11 | Robustness to processing choices | departs | E-04; Topic 5 |
| P-12 | Conclusions match the results | departs | F-01; G-02; B-02 |
| P-13 | Independent lines of evidence | departs | B-02; A-08; Topic 7 |
| P-14 | Values beyond theoretical limits | departs | Topic 5; F-01 (points below ln 1, a four-state plateau at ln 4.45) |
| P-15 | Same values everywhere | departs | A-06; D-03; Q-1 |
| P-16 | Numbers can be recomputed | departs | A-05; A-06; Topic 3 |
| P-17 | Figures show what the text says | departs | D-03; E-01 |
| P-18 | Separate measurements, separate data | complies | Fig. 4(c) against Fig. 5(a) red (different traces and lever arms); Fig. S5 and S6 are stated to be the data of Fig. 3 and Fig. 5(a) |
| P-19 | Number of independent measurements | departs | Topic 8; Q-14 |
| P-20 | Effect sizes with uncertainties | departs | E-02; E-03; F-01 |
| P-21 | Analysis choices disclosed | departs | Topic 5 |
| P-22 | Scatter matches the measurement | not enough detail to tell | E-01; Topic 5 |
| P-23 | Temperature step small enough | departs | Topic 1; D-03 |
| P-24 | Unequal sensor sensitivity treated | departs | B-02 |
| P-25 | Heating without potential shift; reservoir balance | departs | A-03 (imbalance at 20 nA); A-04 (potential shift complies) |
| P-26 | Equilibrium with the reservoirs | not enough detail to tell | A-07; Topic 7 |
| P-27 | Theory parameters stated and measured | departs | F-01; D-03; Topic 6 |
| P-28 | t_c with uncertainty | departs | Topic 4 |
| P-29 | Thermometry validated in the same configuration | departs | A-02; Topic 2 |

## Effect on verdicts

No verdict changed.
