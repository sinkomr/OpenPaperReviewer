# Phase 5: Methods deep-dive

## Topic 1: Third-harmonic lock-in measurement

**What the paper does.** 177.77 Hz lock-in, harmonics read directly (p.2). Phase, rms or peak convention and sign are not stated; Fig. 3(c) has the opposite sign to Figs. 1 and 2.

**What standard practice requires.** Stated phase and amplitude convention, and consistency with the first harmonic of the same I–V [C-002].

**Assessment.** Gap in reporting. The signal itself is sound: assuming an instantaneous odd v(i), inverting Fig. 1(c) predicts Figs. 1(d) and 3(c) within about 15% from 1.5 to 10 µA with no free parameter (at 1 µA it gives 11 µV against 12–14 µV).

Derivation: for i = I0 sin ωt, the fundamental is V1(I0) = (4/π)∫0^{π/2} v(I0 sin θ) sin θ dθ and the third-harmonic coefficient is b3(I0) = (4/π)∫0^{π/2} v(I0 sin θ) sin 3θ dθ. v(i) (81-knot piecewise linear, lightly smoothed) was solved from V1 (residual 0.5 µV) and inserted in b3; the result is −b3, compared in figures/harmonic_consistency.png. The result does not change with the smoothing weight over 0.01–0.2 (below 2% above 2 µA).

**Claims affected.** B-01, F-02, F-07.

**What would close it.** Publish X and Y components, the convention, and V1ω and V3ω from one sweep.

## Topic 2: Consistency between data sets

**What the paper does.** Shows 0.25 K, zero-field V3ω(I) in Figs. 1(d), 2(a), 3(c)/(d) and α(I) in Figs. 2(c), 4(c).

**What standard practice requires.** One value per quantity under one condition, or a stated reason for a difference.

**Assessment.** Gap. Two families: Figs. 1(d), 3 give V3ω = 68 µV at 2 µA; Figs. 2, 4 give 24 µV (factor 2.8), while both agree above 5 µA. Only the first family matches the 1f curve of Fig. 1(c). Temperature or gate settings of Figs. 1(c),(d) are not stated, so a difference of conditions cannot be excluded.

**Claims affected.** C-01, C-03, C-04, D-07, E-04.

**What would close it.** Raw sweeps with conditions, and a replot of Fig. 2 from them.

## Topic 3: Power-law and coefficient extraction

**What the paper does.** V3ω against I³ (Fig. 2(b)), α = V3ω/I³ (Fig. 2(c)), α* and I* from cubic fits (SM Fig. S6).

**What standard practice requires.** A log–log exponent over a range, V3ω much smaller than V1ω, fit residuals [C-002].

**Assessment.** Gap. The local exponent runs from 4.5 to 1.7 (Fig. 2(a), 0.25 K, 1.5–4 µA). V3ω/V1ω is 0.1–0.26 at 1–5 µA (Fig. 1), so a third-order expansion σE + σ3E³ is not a controlled description there.

**Claims affected.** C-01 to C-06, D-07, E-04, E-06.

**What would close it.** Low-current data on log axes; a regime with V3ω/V1ω ≪ 1.

## Topic 4: Controls and alternatives

**What the paper does.** Frequency check and Joule-heating analysis in the supplement; no control in the main text.

**What standard practice requires.** A null measurement and tests of heating, contacts and critical-current breakdown [C-006].

**Assessment.** Gap (cannot be fully judged without the supplement). The sign-reversed normal-state signal in Fig. 3(c) is not discussed.

**Claims affected.** D-05, D-08, F-02, F-06.

**What would close it.** Pulsed I–V, contact permutation, a normal-state background subtraction.

## Topic 5: R(T) normalization and gate analysis

**What the paper does.** R/R0 "normalized to its value at 4 K"; T* from SM Fig. S8.

**What standard practice requires.** Curves that equal 1 at the normalization point; an onset criterion with uncertainty.

**Assessment.** Gap. Fig. 4(a) curves are 0.957–1.033 at 4 K; the labelled T* = 2 K is their crossing point. The midpoint moves up with VBG, opposite to the stated trend. R/R0 at 0.25 K differs between Fig. 1(b) (0.013) and Figs. 3(a), 4(a) (0.033).

**Claims affected.** E-01, E-07, A-04.

**What would close it.** R(T) in ohms for each gate voltage.

## Topic 6: Replication and availability

**What the paper does.** Device A in the main text, device B in the supplement; no data or code statement.

**What standard practice requires.** Data or a stated reason; replication shown.

**Assessment.** Gap. The supplement is cited as "[URL]" and was not available.

**Claims affected.** A-02, A-05, B-06, C-07, D-04, F-03, F-06, F-08.

**What would close it.** Post the supplement and source data with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code availability | departs | Topic 6 |
| P-2 | uncertainties on derived values | departs | C-04, E-01, E-06 |
| P-3 | lock-in phase and sign | departs | Topic 1 |
| P-4 | control or null | not enough detail to tell | Topic 4 |
| P-5 | alternatives tested by measurement | not enough detail to tell | F-02, F-06 |
| P-6 | fits and normalization | departs | Topics 3, 5 |
| P-7 | evidence proportionate | departs | F-02, B-05 |
| P-8 | conclusions match results | departs | F-03, F-08 |
| P-9 | cross-figure consistency | departs | Topic 2 |
| P-10 | derived numbers recompute | departs | A-04, D-01, D-02 |
| P-11 | number of devices | not enough detail to tell | A-05 |
| P-12 | 3f consistent with 1f | complies for Figs. 1, 3; departs for Fig. 2 | Topics 1, 2 |
| P-13 | cubic law over a range | departs | Topic 3, C-01 |
| P-14 | self-heating excluded | not enough detail to tell | F-06 |
| P-15 | inhomogeneity and vortex separated | departs | F-02 |
| P-16 | theory range and prior work | departs | F-03 |

## Effect on verdicts

No verdict changed.
