# Phase 5: Methods deep-dive

## Topic 1: Contact regime and dips
**What the paper does.** Forms Ag-paste contacts (Sec. II); gives no resistance, size or mean free path. Spectra show dips at ±0.34 mV of 2.2 % (Fig. 2).
**What standard practice requires.** Evidence of ballistic or diffusive conduction; treatment of dips [C-002, C-003].
**Assessment.** Gap. The axis unit mΩ^-1 would imply G_N = 20 000 S, 50 µΩ and 40 A at 2 mV, which is implausible here; mS is the likely intent (speculation), giving 50 Ω. Calculation under that assumption, with an assumed ρl = 1e-15 Ω m² (not measured for WBe2): a single Sharvin contact would have a = sqrt(4ρl/(3πR)) ≈ 3 nm. So a 50 Ω contact could be ballistic, and the dips say something else is also in the current path.
**Claims affected.** C-02, C-03, C-05, E-01.
**What would close it.** Stated resistances, contacts of several resistances, field dependence.

## Topic 2: BTK fitting
**What the paper does.** Single-gap BTK at each temperature; base values Δ = 0.14 ± 0.01 meV, Z = 0.52, Γ = 0.055 meV.
**What standard practice requires.** All parameters, including any weight or series resistance, with uncertainties [C-003, C-005].
**Assessment.** Gap. The stated parameters give an amplitude about six times the plotted curve; scaled by about 0.16 they reproduce it (reviewer recalculation). Reviewer refits show Δ moving from about 0.15 to 0.20 meV with fit window, with Γ → 0 and weight 0.03 to 0.05. A series resistance of the kind treated in [C-005] changes both amplitude and voltage scale; the paper does not say whether one was used.
**Claims affected.** C-03, C-05, C-06, D-05.
**What would close it.** Full model, fit ranges, covariance.

## Topic 3: Temperature series and Tc
**What the paper does.** 16 spectra; Δ(T) with 10 % bars; a BCS-like line closing at 0.60 K; Tc from bulk resistivity.
**What standard practice requires.** A junction Tc from the junction's own signal, and matching it in the ratio (judgement).
**Assessment.** Gap. No data between 0.64 and 0.97 K; Δ values far below 3.5 kBT; raw feature positions do not follow Δ; ratio and Δ(T) use different Tc. Thermometer position and contact heating are not discussed.
**Claims affected.** D-02, D-03, D-05, E-01, E-02.
**What would close it.** Dense spectra through 0.6 to 1.1 K with simultaneous thermometry.

## Topic 4: Controls
**What the paper does.** Spectra above the onset (1.11 K) are flat; zero field only.
**What standard practice requires.** A null above Tc; field suppression is a useful extra.
**Assessment.** Sound for the null above Tc: structure vanishes, so it is tied to low temperature. Field dependence would be optional support and would test critical-current effects.
**Claims affected.** B-06.
**What would close it.** Spectra in fields up to the 0.04 T Hc2 scale of [C-001].

## Topic 5: Junction number, data and supplement
**What the paper does.** Shows one junction; a second is in Supplementary Fig. S1, not available. No data statement; dI/dV acquisition not described. The d2G/dV2 axis (±0.10 mΩ^-1 mV^-2) is inconsistent with the G(V) plotted: a finite difference on the plotted G gives of order 100 or more in the same units (reviewer estimate, depending on smoothing). The derivative is not used in the text.
**What standard practice requires.** Show the replicate; describe processing.
**Assessment.** Gap. The raw G(V) is shown, which is a sound practice and is what allows this review's checks.
**Claims affected.** C-08, E-03.
**What would close it.** S1, data deposit, description of excitation and derivative.

## Topic 6: Sample
**What the paper does.** Refers to [6]; polished surface.
**What standard practice requires.** Characterization of the piece measured.
**Assessment.** Partly sound: [6] documents arc-melted WBe2 with bulk superconductivity [C-001]; it also reports a W impurity and a spread in superconducting properties, and polishing can alter the surface. Which piece was used is not stated.
**Claims affected.** E-01.
**What would close it.** Susceptibility or resistivity of the measured piece.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and analysis availability | departs | Topic 5 |
| P-2 | uncertainties and their origin | departs | C-06, D-04 |
| P-3 | dI/dV and temperature calibration | not enough detail to tell | Topics 3, 5 |
| P-4 | null above Tc, field | complies | Topic 4; B-04 |
| P-5 | alternatives tested | departs | C-02; Topic 1 |
| P-6 | processing described and robust | departs | Topics 2, 5 |
| P-7 | evidence proportionate, independent lines | departs | E-03 |
| P-8 | consistent values and units | departs | B-01; Topics 1, 5 |
| P-9 | figures show what text says | departs | D-01, D-02 |
| P-10 | number of junctions | not enough detail to tell | C-08 |
| P-11 | contact regime shown | departs | Topic 1 |
| P-12 | stated parameters reproduce spectrum | departs | C-03, C-06 |
| P-13 | junction Tc used | departs | D-03, E-01 |
| P-14 | parameters separately constrained | departs | Topic 2; D-05 |

## Effect on verdicts

No verdict changed.
