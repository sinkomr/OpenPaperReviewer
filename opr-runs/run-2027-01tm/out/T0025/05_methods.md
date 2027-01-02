# Methods deep-dive

## Topic 1: Device and gating

**What the paper does.** One exfoliated flake with graphite/h-BN top gate and SiO2 back gate (p.3, Fig. 1).
**What standard practice requires.** Carrier densities from Hall data or capacitances when the argument depends on surface Fermi levels.
**Assessment.** Sound for gate tuning of the total resistance; gap: no Hall density, channel dimensions or capacitances in the main text, so ε_t and ε_b are unknown.
**Claims affected.** A-04, C-02, D-04, D-05.
**What would close it.** Hall map R_xy(Vtg, Vbg) and two-carrier analysis.

## Topic 2: Second-harmonic detection

**What the paper does.** SR830 lock-ins at 31 Hz; frequency test 19–91 Hz; field antisymmetrization; linearity in I and B (Fig. 2). Linearity and the frequency test are good practice.
**What standard practice requires.** Stated phase and amplitude convention; a test for thermal voltages, for which the HgTe study used the Hall configuration [C-002].
**Assessment.** Gap: no phase or convention; Fig. 2c label and value do not match Fig. 2a; thermoelectric (Nernst) voltage has the observed symmetries and is not tested.
**Claims affected.** B-02, C-04, D-01.
**What would close it.** Report phase and convention; transverse and heater-gradient controls; show raw V2ω(±B).

## Topic 3: Quantitative γ and consistency between figures

**What the paper does.** γ = R2ω/(R0 I B) (p.4), Figs. 3c, 5c, Table I.
**What standard practice requires.** Values consistent across figures; geometry-normalised comparison across devices (η = γ × width [C-002]).
**Assessment.** Gap: Fig. 2b and Fig. 3b differ by 2.1× at the same stated conditions; neither reproduces γ = 500 with the printed formula; no widths or uncertainties; the Bi2Se3 benchmark is off by about 1000 [C-001].
**Claims affected.** C-04, F-01, F-02.
**What would close it.** One table of R0, I (convention), V2ω and width for each value.

## Topic 4: Angle rotations

**What the paper does.** xy, yz, xz scans at 1 T, zero gate (Fig. 4). Three planes with sinusoidal fits is a sound symmetry test.
**What standard practice requires.** Known current direction relative to crystal axes when using the xz plane to test warping [C-001].
**Assessment.** Gap: orientation unknown; current unstated; not measured at the gate point discussed.
**Claims affected.** D-07, D-08.
**What would close it.** Orientation (diffraction or Raman) or a second current direction, at (−2 V, 2 V).

## Topic 5: Two-surface modelling

**What the paper does.** Qualitative expression on p.5; details said to be in Figs. S4, S5.
**What standard practice requires.** A derivation from stated inputs, a fit to data, and the validity range of the input theory [C-003].
**Assessment.** Gap in the main text; supplement not seen.
**Claims affected.** D-04, D-05, D-06.
**What would close it.** Fit both competing two-surface models to Fig. 3b with independently measured ε_t, ε_b.

## Topic 6: Sampling, uncertainty, availability

**What the paper does.** One device; no uncertainties; no data statement.
**What standard practice requires.** Number of devices and cooldowns, error estimates, accessible data.
**Assessment.** Gap.
**Claims affected.** C-04, E-02, F-03.
**What would close it.** A second device; uncertainties on γ; deposited data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 6 |
| P-2 | analysis repeatable | departs | Topic 3 |
| P-3 | uncertainties stated | departs | E-02, Topic 6 |
| P-4 | uncertainty propagated | departs | C-04 |
| P-5 | conventions and phase | departs | Topic 2 |
| P-6 | null control | not enough detail to tell | B-03, E-01 |
| P-7 | alternatives measured | departs | D-01, D-08 |
| P-8 | processing described | not enough detail to tell | B-02 |
| P-9 | evidence proportionate | departs | D-01, F-03 |
| P-10 | conclusions match results | departs | E-02, F-05 |
| P-11 | values beyond limits | not enough detail to tell | F-01 (no widths) |
| P-12 | same values everywhere | departs | C-04 |
| P-13 | numbers recomputable | departs | C-04, F-01 |
| P-14 | figures match text | departs | B-02, E-02 |
| P-15 | separate data | complies | Figs. 2a and 5a share conditions; no duplicated panel claimed as independent was identified |
| P-16 | device number | departs | Topic 6 |
| P-17 | effect sizes | departs | E-01 |
| P-18 | analysis choices | not enough detail to tell | E-01 |
| P-19 | scatter plausible | complies | Figs. 2b, 4 |
| P-20 | thermoelectric test | departs | Topic 2 |
| P-21 | geometry normalisation | departs | F-01 |
| P-22 | crystal orientation | departs | D-08 |
| P-23 | gate-induced signals | not enough detail to tell | D-01; antisymmetrization limits them for in-plane field |
| P-24 | model validity | departs | D-04, D-05 |

## Effect on verdicts

No verdict changed.
