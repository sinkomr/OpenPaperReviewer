# Methods deep-dive

## Topic 1: Transport measurement

**What the paper does.** Four-probe AC Hall bars, 1–27 Hz, T to 50 K, B to 0.35 T (Sec. III).

**What standard practice requires.** State the current and how ρxx and ρxy were separated (symmetrized in B) [C-006].

**Assessment.** Sound measurement, two devices. Gaps: the stated current (1–10 nA) disagrees with the deposit (100 nA); the deposit holds one field polarity and no symmetrization is described; the segment used per sample is not given (the plotted values correspond to W/L = 0.5 for A and 0.2 for B).

**Claims affected.** B-04, D-01.

**What would close it.** State current, segments and field polarities.

## Topic 2: Processing behind Figs. 3 and 5

**What the paper does.** Subtracts ρ(B = 0), then the 10 K value (Fig. 3); subtracts "temperature-independent contributions" from K1, K3 (Fig. 5b).

**What standard practice requires.** The subtracted quantities stated, and exponents that do not depend on them.

**Assessment.** Gap. Fig. 3a temperature colours run opposite to Fig. 2a; text and caption disagree on the sign and colour of the excess in Fig. 3b; Fig. 5b is non-zero at its own reference temperature.

**Claims affected.** C-03, E-02, F-08.

**What would close it.** Replot with stated offsets and fitted exponents.

## Topic 3: Model and fitting

**What the paper does.** Three rates per temperature in a two-band form (Sec. V).

**What standard practice requires.** Correct expressions, residuals, and a comparison model.

**Assessment.** Gap. Eqs. (5), (6) fail the decoupled limit; Eq. (13) labels swapped; momentum relation inverted; no residuals or uncertainties.
Reviewer's check [C-006]: two independent carriers, least squares on ρxx(|B|) and ρxy(|B|), each normalized by its mean; Hall intercept from a linear fit below 0.03 T removed. With n1 + n2 = 3.2×10¹⁵ m⁻²: sample A rms 0.5–1.6% (xx), 0.4–1.4% (xy); sample B 1–6%, 1–3%. At 8 K (A): n1/n = 0.18, µ1 = 14.7, µ2 = 0.46 m²/Vs; at 50 K: 0.08, 3.3, 0.27. With one density split for all T: A 1.6–5%, B 0.8–7%. Values were printed at every fourth temperature column and at 50 K.

**Claims affected.** F-02, F-05, F-06, F-11, F-13, G-02, G-03.

**What would close it.** Publish code; show constrained fits and residuals.

## Topic 4: Temperature laws

**What the paper does.** Reads T² from log-log plots (Figs. 3b, 5b).

**What standard practice requires.** Exponent fitted with the offset free or independently fixed, with uncertainty.

**Assessment.** Zero field: sound result (n = 2.18 ± 0.03 A, 2.23 ± 0.04 B, statistical only) [C-006]. Field part and rates: not established to better than roughly 1–3 (field part) and, for the rates, consistent with constant + T² by eye from Fig. 5a but not fitted.

**Claims affected.** E-01, E-02, F-08.

**What would close it.** Free-exponent fits.

## Topic 5: Controls and alternative mechanisms

**What the paper does.** One density, two devices.

**What standard practice requires.** A condition where the claimed friction is absent; estimates of phonon and redistribution effects.

**Assessment.** Gap.

**Claims affected.** G-03, G-04.

**What would close it.** Density dependence from one-carrier to two-carrier occupation.

## Topic 6: Data availability

**What the paper does.** Zenodo record (Sec. VII).

**What standard practice requires.** Data for the main results, and code.

**Assessment.** Good that raw curves are open [C-006]; sample A above 0.29 T, fit parameters and code are missing.

**Claims affected.** G-05.

**What would close it.** Add them.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code | departs | G-05; Topic 6 |
| P-2 | uncertainties | departs | F-11; Topic 4 |
| P-3 | control or null | departs | G-03; Topic 5 |
| P-4 | ordinary alternatives | departs | G-04; Topic 5 |
| P-5 | processing steps | departs | Topic 2 |
| P-6 | evidence matches claims | departs | G-03 |
| P-7 | internal consistency | departs | B-04, C-03, F-03, F-10 |
| P-8 | number of devices | complies | D-05 |
| P-9 | antisymmetrized Hall ratio | not enough detail to tell | D-01 |
| P-10 | decoupled limit | departs | F-02 |
| P-11 | competing model shown | departs | F-06 |
| P-12 | power-law test | departs | E-02, F-08 |
| P-13 | degeneracy regime | not enough detail to tell | F-09 |

## Effect on verdicts

No verdict changed.
