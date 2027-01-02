# Phase 5: Methods deep-dive

## Topic 1: inversion of interference patterns

**What the paper does.** One Dynes-Fulton profile (Fig. 2c, JJ-10A) and two-channel fits for d ≥ 11 (Fig. S9, not supplied). Ic at 50 % RN.

**What standard practice requires.** Stated effective length and algorithm; awareness that sinusoidal CPR and near-symmetry are assumed and that widths are poorly constrained [C-001].

**Assessment.** Gap. Leff and algorithm are unstated, minima are far from zero, and no forward check is shown. The visual contrast between d = 10 (slowly decaying lobes) and d = 40 (Fraunhofer) is sound and does not depend on the inversion.

**Claims affected.** B-01, B-02, B-04, E-02.

**What would close it.** Forward-fitted models with uncertainties for every d = 10 device.

## Topic 2: field periods and geometry

**What the paper does.** Devices of equal W = 2 µm and L = 50 nm show periods of about 2.0 mT (10A), 1.1 mT (10B) and 1.4 mT (10C). JJ-10A shows about 2.0 mT at By = 0 (Fig. 2b) and 2.5 mT at By = 0.5-1 T (ED Fig. 5a-c). JJ-10E (W = 4 µm) shows about 0.65 mT.

**What standard practice requires.** Effective area stated per device and differences explained [C-001].

**Assessment.** Gap. The factor of about 1.8 between nominally equal devices and the 25 % change within one device are not discussed. Flux focusing by the Nb or different cooldowns could account for them.

**Claims affected.** B-01, B-02.

**What would close it.** A table of period, Leff and geometry per device and field configuration.

## Topic 3: Ic(T) fits

**What the paper does.** Fits Eq. 1 and quotes τ with small uncertainties.

**What standard practice requires.** Stated Δ and Tc, parameter covariance, and a check for thermal rounding [C-002], [C-003].

**Assessment.** Gap: see D-01. The data themselves are clean and saturate below 0.2 K.

**Claims affected.** D-01, D-02.

**What would close it.** Independent induced gap, or a CPR measurement.

## Topic 4: diode measurement

**What the paper does.** Ic+ and |Ic−| from dV/dI maps in four d = 10 devices.

**What standard practice requires.** Sweep direction from zero bias for both polarities, step size, repeatability; a statement of what the effect can discriminate [C-004].

**Assessment.** Largely sound: the effect recurs in four devices and is odd in Bz. Sweep direction and remanent-field handling are unstated.

**Claims affected.** D-03, D-04, D-05.

**What would close it.** Stated sweep protocol.

## Topic 5: samples, controls and replication

**What the paper does.** Five devices at d = 10 (three geometries), one each at d = 11, 13, 15, 40; same fabrication.

**What standard practice requires.** Replication and a control that separates the claimed origin from the ordinary one.

**Assessment.** Sound for the existence of the d = 10 behaviour (five devices) and the thickness crossover trend. No control separates helical from trivial or damaged edges (no gate, no edge-treatment variation), and no L dependence is used to separate edge from bulk. Normal resistance does not scale with L (750 Ω at 50 nm, about 1.1 kΩ at 200 nm), which suggests contacts or interfaces contribute to RN.

**Claims affected.** A-06, B-02, F-01.

**What would close it.** Gated devices, different edge definitions, a length series.

## Topic 6: availability

**What the paper does.** States a Zenodo deposit; no code statement. Supplementary figures not with the preprint.

**What standard practice requires.** Accessible data and analysis detail.

**Assessment.** The deposit is stated; it was not reachable from this run, so its content is unchecked.

**Claims affected.** E-02.

**What would close it.** Supplementary file and analysis scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | not enough detail to tell | Topic 6 |
| P-2 | Uncertainties stated and derived | departs | B-04, D-01, E-02 |
| P-3 | Control without the effect | complies | d = 40 series, Topic 5 |
| P-4 | Alternatives tested by measurement | departs | A-06, F-01 |
| P-5 | Processing steps described | departs | Topics 1, 3 |
| P-6 | Evidence matches tier-3 claims | departs | F-01, F-02 |
| P-7 | Values beyond established limits | not enough detail to tell | B-03, E-02 |
| P-8 | Values consistent throughout | departs | C-01, Topic 2 |
| P-9 | Separate panels, separate data | complies | maps compared by eye; none found repeated |
| P-10 | Number of devices | complies | Topic 5 |
| P-11 | SQI inversion valid | departs | B-01 |
| P-12 | Minima and period match two edges | departs | B-02, Topic 2 |
| P-13 | Ic against mode bound | not enough detail to tell | B-03 |
| P-14 | Ic(T) fit unique | departs | D-01 |
| P-15 | What the diode effect discriminates | departs | D-04, D-06 |
| P-16 | Topology at actual strain | departs | A-01, A-05 |

## Effect on verdicts

No verdict changed.
