# Phase 5: Methods

## Topic 1: Bias-to-energy conversion

**What the paper does.** Compares bias separations directly with DFT energy separations (pp. 4-5); gives no lever arm.
**What standard practice requires.** The graphene Fermi level moves with bias in this geometry; [C-001] writes the shift as ΔEF = (E0/2)(√(1+4eV/E0)−1), E0 = ε(ħvF)²/(4e²d).
**Assessment.** Gap. For ε = 3.76, ħvF = 0.658 eV·nm, e² = 1.44 eV·nm, d = 3.5 nm, E0 = 0.081 eV and ΔEF(1.22 V) = 0.28 eV, ΔEF(1.93 V) = 0.35 eV. A bias separation ΔV corresponds to eΔV − ΔΔEF, about 0.9 eΔV (0.71 → 0.63, 0.66 → 0.59, 0.72 → 0.65 eV for d = 3.5 nm; within 0.01 eV of these for 3 to 4 nm). This is an estimate that ignores residual doping and TMD charging.
**Claims affected.** B-03, B-07, D-03.
**What would close it.** State the conversion, with barrier thickness per device and a gate or capacitance calibration.

## Topic 2: Numerical dI/dV and peak identification

**What the paper does.** Numerical derivative of I-V; smoothing and normalization deferred to the unsupplied supplement; peaks marked by dashed lines.
**What standard practice requires.** Stated processing, a criterion for a peak or shoulder, and uncertainties.
**Assessment.** Gap. ΓV1 and KV are marked on a curve with no maximum (B-02, B-04). No uncertainties on any position. The raw I-V curves are shown, which is good.
**Claims affected.** B-02, B-04, C-04.
**What would close it.** Raw and smoothed derivatives overlaid, d²I/dV², fitted positions with errors.

## Topic 3: Controls and alternative channels

**What the paper does.** One control: MoSe2 against MoSe2/MoS2 on one stack (Figure S3, unseen). No TMD-free junction shown for these devices.
**What standard practice requires.** Reference junctions on the same barrier; inelastic channels excluded [C-001].
**Assessment.** Gap. Exciton-assisted tunneling is a documented source of peaks in exactly this geometry, and the WS2/MoS2 ΓV2 peak lies between this junction's excitons.
**Claims affected.** A-03, B-03, B-10, C-02, D-03, F-01.
**What would close it.** Monolayer and TMD-free regions on the same hBN flake for each material.

## Topic 4: DFT comparison

**What the paper does.** PBE+D3+SOC bands, valley DOS at Γ, M, K, Q; graphene omitted.
**What standard practice requires.** Stated stacking; comparison with a calculated tunneling signal, or a stated rule for which DOS features should appear.
**Assessment.** Sound settings are listed (cutoff, k-mesh, convergence); gaps: stacking not stated, no transport weighting, M/2 has no DOS, unexplained DOS peaks. PBE gaps are underestimated, so only separations are usable, which the paper does.
**Claims affected.** B-06, B-07, D-03.
**What would close it.** A transport simulation with barrier and momentum matching.

## Topic 5: Replication and scale

**What the paper does.** One spectrum per system; no device count, junction area or sweep repeatability.
**What standard practice requires.** Repeated sweeps and, for a new method, more than one device.
**Assessment.** Gap. MoSe2/WSe2 conductance is about 10⁻¹⁰ S in Fig. 1b and 10⁻⁷ S in Fig. 4e, without saying whether the device or only the temperature differs.
**Claims affected.** B-02, C-01, D-01, D-03.
**What would close it.** Device table with areas and thicknesses; repeat spectra.

## Topic 6: Electroluminescence

**What the paper does.** Spectra, per-row normalized map, real-space image; raw spectra in Figure S17 (unseen).
**What standard practice requires.** State temperature and acquisition conditions; show unnormalized intensity.
**Assessment.** Sound for the existence of emission. Gaps: temperature not stated; inset and main map disagree by about 0.1 V.
**Claims affected.** E-06, E-07.
**What would close it.** Stated conditions; corrected inset.

## Topic 7: Availability

**What the paper does.** No data or code statement; key tables and figures only in a supplement that is not on arXiv.
**Assessment.** Gap.
**Claims affected.** B-07, B-10, D-03, D-06.
**What would close it.** Post the supplement and raw I-V data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Processing redoable | not enough detail to tell | Topic 2 |
| P-3 | Uncertainties on positions | departs | Topic 2 |
| P-4 | Uncertainty in separations | departs | D-03 |
| P-5 | Instrument calibration | not enough detail to tell | Topic 5 |
| P-6 | Negative control | departs | Topic 3 |
| P-7 | Alternatives measured | departs | Topic 3 |
| P-8 | Processing described | not enough detail to tell | Topic 2 |
| P-9 | Unprocessed data shown | complies | Fig. 1b inset |
| P-10 | Robustness to processing | not enough detail to tell | B-02 |
| P-11 | Evidence proportionate | departs | F-01 |
| P-12 | Independent evidence | departs | B-06 |
| P-13 | Conclusions match results | departs | B-02, B-07 |
| P-14 | Values beyond limits | complies | none found |
| P-15 | Consistency of samples and values | departs | D-04, B-04 |
| P-16 | Numbers recomputable | complies | B-07, D-02 |
| P-17 | Figures show what text says | departs | B-02, C-04, E-07 |
| P-18 | Separate data differ | complies | Figs. 3, 4 |
| P-19 | Device count stated | departs | Topic 5 |
| P-20 | Bias-to-energy conversion | departs | Topic 1 |
| P-21 | Reference junctions | departs | Topic 3 |
| P-22 | Inelastic channels excluded | departs | B-10 |
| P-23 | Band-edge assignment support | departs | B-06 |
| P-24 | DFT stacking stated | departs | Topic 4 |
| P-25 | EL conditions | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
