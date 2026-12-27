# Phase 5: Methods

## Topic 1: THz retrieval and time window

**What the paper does.** Fresnel slab inversion, processing 'followed Ref. [67]' (p. 8).

**What standard practice requires.** Window, echo treatment and index stated; the cited procedure chooses between truncation and apodization by case [C-009].

**Assessment.** Gap. The field series shows about 0.2 THz ripples, the temperature series does not (Supp. Figs. 1, 2); c/2nd = 0.19 THz.

**Claims affected.** A-05, B-10, C-03.

**What would close it.** Publish time traces and reprocess both series identically.

## Topic 2: Dynamic range

**What the paper does.** Reports transmittance down to about 1e-4 and mentions a noise floor for one band (161-176 K).

**What standard practice requires.** Absorption values near the noise floor are not reliable (unverified judgement; see [C-010], not opened).

**Assessment.** Gap. No noise floor is shown; the narrow line near 3.2 T may be opaque (C-03 estimate).

**Claims affected.** C-03, C-07.

**What would close it.** Plot |E| against noise at 3.25 T.

## Topic 3: Reproducibility between series

**What the paper does.** Temperature and field series measured and fitted separately.

**What standard practice requires.** The same condition should agree within error.

**Assessment.** Gap. At 1.6 K, 0 T, θ = 0°, ν2 differs by 111 GHz and γ2 by 0.11 THz; mode 1 also differs. θ = 90° at 1.6 K differs from the field map. Relative weights differ (Fig. 3g, 4e).

**Claims affected.** B-03, B-08, B-10, C-02, C-03.

**What would close it.** Repeat scans and a second cooldown, with the history documented.

## Topic 4: Model fitting and selection

**What the paper does.** Three models per parameter, BIC threshold 6, unweighted fits; 95% bands; critical-field fits with alternatives.

**What standard practice requires.** Residuals consistent with independent errors before BIC differences are read as evidence.

**Assessment.** Sound in disclosure: ranges, parameters, bounds, square-lattice check and free-T* test are all given. Gap: residual structure (γ1, A1, A2), points excluded without reasons, unconstrained background parameters, and A2 field fits with χ²ν of 0.11-0.48.

**Claims affected.** B-03, B-05, B-06, C-05, C-06.

**What would close it.** Fits including all points; uncertainty that includes baseline choice.

## Topic 5: Geometry, sample and controls

**What the paper does.** One 298 um crystal, two orientations 90° apart, axes not indexed; mode 1 and θ = 90° serve as internal field controls.

**What standard practice requires.** Principal-axis polarization for anisotropic crystals [C-006]; a second thickness to show a bulk origin.

**Assessment.** Internal controls are sound. Gap: axes unknown and twins present, so the responses are mixtures (the paper says differences are lower bounds); one crystal.

**Claims affected.** D-01, D-03.

**What would close it.** Index the crystal; measure a second, thinner piece.

## Topic 6: Availability

**What the paper does.** States all data are in the article.

**What standard practice requires.** Numerical data deposited.

**Assessment.** Gap (A-06).

**Claims affected.** A-06.

**What would close it.** A repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | A-06; Topic 6 |
| P-2 | Uncertainties with systematics | departs | C-06, C-07 |
| P-3 | Calibration described | not enough detail to tell | Topic 1 |
| P-4 | Null comparison | complies | C-01; Topic 5 |
| P-5 | Alternatives tested | departs | B-05, C-04 |
| P-6 | Processing robust and described | departs | A-05; Topic 1 |
| P-7 | Values agree across figures | departs | B-10; Topic 3 |
| P-8 | Repeats and exclusions disclosed | departs | B-03 |
| P-9 | Time window and echoes | not enough detail to tell | Topic 1 |
| P-10 | Above noise floor | not enough detail to tell | Topic 2 |
| P-11 | Principal axes | departs | Topic 5 |
| P-12 | Bulk origin | departs | D-01; Topic 5 |
| P-13 | Models distinguishable | departs | B-06, C-05; Topic 4 |
| P-14 | Repeat field sweeps | not enough detail to tell | C-02, C-03 |

## Effect on verdicts

No verdict changed in Phase 5. Changes made in verification are logged in 07_verification.md.
