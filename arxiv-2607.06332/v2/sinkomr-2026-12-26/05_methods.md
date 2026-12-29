# Phase 5: Methods deep-dive

## Topic 1: Low-temperature thermal transport: setup and calibration

**What the paper does.** One crystal, one heater and two RuO2 thermometers in a dilution refrigerator, thermometers calibrated in field against a Ge thermometer, field changed above 120 K, dT/T about 3 % (Methods, p. 2).

**What standard practice requires.** Steady-state method with in-field thermometer calibration, field-cooled states, and a stated geometric-factor uncertainty.

**Assessment.** Sound in the procedure. Gap: the geometric factor has no uncertainty of its own (the Fig. 2 caption says it is inside the ±2) and contact resistances are not given. The geometric factor scales κ0/T and therefore vF/vΔ directly.

**Claims affected.** B-02, B-07.

**What would close it.** State the geometric-factor uncertainty and contact resistances.

## Topic 2: Temperature extrapolation and electron–phonon decoupling

**What the paper does.** Linear fits of κ/T from 0.1 to 0.8 K at 1, 3, 8, 15 T, with a free power-law check (footnote 25); a downturn at B = 0 is modelled separately (Appendix, Fig. 4).

**What standard practice requires.** Check of the fit range and exponent; identification of a downturn with electron–phonon decoupling, which needs a model or better contacts [C-010].

**Assessment.** Sound for the finite-field data: this review recovered the points from the vector figure and a shared exponent comes out at 0.99 (0.1–0.8 K). Gap at B = 0: the parameters of Eq. A.1 are not listed, the zero-field slope above 0.25 K (about 24 in the plot units, against 18–19 in field) is not explained, and the argument from the crossing of the 0 T and 1 T curves does not by itself separate coupling strength from a field-dependent electronic term.

**Claims affected.** A-03, A-04.

**What would close it.** Report the fitted parameters of Eq. A.1 and the contact resistances; lower-resistance contacts at B = 0.

## Topic 3: Field extrapolation to B = 0

**What the paper does.** Four values of κ0(B)/T are fitted with the Kübert–Hirschfeld function; the intercept, 14 ± 2 mW/K²m, is the number used for vF/vΔ (p. 3, Fig. 2).

**What standard practice requires.** The fit function has clean and dirty regimes with different definitions of its argument [C-007]; where the data do not select a form, the spread between forms belongs in the uncertainty.

**Assessment.** Gap. The review's refit reproduces 14.37. A + B√B through the same four points gives 12.6, a free power gives 13.0 (n = 0.54). Over other temperature-fit windows the two forms give 14.2–14.4 and 12.4–12.7, and which fits better depends on the window, so neither is excluded.

**Claims affected.** B-02, B-03, B-07, C-05.

**What would close it.** Data at several fields below 1 T; show both forms and carry the difference.

## Topic 4: Scattering level and the universal limit

**What the paper does.** The fit gives ħΓ/Δ0 ≈ 0.12; the paper argues from other nodal superconductors that κ0/T depends only weakly on Γ there, and cites evidence of cleanliness (p. 3).

**What standard practice requires.** Show that the sample is where κ0/T equals its universal value [C-002], or bound the excess [C-003] [C-004].

**Assessment.** Gap. At ħΓ/kBTc ≈ 0.46 the cited data allow an excess of up to 30–50 %. The thermal-Hall mean free path of this crystal, 1040 Å [C-011], would give about 0.12 and a small excess; quantum-oscillation rates in the cited work give about 0.4–0.7 [C-019] [C-018], though these include small-angle scattering. The paper reconciles neither.

**Claims affected.** B-03, B-05, B-06, B-07.

**What would close it.** Obtain Γ from the measured mean free path or a Dingle temperature and state the bound.

## Topic 5: Separating node number from gap slope, and use of the specific heat

**What the paper does.** vF/vΔ is compared with YBCO, Bi2212 and Hg1201 ARPES values; the excess is assigned to additional nodal sheets, with the normal-state specific heat as second support (pp. 3–5).

**What standard practice requires.** κ0/T fixes only the sum of vF/vΔ over nodes [C-002], so the gap slope must be known independently. A normal-state specific heat counts states on all sheets and does not locate them [C-001].

**Assessment.** Gap. vΔ is not measured or discussed for Hg1201. With Δ0 = 4kBTc, vF = 2.5×10^5 m/s and kF ≈ 0.7 Å⁻¹ [C-006], a single node gives vF/vΔ ≈ 23. Raman on Hg1201 reports a nodal energy scale that falls with Tc [C-008].

**Claims affected.** C-01, C-02, C-06.

**What would close it.** Measure the near-nodal gap slope of Hg1201 near Tc = 76 K (ARPES or B2g Raman).

## Topic 6: Sample number and replication

**What the paper does.** One crystal at p = 0.109, also used in an earlier thermal Hall study.

**What standard practice requires.** One crystal is usual for establishing a value in that crystal; a statement about a compound or a family needs a second sample, doping or compound.

**Assessment.** Sound for the measurement in this crystal; gap for the generality statement.

**Claims affected.** C-07.

**What would close it.** A second Hg1201 doping or crystal; a second single-layer cuprate.

## Topic 7: Derived numbers, consistency and data availability

**What the paper does.** Δ0, the single-pocket γ and the remainder attributed to a second sheet are computed in the text (pp. 3–4). There is no data or code statement.

**What standard practice requires.** Derived values recompute from their stated inputs, errors are propagated, and data are available or obtainable.

**Assessment.** Gap. 4kBTc at 76 K is 26.2 meV (25 printed). m* = 2.7 m0 gives γ = 4.0, not 3.7 [C-001]. The ±1.8 on the remainder omits the ±1.3 subtracted. No data statement.

**Claims affected.** B-03, C-04, C-05.

**What would close it.** Correct the three numbers and deposit the κ(T,B) data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainty and its components | departs | B-02; Topic 3 |
| P-3 | Uncertainty carried into derived values | departs | B-07, C-05; Topics 3, 7 |
| P-4 | Thermometer and geometry calibration | not enough detail to tell | Topic 1 |
| P-5 | Comparison where effect is absent | departs | C-07; Topic 6 |
| P-6 | Ordinary alternatives for large ratio | departs | C-01; Topic 5 |
| P-7 | Processing steps described | complies | Topics 2, 3 |
| P-8 | Robustness to fit range and form | departs | B-02; Topic 3 |
| P-9 | Tier-3 evidence excludes alternatives | departs | C-02, C-06; Topic 5 |
| P-10 | Independent support for headlines | departs | C-02; Topic 5 |
| P-11 | Conclusions within results | departs | C-06, C-07 |
| P-12 | Unusual value accounted for | departs | C-01; Topic 5 |
| P-13 | Consistent samples and values | departs | C-04, B-03; Topic 7 |
| P-14 | Derived numbers recompute | departs | C-04, C-05; Topic 7 |
| P-15 | Figures match the text | complies | A-02; Topic 2 |
| P-16 | Separate measurements, separate data | complies | Topic 2 |
| P-17 | Sample number stated, sufficient | departs | C-07; Topic 6 |
| P-18 | Analysis choices disclosed | complies | Topics 2, 3 |
| P-19 | Scatter in keeping with measurement | complies | A-02; Topic 2 |
| P-20 | Universal-limit regime shown | departs | B-06; Topic 4 |
| P-21 | Field-model insensitivity shown | departs | B-02; Topic 3 |
| P-22 | Decoupling modelled, contacts reported | not enough detail to tell | A-03; Topic 2 |
| P-23 | Gap slope obtained or assumed | departs | C-01; Topic 5 |

## Effect on verdicts

No verdict changed.
