# Review of "Crystal and magnetic structures of MnSi in zero magnetic field: Neutron diffraction and symmetry analysis"

| | |
|---|---|
| Paper | arXiv:2611.11353, v1 (8 Nov 2026), with the Supplementary Material appended in the same PDF |
| Notices on the paper | none found (arXiv abstract page fetched 2026-12-18) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.2 (commit a12d43e), unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0–6, from get_session). Phase 7 verifier, a separate sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5); effort: 10 (the reasoning-effort tag shown to that agent) |
| Tool | Claude Code 2.1.352 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports high-resolution neutron powder diffraction on one polycrystalline MnSi sample. From base-minus-54 K difference patterns, it refines the zero-field magnetic satellites with a symmetry-constrained model and finds that the data are described by an ideal transverse circular helix with one amplitude, 0.535(3) μB per Mn, in the single-arm model, or equivalently by an explicit four-arm cubic 3+4D superspace construction with the same powder profile. The measurements that carry the work hold up: the two {100} satellite groups are absent to about 1.4 % of the {110} satellite area (2σ), the one-amplitude model fits four HRPT datasets with a weighted χ² within 2–5 % of the free-intensity fits, the three HRPT amplitudes agree, the lattice-parameter curve of Fig. 2 is resolved against its bin errors, and the symmetry construction is explicit enough that I could reproduce its closure and the reduction to the tabulated orthorhombic group. Two findings are Major. The quoted uncertainty on the moment is statistical only, the DMC data give an 8 % larger value, and the moment is about 35 % above the 0.4 μB the paper itself cites, without comment. The cubic metric does not favour the four-arm over the single-arm model: equal single-arm domains give the same isotropic average, as the paper concedes in Sec. VII, yet the conclusion calls the metric an argument in favour of the cubic 3+4D description. Two further points were rated Major in Phase 3 and were lowered in Phase 7 because the paper states the limit itself: "dictates" holds only inside the eight-parameter mLD2 family and for exact zero (Sec. IV C, p. 9), and wavelength drift is not excluded in the lattice-parameter scan (Sec. III, p. 4). The most important single reason for caution is that the headline moment and the model choice are quoted more precisely and more strongly than the systematic evidence allows.

**In plain language.** MnSi is a magnet whose atomic moments twist into a slow spiral. The authors used neutrons on a powder sample to measure weak magnetic peaks next to much stronger ordinary peaks, and showed that a simple spiral with one adjustable strength describes them well. They also built a more elaborate description in which four spirals overlap; powder data cannot tell the two apart, and the authors say so. The measured spiral strength is stated more precisely than the data justify, and it is notably larger than earlier estimates, which the paper does not discuss.

## 2. What the paper establishes

- The first satellites around {100} are not detected, with an upper limit of about 1.4 % of the {110} satellite area at 2σ, in a region with no allowed nuclear peak (C-01).
- The one-amplitude ideal helix reproduces the magnetic satellite intensities in four HRPT datasets with a weighted χ² of 1.07–1.14 against 1.03–1.10 for 18 free intensities (C-04, C-05). The difference is formally significant but is of the size of the subtraction systematics. The data are consistent with the ideal helix and do not exclude small departures, as the paper says (C-06, E-05, E-06).
- The three HRPT amplitudes agree: 0.4410(56), 0.4426(57), 0.4372(33) μB (weighted mean 0.4391(25) μB, χ² = 0.82 for 2 degrees of freedom; E-02); a fourth HRPT dataset after the sample was shaken gives 0.533(8) μB for the moment (G-04).
- An independent estimate from the paper's own satellite-to-nuclear ratios gives 0.52–0.58 μB, so the refined value follows from the intensities under the stated model (E-01).
- The explicit twelve-operator 3+4D construction is closed under composition, its phase-sum bookkeeping agrees with the supplement, and the fixed-phase-sum subgroup reduces to the tabulated orthorhombic group (D-03, D-05, D-06). The four-arm field and the one-arm field have the same powder profile, a mean-square moment of 6 m4k² and a maximum of 4 m4k, which I reproduced numerically (E-03, E-04); the eight zeros of the four-arm field and their charges also reproduce (F-02, F-03).
- The paper is open about its limits: single-arm and four-arm models cannot be separated, the cubic metric is not a quantitative test, the subtraction leaves residuals, the general-model improvement is not unique, and the extra 51.5° feature is excluded from the analysis (E-03, C-06, E-06, G-01).
- The crystal structure refinement, the Mn occupancy of 0.965(14) with its caveat, and the formal lattice-parameter precision of 5.5 × 10⁻⁶ are correct as stated (B-01, B-03, B-07, B-08).
- Within the eight-parameter first-harmonic mLD2 family, exact extinction of both {100} satellite groups selects the ideal transverse circular helix; the paper states that this is "within the model of Sec. IV B" and that small departures are not excluded (C-03).
- The lattice parameter rises from 3 K to about 10 K (7–9 × 10⁻⁵ Å, 5–8 bin errors), falls by 3.1 × 10⁻⁴ Å to TN (3.4 × 10⁻⁴ Å to the minimum at 36–39 K), has a shallow minimum at 30–40 K and rises above, as read from Fig. 2; the paper itself says wavelength variations of this size are not in the pointwise errors (B-09).

## 3. Main problems

### 3.1 Critical

No finding is Critical. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: The headline moment of 0.535(3) μB is more precise than the evidence and unreconciled with earlier values (E-01)

The inverse-variance mean and the conversion (0.4371(27) × √1.5) reproduce, and my independent calculation from the Table S6 area ratios gives 0.52–0.58 μB (re-derived independently in Phase 7: 0.57, 0.58, 0.55, 0.52 μB for {110}, {111}, {210}, {211}), so the number follows from the intensities. The stated error of 0.003 μB is, in the paper's words in the supplement (S6B), a "conditional statistical" error excluding nuclear-scale, profile and subtraction uncertainties; the abstract and Sec. IV C give it without that qualification. The DMC amplitude, 0.4729(56) μB, corresponds to 0.579 μB, 8 % higher and 5.5σ from the HRPT mean (A-05), and the Mn form factor and FullProf normalisation are not stated. The paper quotes about 0.4 μB from magnetization (Sec. I, p. 1) and does not compare it with its own value; the opened muSR study [11] fits 0.385(1) μB (C-001). The new value is 34–39 % above these, about 1.8 in intensity. Resolution: state the form factor and the normalisation, include the HRPT–DMC spread in the uncertainty, and discuss the excess over the magnetization moment. The 0.874(5) μB value (E-04) carries the same caveat.

#### I-2: The cubic metric does not favour the four-arm over the single-arm model (B-06)

The argument is: a single arm should give a rhombohedral distortion (B-04); none is resolved (B-05); the four-arm state is "cubic". But the paper's own Tables S10 and S11 show that the cubic operations that change the phase sum Σ are not symmetries of any single four-arm configuration, whose symmetry is the orthorhombic group 19.3.146.7.m26.2 with basic group P2₁2₁2₁. That group allows orthorhombic strain, as observed in MnGe [C-002]. The only route to a cubic average is the isotropy of ⟨M_iM_j⟩ for four equal arms (Sec. VII, p. 16), which the paper says is shared by equally populated single-arm domains. Sec. III itself says that distinguishing the models "requires comparing the theoretically predicted magnetostrictive distortion with a quantitative experimental detection limit", and none is given: the sensitivity figure ε_sens = 6.9 × 10⁻⁵ is said in S3A not to be a bound on rhombohedral strain, and no R3 refinement is reported, although one was done for MnGe. The paper states this limit in Secs. III and VII; the conclusion (p. 17) nevertheless offers "a structural argument in favour of the cubic 3+4D description among models giving comparable diffraction fits" without it, and those models include equally populated single-arm domains. That is why the finding stays Major; the abstract's "structural motivation" is closer to what stands. Resolution: a predicted strain for a single-domain single-arm state from known elastic and magnetoelastic constants, against an R3 limit from the HR data.

## 4. Minor and cosmetic points

- C-03 (Supported; was Major in the draft): "dictates" holds within the eight-parameter mLD2 family and for exact zero intensity. The paper states this scope in Sec. IV C (p. 9: "Within the model of Sec. IV B"; "cannot exclude small departures"), in S6A and in Sec. IV D (p. 12), and the abstract goes on to say only that the data "support this ideal limit". What remains is H-02: the DMC limit is not translated into a bound on departures, and the general solutions of S7 (unequal amplitudes 0.515(32), 0.367(38), 0.546(54), 0.377(58) μB, χ² = 1.1693 against 1.1785) must have nonzero {100} intensity because the null space of S6A is one-dimensional, but how large it is is not stated.
- B-09 (Supported; was Major in the draft): from Fig. 2 the rise from 3 K to 10 K is 7–9 × 10⁻⁵ Å, 5–8 bin errors (the draft had read it as 2–3). What remains is the caveat that the paper states itself (Sec. III, p. 4): wavelength variations of this size are not in the pointwise errors, the scan "is consistent with a nonmonotonic lattice response" and does not establish a transition near 10 K. Scan order, thermometry and a lattice standard are not documented; the two settings differ in absolute a by 3.6 × 10⁻⁴ (66 times the formal error; B-03).
- A-05 (Minor): the conclusion's "independent diffraction datasets yield consistent … amplitudes" omits the DMC dataset, whose amplitude is 8 % higher (5.5σ) and whose χ² is 8–16.
- B-05 (Minor): "No such distortion is detected" carries no limit on the rhombohedral angle (no R3 refinement; ε_sens is not a bound).
- B-10 (Minor, Cannot Evaluate): the comparison with Matsunaga et al. could not be checked (source not opened).
- C-04 (note, Supported): the ideal fit's excess S over the free fit is 41–82 for 17 extra parameters (about 4σ–11σ by χ² statistics, my estimate). The paper gives no significance; it reports χ² values that "approach" each other.
- D-04 (Minor): "8 against 24" compares one irrep (mLD2) with the MSSG's modes from three irreps (S9C last paragraph).
- G-03 (Minor): the identification of the 51.5° feature as a magnetic minority phase or an oxide is a conjecture; reference-profile changes within one measurement (Fig. S3) are another documented source of difference features.
- H-01 (Minor, Cannot Evaluate): the priority of the refinement could not be checked against the sources that were not opened.
- H-02 (Minor): "stringent constraints" from the {100} test is not quantified against the allowed departures.
- A-06 (Cosmetic): "Q ≃ 0.5–3.8 Å⁻¹" is the fitted pattern range; the satellites span 1.4–3.4 Å⁻¹.
- Other observations that bear on no verdict: k for H1, H2, H3, DMC and H0 differs by 3–4 combined standard deviations for several pairs (0.01433(19), 0.01520(20), 0.01470(12), 0.01510(10), 0.01406(25)); the H3 fit range was restricted to 20°–96° (disclosed in S4A); H3's k is 0.01467(12) in Sec. IV A and 0.01470(12) in Table II (explained in S4A); a private communication [29] supports a step of the construction, but the operators are explicit and I checked them.

## 5. Concerns raised at intake

Not applicable: a standard review; the intake question was not asked because the run was automated.

## 6. References

- [11] Dalmas de Réotier et al. (opened, C-001): supports the description of a small phase shift between Mn orbits (fitted −2.04(11)°) and gives the earlier moment, 0.4 μB and 0.385(1) μB, relevant to I-1; the 0.4 μB it quotes comes, in its own reference list, from a 1966 magnetization study.
- [12] Dalmas de Réotier et al. 2018 (opened in Phase 7, C-010): supports the second muSR source of the small phase shift between Mn orbits.
- [13] Pomjakushin et al., MnGe (opened, C-002): supports the quoted orthorhombic spread (recomputed 1.63 × 10⁻³) and shows the R3 refinement that was not done for MnSi (I-2).
- [28] Petrova and Stishov (opened, C-003) and [25] Reiner et al. (opened, C-004): consistent with their use. [28] shows the length falling on warming to about 31 K and rising above (Fig. 1, 20–40 K only), as Fig. 2 of the paper does above 20 K; neither addresses a maximum near 10 K.
- [7], [8], [9], [27], [36] could not be opened (metadata only; C-005, C-006, C-007, C-008, C-009). Statements resting on them (the historical account, the small-angle premise for excluding mLD1, the comparison of a(T), the magnetoelastic framework) are not verified. [29] is a private communication.
- Every reference with an identifier has a matching record; none carries a notice. The records of the fifteen entries of Appendix B that have an identifier (all but C-014) were re-checked with the lookup script in Phase 7.

## 7. Methods

The magnetic analysis is well disclosed: matched difference patterns at 54 K, three HRPT datasets plus a fourth one after sample handling, DMC as a complementary instrument, and the limits stated in the supplement. Gaps: the Debye–Waller and thermal-diffuse contributions to the nuclear residual are not estimated; the form factor and normalisation of the moment are not stated; the uncertainties are statistical; the model comparison has no stated criterion; the sample's phase content, grain statistics and bulk composition are not reported; the lattice-parameter scan has no wavelength control; and no data repository or code is given. The symmetry work is explicit and checkable, which is its strength.

## 8. What would settle the open questions

Smallest set for the Major findings is items 1 and 3.

1. The moment with a stated form factor and normalisation, with the HRPT–DMC spread in the uncertainty, set against the bulk magnetization and the muSR value for the same sample (I-1).
2. The {100}/{110} intensity predicted by the best general solutions, set against 0.0064(39) (C-03 note, H-02).
3. A magnetoelastic strain estimate for a single-domain single-arm state, against an R3 refinement of the HR data with the rhombohedral angle free (I-2).
4. A repeat of the lattice-parameter scan in warming and cooling order with a lattice standard measured at each temperature (B-09 note).
5. An estimate of the nuclear residual in the difference patterns from the lattice and Debye–Waller changes between 1.5 K and 54 K.
6. A peak list for the 51.5° feature and the phase content of the powder.
7. Deposition of the reduced patterns and refinement files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: cubic metric as a structural argument for the 3+4D description | established in part |
| B-09: lattice parameter nonmonotonic below TN | established (the paper states the wavelength caveat itself) |
| C-01: {100} satellites absent, I100/I110 = 0.0064(39) | established |
| C-03: extinction dictates a transverse circular helix | established (within the stated model family and for exact extinction) |
| C-04: the ideal limit is supported with one amplitude | established |
| D-03: explicit cubic 3+4D construction | established |
| E-01: constant moment 0.535(3) μB per Mn | established in part |
| E-03: identical powder profiles, models not distinguishable | established |
| H-01: first systematic refinement | not established (could not be evaluated: sources not opened) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample preparation | 1 | Supported | none | Medium |
| A-02 | Three HRPT datasets analysed independently | 1 | Supported | none | High |
| A-03 | Magnetic-to-nuclear area ratios | 1 | Supported | none | High |
| A-04 | Subtraction and impurity phases | 1 | Supported | none | High |
| A-05 | Consistency of the datasets | 1 | Partially Supported | Minor | Medium |
| A-06 | Number of groups and Q range | 1 | Partially Supported | Cosmetic | High |
| B-01 | Structural parameters | 1 | Supported | none | Medium |
| B-02 | No resolved peak splitting | 2 | Supported | none | Medium |
| B-03 | Formal precision of the mean lattice parameter | 1 | Supported | none | High |
| B-04 | Expected rhombohedral distortion for a single arm | 1 | Supported | none | Medium |
| B-05 | No rhombohedral distortion detected | 2 | Partially Supported | Minor | Medium |
| B-06 | Cubic metric as structural argument for the cubic 3+4D description | 2 | Partially Supported | Major | Medium |
| B-07 | Mn occupancy | 1 | Supported | none | High |
| B-08 | Near-stoichiometric description | 1 | Supported | none | Medium |
| B-09 | Temperature dependence of the lattice parameter | 2 | Supported | none | Medium |
| B-10 | Comparison with Matsunaga et al. | 1 | Cannot Evaluate | Minor | Low |
| C-01 | The {100} satellites are not seen | 2 | Supported | none | High |
| C-02 | Exclusion of mLD1 | 1 | Supported | none | Medium |
| C-03 | Extinction dictates a transverse circular helix | 2 | Supported | none | Medium |
| C-04 | The ideal limit is supported by the 18 free intensities | 2 | Supported | none | Medium |
| C-05 | Reported χ² values approach each other | 1 | Supported | none | High |
| C-06 | Consistent with exact extinction, small departures not excluded | 1 | Supported | none | High |
| D-01 | Single-arm MSSG | 1 | Supported | none | Medium |
| D-02 | Orbit splitting and parameter count | 1 | Supported | none | High |
| D-03 | The cubic 3+4D operators close | 2 | Supported | none | High |
| D-04 | Eight against 24 parameters | 1 | Partially Supported | Minor | Medium |
| D-05 | Cubic symmetry of the family of phase sections | 1 | Supported | none | High |
| D-06 | Reduction to the tabulated orthorhombic group | 1 | Supported | none | Medium |
| E-01 | Moment of 0.535(3) μB per Mn | 2 | Partially Supported | Major | Medium |
| E-02 | The three HRPT amplitudes agree | 1 | Supported | none | High |
| E-03 | Identical powder profiles for the one-arm and four-arm models | 1 | Supported | none | High |
| E-04 | Four-arm moments from zero to 0.874(5) μB | 1 | Supported | none | High |
| E-05 | Exploratory fits suggest unequal amplitudes | 1 | Supported | none | Medium |
| E-06 | No robust distortion of the ideal helix | 1 | Supported | none | High |
| F-01 | Superspace symmetry does not give a common smooth field | 1 | Supported | none | Medium |
| F-02 | Zeros and charges | 1 | Supported | none | High |
| F-03 | The common phase cannot be translated away | 1 | Supported | none | High |
| F-04 | Topologies are illustrations | 1 | Supported | none | High |
| G-01 | A positive contribution near Q ≈ 2.22 Å⁻¹ | 1 | Supported | none | Medium |
| G-02 | The extra scattering does not follow the MnSi magnetic intensity | 1 | Supported | none | Medium |
| G-03 | A magnetic minority phase from a few coarse grains | 1 | Partially Supported | Minor | Low |
| G-04 | H4 shows a strongly reduced feature and the same amplitude | 1 | Supported | none | Medium |
| H-01 | First systematic refinement | 2 | Cannot Evaluate | Minor | Low |
| H-02 | A sensitive {100} test could already have constrained the model | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Dalmas de Réotier et al., Phys. Rev. B 93, 144419 (2016) [11]; arXiv:1605.00936 | full_text | confirmed |
| C-002 | V. Pomjakushin et al., Phys. Rev. B 107, 024410 (2023) [13]; arXiv:2209.15468 | full_text | confirmed |
| C-003 | A. E. Petrova and S. M. Stishov, Phys. Rev. B 94, 020410 (2016) [28]; arXiv:1606.00154 | full_text | confirmed |
| C-004 | M. Reiner et al., Sci. Rep. 6, 29109 (2016) [25] | full_text | confirmed |
| C-005 | Y. Ishikawa et al., Solid State Commun. 19, 525 (1976) [7] | metadata | unverified |
| C-006 | M. Ishida et al., J. Phys. Soc. Jpn. 54, 2975 (1985) [8] | metadata | unverified |
| C-007 | S. V. Grigoriev et al., Phys. Rev. B 74, 214414 (2006) [9] | metadata | unverified |
| C-008 | M. Matsunaga et al., J. Phys. Soc. Jpn. 51, 1153 (1982) [27] | metadata | unverified |
| C-009 | M. L. Plumer and M. B. Walker, J. Phys. C 15, 7181 (1982) [36] | metadata | unverified |
| C-010 | P. Dalmas de Réotier et al., Quantum Beam Sci. 2, 19 (2018) [12]; arXiv:1810.01328 | full_text | confirmed |
| C-011 | W. C. Hamilton, Acta Cryst. 18, 502 (1965) (benchmark for P-31) | metadata | unverified |
| C-012 | L. B. McCusker et al., J. Appl. Cryst. 32, 36 (1999) (benchmark for P-28) | metadata | unverified |
| C-013 | J. M. Pérez-Mato et al., Annu. Rev. Mater. Res. 45, 217 (2015) [21] (benchmark for P-30) | metadata | unverified |
| C-014 | JCGM 100:2008, Guide to the expression of uncertainty in measurement (benchmark for P-25) | none | unverified |
| C-015 | B. J. Campbell et al., J. Appl. Cryst. 39, 607 (2006) [18] (benchmark for P-32) | metadata | unverified |
| C-016 | J. Rodríguez-Carvajal, Physica B 192, 55 (1993) [17] (FullProf; benchmark for P-26) | metadata | unverified |

## Appendix C: Limits of this review

- Sources not opened: [7], [8], [9], [27], [36] and the benchmark sources of the ad hoc checklist items, C-011 to C-016 (publisher hosts were not reachable from the review and verification environments; only their records were confirmed, and C-014 has no record to look up). Statements that depend on them are marked unverified.
- [29] is a private communication and cannot be read.
- The FullProf and ISODISTORT input and output files and the raw detector patterns were not supplied, so fits could not be re-run; I checked the symmetry construction, the field identities, the moment estimate and the statistics with my own calculations from the printed tables and operators.
- The values read from figures (Figs. 2, 3, 8) carry the reading uncertainty stated in the text.
- No literature search for earlier refinements was able to settle the priority claim H-01.
