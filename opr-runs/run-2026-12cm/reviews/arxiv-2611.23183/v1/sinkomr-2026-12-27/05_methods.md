# Phase 5: Methods deep-dive

## Topic 1: Specimens and tensile testing
**What the paper does.** Flat specimens with a 2×2×3 mm gauge, two strain rates, RT to 900 °C (Sec. 2). FEM of strain distribution (Appendix A).
**What standard practice requires.** Replicates, stated uncertainty, rate-jump or multi-rate tests for n and m.
**Assessment.** Sound in showing engineering and true curves for many conditions. Gap: replicate number not stated; a 3 mm gauge makes elongation sensitive to deformation outside the gauge.
**Claims affected.** B-02, B-04, B-11, C-01.
**What would close it.** At least three specimens per condition and three rates per temperature.

## Topic 2: Creep analysis
**What the paper does.** n from two rates at 800-900 °C; Q from slopes in Fig. 28; d* from Eq. (4).
**What standard practice requires.** n and Q determined in one regime with uncertainties [C-004, unverified].
**Assessment.** Gap. The Fig. 28 ordinate is labelled ln(σ)/n but its values (23-48) correspond to n·ln(σ); the fitted slopes are consistent with Q in kTm only under the latter reading. The N = 3, 450 °C fit includes about 450 and 900 °C. n at 800-900 °C is applied to 600-750 °C. d* uses a boundary energy chosen to match.
**Claims affected.** C-01, C-03, C-04, C-07.
**What would close it.** A table of σ, T, rate and n per series, with Q uncertainties.

## Topic 3: DLEPR and boiling tests
**What the paper does.** K = Sr/Sa by GOST 9.914-91; Zone I serves as an internal control; GOST 6032 as a check.
**What standard practice requires.** Replicates, reproducible baselines, micrographs showing where attack occurred [C-003, unverified].
**Assessment.** Sound: Zone I and Zone II of one specimen are compared, which controls for thermal history. Gap: Zone I baselines differ from [35] by 14-100 times; a ratio of charges does not scale with uniform surface area; boiling-test results are shown for one condition.
**Claims affected.** E-01, E-06, E-09, E-10, E-11.
**What would close it.** Replicates, post-test micrographs, a reconciliation with [35].

## Topic 4: Phase and heterogeneity characterisation
**What the paper does.** XRD for α'-martensite, TEM for particles, optical and SEM imaging of bands.
**What standard practice requires.** Diffraction or composition for phase identity; a numerical heterogeneity measure.
**Assessment.** Sound for sub-micrometre structure and recrystallization imaging. Gap: σ-phase not demonstrated and not looked for after deformation; no heterogeneity metric.
**Claims affected.** A-04, A-06, B-10, E-11, E-12.
**What would close it.** Diffraction on particles in deformed zones; EBSD maps.

## Topic 5: Internal consistency and data availability
**What the paper does.** Reports the same quantities in text, tables, figures, abstract and conclusions. "Data will be available on the request."
**Assessment.** Gap. Several statements disagree: Q against ECAP temperature, flow stress against ECAP temperature, hardness after SP, tested strain rates, Fig. 24 against Table 2, line labels in Fig. 13. The text on p. 13 gives CG Zone II HV as 3.3 GPa against 3.65-3.7 in Table 2.
**Claims affected.** B-08, C-02, C-05, D-01, D-02, E-07.
**What would close it.** One data table per quantity, deposited openly.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | replicates and uncertainties | departs | Topic 1; B-11 |
| P-2 | data availability | departs | Topic 5 |
| P-3 | internal consistency | departs | Topic 5 |
| P-4 | controls | complies | Zone I and CG; Topic 3 |
| P-5 | processing described | not enough detail to tell | Topics 2, 3 |
| P-6 | evidence proportion | departs | A-04, B-10, E-11 |
| P-7 | alternatives tested | departs | B-13, E-11 |
| P-8 | values beyond limits | complies | no value found beyond a physical limit |
| P-9 | superplasticity criteria | departs | B-02 |
| P-10 | multi-rate n | departs | C-01 |
| P-11 | Q regime and uncertainty | departs | C-03 |
| P-12 | phase identification | departs | A-04 |
| P-13 | composition against grade | not enough detail to tell | A-01 |
| P-14 | heterogeneity measure | departs | A-06 |
| P-15 | DLEPR replication, baseline | departs | E-06 |
| P-16 | intergranular attack shown | departs | E-10 |

## Effect on verdicts
No verdict changed.
