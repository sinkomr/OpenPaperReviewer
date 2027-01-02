# Phase 5: Methods

## Topic 1: CMP planarisation and its characterisation

**What the paper does.** Recipe (p.3-4), thickness and removal-rate profiles (Figs. 6, 7), one SEM of a planarised line (Fig. 4).

**What standard practice requires.** A defined non-uniformity metric and planarity on the structures at the production recipe (unverified judgement).

**Assessment.** Gap: recipe parameters are given in useful detail; WIWNU is undefined, Figs. 6-7 do not correspond to 70 s, and no step-height or roughness data exist.

**Claims affected.** A-01, A-03, A-04, A-05.

**What would close it.** Formula, polish times, AFM/profilometer traces.

## Topic 2: Junction characterisation and Ic determination

**What the paper does.** Filtered, shielded four-wire IV at 4.2 K; Ic = κIgap; Rsg at 2 mV (section 3).

**What standard practice requires.** The same quantities with κ stated and its determination shown, as in the group's earlier work [C-001].

**Assessment.** Sound measurement circuit; gap in analysis: κ, Vgap definition and RN fit range are not stated, and IcRN is not independent of RN.

**Claims affected.** C-02, C-04, D-07, F-07, D-01.

**What would close it.** κ with switching-current data per wafer.

## Topic 3: Area correction and fitting

**What the paper does.** A = (wN + Δw)², Δw chosen so lines pass through the origin; separate inner/outer fits (4.1).

**What standard practice requires.** A joint fit of ρN and Δw with covariance; [C-001] fits the same form.

**Assessment.** Gap. Errors of ±2-4% omit a Δw-ρ correlation of 0.96-0.99; a joint refit of the deposited wafer A data [C-004] gives about 10-20%. jc x ρN does not reproduce Vc on wafer A; Ic and RN corrections differ.

**Claims affected.** D-01 to D-06.

**What would close it.** Joint fit of Ic and RN with one Δw per region, plus SEM widths.

## Topic 4: Statistics, yield and selection

**What the paper does.** Histograms with Gaussian fits (Figs. 14, 15, 19, 20); yield quoted as a percentage.

**What standard practice requires.** Counts of fabricated, tested and passing devices with a criterion; summaries covering the whole distribution.

**Assessment.** Gap: no denominators or criterion; Gaussians describe the main peak only (Fig. 19). Exclusion of 1 µm from wafer A fits is disclosed.

**Claims affected.** B-01, B-03, F-04, G-01.

**What would close it.** A yield table by wafer, chip and width.

## Topic 5: CMP-free control

**What the paper does.** Compares with the earlier batch of [10].

**What standard practice requires.** A split-wafer or same-run control for claims that a step does or does not degrade the barrier.

**Assessment.** Gap: jc, run and possibly κ differ; only some figures of merit are compared.

**Claims affected.** B-02, D-07, D-09, D-10, E-02.

**What would close it.** One trilayer split into CMP and lift-off halves.

## Topic 6: Fraunhofer analysis

**What the paper does.** One 3 µm junction, hand-chosen raised-cosine profile, λ from tB = 2λ + dAl.

**What standard practice requires.** Magnetic thickness with finite electrode thickness [C-003]; the junction's actual width.

**Assessment.** The pattern is good data; the λ extraction is not reliable, and the profile is not shown to be unique.

**Claims affected.** E-01, E-02, E-03.

**What would close it.** Refit with the tanh formula and measured width.

## Topic 7: Data availability and consistency of the deposit

**What the paper does.** v1: data on request. The published version links an open deposit [C-004].

**What standard practice requires.** Open data with the calibration constants needed to use them.

**Assessment.** The deposit is a strength and reproduces Figs. 11, 14 and the histogram counts. It does not state the voltage gain, and its single resistor value of 1094 Ω does not reproduce Figs. 17-18 for about 30 of 38 wafer B files (they need about 100 Ω; inferred from recomputed RN being 10-11 times Fig. 18).

**Claims affected.** F-02 (note only).

**What would close it.** Per-file sense resistor and gain in the deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs (v1); deposit later | Topic 7 |
| P-2 | Correlated, propagated uncertainties | departs | D-01, D-04; Topic 3 |
| P-3 | Calibrations and constants stated | departs | C-02; Topic 2 |
| P-4 | CMP-free control | departs | Topic 5 |
| P-5 | Alternatives for CMP harmlessness | departs | D-03 |
| P-6 | Fit and correction robustness | departs | Topic 3 |
| P-7 | Conclusions match results | departs | G-01, G-04 |
| P-8 | Values against established limits | departs | D-07, D-11 |
| P-9 | Internal consistency of numbers | departs | B-06, D-03, D-04, D-06 |
| P-10 | Sample numbers and exclusions | departs | B-01; Topic 4 |
| P-11 | Summaries cover distributions | departs | F-04 |
| P-12 | WIWNU definition | departs | A-03 |
| P-13 | Planarisation at production recipe | departs | A-01, A-04 |
| P-14 | Figures of merit against baseline | departs | D-07 |
| P-15 | Joint ρN, Δw fit | departs | D-01, D-04 |
| P-16 | Independent Ic | departs | C-04, F-07 |
| P-17 | Yield as working/tested | departs | B-01 |
| P-18 | Finite-thickness magnetic thickness | departs | E-03 |
| P-19 | Profile uniqueness | departs | E-01 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
