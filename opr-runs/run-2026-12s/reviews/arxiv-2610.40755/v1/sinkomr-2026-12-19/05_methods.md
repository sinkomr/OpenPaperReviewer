# Phase 5: Methods deep-dive

## Topic 1: Sample preparation and the cooling protocol

**What the paper does.** Solid-state synthesis, pellets sintered at 1750 K for 24 h, cooled at 5 K/min to Tc + 20 K, then at 10^-2, 10^-1, 10^0 or 10^1 K/min within ±20 K of Tc ≈ 1430 K, then 5 K/min (Methods A, p. 5; Fig. S3, p. 14). XRD for phase purity (Fig. S4a).

**What standard practice requires.** Single-crystal work on the same transition anneals above Tc and cools at a controlled rate, and tests for rate-dependent extrinsic changes [C-001, C-002].

**Assessment.** Sound in design: fixing the microstructure at 1750 K and changing only the rate near Tc is the right way to isolate the rate. Gaps: the number of pellets per rate (one is implied), the atmosphere, the position of the thermocouple, and the time spent near Tc (about 67 h at 10^-2 K/min against 4 min at 10^1 K/min within ±20 K), which [C-002] links to annihilation in single crystals.

**Claims affected.** A-02, D-01, E-01, E-03.

**What would close it.** Replicate pellets for each rate, the atmosphere and the thermocouple position, and a check of stoichiometry for the slowest and fastest samples.

## Topic 2: Grain-size statistics (EBSD)

**What the paper does.** EBSD map of 0.79 × 1.09 mm², step 0.4 µm, 10° boundary criterion, 8894 grains, exclusion of border grains and of grains with fewer than 10 pixels, log-normal fit (Methods B, p. 6; Fig. 2).

**What standard practice requires.** Define the size measure, state the number of grains retained, and show the distribution for the samples whose properties are measured. No benchmark could be opened (P-28).

**Assessment.** Sound in scale and numerically consistent (the log-normal parameters reproduce ⟨L⟩ and σL to 0.5% and 2%). Gaps: L is not defined; the fit is not characterized; the histogram is for one map, not shown for all four samples; PFM images in Fig. 3a-d appear to contain grains larger than the mean. EBSD gives a 2D section whereas the model needs 3D grain sizes; this is not discussed.

**Claims affected.** A-02, A-03, D-04.

**What would close it.** The size definition, the retained grain count, and a distribution for each PFM-imaged sample.

## Topic 3: PFM vortex counting

**What the paper does.** In-plane PFM, manual identification of vortex cores, normalization by the local grain area, about 20 grains per sample, "following the procedure of Refs. [23, 31]" (p. 4, Methods B).

**What standard practice requires.** Counts on c-oriented platelets over a stated area in [C-001, C-002]. In a polycrystal with random orientation (Fig. 2a), a rule for tilted and stripe-only grains, blind or repeated counting, and the totals counted.

**Assessment.** Gap. The procedure as described cannot be repeated: no vortex criterion for oblique sections, no counts, no blinding, no selection rule, no definition of the error bars. Fig. 3a-d show many stripe-only grains. In-plane PFM contrast depends on grain orientation.

**Claims affected.** B-02, D-01, D-03.

**What would close it.** Counts per grain with grain orientation (from EBSD) and a blind repeat count.

## Topic 4: Exponent determination and statistics

**What the paper does.** Four rates, one sample each, about 20 grains per sample; error bars of unstated meaning (Fig. 3e); "µeff ≈ 0.25" from an undescribed fit.

**What standard practice requires.** A fit over at least two decades with an uncertainty, replicate samples, and the KZ, saturated and anti-KZ regimes treated separately [C-002]; the single-crystal reference measured alike.

**Assessment.** Gap. My weighted fits from values read off Fig. 3e give 0.24 ± 0.18 (first three points) and 0.13 ± 0.09 (all four); the third and fourth points depart from a single power law; single-crystal references scatter by a factor of 8 at fixed R and come from two groups.

**Claims affected.** D-01, D-02, D-03, D-05, E-02, F-01.

**What would close it.** More rates, replicates, defined errors, and a stated fit with and without the 10 K/min point.

## Topic 5: Model implementation and parameterization

**What the paper does.** Eq. (5) solved numerically with SciPy in dimensionless form; ν = 0.672, z = 2, ξ̄0 = 1, τ0/Tc = 1; log-normal f(L); α = 12 chosen by comparison with the data (Suppl. S1-S2).

**What standard practice requires.** Parameters fixed independently of the data they are compared with, with the mapping of model units to the experiment stated; the model checked against a simulation or a limiting case. The single-crystal calibration of this transition gives ξ0 ≈ 0.06 Å and, for YMnO3, a correlation length of about 2.2 µm at the crossover near 1 K/min [C-001]; the ErMnO3 single-crystal vortex spacing at 1 K/min in Fig. 3e is also about 2.2 µm.

**Assessment.** I reproduced the model from the supplement and obtained the shape of Fig. 1c, so the model is as described and the limiting cases are right (bulk 0.573, saturation at small R̄). Gaps: the model's ξ̄0 = 1 is not the physical ξ0; the window is not mapped to R̄; α is empirical and its definition cannot be followed; the averaging contradicts the "independent finite subsystems" description (C-01); the rounded-cutoff robustness is not shown (C-03) though I found it holds for moderate rounding. With the single-crystal scale the model predicts the bulk exponent over the window (0.59); the observed weak exponent needs a freeze-out length of 8 to 12 µm at 1 K/min. Read literally (R̄ = R in K/min, ξ̄0 = 1) the model has 12.9 µm at 1 K/min and is flat where the data rise (D-04). Phase 7 reproduced the model independently.

**Claims affected.** C-01, C-02, C-03, C-05, D-04, D-05, D-06, D-07.

**What would close it.** The parameter table in physical units and the model curve drawn from it for the experimental rates.

## Topic 6: Alternatives, thermalization and strain

**What the paper does.** Thermalization by a Newton-cooling estimate (Suppl. S6); strain by the stripe-period analysis (Suppl. S5); ΔTc from a mean-field formula (Suppl. S2-S3).

**What standard practice requires.** Measurements that separate the alternatives [C-001 tested chemical changes by annealing; C-003 treats strain-driven annihilation].

**Assessment.** Mixed. Thermalization: internal-conduction lag is negligible by two orders (my recompute: about 200 min^-1 against the paper's 1000) while furnace coupling is untreated. Strain/dimensionality: the alternative predicts 0.287, consistent with the data, and the discriminating fit (Fig. S6b) has three points with ±50% x-errors. ΔTc: the printed bound is wrong by the paper's own formula (3 µK at the mean grain size, 0.7 mK at 1 µm), while whether the shift is negligible depends on ξ0, which the paper does not use here (C-04). Annihilation (as in [C-002, C-003]) is not discussed.

**Claims affected.** C-04, E-01, E-02, E-03, F-01.

**What would close it.** Polycrystals with different mean grain sizes cooled at the same rates, a furnace-lag measurement, and the ΔTc bound corrected.

## Topic 7: Consistency between lengths and techniques

**What the paper does.** Grain size (15 µm, EBSD), vortex spacing (n^-1/2 = 2.8-4.9 µm from Fig. 3e), stripe period (0.55-1 µm, Fig. S5).

**What standard practice requires.** The length that is truncated must reach the truncation scale.

**Assessment.** Gap. The measured vortex spacing and stripe period are 3 to 25 times smaller than ⟨L⟩, whereas the model's saturated regime needs a freeze-out length of order ⟨L⟩. With the paper's α = 12 convention the model would need ξ̃ = 12 × spacing = 34-59 µm, above its own upper bound ⟨L⟩ = 14.9 µm. The relation between ξ in the model and the measured spacing is not stated, which is the same issue as Topic 5.

**Claims affected.** D-04, D-06, E-02.

**What would close it.** An explicit relation between the model ξ̃ and the measured vortex spacing, with the factor α fixed from single-crystal data.

## Topic 8: Availability of data and code

**What the paper does.** No data or code availability statement. The Phase 1 reading of Suppl. S2 shows the model is simple enough to re-implement (I did).

**What standard practice requires.** A repository or a stated reason.

**Assessment.** Gap: the PFM images and counts, the EBSD data set, and the solver script are not available.

**Claims affected.** B-02, D-01, D-04.

**What would close it.** Deposit the counts per grain, the EBSD grain table and the code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8; B-02 |
| P-2 | Code or analysis detail | departs | Topic 5, 8; D-04, D-06, D-07 |
| P-3 | Uncertainty on headline quantities | departs | Topic 4; D-01, E-02 |
| P-4 | Uncertainty carried through | departs | Topic 4, 6; C-04, E-01 |
| P-5 | Calibration (temperature, PFM, EBSD) | not enough detail to tell | Topic 1, 6; E-01 |
| P-6 | Control comparison | departs | A-02, D-03; Topic 1, 4 |
| P-7 | Protection against expectation | departs | B-02; Topic 3 |
| P-8 | Alternatives tested | departs | A-05, E-03, F-01 |
| P-9 | Processing steps described | departs | B-02, D-07; Topic 2, 3 |
| P-10 | Unprocessed data available | departs | Topic 8 |
| P-11 | Robustness to processing choices | not enough detail to tell | C-03; Topic 2 |
| P-12 | Evidence for tier-3 claim | departs | F-02 |
| P-13 | Independent lines of evidence | departs | D-01, F-01, F-02 |
| P-14 | Conclusions matched to results | departs | C-01, D-06, F-01, F-04 |
| P-15 | Values beyond established limits | complies | Fig. 3e at 10 K/min is below the single crystal, not beyond a limit (D-02) |
| P-16 | Same values everywhere | departs | B-04; "400%" (B-03); legend year |
| P-17 | Recomputable numbers | departs | B-03, B-04, C-04 |
| P-18 | Figures show what the text says | departs | B-03; Fig. 3e model drawn as segments; Fig. S5 axis |
| P-19 | Separate panels, separate data | complies | Fig. 3a-d and Fig. S5 insets differ |
| P-20 | Sample size and replication | departs | Topic 3, 4; D-01 |
| P-21 | Effect sizes with uncertainties | departs | D-01, D-05, E-02 |
| P-22 | Analysis choices disclosed | departs | D-02, B-02 |
| P-23 | Scatter fits the measurement | not enough detail to tell | D-01 (error-bar meaning unstated) |
| P-24 | Vortex identification defined | departs | B-02; Topic 3 |
| P-25 | Exponent with fit, uncertainty, regimes | departs | D-01, D-02; Topic 4 |
| P-26 | Rate-dependent extrinsic effects | departs | A-02, E-01, E-03; Topic 6 |
| P-27 | Model scales vs single-crystal calibration | departs | C-02, C-05, D-04, D-06 |
| P-28 | Grain size defined, enough grains, same samples | not enough detail to tell | A-03; Topic 2 |

## Effect on verdicts

No verdict changed.
