# Methods deep-dive

## Topic 1: Transport measurements and derived transport quantities

**What the paper does.** Hall-bar rho_xx and rho_yx; single-band n and mu (Fig. 1); Wiedemann-Franz kappa_el (Fig. 2(c)).

**What standard practice requires.** Derived quantities follow from the measured ones: mu = 1/(n e rho) in a single-band analysis [C-009].

**Assessment.** Gap. Fig. 1(f) and the kappa_el curve both correspond to a resistivity 2.3–4.4 times below that of Fig. 1(c) (ratio 2.35 at 2 K, 3.6 at 80 K, 4.2 at 200 K). Antisymmetrization of transverse signals is described and sound.

**Claims affected.** A-10, C-03, D-03, D-04, D-05, C-05 (inset).

**What would close it.** A table of rho, R_H, n, mu per temperature with the specimen identified.

## Topic 2: Samples

**What the paper does.** "Typical" dimensions and growth by reference (p.1); no sample count or labels.

**What standard practice requires.** Say which specimen gave which data and how reproducible the values are.

**Assessment.** Gap. Carrier density (1.3e20) and gamma (90) differ from Ref. 26 (about 1e19, 75) [C-001], and Ref. 28 also reports about 1e19 [C-002]; Ref. 26 reports no lambda anomaly.

**Claims affected.** A-09, C-01, C-06, E-01.

**What would close it.** Specimen list, data on at least one more crystal, and a comparison with Ref. 26.

## Topic 3: Model fits and estimates

**What the paper does.** Hamann fit (Eq. 1), single-band diffusion thermopower (Eqs. 2-3), semiclassical Nernst (Eq. 4), scaling form (Eq. 5).

**What standard practice requires.** Stated inputs that reproduce the curves, fit uncertainties, and the regime of validity [C-008] [C-005].

**Assessment.** Mixed. Sound: the Hamann parameters reproduce the data; S* = -170 uV/K and q/2kF recompute; the paper states the estimates are limiting or order-of-magnitude ones. Gaps: S_N0 matches r = -1/2, not the stated r = 0; l_ph is 2.3 times the stated formula; no uncertainties; the scaling form is weakly tested over 30–80 K.

**Claims affected.** B-06, C-05, D-03, D-04, D-06.

**What would close it.** Corrected inputs, fit uncertainties, and a comparison of functional forms.

## Topic 4: Controls and attribution

**What the paper does.** Compares S at 0 and 9 T; compares with a bare-band estimate; aligns onsets with ARPES and muSR results of others.

**What standard practice requires.** A comparison in which the claimed cause is absent or changed.

**Assessment.** Gap. No control isolates hybridization, phonon drag or multiband effects.

**Claims affected.** B-10, D-02, E-01, E-02.

**What would close it.** Thickness or disorder variation for drag; pressure or substitution for hybridization; a two-band analysis [C-002].

## Topic 5: Thermal measurements and specific heat

**What the paper does.** Steady-state kappa with stated heat-loss and geometry errors; relaxation specific heat.

**What standard practice requires.** Error statement and addenda handling.

**Assessment.** Sound for kappa (errors stated, about 5% and 10%); phonon dominance is robust. Thermopower and Nernst uncertainties and thermometry calibration are not given.

**Claims affected.** C-02, C-04.

**What would close it.** Stated uncertainties on S and S_yx.

## Topic 6: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data for main results in a repository or a statement of why not.

**Assessment.** Gap. It matters here because A-10 and C-03 could be settled from the raw tables.

**Claims affected.** none directly.

**What would close it.** Deposit the numerical data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | Topic 6 |
| P-2 | analysis repeatable | not enough detail to tell | Topic 3 |
| P-3 | uncertainties stated | departs | Topics 3, 5 |
| P-4 | uncertainty propagation | departs | claim C-05 |
| P-5 | calibration described | not enough detail to tell | Topic 5 |
| P-6 | control comparison | departs | Topic 4 |
| P-7 | alternatives tested | departs | claims E-01, D-02 |
| P-8 | processing described | complies | Topic 1 |
| P-9 | robustness to choices | departs | claims A-04, D-06 |
| P-10 | evidence proportionate | departs | claim E-01 |
| P-11 | conclusions match results | departs | claim D-05 |
| P-12 | differences acknowledged | departs | Topic 2 |
| P-13 | same samples everywhere | not enough detail to tell | Topic 2 |
| P-14 | numbers recompute | departs | claims A-10, B-06, C-03, C-05 |
| P-15 | figures match text | departs | claims A-02, B-04 |
| P-16 | sample number stated | departs | Topic 2 |
| P-17 | mobility definition | departs | claim A-10 |
| P-18 | multiband considered | departs | claims A-07, E-01 |
| P-19 | Nernst regime and sign | departs | claims D-01, D-03 |
| P-20 | scaling fit constrained | complies | claim D-07 |
| P-21 | scattering exponent consistent | departs | claim B-06 |
| P-22 | Wiedemann-Franz consistent | departs | claim C-03 |

## Effect on verdicts

No verdict changed.
