# Review of "Surface-Dependent Phonon Dynamics in 9-Armchair Graphene Nanoribbon Arrays"

| | |
|---|---|
| Paper | arXiv:2609.39278v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows the Raman RBLM, D and G modes of five supported 9-armchair nanoribbon films from 70 to 300 K. The main measured result holds: moving one unaligned film from Au to an Al2O3-coated support cuts its D and G temperature slopes by about 80% (B-01), and a smaller expansion mismatch is a reasonable part of the reason (B-02). The G linewidth of the dense aligned film does fall and rise on first heating (D-01). The most important limit is on the closing claim: the data show that the support changes the vibrational response, but do not establish ribbon arrangement as a control, because alignment is never varied alone and coverage rests on one film at each dose (E-01). A smaller point: the model's finding that nearly all the D/G shift is thermoelastic follows from its form, whose anharmonic term hardly varies below 300 K (B-04).

**In plain language.** Narrow carbon ribbons vibrate differently with temperature depending on what they sit on, and the measurements show this clearly. The paper's split of the cause into stretching by the support and the ribbon's own behaviour is decided by the chosen formula more than by the data. The effect of packing the ribbons closer or aligning them is less firmly shown.

## 2. What the paper establishes

- The sample set and its spectra: RBLM, D and G survive both transfer routes (A-01, A-02, A-04), with V's D and G lines clearly broader (A-05).
- Transfer of the same film to the new support reduces the D and G slopes by about 80% (B-01). Using one film before and after is a good control.
- A smaller thermal mismatch is consistent with that change (B-02), and the paper rightly says the split depends on expansion and strain-transfer assumptions (B-03).
- The dense aligned Au film redshifts faster than the unaligned one (B-06); its D/G redshift repeats over one cycle (B-08); fitted and raw slopes agree (B-09).
- Its extrapolated reference frequencies are higher than the low-coverage film's (C-01, C-03); the cited coverage observations are reported correctly (C-05); Fig. 4's error rule is stated (C-04).
- The fitted G width of the dense film has a first-heating minimum that monotonic anharmonic terms cannot produce (D-01, D-03, D-04), and a single G phonon cannot cross the reported gap (D-05).
- Processing is described in detail, raw and processed spectra are shown, data and code are cited, and the model tables reproduce from the stated parameters.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Arrangement is not established as a route (E-01)

II and III differ in alignment, step structure and support together; V is described by the paper as not equivalent to II; I and II are one film each, although their D and G slopes differ by about a factor of two (Table S2), the strongest sign that coverage matters. The G-mode reference offset between I and II exists only below about 135 K (C-02), and an earlier eight-dose series found no dose dependence of the G position on Au(788) at room temperature, though D rose by a few cm^-1 [C-005]. The paper itself asks for data on variability between films (Sec. 3.5), and its conclusions say only "provide a basis"; the abstract's "establish" goes further. Replicate films that vary coverage or alignment with the support fixed would settle it.

## 4. Minor and cosmetic points

- A-03: III's G peak at 95 K is near 1592.6 cm^-1, below the stated 1594-1601 range (Fig. 3). Related: the III G intercept (1594.52) comes from four points and lies above all III G data.
- B-04: the near-total thermoelastic share of the D/G shift is set by the model, not measured. The anharmonic term uses two daughter phonons of about 670-800 cm^-1, barely excited below 300 K; for III G it changes by only -0.050 cm^-1 (+0.039·A3) between 80 and 290 K. With ω0 fixed beforehand, A3 mainly absorbs the offset between ω0 and the data, so the strain coupling takes the whole slope (Table S3, 97.5-105%). For graphene, calculations give a G downshift dominated by four-phonon processes [C-004], about -2 cm^-1 over this range including graphene's own expansion. Rated Minor because the paper says the partition is model-dependent (Secs. 3.3, 3.5, 4) and no conclusion rests on the share. A ribbon-specific intrinsic coefficient, or a refit with other anharmonic forms and free ω0, would resolve it.
- B-05: the RO surface is given bulk sapphire's expansion, although a 40 nm film follows its thick substrate [C-008]. With silicon's measured expansivity [C-003] the Au/RO mismatch ratio becomes about 61 instead of 4.45. The direction of the III to IV result survives; the fitted γ values for the RO films would not. The Au/mica film is likewise given bulk Au's expansion.
- B-07: the low-coverage film, which has only step-edge ribbons, redshifts about half as fast as the dense one, against the step-edge explanation.
- C-02: the G data do not indicate stiffer restoring forces at higher coverage.
- D-02: the D-width dip is about one error bar; the abstract should say it is not resolved.
- E-02: Guo et al.'s values could not be checked.
- Not tied to a verdict: state the criterion for rejecting III data; test laser heating; fit the II G band with two components, since the width drop is a step between 130 and 140 K and the low-temperature line is asymmetric.

## 6. References

Darawish 2024 and 2025 [C-006, C-005] support what they are cited for. Talirz 2017 supports the gap (abstract) [C-007]. Yoon 2011 and Bonini 2007 support the strain relation, Bonini only in part [C-002, C-004]. Guo 2022 [C-009] and Jiang 2009 [C-010], which supplies the ribbon expansion curve, could not be read.

## 7. Methods

Acquisition and processing are documented well. Gaps: calibration and replication for between-film comparisons; undocumented exclusion of III data; substrate expansion inputs; an anharmonic term unable to compete with the strain term; single-Lorentzian linewidths on an asymmetric band. The same-film transfer and the thermal cycle are sound.

## 8. What would settle the open questions

1. (Smallest set for the Major point.) Replicate films at both coverages, and a comparison varying alignment alone.
2. Refit with alternative anharmonic terms and free ω0, ideally against an intrinsic 9-AGNR coefficient.
3. Redo the mismatch with wafer and mica expansion.
4. Two-component G fit and a repeated first-heating series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: about 80% smaller redshift rates after transfer | established |
| B-02: consistent with a thermoelastic contribution | established |
| B-03: split depends on expansion and strain transfer | established |
| C-01: higher extrapolated ω0 in the dense array | established |
| D-01: G width falls then rises on first heating | established |
| D-04: an additional linewidth contribution | established |
| E-01: substrate and arrangement as engineering routes | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Five configurations | 1 | Supported | none | High |
| A-02 | Three rows per terrace | 1 | Supported | none | High |
| A-03 | Frequency ranges at Fig. 1 temperatures | 1 | Contradicted | Minor | High |
| A-04 | Features retained after transfer | 1 | Supported | none | High |
| A-05 | Broadening of V | 1 | Supported | none | High |
| B-01 | 80% smaller redshift rates | 2 | Supported | none | High |
| B-02 | Consistent with a thermoelastic contribution | 2 | Supported | none | Medium |
| B-03 | Split depends on TEC and strain transfer | 1 | Supported | none | High |
| B-04 | Model assigns most D/G shift to strain | 2 | Partially Supported | Minor | High |
| B-05 | Mismatch on the RO support | 2 | Partially Supported | Minor | Medium |
| B-06 | II redshifts faster than III | 1 | Supported | none | High |
| B-07 | Step edges as the basis of stronger constraint | 2 | Unsupported | Minor | Medium |
| B-08 | Redshift persists over cycle | 1 | Supported | none | High |
| B-09 | Data and model slopes agree | 1 | Supported | none | High |
| C-01 | Higher ω0 in the dense array | 2 | Supported | none | Medium |
| C-02 | Stiffer restoring forces with packing | 2 | Partially Supported | Minor | Medium |
| C-03 | G crossing | 1 | Supported | none | High |
| C-04 | Which uncertainty Fig. 4 shows | 1 | Supported | none | Medium |
| C-05 | Earlier intermediate-mode positions | 1 | Supported | none | High |
| D-01 | G linewidth minimum on first heating | 2 | Supported | none | Medium |
| D-02 | Similar D-linewidth variation | 2 | Partially Supported | Minor | High |
| D-03 | Single cubic channel is monotonic | 1 | Supported | none | High |
| D-04 | Additional contribution to linewidth | 2 | Supported | none | Medium |
| D-05 | No single-phonon e-h decay across the gap | 1 | Supported | none | High |
| E-01 | Substrate and arrangement as engineering routes | 2 | Partially Supported | Major | Medium |
| E-02 | Guo et al. values | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Linas et al. 2015 | full_text | confirmed |
| C-002 | Yoon et al. 2011 | full_text | confirmed |
| C-003 | Middelmann et al. 2015 | full_text | confirmed |
| C-004 | Bonini et al. 2007 | full_text | confirmed |
| C-005 | Darawish et al. 2025 | full_text | confirmed |
| C-006 | Darawish et al. 2024 | full_text | confirmed |
| C-007 | Talirz et al. 2017 | abstract | confirmed |
| C-008 | Ponson et al. 2008 | full_text | confirmed |
| C-009 | Guo et al. 2022 | metadata | unverified |
| C-010 | Jiang et al. 2009 | none | unverified |
| C-011 | Liu et al. 2019 | metadata | unverified |
| C-012 | Pamato et al. 2018 | metadata | unverified |
| C-013 | NIST sapphire database | none | unverified |
| C-014 | Overbeck et al. 2019 | metadata | unverified |
| C-015 | Klemens 1966 | metadata | unverified |
| C-016 | Klemens 1975 | metadata | unverified |
| C-017 | Borin Barin et al. 2019 | metadata | unverified |
| C-018 | Cai et al. 2010 | metadata | unverified |
| C-019 | Chang et al. 2014 | metadata | unverified |

## Appendix C: Limits of this review

- The deposited data and code could not be fetched; plot values were read from the figures.
- Guo 2022, Jiang 2009 and Liu 2019 were not read; the NIST sapphire page and Pamato 2018 data were not re-checked. Sources C-011 to C-019 are references of the paper listed in the triage or methods: only their records were looked up, and no finding rests on them.
- The silicon-substrate argument assumes a thick Si wafer under the RO stack, which the paper's description implies but does not quantify; mica's expansion was not checked.
- Checklist benchmarks marked "unverified judgement" rest on field practice, not an opened source.
