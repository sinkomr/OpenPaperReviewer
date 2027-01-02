# 05 Methods deep-dive

## Topic 1: Device and density calibration

**What the paper does.** Cut-and-stack device with A-A and A-AB regions; density from SdH, θ = 3.71±0.08° (ED1, ED2).

**What standard practice requires.** Independent density calibration with uncertainty.

**Assessment.** Sound: calibration and propagation are shown and recompute. One device; the angle is measured on A-AB only.

**Claims affected.** A-01, A-02

**What would close it.** A second device and A-A calibration.

## Topic 2: Dual-gate electrostatics and layer assignment

**What the paper does.** Capacitor model, RC spectra, Landau stripes (Fig. 2, ED5).

**What standard practice requires.** Several independent signatures of layer occupation.

**Assessment.** Sound on the phase diagram, which combines transport and optics. Gap values lack uncertainties and the electrostatic De estimate does not follow from its inputs.

**Claims affected.** A-04, B-05, B-06, B-08, E-05

**What would close it.** Correct the De inputs; state threshold fields and errors.

## Topic 3: Magneto-transport and quantization

**What the paper does.** Lock-in, ≤2 nA, ±B symmetrization; Methods states longitudinal-transverse coupling occurs (p.10).

**What standard practice requires.** Rxx → 0 or activated together with a flat Rxy plateau, temperature dependence, and a check of contact dependence [C-002].

**Assessment.** Sound for ν = 1 and largely for ν ≈ 0.53. Gap at ν = 1/2 and 2/3: Rxx is large (≈0.9 h/e² at zero field at 1/2, ≈0.36 h/e² at 1 T at 2/3), no flat plateau appears in the line cuts, and no temperature series is shown. One contact set is shown for the line cuts. Symmetrized Rxx dips negative near ±0.03 T at 0.53.

**Claims affected.** C-02, C-03, C-06, C-07, E-01

**What would close it.** Temperature series and a second contact configuration at 1/2 and 2/3; raw ±B traces.

## Topic 4: Streda analysis

**What the paper does.** Dashed |C| = 1 lines overlaid on maps (Fig. 4, ED9).

**What standard practice requires.** Fitted slopes with uncertainty [C-002, C-004].

**Assessment.** Gap: no fits. Drawn slopes (0.0054-0.0056 T⁻¹) are about 11% below e/(h nM) = 0.0062 T⁻¹ for the stated density.

**Claims affected.** C-08, C-09

**What would close it.** Fitted slopes, errors and the nM used.

## Topic 5: Optical measurements

**What the paper does.** Integrated MCD, RC and PL at 1.6 K.

**What standard practice requires.** Spot-to-spot reproducibility.

**Assessment.** Sound for qualitative contrast; one spot per region. The A-A PL data do not resolve C = 2/3.

**Claims affected.** B-01, B-02, B-03

**What would close it.** Fitted PL slopes.

## Topic 6: Exact diagonalization and band model

**What the paper does.** K-valley continuum model, band-projected ED, Ns = 28, V_B = 0 and 1 meV, trace deficit (Fig. 3h, ED8).

**What standard practice requires.** Charge-order diagnostics and several cluster sizes to identify a crystal [C-003]; stated parameters.

**Assessment.** Gap: no S(q) or g(r), one cluster, V_B value and phase not derived, m* and dielectric constant unstated, a nearby Γ-valley band omitted [C-005]. The trace deficit changes by about 0.4%.

**Claims affected.** D-02, D-03, D-04, D-05, E-02

**What would close it.** DFT-fitted parameters, S(q), V_B scan, control calculation separating dispersion from form factors.

## Topic 7: Controls

**What the paper does.** A-A region measured optically; A-A transport is taken from the literature.

**What standard practice requires.** A same-device control for a claimed switch.

**Assessment.** Gap: the switch is shown against other devices in transport.

**Claims affected.** E-01, E-02

**What would close it.** A-A transport on this chip.

## Topic 8: Data and code availability

**What the paper does.** No statement.

**What standard practice requires.** Data and code in a repository or a stated reason.

**Assessment.** Gap.

**Claims affected.** All

**What would close it.** Deposit the transport data and ED code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data available | departs | Topic 8 |
| P-2 | code and analysis detail | departs | Topic 8 |
| P-3 | uncertainties stated | departs | Topics 2-4 |
| P-4 | uncertainties propagated | departs | Topics 2, 4 |
| P-5 | calibration described | complies | Topics 1, 2 |
| P-6 | control region | departs | Topic 7 |
| P-7 | guard against selection | not enough detail to tell | Topic 3 |
| P-8 | alternatives tested | departs | E-02; Topic 3 |
| P-9 | processing described | complies | Topic 3 |
| P-10 | raw data available | departs | Topic 8 |
| P-11 | robust to processing | not enough detail to tell | C-06 |
| P-12 | evidence for tier-3 claims | departs | E-01, E-02 |
| P-13 | independent lines | departs | C-02, C-03 |
| P-14 | conclusions match results | departs | E-02, D-04 |
| P-15 | values beyond limits | complies | C-09 (departure acknowledged) |
| P-16 | consistent statements | departs | E-03 |
| P-17 | numbers recompute | departs | A-04, C-08 |
| P-18 | figures match text | departs | C-02, C-03 |
| P-19 | panels independent | complies | Topic 3 |
| P-20 | sample number stated | departs | E-08 |
| P-21 | selection of cuts | not enough detail to tell | Topic 3 |
| P-22 | scatter against noise | complies | C-04 |
| P-23 | Rxx zero and plateau | departs | C-02, C-03 |
| P-24 | temperature-dependent gap | departs | C-02, C-03 |
| P-25 | fitted Streda slopes | departs | C-08 |
| P-26 | charge order in ED | departs | D-02 |
| P-27 | ED robustness | departs | D-02, D-05 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later rated D-02 Supported; the checks in Topic 6 are noted as things that would strengthen it.
