# Review of "Long-lived light-driven bimagnons at finite momentum in NiO"

| | |
|---|---|
| Paper | arXiv:2611.17335, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper pumps a NiO film at 0.25 eV and watches Ni L3 RIXS at one momentum. It establishes a pump-induced increase of energy-gain intensity, including at two-magnon energies, lasting tens of picoseconds, and no detectable broadening of the one-magnon peak. It does not establish that this weight is from correlated magnon pairs: it sits on a broad pump-induced change of unexplained origin, its size looks large for the estimated magnon density (a rough estimate made in this review), and no measured quantity separates paired from independent magnons. The delayed 4 ps maximum rests on one point about 2σ above its neighbours, and the 28 ps value depends on the fit.

**In plain language.** The experiment sees a real, long-lasting change in the scattered X-rays after an infrared flash. Whether that change comes from linked pairs of magnetic ripples, as the title says, is not yet shown.

## 2. What the paper establishes

- The equilibrium spectrum shows elastic, one-magnon and weak two-magnon features, consistent with spin-wave energies (A-03, A-04).
- The 0.25 eV pump lies below the d-d and charge-transfer excitations (A-01); no charge-transfer-exciton energy-gain peak appears (B-03).
- The one-magnon width stays within its pre-pump range (C-08); the two-magnon-window weight is back to noise by 200 ps (C-11).
- The time-resolution budget is described in detail (C-12) and the collision-time arithmetic holds for an assumed η (D-03).
- Run-matched differences, disclosed exclusions and run-level errors are done well.

## 3. Main problems

### 3.1 Critical

#### I-1: Correlated bimagnons are not distinguished from other sources of the weight (E-01, B-05, B-04, B-01, B-02, D-04, E-03)

The energy-gain annihilation of two magnons occurs for independent magnons as well as pairs, so persistence of the signal does not show persisting correlation. The assignment to intersite bimagnons uses a 1.20 eV comparison whose difference is centred on the elastic line (Fig. 2a), and a resonance profile integrated from 0 to −0.4 eV (Fig. 2c), which includes elastic and one-magnon weight. One on-resonance and one above-d-d pump energy cannot show that the absorption channel sets the amplitude. The conclusion that pairs do not decay into single magnons, and the finite-momentum coupling statement, inherit this. What would resolve it: 2M-only resonance profiles, fluence and mid-infrared photon-energy series, and a calculation of the RIXS response of correlated versus independent populations.

### 3.2 Major

#### I-2: The gain-side signal is not separated from a broad change, and its size is unexplained (C-01)

The pump-induced change is positive from about +0.75 to −0.3 eV (Figs. 3a, S2) and is attributed to thermalization without a test; a Debye estimate made here gives only ≈45 K. Using the paper's n_mag ≈ 1.2×10⁻³ per Ni and areas read from Figs. 1e and 3e, anti-Stokes/Stokes is about 0.4 (2M window) and 0.06 (1M), roughly 300 and 50 times n for magnons spread over momentum. This is an order-of-magnitude reading-based estimate: concentration near Q0, resonance shifts or a larger absorption would reduce the gap, and it scales inversely with n_mag. What would resolve it: a decomposed fit and an absolute cross-section calculation.

#### I-3: Delayed maximum and the redistribution reading (C-02, D-02)

4 ps exceeds 2 ps by 2.4σ and 6 ps by 1.4σ and was chosen from nine delays; the other points are compatible with a prompt rise and slow decay. Momentum redistribution is inferred from one momentum. Denser delays and a second momentum would settle it.

#### I-4: Lifetime value and the comparison with dephasing (C-03, C-04)

Refitting digitised points gives 17 to 93 ps across reasonable choices of start and offset (27.7 ps for the paper's choice). The "more than two orders" comparison sets a population-type decay against a coherence time of 167 fs in KNiF3 [C-003]; the ratio is 36 at the 2σ lower value of 6 ps. The paper itself notes that dephasing and recovery differ (p3, p8); the rating rests on the uncertainty of the factor.

#### I-5: Long-range order (D-01)

An unchanged width at one short-wavelength momentum does not by itself show long-range order; two-magnon signatures survive above TN in NiO [C-009]. The absorbed energy makes strong demagnetisation unlikely, which is a separate argument. A time-resolved order-parameter probe would settle it.

## 4. Minor and cosmetic points

- C-07: thermalization is offered as likely and not tested (Minor).
- C-09: no fitted post-pump 1M energy is reported; Fig. 3a excludes only shifts of roughly 20 meV or more (Minor).
- A-02: carrier-free pair creation is expected, not measured; no fluence test (Minor).
- C-05: widths and conversion are not given. 28 fs matches a secondary-source RIXS width as h/Γ; the Raman width behind 270 fs was not read (Cannot Evaluate).
- C-06: the Stokes background is flat within errors from 2 to 25 ps.
- C-10: the 6 ps one-magnon maximum is about 1.5σ.
- E-02: no correlation function is measured, so the ultracold-gas analogy is loose.
- E-04: momentum-selective control is not demonstrated.
- E-06: the data deposit could not be opened from this environment.

## 6. References

Bossini 2016 [C-003] and Merzoni 2025 [C-004] support their use (full text). Lorenzana–Sawatzky [C-005] supports the mechanism in part (different system). Dietz [C-001], Newman–Chrenko [C-002], Betto [C-006] and Nag [C-008] could not be read beyond their records; statements resting on them remain unverified. 49 references with identifiers matched their records; refs 9 and 47 carry corrections.

## 7. Methods

Sound: run-matched references, run-level uncertainties, timing correction, resolution budget, 1M width bootstrap. Gaps: no decomposition of the gain side, no fluence, off-resonance or temperature controls, fixed delay order, no absolute-weight check, and model dependence of τ not reported.

## 8. What would settle the open questions

1. (Smallest set for I-1) Fluence series; 2M-window resonance profile with elastic and 1M removed; model of correlated versus uncorrelated populations.
2. Global decomposition of the gain side with absolute weight against n_mag.
3. Denser 0–10 ps and 10–200 ps delays; a second momentum.
4. Time-resolved magnetic diffraction or dichroism; report 1M energies.
5. Deposit raw spectra and scripts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: transient is intersite bimagnons | not established |
| C-01: pump-induced two-magnon energy-gain signal | established in part |
| C-02: maximum at 4 ps | established in part |
| C-03: decay 28±11 ps | established in part |
| C-04: more than two orders longer | established in part |
| C-08: no one-magnon broadening | established |
| D-01: long-range order preserved | established in part |
| D-02: momentum redistribution | established in part |
| E-01: long-lived bimagnon correlations | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | pump below electronic excitations | 1 | Supported | none | Medium |
| A-02 | carrier-free bimagnon creation | 2 | Partially Supported | Minor | Medium |
| A-03 | equilibrium 1M and 2M | 1 | Supported | none | High |
| A-04 | spin-wave energies | 1 | Supported | none | High |
| B-01 | larger anti-Stokes at 0.25 eV | 2 | Partially Supported | Major | Medium |
| B-02 | set by absorption channel | 2 | Unsupported | Major | Medium |
| B-03 | no CT-exciton peak | 1 | Supported | none | Medium |
| B-04 | resonance profile | 2 | Partially Supported | Major | High |
| B-05 | intersite bimagnon assignment | 2 | Unsupported | Critical | Medium |
| C-01 | 2M gain signal | 2 | Partially Supported | Major | Medium |
| C-02 | peak at 4 ps | 2 | Partially Supported | Major | High |
| C-03 | 28±11 ps | 2 | Partially Supported | Major | High |
| C-04 | >100× dephasing | 2 | Partially Supported | Major | High |
| C-05 | 270 and 28 fs | 1 | Cannot Evaluate | Minor | Low |
| C-06 | Stokes background rise | 1 | Partially Supported | Minor | High |
| C-07 | thermalization | 2 | Unsupported | Minor | Medium |
| C-08 | no 1M broadening | 2 | Supported | none | High |
| C-09 | 1M energy unchanged | 2 | Partially Supported | Minor | Medium |
| C-10 | 1M peak at 6 ps | 1 | Unsupported | Minor | High |
| C-11 | noise by 200 ps | 1 | Supported | none | High |
| C-12 | time resolution | 1 | Supported | none | Medium |
| D-01 | order preserved | 2 | Partially Supported | Major | Medium |
| D-02 | redistribution | 2 | Partially Supported | Major | Medium |
| D-03 | collision time | 2 | Supported | none | Medium |
| D-04 | pairs do not decay quickly | 2 | Unsupported | Major | Medium |
| E-01 | bimagnon correlations | 3 | Unsupported | Critical | Medium |
| E-02 | ultracold analogy | 2 | Unsupported | Minor | Medium |
| E-03 | finite-momentum coupling | 2 | Partially Supported | Major | Medium |
| E-04 | momentum control | 2 | Unsupported | Minor | High |
| E-05 | not previously tested | 1 | Supported | none | Low |
| E-06 | data available | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dietz 1971 | metadata | unverified |
| C-002 | Newman and Chrenko 1959 | metadata | unverified |
| C-003 | Bossini 2016 | full_text | confirmed |
| C-004 | Merzoni 2025 | full_text | confirmed |
| C-005 | Lorenzana and Sawatzky 1995 | full_text | confirmed |
| C-006 | Betto 2017 | metadata | unverified |
| C-007 | PEAXIS characterisation preprint (arXiv:1906.09455) | full_text | confirmed |
| C-008 | Nag 2020 | metadata | unverified |
| C-009 | NiO variable-temperature Raman (arXiv:1702.04366) | full_text | corrected |
| C-010 | JCGM 100:2008 (GUM) | metadata | removed |

## Appendix C: Limits of this review

Refs 19, 21, 23, 36 were not read; the Stanford data deposit was not opened; raw data were not reanalysed; values from plots were read by eye (±0.02 units for Fig. 3e, tens of percent for Fig. 1e and S6); refits ignore correlations from shared references; the novelty search was brief; practice-based checklist items are unverified judgement. Cited refs 16, 18, 26, 41 were not opened.
