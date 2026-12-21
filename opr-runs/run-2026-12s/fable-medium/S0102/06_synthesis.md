# Review of "Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by µSR and Machine-Learned Muon-Site Calculations"

| | |
|---|---|
| Paper | arXiv:2610.12726, version v1 (8 Oct 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: medium |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports zero-field and longitudinal-field µSR on polycrystalline Ba3HoRu2O9 and zero-field µSR on Ba3GdRu2O9, with a muon-site and dipolar-field calculation, and concludes that the Ho compound has a "multi-scale inhomogeneous" magnetic state, the Gd compound a "homogeneous" one, and that the rare-earth ion tunes between them through competing 4d–4f interactions. The data establish the ordering transitions (near 10 K for Ho, between 12 K and 15 K for Gd), the loss of most of the muon asymmetry below them, and spin dynamics that persist to 2 K in the Ho compound. They do not establish the homogeneous/inhomogeneous contrast. The single most important reason is that in both compounds the signal that would carry the ordered-state field distribution is the part that is lost at the pulsed source, so the interpretation rests on the residual signal and on fit parameters that cannot bear it: the Gaussian term taken as the Gd compound's "narrow static field distribution" corresponds to 1–3 G and is present in the paramagnet at 50 K, and the Redfield "local fields" of 0.8–1.5 kG in Table I, put into the paper's own Eq. 4, give relaxation rates 170 to 1100 times larger than those plotted in Fig. 7. Of 40 claims, 11 are Supported, 14 Partially Supported, 12 Unsupported and 3 Contradicted. All eight outside sources were opened, three in full and five as abstracts.

**In plain language.** Muons implanted in these two magnetic oxides show clearly when each one orders magnetically, and show that in the holmium compound the magnetic moments keep fluctuating even at the lowest temperature measured. The paper goes further and says the holmium compound is magnetically patchy while the gadolinium compound is uniform. The measurements shown cannot tell patchy from uniform, because the instrument used cannot resolve the fast muon signal that would carry that information. A table of fitted numbers that the argument leans on also does not match the paper's own plotted curves.

## 2. What the paper establishes

- **Magnetic order near 10 K in Ba3HoRu2O9, seen locally.** The relaxing asymmetry falls by 73–79 % between about 12 K and 8 K (B-03, Partially Supported only because the paper states "2/3"), and both relaxation rates peak at 10–11 K (B-05). The same maxima appear at 4–8 K under 2000 G (D-08).
- **Magnetic order between 12 K and 15 K in Ba3GdRu2O9.** The asymmetry drops (C-03) and the exponential rate peaks at the 15 K point (C-04), consistent with the 14.8 K bulk anomaly in the literature [C-007].
- **Persistent spin dynamics in the ordered state of the Ho compound.** The residual signal relaxes in zero field down to 2 K and its rate is suppressed by longitudinal field (D-01, D-02). This is the paper's soundest physical result.
- **Fit descriptions.** Two exponentials describe the Ho spectra and an exponential plus a slow Gaussian term the Gd spectra (B-01, C-01), in the sense that the curves pass through the data shown.
- **Methods done well.** Raw spectra with fits are shown for every data set (Figs. 2, 5, 8a); LF field scans were taken at five temperatures spanning both transitions; the neutron structures used as input to the dipolar calculation are traceable to the cited source, which reports the K1 and K2 phase coexistence as stated (F-06, [C-001]); the paper raises the anti-correlation of its fitted amplitudes itself (D-09) and states the instrumental caveat about unresolved precession (B-04), though its conclusions then set both aside.
- **A plausible two-site picture.** Two candidate muon sites offer a reasonable origin for the two relaxation components, which persist to 100 K (E-07, Partially Supported).

## 3. Main problems

### 3.1 Critical

#### I-1: The Redfield table does not reproduce the plotted fits, and the analysis cannot show what is claimed (D-07, D-04, D-06, E-05)

Eq. 4 gives a zero-field rate λ(0) = 2γµ²Hloc²τc. With Table I (for example 1488.2 G and 0.0215 µs at 5 K) this is 691 µs⁻¹; for the five temperatures it is 691, 362, 107, 57 and 47 µs⁻¹. The λ2 data and fitted curves in Fig. 7 sit at 0.61, 0.84, 0.385, 0.31 and 0.275 µs⁻¹. The Hloc values that Eq. 4 needs for the plotted curves are 44–68 G, not 781–1488 G (D-04, Contradicted). The tabulated τc are roughly consistent with the plotted curves (D-05). At 5 K and 10 K the tabulated pairs give γµHlocτc = 2.7 and 1.5, outside the fast-fluctuation range in which the formula applies. Table I has no uncertainties, and at 30–60 K the fits are fixed by the single 3000 G point, where the two fitted amplitudes swap (Fig. 6c–e).

On this rest three conclusions. The abstract's statement that the Redfield analysis demonstrates "strong local magnetic fields and distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity" (D-07, Critical) fails in each part: the strong fields are not what the fits give; a single-τc formula fitted to one component yields one timescale per temperature, and no distributed form is tested; and fields plus dynamics do not imply inhomogeneity. The inference of short-range correlations from a "sizeable" Hloc at 50–60 K (D-06) overlooks that a fluctuating-field amplitude is non-zero for uncorrelated paramagnetic moments. The "excellent quantitative agreement" between Hloc and the calculated dipolar fields (E-05) compares a fluctuating amplitude with a static field, uses the values that do not reproduce the fits, and would hold equally in the paramagnet, where Table I gives 842 G and 781 G.

What would resolve it: the fit function and parameters, with uncertainties, that regenerate Fig. 7; a test against a distributed-τc form; the same analysis well into the paramagnet as a control.

#### I-2: The homogeneous-to-inhomogeneous contrast and its mechanism rest on two endpoints that are not established (F-03, F-02, F-04)

The title and final abstract sentence (F-03, Critical) need a homogeneous Gd state, an inhomogeneous Ho state and a link to 4d–4f competition. The first is not shown (I-4), the second is not measured (I-3), and the third is not tested: the argument on p. 10 is by analogy with other properties and other materials, and the conclusion attributes the behaviour both to "rare earth anisotropy of Ho3+" and to 4d–4f interaction (F-04). A tuning relation across a series is drawn from two members, one sample each. The comparison itself (F-02) is limited: LF data exist for Ho only, the two compounds were measured on different spectrometers with constant backgrounds of 0.907 % and 11 %, and both show the same gross behaviour at their transitions (loss of two thirds or more of the asymmetry and a rate maximum). What stands is that the two compounds have different ordering temperatures and different zero-field line shapes.

What would resolve it: both compounds, and further members of the series, measured on one instrument at a continuous source with a weak-transverse-field volume-fraction scan.

### 3.2 Major

#### I-3: The µSR data do not measure inhomogeneity or a field distribution in the Ho compound (F-01, B-02, B-04, D-03, C-06)

Four observations are offered. (a) Two relaxation components at all temperatures (B-02): they persist to 100 K in the paramagnet, which is what two muon sites predict, and p. 9 of the paper reaches that conclusion itself. (b) No oscillation, read as a broad field distribution (B-04): the paper's calculated fields of 777–1678 G correspond to precession at 10.5–22.7 MHz, which the paper concedes may lie beyond the time resolution at ISIS [C-003]; the conclusion section drops the caveat. (c) Incomplete LF decoupling and residual relaxation, read as coexisting static and fluctuating regions (D-03): static fields plus fluctuations at every muon site give the same signal, and the 73–79 % asymmetry loss indicates that essentially all muons see static fields. No volume-fraction measurement is reported. (d) A temperature-dependent A1/A2 ratio against a "2:1" expectation (C-06): the ratio varies as much above TN1 as below TN2, has no uncertainties, and is formed from anti-correlated amplitudes. The earlier neutron study does report coexisting K1 and K2 phases [C-001]; the inhomogeneity in the headline (F-01) rests on that work, and the present data are compatible with it without adding to it.

What would resolve it: weak-transverse-field volume fractions; zero-field spectra at a continuous source resolving the precession lines; fits with amplitudes constrained.

#### I-4: The Gaussian term is not the ordered-state field distribution of the Gd compound (C-02, C-05, C-07, E-04)

The Gaussian component has σ = 0.105–0.26 µs⁻¹, a field width of 1.2–3.1 G. It is present at 50 K with a larger amplitude than below the transition, and σ decreases on cooling below 15 K (Fig. 3c,d). The paper's own calculation gives 3247.9 G and 5095.2 G at the muon sites (44 and 69 MHz), which it says "aligns perfectly" with the Gaussian relaxation (E-04, Contradicted: the two differ by three orders of magnitude). As in the Ho compound, about two thirds of the asymmetry is lost below the transition, so the ordered-state distribution is unobserved and "homogeneous" is not shown (C-02). The inference that exponential relaxation in Ho means a broader distribution than in Gd (C-05) fails for the same reason. The "perfect match with the 1:2 geometric expectation" (C-07, Contradicted) conflicts with the paper's own result that both Gd sites are 24l, for which its multiplicity argument gives 1:1; A1 and A2 in the Gd fit are in any case an exponential and a Gaussian term, not two sites.

What would resolve it: a continuous-source measurement of the precession and its damping in the ordered state; a test of how the Gaussian term depends on the 11 % background (A-03).

#### I-5: The 46 K energy scale is not located by these data (B-07)

The rates fall smoothly from 20 K to 100 K. The only feature near 46 K is one temperature point at which both rates rise by 20–40 % and the two fitted amplitudes swap (Fig. 3a,b). No asymmetry is lost at 46 K, although [C-001] reports ordered moments of 1.0–1.6 µB between TN2 and TN1; the paper does not discuss this. The literature value is about 50 K [C-001, C-008]; no source is given for 46 K, which coincides with that single point (B-08).

What would resolve it: a finer scan between 35 K and 60 K analysed with a model-independent measure, and continuous-source data to look for weak static fields below 50 K.

#### I-6: The calculations cannot confirm the origin of a field distribution that was not measured, and the Gd calculation rests on an unstated structure (E-06, E-03)

The four calculated Ho fields are compared with no measured static quantity; the K1/K2 coexistence is an input from [C-001], not an outcome (E-06). The site model has no independent validation for these compounds: the method paper's comparison column for both cites the paper under review [C-002]. No site energies, distances or spread over magnetically inequivalent copies are given (E-01, E-02). For the Gd compound no magnetic structure is stated or cited; [C-002] shows that k1 = (0.5, 0, 0) of the Ho compound was assumed, and the moment used, 7.94 µB, is the paramagnetic effective moment, where the ordered moment is 7.0 µB (E-03). The narrower statement that stands is useful: fields of order 1 kG are expected at the candidate sites, which explains why no precession is resolved.

What would resolve it: DFT+µ cross-checks, the full list of fields, a measured Gd magnetic structure, and resolved precession frequencies to compare with.

## 4. Minor and cosmetic points

- A-03: the Gd constant background is 40 % of the signal; its effect on the slow Gaussian term is untested.
- B-03: the asymmetry loss is 73–79 %, more than the "2/3" stated; the difference is not discussed.
- B-06: relaxation persists to 100 K, not only "up to nearly TN1".
- B-08: TN1 is 46 K in the abstract and "below 50 K [18]" in the text; the cited work gives about 50 K.
- D-05: τc has no uncertainties, and at 30–60 K rests on one field point.
- D-09: the statement that amplitude covariance does not affect the interpretation holds for the 10 K results but not for the arguments that use A1/A2.
- E-01, E-02: the moments called "saturation" are the 8.1 K refinements of [18]; one field per site is given.
- E-07: the two-site assignment is plausible but its predicted populations are not compared with the data.
- F-05: the novelty claim is too loosely defined to test, and the phase coexistence itself was reported earlier.
- Cosmetic (Phase 5, Topic 6): the text cites Figs. 5a, 6a, 6(a-e) and 7a-c where the captions put the content in Figs. 6, 7, 7 and 8; Fig. 2a has two curves labelled 2 K; p. 3 says "electric dipolar fields"; Abg takes three values for the Ho sample without explanation.

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

- [18] (C-001), read in full: supports the two transitions, the K1 and K2 structures, their coexistence below TN2 and the moment values used. It gives TN1 as about 50 K, and the moments the paper calls "saturation" are its 8.1 K values. Citation verdict: Supports in part.
- [35] (C-002), read in full (v2): describes the method and reproduces the Ho K1 numbers. It offers no independent validation for the two ruthenates and shows that the Gd calculation assumed the Ho propagation vector. Citation verdict: Supports in part.
- [21] (C-007), abstract only: supports a magnetic anomaly at 14.8 K in the Gd compound. Citation verdict: Supports in part.
- [20] (C-008), abstract only, gives 50 K and 10.2 K for the Ho compound.
- Not read: [36] (the source cited for the Redfield formula), [37] and [38] (cited for amplitude covariance), [22], [39]–[46]. No verdict of Contradicted and no Critical severity rests on them.
- Record checks: 18 of the paper's references were looked up by identifier; 17 match and [22] differs only in year (arXiv posting against journal year). [6] and [22] are cited without volume or page.

## 7. Methods

- Samples (Topic 1): standard route; no characterization shown. Gap.
- Measurement and calibration (Topic 2): raw spectra shown, α given per instrument; background handling, the LF instrument and the pulsed-source frequency limit are not stated. Partly sound.
- Zero-field analysis (Topic 3): transitions soundly identified; the residual signal is over-interpreted and no fit statistics are given. Gap.
- LF and Redfield analysis (Topic 4): sound design; the table and the figure disagree, and the amplitude recovery with field is not analysed. Gap.
- Muon-site calculation (Topic 5): appropriate input for Ho; no validation, energies or spread; assumed structure for Gd. Gap.
- Consistency (Topic 6): figure references, TN1, and the unaddressed 12–46 K range against the neutron moments. Gap, mostly minor.
- Availability (Topic 7): no data statement. Gap.

## 8. What would settle the open questions

Most decisive first. Items 1 to 3 are the smallest set that would resolve the two Critical findings.

1. The Redfield fit function, parameters and uncertainties that regenerate Fig. 7, compared with a distributed-τc model and repeated at 100 K or above as a control (I-1).
2. Zero-field spectra of both compounds at a continuous muon source, resolving the precession lines and their widths in the ordered states and between 12 K and 50 K in the Ho compound (I-2, I-3, I-4, I-5).
3. Weak-transverse-field scans giving the magnetic volume fraction against temperature for both compounds, on one instrument (I-2, I-3).
4. Fits with the two amplitudes fixed to paramagnetic values, with χ² and correlation matrices, and the total relaxing asymmetry with uncertainties (I-3, I-5).
5. Analysis of the initial asymmetry against longitudinal field with the powder expression, as a measure of the static internal field (I-1, I-6).
6. For the calculations: site energies and geometry, fields for all inequivalent copies, a DFT+µ cross-check, and a stated or measured magnetic structure for the Gd compound (I-6).
7. Sample characterization for both batches, and the ISIS data identifiers.
8. Further members of the series, including a non-magnetic Ln, before a trend with the rare earth is drawn (I-2).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: Ho compound has a multi-scale inhomogeneous state with broad field distributions and persistent dynamics | established in part (static order near 10 K and persistent dynamics; not inhomogeneity or field breadth) |
| B-07: µSR identifies two energy scales near 46 K and 10 K | established in part (10 K only) |
| D-07: Redfield analysis demonstrates strong local fields and distributed timescales, confirming inhomogeneity | not established |
| E-06: calculations confirm the broad field distribution arises from coexisting domains at different sites | established in part (kilogauss fields are expected at candidate sites; nothing is confirmed against a measurement) |
| C-02: Gd compound has a homogeneous antiferromagnetic state with a narrow static field distribution | established in part (order near 14.5 K; not homogeneity) |
| F-02: ZF and LF µSR reveal fundamentally different behaviour in the two compounds | established in part (different line shapes and ordering temperatures) |
| F-03: the rare-earth ion tunes the ground state from homogeneous to inhomogeneous via 4d–4f competition | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Synthesis route | 1 | Supported | none | Medium |
| A-02 | Instruments used | 1 | Supported | none | High |
| A-03 | Gd background of 11 % has little effect | 1 | Partially Supported | Minor | Medium |
| B-01 | Two-exponential fits describe Ho spectra | 1 | Supported | none | Medium |
| B-02 | Two components mean a heterogeneous state | 2 | Unsupported | Major | High |
| B-03 | "2/3" asymmetry drop near 10 K | 1 | Partially Supported | Minor | High |
| B-04 | No oscillation means broad field distribution | 2 | Unsupported | Major | Medium |
| B-05 | Rate maxima near 10 K: critical slowing | 1 | Supported | none | High |
| B-06 | Relaxation persists up to nearly TN1 | 1 | Partially Supported | Minor | High |
| B-07 | Two energy scales, 46 K and 10 K, from µSR | 2 | Partially Supported | Major | Medium |
| B-08 | Two orderings, TN1 = 46 K and TN2 = 10 K | 1 | Partially Supported | Minor | High |
| C-01 | Exponential-plus-Gaussian fits describe Gd spectra | 1 | Supported | none | Medium |
| C-02 | Gd: homogeneous state, narrow static field distribution | 2 | Partially Supported | Major | High |
| C-03 | Gd asymmetry reduced below 14.5 K | 1 | Supported | none | High |
| C-04 | Gd rate peak near 14.5 K | 1 | Supported | none | High |
| C-05 | Exponential relaxation in Ho means broader distribution | 2 | Unsupported | Major | Medium |
| C-06 | Ho A1/A2 confirms phase coexistence | 2 | Unsupported | Major | High |
| C-07 | Gd A1/A2 matches a 1:2 geometric expectation | 2 | Contradicted | Major | Medium |
| D-01 | Decoupling incomplete at highest field | 1 | Supported | none | High |
| D-02 | Dynamics survive in the ordered phase | 2 | Supported | none | Medium |
| D-03 | Static and fluctuating regions coexist | 2 | Unsupported | Major | Medium |
| D-04 | Hloc of 1488, 1412, 1102 G | 2 | Contradicted | Major | High |
| D-05 | τc from 0.0215 µs to 0.0053 µs | 2 | Partially Supported | Minor | Medium |
| D-06 | Sizeable Hloc at 50–60 K shows correlations | 2 | Unsupported | Major | Medium |
| D-07 | Redfield analysis confirms inhomogeneity | 2 | Unsupported | Critical | Medium |
| D-08 | Rate maxima at 5–8 K at 2000 G | 1 | Supported | none | High |
| D-09 | Covariance does not affect interpretation | 2 | Partially Supported | Minor | Medium |
| E-01 | Ho sites and K1 fields | 2 | Partially Supported | Minor | Medium |
| E-02 | K2 fields at the same sites | 2 | Partially Supported | Minor | Medium |
| E-03 | Gd sites and fields | 2 | Unsupported | Major | High |
| E-04 | Gd fields align with Gaussian relaxation | 2 | Contradicted | Major | High |
| E-05 | Calculated fields agree with Redfield Hloc | 2 | Unsupported | Major | High |
| E-06 | Calculations confirm origin of field distribution | 2 | Partially Supported | Major | Medium |
| E-07 | Two sites explain two components | 2 | Partially Supported | Minor | Medium |
| F-01 | Ho: multi-scale inhomogeneous state | 2 | Partially Supported | Major | Medium |
| F-02 | Fundamentally different behaviour in the two compounds | 2 | Partially Supported | Major | Medium |
| F-03 | Rare-earth ion tunes homogeneous to inhomogeneous | 2 | Unsupported | Critical | Medium |
| F-04 | Driven by competing 4d–4f interactions | 2 | Unsupported | Major | Medium |
| F-05 | Not reported in any d–f system | 2 | Unsupported | Minor | Low |
| F-06 | Neutron work reports K1/K2 coexistence | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Basu et al., Phys. Rev. B 102, 020409(R) (2020) (paper's [18]) | full_text | confirmed |
| C-002 | Pandey et al., arXiv:2609.17063 (2026) (paper's [35]) | full_text | confirmed |
| C-003 | Blundell, Contemp. Phys. 40, 175 (1999) | full_text | confirmed |
| C-004 | Blundell and Lancaster, Appl. Phys. Rev. 10, 021316 (2023) | abstract | confirmed |
| C-005 | Pratt, J. Phys.: Condens. Matter 19, 456207 (2007) | abstract | confirmed |
| C-006 | Hayano et al., Phys. Rev. B 20, 850 (1979) | abstract | confirmed |
| C-007 | Doi and Hinatsu, J. Mater. Chem. 12, 1792 (2002) (paper's [21]) | abstract | confirmed |
| C-008 | Kushwaha et al., Phys. Rev. B 109, 224418 (2024) (paper's [20]) | abstract | confirmed |

## Appendix C: Limits of this review

- The numerical frequency limit of the EMU and HIFI spectrometers was not verified from an opened source; the review relies on the paper's own statement that precession may lie beyond the ISIS time resolution and on [C-003] for the existence of such a limit.
- [36], cited for the Redfield formula, was not opened; the check of Table I against Fig. 7 uses only the paper's Eq. 4.
- C-004, C-005, C-006, C-007 and C-008 were read as abstracts only. C-006 is named as a second benchmark for checklist item P-24; its abstract confirms only that it is the zero-field study compared with Kubo-Toyabe theory, and no verdict rests on it.
- [35] was read in its second version, dated after the paper under review; the first version was not compared.
- Values read from figures carry the reading uncertainties given in `00_extraction.md`. The raw data are not available, so no fit could be repeated.
- The estimate of the static field expected between TN2 and TN1 (about 300–350 G) is a simple scaling of the paper's calculated fields by the moments of [18] and ignores changes in spin direction; it is offered as an order of magnitude.
- No sample characterization, supplementary material or data files exist to check.
- No person has checked this review.
