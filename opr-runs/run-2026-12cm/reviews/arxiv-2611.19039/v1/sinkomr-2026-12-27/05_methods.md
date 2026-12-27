# Phase 5: Methods deep-dive

## Topic 1: Crystals and composition

**What the paper does.** Czochralski growth, anneal, Laue, powder XRD, EDS (p. 11; Ext. Data Figs. 2, 3).

**What standard practice requires.** Phase, composition and order checks on the measured specimen.

**Assessment.** Sound for phase and orientation. Gap: the EDS deficiency is used to set EF without any calculation and with the wrong direction of shift [C-003]; order and antisites are not quantified.

**Claims affected.** C-04, C-05.

**What would close it.** Rietveld refinement of site order; wet-chemical or WDS composition; defect-resolved DFT.

## Topic 2: Nernst and Hall transport

**What the paper does.** Heater and two type-E thermocouples in a PPMS, off-on-off voltage reading (p. 11).

**What standard practice requires.** Sample and contact geometry, ΔT, antisymmetrization, uncertainties.

**Assessment.** The background-subtraction sequence and field loops are sound practice. Gap: geometry, ΔT, symmetrization, Hall procedure and uncertainties are absent; the number of specimens is not stated.

**Claims affected.** D-01 to D-06.

**What would close it.** Those disclosures and a second crystal.

## Topic 3: Conversion to αxy

**What the paper does.** αxy = Sxy/ρxx - ρxy Sxx/ρxx² (Fig. 3c).

**Assessment.** Sound: the reviewer recovered the signs and, within about 30%, the sizes from the plotted data. The two terms are comparable, which matters for the mechanism argument.

**Claims affected.** D-04 (supported), D-07.

**What would close it.** Tabulated ρ and S values.

## Topic 4: Berry-curvature calculations

**What the paper does.** PBE+U, SOC, Wannier interpolation; AHC on 71³ mesh; rigid EF shift (p. 11).

**Assessment.** Gap: no convergence test for a structure that varies over a few meV; the finite-temperature method (fixed or solved µ) is not stated; Ext. Data Figs. 5 and 6 have opposite signs; S5 local integrals do not converge (65.8, 84.6, 105.4%); S5 writes the occupation as Θ(εnk − µ), reversed; Fig. 4 panel energies differ from the caption by 0.3 meV.

**Claims affected.** E-01 to E-11.

**What would close it.** Mesh convergence, µ(T), one sign convention, an overlay of calculation and data.

## Topic 5: Screening and classifier

**What the paper does.** Database intersection, flags, XGBoost magnetic classifier, manual curation (S1-S3, Tables S1-S3).

**Assessment.** The classifier metrics and funnel counts are reported in detail, which is sound. Gaps: the split is random by material ID, so near-duplicate compositions can cross sets; S2 says model selection used training, test and validation sets while Methods says validation only; no transport property is computed; the 249 are not listed.

**Claims affected.** B-01, B-02, B-03.

**What would close it.** A grouped split, the list, and computed αxy(T).

## Topic 6: Device estimate

**What the paper does.** Series sum and matched-load power for hypothetical films (Ext. Data Fig. 7, Table I).

**Assessment.** Arithmetic sound. Inputs are not measured and no thermal budget is given.

**Claims affected.** F-01 to F-03.

**What would close it.** A thermal model with substrate and contact resistances, or a built module.

## Topic 7: Availability

**Assessment.** Gap: no data or code statement.

**Claims affected.** none in verdict.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 7 |
| P-2 | analysis repeatable | departs | Topics 2, 4 |
| P-3 | uncertainties given | departs | Topic 2 |
| P-4 | calibration described | departs | Topic 2 |
| P-5 | raw voltages, antisymmetrization | not enough detail to tell | Topic 2 |
| P-6 | robustness to processing choices | not enough detail to tell | E-01 |
| P-7 | values consistent everywhere | departs | F-01, D-03 |
| P-8 | numbers recomputable | departs | E-03, D-04 |
| P-9 | figures match text | departs | E-03, E-09 |
| P-10 | control or null | departs | A-04 |
| P-11 | alternatives tested | departs | D-07, E-11 |
| P-12 | specimen number | departs | Topic 2 |
| P-13 | evidence in proportion | departs | A-03 |
| P-14 | conclusions match results | departs | F-02, F-04 |
| P-15 | physically feasible values | departs | F-02 |
| P-16 | Sxy separated from σxy Sxx | complies | D-04 |
| P-17 | intrinsic versus extrinsic | departs | C-05 |
| P-18 | Fermi level independent check | departs | C-04, E-04 |
| P-19 | screened property computed | departs | B-02 |
| P-20 | device inputs and heat flux | departs | F-02 |

## Effect on verdicts

No verdict changed.
