# Phase 5: Methods deep-dive

## Topic 1: 71Ga NMR spectra and line weights

**What the paper does.** Spectra at 8.996 T (9-300 K) and 5.24 T (1.3-80 K) for two field orientations, pi/2-tau-pi echo with tau = 30 us, repetition time adjusted per temperature, two-Gaussian fits of the central lines, weights free at all T for H perp c (Sec. II, p. 2; Fig. 1a-c).

**What standard practice requires.** Weights from a spectrum acquired with complete recovery and correction for T2 differences, with fit uncertainty and with fit constraints stated; checked on more than one crystal (P-9, P-24; unverified judgement, no source opened for the NMR specifics).

**Assessment.** Sound for the main point. The raw spectra are shown (Fig. 1a-b), the lines are well resolved at 80 K, the weights are constant with T (Fig. 1c) and match the neutron refinement of Ref. 19 [C-003] to about 0.03. Gaps: no T2 values, no fit uncertainty per point, no statement of constraints for the overlapped lines above 160 K, and replication on other crystals is only asserted (A-03).

**Claims affected.** A-02, A-03, B-02, B-03, B-06.

**What would close it.** The T2 values, per-point uncertainties and the 80 K spectra of the other two crystals.

## Topic 2: Site assignment and composition

**What the paper does.** Hyperfine couplings from K-chi (Fig. 1d, Table S1) with a demagnetisation correction from a calculated factor distribution (Suppl.); assignment of the strongly coupled line to the 4f site; formula with x = 0.68 +- 0.02.

**What standard practice requires.** The assignment is tested against a calculation or an independent occupancy; the uncertainty includes the assignment [C-003].

**Assessment.** Sound for the couplings (recomputed from Fig. 1d and the cell geometry, B-04), gap for the assignment, which is qualitative in the paper and is supported only by Ref. 19. The composition given with a statistical uncertainty alone. The weights equal the 2:1 multiplicity ratio, which corresponds to nearly random mixing; this is not stated.

**Claims affected.** B-04, B-05, B-06, B-10, F-01.

**What would close it.** A hyperfine or EFG calculation for the two sites, and a stated systematic uncertainty on x.

## Topic 3: Quadrupolar analysis

**What the paper does.** Field-swept 20 K spectrum for H || c, three Gaussians per site, symmetric satellites at +-nuQ with a Gaussian width wQ; nuQ and wQ quoted (p. 3).

**What standard practice requires.** A model for a distribution of EFG magnitudes and orientations, uncertainties, and the calculated EFG (P-25; unverified judgement).

**Assessment.** Gap, but the observation is robust: the satellites are smeared. The values are described by the paper as qualitative and are parameters of that description.

**Claims affected.** B-07, B-08, B-09.

**What would close it.** Uncertainties on wQ and a comparison with the point-charge EFG.

## Topic 4: NMR spin-lattice relaxation

**What the paper does.** Inversion recovery with a stretched I = 3/2 function (Eq. 2), irradiation on the left peak, an added quadrupolar background below 30 K, fits of Eq. (3) and a power law (p. 4; Fig. 1f; Suppl. Fig. S3-S4). Fields 9 T, 5.24 T and, at three temperatures, 3.62 and 1.85 T.

**What standard practice requires.** A recovery model suited to the central line of an I = 3/2 nucleus, a treatment of overlapping lines, and a check that the exponent is stable across fit windows (P-11, P-26).

**Assessment.** Sound at high temperature (Fig. S3a, A = 1.79 close to 2, beta = 0.92). Gap at low temperature: beta falls to about 0.77 at 2-4 K and the paper itself notes "an imperfect treatment of the increasing contribution of the quadrupolar signal"; field-to-field scatter at 1.3 K and 2 K (about 40 %) exceeds the error bars; the right peak is measured only at 9 T above 7 K. The caption of Fig. S3 calls the sequence "saturation-recovery" while the text and the data are an inversion recovery (Q-16), a labelling error.

**Claims affected.** C-01, C-02, C-03, C-07.

**What would close it.** A second fit window and error estimate including the background treatment; right-peak data at low T.

## Topic 5: Relevance of the NMR field to the ground state

**What the paper does.** T1 at 1.85-9 T; the Zeeman energy compared with E_A and described as small.

**What standard practice requires.** Comparing the field with the exchange and saturation fields (P-27).

**Assessment.** Gap. From Fig. 1d and Ref. 18 [C-002], the magnetisation at 5 T and 2 K is about 1.1 muB (1.07 from chi = 0.12, 1.11 from the re-read chi = 0.124 emu/mol) of 2.1 muB at saturation (15 T), and the Zeeman energy at 9 T is about three times J1. The NMR relaxation therefore describes a partly polarised magnet. The paper admits "strong field effects" in Sec. III but not in the abstract.

**Claims affected.** C-03, C-05, E-11, F-02.

**What would close it.** T1 at low field (below about 1 T) at 1.3-5 K, or a statement of the polarisation.

## Topic 6: Zero-field muSR analysis and background

**What the paper does.** Stretched exponential with a constant background A_b = 0.07 held fixed at all temperatures (Eq. 4); alternative two-exponential fit (Suppl.); exclusion of freezing from the absence of a 1/3 tail and from LF data.

**What standard practice requires.** A background determined independently or fitted, and a freezing test that does not depend on it (P-5, P-28).

**Assessment.** Sound on the main observation: smooth decays, constant initial asymmetry, saturating lambda, LF relaxation to 3.5 T. Gap: A_b is large, undetermined independently, and the paper doubts its origin; it enters beta, the 1/3-tail test and the LF fits. The paper's alternative two-exponential fit with f fixed at 0.19 reaches similar conclusions.

**Claims affected.** D-03, D-04, D-08, D-10, F-03.

**What would close it.** A ZF fit with A_b free, or a measurement of the empty holder.

## Topic 7: LF muSR model comparison

**What the paper does.** Redfield, power-law, power-law plus Redfield, and 2D+0D fits of lambda(B) at 0.1 K; chi2_red values; time-field scaling; comparison with Ref. 18 (Suppl.).

**What standard practice requires.** The number of data and free parameters, the comparison of alternatives and avoidance of claims of uniqueness (P-29, P-30).

**Assessment.** Sound for the comparison of single channels against two (chi2_red 137 and 57 against 1.2 and 0.92), and for the internal arithmetic (Redfield plateau and roll-off recomputed, E-04). Gap: about 14 points and four to five free parameters at one temperature; "only consistent way" is too strong; gamma and x1 are not reconciled (E-07); Delta and nu at 0.1 K are not compared with the high-T estimate (D-07, E-05).

**Claims affected.** E-02, E-03, E-05, E-07, E-09.

**What would close it.** LF series at several temperatures, parameter counts, and a distribution-of-rates alternative.

## Topic 8: Consistency between NMR and muSR, and availability

**What the paper does.** Compares NMR 1/T1 and muSR lambda; attributes differences to field; data "available from the authors upon reasonable request" (p. 8).

**What standard practice requires.** Comparing at equal field and frequency, or discussing the frequency dependence of the spectral density; a repository or stated reason for data (P-1, P-2).

**Assessment.** Gap for the comparison: the frequency-dependent explanation is not discussed (E-11). Data availability: the paper gives a reason (cost and feasibility) but no repository.

**Claims affected.** E-11, C-03, F-09.

**What would close it.** A deposit of the raw spectra, recovery curves and asymmetry data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis detail | not enough detail to tell | Topics 1, 4, 7 |
| P-3 | Uncertainty stated | departs | B-04, B-06, B-08, D-07 |
| P-4 | Uncertainty carried through | departs | B-06, D-07, E-05 |
| P-5 | Calibration described | not enough detail to tell | Topic 6 |
| P-6 | Control where effect absent | departs | D-03, D-04 |
| P-7 | Dropped in Phase 1 | not applicable | Phase 1 |
| P-8 | Alternatives tested | departs | B-09, B-11, D-09, E-10, F-02 |
| P-9 | Processing steps described | not enough detail to tell | Topics 1, 4 |
| P-10 | Raw data shown | complies | Fig. 1a-b, 2a, S3a |
| P-11 | Robustness to processing | departs | C-02, D-08 |
| P-12 | Evidence for tier-3 claims | departs (F-02 was tier 3 at the time; re-tiered to 2 in Phase 7) | F-02 |
| P-13 | Independent lines of evidence | complies | B-10, F-01 |
| P-14 | Conclusions match results | departs | F-02, F-08, E-10 |
| P-15 | Values beyond limits | complies | D-07, E-04 |
| P-16 | Same values everywhere | departs | B-04, D-08 |
| P-17 | Numbers recomputable | complies | B-04, D-07, E-04 |
| P-18 | Figures show what text says | complies | C-01, D-08 |
| P-19 | Separate panels, separate data | complies | Fig. 2a vs S5a (same data, declared) |
| P-20 | Number of independent samples | departs | A-03 |
| P-21 | Effect sizes with uncertainty | complies | C-02, E-03 |
| P-22 | Analysis choices disclosed | complies | D-03, D-04 |
| P-23 | Scatter fits the measurement | departs | C-07, C-02 |
| P-24 | Site assignment tested | departs | B-05, B-02 |
| P-25 | Quadrupolar modelling | departs | B-08 |
| P-26 | T1 recovery model | not enough detail to tell | Topic 4 |
| P-27 | Field small against J and saturation | departs | C-03, Topic 5 |
| P-28 | Freezing baseline | departs | D-03, D-04 |
| P-29 | Keren consistency | departs | E-07 |
| P-30 | Model comparison | departs | E-02, E-09 |
| P-31 | Delta and nu consistent | departs | D-07, E-05 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed F-02 (Partially Supported/Major to Supported, tier 3 to 2) and F-06 (Supported to Partially Supported/Minor); see 07_verification.md.
