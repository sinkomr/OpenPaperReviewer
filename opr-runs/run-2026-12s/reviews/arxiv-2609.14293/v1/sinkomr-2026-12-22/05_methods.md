# Methods deep-dive

## Topic 1: Emittance from FTIR

**What the paper does.** Specular reflectance at 10 degrees, 4-24 um, eps = 1 - R, Planck weighting over the window; 5% hemispherical reduction in the metallic phase.

**What standard practice requires.** Stated reference and uncertainty; coverage of the thermal spectrum; computed or measured hemispherical value (unverified judgement).

**Assessment.** Sound for the size of the switch; gaps in absolute accuracy. The window omits about 15% of blackbody power at 55 C and 27% at -25 C (calculation).

**Claims affected.** B-01, B-02, B-05, B-06, F-01, F-02.

**What would close it.** An uncertainty on eps, longer-wavelength data or a bound, the integrated hemispherical ratio.

## Topic 2: Heat-flux calibration

**What the paper does.** Solves S(T) and Qpara(T) from black Actar and tungsten mirror by equating to Eq. 3.

**What standard practice requires.** Parasitic paths calibrated with references (C-002 uses low-emittance gold mirrors, with a black sample only to show the range), in a geometry where every exchange is modelled (unverified judgement).

**Assessment.** Gap. Exchange of the sample face with anything but the coldfinger is absent from Eqs. 1-3; over 0-100 C S(T) varies by about 1.7 against about 1.26 at smaller spacing (C-001). Calibration view factor, sensor model and spacing uncertainty are not stated. Eq. 2 is dimensionally incomplete (V/S is W/m2; Qpara is W).

**Claims affected.** D-01, D-02, E-01 to E-04.

**What would close it.** Cold shroud or a stray-exchange term; calibration at two spacings.

## Topic 3: Validation and model comparison

**What the paper does.** Three static Si samples and the two VECs against Eq. 3.

**What standard practice requires.** Residuals against a stated uncertainty.

**Assessment.** Static samples agree above about 35 C (sound) and depart by 10-20% below; VEC insulating-phase data depart by 20-37% in the opposite direction. The dashed curves sit about 9% below Eq. 3 as printed.

**Claims affected.** D-02, E-02, E-04, E-06.

**What would close it.** Residual plots, inputs for the curves, and a budget including view factor (F changes by 0.076 between 7 and 9 mm).

## Topic 4: Samples and replication

**What the paper does.** One specimen of each coating; one extra anneal for the doped film.

**What standard practice requires.** Stated numbers of specimens and mounts; composition measured.

**Assessment.** Gap, minor for the qualitative shift.

**Claims affected.** B-03, E-05.

**What would close it.** W content measurement and a repeat mount.

## Topic 5: Availability

**What the paper does.** Data on request; no code.

**What standard practice requires.** Deposited steady-state data and fits.

**Assessment.** Gap.

**Claims affected.** none directly.

**What would close it.** A table of Qin, Vhfs, Ts, F for every run.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 5 |
| P-2 | uncertainties and propagation | departs | Topic 1, 3; E-01 |
| P-3 | calibration repeatable | not enough detail to tell | Topic 2 |
| P-4 | validation agrees | departs | D-02, E-02 |
| P-5 | processing stated | not enough detail to tell | Topic 1, E-06 |
| P-6 | evidence proportionate | departs | D-02, E-02 |
| P-7 | internal consistency | departs | B-04, E-02, E-06 |
| P-8 | specimens and repeats | departs | Topic 4 |
| P-9 | calibration geometry | not enough detail to tell | D-01 |
| P-10 | stray exchange | departs | D-01 |
| P-11 | sensitivity against earlier work | departs | D-01 |
| P-12 | spectral window | departs | Topic 1 |
| P-13 | hemispherical correction | departs | B-05 |

## Effect on verdicts

No verdict changed.
