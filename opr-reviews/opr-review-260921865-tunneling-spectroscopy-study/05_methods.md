# 05 Methods deep-dive

## Topic 1: Point-contact junctions and their quality control

**What the paper does.** Junctions are formed by approaching a Au tip to the sample surface, using the apparatus of [15] (p. 2); spectra at 1.8 K on 10 µm and 50 µm grids (p. 4). The native oxide is kept as the barrier (p. 2). No junction resistance, bias range, modulation amplitude, tip preparation, number of tips, or acceptance or rejection criteria are given.

**What standard practice requires.** For tunnelling gap maps, evidence that the spectra reflect the sample DOS and not the particular junction: stated junction resistance, checks that spectra do not change with contact pressure or resistance, repeat junctions at the same site, and a stated rule for discarding non-tunnelling contacts. Earlier PCT on the same material illustrates the method and its sensitivity to the oxide [C-005].

**Assessment.** Gap. The method is established and the bulk-gap spectra (Figs. 2, 7, 9, 11) show good SIN tunnelling. But minigap counting is exactly where junction quality matters: junctions at Δ ≈ 0 with Γ/Δ ≈ 100% (Figs. 3a, 5) may be non-tunnelling contacts, and without acceptance criteria they cannot be separated from suppressed superconductivity.

**Claims affected.** B-03, B-05, B-06, C-01, D-01.

**What would close it.** The junction-resistance range, the acceptance rule, the number of rejected junctions per scan, and repeat spectra at a few minigap sites with different contact pressures.

## Topic 2: Spectral fitting and the minigap criterion

**What the paper does.** Every spectrum is fitted with the Dynes DOS (Eq. (2)); minigap spectra also with the Usadel model of [17] (Eqs. (3)–(4)). Minigaps are defined as gaps "typically below 1.3 meV, that cannot be fitted with the Dynes model" (pp. 4–5), yet 11% of them are fitted by Dynes (p. 7). Histograms are fitted with Gaussian (Δ) and gamma (Γ/Δ) functions; Table II also gives data averages.

**What standard practice requires.** A stated model-comparison criterion, residuals, parameter correlations and fixed parameters for the four-parameter Usadel model [C-001]; for counts, a fixed criterion and a test of robustness to its threshold.

**Assessment.** Gap. One Usadel fit is shown (Fig. 6a); no residuals, χ², parameter uncertainties or α–β correlation are given; it is not said whether ξS, NN/NS or β were fixed in the temperature fits. The criterion for counting minigaps is internally inconsistent. Eq. (4) is misprinted (β, not Δ, on the left; C-05). The thickness conversion from α uses λ in place of ξS (C-04). The bulk-gap fits are sound.

**Claims affected.** B-03, C-01, C-02, C-03, C-04, C-05, E-04.

**What would close it.** A table of fit parameters and goodness-of-fit for all minigap spectra; the minigap fraction at thresholds of, say, 1.2, 1.3 and 1.4 meV; the stated ξS and NN/NS.

## Topic 3: Statistics, replication and the unit of comparison

**What the paper does.** One coupon per treatment, one ~100 × 100 µm scan (≈ 70–100 junctions) per coupon, plus a larger scan for the EP 200 µm coupon (≈ 30 junctions). Table II pools the two scans for EP 200 µm without saying so (inferred from the junction counts in Figs. 3–4). Fractions are given without uncertainties; no comparison is tested.

**What standard practice requires.** The coupon, not the junction, is the unit of replication for a treatment effect; replicate coupons, binomial uncertainties on fractions, and tests of the differences claimed.

**Assessment.** Gap, with one large effect that survives. EP 100 µm (14%) vs the two two-step coupons (1% each) is a large, significant contrast (one-sided Fisher p ≈ 7 × 10⁻⁶ pooled, counts read from figures). The paper's own data show the size of other variation: two unbaked EP coupons differ twofold (29% vs 14%), and two scans on one coupon differ by 9 points (32% vs 23%). Against that, 120 °C (6%) vs two-step (1%) and the large-scan before/after change (23% vs 18%) are not resolved.

**Claims affected.** B-04, B-06, D-03, D-05, E-05.

**What would close it.** Junction counts and binomial uncertainties for every fraction; two or more coupons per treatment from the same sheet and EP batch.

## Topic 4: Sample history, cooldown and the coupon–cavity correspondence

**What the paper does.** Coupons are said to be processed identically to cavities (p. 2) but no parameters are given. The PCT cooldown includes a 2–3 h hold at 85 K (p. 7), chosen or accepted as favouring hydrides; the cavity cooldown is not described. The EP 200 µm coupon was measured, warmed, baked and remeasured; other coupons were measured once. The EP cavity's removal is not stated, and the Discussion assumes EP 100 µm is representative (p. 12). The text mentions two cavities, while three treatments appear in Fig. 1.

**What standard practice requires.** Full preparation and handling records per sample, including time and storage between treatment and measurement and air exposure; for hydride arguments, the time spent at 75–150 K for each sample [C-006].

**Assessment.** Gap. The hydride interpretation and every PCT–RF comparison depend on these histories. In particular, the PCT minigap fractions are measured after a slow, hydride-favouring cooldown, while the RF fields in Fig. 13 come from cavities whose cooldown is not stated, partly from other laboratories.

**Claims affected.** A-01, B-08, D-01, D-03, D-04, E-02, E-05.

**What would close it.** A per-sample table of EP removal, bake log, storage, and cooldown time at 75–150 K, for coupons and cavities; one PCT run after a fast cooldown.

## Topic 5: RF test analysis

**What the paper does.** Q0(Eacc) at 1.35–1.7 K (Fig. 1a) and Rs(1/T) at 1 MV/m (Fig. 1b), fitted with Rs = A exp(−Δ/kBT) + Rres (Eq. (5)). Eonset and EMAX are read from Fig. 1a without a stated criterion. Peak field via 4.26 mT per MV/m for a TESLA shape (p. 12).

**What standard practice requires.** The BCS Rs has a prefactor ∝ ω²/T with a logarithmic factor [C-001, Eq. (85)]; Rs(T) gaps are normally fitted with it. Bpk/Eacc = 4.26 mT/(MV/m) is the TESLA value [C-013]. Eonset should be defined by a criterion, and a cavity limited by quench without HFQS gives only a lower bound.

**Assessment.** Mixed. Rres extraction and the Bpk conversion are sound. The simplified fit lowers the fitted gap by about 0.8 kBT (≈ 0.15–0.25 meV), so absolute RF–PCT gap comparisons (E-01, E-02) are model-dependent; differences between cavities are less affected. No magnetic shielding, ambient field or trapped-flux information is given, so Rres cannot be decomposed (E-10). The cavity shape is not stated, though TESLA is assumed.

**Claims affected.** A-02, E-01, E-02, E-05, E-08, E-10.

**What would close it.** Refit with the full BCS form; state the Eonset criterion; give ambient field and cooldown conditions for each RF test.

## Topic 6: Cross-technique comparisons (Figs. 13 and 14)

**What the paper does.** Fig. 13 plots Eonset (or EMAX) against minigap fraction for four points, one pairing a literature Q-disease field with the EP 200 µm fraction; Fig. 14 plots Rres against Γ/Δ for about six points including an origin point and a literature Q-disease point, and fits Eq. (6).

**What standard practice requires.** Matched objects for x and y, uncertainties on both axes, a consistent definition of each quantity, and sources stated per point.

**Assessment.** Gap. Each figure relies on a pairing of a literature RF value with a PCT value from a sample that was not given that treatment, and on a point that is not a measurement (Fig. 14 origin). Fig. 13 mixes onset and quench fields. Fig. 14's Γ/Δ values appear to mix histogram-fit and data-average values. The stated λ³/2ρN carries a misprinted exponent (3.2 × 10⁻⁵ for 3.2 × 10⁻¹⁴ m²Ω⁻¹). Without the constructed points, three (Fig. 13) or four (Fig. 14) measured points remain; they show the right ordering but cannot establish a functional form.

**Claims affected.** E-05, E-06, E-08, E-09, F-02, F-03, F-04.

**What would close it.** A table listing each plotted point's source, sample and uncertainty; fits without the constructed points.

## Topic 7: Availability of data and code

**What the paper does.** No data or code availability statement; no supplementary material; only selected spectra are shown.

**What standard practice requires.** Per-junction spectra and fit parameters, or at least the fit parameter tables, in a repository.

**Assessment.** Gap. The minigap counts, the 75/11/14% fit split and the α distribution cannot be checked by a reader.

**Claims affected.** B-03 to B-06, C-01, C-04.

**What would close it.** Deposit per-junction spectra and fit results with an identifier.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Per-junction data available | departs | Topic 7 |
| P-2 | Fitting code or full description | not enough detail to tell | Topic 2 |
| P-3 | Minigap fractions consistent across paper | departs | B-03, B-05; Q-1 |
| P-4 | Derived numbers recomputable | departs | C-02, C-04, E-03, E-09 |
| P-5 | Figures match text | departs | Topic 6; B (map extents), Fig. 8 labels |
| P-6 | Separate samples, separate data | complies | maps in Figs. 3, 4, 8, 10, 12 differ |
| P-7 | Hydride-free control | departs | D-01 |
| P-8 | Protection against expectation bias | not enough detail to tell | Topic 2 |
| P-9 | Alternatives to hydrides tested | departs | D-01, C-03 |
| P-10 | Tier-3 claim evidence strength | departs | E-05 |
| P-11 | Independent lines of evidence for hydrides | departs | D-01 |
| P-12 | Conclusions match results | departs | F-02 to F-06 |
| P-13 | Processing steps described | not enough detail to tell | Topic 2 |
| P-14 | Unprocessed spectra shown | complies | Figs. 2, 6, 7, 9, 11 |
| P-15 | Robust to gap threshold | not enough detail to tell | Topic 2 |
| P-16 | Number of independent samples | departs | Topic 3 |
| P-17 | Uncertainties on fractions | departs | Topic 3 |
| P-18 | Scan selection and pooling disclosed | departs | Topic 3 |
| P-19 | Area-to-area scatter vs effect | departs | B-06, D-05 |
| P-20 | Uncertainties on quantities | not enough detail to tell | Table II ± undefined |
| P-21 | Uncertainty propagated | departs | C-04, E-04, E-05, E-09 |
| P-22 | Temperature calibration | not enough detail to tell | C-02 |
| P-23 | SIN tunnelling, sample DOS | complies | Eq. (1), Figs. 2, 7; A-05 |
| P-24 | Tip and junction independence | departs | Topic 1 |
| P-25 | Surface vs RF layer representativeness | not enough detail to tell | A-05, D-04 |
| P-26 | Junction resistance and bias stated | departs | Topic 1 |
| P-27 | Resolution at 1.8 K | complies | Figs. 2, 6 (features ≫ kBT) |
| P-28 | Gap extraction stated with spread | complies | Eq. (2), Table II |
| P-29 | Model form and parameter count | departs | C-01 |
| P-30 | Parameter correlations | departs | C-04 |
| P-31 | Residuals and fit quality | departs | C-01 |
| P-32 | Fixed parameters stated | departs | C-02, C-04 |
| P-33 | Fitted uncertainties method | not enough detail to tell | A-02, E-09 |
| P-34 | Comparable, replicated samples | departs | Topics 3, 4 |
| P-35 | Variation linked to measured property | departs | B-08 |
| P-36 | Handling and storage details | departs | Topic 4 |
| P-37 | Literature RF values compared with care | departs | E-05, Topic 6 |
| P-38 | Cavity temperature and shielding | not enough detail to tell | Topic 5 |
| P-39 | Other Rres contributions bounded | departs | E-10 |
| P-40 | Q0 to Rs and Rs(T) model stated | departs | A-02, Topic 5 |
| P-41 | Equilibration time at 1.8 K and 85 K | not enough detail to tell | Topic 4 |
| P-42 | Bake pressures for coupons | not enough detail to tell | A-01 |
| P-43 | Standard BCS Rs fit form | departs | A-02, E-01 |
| P-44 | Eonset criterion and censoring | departs | E-05 |
| P-45 | Bpk/Eacc stated | complies | p. 12 (4.26 mT per MV/m) |
| P-46 | Cooldown rate stated per sample | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
