# Phase 5: Methods

## Topic 1: Sheet resistance on a conducting substrate

**What the paper does.** Non-contact eddy-current sheet resistance of the whole wafer, minus a bare-Si value of "~150 Ω/□" (p. 8). Fig. 1B shows about 1.9 nm SiO2 between TaP and Si.

**What standard practice requires.** Electrical isolation of the film, for example thick thermal oxide [C-001], or a before-and-after measurement of each wafer with its uncertainty.

**Assessment.** Gap. From Fig. 1E, G_TaP = t/ρ is 0.9–1.8 mS against G_Si = 6.7 mS. Calculation, with ρ' = t/(G_TaP + ΔG):

| Error ΔG in the film conductance (from G_Si) | as % of G_Si | ρ' at 2.3 nm (µΩ·cm) | ρ' at 18 nm |
|---|---|---|---|
| +0 | 0 | 227 | 1000 |
| −0.067 mS | 1 | 243 | 1040 |
| −0.2 mS | 3 | 283 | 1125 |
| −0.4 mS | 6 | 375 | 1290 |
| −0.8 mS | 12 | 1080 | 1800 |

The statistical bars of Fig. 1E do not include this term. Two internal checks limit a term common to all wafers, if they share one baseline: the 3.5 nm 250 °C film (0.12 mS, Fig. 2C) bounds it, and the stack increments of Fig. 3F (0.64–0.71 mS per layer) cancel it. The larger rows of the table would apply only if the baseline differed between series; wafer-to-wafer scatter is not reported.

**Claims affected.** C-01, C-03, C-04, C-06, C-07, D-02, D-03.

**What would close it.** The thickness series on thick thermal SiO2 or quartz, checked by four-point probe or van der Pauw.

## Topic 2: Thickness and the dead-layer correction

**What the paper does.** Ellipsometry (model not given), then subtracts about 1.5 nm.

**What standard practice requires.** A measured thickness (XRR or TEM) and a measured or fitted dead layer with uncertainty (unverified judgement).

**Assessment.** Gap. ρ scales linearly with t; at 2.3 nm the correction changes ρ from about 375 to 227 µΩ·cm. The thickness labels in Figs. 1E, 3B and 3D do not visibly use one definition.

**Claims affected.** C-02, C-03.

**What would close it.** XRR or TEM thickness for each sample and a stated definition for every axis.

## Topic 3: Two-channel analysis and stacks

**What the paper does.** Straight-line decomposition of G(t) (Fig. 3D, E); parallel model for stacks.

**What standard practice requires.** Fit uncertainties and a test that could fail: temperature, field, cap or substrate dependence (ref 11 uses temperature dependence [C-003]).

**Assessment.** Gap. The surface location of the constant term is assumed; Fig. 3F and 3C values fall below it; the stacks show conductance adding per layer but not where in a layer it flows.

**Claims affected.** D-02, D-03, D-05.

**What would close it.** Temperature-dependent transport and stacks at fixed total thickness with varying interface number, with repeats.

## Topic 4: ALD process and composition

**What the paper does.** One exposure-saturation series, GPC and P/Ta against temperature, XPS depth profile. Precursors, plasma gas, pulse and purge times are not given.

**What standard practice requires.** Saturation of both half-reactions and purges, linearity with cycles, full recipe (unverified judgement, [C-013] not read).

**Assessment.** Sound: the temperature series shows a clear change of regime, and depth profiling through the film was done. Gap: the process cannot be repeated from the text, and oxygen is not reported.

**Claims affected.** A-01, A-03, A-04.

**What would close it.** Recipe, saturation curves, composition with impurities.

## Topic 5: Structure and conformality

**What the paper does.** TEM, HAADF, GIXRD, one trench EDS map.

**What standard practice requires.** Step coverage numbers; line profiles for interdiffusion (unverified judgement).

**Assessment.** Sound for amorphous as-deposited structure and local crystallization at 600 °C, seen by independent imaging and diffraction. Gap for the (110) peak, the inset label, step coverage and wafer uniformity. No direct probe of topology [C-008].

**Claims affected.** A-05, A-06, B-02, B-03, B-05, D-01.

**What would close it.** Wafer maps, step-coverage images, line profiles, ARPES.

## Topic 6: Statistics and availability

**What the paper does.** Error bars on Figs. 1E and 3C, undefined; none on Figs. 2C, 3D, 3F. No sample counts and no data statement.

**What standard practice requires.** Stated meaning of bars and number of independent films.

**Assessment.** Gap.

**Claims affected.** C-03, D-04.

**What would close it.** Replicates and deposited data, including raw R_Total and R_Si.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties with meaning | departs | Topic 6 |
| P-3 | uncertainty carried through | departs | Topics 1, 2 |
| P-4 | calibration described | departs | Topic 2 |
| P-5 | control without effect | not enough detail to tell | C-04, C-06 |
| P-6 | alternatives tested | departs | D-02 |
| P-7 | processing described | departs | D-03 |
| P-8 | evidence for tier-3 claims | departs | A-07, D-01 |
| P-9 | conclusions and benchmarks | departs | E-01, B-06 |
| P-10 | same values everywhere | departs | C-03, D-03 |
| P-11 | sample number and scatter | departs | Topic 6 |
| P-12 | film isolated from substrate | departs | Topic 1 |
| P-13 | saturation and linearity shown | departs | Topic 4 |
| P-14 | direct probe of surface states | departs | D-01 |

## Effect on verdicts

Phase 5 changed no verdict. Phase 7 later changed some (see 07_verification.md).
