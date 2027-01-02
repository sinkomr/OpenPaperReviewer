# Phase 5: Methods deep-dive

## Topic 1: photon energy and kz

**What the paper does.** Assigns 75/85/95 eV to Γ/A/Γ (Fig. 2) with no V0, c or work function.
**What standard practice requires.** k_perp from the free-electron final state with a stated V0, checked against the measured periodicity [C-004].
**Assessment.** Gap. Estimate: sqrt(2m(E_kin + V0))/ħ with E_kin = hν − 4.5 eV, V0 = 15 eV, c = 8.32 Å gives k_perp c/2π = 6.27, 6.63, 6.97 at 75, 85, 95 eV. Differences 0.36 and 0.70 of a period instead of 0.5 and 1.0. Over V0 = 10–20 eV and c = 7.8–8.32 Å: 0.33–0.37 and 0.64–0.71. Absolute values depend on V0; differences hardly do. The data to fit V0 exist (Figs. S1–S2).
**Claims affected.** B-03, B-04, B-05, B-07.
**What would close it.** A kz map with fitted V0.

## Topic 2: overlays and energy alignment

**What the paper does.** Overlays bulk and slab bands on one half of each spectrum.
**What standard practice requires.** Stated energy alignment and k path; peak positions compared.
**Assessment.** Gap. Fig. 2 bands are Fig. 1 bands raised by 0.22 eV, unstated; Fig. S4 appears unshifted relative to Fig. 4 by the same amount. Γ–M and Γ–M′ curves differ where symmetry forbids it. Overlaying theory on half the data hides the data there; mirroring the curves onto the other half shows a mismatch along Γ–M and, along Γ–K in LV, a branch outside the projected continuum that a slab band follows.
**Claims affected.** B-05, B-06, D-02.
**What would close it.** MDC/EDC peak positions plotted with the bands, shift stated.

## Topic 3: slab calculation

**What the paper does.** 24 "atomic layers", 12 Å vacuum, surface states chosen by probability density.
**What standard practice requires.** Termination, relaxation, k sampling, thickness convergence and selection threshold stated (unverified judgement).
**Assessment.** Gap. None is stated; the layer count matches Fig. S3 only under an unstated way of counting layers; the faces appear inequivalent. The exchange–correlation functional is not named, and for this family it decides inverted versus trivial order [C-006].
**Claims affected.** D-02, D-03, D-07, D-08.
**What would close it.** Input files and coordinates.

## Topic 4: ARPES acquisition and polarization

**What the paper does.** 20 K cleave, LH and LV, many photon energies.
**What standard practice requires.** Parity arguments tied to a mirror plane [C-005].
**Assessment.** Sound in acquisition: a cold cleave, two polarizations and a nine-energy series along two directions, shown in the supplement, are a good data set. Gap in analysis: no EDC/MDC, no resolution check, no cleave count, no mirror-parity argument.
**Claims affected.** B-02, B-08, D-05.
**What would close it.** Fitted peaks and a stated geometry.

## Topic 5: consistency, labels and availability

**What the paper does.** Text, five figures' worth of panels and a supplement.
**What standard practice requires.** One statement per quantity, correct labels, data statement.
**Assessment.** Gap. "Non-trivial" (abstract) against "topologically trivial" (p.2, p.5). The lower-left 95 eV panel of Fig. 2 is labelled LV but sits in the LH column; one k_AL axis label is broken; the 85 eV LH label is cut off. The dichroism is given as "2×LH−LV" with the factor unexplained. No data or code availability statement. Number of crystals and cleaves not given.
**Claims affected.** A-03, B-01.
**What would close it.** Corrected labels, a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 5 |
| P-2 | calculation and analysis detail | departs | Topic 3 |
| P-3 | uncertainties on k, E | departs | Topic 2 |
| P-4 | energy and kz calibration | departs | Topic 1; B-02 |
| P-5 | surface versus bulk control | departs | D-01 |
| P-6 | alternatives tested | departs | D-01, C-01 |
| P-7 | processing and shifts stated | departs | Topic 2 |
| P-8 | quantitative peak analysis | departs | B-07, D-01 |
| P-9 | independent evidence | departs | D-01 |
| P-10 | conclusions matched to results | departs | E-03 |
| P-11 | internal consistency | departs | A-03, Topic 5 |
| P-12 | figure labels | departs | Topic 5 |
| P-13 | sample and cleave count | departs | Topic 5 |
| P-14 | kz consistency | departs | Topic 1 |
| P-15 | mirror-parity analysis | departs | D-05 |
| P-16 | crossing count on gapped path | departs | D-07 |
| P-17 | slab termination | departs | Topic 3 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed D-01 and D-02 and several severities (07_verification.md).
