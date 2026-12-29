# Review of "Cooling of the nuclear spin system in GaAs/AlGaAs semiconductor quantum dots by low-field optical pumping and adiabatic demagnetization"

| | |
|---|---|
| Paper | arXiv:2612.05884v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper polarizes nuclear spins in an ensemble of GaAs/AlGaAs quantum dots optically, demagnetizes them, and reads the nuclear field through the Hanle depolarization of the photoluminescence. It reports two local fields (BL = 14 G, BKL = 43 G), a spin temperature down to 15 μK, and a ratio BKL/BL that departs from expectation. The evidence for a spin temperature and the 14 G local field hold up. The weaker part is what else is derived. The Table 2 temperatures assume an Overhauser scale for g ≈ −0.44 while the paper takes g = −0.1 for these dots, which would raise them about 4.4 times, and they do not follow from Eq. (1) as printed. The Hanle curve shown does not have the functional form used to extract the nuclear field, the fitted 21 G Knight field exceeds the 14 G local field that should contain it, and BKL is poorly fixed by the data.

**In plain language.** Laser light can line up the spins of atomic nuclei inside tiny semiconductor crystals, which amounts to cooling those spins to a very low effective temperature. The experiment shows this cooling effect and how it changes with magnetic field. The quoted temperatures and several derived numbers are much less certain than the text suggests.

## 2. What the paper establishes

- The dot photoluminescence near 767 nm is about 22 % circularly polarized (A-01), and the recovery of that polarization after switching fields tracks a nuclear field (Figs. 3–5).
- A spin temperature is established: after demagnetization through zero field, a nuclear field appears along the new, transverse axis, with the sign set by the cooling field (B-01), and BN/Bx rises as the field is lowered (B-05).
- The spin temperatures reached are in the microkelvin range, as estimates, even after allowing for the problems of Table 2 (B-04).
- The thermodynamic local field is about 14 G (C-02; refits give 12–17 G) and does not fall when the polarization is halved (C-03, in part; E-01).
- The quadrupole interaction is the likely dominant source of that field, by exclusion and by magnitude (E-02); the strain needed is of the order stated (E-05).
- The dependence on the cooling field is S-shaped, offset from zero by an amount that shrinks with pump polarization, with a characteristic field of tens of gauss (D-01, D-02 in part).
- The two-polarization series is a good design: it tests for an electron-induced contribution directly.
- The Knight-field arithmetic in the Appendix holds (D-04), the bulk dipolar values match their source (E-03), and the two mechanisms for a large BKL are offered as untested possibilities (F-06).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The quoted spin temperatures are not consistent with the paper's inputs (B-02, B-03)

- **Scale.** Table 2's θf values are reproduced within 3 % with the Overhauser field of bulk GaAs at full polarization (about 5.4 T with the hyperfine constants of [C-004]): my recomputation gives 54.6 and 32.8 μK against 53 and 32 μK. The paper takes ge = −0.1 for these dots (p. 9; −0.11 in Nguyen et al. [C-006]). The field scales as 1/|g|, so with g = 0.1 it is near 24 T and θf = 240 and 145 μK.
- **Formula.** θi/θf is 1.57 and 4.25 in Table 2, where Eq. (1) gives 1.40 and 3.81. Both printed ratios are matched within 1 % if BL² is left out of the denominator of Eq. (1), which points to an arithmetic slip.
- **The 15 μK.** It is a model value for zero external field, not a measurement. It equals θi × BL/((Bz + Be)² + BL²)^½, which assumes the Knight field vanishes at zero field; with Be kept the same row gives about 26 μK. The paper does not say which is meant.

A sub-millikelvin estimate survives: with g = 0.1 the zero-field value would be roughly 60–110 μK. To resolve: measure ge on this sample, state bN, and recompute with one formula.

#### I-2: The Hanle curve shown cannot calibrate the nuclear field (A-02, A-04)

Fig. 2 falls only from 22.1 % to 19.75 % at ±1700 G. A 1700 G half width therefore implies a constant background of about 17.4 %, which the paper does not mention. Eq. (3), used to convert polarization into BN, has no background. Fig. 3 dips to 15.8 %, below that level, and Fig. 4's 1500 G at Bx = 100 G corresponds in Eq. (3) to 11.7 %. Without a background the dashed curve would need a half width near 4900 G. The Fig. 2 curve was taken at 713 nm and 5 mW, the field data at 671 nm and 3 mW; the stated agreement over ±200 G cannot test it (A-03).

![Hanle curve of Fig. 2](figures/fig2_hanle.png)

*Note the level at ±1700 G, far above half of the zero-field value. From Fig. 2 of Litvyak et al., arXiv:2612.05884v1; cropped.*

This mostly affects the magnitude of BN, and so the temperatures; the widths in field are less sensitive. To resolve: the Hanle curve at the measurement conditions, and the ρ0 and B½ used in each fit (the Fig. 3 example gives about 1000 G with the stated values, not 800 G, A-05).

#### I-3: The fitted Knight field conflicts with the local field (D-03)

By Eq. (1) the demagnetization width is (BL² + Be²)^½, and Eq. (6) counts the Knight part inside BL. Either way the Knight field cannot exceed the 14 G width, yet the fit of Fig. 5 gives 21 G at 22 % polarization. The offsets themselves are visible in the data (zero crossings near −23 and −11 to −14 G) and shrink with polarization. The Appendix estimate for a⊥ = 18 nm is 3–5 G; the paper notes that a⊥ ≈ 8 nm would give 20 G, which would not remove the conflict with the width. To resolve: BN(Bz) for both pump helicities.

#### I-4: BKL and ξ are poorly fixed, and no bulk value is stated (D-02, F-01, F-02)

My refits of points digitized from Fig. 5 give BKL between about 30 and 56 G at 22 % polarization depending on fit range, with systematic residuals of up to about 140 G. At 11 % they give about 42–60 G, depending on how the overlapping crosses are read. With BL between 12 and 17 G, ξ lies between about 3 and 25: probably above the value 3 of the short-correlation-time theory, but 9.4 is not sharp. The abstract says the ratio differs from that "known for bulk GaAs"; no bulk GaAs value is stated, and the one possible source, a conference abstract on GaAs:Mn [C-011], was not accessible. To resolve: fitted uncertainties, residuals and a stated bulk value, or a comparison with theory.

#### I-5: "Cannot be explained" by composition or quadrupole effects is not shown (F-03)

The 1–4 range is cited to a spin-1/2 CdTe study [C-002] and to a conference abstract that could not be opened [C-011]. No calculation for three spin-3/2 isotopes with quadrupole splitting is given.

## 4. Minor and cosmetic points

- F-05: with the paper's formula and numbers, τc = (9.4 − 3)^½ / (3.2 × 10⁸ s⁻¹) = 7.9 ns, not 50 ns, which equals 2π × 7.9 ns. The long-correlation reading survives (ωNf τc ≈ 2.5), and the value is not used in the conclusions. The source's long-τc form would give about 17 ns [C-003].
- A-03: agreement of the two Hanle setups is asserted over a range too narrow to test it.
- A-05: the Fig. 3 nuclear field, about 1000 G from the stated constants.
- A-06: T1 against Bx is not shown.
- B-06: the 0.35 μK extrapolation assumes 14 G where the source's quadrupole splitting suggests a larger field.
- C-01, D-01: Eq. (4) carries an extra 1/kB relative to Eq. (2); Eq. (5) lacks Bx and Be².
- C-03: the two widths agree only to about 20 % (13.8 G and 16.2 G in separate refits).
- E-04: Table 1 gives at most 0.8 G, about 20 times too small to supply 14 G; the text does not say so. Its inputs were not checked.
- E-06: Ref. [26] reports strains two to six times smaller than 4 × 10⁻⁴.
- F-04: the ξ(τc) formula differs from the source preprint.
- G-01: a local field in a quantum-dot ensemble was reported in 2009 (Ref. [21]).
- G-02: "lowest reported" temperature may be superseded by later polarization results.
- Ref. [30] is listed but not cited. The abstract speaks of a three-stage experiment, the text of a two-stage protocol.
- In Table 2 the first row is headed Bz = 43 G where the text means Bz + Be = 43 G.
- No uncertainty is quoted on BL, BKL, Be or any temperature.

## 5. Concerns raised at intake

None (standard review; the run was automated and the intake question was not asked).

## 6. References

Support their use: [12], [21], [29]. Support in part: [8] (temperature yes; dot dimensions not found in the preprint), [13] (method yes; not a ξ bound for this spin system), [26] (g factor and order of magnitude of strain), [28] (trend, not the formula). Could not access: [2] beyond its abstract, [20]. Not opened: [27]. Record checks: 24 matched; [22] has no Crossref record; no notices reported.

## 7. Methods

The two-stage optical protocol, the sweep of both Bx and Bz and the repetition at two pump polarizations are sound and informative. The weak points are the Hanle calibration (M-1), the Overhauser scale against g (M-2), an inconsistent set of model equations (M-3), and no uncertainties, repeat counts, pumping parameters for Figs. 4–5, or data statement (M-5). A dwell-time series would further strengthen the spin-temperature result (M-4).

## 8. What would settle the open questions

The first three resolve most of the Major findings.

1. Hanle curve at the measurement wavelength and power, wide enough to show its baseline, with the constants used in Eq. (3).
2. ge of this sample, bN stated, Table 2 recomputed with one formula including Be.
3. BN(Bz) with both pump helicities, to fix Be from the zero crossing.
4. Uncertainties and residuals for BL, BKL, Be and ξ.
5. Polarization-recovery measurement of τc, and optically detected NMR of the quadrupole splitting.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: spin temperature established in the dots | established |
| B-02: 15 μK reached | established in part (a sub-millikelvin estimate; not the value) |
| B-04: microkelvin range at low or zero field | established (as an estimate) |
| C-02: BL = 14 G | established (no uncertainty quoted) |
| D-02: BKL = 43 G, independent of polarization | established in part |
| E-02: quadrupole contribution predominates | established |
| F-01: ξ ≈ 9.4 exceeds expectation | established in part |
| F-02: ratio differs from bulk GaAs | established in part (differs from theory; no bulk value) |
| F-06: two candidate mechanisms | established (as possibilities only) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | PL polarization at the detection line | 1 | Supported |  | High |
| A-02 | Hanle half width | 1 | Partially Supported | Major | High |
| A-03 | agreement of the two setups | 1 | Unsupported | Minor | High |
| A-04 | conversion of polarization to nuclear field by Eq. (3) | 2 | Partially Supported | Major | Medium |
| A-05 | nuclear field of the Fig. 3 example | 1 | Partially Supported | Minor | High |
| A-06 | recovery time | 1 | Unsupported | Minor | High |
| B-01 | spin temperature established in the dots | 2 | Supported |  | Medium |
| B-02 | 15 μK reached | 2 | Partially Supported | Major | High |
| B-03 | Table 2 temperatures | 2 | Contradicted | Major | High |
| B-04 | microkelvin spin temperature at low or zero field | 2 | Supported |  | Medium |
| B-05 | further cooling by demagnetization | 1 | Supported |  | Medium |
| B-06 | 0.35 μK for the dots of Ref. [8] | 2 | Partially Supported | Minor | Medium |
| C-01 | fit of Fig. 4 to Eq. (4) | 2 | Partially Supported | Minor | High |
| C-02 | BL = 14 G | 2 | Supported |  | Medium |
| C-03 | independence of polarization | 2 | Partially Supported | Minor | Medium |
| D-01 | fit of Fig. 5 to Eq. (5) | 2 | Partially Supported | Minor | High |
| D-02 | BKL = 43 G, independent of polarization | 2 | Partially Supported | Major | Medium |
| D-03 | Knight field 21 and 11 G | 2 | Partially Supported | Major | Medium |
| D-04 | Knight-field estimate | 1 | Supported |  | Medium |
| E-01 | hyperfine contribution small | 2 | Supported |  | Medium |
| E-02 | quadrupole contribution predominates | 2 | Supported |  | Medium |
| E-03 | bulk dipolar value | 1 | Supported |  | High |
| E-04 | electric-field quadrupole estimate | 1 | Cannot Evaluate | Minor | Low |
| E-05 | strain of 4 × 10⁻⁴ | 1 | Supported |  | Medium |
| E-06 | agreement with Ref. [26] | 1 | Partially Supported | Minor | High |
| F-01 | ξ ≈ 9.4 exceeds expectation | 2 | Partially Supported | Major | Medium |
| F-02 | differs from bulk GaAs | 2 | Partially Supported | Major | Medium |
| F-03 | composition and quadrupole effects cannot explain it | 2 | Unsupported | Major | Medium |
| F-04 | ξ = 3 + (ωNf τc)² attributed to Ref. [28] | 1 | Partially Supported | Minor | Medium |
| F-05 | τc ≈ 50 ns | 2 | Contradicted | Minor | High |
| F-06 | two candidate mechanisms | 2 | Supported |  | Low |
| G-01 | first measurement of local fields in a QD structure | 2 | Partially Supported | Minor | Medium |
| G-02 | lowest strong-field spin temperature | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Litvyak et al. 2023, n-GaAs local field | full_text (preprint) | corrected |
| C-002 | Litvyak et al. 2026, CdTe kinetic local field | full_text (preprint) | confirmed |
| C-003 | Smirnov and Kavokin 2025 | full_text (preprint) | confirmed |
| C-004 | Chekhovich et al. 2017 | full_text (preprint) | confirmed |
| C-005 | Ulhaq et al. 2016 | full_text (preprint) | confirmed |
| C-006 | Nguyen et al. 2023 | full_text (preprint) | confirmed |
| C-007 | Auer et al. 2009 | full_text (preprint) | confirmed |
| C-008 | Gammon et al. 2001 | abstract | confirmed |
| C-009 | Chekhovich et al. 2018, gradient-elastic tensor | full_text (preprint) | confirmed |
| C-010 | Millington-Hotze et al. 2024 | full_text (preprint) | confirmed |
| C-011 | Bazhin et al. 2026, GaAs:Mn local fields (conference abstract) | none | unverified |

## Appendix C: Limits of this review

- All full-text sources were read as arXiv preprints; published versions were not opened. F-04 and the F-05 comparison depend on the preprint of Ref. [28]; the 2π error in F-05 does not.
- Ref. [2] was read as an abstract only (its repository host could not be reached from this session). Ref. [20] (C-011) was searched for by title and not found; Refs. [27], [9], [19] and [23] were not opened.
- No raw data are available. Refits use points digitized from Figs. 4 and 5 (about ±10–30 G), unweighted, with a simplified model; they test robustness and do not replace the authors' fits. The 11 % crosses of Fig. 5 overlap near zero and could not be read uniquely.
- The temperature recomputation uses the hyperfine constants of [C-004] (43.5, 43.1, 54.8 μeV); other published values change results by several per cent. The size of the g-factor effect assumes |g| ≈ 0.1, which was not measured on this sample.
- Electric-field results of Table 1 were not recomputed.
- The paper refers to no supplementary material.
