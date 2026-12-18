# Phase 5: Methods deep-dive

## Topic 1: Sample and its characterization

**What the paper does.** One arc-melted, remelted and annealed polycrystalline MnSi sample (Sec. II, p. 2). The crystal structure is refined with full and varied Mn occupancy (Sec. III; Table S4). Impurity-related nuclear scattering is mentioned once (p. 14). No bulk composition, TN of this sample, grain size, texture, powder preparation or phase fractions are given.

**What standard practice requires.** The refined magnetic moment depends on a common nuclear scale, so the phase content, grain statistics and composition of the sample should be stated (P-27, ad hoc; benchmark unverified judgement). The paper's cited defect work [25] (C-004) shows that composition of MnSi near the stoichiometric point affects the transition.

**Assessment.** Gap. The sample is described well enough to be repeated, but its characterization is thin for a quantitative moment.

**Claims affected.** A-01, B-08, E-01, G-03.

**What would close it.** The phase fractions from the refinements, the TN of this sample from the temperature scan or from magnetization, and the powder preparation.

## Topic 2: Magnetic difference patterns and subtraction

**What the paper does.** Base-minus-54 K patterns at λ ≈ 2.45 Å (three HRPT datasets, 358.7 h in total, sum of Table S1 rows: 41.8 + 41.0 + 118.7 + 26.7 + 40.6 + 89.9), with satellite profiles from FullProf fixed to each 54 K nuclear refinement, an 18-group free-intensity decomposition and a quadratic background (Sec. IV A, S4). The paper states the control needed ("residual nuclear contributions … at roughly 0.1–0.2 % of the nuclear area", p. 5), discloses that structured residuals persist at the strong groups (Fig. 3a, Fig. S1, S2) and that profile changes occur within one 54 K reference (Fig. S3). It reports the extra-feature region and excludes it.

**What standard practice requires.** Nuclear residuals from differences in lattice parameter, Debye–Waller factors and thermal diffuse scattering between the two temperatures are estimated and either modelled or bounded (P-26, ad hoc; benchmark unverified judgement). The lattice-parameter mismatch is addressed through the choice of 54 K. The Debye–Waller factor at 54 K (and at 1.5 K) is not reported for the magnetic datasets, and the paper does not estimate its effect on the nuclear residual (I estimate qualitatively that a few per cent of the B change, ΔB ≈ 0.01–0.04 Å² assumed, would change the nuclear {211} intensity by 0.1–0.5 %, which is the stated control level; this is my assumption, not a paper value).

**Assessment.** Largely sound on the method and its disclosure, with a gap in the quantification of the nuclear residual. The paper is open about the limits, and the three HRPT datasets, the extra H4 dataset and the DMC comparison give a reasonable reproducibility test.

**Claims affected.** C-04, C-05, E-01, E-05, E-06, G-03.

**What would close it.** An estimate of the subtraction residual from the nuclear peak shapes (for example the derivative terms from the lattice change and the Debye–Waller change), shown as a band on Figs. 3 and 5.

## Topic 3: Model comparison and uncertainties

**What the paper does.** Weighted-least-squares fits with a one-amplitude ideal helix against 18 free group intensities (Table II, Table S5), a seven-parameter general model with 32 random starts (S7), and simulated annealing. Errors are formal, conditional on fixed lattice, wavelength, profile, nuclear scale and k, and the paper says so (S4A, S6B). I recomputed ΔS = S_ideal − S_free = 41.2, 74.0, 81.8 and 60.3 for H1, H2, H3 and H4 for 17 extra parameters, i.e. 39, 67, 80 and 54 after scaling by χ²_free, against a null expectation of 17 ± 5.8 (my estimate from the χ² mean and sd). The paper states χ² values and does not state a significance or a systematic-error allowance.

**What standard practice requires.** A stated criterion for choosing between models with different parameter counts (P-31, ad hoc; benchmark: W. C. Hamilton, Acta Cryst. 18, 502 (1965), C-011, record only; unverified judgement) and uncertainties that include the dominant systematics (P-25; JCGM 100:2008, C-014, record only).

**Assessment.** Gap. The statistics are disclosed and reproducible from the SM, but the descriptions "approach" and "support" are not accompanied by a test, and the quoted uncertainty on the moment is statistical only.

**Claims affected.** C-03, C-04, C-05, E-01, E-04, E-05.

**What would close it.** The ΔS significance with and without an allowance for subtraction systematics, and uncertainty on the moment that includes the spread between instruments.

## Topic 4: Moment normalization and consistency between techniques

**What the paper does.** The moment is the Cartesian amplitude m converted by √(3/2); the powder-equivalent four-arm amplitude is m/2. The magnetic form factor and the FullProf normalisation are not stated. The moment 0.535(3) μB is not compared with the moment from magnetization or muSR, though the paper itself quotes 0.4 μB in Sec. I.

**What standard practice requires.** Comparison with independent probes of the same moment (P-24, ad hoc; benchmark: [11], opened, C-001, which quotes 0.4 μB and fits 0.385(1) μB).

**Assessment.** Gap. My independent estimate from the paper's own area ratios gives 0.52–0.58 μB with a Mn²⁺ form factor, so the paper's value is reproduced by an independent calculation; the open point is its 35 % excess over 0.385–0.4 μB and the DMC–HRPT spread of 8 %.

**Claims affected.** E-01, E-04, A-05.

**What would close it.** The stated form factor and a quantitative discussion of the excess over the magnetization-derived moment.

## Topic 5: Lattice parameter measurement

**What the paper does.** Rietveld refinement of 110 patterns at λ = 1.155 Å for the a(T) curve (Fig. 2), and of the 1.8 K and 55 K HR patterns at λ = 1.494 Å (Table S3). The paper says errors are formal and that wavelength variations "are not included in the pointwise refinement errors" (p. 4, S3A). It uses a(T) to choose the 54 K reference and checks, in Table S3, that a(55 K) = a(1.8 K) within 3 × 10⁻⁶ Å (formal 3.5 × 10⁻⁵ Å).

**What standard practice requires.** Distinguish accuracy from precision, demonstrate wavelength stability, and show that features are independent of scan order and thermometry (P-28, P-29, ad hoc; benchmark unverified judgement, McCusker et al. 1999, C-012, record only).

**Assessment.** Gap for the fine structure of Fig. 2 (wavelength stability, scan order and thermometry are not documented; the paper states the wavelength caveat itself); sound for the use made of it in choosing the reference. Fig. 2 bin errors are 0.6–3 × 10⁻⁵ Å (Phase 7 reading). The two settings give absolute a differing by 1.65 × 10⁻³ Å (66 times the HR formal error), unexplained in the paper.

**Claims affected.** B-03, B-09, B-10.

**What would close it.** A standard measured at each temperature, the scan order and thermometry, and an account of the offset between the two settings.

## Topic 6: Symmetry analysis and the 3+4D construction

**What the paper does.** Tabulated MSSGs from ISODISTORT for the single arm, and an explicit non-tabulated cubic 3+4D operator set (Table I) that the paper says rests partly on a private suggestion [29]. It reduces the set to the tabulated orthorhombic group (Tables S10, S11), derives the ideal helix by an explicit null-space calculation (S6A), and checks the conversion between hexagonal and cubic settings by matched refinements (Table S7).

**What standard practice requires.** The operators should be explicit and checkable, and conclusions should be tested against competing symmetry-allowed models (P-30, P-32; ref. [21], C-013, record only).

**Assessment.** Sound for the construction itself: I reproduced closure of all 144 products of Table I, the ΔΣ values of S9C, the reduction of operators 1, 2, 11 and 12 to the fixed-section forms of Table S11, the identity of Eq. 6 with the sum of four helices, the rms and maximum moment, and the charges of the eight zeros. A gap in two places: the extinction argument holds only inside the eight-parameter mLD2 family, and the count "8 against 24" compares one irrep with all three.

**Claims affected.** C-03, D-03, D-04, D-05, D-06, E-03, F-01 to F-04, B-06.

**What would close it.** A statement of the {100} intensity predicted by the best general solution, and the parameter count of the 3+3D group restricted to mLD2LE2.

## Topic 7: Additional scattering and measurement history

**What the paper does.** Reports a 51.5° feature in H0 and DMC, absent in H1–H3 and weak in H4 (Sec. VI, S4B, S4C), and a change of the 54 K reference within one measurement (Fig. S3). It keeps the feature out of the MnSi analysis and checks that the H4 amplitude, 0.533(8) μB, agrees with H1–H3.

**What standard practice requires.** A control in which the effect should be absent (P-6): H4 is such a control for the feature. Alternatives (impurity phase, reference changes) should be tested (P-8).

**Assessment.** Sound as disclosure and as a robustness check of the amplitude; the identification of the cause is a conjecture the paper marks as such.

**Claims affected.** G-01 to G-04, A-04, E-01.

**What would close it.** A peak list of the feature and the phase content of the powder.

## Topic 8: Availability of data and code

**What the paper does.** Describes the analysis in detail in the SM (fit equations S1, S4, S5, S7, S15; the PCR-level settings are described but not supplied); no data or code repository and no availability statement.

**What standard practice requires.** Data for the main results in a repository, or a stated reason (P-1, P-2).

**Assessment.** Gap for data availability; the analysis is described precisely enough to be repeated in outline, with the measured patterns the missing item.

**Claims affected.** None directly.

**What would close it.** The reduced HRPT and DMC patterns and the FullProf input files in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Code or analysis detail | complies | Topic 8; S4, S7 |
| P-3 | Uncertainty on headline values | complies | E-01, B-03, C-01 (stated, mostly formal) |
| P-4 | Uncertainty carried through | departs | E-01; Topic 3 |
| P-5 | Calibration described | departs | B-03; Topic 5 |
| P-6 | A control where the effect is absent | complies | C-01; A-04; Topic 7 |
| P-7 | Protection against expectation | not enough detail to tell | Topic 3 (fit windows, H3 range) |
| P-8 | Alternatives tested | departs | B-06; G-03; Topic 7 |
| P-9 | Processing steps described | complies | A-02, C-01; S4 |
| P-10 | Unprocessed data next to processed | departs | G-01 (difference patterns only; raw patterns shown only in Fig. 8 and S3) |
| P-11 | Robustness to processing choices | complies | S2 (backgrounds), S4C (extra feature), B-05 |
| P-12 | Evidence for tier-3 claims | not applicable | none of the claims is tier 3 |
| P-13 | Independent lines of evidence | departs | C-03, E-01 (neutron data only for the structure; muSR and SANS cited) |
| P-14 | Conclusions match results | departs | B-06; H-02; D-04 |
| P-15 | Values beyond established limits | departs | E-01 (35 % above the earlier moment) |
| P-16 | Same values everywhere | complies | A-05, A-06, E-02 (minor: k for H3 given as 0.01467(12) and 0.01470(12), explained in S4A) |
| P-17 | Numbers recomputable | complies | C-05, E-01, E-04, B-03 |
| P-18 | Figures show what the text says | complies | A-06, G-02 |
| P-19 | Separate measurements show different data | complies | A-05 (H1–H3 differ in noise, Fig. S4), G-01 |
| P-20 | Number of independent samples | departs | one sample; stated |
| P-21 | Effect sizes with uncertainties | departs | C-04 (no significance of ΔS) |
| P-22 | Analysis choices disclosed | complies | S4A (H3 20–96° range), S7 |
| P-23 | Scatter fits the measurement | complies | χ² of 1.03–1.14 (C-04); Fig. 2 scatter (B-09) |
| P-24 | Moment compared with independent probes | departs | E-01; Topic 4 |
| P-25 | Uncertainty includes systematics | departs | E-01, A-05 |
| P-26 | Nuclear-subtraction residuals estimated | departs | Topic 2 |
| P-27 | Microstructure and impurity content stated | departs | A-01, G-03; Topic 1 |
| P-28 | Lattice-parameter accuracy against precision | departs | B-03; Topic 5 |
| P-29 | Lattice-parameter anomaly shown independent of drift | departs | B-09 |
| P-30 | Competing models and parameter counts | departs | C-03, D-04, B-06 |
| P-31 | Model preference by a stated criterion | departs | C-04, E-06 |
| P-32 | Model-defining constraints derived | complies | D-01 to D-06 (explicit; checked) |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed two (B-09, C-03); see 07_verification.md.
