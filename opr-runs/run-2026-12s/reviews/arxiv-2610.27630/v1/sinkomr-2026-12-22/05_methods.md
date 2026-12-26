# Phase 5: Methods deep-dive

## Topic 1: Pump energy density and heating

**What the paper does.** Quotes fluences (30.8 mJ/cm2 for XAS, 11 mJ/cm2 for RIXS); gives no temperature estimate, pump spot size, repetition rate or fluence definition (pp. 2–3).

**What standard practice requires.** An estimate of absorbed energy density and fluence dependence, as in the NiO and CuGeO3 studies [C-002] [C-003].

**Assessment.** Gap. Order-of-magnitude estimate (speculation-level inputs, not a measurement):

- Optics: σ1 ≈ 5000 Ω⁻¹cm⁻¹ at 1.24 eV [C-004]; ε2 = σ1/(ε0 ω) ≈ 30. ε1 is not read; for ε1 = 0 to 20, penetration depth δ = λ/(4πk) ≈ 21–28 nm and normal-incidence reflectivity R ≈ 0.56–0.60.
- Molar volume ≈ 36.5 cm³/mol and heat capacity 9R ≈ 75 J/(mol K) above 300 K, enthalpy 25→300 K ≈ 15 kJ/mol (Debye, assumed Θ ≈ 300 K). These are textbook-type values recalled, not looked up.
- u = F_surface (1−R)/δ with δ = 24 nm, R = 0.56 (normal incidence).
- The pump polarization is not stated. At 20° to the surface the same optics give R from about 0.2 (p) to 0.82 (s); the RIXS low case then spans about 250–600 K.

| Case | F on surface (mJ/cm2) | u (J/cm3) | enthalpy (kJ/mol) | T (K) |
|---|---|---|---|---|
| RIXS, quoted value is on the surface | 11 | 2.0×10³ | 74 | ≈ 1100 |
| RIXS, quoted value normal to beam, collinear pump at 20° to surface | 3.8 | 6.9×10² | 25 | ≈ 440 |
| XAS, on the surface | 30.8 | 5.6×10³ | 206 | > 2000 (not physical for a solid) |
| XAS, normal to beam, 70° to surface | 28.9 | 5.3×10³ | 193 | > 2000 |

In the lowest case (R ≈ 0.8) the rise is still about 200 K, if the quoted fluence is absorbed over the probed spot. The XAS rows exceed what the solid could take, so some assumption (fluence, reflectivity, depth, or energy staying put) is off; either way the excited layer is far from 25 K. With an assumed diffusivity of about 5×10⁻⁶ m²/s, heat moves only ≈ 16 nm in 50 ps, so a thermal offset would persist. Sensitivity: T scales nearly linearly with fluence, (1−R) and 1/δ.

Against a purely thermal reading: applying the −0.61 meV/K softening of M2 [C-001] (measured to 300 K) to a rise of 200–300 K would move the region-2 centroid by about 11–16 meV (Topic 3), which is not seen, and would raise region 1 more than observed. That slope was measured at another geometry and incident energy. The data therefore neither establish nor exclude heating.

**Claims affected.** B-07, C-04, D-01, D-02, D-04, D-12.

**What would close it.** Fluence series at both geometries; static spectra of the same crystal at 100–600 K; a stated fluence definition and spot size.

## Topic 2: RIXS normalization and absorption effects

**What the paper does.** Subtracts negative-delay spectra; no normalization is stated (Figs. 2, 3).

**What standard practice requires.** State the normalization and separate changes of the absorption at Ei from changes of the emission (unverified judgement).

**Assessment.** Gap. XAS at 707.6 eV itself rises after pumping (Fig. 1), so RIXS yield can change at all energy losses. Long-delay ratios are ≈ 1.05–1.13 near the peaks and a few percent elsewhere.

**Claims affected.** C-01, C-04, D-02.

**What would close it.** Incident-flux normalization details and XAS measured at the same fluence and angle as RIXS.

## Topic 3: Window areas and first moments

**What the paper does.** Integrates two windows and takes first moments (Fig. 3c–f); error bars from left and right Riemann sums.

**What standard practice requires.** Uncertainties from counting statistics and a demonstration that the estimator responds to the effect being excluded.

**Assessment.** Areas are a sound, stable measure of intensity. The error bars describe discretization, not noise. The first moment is a weak shift probe. Calculation: fit curves of Fig. 3(a) digitized from the figure; windows 0–0.45 and 0.45–1.33 eV; the model reproduces the moments (272 and 889 meV vs ≈ 271 and ≈ 878 plotted). One component shifted rigidly:

| Shift | Region-1 moment change (meV) | Region-2 moment change (meV) | Region-1 area change |
|---|---|---|---|
| M1 +50 meV | +8.7 | −1.4 | −1% |
| M1 −100 meV | −18 | +1.1 | +0.5% |
| M2 −50 meV | −6.7 | −5.1 | +10% |
| M2 −100 meV | −13 | −9.7 | +20% |
| M2 −180 meV | −21 | −16 | +34% |

The table also shows that a region area can change through a shift alone. Uncertainty of the digitization is a few percent in the sensitivities.

**Claims affected.** C-05; caveat to C-04.

**What would close it.** Peak fits with errors on delay-binned data.

## Topic 4: Delay scans, time resolution and fits

**What the paper does.** Gaussian rise plus two exponentials (Fig. 1d,e).

**What standard practice requires.** Stated time resolution and checked recovery between pulses [C-002].

**Assessment.** Fits are reasonable for τ1. Time resolution and rise widths are not given; negative-delay data are not compared with an unpumped run. The M extremum comes later than the P maximum.

**Claims affected.** B-05, B-06, B-07.

**What would close it.** Rise widths, resolution, repetition rate, pumped-off reference.

## Topic 5: XAS/RIXS comparability and energy scale

**What the paper does.** XAS at θin = 70° and 30.8 mJ/cm2; RIXS at 20° and 11 mJ/cm2; no energy calibration stated.

**What standard practice requires.** Matched conditions or a stated mapping; calibrated incident energy (unverified judgement).

**Assessment.** Gap. The abstract presents both together. The energy scale appears offset by about 1.5–2 eV from [C-001].

**Claims affected.** B-02, C-09.

**What would close it.** Calibration statement; XAS in the RIXS geometry and fluence.

## Topic 6: Availability, replication and supplement

**What the paper does.** No data or code statement; supplement is a placeholder [26]; one crystal; scan counts and repeats not stated.

**What standard practice requires.** Supplement and statement of repeats.

**Assessment.** Gap.

**Claims affected.** C-10, C-11, D-05.

**What would close it.** Upload the supplement with data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | signal above scatter | complies | B-01, C-02 |
| P-2 | numbers consistent across paper | departs (energy scale vs [17]; minor) | C-09; Topic 5 |
| P-3 | uncertainties describe noise | departs | Topic 3 |
| P-4 | significance and replication | not enough detail to tell | Topic 6 |
| P-5 | processing described and robust | departs | C-05; Topics 2, 3 |
| P-6 | ordinary explanations excluded | departs | D-03, D-04 |
| P-7 | data and supplement available | departs | Topic 6 |
| P-11 | temperature rise estimated | departs | Topic 1 |
| P-12 | fluence dependence | departs | Topic 1 |
| P-13 | recovery and time resolution | departs | Topic 4 |
| P-14 | yield vs cross-section | departs | Topic 2 |
| P-15 | static temperature comparison | departs | D-01 |

## Effect on verdicts

No verdict changed.
