# Review of "High-Field Odd-Parity Superconductivity in the Locally Noncentrosymmetric Superconductor CeRh2As2"

| | |
|---|---|
| Paper | arXiv:2612.12788, version v1 (8 Dec 2026), with supplementary materials in the same PDF |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da) |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 75As NMR on one new CeRh2As2 crystal with the field along c, up to 10 T. Below T_SC the As(1) Knight shift drops at 1.2, 4.5 and 6 T but not at 8 or 10 T, while superconductivity persists to ~13 T; antiferromagnetic (AFM) order persists inside the high-field phase SC2 up to between 6 and 8 T, where phase I also ends. From this the authors conclude that the low-field state is even parity and the high-field state odd parity, that a region between H* ~ 4 T and H0 ~ 7 T contains coexisting even- and odd-parity components tied to the AFM order, and that the work is definitive evidence for a field-driven parity transition. The measurements themselves hold up: the reduction at low field, its absence at 8 T (to about 0.015%), the RF-heating check at 8 T, and the Pauli-limit arithmetic all reproduce. What does not hold as written is the step from these data to "definitive" evidence and to a "region of coexistence". The single most important reason is that the change in spin susceptibility occurs between 6 and 8 T, not at the established SC1-SC2 boundary H*, and coincides with a change of magnet and alignment (setup 1 below 7 T, setup 2 above), with no field measured in both.

**In plain language.** In this material superconductivity changes character at about 4 tesla, and theory says the high-field form should have a different symmetry ("odd parity") that would leave a nuclear magnetic resonance signal, the Knight shift, unchanged on entering the superconducting state. The authors see the Knight shift drop at low fields and stay unchanged at 8 and 10 tesla, which fits the theory. But the switch they see happens near 7 tesla rather than 4, and it coincides with the point where they changed to a different magnet, so the measurement cannot yet rule out an instrumental cause. The result is strong support for the theory, not yet proof.

## 2. What the paper establishes

- **Spin-susceptibility reduction at low field.** Below T_SC the As(1) Knight shift falls by about 0.08% at 1.2 T and 0.07% at 4.5 T (about 3 sigma each), starting at T_SC rather than at T0, with the diamagnetic correction negligible (recomputed 0.004%) and heating excluded at these fields (D-03, D-05, A-07). The AFM internal field cannot produce a reduction of this sign (E-01).
- **No reduction at 8 T.** At 8 T the Knight shift shows no drop below T_SC beyond about 0.015%, whichever reasonable normal-state slope is used, with the heat-up test showing the sample stays superconducting under the pulses used (D-04, A-07). This is the paper's key new datum and it stands.
- **Pauli-limit arithmetic.** H_P(0) recomputes to 3.80 T (1.2 T) and 4.06 T (4.5 T), matching the stated 3.9 and 4.0 T and H* (D-10). SC1 behaves as a Pauli-limited, even-parity, singlet-like state (D-11), and SC2 at 4.5 T cannot be a conventional singlet since its own reduction implies H_P ~ 4 T while H_c2 ~ 13 T (D-12). Absence of a reduction at 8 T is consistent with the odd-parity prediction of ref. 2 (D-13).
- **AFM order inside SC2 and its end.** The split As(2) line gives H_int = 27 mT at 1.2 T (stated ~25 mT, B-02); AFM order persists at 4.5 T (B-03) and is absent at 8 T to a bound of about 3 mT (B-04).
- **Phase diagram.** The T0 anomaly is resolved in chi_ac and agrees with published specific heat; phase I extends to ~7 T in this crystal (A-01, A-03, A-04).
- **Sound methods.** The phase-detection heat-up test (following ref. 35, C-011) is the right control and was applied at three fields; the field was calibrated with Cu NMR; misalignment was quantified rather than assumed; the site-selective use of As(1) for the spin susceptibility is well argued (C-06, E-01, E-02). Novelty relative to the earlier 5 T study is accurately stated (E-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**(a) The spin-susceptibility change is not at the SC1-SC2 transition (E-05, E-06).** The abstract says the change in spin susceptibility "distinguishes the low-field and high-field superconducting states". The body says Delta K "shows no discernible anomaly across μ0H∗ ∼ 4 T" (p. 9), and Fig. 3B shows Delta K at 4.5 T equal to that at 1.2 T within errors. The qualitative change lies between 6 and 8 T, inside SC2, near H0 where phase I and AFM end. The data distinguish superconductivity below ~7 T from superconductivity above ~7 T. Resolution: state where the change occurs, or show a change at H*.

**(b) The key change coincides with a change of apparatus (D-14, E-06; Topic 3).** All three Delta K < 0 points were measured in setup 1 (horizontal magnet, theta ~ 1.6 deg) and both Delta K >= 0 points in setup 2 (vertical magnet, theta ~ 7.3 deg). No field was measured in both, although Fig. S2B shows setup 2 was used at ~5.8-6 T. The tilt itself cannot hide a reduction (cos 7.3 deg = 0.992), but the RF frequency, coil filling, mounting and heating all change. Resolution: Delta K at the same field in both setups, or a series across 6-8 T in one setup.

**(c) The even/odd contrast is small (D-09, D-14; refs C-001, C-004).** With K_orb = -0.24% (ref. 24), the 1.2 T reduction is about 4% of the spin Knight shift. Ref. 2 shows that strong Rashba coupling, which ref. 34 says CeRh2As2 needs, makes the even-parity reduction only partial. A smooth Volovik extrapolation of the 1.2 T reduction to H_c2 predicts 0.025-0.034% at 8 T; the measurement gives -0.005 to +0.012% depending on the normal-state slope in Eq. 1, which is not stated. Fig. 3B plots +0.012 +- 0.003%, positive beyond its error bar, without comment. The distinction from a field-suppressed even-parity residual is real but of modest significance once the slope uncertainty is included.

**(d) Heating is untested at 10 T and only bounded at 8 T (A-07, D-08).** Heat-up tests are shown at 1.2, 4.5 and 8 T. At 8 T the chosen power is 2 dB below one that suppresses superconductivity, and the test bounds the electron temperature only below ~0.13-0.15 K (T_c ~ 0.2 K). No test is shown at 6 or 10 T. Ref. 35 (C-011) is the standard case in which an unchanged Knight shift turned out to be heating. The fall of 1/T2 below T_SC at 8 T (Fig. 4) partly answers this.

**(e) Coexistence of even- and odd-parity components is one explanation among several (E-03, E-04).** The "region" rests on two points (4.5 and 6 T). The paper excludes an AFM artefact, argues against d-vector rotation from theory, and calls coexistence "reasonable"; the abstract states it as revealed. No signature of two components is shown, and the data fit equally a parity change near H0 rather than H*. The cited theory (ref. 33, C-007) puts coexistence in a narrow region near the multicritical point and near T_c, not across 4-7 T at 0.06 K. The co-location of the reduction with AFM order holds at the measured fields, but both end in the same 6-8 T gap.

**(f) "The AFM order originates from phase I" (B-06).** The AFM and phase I end in the same field interval in this crystal and both end near 4 T in an earlier crystal; at 1.2 T the line broadening starts at T0. This shows the two coexist and share field limits; a common origin is a reasonable inference, not a demonstration, and the critical fields are not bracketed (no data between 6 and 8 T).

## 4. Minor and cosmetic points

- A-02, B-07: "improved sample quality/homogeneity" is asserted; no RRR, composition or specific heat of the NMR crystal is given.
- A-05: T0 inside the SC state rests on a weak slope change near 7 T in one field sweep.
- A-06: the 1.6 deg angle rests on two points; no uncertainties; Fig. S2 does not name the fitted site (K = 0.8% vs 2.1% suggests different sites).
- B-05: "vanishing around 8 T ... disappears at μ0H0 ∼ 7 T": no point between 6 and 8 T.
- C-02 to C-05: 1/T2 interpretations (phase-I fluctuations, slowing down in field, QCP near 4.5 T) are suggestions on three fields without T1 separation; "critical slowing down below TSC" describes a decrease of 1/T2 and is the wrong term.
- D-01: the two-peak Gaussian model does not describe the split, broad SC-state spectra at 4.5 and 6 T.
- D-07, D-08: "progressively suppressed" rests on one point (6 T); 10 T lacks K(T), spectra and a heating test.
- Consistency: H_c2 given as ~13 T (text), 14 T (SM) and ~12.2-12.8 T (Fig. 3C); "H_int ~ 13 mT" (p. 9) not tied to a field; "As(1)" printed twice in SM p. S3; "early-state sample" for "early-stage" (p. 9); ref. 19 is unpublished.
- The SC1 reduction is ~2.5 times smaller than in the earlier study (ref. 17: ~-0.2%), and ref. 17 attributed the field decrease of |Delta K| to the Volovik effect; the present paper calls its trends "consistent with our previous results" without noting either difference (C-002).
- Error bars: their origin is not stated, and they differ by a factor of ten between 8 T and the other fields.
- Data are promised on publication; none are available now.

## 6. References

- **Supports:** ref. 24 (A_hf values and low-T K_c maximum; C-004), ref. 10 (phase I ends at 7 T in better crystals; C-005), ref. 31 (in-plane d-vector; C-006), ref. 34 (magnetism-linked admixture; C-008), ref. 35 (heat-up method; C-011), ref. 5 (SC2 suppressed by tilt, gone at 35 deg; C-009).
- **Supports in part:** ref. 2 (odd parity: unchanged chi, as cited; even parity: reduced only when Rashba coupling is not large, a condition the paper omits; C-001); ref. 17 (5 T limit and no anomaly at H* supported; larger SC1 reduction and Volovik interpretation not mentioned; C-002); ref. 4 (parity assignment and H_c2 supported; H_c = 31 mT not located in the version read; C-003); ref. 33 (coexistence near H* and near T_c only; C-007).
- **Could not access:** ref. 19 (unpublished NQR study; C-010), on which the magnetic structure and part of the AFM-artefact argument rest.
- **Not read (records only):** refs 12, 18, 20, 23, 27, 28 (C-012 to C-017).

## 7. Methods

- Topic 1 (spectra to Delta K): processing visible at 1.2 and 8 T; slope range for Eq. 1 not stated and the 8 T sign depends on it; 4.5 and 6 T fits not shown in full.
- Topic 2 (RF heating): the right test, applied at three of five fields; the 8 T bound is ~0.13-0.15 K.
- Topic 3 (two setups): theta well determined and too small to matter by itself; no overlap field between setups.
- Topic 4 (samples): one crystal, uncharacterized here; sample-dependence conclusions compare two crystals across studies.
- Topic 5 (derived quantities): H_int, H_P and K_dia all reproduce; H_c2 has three values.
- Topic 6 (1/T2): measurement sound, interpretation suggestive.
- Topic 7 (uncertainties, data): error-bar origin unstated; data not yet available.

## 8. What would settle the open questions

1. **Delta K at one field in both setups** (e.g. 6 T, which setup 2 reached), or a Delta K series at 6.5, 7, 7.5 and 8 T in one setup. *Smallest set for the Major findings (b) and (a).*
2. **Delta K at 8 T with the normal-state slope uncertainty propagated, and at two RF powers.** *Settles (c) and (d) at 8 T.*
3. **Heat-up tests and K(T) at 6 and 10 T.**
4. **A second crystal** measured at 1.2 and 8 T.
5. **Temperature or angle dependence of K at 5-6 T** with a signature that differs between coexistence, d-vector rotation and a parity change at H0.
6. **H_int and T0 at closely spaced fields across H0**, to bracket both critical fields.
7. **1/T1 at a few points and 1/T2 at more fields**, for the fluctuation claims.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-03: Knight-shift reduction below T_SC at 1.2 and 4.5 T | established |
| D-04: no reduction below T_SC at 8 T | established |
| D-11: SC1 is even-parity, spin-singlet-like, Pauli limited | established |
| D-14: compelling evidence for a field-induced transition to odd parity | established in part |
| E-05: spin susceptibility distinguishes low- and high-field SC states | established in part |
| E-03: a region of coexisting even- and odd-parity components | established in part |
| E-04: coexistence region associated with inversion-breaking AFM order | established in part |
| B-06: AFM order originates from phase I | established in part |
| E-06: definitive evidence for a field-driven parity transition | established in part |

## Appendix A: Verdict for every claim

Totals: 21 Supported, 18 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate (41 claims). Severities: 7 Major, 13 Minor, 0 Critical.

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | T0 kink in chi_ac | 1 | Supported | none | High |
| A-02 | T0 visible due to better quality | 1 | Partially Supported | Minor | Medium |
| A-03 | T0 agrees with specific heat | 1 | Supported | none | High |
| A-04 | Phase I robust to ~7 T | 2 | Supported | none | Medium |
| A-05 | T0 inside SC by field sweep | 2 | Partially Supported | Minor | Medium |
| A-06 | Misalignment 1.6 / 7.3 deg | 1 | Partially Supported | Minor | Medium |
| A-07 | RF heating does not destroy SC | 2 | Partially Supported | Major | Medium |
| B-01 | Signal loss, broadening below T0 | 1 | Supported | none | High |
| B-02 | H_int ~25 mT along c | 2 | Supported | none | Medium |
| B-03 | AFM persists at 4.5 T | 2 | Supported | none | Medium |
| B-04 | No AFM at 8 T | 2 | Supported | none | Medium |
| B-05 | AFM ends at H0 ~7 T | 2 | Partially Supported | Minor | High |
| B-06 | AFM originates from phase I | 2 | Partially Supported | Major | Medium |
| B-07 | Sample dependence from homogeneity | 2 | Partially Supported | Minor | Medium |
| C-01 | 1/T2 at 1.2 T | 1 | Supported | none | High |
| C-02 | 1/T2 probes phase-I fluctuations | 2 | Partially Supported | Minor | Medium |
| C-03 | Fluctuations slow in field | 2 | Unsupported | Minor | Medium |
| C-04 | Curie-Weiss-like 1/T2 rise | 2 | Partially Supported | Minor | High |
| C-05 | QCP/CEP near 4.5 T | 2 | Unsupported | Minor | Medium |
| C-06 | As(2) points to AFM fluctuations | 2 | Supported | none | Medium |
| D-01 | Two-Gaussian K extraction | 1 | Partially Supported | Minor | Medium |
| D-02 | Normal-state K decrease | 1 | Supported | none | Medium |
| D-03 | Delta K < 0 at 1.2, 4.5 T | 2 | Supported | none | High |
| D-04 | No reduction at 8 T | 2 | Supported | none | Medium |
| D-05 | K_dia negligible | 1 | Supported | none | High |
| D-06 | No anomaly at H* | 2 | Supported | none | Medium |
| D-07 | |Delta K| suppressed above H* | 2 | Partially Supported | Minor | Medium |
| D-08 | No reduction at 8 and 10 T | 2 | Partially Supported | Minor | Medium |
| D-09 | Not a Volovik effect | 2 | Partially Supported | Minor | Medium |
| D-10 | H_P ~3.9 T matches H* | 2 | Supported | none | Medium |
| D-11 | SC1 even-parity, Pauli limited | 2 | Supported | none | Medium |
| D-12 | SC2 not conventional singlet | 2 | Supported | none | Medium |
| D-13 | Consistent with odd parity | 2 | Supported | none | Medium |
| D-14 | Compelling evidence for odd parity | 2 | Partially Supported | Major | Medium |
| E-01 | Reduction not an AFM artefact | 2 | Supported | none | Medium |
| E-02 | d-vector rotation unlikely | 2 | Supported | none | Medium |
| E-03 | Even/odd coexistence region | 3 | Partially Supported | Major | Medium |
| E-04 | Coexistence tied to AFM | 2 | Partially Supported | Major | Medium |
| E-05 | Spin chi distinguishes SC1/SC2 | 2 | Partially Supported | Major | High |
| E-06 | Definitive parity-transition evidence | 3 | Partially Supported | Major | Medium |
| E-07 | Extension to 10 T | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Maruyama, Sigrist, Yanase, JPSJ 81, 034702 (2012) [ref. 2] | full_text | confirmed |
| C-002 | Ogata et al., PRL 130, 166001 (2023) [ref. 17], arXiv v1 | full_text | confirmed |
| C-003 | Khim et al., Science 373, 1012 (2021) [ref. 4], arXiv v1 | full_text | confirmed |
| C-004 | Kitagawa et al., JPSJ 91, 043702 (2022) [ref. 24] | full_text | confirmed |
| C-005 | Semeniuk et al., PRB 107, L220504 (2023) [ref. 10] | full_text | confirmed |
| C-006 | Cavanagh et al., PRB 105, L020505 (2022) [ref. 31] | full_text | confirmed |
| C-007 | Minamide, Yanase, PRL 134, 026002 (2025) [ref. 33] | full_text | confirmed |
| C-008 | Jakubczyk, Link, Timm, arXiv:2506.08097 [ref. 34] | full_text | confirmed |
| C-009 | Landaeta et al., PRX 12, 031001 (2022) [ref. 5] | full_text | confirmed |
| C-010 | Ogata et al., NQR study, submitted [ref. 19] | none | unverified |
| C-011 | Ishida et al., JPSJ 89, 034712 (2020) [ref. 35] | full_text | confirmed |
| C-012 | Matsubayashi et al., JPSJ 94, 063706 (2025) [ref. 27] | metadata | unverified |
| C-013 | Li et al., PRB 105, 054514 (2022) [ref. 28] | metadata | unverified |
| C-014 | Khim et al., PRB 111, 115134 (2025) [ref. 12] | metadata | unverified |
| C-015 | Khanenko et al., PRB 111, 045162 (2025) [ref. 23] | metadata | unverified |
| C-016 | Ogata et al., PRB 110, 214509 (2024) [ref. 18] | metadata | unverified |
| C-017 | Watanabe, Yanase, PRB 98, 245129 (2018) [ref. 20] | metadata | unverified |

Statements resting on unverified sources: the c-axis orientation and in-plane modulation of the AFM field (ref. 19; used in B-02, E-01, E-04), the muSR comparison (ref. 12; C-02, C-03), the QCP suggestion (ref. 23; C-05), the Volovik benchmarks (refs 27, 28; D-09) and the inversion-breaking symmetry argument (refs 18, 20; E-04). No verdict below Supported rests on them alone, and none is Contradicted or Critical.

## Appendix C: Limits of this review

- Ref. 19, the authors' unpublished NQR study, could not be read; several AFM arguments rely on it.
- Refs 2, 4, 17, 5, 10, 24, 31, 33, 35 were read as arXiv preprints, not published versions; in particular, the published version of ref. 17 may differ from arXiv v1 in its Delta K and H_P values, and the H_c = 31 mT value attributed to ref. 4 was not found in the version read.
- Refs 12, 18, 20, 23, 27, 28 were checked only as records.
- No raw data are available; all values were read from the figures at the PDF's resolution (about +-0.003% in K).
- Run as a single agent: no sub-agent tool was available, so Phase 7 was not done in a fresh context.
- No human expert checked this review.
