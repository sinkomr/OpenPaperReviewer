# Phase 5: Methods deep-dive

## Topic 1: Sample and phase characterization

**What the paper does.** Melt growth with annealing; powder-type XRD (Fig. 1); no lattice parameters or refinement. Sample called single crystal in Sec. II and polycrystalline elsewhere.

**What standard practice requires.** One description of the sample, a refinement and a stated limit on minor phases; C-001 shows air exposure creates In5Bi3 and InBi.

**Assessment.** Gap. Sharp transitions, full ZFC shielding and Ar storage are sound.

**Claims affected.** A-02, A-04, B-03.

**What would close it.** Rietveld refinement; statement of which pieces went into each measurement and their air exposure.

## Topic 2: Magnetization, demagnetization and derived lengths

**What the paper does.** Hc1 from deviation from linearity, demagnetization correction, Hc2 from M(T), then ξ and λ (Eqs. 5-7).

**What standard practice requires.** N appropriate to the geometry [C-006], applied as Hc1 = Hexp/(1-N); values that satisfy the equations used.

**Assessment.** Gap. Sign of the correction is wrong, N = 0.062 does not follow (0.10-0.12), and λ = 101.9 nm does not satisfy Eq. 7. Full shielding at 10 Oe is well shown.

**Claims affected.** B-11, B-12, B-13, B-14.

**What would close it.** Raw Hc1(T), corrected N, recomputed λ and κ with uncertainties.

## Topic 3: TDO penetration depth

**What the paper does.** Δλ(T) from 1.5 K with G = 2.27 "/Hz"; fits of Eq. 10 and T²; ρs from Eq. 12.

**What standard practice requires.** Calibration and sample dimensions; low-temperature fit range; free-exponent power law; λ(0) stated and its effect on ρs shown [C-005].

**Assessment.** Gap. The Δλ data are smooth and fine-grained, and their flattening is direct evidence against line nodes. But the λ(0) used in the plots is not the stated one, only T² is compared, and the fit range reaches 0.53 Tc.

**Claims affected.** C-02 to C-05.

**What would close it.** Fit table with range dependence; data below 1 K; λ(0) uncertainty propagated into the gap.

## Topic 4: Specific heat

**What the paper does.** Relaxation calorimetry at 0 and 3000 Oe; polynomial normal-state fit; Debye fits; α-model.

**What standard practice requires.** Normal-state fit that describes the low-temperature normal data; entropy balance (the plotted curve satisfies it); α-model consistent with the jump [C-004]; correct atoms per formula unit.

**Assessment.** Gap. The 3000 Oe data do not follow the quoted polynomial; coefficients do not reproduce the figure; N = 6 in place of 3; the plotted α-model curve does not correspond to α = 2.025 with γn = 10.62 (it implies a residual linear term). The C(T) jump at Tc is clearly resolved.

**Claims affected.** D-02, D-03, D-07, D-08, D-09, D-10.

**What would close it.** Refit with stated range, higher field if needed, entropy check, and the model curve recomputed.

## Topic 5: Fitting and consistency between techniques

**What the paper does.** Four gap values (Table I) from four fits, none with uncertainties.

**What standard practice requires.** Common Tc and normalisation choices stated; uncertainties; a two-gap comparison where multiband behaviour has been reported [C-001].

**Assessment.** Gap. Tc values agree within 0.25 K, sound. Gap values cannot be compared without uncertainties.

**Claims affected.** E-01, E-02, E-04.

**What would close it.** Joint single- and two-gap fits of ρs and Cel with model comparison.

## Topic 6: Availability

**What the paper does.** No data or code statement; supplementary figure mentioned but absent.

**What standard practice requires.** Data for the main figures.

**Assessment.** Gap.

**Claims affected.** B-03; all fits.

**What would close it.** Deposit numerical data behind Figs. 2-7 and supply the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties on headline values | departs | Topics 3-5 |
| P-3 | Calibration described | departs | Topics 2, 3 |
| P-4 | Alternatives tested by fit | departs | C-03, E-04 |
| P-5 | Fit parameters and robustness | departs | Topics 3, 4 |
| P-6 | Evidence proportionate to claims | departs | C-04, E-02 |
| P-7 | Same samples and values | departs | A-02, D-05 |
| P-8 | Derived numbers recomputable | departs | B-11, B-13, D-02, D-03 |
| P-9 | Figures show what text says | departs | D-02, D-10 |
| P-10 | Sample number and scatter | not enough detail to tell | Topic 6 |
| P-11 | Low-T fit range, fixed λ(0) | departs | C-02, C-05 |
| P-12 | Free power-law exponent | departs | C-03 |
| P-13 | α-model jump and entropy | departs | D-10 |
| P-14 | Demagnetization sign and value | departs | B-11 |
| P-15 | Mean free path for dirty limit | departs | E-03 |

## Effect on verdicts

No verdict changed.
