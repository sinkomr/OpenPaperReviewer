# Review of "Reducing TLS Losses in Superconducting Circuits Using Solid Neon"

| | |
|---|---|
| Paper | arXiv:2611.15021v1 |
| Notices on the paper | none found (arXiv landing page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that depositing solid neon on NbTiN resonators, warming to room temperature and cooling again raises the internal quality factor Qi, that a second dose raises it further, and attributes this to less two-level-system (TLS) loss after neon moves or removes surface residues. The data do show that some resonators were better after one neon cycle: on device A, 1, 2, 4 and 6 rose by 1.3-1.9 times at single photon and 1.8-3.2 times at n = 1e5, while 7 and 8 fell. A second chip of different film and substrate improved in 6 of 8. In the resonators that improved, the fits support lower TLS loss. The most important limitation is that the headline numbers (4.3 times on average, almost 2 times at single photon, over 10 times at high power) were measured with neon still on the chip, are dominated by two resonators or are maxima, and shrink after removal to a mean of 1.2 (single photon) and 1.6 (n = 1e5). The mechanism is a plausible hypothesis that no measurement on the resonators tests.

**In plain language.** The authors froze neon gas onto tiny superconducting circuits and then let it evaporate. Some circuits lost less energy afterwards, some did not change and some got worse. The biggest improvements quoted were measured while neon was still present. Why it happens is not yet shown.

## 2. What the paper establishes

- On device A, four of eight resonators had higher Qi after one neon deposit-and-evaporate cycle, and the same four rose again with a second dose (B-02, B-03 in part, B-04, B-07, B-08).
- Device B, a different film on sapphire, ended with higher Qi in 6 of 8 resonators (B-11).
- In the resonators that improved, the gain is mainly in the fitted TLS loss, already at single photon (D-01).
- The temperature response of resonator 6 is stronger after the cycle (C-01).
- Methods done well: exclusion rules and counts are stated and consistent with the parameter tables (A-03); the fit parameters are tabulated in enough detail that Fig. 5 and Table V can be recomputed, which this review did.
- The open gap in prior work is described fairly (G-02).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The headline gains are with-neon, high-power or best-case values (B-01, B-05, B-09, B-10)

Fig. 2's end point, the 4.3 times average, the "order of magnitude" and Table V are all taken in cooldown 3 **with neon on the chip**. The abstract speaks of depositing "and subsequently removing" the film. Evaluating the paper's Eq. (5) with its Tables II-IV (this review's calculation; it reproduces Fig. 5a,b) gives these device A ratios to the initial Qi:

| State | n = 1: mean / median / max | n = 1e5: mean / median / max |
|---|---|---|
| cooldown 3, neon removed | 1.16 / 1.14 / 1.85 | 1.60 / 1.40 / 3.19 |
| cooldown 3, neon present | 1.36 / 1.25 / 2.23 | 3.68 / 1.87 / 10.7 |

The measured points of Fig. 2b give the paper's 4.3 (mean); their median is about 1.8, and two resonators reach about 10 and 14 times. Only one evaporation was followed by a measurement, so "repeated freezing and evaporation" is not shown (Table I). Resolution: quote median and range for the neon-removed state at both photon numbers, and measure after removing the second film.

#### I-2: The fitted TLS loss is not comparable across states (D-03, D-04)

All cooldown 1 and 2 fits of resonators 1, 2, 4, 5, 7 and 8 fix Qother at 3e7; later fits find values down to 2.4e5 (Tables II-IV). Moving loss into Qother raises the fitted QTLS even when total loss rises: resonator 8 after removal has Qi 0.46 of initial and QTLS 1.84 times higher. The largest QTLS factors (6 times at single photon, 15 times at n = 1e5) belong to resonator 5, whose measured Qi fell. For the resonators that improved (1, 2, 4, 6) the fall in TLS loss holds (D-01). McRae et al. recommend TLS extraction because power-independent loss changes between cooldowns [C-004], which is why the two must be separated the same way in every state. Resolution: a joint fit across states with common treatment of Qother, with correlations and residuals.

#### I-3: Film effects are not tested for the with-neon gains (E-03)

The introduction rules out cooling of the TLS bath by the neon, and nothing tests it. For the gain that persists after removal no film is present, so the exclusion holds there. It does not cover the further gain measured with neon on the chip, which includes the order-of-magnitude values; a condensed noble gas can change TLS relaxation (liquid 3He, [C-006]). Resolution: measure TLS saturation or bath temperature with and without the film, or restrict the exclusion to the post-removal state.

#### I-4: Contaminant redistribution and removal is a hypothesis, and the AFM does not yet show it (F-01, F-04)

No measurement on the resonators detects residues. The AFM is one hBN flake, a different surface. The two images are not registered: a line feature sits near the left edge before and near the right after, so if it is the same wrinkle the frames are offset by about 3 um. The clusters after treatment appear to hold more material than the dots before (judged by eye), and removal is not shown. There is no control cycle without neon. Warm-up desorption, repackaging, about two months under neon and ordinary cooldown-to-cooldown change [C-004] are not excluded. The authors' earlier preprint states the same interpretation without further data [C-002].

![AFM images and line cuts of the hBN flake before and after the neon cycle](figures/fig6_afm.png)

*What to look at: the diagonal line in (b) and (d) sits at different positions; the line cut in (e) passes between the clusters of (d). From Fig. 6 of Palmer et al., arXiv:2611.15021v1; CC BY 4.0; cropped to panels (b)-(e).*

#### I-5: "Non-destructive" and general applicability are not tested (G-03)

Resonators 7 and 8 lost Qi on both devices. No film property was compared before and after, and no other sensitive material was treated. Resolution: property checks on a sensitive material.

## 4. Minor and cosmetic points

- A-01, A-02: deposition dose, any anneal and frequency shifts are not reported. The authors' related preprint found that a 12 K anneal changed the outcome strongly [C-002], so this matters for reproduction.
- A-04: device B is called "identical"; it is 12 nm NbTiN on sapphire, against 40 nm on silicon.
- B-06: resonator 1 is said to rise from 4.7e5 to 1.4e6 (190%). 4.7e5 is the cooldown 2 value with neon; the initial value is 6.3e5 (Fig. 3a, Table II), so the gain is 1.37e6/6.28e5 = 2.18 (about 120%), or 1.12e6 (about 80%) after removal.
- B-03: resonators 7 and 8 fell by 28-54%, not "slightly".
- C-02, C-03: temperature sweeps are shown for five resonators only.
- C-04: fitted curves miss data above 1.3 K (about 10 times at 4 K in Fig. 4c); Tc sits at its 10 K bound in most temperature fits.
- D-02: at single photon 5 of 8 (not "almost all") have lower QTLS with the first neon; at n = 1e5 none clearly.
- D-05: the "reduction in Qother" is relative to a fixed, never fitted, 3e7.
- D-06: short TLS lifetimes remove the power dependence but not tanh(hf/2kT), which at 6 GHz falls from 1.00 at 20 mK to 0.14 at 1 K, so they would not hide TLS loss in Qother as described.
- E-02: the 4 K comparison is dominated by thermal quasiparticles and cannot see shielding; persistence after removal and power dependence are the better arguments.
- E-04: resonators 1-4 are the narrow ones, not the wide ones; with four per group, no conclusion on metal against substrate follows.
- E-01: persistence rules out participation only for the post-removal gain; a short estimate or simulation would cover the with-neon gain (neon changes effective permittivity by about 2%).
- F-02, F-03, F-05: transport mechanisms are untested; micrometre displacements cannot be read from unregistered images.
- G-01: reference [23] used para-hydrogen, not a noble gas [C-003].

## 6. References

[8] and [6] support the loss model and the need for TLS extraction. [21] and [22] support earlier Qi increases with neon; [22] also asserts persistence after removal without data. [23] concerns solid hydrogen and supports the shielding sentence but not "noble gases". [24] supports the statement on thermalisation. [34] is a water-ice analogy. [31] and [33] could not be read.

## 7. Methods

Sound: stated exclusion rules, tabulated fit parameters, repeated measurement of the same resonators, a neon-free measurement at the start of cooldown 2. Gaps: no matched control, different free parameters between compared states, unreported deposition details and calibration, means without spread, unregistered AFM, no data or code statement.

## 8. What would settle the open questions

1. A sister chip through the same 26 K warm-ups, waits and repackaging with no neon, and measurement after the second film is removed. (Smallest set for I-1 and I-4, with item 2.)
2. A joint refit with a common treatment of Qother and residuals shown (I-2; D-06).
3. Registered AFM or surface analysis on resonator chips before and after (I-4).
4. Base-temperature tests of film effects (I-3; E-02).
5. Participation simulations by interface and gap (E-04).
6. Deposition table, fr and Qc per state, data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Removal of neon improves performance | established in part |
| B-05: Average improvement factors | established in part |
| B-09: Headline improvement factors | established in part |
| B-10: Repeated freezing and evaporation | established in part |
| D-01: Gain arises from reduced TLS loss | established |
| F-01: Attribution to contaminant redistribution | established in part |
| F-04: AFM shows redistribution and removal | established in part |
| G-03: Non-destructive general treatment | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Deposition protocol | 1 | Partially Supported | Minor | High |
| A-02 | Neon presence | 1 | Unsupported | Minor | High |
| A-03 | Sweep exclusion | 1 | Supported | none | High |
| A-04 | Replication on an identical chip | 1 | Contradicted | Minor | High |
| B-01 | Removal of neon improves performance | 2 | Partially Supported | Major | High |
| B-02 | No change on first deposition | 1 | Supported | none | High |
| B-03 | Which resonators improved after removal | 1 | Partially Supported | Minor | High |
| B-04 | Further gain with a second dose | 2 | Supported | none | High |
| B-05 | Average improvement factors | 2 | Partially Supported | Major | High |
| B-06 | Single-photon value of resonator 1 | 2 | Contradicted | Minor | High |
| B-07 | Power dependence of resonator 1 | 1 | Supported | none | High |
| B-08 | Resonator 5 sequence | 1 | Supported | none | High |
| B-09 | Headline improvement factors | 2 | Partially Supported | Major | High |
| B-10 | Repeated freezing and evaporation | 2 | Partially Supported | Major | High |
| B-11 | Device B count | 1 | Supported | none | High |
| C-01 | Temperature response of resonator 6 | 1 | Supported | none | Medium |
| C-02 | Flat response of unimproved resonators | 1 | Partially Supported | Minor | Medium |
| C-03 | Quasiparticle regime | 1 | Partially Supported | Minor | Medium |
| C-04 | Model fits | 1 | Partially Supported | Minor | High |
| D-01 | Gain arises from reduced TLS loss | 2 | Supported | none | Medium |
| D-02 | First deposition lowers QTLS | 1 | Contradicted | Minor | High |
| D-03 | Removal raises QTLS | 2 | Partially Supported | Major | Medium |
| D-04 | Second dose raises QTLS further | 2 | Partially Supported | Major | High |
| D-05 | Unimproved resonators: loss moved to Qother | 2 | Partially Supported | Minor | Medium |
| D-06 | Short lifetimes hide TLS loss in Qother | 2 | Contradicted | Minor | High |
| E-01 | Not dielectric participation | 2 | Partially Supported | Minor | Medium |
| E-02 | Not quasiparticle shielding | 2 | Unsupported | Minor | High |
| E-03 | Not cooling of the TLS bath | 2 | Partially Supported | Major | High |
| E-04 | Loss sits on the superconductor surface | 2 | Unsupported | Minor | High |
| F-01 | Attribution to contaminant redistribution | 3 | Partially Supported | Major | Medium |
| F-02 | First-dose residue transport | 3 | Unsupported | Minor | Medium |
| F-03 | Thermomolecular transport | 3 | Unsupported | Minor | Low |
| F-04 | AFM shows redistribution and removal | 2 | Partially Supported | Major | Medium |
| F-05 | Transport over micrometres | 2 | Unsupported | Minor | Medium |
| G-01 | Prior noble-gas results | 1 | Partially Supported | Minor | High |
| G-02 | Gap in prior work | 1 | Supported | none | Medium |
| G-03 | Non-destructive general treatment | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Crowley et al., arXiv:2301.07848 | full_text | confirmed |
| C-002 | Matkovic et al., arXiv:2510.21029 | full_text | confirmed |
| C-003 | Valenti et al., arXiv:2306.04112 | full_text | confirmed |
| C-004 | McRae et al., arXiv:2006.04718 | full_text | confirmed |
| C-005 | Tian et al., arXiv:2505.24303 | full_text | confirmed |
| C-006 | Lucas et al., arXiv:2210.03816 | full_text | confirmed |
| C-007 | Meijer et al., arXiv:2311.09477 | full_text | confirmed |
| C-008 | Rempel and Worster (1999) | metadata | unverified |
| C-009 | Rabani et al. (2003) | metadata | unverified |

## Appendix C: Limits of this review

- [31] and [33] could not be read; only F-03 touches them and its verdict does not rest on them. [25] and other background references were not opened; their records were checked.
- Preprint versions were read for all opened sources; published versions were not opened.
- Raw data are not available; recomputations use the tabulated fit parameters and a nominal 6 GHz (at 20 mK the result does not depend on it).
- Plot readings (Figs. 2b, 3, 4, 6) are by eye from 300 dpi crops.
- The AFM volume and registration remarks are visual judgements.
- Checklist items P-14 and P-15 rest on judgement with no verified benchmark.
