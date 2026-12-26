# Review of "Structure-dependent energy transfer of Sm3+ in fluoride hosts: A comparative study of K2YF5, LiYF4, and KY3F10"

| | |
|---|---|
| Paper | arXiv:2612.28448, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures 10 K fluorescence decays of Sm3+ in three fluoride hosts at four nominal concentrations and fits them with a discrete-site cross-relaxation model and with Inokuti–Hirayama continuum models. The qualitative results stand: decays are non-exponential, cross-relaxation grows from K2YF5 to LiYF4 to KY3F10, and the decay data do not fix a multipole exponent. The quantitative description is weaker than the conclusions say. The model misses the data by clear, structured amounts, how the traces were normalised is not stated (some data lie above the model's maximum value), and the fitted exponent and coupling are sensitive to that choice. The finding that KY3F10 has the largest coupling holds across exponents, although Table 3 shows it only at s = 6, which two hosts' own fits reject, and concentrations were not measured. Separately, the statement that discrete and continuum models are not distinguished does not hold for K2YF5.

**In plain language.** The researchers watched how fast samarium ions stop glowing in three crystals; samarium ions that sit close together drain each other's energy. The data show clearly that this happens fastest in one crystal (KY3F10) and more slowly in the others. The exact numbers describing how strongly the ions interact are much less certain than the fits suggest.

## 2. What the paper establishes

- The intended phases formed (A-01), with a LiF second phase in LiYF4; particle sizes differ greatly between hosts (A-03), which the paper itself names as a confound (F-03).
- All traces are non-exponential (B-01) and approach near-exponential decay at long times (B-02).
- Exciting the emitting level directly avoids a rise time (A-05), and weak excitation is a reasonable assumption (A-06).
- The exact product formula (eq. 5) is correct (C-02). One parameter pair per host follows the main concentration trends (C-03). Independent recalculation reproduces the site counts, pair times, near-site fractions, site sums and lifetimes that were rebuilt (D-01, D-04, D-07, E-02, E-03).
- Within the model, millisecond decay comes from donors without near acceptors (D-02) and near pairs act within microseconds to tens of microseconds (D-03).
- Cross-relaxation ranks K2YF5 < LiYF4 < KY3F10 (E-01). Near-site number alone does not explain the difference between LiYF4 and KY3F10 (D-10).
- KY3F10's larger effective coupling, against similar couplings for K2YF5 and LiYF4, holds at s = 6, 8 and 10 (D-08).
- The limits are largely stated: no unique mechanism (C-09), s not constrained (D-05), no reliable absolute yields (E-06). The fit-start test and the continuum comparison are useful checks.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The description is not quantitatively consistent, and depends on an unstated normalisation (F-01)

The LiYF4 5% data in Fig. 9(a) are 1.03 at 32 µs; the fitted curve there is 0.84, and eq. 5 cannot exceed 1. The residual is about 0.2 on a signal of 1, and the sign reverses by 10 ms. At late times the 5% curves miss by factors of about 1.6 (K2YF5), 1.3 (LiYF4) and 1.4 (KY3F10) in Fig. 6, which linear residual panels hide. The paper notes early-time residual structure in LiYF4 but says nothing about normalisation or baseline. In a synthetic test with eq. 5, a 10% scale error moved the best s by one unit and C_CR about threefold (05_methods.md, Topic 3); this shows sensitivity, not the actual error in the data. **To resolve:** state the normalisation, fit an amplitude and offset per trace, show weighted or logarithmic residuals, release the traces.

#### I-2: Continuum and discrete models are distinguished for K2YF5 (C-08)

Tables 2 and 4 give RMS 0.0046, 0.0043, 0.0035 for the configuration model against 0.0086, 0.0077, 0.0054 for IH at the three fit starts. For KY3F10 and LiYF4 the statement holds. The conclusion should be given per host; it would credit the discrete model for K2YF5. The IH fit for K2YF5 is at the s = 10 scan limit, so the scan should be extended.

## 4. Minor and cosmetic points

- D-08 (supported, with a caveat): Table 3 compares s = 6 fits, where the RMS is about three times the minimum for K2YF5 and 1.8 times for KY3F10 (Fig. 7). At s = 8 and 10, converted to the same reference distance, KY3F10 is still largest (about 4 and 9 times K2YF5; K2YF5 values read from the plot), and LiYF4 against K2YF5 goes from 0.7 to about 1.5. Composition was not measured; the effective "10%" values differ from nominal by factors of 0.64 to 1.22. Table 3 repeated over s would help.
- B-03: at 1% Sm, K2YF5 decays faster than LiYF4 (Fig. 6, Fig. 10a), contrary to Sec. 3.2.2.
- A-02: LiF gives two reflections (about 38.7 and 45.0 degrees), not one; its amount is not given.
- A-04: Fig. 5(b) is labelled 5% Sm3+ and the caption says 2.5%; only the K2YF5 positions could be checked.
- C-01: reference [1] does not discuss dielectric screening; [31] supports the difficulty of telling mechanisms apart.
- C-05: the standard errors (below 1%) do not reflect the spread across analysis choices.
- D-09: the ratios 1 : 1.48 : 8.59 are s = 6 model values without uncertainty.
- E-04: the 5% yield agreement with [15] (13% against 12%) disappears with the 100 and 300 µs parameters (about 5.7%).
- D-06, E-05: could not be judged; the sources were not reachable.
- Table 2 and Table 4 give the same RMS, 0.007682, for two different LiYF4 fits; please check.
- Reference [17] is cited as volume 161; the index record gives volume 169.

## 6. References

[17] supports the K2YF5 spectra (read as a preprint). [31] supports the ambiguity statement (abstract). [1] does not support the screening statement (full text). [34] could not be judged from its abstract. [14], [15] and [16], the three works the results are compared with, could not be opened; only their records were confirmed. Records of 36 references match; [17] has a year and volume mismatch; [30] has no identifier.

## 7. Methods

Phase identification, low-temperature direct excitation, the exact configuration average and the sensitivity tests on fit start are sound. Gaps: no composition measurement; normalisation and baseline not described; unweighted linear residuals; no dilute reference for the baseline rate; one sample per composition; no data or code.

## 8. What would settle the open questions

Smallest set for the Major findings: (1) refits with free amplitude and offset and a stated normalisation, with s and C_CR tabulated; (2) the IH scan for K2YF5 beyond s = 10.

Further: ICP composition of all samples and Table 3 at s = 8 and 10; a microsecond-resolution measurement with scatter rejection (filters or a gated detector) to test D-03 and constrain s; a 0.1% sample per host to measure W_R; matched particle sizes or surface-passivated samples to separate surface quenching; a Rietveld LiF fraction.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: non-exponential decay | established |
| D-02: millisecond decay from no-near configurations (model) | established |
| D-03: microsecond near-pair components (model) | established |
| E-01: transfer ranking of hosts | established |
| C-09: no unique mechanism | established |
| D-10: near count alone insufficient | established |
| D-08: host-dependent coupling | established |
| C-08: discrete and continuum not distinguished | established in part |
| F-01: consistent description | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | XRD phases | 1 | Supported | none | High |
| A-02 | LiF impurity | 1 | Partially Supported | Minor | Medium |
| A-03 | Morphology and size | 1 | Supported | none | High |
| A-04 | Spectra consistent with earlier work | 1 | Cannot Evaluate | Minor | Medium |
| A-05 | Direct excitation | 1 | Supported | none | High |
| A-06 | Acceptors stay in the ground state | 1 | Supported | none | Medium |
| B-01 | Non-exponential decay | 1 | Supported | none | High |
| B-02 | Long-time behaviour | 1 | Supported | none | Medium |
| B-03 | Ranking of decay speed | 1 | Contradicted | Minor | High |
| C-01 | Screening and the distance law | 1 | Partially Supported | Minor | Medium |
| C-02 | Exact product removes sampling error | 1 | Supported | none | High |
| C-03 | Joint fit reproduces concentration trends | 2 | Supported | none | Medium |
| C-04 | Selected exponents | 2 | Supported | none | Medium |
| C-05 | Parameter uncertainties | 1 | Partially Supported | Minor | High |
| C-06 | Growth of C_CR with s | 1 | Supported | none | High |
| C-07 | Effective concentration of 10% samples | 1 | Supported | none | Medium |
| C-08 | Discrete and continuum not distinguished | 2 | Partially Supported | Major | Medium |
| C-09 | No unique mechanism | 1 | Supported | none | High |
| C-10 | Hopping term | 1 | Supported | none | High |
| D-01 | Near-site counts | 1 | Supported | none | Medium |
| D-02 | Millisecond decay from no-near configurations | 2 | Supported | none | High |
| D-03 | Microsecond components | 2 | Supported | none | Medium |
| D-04 | Pair-transfer times | 1 | Supported | none | High |
| D-05 | Time resolution limits s | 1 | Supported | none | High |
| D-06 | Limitation not discussed before | 2 | Cannot Evaluate | Minor | Low |
| D-07 | Site sums | 1 | Supported | none | Medium |
| D-08 | Host-dependent coupling | 2 | Supported | none | Medium |
| D-09 | Mean-rate ratios | 2 | Partially Supported | Minor | Medium |
| D-10 | Near count is not enough | 1 | Supported | none | Medium |
| E-01 | Host ranking of transfer | 2 | Supported | none | Medium |
| E-02 | Concentration dependence | 1 | Supported | none | High |
| E-03 | Near fraction robust to fit start | 1 | Supported | none | Medium |
| E-04 | LiYF4 yield comparison | 2 | Partially Supported | Minor | Medium |
| E-05 | K2YF5 literature yields | 1 | Cannot Evaluate | Minor | Low |
| E-06 | No absolute yields | 1 | Supported | none | High |
| F-01 | Consistent description | 2 | Partially Supported | Major | Medium |
| F-02 | Value of the configuration model | 1 | Supported | none | High |
| F-03 | Confounding of particle size | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [14] Khaidukov et al. 2021 | metadata | unverified |
| C-002 | [15] Yamaga et al. 2012 | metadata | unverified |
| C-003 | [16] Martin et al. 2023 | metadata | unverified |
| C-004 | [26] van Wijngaarden et al. 2010 | metadata | unverified |
| C-005 | [17] Chanprakhon et al. (preprint read) | full_text | confirmed |
| C-006 | [31] Luxbacher et al. 1995 | abstract | confirmed |
| C-007 | [1] Hao et al. 2013 | full_text | confirmed |
| C-008 | [34] Förster 1948 | abstract | unverified |

The benchmark sources printed on the core checklist cards were not reopened in this run; no verdict rests on them.

## Appendix C: Limits of this review

- [14], [15], [16] not opened. Searches: OpenAlex, arXiv title search, Semantic Scholar; repository and index pages on hosts this environment could not reach. Their quoted values are unchecked.
- [26] and [28] were not read; no verdict rests on them.
- No raw data or code. Plot readings are by eye from 300–400 dpi renders, about ±15% on log axes.
- Recalculations used recalled lattice parameters (LiYF4 a = 5.164, c = 10.74 Å; KY3F10 a = 11.536 Å, x = 0.2401), because the structure database was not reachable. K2YF5 was not rebuilt.
- The synthetic sensitivity test is noise-free and applies one scale factor to all traces.
- The LiF (111) and (200) positions and the excitation-cross-section estimate use recalled values.
- No person has checked this review.
