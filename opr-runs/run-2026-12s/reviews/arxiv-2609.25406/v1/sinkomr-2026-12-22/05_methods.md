# Methods deep-dive

## Topic 1: Non-local spin absorption and conversion

**What the paper does.** Py/Cu lateral spin valves with and without a (Co/Pt)10 wire; charge-spin conversion read with field along y or x (Figs. 3, 4).

**What standard practice requires.** Stated excitation and detection mode, offset handling and reciprocity on the measured resistances [C-006].

**Assessment.** Sound: sharp switching steps in both configurations, matched direct and inverse step sizes, a reference device. Gap: measurement mode and current are not stated; baselines are not reciprocal (about 80 µΩ in Fig. 3, 35–40 µΩ in Fig. 4b).

**Claims affected.** B-01.

**What would close it.** Excitation details and overlays of reciprocal traces.

## Topic 2: One-dimensional model and derived parameters

**What the paper does.** Eqs. (S1)–(S3), transparent interfaces, FEM shunting factor.

**What standard practice requires.** All inputs listed and propagated; the absorber length checked against the layer structure [C-003].

**Assessment.** Gap: x_PMA, λ_Cu, λ_Py, α_Py, ρ_Py are not printed; λ is shorter than the Pt above the first Co; D2 row inconsistent; Note 2 prints tanh(tλ) for tanh(t/λ). Sound: with assumed literature-type parameters, Eq. (S1) reproduces λ for D1 and D5, and, with the Py polarization fixed by the measured reference signal, similar shunting factors (x ≈ 0.075 and 0.085) give D1's θ_MSH and D5's θ_SH. The paper's own x is not printed.

**Claims affected.** B-03, E-01, D-04.

**What would close it.** An input table with uncertainties and an interface model.

## Topic 3: Controls

**What the paper does.** Preset reversal (Fig. 3), x-field SHE (Fig. 4), reference LSV.

**What standard practice requires.** A control that varies the variable tested and a null where the effect should vanish.

**Assessment.** Gap: the x-field sweeps erase the preset, so the red/blue comparison does not test reversal (the ±x step shows only a sign-preserving component); no electrode without magnetic order or without Pt for the y-polarized signal; interface and precession alternatives untested.

**Claims affected.** C-01, D-02, F-02.

**What would close it.** Spacer, cap and thickness series; a test of SHE at two stable opposite magnetization states.

## Topic 4: Film and device characterization

**What the paper does.** XRR, SQUID (300 K), AHE (10 K), SEM.

**What standard practice requires.** Text matching figures; one set of dimensions.

**Assessment.** PMA is well shown. Gaps: coercive-field statement; 600/250 nm and 20 nm Py against 582/207 and 30 nm; top-surface preparation before Cu not stated (matters for where spins enter).

**Claims affected.** A-01, A-02, E-05.

**What would close it.** Corrected values and the milling recipe or a cross-section.

## Topic 5: Sample size, uncertainty and availability

**What the paper does.** Four devices for θ_MSH, one for θ_SH; standard error of the mean; no data statement.

**What standard practice requires.** Same-device comparisons, scatter explained, data available.

**Assessment.** Gap: device-to-device factor of two in θ with 3 % individual errors; SHE on a different device; no data or code statement.

**Claims affected.** D-01, E-01, E-03.

**What would close it.** Per-device table with both effects and a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 5 |
| P-2 | Uncertainty propagation | departs | Topic 2; E-01 |
| P-3 | Effect-absent control | departs | Topic 3; D-02 |
| P-4 | Alternatives measured | departs | C-01 |
| P-5 | Offsets and processing described | departs | Topic 1 |
| P-6 | Conclusions match results | departs | F-01, F-02 |
| P-7 | Same samples everywhere | departs | D-01, E-05 |
| P-8 | Numbers recomputable | departs | E-01, D-04 |
| P-9 | Figures match text | departs | A-01, A-02, E-04 |
| P-10 | Device number and scatter | departs | Topic 5 |
| P-11 | Reciprocity of resistances | departs | B-01 |
| P-12 | Physical spin diffusion length | departs | B-03 |
| P-13 | Magnetic state per configuration | departs | D-02 |

## Effect on verdicts

No verdict changed.
