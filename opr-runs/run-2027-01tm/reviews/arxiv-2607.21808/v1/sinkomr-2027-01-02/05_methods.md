# Phase 5: Methods deep-dive

## Topic 1: Two-heater harmonic detection and symmetrization

**What the paper does.** 4-omega voltage recorded with each heater, normalized by the 2-omega ratio and symmetrized (SI VI, Eqs. 15-18, Figs. S6, S7). The idea of using gradient reversal to remove the temperature-dependent linear term is sound, and raw and symmetrized data are shown for examples.

**What standard practice requires.** Reversal must be verified for both the gradient and the sample temperature rise, or the term nulled by phase-shifted heaters [C-007].

**Assessment.** Gap. Only the gradient is matched; the flake temperature rise per heater is not measured, and the symmetrized part of the TaIrTe4 NLS signal is 2.4% of the odd part.

**Claims affected.** B-01, B-02, C-04, D-08

**What would close it.** Flake resistance thermometry under each heater and a symmetrized/odd ratio for every channel.

## Topic 2: Parasitic gradients and transverse pickup

**What the paper does.** Probe-swap and Hall-bar checks (SI VI.D) show the along-channel gradient contributes; the transverse 2-omega signal is attributed to the transverse Seebeck effect.

**What standard practice requires.** A linear transverse-Seebeck voltage reverses with the gradient; a parasitic 4-omega term must be measured or predicted and removed.

**Assessment.** Gap. Fig. S7c does not reverse, and the NLN 4-omega/2-omega ratio matches that of temperature-dependent linear response.

**Claims affected.** B-03, B-04, B-05, D-09

**What would close it.** Heater-swap 2-omega data for all devices and subtraction of the predicted parasitic term.

## Topic 3: Symmetry analysis and forbidden-component null

**What the paper does.** Eqs. 1-2 reduce the tensor by one mirror, correctly. A dedicated device tests a forbidden component (SI VII), a good control.

**What standard practice requires.** Nulls in each material and at the temperatures claimed.

**Assessment.** Gap. One component, WTe2, 45 K; the second forbidden geometry is explained, not null. Two SI statements on symmetry are wrong (bulk NLMT; Berry-dipole constraint).

**Claims affected.** A-02, A-04, C-03, F-03

**What would close it.** Forbidden-geometry devices in TaIrTe4 at 292.5 K.

## Topic 4: Thermometry and simulated gradients

**What the paper does.** Heaters calibrated by resistance; flake temperature and gradient from finite-element simulation without the flake in the main model (SI XII).

**What standard practice requires.** A gradient validated in the sample, flake and contacts included, with uncertainty.

**Assessment.** Gap. The paper's own XII.C shows a 39% effect of the flake; measured and estimated odd signals differ about threefold; base temperature is quoted as sample temperature although heaters rise by tens of kelvin.

**Claims affected.** A-07, B-08, D-01, D-07

**What would close it.** On-sample resistance thermometry on the fused-silica devices.

## Topic 5: Conversion to coefficients and consistency across figures

**What the paper does.** Slopes of E4 against gradient squared (Figs. 1-2) and coefficients in Fig. 3.

**What standard practice requires.** A stated conversion with every slope reproducible.

**Assessment.** Gap. Fig. 3 over slope varies by more than a factor of 4 within each material.

**Claims affected.** D-01, D-02, D-04

**What would close it.** Publish slopes, geometry factors and conversion for each point.

## Topic 6: Frequency, capacitive and dc-offset checks

**What the paper does.** Frequency sweeps (SI IX), capacitive estimate (VIII), sixth-harmonic and dc-offset analysis. Doing these at all is good practice, and the dc-offset estimate checks.

**What standard practice requires.** Symmetrized signals flat in frequency on the measurement substrate.

**Assessment.** Minor gap. Fig. S13 shows a 28% higher 4-omega signal at 17.777 Hz, although the capacitive-coupling exclusion stands (SI VIII, Fig. S14); the sixth-order estimate is about 13%, not 4%.

**Claims affected.** B-06, B-07

**What would close it.** Repeated sweeps of the symmetrized signal on silica.

## Topic 7: Scaling analysis

**What the paper does.** S against sigma squared below 55 K, two-term fit.

**What standard practice requires.** All theory-allowed terms, sigma measured on the same sample, wide sigma range, fit uncertainties [C-005].

**Assessment.** Gap. Linear terms omitted; TaIrTe4 sigma from bulk crystals [C-004]; narrow range.

**Claims affected.** E-01 to E-07

**What would close it.** Same-device sigma, gating, three-term fit.

## Topic 8: Uncertainty, replication and availability

**What the paper does.** Fig. 3 error bars from fits; one device per geometry and material; no data or code statement found.

**What standard practice requires.** Combined uncertainty; replication; data access.

**Assessment.** Gap. Systematics are not in the error bars and V(I) data are not released.

**Claims affected.** D-01, D-07

**What would close it.** Uncertainty budget and data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 8 |
| P-2 | Headline values consistent and recomputable | departs | Topic 5; D-02, B-07 |
| P-3 | Text, labels, units match figures | departs | C-01, D-03 |
| P-4 | Null where effect must vanish | departs | Topic 3; C-03 |
| P-5 | Ordinary alternatives tested by measurement | departs | Topics 1, 2; B-03 |
| P-6 | Independent lines per headline claim | departs | E-06, D-09 |
| P-7 | Conclusions no stronger than results | departs | D-04, F-04 |
| P-8 | Processing described and robust | departs | Topic 1; B-01 |
| P-9 | Raw and processed data shown | complies | SI Figs. S6, S7; C-02, C-04 |
| P-10 | Devices and sweeps per result | not enough detail to tell | Topic 8 |
| P-11 | Uncertainties stated and propagated | departs | Topic 8; D-01 |
| P-12 | Reversal verified, heating matched | departs | Topic 1; B-01, B-04 |
| P-13 | Frequency independence at 2 and 4 omega | departs | Topic 6; B-06 |
| P-14 | Selection rules and tensor form correct | departs | Topic 3; A-02, A-04 |
| P-15 | Complete scaling law, same-sample conductivity | departs | Topic 7; E-02, E-04 |
| P-16 | Gradient validated in the sample | departs | Topic 4; A-07 |

Departures at P-3 are cosmetic in the main text: WTe2 panel letters for the NLN, NLMT and linear transverse data are mislabelled on p. 3, and the SI S10 caption names the NLS effect for an NLN forbidden device.

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed B-06, E-04 and E-05 (07_verification.md).
