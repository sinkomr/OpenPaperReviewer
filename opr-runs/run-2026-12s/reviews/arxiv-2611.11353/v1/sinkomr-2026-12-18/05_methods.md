# Phase 5: Methods deep-dive

## Topic 1: Magnetic signal by base-minus-54 K subtraction

**What the paper does.** Magnetic satellites are isolated by subtracting a 54 K (above T_N) pattern from a 1.5–1.8 K pattern, on native grids, in HI mode at λ ≈ 2.45 Å, with nuclear scale, angular calibration and profile parameters fixed to each dataset's 54 K refinement (Sec. IV, S4A). The paper states the challenge (satellites are 1–2 % of the nuclear area, 8 % for {211}, so nuclear residuals must be controlled to 0.1–0.2 %), uses long counting times (about 360 h for H1–H3), three independent campaigns, and picks 54 K from the a(T) curve to reduce peak shifts (Sec. III). DMC differences show structured residuals and changes between campaigns (S2, Fig. S3), which the paper reports openly.

**What standard practice requires.** Matched references, subtraction residuals assessed against a model of the nuclear difference (lattice parameter, Debye–Waller and profile changes), and repetition [C-013, unverified].

**Assessment.** Sound for HRPT H1–H3 as a method (three campaigns with their own references), with a gap: the nuclear difference (a(54 K) − a(2 K) ≈ 7×10⁻⁵ Å, Fig. 2, and the Debye–Waller change of B between 2 and 54 K) is not modelled, and residuals on the {110} flank (Fig. 5a, F-02) are described only for other campaigns.

**Claims affected.** B-01, B-03, D-01, D-03, F-02.

**What would close it.** Residual-subtraction model including the measured a(T) and B(T), shown against the data.

## Topic 2: Satellite-group intensities and model comparison

**What the paper does.** 296 reflection entries are grouped into 18 powder positions with one free coefficient each, plus a quadratic background, by weighted linear least squares; the ideal helix has one amplitude and k (Eq. S4, S5). Reduced χ² of the two are compared (Table II); the general seven-parameter mLD2 family is searched by simulated annealing and 32 random starts (S7).

**What standard practice requires.** Comparison of nested models by a test that counts the added parameters, and checking that residual structure repeats across independent datasets [C-011, unverified].

**Assessment.** Gap. The reduced-χ² comparison hides ΔS = 41–82 for 17 added parameters (F test p between 2×10⁻³ and 8×10⁻¹⁰, recomputed); the general-family test (Fig. 4) was run only for one dataset, with k fixed at 0.0146743 against that dataset's best k of 0.01520, with earlier nuclear parameters, and its solution (Table S8) predicts about 3 % of I110 at {100} against 0.64(39) % measured (estimate in this review). The paper's own reading of this test (D-07) is careful and correct.

**Claims affected.** D-01, D-06, D-07.

**What would close it.** Tables of ΔS and F per dataset, residuals per group for H1–H4, and the general-family fit repeated with its own k on every dataset including the {100} constraint.

## Topic 3: Absolute moment and its uncertainty

**What the paper does.** m1k from FullProf with the nuclear scale fixed to the 54 K refinement, inverse-variance averaged (0.4371(27)); M = √(3/2) m1k = 0.535(3); the errors are formal and, in S6B, said to exclude nuclear-scale, profile-calibration and subtraction uncertainties; the form factor is not stated; the Mn occupancy was refined to 0.965(14) in a separate fit but the reference model keeps it at 1.

**What standard practice requires.** An absolute moment with an uncertainty that includes scale and form-factor effects and a comparison with independent estimates [C-012, C-013, unverified].

**Assessment.** Gap. An independent recomputation here (standard scattering lengths, the paper's x and B values, an Mn²⁺-like form factor) reproduces Table S6 to about 10 % at 0.535 μB, so the value follows from the data; but the stated 0.6 % error is statistical only, the DMC amplitude is 8 % higher (5.8σ), and the value is 34–39 % above the 0.4 μB (magnetization, p. 1) and 0.385(1) μB ([11], read, C-002) that the paper itself or its references give, a difference left undiscussed.

**Claims affected.** D-03, D-04, D-05.

**What would close it.** A systematic error budget, the form factor named with a test of its effect, and a discussion of the 0.385–0.4 versus 0.535 μB difference.

## Topic 4: Symmetry analysis and the 3+4D construction

**What the paper does.** Irrep analysis for k = (k,k,k) on the Λ line with ISODISTORT; mLD1 excluded by a threefold-symmetry argument; the single-arm MSSG and a non-tabulated four-arm cubic 3+4D group constructed with explicit operators (Table I), the eight-parameter modulation (Eq. 3), reduction to the fixed-phase-sum group and comparison with ISODISTORT (S9, S11), numerical equivalence of R3 and P1 settings (Table S7).

**What standard practice requires.** Group-theoretical derivation of allowed modes with counts that agree with the tables, and consideration of alternative irreps [C-014, unverified].

**Assessment.** Sound. In this review the closure of Table I (144 products), the agreement of its internal permutations with the action on k_j, the covariance of Eq. 3 for random parameters, the equality of Eq. 4 with Eq. 5 and of Eq. 6 with Eq. 5, and the topological charges of Eq. 8 were reproduced to 10⁻¹⁵; the rank-3 null space of Eq. S12–S13 was reproduced. Mixed irreps are not considered, as is customary for a continuous transition.

**Claims affected.** C-01 to C-08, G-01, G-02, G-03.

**What would close it.** Nothing needed; a second, independent derivation of Table I from the irrep matrices would be a robustness check.

## Topic 5: The {100} extinction test and what it bounds

**What the paper does.** DMC base-minus-54 K data, a local weighted fit with a linear background; I100/I110 = 0.0064(39) (S2, Fig. S2).

**What standard practice requires.** A null result stated as a limit; repetition.

**Assessment.** Sound as a measurement (region free of nuclear scattering, χ² = 0.96), with a gap in how the limit is turned into a bound on the model. An estimate in this review (single-arm sum, Lorentz factor, no form factor, approximate) puts 10 % rms departures in the four complex amplitudes at I100/I110 ≈ 0.9 %, so the limit corresponds to departures of 10–15 %. The paper does not give such a conversion.

**Claims affected.** B-03, B-04, C-06, C-07, D-06.

**What would close it.** The conversion, and a second DMC base/warm pair as a repeat.

## Topic 6: Lattice parameter, precision and a(T)

**What the paper does.** a from the merged 2–6 K pattern at 1.155 Å (4.55109(7) Å) and from the HR patterns at 1.494 Å (4.552745(25) and 4.552748(25) Å); a(T) from 110 patterns at 1.155 Å; formal errors that exclude the wavelength (S3A); the text notes that wavelength variations can affect changes of this size.

**What standard practice requires.** A wavelength calibration against a standard, a check of its stability over the scan, and the statistical precision kept apart from the accuracy [C-013, unverified].

**Assessment.** Gap. The two settings differ by 3.6×10⁻⁴ (relative), 65 times the HR formal precision; no standard-based wavelength check or repeat of the scan is shown. The nonmonotonic shape (maximum near 10 K, plateau, drop at 25–29 K) coincides with the transition and is unlikely from a monotonic drift, and the amplitude (7.5×10⁻⁵ relative) is of the order of the rhombohedral-strain sensitivity the paper quotes (6.9×10⁻⁵). The structural claims built on it are judged in E-03.

**Claims affected.** E-02, E-03, E-04, E-05.

**What would close it.** A wavelength-stability test (e.g. a standard measured before and after) and a second warming or cooling scan.

## Topic 7: Statistics and reporting of uncertainties

**What the paper does.** Formal FullProf errors for the nuclear refinements; covariance-propagated counting errors for the satellite fits, "conditional" on fixed lattice, wavelength, profile, k and scale parameters; no scaling by χ²; no bootstrap or repeat-based errors.

**What standard practice requires.** Standard uncertainties that account for serial correlation and fixed-parameter effects, and agreement of replicate values with their errors [C-012, unverified].

**Assessment.** Gap, modest. The three amplitudes agree (χ² = 2.35 for 2 dof) but the three k values do not (χ² = 10.1, 3.2σ H1 versus H2), and the HRPT reduced χ² (1.03–1.39) is above one. The paper names the conditioning in every place it is relevant (S4A, S6B).

**Claims affected.** B-05, B-06, B-07, D-03, E-04.

**What would close it.** Errors that include k–angular-zero correlation and a replicate-based estimate (the three datasets) for k, m and the group intensities.

## Topic 8: Additional scattering and measurement history

**What the paper does.** The 51.5° feature is documented in H0, DMC and H4, excluded from the MnSi analysis, tested for temperature dependence (Fig. 8c) and, in H4, for its reduction after the container was shaken (S4C); the DMC scan histories and profile changes within one 54 K reference are shown (Figs. S3, S7).

**What standard practice requires.** An impurity assignment by indexing and an independent phase characterisation.

**Assessment.** Sound as documentation, gap as assignment: no phase is proposed with its d-spacings, ordering temperature or a laboratory X-ray check, and the DMC campaigns show instabilities (1–1.5 % between histories) of the size of the 25–30 K effects.

**Claims affected.** F-01 to F-06.

**What would close it.** Indexing against candidate phases and a laboratory diffraction pattern of the same powder before and after the neutron runs.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** The SM is appended and complete for everything the main text cites; dataset identifiers (H0–H4, DMC campaigns) are internal. There is no data or code availability statement, and the FullProf input files, the S7 scripts and the raw patterns are not provided.

**What standard practice requires.** A repository or a stated reason, and enough detail to rerun the analysis (the core checklist card C-AVAILABILITY; no outside source is relied on here).

**Assessment.** Gap. The analysis is described in useful detail (Eqs. S4, S5, S7, S15), so much could be reimplemented, but the raw and subtracted patterns are not available.

**Claims affected.** All; none is judged Cannot Evaluate on this ground.

**What would close it.** Deposition of the HRPT and DMC raw patterns and the PCR files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9 |
| P-2 | Code or analysis detail | departs | Topic 9 |
| P-3 | Uncertainty on each quantity | complies | D-05, E-04; Topic 7 |
| P-4 | Uncertainty carried through | departs | D-03, D-04; Topic 3 |
| P-5 | Calibration described | departs | E-04, E-05; Topic 6 |
| P-6 | Control comparison | complies | B-03, F-05; Topics 1, 5 |
| P-7 | Analysis fixed in advance, changes disclosed | not enough detail to tell | D-06; Topics 2, 8 (changes are disclosed, no pre-specification) |
| P-8 | Alternatives tested | complies | C-01, C-06, D-06, D-07, E-03 (departs for F-04, F-05); Topics 2, 8 |
| P-9 | Processing steps described | complies | F-06; Topic 1 |
| P-10 | Unprocessed data shown | departs | E-01, F-01, F-02; Topic 1 |
| P-11 | Robustness to processing choices | complies | B-03, D-07, F-02; Topics 1, 2 |
| P-12 | Evidence matched to tier-3 claims | not applicable | no tier-3 claim in the registry |
| P-13 | Independent lines of evidence | complies | D-08, E-07; Topic 5 |
| P-14 | Conclusions matched to results | departs | D-01, E-03, G-03 |
| P-15 | Values beyond established limits | departs | D-03, E-06, G-06; Topic 3 |
| P-16 | Same samples and values everywhere | complies | A-04, B-08 |
| P-17 | Numbers recomputable | complies | B-01, B-04, B-05, C-08, D-05, E-04, E-08, F-03, G-01 |
| P-18 | Figures show what the text says | complies | E-01, E-05, F-02 |
| P-19 | Separate measurements show different data | complies | B-02, B-06, F-01 |
| P-20 | Number of independent samples | departs | B-02, B-05, B-08 (one powder sample; H1–H3 are repeats) |
| P-21 | Effect sizes with uncertainties | departs | B-03, C-06, D-01, F-04; Topics 2, 5 |
| P-22 | Analysis choices disclosed | complies | D-01, D-06 (fit ranges, exclusions and "earlier H2" are stated) |
| P-23 | Scatter fits the measurement | departs | B-06, B-07, E-05, F-06; Topic 7 |
| P-24 | Uncertainties include systematics | departs | D-03, D-04; Topic 3 |
| P-25 | Model comparison counts parameters | departs | D-01, D-02; Topic 2 |
| P-26 | Magnetic form factor named and tested | departs | D-03; Topic 3 |
| P-27 | Alternative irreps and parameter count | complies | C-01 to C-05; Topic 4 |
| P-28 | Lattice precision with calibration | departs | A-02, E-02, E-03, E-04, E-05; Topic 6 |

## Effect on verdicts

No verdict changed.
