# Phase 5: Methods deep-dive

## Topic 1: Samples and twist angle

**What the paper does.** hBN-encapsulated heterostructures by dry transfer, one per twist angle, edges aligned "to within 2◦" (p. 15).

**What standard practice requires.** A measured twist angle and stacking type for each device.

**Assessment.** Gap. No measurement of 1.8° is given, stacking near 0° or 60° is not stated, and device-to-device variation is unknown. Encapsulation, inert-atmosphere transfer and a temperature limit are sound practice.

**Claims affected.** A-01; bears on the model (E-02) and the 12° comparison.

**What would close it.** Second-harmonic or lattice-imaging determination of angle and stacking; a second aligned device.

## Topic 2: Transient reflectivity and coherent-component extraction

**What the paper does.** Broadband probe, ∼120 fs, 8 K, pump 1.653 eV at ∼200 µJ/cm^2; fit of rise, two decays and a damped cosine at one energy (Fig. 3a); oscillatory maps and FT (Fig. 3c–e).

**What standard practice requires.** A described background subtraction and FT window, a noise level, and a fluence series to separate excitation mechanisms.

**Assessment.** Sound in showing raw traces, the full spectral map, and amplitude and phase across the spectrum. Gaps: background subtraction for the map is not described; one fluence; no noise level or phase uncertainty; time zero from a half-rise without uncertainty.

**Claims affected.** C-05, C-12, E-05.

**What would close it.** Processing parameters, fluence dependence, coherent-artefact time-zero measurement.

## Topic 3: From ΔR/R to exciton energies

**What the paper does.** Reads shift directions from derivative-like oscillatory spectra (Fig. 4a) and takes the energy shift of hX_B,3 from the position of its bleaching peak (Fig. 4b).

**What standard practice requires.** A lineshape model of the reflectance, including thin-film interference, fitted at each delay (unverified judgement; no benchmark was opened).

**Assessment.** Gap, and the most consequential one for the numbers. The text says the ΔR/R signal at hXB,3 was fitted but gives no model; the caption says the quantity is the shift of the photobleaching peak. The position of a ΔR/R maximum is not the resonance energy. Take a static dip L(x), bleached by a fraction a, carrying a slow pump-induced shift δ0 and an oscillating shift δ1: the pumped-minus-static signal is proportional to L(x) − (1 − a)·L(x − δ0 − δ1). For weak shifts and bleach-dominated signals the maximum sits at x ≈ −(1 − a)(δ0 + δ1)/a, so it moves opposite to the resonance. This does not hold in general. A numerical check for this review (Lorentzian dip, half width 10–15 meV, a = 0.02–0.5, δ0 = 0 to −4 meV) gives a ratio of peak movement to resonance movement from about −14 to +0.4: it can be large and negative, near zero, or small and positive. The measured spectrum near 1.95 eV has a negative lobe as well as the peak (Fig. 2c), so the simple limit cannot be assumed. Neither the size nor the sign of the resonance shift therefore follows from Fig. 4b.

The sign matters. Given the dip in Fig. 1d, the orientation in Fig. 4a means hXB,3 is red-shifted at 4.8–5.0 ps and blue-shifted at 5.6–5.8 ps, as the model with expansion and then compression also requires. Fig. 4b is positive in the first window and negative in the second. Read as the resonance shift, it has the opposite sign; the two are reconciled only if the peak moves against the resonance, which the paper does not show, or if Fig. 4b uses an unstated sign convention.

**Claims affected.** D-05, E-03.

**What would close it.** Fit R_pumped = R_static·(1 + ΔR/R) with resonance parameters at each delay.

## Topic 4: Zone-folding model (re-implementation)

**What the paper does.** Fits t_e,B, t_h,B, E_Y,B to static RC, then varies t_X−IX alone (Fig. 4c,d).

**What standard practice requires.** All gap-dependent parameters varied together, or a stated reason otherwise [C-002].

**Assessment.** The construction is standard and its branch energies reproduce. The variation is incomplete. Calculation for this review (B-exciton sector only): X_Mo (1.848 eV, mass 1.3 m0), X_W (2.315 eV, 0.77 m0), Y (1.938 eV, 0.77 m0); three C3-related momentum couplings, the same for both tunnelling terms, as the paper's Hamiltonians are written; lattice constants 3.288 and 3.153 Å (assumed, not given in the paper); twist 1.8°. The result does not change with the size of the moiré basis. Branch energies are averages weighted by the MoSe2 bright-exciton fraction: 1.823, 1.865, 1.945 eV. It was repeated with independent code in Phase 7.

| Variation | dE1/dt_e | dE2/dt_e | dE3/dt_e |
|---|---|---|---|
| t_h fixed at 66 meV | −1.9 | −0.86 | +1.5 to +1.7 |
| t_h proportional to t_e | −2.9 | −1.44 | −0.74 to −0.83 |

The upper branch is a group of nearby states, so its slope depends a little on the interval used (±1 meV about 24 meV, or 19–29 meV). The paper's slope for E3 is 1.77. E3 stops moving opposite to E1 when the fractional change of t_h exceeds about 0.7 of that of t_e. The reason: the WS2 intralayer exciton, 0.38 eV above Y, pushes Y down by about 3·t_h^2/0.38 eV ≈ 34 meV, and that push grows as the gap closes. A change of E_Y alone moves all three branches the same way (dE/dE_Y = 0.25, 0.12, 0.61). Falsifier for this finding: a calculation of tunnelling decay lengths giving a much weaker gap dependence for t_h than for t_e.

**Claims affected.** E-02, E-04, E-05, E-03.

**What would close it.** Fig. 4d recomputed with gap-dependent t_e, t_h and E_Y.

## Topic 5: Controls and replication

**What the paper does.** Compares 1.8° with 12° (Fig. 2); isolated monolayers in static RC only.

**What standard practice requires.** A control differing in the claimed cause only, with a stated sensitivity.

**Assessment.** The 12° device is a useful control. It differs in hybridisation, but also in charge transfer and excitation conditions, and has one device and no amplitude upper limit. It does not isolate hybridisation as the reason for the large amplitude.

**Claims affected.** C-02, E-04.

**What would close it.** Upper limit from an FT of the 12° data; more devices and angles.

## Topic 6: Data and supplementary availability

**What the paper does.** States that Supplementary Information is available; no data or code statement.

**What standard practice requires.** Data and code access for the headline results.

**Assessment.** Gap. The supplement was not available, so the Raman confirmation and Figs. S1–S3, S5 could not be checked.

**Claims affected.** A-04, A-08, C-07, C-08, C-11.

**What would close it.** Post the supplement and deposit ΔR/R maps and model code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 2, 3 |
| P-3 | Uncertainties on headline numbers | departs | D-05, A-01 |
| P-4 | Propagation to derived numbers | departs | E-03 |
| P-5 | Time zero and calibrations | not enough detail to tell | C-12, Topic 2 |
| P-6 | Null sample | complies | C-02, Topic 5 |
| P-7 | Alternatives tested | departs | C-07, E-04 |
| P-8 | Processing described | departs | Topic 2 |
| P-9 | Raw data shown | complies | C-01 |
| P-10 | Robustness to processing | not enough detail to tell | Topic 2 |
| P-11 | Evidence for tier-3 claims | departs | E-04 |
| P-12 | Independent evidence | departs | C-07 |
| P-13 | Conclusions match results | departs | E-05 |
| P-14 | Values against established | departs | C-06 |
| P-15 | Consistent values | departs | D-04 |
| P-16 | Recomputation | departs | C-04, E-01 |
| P-17 | Figures match text | departs | B-07, D-04 |
| P-18 | Separate data in panels | complies | Fig. 2e and 3a traces are consistent repeats of the same data set |
| P-19 | Independent samples | departs | Topic 5 |
| P-20 | Effect sizes and choices | not enough detail to tell | Fig. 4a windows |
| P-21 | Scatter against noise | complies | C-01 |
| P-22 | Frequency against Raman values | departs | C-06, C-07 |
| P-23 | Shift from lineshape fit | departs | Topic 3 |
| P-24 | Sign of displacement | departs | E-05 |
| P-25 | Parameters varied together | departs | Topic 4 |
| P-26 | Fit versus prediction | departs | A-06 |

## Effect on verdicts

No verdict changed.
