# Phase 5: Methods deep-dive

## Topic 1: Raman acquisition, calibration and sampling

**What the paper does.** 785 nm, 10.5 W/cm², Si line checked before and after each series; calibration, drift and sample temperature not in the errors (Sec. 2.3). Spatial sampling differs greatly between configurations (single point for II, III; line or map for I, IV, V).

**What standard practice requires.** Calibration uncertainty stated when peak positions are compared between samples; a laser-power check for heating.

**Assessment.** Gap for between-sample comparisons of ~1 cm^-1; slopes within one series are much less affected. Low power density makes heating unlikely to matter, but it is not tested.

**Claims affected.** C-01, C-02.

**What would close it.** Calibration repeatability and a power series at one temperature on Au and RO.

## Topic 2: Spectral processing and fitting

**What the paper does.** Spike removal, ALS baseline, weighted multi-Lorentzian fits, residual bootstrap (Sec. 2.4, S1-S3). Raw and processed spectra are shown. III: 8 of 28 acquisitions and the fits at four temperatures were rejected "after fit review", with no criterion; RBLM refitted locally for III only.

**What standard practice requires.** Fixed exclusion rules; features robust to line-shape and baseline choices.

**Assessment.** Well documented steps (sound). Gaps: exclusion rule for III; G line shape in II is asymmetric at low T (Fig. S7) and fitted by one Lorentzian; III G intercept from four points over 30 K gives ω0 = 1594.52 although no III G point exceeds about 1593.2.

**Claims affected.** A-03, C-04, D-01, D-02.

**What would close it.** State the rejection criterion; two-component G fit; fit ω0 and the slope from the whole series.

## Topic 3: Thermal-expansion inputs

**What the paper does.** Au from lattice data; bulk sapphire for the RO surface; a calculated axial CNT curve for the ribbon; bulk Au also for Au/mica (S5). The approximations are stated and not propagated.

**What standard practice requires.** The in-plane strain of a film much thinner than its substrate is set by the substrate [C-008].

**Assessment.** Gap. Recomputed integrals, 80-290 K: Au 2.75e-3, sapphire 7.59e-4, CNT 1.81e-4, Si 2.23e-4 [C-003]. Au-CNT / RO-CNT is 4.45 with sapphire and about 61 with Si. With a graphene-like negative ribbon expansion (illustrative constant -4e-6 /K; graphene is about -8e-6 /K at room temperature [C-002]) the ratios are about 2.2 (sapphire) and 3.4 (Si). The 40 nm Al2O3 and metal sit on a Si-based stack; the wafer thickness is not stated. Graphene literature has used the surface dielectric's own expansion (SiO2 [C-002], SiN [C-001]), so this is a point of mechanics more than of common practice. The CNT source could not be read [C-010].

**Claims affected.** B-02 (survives in direction), B-03, B-05, B-06.

**What would close it.** Recompute with wafer and mica expansion; show the sensitivity to the ribbon curve.

## Topic 4: The frequency decomposition

**What the paper does.** ω0 fixed by extrapolation; strain term plus one Klemens term with daughters at ω0/2 (Sec. 2.5).

**What standard practice requires.** An anharmonic model that includes the processes that shift the mode; parameters constrained by data. For graphene's G mode four-phonon terms dominate the anharmonic shift [C-004].

**Assessment.** Gap. The Klemens term is almost constant below 300 K for D and G, so A3 acts as a free offset that absorbs the error of ω0, and γ takes the whole slope. The fit reproduces Table S3 exactly, so this follows from the model, not from an arithmetic slip. γ∥ standard errors exclude ω0 and TEC uncertainty (stated).

**Claims affected.** B-04.

**What would close it.** Intrinsic reference measurement or calculation; refit with alternative anharmonic forms.

## Topic 5: Replication and controls

**What the paper does.** One film per configuration; one full thermal cycle for II; the same-film III to IV transfer.

**What standard practice requires.** Independent films for between-configuration claims.

**Assessment.** The III to IV control is a strength, and the II cycle shows path variation. Coverage and alignment comparisons have no replicates, and alignment is never isolated.

**Claims affected.** C-01, C-02, E-01.

**What would close it.** Replicate films at each coverage.

## Topic 6: Availability

**What the paper does.** Zenodo data and a tagged GitHub release are cited (p.10).

**Assessment.** Sound as stated. Neither could be fetched from this environment, so their contents are unchecked.

**Claims affected.** none.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code deposited | complies | Topic 6 (contents unchecked) |
| P-2 | Uncertainties on quantities | departs (none on slopes) | B-01 |
| P-3 | Propagation into derived values | departs, stated | Topic 4 |
| P-4 | Calibration between samples | departs, stated | Topic 1 |
| P-5 | Same-film control | complies | B-01 |
| P-6 | Alternatives tested | departs | B-07, E-01 |
| P-7 | Processing described and robust | not enough detail to tell (robustness) | Topic 2 |
| P-8 | Evidence proportional | departs in places | E-01 |
| P-9 | Internal consistency | departs (III G range) | A-03 |
| P-10 | Numbers recomputable | complies | B-09, A-05, Topic 4 |
| P-11 | Sample numbers, exclusions | departs | Topic 2, 5 |
| P-12 | Laser heating | not enough detail to tell | Topic 1 |
| P-13 | Substrate expansion | departs | Topic 3 |
| P-14 | Anharmonic processes covered | departs | Topic 4 |
| P-15 | Parameters constrained by data | departs | Topic 4, C-04 |
| P-16 | Line-shape test of widths | departs | D-01 |

## Effect on verdicts

No verdict changed.
