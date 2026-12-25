# Phase 5: Methods deep-dive

## Topic 1: TDTR

**What the paper does.** Two-tint and two-color TDTR; spot radii 13.9, 12.4, 6, 9 µm; several frequencies; Al removed and redeposited (p. 10-11, Fig. 3).

**What standard practice requires.** Sensitivity analysis, input parameters and an error budget, especially for high-κ substrates (the tutorial [C-013] treats sensitivity analysis and uncertainty estimation as part of the method).

**Assessment.** Sound on internal controls (frequency, spot, interface, re-coating). Gap: no decay fits, inputs, sensitivity or error-bar definition.

**Claims affected.** B-05, B-06.

**What would close it.** Fits, inputs and an uncertainty budget.

## Topic 2: PL quantification

**What the paper does.** NV0 peak over Raman peak at 405 nm, one ratio per sample (p. 8).

**What standard practice requires.** A concentration standard or absorption measurement and a charge-state correction; ref. 29 used a standard [C-006].

**Assessment.** Gap.

**Claims affected.** A-07, C-09.

**What would close it.** Calibrated NV0 and NV- concentrations.

## Topic 3: SIMS

**What the paper does.** Depth profiles of 13C and N (Fig. 2e); H, B, Si, O in the missing Fig. S2.

**What standard practice requires.** Standards, detection limits, mass resolution (unverified judgement).

**Assessment.** Gap for B1 levels; B14 values usable.

**Claims affected.** A-04, A-05.

**What would close it.** Blank levels and standards.

## Topic 4: Callaway modelling

**What the paper does.** Baseline fitted to natural diamond and B1; B14 predicted with SIMS inputs and four vacancy strengths (p. 12-18).

**What standard practice requires.** Show parameters, fit ranges and reference fits; check defect strength against independent data such as irradiation studies [C-003] (whose vacancy numbers are calculated, not measured).

**Assessment.** The point-defect arithmetic is sound: a recomputation of Eq. 3 (V0 = 5.67e-30 m3, v = 13.3 km/s) gives Apd = 1.82, 3.92, 9.77, 4.05 e-3 for Models I-IV against about 1.8, 3.9, 9.6, 4.0 in Fig. 3c. Gaps: baseline unseen; vacancy number unmeasured; only cV S^2 is constrained.

**Claims affected.** C-01, C-04, C-06, C-08, D-01.

**What would close it.** Supplementary fits; measured vacancy content.

## Topic 5: Sample design

**What the paper does.** Two commercial crystals that differ in 13C (3e-6 against 3.6e-3), N and colour.

**What standard practice requires.** A comparison that varies the attributed cause alone.

**Assessment.** Gap.

**Claims affected.** D-01, D-02.

**What would close it.** One crystal measured before and after irradiation and annealing, or a dose series.

## Topic 6: Data and code availability

**What the paper does.** Data on request; no code.

**What standard practice requires.** Deposited data and model code.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** A repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 6 |
| P-2 | uncertainties stated and propagated | departs | Topic 1; A-04, C-07 |
| P-3 | control for attribution | departs | Topic 5; D-02 |
| P-4 | processing described | not enough detail to tell | A-06 |
| P-5 | evidence matches tier 3 | departs | D-01 |
| P-6 | internal consistency | departs | D-03, A-03 |
| P-7 | sample and position counts | departs | Topic 5 |
| P-8 | TDTR error budget | departs | Topic 1 |
| P-9 | PL calibration | departs | Topic 2 |
| P-10 | SIMS standards and limits | not enough detail to tell | Topic 3 |
| P-11 | model fits shown | not enough detail to tell | Topic 4; C-01 |
| P-12 | vacancy strength against independent data | departs | Topic 4; C-04, C-06 |

## Effect on verdicts

No verdict changed.
