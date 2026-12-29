# Phase 5: Methods deep-dive

## Topic 1: Persistence measurement

**What the paper does.** Fits C_vv ~ exp(−Δt/τr) cos(ωΔt) to quiescent trajectories of 120 s (Sec. III.A, Fig. S1b) and forms Pr = v0 τr/a.

**What standard practice requires.** Records long compared with τr, or a stated lower bound; long-track analysis of droplet persistence is the model [C-004].

**Assessment.** Sound at 6 wt% (τr 2–9 s). Gap at 1.5 wt%: τr 116–2222 s from 120 s records; no uncertainty or fit window.

**Claims affected.** A-06, C-07, C-08, E-02.

**What would close it.** Longer records; bounds; Pr with uncertainty.

## Topic 2: Flow strength at the droplet

**What the paper does.** λ = vf/v0 with vf = Q/A (Sec. III.D).

**What standard practice requires.** Use the velocity and gradient at the droplet's position: outcomes of a swimmer in duct flow depend on position [C-001], and these droplets sediment and respond to wall shear [C-003].

**Assessment.** Gap. Droplet height is not reported. For a droplet resting on the floor at mid-width of a 500 µm square duct (calculation, series solution), u/vf at its centre is 0.45, 0.57, 0.68, 0.79, 0.90, 0.99 for a = 50, 65, 80, 95, 110, 125 µm. The centreline value is 2.10 vf. The syringe-pump start-up time with long tubing is also not reported.

**Claims affected.** C-01, C-06, C-08, E-01.

**What would close it.** Measured droplet height and tracer velocity profile (the paper has PIV tracers), then local speed and gradient.

## Topic 3: Orientation distributions and efficiency

**What the paper does.** P(φ) of lab-frame velocity direction, pooled over droplets and time; A_up, ⟨cos φ⟩ and η (Sec. III.B, III.E).

**What standard practice requires.** A stated average, sample sizes, and orientation kept distinct from velocity direction [C-002].

**Assessment.** The distributions themselves are informative and reproduce Fig. 8(b) for 6 wt% when digitized. Gap: the high-Pr ⟨cos φ⟩ uses a different average from the rest (C-10); no N, smoothing method or error-bar definition.

**Claims affected.** B-11, C-10, C-11.

**What would close it.** One definition, per-droplet values, counts.

## Topic 4: Controls and confounds

**What the paper does.** Quiescent runs; two surfactant levels and two additives.

**What standard practice requires.** A case in which upstream motion should be absent, and one variable changed at a time [C-003 gives a density-matched example].

**Assessment.** Gap: no passive-droplet or no-wall control here; Pr co-varies with size, speed, viscosity, β.

**Claims affected.** C-01, C-03, E-01, E-03.

**What would close it.** Size- and speed-matched comparisons at different Pr.

## Topic 5: Flow-field and squirmer fitting

**What the paper does.** PIV in the well (β −0.17, −0.77) and in the capillary (β 0.11) (Sec. III.F).

**What standard practice requires.** Imposed flow removed before fitting; several droplets; uncertainty (unverified judgement).

**Assessment.** The quiescent fits have the expected sign. Gap for the in-flow fit; caption of Fig. 10(a,b) swapped.

**Claims affected.** D-07, D-08, D-09.

**What would close it.** Flow-subtracted fits on several droplets.

## Topic 6: Consistency and availability

**What the paper does.** Table I, Fig. S1, data on request.

**What standard practice requires.** Matching values and deposited data.

**Assessment.** Table I arithmetic is correct to rounding; it disagrees with Fig. S1(a) (A-03). Data on request only; no code. Droplet counts are missing for flow results.

**Claims affected.** A-03, B-07, B-08, C-07.

**What would close it.** Deposit trajectories and per-droplet tables.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on quantities | departs | Topics 1, 5 |
| P-3 | Control where effect absent | departs | C-03; Topic 4 |
| P-4 | Processing steps described | departs | C-07; Topic 3 |
| P-5 | Conclusions matched to evidence | departs | B-05, C-01, C-08 |
| P-6 | Values consistent, recomputable | departs | A-03, C-07, C-10 |
| P-7 | Counts and selection rule | departs | B-07, B-08; Topic 6 |
| P-8 | Record long against persistence | departs | A-06; Topic 1 |
| P-9 | Local flow at droplet | departs | C-01, C-06; Topic 2 |
| P-10 | Orientation versus velocity direction | departs | B-11; Topic 3 |
| P-11 | Initial orientation tallied | departs | B-05, B-06 |
| P-12 | Squirmer fit separates imposed flow | not enough detail to tell | D-09; Topic 5 |

## Effect on verdicts

No verdict changed.
