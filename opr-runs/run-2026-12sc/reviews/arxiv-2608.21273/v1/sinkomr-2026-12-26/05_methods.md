# 05 Methods deep-dive

## Topic 1: Sample preparation and characterization
**What the paper does.** Arc melting with repeated remelting; Le Bail XRD; SEM-EDS (§II, Fig. 1).
**What standard practice requires.** Phase purity and homogeneity shown by diffraction and composition contrast.
**Assessment.** Sound for a bcc main phase. Gap: broad peaks, no annealing stated, no quantitative EDS scatter, resistive T_c 0.6-0.7 K above bulk.
**Claims affected.** A-02, A-04, B-03, C-03.
**What would close it.** Back-scattered-electron images, point EDS, comparison with an annealed piece.

## Topic 2: Critical fields
**What the paper does.** H_c1 from the first departure from linearity; H_c2 from M(T) and ρ(T); GL interpolation forms; WHH slope (Eqs. 2-6).
**What standard practice requires.** Stated criteria, demagnetization correction, data over a wide range of t, the fitted slope shown.
**Assessment.** Gap. Extrapolations are long, quoted errors are fit errors only, the slope -3.10 T does not match Fig. 2(d), and the resistive data belong to the higher-T_c path.
**Claims affected.** C-01 to C-11.
**What would close it.** Bulk measurements to low temperature with stated criteria and a full WHH fit.

## Topic 3: Specific heat
**What the paper does.** Two-tau relaxation, 1.95-10 K, zero field.
**What standard practice requires.** Data well below T_c and ΔC/γT_c [benchmark: C-001 shows one].
**Assessment.** The normal-state fit is sound and γ_n, θ_D and DOS reproduce. Gap: the transition is only entered.
**Claims affected.** D-03, B-05.
**What would close it.** ³He measurements and an entropy balance.

## Topic 4: TF-µSR
**What the paper does.** 30 mT field-cooled warming, two-component Gaussian fit, nuclear term subtracted in quadrature, Brandt relation, dirty-limit s-wave fit (Fig. 4, Eqs. 12-16).
**What standard practice requires.** A field well inside the mixed state, background separation, model comparison.
**Assessment.** Largely sound: 30 mT is far above H_c1 and far below H_c2, raw spectra and field distributions are shown, and the low-T plateau is clear. This is the strongest part of the paper. Gaps: σ_N uncertainty apparently misprinted, one gap model, inset field axis labelled mT where the values are gauss.
**Claims affected.** E-01 to E-05.
**What would close it.** Model comparison and corrected σ_N.

## Topic 5: ZF-µSR
**What the paper does.** Kubo-Toyabe times exponential at two temperatures (Fig. 5).
**What standard practice requires.** A temperature series and a sensitivity bound [C-010].
**Assessment.** The fits are good; the null result is limited to about 7 µT from two points. Field compensation is not described.
**Claims affected.** E-07 to E-09.
**What would close it.** More temperatures and a stated bound.

## Topic 6: Consistency between techniques
**What the paper does.** Combines magnetization, transport, heat capacity and µSR into Table I.
**What standard practice requires.** Cross-checks between independent estimates.
**Assessment.** Gap. λ from H_c1 (324 nm) against µSR (572 nm) and a transport estimate (≈500 nm); H_c 78 mT against 49.5 mT from γ_n and T_c; R_H against the plotted slope.
**Claims affected.** C-05, C-07, C-08, D-02, E-05, F-01.
**What would close it.** Recompute Table I with a consistent λ and the correct Hall slope.

## Topic 7: Data and reporting
**What the paper does.** No data or code statement. Label and temperature mismatches: "Tc = 2.33(3) T" (Fig. 2(a)); ZF temperatures in caption vs text; panel references in §III.b to Fig. 2 are scrambled; γ_n 7.51(2)/(3); λe-ph 0.525/0.520.
**What standard practice requires.** Consistent values and accessible data.
**Assessment.** Gap.
**Claims affected.** D-07, E-07.
**What would close it.** Data DOI (including the ISIS experiment) and corrections.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topic 2; B-09 |
| P-3 | Consistent values and labels | departs | Topic 7 |
| P-4 | Derived numbers recompute | departs | C-07, C-09, D-02 |
| P-5 | Figures match text | departs | D-02, D-03 |
| P-6 | Cr-free control | departs | G-02 |
| P-7 | Alternatives tested | departs | G-02, E-03, E-05 |
| P-8 | Independent evidence | complies | B-05 (µSR and magnetization) |
| P-9 | Conclusions match results | departs | E-09, C-10, G-04 |
| P-10 | Limits exceeded | departs | C-10, C-11 |
| P-11 | Criteria and subtraction described | departs | C-01, C-03 |
| P-12 | Pieces measured stated | not enough detail to tell | Topic 1 |
| P-13 | Realistic uncertainties | departs | C-01, C-08, E-04 |
| P-14 | Calibration and zero field | not enough detail to tell | Topic 5 |
| P-15 | µSR regime and models | departs | Topic 4 (regime complies; no model comparison) |
| P-16 | ZF sensitivity and series | departs | E-09 |
| P-17 | H_c2 range and slope | departs | C-02, C-09 |
| P-18 | Specific-heat jump | departs | D-03 |

## Effect on verdicts

No verdict changed.
