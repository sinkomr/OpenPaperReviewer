# Phase 5: Methods deep-dive

## Topic 1: Multimode cavity perturbation and impedance calibration

**What the paper does.** Rs = G/Q and Xs from the frequency shift plus X0, with sample-only responses obtained by background subtraction (App. A2, B2); G and X0 come from a per-mode normal-state fit (Eq. A1).

**What standard practice requires.** A stated calibration with its uncertainty carried into derived quantities; the procedure here follows Ref. [31] [C-001].

**Assessment.** Sound in design: many modes of one resonator with the same crystal is a real advance in directional coverage. Gap: no G, X0 or their uncertainties are listed, and background-subtraction error is not quantified. Normal-state Rs and Xs differ (Fig. 1); this is allowed for ωτ > 0 and Eq. A1 uses the product, but the paper does not discuss it.

**Claims affected.** A-04, C-01, C-04.

**What would close it.** A table of G, X0, w_i and covariances per mode.

## Topic 2: Induced-current weights and resistivity input

**What the paper does.** Fits w_i using ρ_i(T) from bars of other crystals (App. A2, Table II).

**What standard practice requires.** Input matched to the sample, and an identifiability check of the basis functions.

**Assessment.** Gap: ρ_a and ρ_b are within a few percent in sqrt up to about 8 K (computed from Table II), so MSF a/b weights depend on the high-temperature part of an unstated fit range. The c bar comes from a different batch with RRR 14.

**Claims affected.** A-04, B-03, C-01, C-02, D-01.

**What would close it.** Refits with perturbed ρ_i and stated range.

## Topic 3: Power-law analysis

**What the paper does.** Eqs. 1 and 2 per mode, T < Tc/3 for λ, error bars from 3% fit degradation; Table I quotes spread among modes.

**What standard practice requires.** Representative fits, window sensitivity, and composite forward models for mixed currents [C-004].

**Assessment.** Per-mode error bars are shown, which is good. Gaps: no fit is shown with data; Eq. 2's window is unstated; the aggregate conclusion does not come with an aggregate number; Table I conflicts with Fig. 2a for 28a.

**Claims affected.** B-01, B-02, B-04, B-05, D-01.

**What would close it.** Example fits, window scan, corrected table.

## Topic 4: Residual loss and its benchmark

**What the paper does.** Maps R0/ω² on the weight triangle (Fig. 3) and compares with a universal line-nodal value.

**What standard practice requires.** Correct benchmark [C-002]; uncertainty on R0; tests against non-intrinsic loss.

**Assessment.** Gap: benchmark too large by π; no R0 error bars; no sample-resolved map; surface damage and calibration causes not tested. The empty-resonator power study and the sample Q(P) inset (Fig. 7) are a useful control for amplifier and TLS effects, for one mode.

**Claims affected.** A-08, C-01, C-02, C-05, D-02, D-04.

**What would close it.** Corrected benchmark, R0 uncertainties, controlled surface preparation.

## Topic 5: Samples

**What the paper does.** Two MSF crystals and two CVT crystals; one MSF crystal measured in three orientations.

**What standard practice requires.** Characterisation of the measured crystals.

**Assessment.** Re-mounting one crystal in three orientations is a strength. Tc values are given (Table I) without how they were determined; RRR of the measured crystals is not given. Preparation differs between CVT (polished) and MSF (scraped), which confounds growth method with surface state.

**Claims affected.** C-01, D-03, D-04.

**What would close it.** Per-crystal RRR or residual resistivity and surface characterisation.

## Topic 6: Availability

**What the paper does.** States data are openly available (Sec. VI).

**What standard practice requires.** A repository identifier (C-AVAILABILITY card).

**Assessment.** Gap: none given; no code.

**Claims affected.** A-09.

**What would close it.** Deposit with identifier.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data availability | departs | A-09; Topic 6 |
| P-2 | uncertainties on headline numbers | departs | B-02, C-01; Topic 3 |
| P-3 | calibration error propagation | departs | A-04; Topic 1 |
| P-4 | control with effect absent | not enough detail to tell | A-08, C-08; Topic 4 |
| P-5 | alternatives measured | departs | C-01, D-04; Topic 4 |
| P-6 | fit ranges and robustness | departs | A-04, B-02; Topics 2, 3 |
| P-7 | raw data for headlines | departs | A-05, C-03; Topic 3 |
| P-8 | independent support | not enough detail to tell | B-03 (axis-resolved literature), D-04 |
| P-9 | conclusions match results | departs | D-04, D-07 |
| P-10 | values past limits | not applicable | residual loss is not a strict limit; C-05 |
| P-11 | text, table, figure agree | departs | B-04 |
| P-12 | derived numbers recompute | complies | C-05 arithmetic agrees; formula is wrong |
| P-13 | counts and exclusion rules | departs | A-02, A-03 |
| P-14 | quantitative test of patterns | departs | C-01, C-02 |
| P-15 | identifiability of G, X0, w_i | departs | A-04; Topic 2 |
| P-16 | composite gap-structure model | departs | D-01 |
| P-17 | benchmark prefactor | departs | C-05 |
| P-18 | surface vs bulk separation | departs | D-04 |

## Effect on verdicts

No verdict changed.

(Phase 7 later changed some verdicts and severities; see 07_verification.md.)
