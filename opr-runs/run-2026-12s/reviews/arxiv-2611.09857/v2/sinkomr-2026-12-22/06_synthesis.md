# Review of "Energy- and momentum-resolved Cooper-pair emission from a cuprate superconductor"

| | |
|---|---|
| Paper | arXiv:2611.09857, v2 |
| Notices on the paper | none found (arXiv listing, 2026-12-22; v2 comment notes corrections to Figs. 2b and 4e) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two-electron coincidence photoemission from Bi-2212 and a peak at zero pair energy and momentum below Tc that is absent at 200 K, plus a relative-energy width that grows on cooling. The coincidence bookkeeping is sound, and at 8.5 K there is a central excess consistent with predicted pair emission. Its significance is modest (about three to four standard errors by this review's estimate), and counts, signed excess and exposure are not given. The width results are the weakest part: they come from a squared statistic sampled about every 15 meV, without errors on the points, with resolution not demonstrated, and with numbers that differ between text and figure. The mechanism built on them does not follow.

**In plain language.** The experiment tries to catch two electrons knocked out together by one particle of light, which would be a direct look at the electron pairs that carry supercurrent. There is a hint of such a signal, but it needs more data to be convincing. The further claim that the signal's shape reveals how the electrons interact with the material is not supported by what is shown.

## 2. What the paper establishes

- Single-electron ARPES shows the expected Bi-2212 Fermi surface and gap anisotropy (A-01).
- The pulse-offset estimate of accidental coincidences is well designed: the time-of-flight window fits in one period and offset totals scatter as counting noise (A-04, A-05); the repetition-rate model and bootstrap bands are reasonable (A-08, A-09).
- At 8.5 K there is a central P(2) maximum near zero energy and K = 0, and none at the noise floor level at 200 K (B-01, B-03, B-05, B-06 in their narrower forms). This is a worthwhile first indication.

## 3. Main problems

### 3.1 Critical

#### I-1: The temperature dependence of the widths is not established (C-01)

Fitted widths (14-26 meV) are about one to two bins and rest mainly on three points; data points carry no errors; the statistic is nonlinear (A-06). The 8.5 K cut does lie above the others, and the paper's fit errors separate 8.5 from 70 K, but those errors omit counting noise. Fig. 4(f), the drawn curves of Fig. 4(e) and the text give different values (C-03). Resolved by signed-excess profiles with errors, finer binning, matched exposure and a measured resolution.

#### I-2: The many-body mechanism and probe do not follow (D-02, E-02)

No linewidth is calculated. Calculation: independent energy losses w1, w2 give δE+ = -(w1+w2), δE- = -(w1-w2), with equal variances, so ordinary loss to excitations would broaden E+ as much as E-. Keeping E+ sharp needs exchange between the two electrons. Resolved by a computed E+ and E- line shape against temperature, after I-1.

### 3.2 Major

#### I-3: The peak is shown at low significance and without counts (A-07, B-01, B-03, B-06, E-01)

No M0, signed excess or peak-bin counts appear. The estimate z of 3 to 4 assumes Fig. 3c is unrescaled single-bin P(2). The momentum map has no errors and a second pixel at about half the central value. Theory also predicts continua that are not discussed. Resolved by counts, errors, a repeat and a momentum map with references.

#### I-4: The 200 K control is not shown to be equally sensitive (B-05)

Exposure and counts at 200 K are not reported. Resolved by matched-exposure data, ideally also just above Tc.

#### I-5: Resolution and energy zero are not demonstrated (A-02, A-03)

"Better than 15 meV" has no measurement in the paper; the cited instrument manuscript reports under 25 meV for an earlier configuration [C-001]; a rough review fit to Fig. S1a gives a Gaussian sigma of about 16 meV, at a kinetic energy too different to test the two-electron figure. The work function needed to place E = 0 for two electrons is not given. Resolved by edge fits at two-electron kinetic energies.

#### I-6: P(2) is not an intensity (A-06)

It is a squared, noise-weighted excess with a floor near 0.75, so line shapes and widths taken from it are not those of the pair signal.

#### I-7: Total-energy width and exclusion of ordinary causes (C-02, D-01)

The drawn E+ fits grow by 4.6 meV (28%) on cooling and no values or errors are given, so only "no resolved change" stands. Disorder is named in the abstract and not discussed in the body.

## 4. Minor and cosmetic points

- B-02: the text says intensity lies along E- = 0; Figs. 3(a), 4(a) show it elongated across that line.
- C-03: 12 meV in the text against 13.7 meV in Fig. 4(f).
- D-03: intermediate-state scattering is offered as a natural explanation without a computed distribution (same E+ difficulty as I-2); the paper presents it as a scenario beyond its scope.
- B-04: no upper limit for the pair-density-wave null.
- D-04, D-05: the relative-time model has no temperature dependence; the growth argument is speculative.
- D-06: simulation parameters and the construction of the (E1, E2) map are missing.
- D-07: "does not break the Cooper pair" wording.
- D-08: reference 10 does not concern photoemission.
- E-03: priority rests on a limited search and on B-06.
- SI: Eq. (20) and Eq. (2) use different denominators; source data files mentioned in SI III.D are not attached.

## 6. References

[29] does not support the 15 meV figure (manuscript read; corrigendum not read). [33] supports the predicted peak and also predicts continua. [20] was read in abstract only and supports pair emission. [40] supports fluctuations, not their effect on photoelectrons. [10] does not support its sentence. [22] supports the single-pair description.

## 7. Methods

Sound: offset subtraction and its stationarity checks; single-electron orientation. Gaps: squared statistic; resolution and energy zero; counts, matched controls and replication; errors on fitted points; data deposition.

## 8. What would settle the open questions

1. Signed excess with counting errors, exposure and counts for every temperature (smallest set, with 2, for the Critical findings).
2. E- and E+ profiles from that quantity with finer and varied binning, and a repeat cleave.
3. Measured two-electron resolution and work function.
4. Matched-exposure data just above Tc and a momentum map for a reference condition.
5. A calculated temperature-dependent line shape.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Peak at zero energy at 8.5 K | established in part |
| B-03: Pair momentum | established in part |
| B-05: Absence at 200 K | established in part |
| B-06: Cooper-pair interpretation | established in part |
| C-01: Growth of the relative-energy width | not established |
| C-02: Total-energy width | established in part |
| D-01: Exclusion of ordinary explanations | established in part |
| D-02: Collective-excitation mechanism | not established |
| E-01: Probe of pair emission | established in part |
| E-02: Probe of many-body dynamics | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fermi surface by single-electron ARPES | 1 | Supported | none | Medium |
| A-02 | Energy resolution | 2 | Unsupported | Major | Medium |
| A-03 | Energy zero of the two-electron maps | 2 | Unsupported | Major | Medium |
| A-04 | Accidental background from pulse offsets | 1 | Supported | none | High |
| A-05 | Structure of the accidental background | 1 | Supported | none | Medium |
| A-06 | What P(2) measures | 2 | Partially Supported | Major | High |
| A-07 | Sign and size of the excess | 2 | Unsupported | Major | High |
| A-08 | Bootstrap intervals | 1 | Supported | none | Medium |
| A-09 | Repetition-rate model | 1 | Supported | none | High |
| B-01 | Peak at zero energy at 8.5 K | 3 | Partially Supported | Major | Medium |
| B-02 | Direction of the elongation | 1 | Contradicted | Minor | High |
| B-03 | Pair momentum | 3 | Partially Supported | Major | Medium |
| B-04 | Pair-density wave | 2 | Partially Supported | Minor | Medium |
| B-05 | Absence at 200 K | 3 | Partially Supported | Major | Medium |
| B-06 | Cooper-pair interpretation | 3 | Partially Supported | Major | Medium |
| C-01 | Growth of the relative-energy width | 3 | Unsupported | Critical | Medium |
| C-02 | Total-energy width | 2 | Partially Supported | Major | Medium |
| C-03 | Quoted widths | 2 | Contradicted | Minor | High |
| D-01 | Exclusion of ordinary explanations | 3 | Partially Supported | Major | Medium |
| D-02 | Collective-excitation mechanism | 3 | Unsupported | Critical | Medium |
| D-03 | Intermediate-state scattering scenario | 2 | Unsupported | Minor | Medium |
| D-04 | Relative-time model | 2 | Partially Supported | Minor | Medium |
| D-05 | Why the width would grow on cooling | 2 | Unsupported | Minor | Medium |
| D-06 | Simulated peak | 2 | Partially Supported | Minor | Medium |
| D-07 | Why the peak sits at zero | 1 | Partially Supported | Minor | Medium |
| D-08 | Citation of reference 10 | 1 | Unsupported | Cosmetic | High |
| E-01 | Probe of pair emission | 3 | Partially Supported | Major | Medium |
| E-02 | Probe of many-body dynamics | 3 | Unsupported | Critical | Medium |
| E-03 | Priority | 3 | Partially Supported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zwettler et al. 2024, accepted manuscript | full_text | confirmed |
| C-002 | Corrigendum to Zwettler et al. 2024 | metadata | unverified |
| C-003 | Kouzakov and Berakdar 2003 | abstract | confirmed |
| C-004 | Mahmood et al. 2022 (preprint) | full_text | confirmed |
| C-005 | Corson et al. 2000 (preprint) | full_text | confirmed |
| C-006 | Daix et al. 2026 (preprint) | full_text | confirmed |
| C-007 | Wong et al. 2024 (preprint) | full_text | confirmed |

## Appendix C: Limits of this review

Event-level data are not available; values were read from figures or PDF vectors. The publisher version of reference 29 and its corrigendum were not opened. Reference 20 was read in abstract only. The resolution fit to Fig. S1a and the significance estimate rest on stated assumptions and are indications, not reanalyses. Preprints were read in place of journal versions for references 10, 22, 33, 40. No person has checked this review.
