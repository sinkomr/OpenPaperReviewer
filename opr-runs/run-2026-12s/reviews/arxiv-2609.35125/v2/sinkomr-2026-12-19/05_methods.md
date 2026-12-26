# Phase 5: Methods deep-dive

## Topic 1: Resonator circuit and its parameters

**What the paper does.** A NbTiN meander (L = 61 nH from a 4 K fit) in parallel with the device and parasitics, coupled through a nominal 0.5 pF SMD capacitor; f0 ≈ 686 MHz, Qi ≈ 15, Qc ≈ 17 (Sec. II; SM pp. 10, 12-14).

**What standard practice requires.** The circuit of C-007 is the same lumped parallel resonator; its use needs L, Cc and the parasitic capacitance, with uncertainties, because Cp is not separable from the device capacitance.

**Assessment.** Sound for the circuit and the closed-form model: Qi = 15.3 and Qc = 16.5 recomputed, Cc + CΣ = 0.89 pF is consistent with f0 = 686 MHz for L = 61 nH. Gap: no tolerance on Cc, no uncertainty on L, and Qi, Qc are computed from the assumed values.

**Claims affected.** A-02, A-03, D-04.

**What would close it.** A tolerance on Cc (or a measurement), the uncertainty of L, and Q values from a fit of the dip.

## Topic 2: S11 calibration and the fixed-frequency inversion

**What the paper does.** S11 at fRO is converted to Ztot (Eq. 3) and then to RΣ and CΣ with the closed forms S12-S13 using L and Cc (Sec. V; SM pp. 14-15); Cp = 381.7 fF is subtracted.

**What standard practice requires.** S11 must be referred to the plane of the resonator (gain, attenuation, line delay), since near critical coupling (|S11| ≈ 0.05) small errors in S11 map into large errors in C and R [C-007 describes the model, not the calibration].

**Assessment.** Gap. The inversion is exact for the circuit (round trip exact; scratch script). The calibration is not described, |S11| in Fig. 2b is in arbitrary units while Fig. 3c,d is on an absolute scale near 0.05, and the phase baseline differs between Fig. 3e,f (+30°), Fig. 3h (about -70°) and Fig. 3j (-65° to -115°). In my sensitivity calculation, Cc ±10% moves ΔC by -17%/+19%, a 5° phase offset by about ±7%, and a 10% gain error by about ±11% (Phase 7 recomputation with the model that reproduces the |S11| and phase baselines of Fig. 3c-f; the first-pass values of -14%/+23% and ±16% did not reproduce); L ±1 nH and the Cp choice do not change ΔC.

**Claims affected.** D-01, D-04, D-05.

**What would close it.** The calibration chain, a reference standard on the PCB, and an uncertainty on ΔC.

## Topic 3: Consistency of sweeps and maps

**What the paper does.** Fig. 2b,c shows full sweeps at two set-points with δf0 ≈ 1 MHz; Figs. 3-4 are fixed-frequency maps; the two are compared once (Sec. V, "2.3 MHz ... almost twice").

**What standard practice requires.** Like-for-like comparison at the same set-points.

**Assessment.** Gap, resolved by the paper's own data: the sweeps are at negative D (|D| ≈ 6.2e8 V/m by the lever arms; marked at -7e8 in Fig. 3a), where Fig. 4a shows ΔC ≈ 3.5 ± 0.5 fF against 6 fF at +8.5e8 V/m. The circuit gives 0.39 MHz per fF (2.33 MHz for 6 fF), so 3.5 fF gives 1.4 ± 0.2 MHz, compatible with 1.0 ± 0.3 MHz. Loss does not account for any of it at RΣ ≈ 4 kΩ (Fig. S7; recomputed: 2.33 MHz at 4.1 kΩ, 2.45 MHz including the 4.1 → 3.8 kΩ change).

**Claims affected.** D-02, D-03, D-01.

**What would close it.** Sweeps and map at the same (n, D); a note on why the model gives the same gap value for both signs of D while the data do not.

## Topic 4: DC versus RF comparison and bias spectroscopy

**What the paper does.** Four-terminal resistance at 277 Hz and the RF response at fRO are recorded simultaneously; bias spectroscopy at D = 0 and -7e8 V/m (and Fig. S4) with a 70 meV theory outline (Sec. IV).

**What standard practice requires.** A transport gap is defined by a stated threshold and bias convention and is tested against its temperature dependence (C-003); capacitance measurements at high frequency must keep ωRC ≪ 1 over the gated area or show the frequency dependence (C-006 notes that resistive contributions contaminate capacitance).

**Assessment.** Gap. At 686 MHz the lumped charging scale for CT0 = 10.81 fF is R* = 1/(ωC) = 21.5 kΩ (a distributed flake rolls off more gradually: a uniform RC line contacted at both ends keeps 59% of its capacitance at ωRC = 10 and 26% at 30, Phase 7 calculation; the resistance that enters and the contact geometry are not given); the DC resistance in the diamond is 100-400 kΩ and 650 kΩ at the Fig. 2 insulating point, so the signal is not limited to compressibility there, and in the limit ωRC ≫ 1 the gate sees Cpen, the same value as for a gap. The DC gap threshold (R > 500 kΩ) is not justified; the 70 meV outline has its top and bottom vertices at ±70 mV (Phase 7 re-read); edge conduction in the etched Hall bar is not excluded. The simultaneous recording and the D = 0 versus finite D comparison are sound as controls.

**Claims affected.** B-05 to B-10, D-07, F-01.

**What would close it.** Frequency dependence or a second resonator at another frequency, a magnetic-field test as in C-006, temperature dependence of the peak resistance, and a Corbino or other edge-free geometry.

## Topic 5: Network model and comparison with data

**What the paper does.** Young-Levitov network with ν̂ from S22-S31; Eq. 4; comparison with the cut at D = +8.5e8 V/m (Fig. 4b).

**What standard practice requires.** A model comparison that tests the model-specific features, not only values fixed by geometry (P-26).

**Assessment.** Eq. 4 is the correct linear response of the YL network: solving the YL Eq. 23 numerically with δvb = 0 reproduces Eq. 4 to four digits (with "∥" read as the reciprocal sum; scratch calculation). The plateaus are CT0 and Cpen = 4.84 fF, fixed by geometry; Cp is chosen to equate the in-gap level to Cpen; the difference 6.4 ± 0.3 fF against 5.97 fF is the independent comparison. The transition width, the -D lobe (about 7 fF against 4.84 fF at -6.5e8) and the electron-hole asymmetry are not reproduced; ν0 and Λ are not stated (SM writes ν0 = 2me/πħ²; me is not defined). Notation: Eq. 4 prints "∥ is the parallel operation", which is the reciprocal sum, i.e. the series combination for capacitors.

**Claims affected.** D-05, D-06, D-07, D-08.

**What would close it.** The model parameters, a disorder-broadened calculation, and a comparison at several D including negative D.

## Topic 6: Gate capacitances, lever arms and the n, D conversion

**What the paper does.** α from a Landau fan at 1.4 K; CT0/B = e Aflake α; thickness-based estimates "overestimate" these (SM pp. 10-11).

**What standard practice requires.** The area entering the capacitance is the gated overlap; the conversion to D defined with sign convention.

**Assessment.** The lever arms are well supported; recomputed CT0 = 10.81 fF and CB0 = 8.93 fF from α and 14.7 µm². The dielectric estimates (14.7 and 12.6 fF; recomputed) are 36-41% higher, unexplained. D for the Fig. 2 insulating point: (e αBG VBG - e αTG VTG)/(2 ε0) = 6.2e8 V/m (recomputed), against -7e8 in the Fig. 3a mark; an offset in D or a different D definition is possible. Eq. S27 as printed has a term 2ε0 D/e with units m^-2, not V.

**Claims affected.** A-04, D-05.

**What would close it.** Aflake definition, D convention, corrected Eq. S27.

## Topic 7: Moiré angle

**What the paper does.** Two Landau fans from ns ≈ ±4.72e12 cm^-2 and Eq. S4 give 1.01°; resistance peaks at ±5e16 m^-2 (Fig. 3a,b).

**What standard practice requires.** Angle from the fan density with the lattice mismatch, cross-checked against the transport peaks.

**Assessment.** Sound. Recomputed 1.011° (from ns) and 1.07° (from the peaks at 5e16 m^-2), agreeing to the 5% reading of ns (±0.05°). No uncertainty is stated. The RF features at nm are weak (a few percent of the baseline in |S11|) and are not used to obtain ns.

**Claims affected.** C-01 to C-05.

**What would close it.** An angle with uncertainty and an RF-only extraction of nm.

## Topic 8: Statistics, replication and availability

**What the paper does.** One device; no uncertainties on L, Cc, Cp, ΔC, δf0, RΣ, Egap, ϑm; no statement of the number of cool-downs; data "upon request" (Data availability).

**What standard practice requires.** For a method paper, a figure of merit (capacitance resolution against averaging time) and at least a statement on reproducibility.

**Assessment.** Gap: single device, no resolution figure. The scatter in the data is small compared with the effects shown (Fig. 4b plateau scatter ≲ 0.1 fF visually).

**Claims affected.** F-01, D-01, B-10.

**What would close it.** A second device, a noise/resolution figure and deposited data.

## Topic 9: Proposed double-resonator scheme

**What the paper does.** Circuit with Table S1 values and the grounding check of Fig. S10; Π from Eqs. 5-6 (Sec. VI; SM pp. 19-20).

**Assessment.** Sound as a lumped-model design check: 200 Ω against gate-capacitance impedances of 21-48 kΩ is a 0.4-1% perturbation (calculation); the second resonance falls near 362 MHz. Not covered: noise or resolution, RC cutoff, disorder broadening.

**Claims affected.** E-01 to E-04.

**What would close it.** A measurement of CdB and a resolution estimate.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | F-01; Topic 8 (on request only) |
| P-2 | Analysis code or enough detail | complies | D-04; Topic 2 (closed forms S12-S13; calibration missing) |
| P-3 | Uncertainty stated for quantities | departs | A-02, A-04, D-01; Topics 1, 2, 8 |
| P-4 | Uncertainty propagated | departs | D-01, D-04; Topic 2 |
| P-5 | Calibration described | departs | D-04; Topic 2 (S11); lever arms described |
| P-6 | Control where effect should be absent | complies | B-01; Topic 4 (D = 0 and metallic phase) |
| P-7 | Alternatives tested by measurement | departs | B-07, B-09, B-10; Topic 4 |
| P-8 | Processing steps described | departs | D-04; Topics 2, 6 (calibration; Eq. S27) |
| P-9 | Unprocessed data shown | complies | Fig. 2b,c raw sweeps; D-01 |
| P-10 | Robustness to processing choices | departs | D-04, D-05; Topic 2 |
| P-11 | Evidence for tier-3 claims | not applicable | no tier-3 claim |
| P-12 | Independent lines of evidence | departs | B-10, C-04, F-01 |
| P-13 | Conclusions matched to results | departs | C-04, C-05, D-06, F-01 |
| P-14 | Values beyond established limits | complies | B-06 (70 meV within 120 meV benchmark); D-05 (plateau 0.5 fF above CT0) |
| P-15 | Same values everywhere | departs | D-09, E-03, Topic 6 (Cp 385 against 381.7; 4.1 against colour scale 4.0; Π ≈ 0 against -0.09) |
| P-16 | Numbers recomputable | complies | A-03, A-04, C-01, D-02, D-08 |
| P-17 | Figures show what text says | departs | D-04 (phase baselines), D-02 (set-points), B-08 |
| P-18 | Separate panels, separate data | complies | Fig. 3c-f against 3g-j are different data; Fig. 4a/S6a are the same data replotted and said to be |
| P-19 | Sample number and unit of replication | departs | F-01 (one device) |
| P-20 | Effect sizes with uncertainties | departs | D-01, D-05 |
| P-21 | Analysis choices disclosed | not enough detail to tell | B-05, B-08 (thresholds and outline) |
| P-22 | Scatter fits measurement | not enough detail to tell | C-03 (no noise level) |
| P-23 | S11 reference plane, L, Cc, Cp known | departs | D-01, D-04; Topic 2 |
| P-24 | ωRC small at the readout frequency | departs | B-09, B-10; Topic 4 |
| P-25 | Gap convention and temperature dependence | departs | B-05, B-07; Topic 4 |
| P-26 | Compressibility-dependent features tested | departs | D-05, D-06; Topic 5 |
| P-27 | Loss and capacitance consistent with DC resistance | departs | D-10 |

## Effect on verdicts

No verdict changed.
