# 05 Methods

## Topic 1: SPS extraction of film k and C

**What the paper does.** Fits normalized waveforms at several frequencies and two spot sizes, with h, C_sub, r0 and G fixed (Sec. II.A, Figs. 2, 3).

**What standard practice requires.** Sensitivity analysis for fitted and influential fixed parameters [C-005].

**Assessment.** Sound in outline: sensitivities and fits are shown for the easiest and hardest films, and fused silica keeps G weak. Gaps: no G curve; no reference sample in the main text; three films' raw fits not shown.

**Claims affected.** B-01, A-02, A-03.

**What would close it.** A measurement of a reference film or bulk metal; the G and h sensitivities.

## Topic 2: Thickness and the uncertainty budget

**What the paper does.** SEM thickness with 4.5-10% uncertainty; 95% intervals from covariance (Table 2, S3).

**What standard practice requires.** Input uncertainties carried into every derived value (GUM-type propagation; unverified here as a source, so stated as reviewer judgement).

**Assessment.** Gap. C_m intervals are narrower than the thickness uncertainty, and C_m scatters much less about bulk than independent thickness errors would give. For L_app = k ρ/T with ρ = R_s h, an in-plane measurement constrains k h, so h cancels; combining h errors in k and ρ as independent would overstate the L_app error. The paper does not say how this was treated. No uncertainty is given for ρ.

**Claims affected.** A-05, A-06.

**What would close it.** A budget table and the raw thickness values.

## Topic 3: Electrical resistivity

**What the paper does.** Four-contact van der Pauw, 150-300 K (Sec. II.C).

**What standard practice requires.** Reciprocal configurations, contact check, thermometry, repeat sweeps (reviewer judgement; no source opened).

**Assessment.** Gap. No checks or uncertainty reported; points appear below the stated range; the Ta film's dρ/dT is large and positive where near-zero or negative values are reported for beta-Ta [C-003, C-004]; all Al films depart from Matthiessen behaviour.

**Claims affected.** A-07, C-01 to C-07, D-11, D-12.

**What would close it.** Tabulated R(T) in both van der Pauw configurations, heating and cooling.

## Topic 4: The WF estimate and the definition of deviation

**What the paper does.** k_WF = L0 T/(ρ_bulk + ρ0).

**What standard practice requires.** A stated ρ0 and a stated formula for the deviation.

**Assessment.** Gap. Neither is given. The dashed ρ_model passes through each film's 300 K resistivity, so ρ0 appears taken from the film's own data. At 300 K the estimate then equals L0 T/ρ_meas and the "modeled resistivity" plays no role.

**Claims affected.** D-01, D-02, D-05, D-15, E-01.

**What would close it.** ρ0 values and a deviation table.

## Topic 5: Comparison baseline for the Lorenz number

**What the paper does.** Compares L_app only with L0.

**What standard practice requires.** Comparison with the bulk metal and the expected inelastic suppression [C-001, C-002].

**Assessment.** Gap, and the most consequential one. The paper plots bulk k and ρ but not bulk L. From those curves bulk L at 300 K is 2.16 (Al), 3.43 (Ti), 2.60 (Ta) in 1e-8 WΩ/K².

**Claims affected.** D-04, D-07, D-08, D-10, D-13.

**What would close it.** Add bulk L(T) to panels (d).

## Topic 6: Samples and characterization

**What the paper does.** One film per metal and route; no XRD, grain size or composition (Sec. II.B).

**What standard practice requires.** Structural data when a mechanism is attributed (reviewer judgement).

**Assessment.** Gap, stated by the paper for phase. Mechanisms and "disorder level" are inferred from transport alone.

**Claims affected.** A-08, B-06, D-13, D-14.

**What would close it.** XRD, TEM or AFM grain size, composition; replicates.

## Topic 7: Availability

**What the paper does.** Data on request; supplement referred to.

**What standard practice requires.** Deposited data for main results.

**Assessment.** Gap. No tables; supplement not obtainable in this run.

**Claims affected.** A-01, E-03.

**What would close it.** A repository with k, C, ρ against T.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement available | departs | Topic 7; A-01 |
| P-2 | Analysis repeatable | departs | Topic 4; D-05 |
| P-3 | Uncertainties and origin | departs | Topic 2, 3 |
| P-4 | Input errors propagated | not enough detail to tell | Topic 2; A-05 |
| P-5 | Calibrations described | not enough detail to tell | Topic 2, 3 |
| P-6 | Reference or bulk control | departs | Topic 1 |
| P-7 | Alternatives measured | departs | Topic 6; A-08 |
| P-8 | Processing stated | complies | Sec. II.A; B-01 |
| P-9 | Robust to choices | not enough detail to tell | A-03, A-04, D-05 |
| P-10 | Evidence proportionate | departs | D-10, D-13 |
| P-11 | Two independent methods for k | departs | B-01 |
| P-12 | Conclusions match results | departs | D-15, D-14 |
| P-13 | Values against established limits | departs | C-07 |
| P-14 | Same samples and values everywhere | departs | A-07, D-15 |
| P-15 | Percentages recompute | departs | B-04, D-15 |
| P-16 | Figures match text | departs | C-02, C-04 |
| P-17 | Separate panels separate data | complies | Figs. 2-6 show distinct data |
| P-18 | Independent films per condition | departs | B-02, D-14 |
| P-19 | Effects against uncertainties | departs | D-06 |
| P-20 | Scatter fits error bars | departs | A-06 |
| P-21 | Sensitivities for influential fixed inputs | departs | A-02 |
| P-22 | h and C separately fixed | not enough detail to tell | A-06 |
| P-23 | Sheet resistance validated | not enough detail to tell | Topic 3 |
| P-24 | Lorenz number against bulk and theory | departs | Topic 5 |
| P-25 | Expected dρ/dT addressed | departs | C-07 |

## Effect on verdicts

No verdict changed in Phase 5. (Phase 7 later changed some; see 07_verification.md.)
