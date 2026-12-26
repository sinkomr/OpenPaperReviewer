# Phase 5: Methods deep-dive

## Topic 1: Pulsed-field access to the normal state

**What the paper does.** Longitudinal MR in pulsed fields to 60 T; ρ read at a fixed field (34-55 T), extrapolated for x = 0.48 (Figs. 1-3).
**What standard practice requires.** Fields demonstrably above Hc2, with the sweeps shown and the field dependence of the normal state assessed [C-016].
**Assessment.** Sound at x = 0.05 (Fig. 1a shows clean saturation; good practice). Gap elsewhere: sweeps are in the missing SI; Hc2 of 46-48 T [C-007] leaves a small margin at 52-55 T; MR at 20 K is -5 to -8 % at x = 0.70, 0.80. Eddy-current heating and pulsed-field thermometry are not discussed.
**Claims affected.** A-01, A-02, C-05.
**What would close it.** Sweeps for each x, ρ(T) at two fields, a pulse-duration check.

## Topic 2: Exponent and crossover analysis

**What the paper does.** T2 from ρ vs T², T* and T1 from dρ/dT; raw dρ/dT curves shown above Tc.
**What standard practice requires.** Stated criteria, fit windows and exponent uncertainties [C-016].
**Assessment.** Partly sound: derivatives are shown for x < xc, which lets a reader check the plateaus. Gaps: no criteria for T2, T*, T1 or their error bars; no dρ/dT or fitted exponent for x > xc. A refit of the Fig. 3 vector points gives exponents 0.74 [0.2, 1.3] (x = 0.52, to 8 K) and about 0.8-0.9 (x = 0.70, 0.80, to 4-6.5 K): T² is excluded, exactly linear is compatible but weakly constrained.
**Claims affected.** B-04, C-01, C-03, C-04.
**What would close it.** Exponent with interval for each composition and a stated window.

## Topic 3: Samples and growth method

**What the paper does.** CVT for x ≤ 0.48 (x from XRD), annealed Bridgman for x ≥ 0.52 (nominal x) (p. 14).
**What standard practice requires.** A comparison that separates the claimed composition effect from preparation; this is a matter of logic (P-6).
**Assessment.** Gap: the two regimes compared are two preparation routes, with no bridging composition; number of crystals per x is not stated.
**Claims affected.** A-03, C-05, C-06, E-07.
**What would close it.** CVT and Bridgman crystals at equal x.

## Topic 4: Coefficients and uncertainties

**What the paper does.** A0, A2, A1□ with error bars (Fig. 4b); A1□ = A1/d.
**What standard practice requires.** Uncertainty origin and geometry-factor error stated (P-10, P-11).
**Assessment.** Sound internally: A1 at x = 0.52, 0.70 and 0.80 recomputed from the Fig. 3 line slopes and c ≈ 6 Å reproduce Fig. 4b within about 10 %. Gap: error-bar meaning, d and geometry-factor uncertainty unstated; x = 0 and x = 0.96 points have no stated source.
**Claims affected.** F-01, F-02.
**What would close it.** A table of values with uncertainties and sources.

## Topic 5: Planckian estimate

**What the paper does.** A1□ = (h/2e²)/ΣTF with TF from ARPES.
**What standard practice requires.** The relation with α and TF from stated carrier parameters [C-017].
**Assessment.** The formula is the parallel-channel form of the standard relation. Gap: TF inputs are unavailable; sheet resistance of about 5.5 kΩ per layer (A0 = 0.33 mΩ cm) puts the Te-rich crystals close to the incoherent limit.
**Claims affected.** F-03, F-04.
**What would close it.** The TF table, optical Drude weight.

## Topic 6: Availability

**What the paper does.** Data on request; no code; Supplementary Information referred to six times but not on the arXiv listing.
**Assessment.** Gap: most compositions, all sweeps, the TF values and both models are unavailable.
**Claims affected.** C-04, E-08, F-04.
**What would close it.** Posting the SI and data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Reproducible analysis | departs | Topic 2 |
| P-3 | Agreement across sections | departs | claims B-04, B-07, D-03 |
| P-4 | Derived numbers reproduce | complies | Topic 4; claim F-02 |
| P-5 | Figures show what's said | departs | claims C-02, E-03, F-03 |
| P-6 | Growth-method control | departs | Topic 3; claim A-03 |
| P-7 | Alternatives tested | departs | claims D-06, E-05 |
| P-8 | Crystals per composition | departs | Topic 3 |
| P-9 | Fit windows and criteria | departs | Topic 2 |
| P-10 | Uncertainties and origin | not enough detail to tell | Topic 4 |
| P-11 | Geometry and thermometry errors | departs | Topics 1, 4 |
| P-12 | Raw sweeps shown | departs | Topic 1; claim A-01 |
| P-13 | Tier-3 evidence strength | departs | claims C-05, D-06, E-05 |
| P-14 | Abstract matched to results | departs | claims C-05, E-06, G-03 |
| P-15 | Margin above Hc2 | not enough detail to tell | Topic 1 |
| P-16 | Exponent over wide window | departs | Topic 2 |
| P-17 | MR does not alter T dependence | not enough detail to tell | claim A-02 |
| P-18 | TF values and Drude validity | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
