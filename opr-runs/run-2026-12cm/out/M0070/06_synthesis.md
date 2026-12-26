# Review of "Properties of Ultradilute Li+ in Glassy Quartz from beta-detected NMR"

| | |
|---|---|
| Paper | arXiv:2612.36026v1 |
| Notices on the paper | none found on the arXiv abstract page (no correction or withdrawal) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures implanted 8Li+ β-NMR in two low-hydrogen vitreous silicas and compares them with an earlier α-quartz study. The core measurements hold: the two glasses behave alike, their resonances resemble the crystal's, the relaxation is well described by two widely separated rates, the crystal's large anomalies near 150 K are absent, and both rates have a broad low-temperature maximum that the crystal data do not show. Some interpretations go further than the data. No diffusive maximum is resolved in the glasses up to 300 K, so the shifted peak, slower diffusion and especially a higher barrier are not established as stated; the glass data behind the spectral-diffusion statement are not shown; and the origin of the low-temperature relaxation is not identified. Several sentences in §3 and §4 disagree with the paper's own figures. The single most important reason for the Major findings on diffusion is that the temperature range stops below the maximum they describe.

**In plain language.** Scientists fired a very small number of short-lived lithium atoms into two kinds of glass and watched how their magnetism faded. The measurements look solid and show the glass behaves differently from crystalline quartz in some ways. The explanations offered for why, such as lithium moving more slowly in glass, are reasonable guesses that the data do not yet prove.

## 2. What the paper establishes

- The implanted Li is extremely dilute (A-03); the two glasses are indistinguishable by XRD (A-04).
- The relaxing amplitude grows on cooling (A-05), and the global biexponential fits describe the data (A-06, C-01).
- Glass and crystal resonances and comb spectra are similar (B-01, B-04), with a small shift that reproduces on recomputation with a recalled susceptibility value, its source [18] not being opened (B-03).
- The two rates are of the same order as in the crystal with a different temperature dependence (C-05), point to two groups of implanted ions (C-08), and are similar to the crystal at 300 K (C-09). Coupling to 29Si does not explain the two rates (C-07), and intrinsic quadrupolar biexponentiality is unlikely (C-06).
- The crystal's anomaly in the fast fraction and its sharp slow-rate peak are absent in the glasses (D-01).
- Both rates have a broad low-temperature maximum in both glasses (D-05, D-06); the EMS fast-rate one is flatter and higher in temperature (65–100 K).
- The glasses have a low-temperature relaxation channel that the crystal data lack (E-01); its mechanism is not identified.

The two-glass comparison, the MgO field reference and demagnetization correction, and fits over the full beam pulse are sound.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: No diffusive maximum is observed, so the shift, slower diffusion and higher barrier are not shown (D-02, D-03, D-04)

In Fig. 4a the slow rate rises from about 0.04 s⁻¹ near 220 K to 0.07 s⁻¹ at 300 K, the highest temperature measured. The points at 275 and 300 K are about level, but no turnover is resolved. The abstract states that the peak "is shifted up in temperature"; §4 says it is "either absent or substantially shifted up" and that higher-temperature data would be needed. The narrower statement that stands: no diffusive maximum is resolved up to 300 K. Slower motion in the glass is a plausible reading; a higher barrier cannot be inferred, since a lower attempt frequency or a spread of barriers would also move or flatten a peak. Data above 300 K or at a second field would resolve it.

![Slow and fast relaxation rates against temperature for the two glasses and the crystal curves](figures/fig4.png)

*Panel a: the glass points rise toward the right edge with no resolved turnover. From Fig. 4 of MacFarlane et al., arXiv:2612.36026v1; cropped, caption removed.*

#### I-2: The hole-burning data behind the spectral-diffusion statement are not shown (B-06)

The abstract states that spectral diffusion alters the lineshape in the glass "like the crystal". The only glass evidence is a measurement on one sample marked "(not shown)". The crystal half is documented in Ref. [1]. Showing the trace would settle it.

## 4. Minor and cosmetic points

- D-09: §4 says the glass fast fraction at low temperature is less than half the crystal's; Fig. 6 shows it is larger below about 80 K. The statement holds near 120–170 K. The "bottleneck" suggestion built on it needs restating.
- C-04: the two rates differ by about 30–90, not "about a factor of 20".
- C-03: the inverse-Laplace inset has one resolved peak; the low-rate weight runs into the window edge.
- D-08: the fast fraction is 20–27 % between 20 and 200 K and about 15 % at 5 K, not constant at 20 %.
- A-02: the crystal's "on the order of 2000 ppm" H is an upper limit taken from literature in Ref. [1], not a measurement.
- A-01: no source for the glass H content.
- B-02: line widths differ by 11–25 %, without uncertainties.
- B-05: the comb data do not resolve whether small-EFG sites exist.
- B-07: the 100 ms timescale is unsupported; Ref. [1] gives other values for the crystal.
- B-08: the comparison with lithium silicate glasses could not be checked.
- C-02, D-10: stretched-fit statistics and ionoluminescence are reported without data.
- E-02: "vibrational" is not measured.
- E-03: a low-temperature maximum in both Li populations does not show that it is unrelated to Li motion; local hopping in both would give the same.
- E-04: two low-hydrogen glasses cannot test whether hydrogen is needed.
- E-05: §4's dilute-limit explanation leaves out a structural alternative, the open c-axis channels of α-quartz that the glass lacks.
- E-06, E-08: Ref. [29] does not settle a glass-over-crystal ranking; Ref. [30]'s weak maximum is in crystalline spodumene near 120 K.
- E-07: Ref. [39]'s abstract reports measurements on sodium thioborate glasses, not sodium silicate.
- D-07 (cosmetic): "freezes out at a lower temperature in the crystal" says the reverse of Fig. 4; probably "than in the crystal".
- A-07 (cosmetic): the Fig. 7 caption swaps the left and right axes.
- Not registered as claims: §4 says the fast rate peaks "at about the same low temperature" as the slow one, but the EMS fast-rate maximum is at 65–100 K; §4 cites "Figure 5" for the crystal's sharp line, which is shown in Fig. 2; Fig. 4's caption calls the crystal curves fits, while Ref. [1] calls them guides to the eye; typographical errors in §4 ("equibilbrium", "hetereogeneity", "diulte").

## 6. References

Ref. [1] was read in full (arXiv version): it supports the crystal behaviour used, including the absence of a low-temperature maximum at 6.55 T, but gives hydrogen only as an upper limit. Ref. [39] (abstract) concerns a different glass family. Ref. [30] (abstract) supports E-06 and, with a different form and temperature, E-08. Ref. [45] (abstract) supports the association of alkalis with non-bridging oxygen. Ref. [38] (abstract) reports non-exponential relaxation. Refs [29], [33] and [40] could not be judged from their abstracts. Other references were checked only as bibliographic records; [18] was not opened, and [49] and [50] were seen only as abstracts that do not allow the S(Q) comparison to be checked.

## 7. Methods

Sound: two independent glass samples; field calibration against MgO; reduced χ² near 1 for the global fits. Gaps: the amplitude constraint is unspecified; no uncertainties in Table 1; one field, up to 300 K only; one inverse-Laplace transform without stability test; hole-burning, stretched-fit and ionoluminescence results not shown; no data or code statement.

## 8. What would settle the open questions

1. Relaxation above 300 K, or at a lower field, to find the diffusive maximum (I-1).
2. λ(T) below 100 K at two or more fields, with the amplitude constraint released (D-05, E-01).
3. The EMS hole-burning traces (I-2).
4. A probe without Li motion, or glasses with high and low OH (E-03, E-04).
5. A structural comparison (channelled against unchannelled) by experiment or simulation (E-05).

Items 1 and 3 are the smallest set that addresses the Major findings. There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: wide lines, quadrupolar, similar to crystal | established |
| B-06: spectral diffusion in the glass | not established |
| C-01: biexponential relaxation | established |
| C-05: rates similar in size, different T dependence | established |
| C-08: two populations of ions | established |
| D-01: 150 K features absent | established |
| D-02: diffusive peak shifted up | established in part |
| D-03: diffusion slower in glass | established in part |
| D-05: low-T maximum near 30 K (slow rate) | established |
| D-06: maximum in both rates, both glasses | established |
| E-01: low-energy excitations | established (mechanism not identified) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | hydrogen content of the glasses | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | hydrogen content of the crystal | 1 | Partially Supported | Minor | High |
| A-03 | trace Li concentration | 1 | Supported | none | Medium |
| A-04 | XRD structure factor | 1 | Supported | none | Medium |
| A-05 | amplitude grows on cooling | 1 | Supported | none | Medium |
| A-06 | goodness of the global fit | 1 | Supported | none | Medium |
| A-07 | axis assignment in Figure 7 caption | 1 | Contradicted | Cosmetic | High |
| B-01 | quadrupolar broadening similar to crystal | 2 | Supported | none | Medium |
| B-02 | line widths differ at 10 % | 1 | Partially Supported | Minor | High |
| B-03 | corrected shift | 1 | Supported | none | Medium |
| B-04 | broad distribution of splittings | 2 | Supported | none | Medium |
| B-05 | no low-EFG sites | 2 | Unsupported | Minor | Medium |
| B-06 | spectral diffusion in the glass | 2 | Cannot Evaluate | Major | High |
| B-07 | 100 ms timescale | 2 | Unsupported | Minor | High |
| B-08 | smaller ν_Q than in lithium silicate glasses | 1 | Cannot Evaluate | Minor | Low |
| C-01 | biexponential relaxation | 2 | Supported | none | Medium |
| C-02 | stretched fits rejected | 1 | Cannot Evaluate | Minor | High |
| C-03 | two peaks in p(λ) | 1 | Partially Supported | Minor | High |
| C-04 | rates a factor of ~20 apart | 1 | Contradicted | Minor | High |
| C-05 | rates similar in size, different T dependence | 2 | Supported | none | High |
| C-06 | fast fraction too large for intrinsic quadrupolar biexponentiality | 2 | Supported | none | Medium |
| C-07 | 29Si coupling ineffective | 1 | Supported | none | High |
| C-08 | two populations of implanted ions | 2 | Supported | none | Medium |
| C-09 | common 300 K relaxation | 1 | Supported | none | Medium |
| D-01 | 150 K features absent | 2 | Supported | none | Medium |
| D-02 | diffusive peak shifted up | 2 | Partially Supported | Major | High |
| D-03 | diffusion slower in glass | 2 | Partially Supported | Major | Medium |
| D-04 | higher barrier | 2 | Unsupported | Major | High |
| D-05 | low-temperature maximum near 30 K | 2 | Supported | none | Medium |
| D-06 | maximum in both rates in both glasses | 2 | Supported | none | Medium |
| D-07 | which material freezes out lower | 1 | Contradicted | Cosmetic | High |
| D-08 | fraction constant near 20 % below 200 K | 1 | Partially Supported | Minor | High |
| D-09 | fast fraction smaller than half the crystal's at low T | 1 | Contradicted | Minor | High |
| D-10 | ionoluminescence in Suprasil | 1 | Cannot Evaluate | Minor | High |
| E-01 | low-energy excitations | 2 | Supported | none | Medium |
| E-02 | vibrational excitations | 2 | Unsupported | Minor | High |
| E-03 | process unrelated to Li dynamics | 2 | Unsupported | Minor | Medium |
| E-04 | hydrogen not needed for the defect | 2 | Unsupported | Minor | High |
| E-05 | discrepancy due to dilute limit | 2 | Unsupported | Minor | Medium |
| E-06 | glass usually more mobile | 1 | Partially Supported | Minor | Medium |
| E-07 | material of Ref. 39 | 1 | Partially Supported | Minor | Medium |
| E-08 | spodumene local motion | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [1] MacFarlane et al. 2025 (read as arXiv:2503.19204v1) | full_text | confirmed |
| C-002 | [39] Patel and Martin 1992 | abstract | confirmed |
| C-003 | [30] Qi et al. 2005 | abstract | confirmed |
| C-004 | [29] Bishop and Bray 1968 | abstract | confirmed |
| C-005 | [38] Heitjans et al. 1982 | abstract | confirmed |
| C-006 | [33] Voigt et al. 2005 | abstract | confirmed |
| C-007 | [40] Becker 1982 | abstract | confirmed |
| C-008 | [45] Oviedo and Sanz 1998 | abstract | confirmed |
| C-009 | [18] Marshall et al. 1969 | metadata | unverified |
| C-010 | [19] Aharoni 1998 | abstract | confirmed |
| C-011 | [49] Meade et al. 1992 | abstract | unverified |
| C-012 | [50] Kohara and Suzuya 2005 | abstract | unverified |
| C-013 | [2] Ackermann et al. 1983 | metadata | unverified |
| C-014 | [15] Minamisono et al. 1993 | metadata | unverified |
| C-015 | [17] Brun and Rademakers 1997 | metadata | unverified |
| C-016 | [25] Heitjans et al. 1991 | metadata | unverified |
| C-017 | [36] Stöckmann and Heitjans 1984 | metadata | unverified |
| C-018 | Checklist benchmark: M. D. Wilkinson et al. | abstract | confirmed |
| C-019 | Checklist benchmark: M. R. Munafò et al. | abstract | confirmed |
| C-020 | Checklist benchmark: M. B. Nuijten et al. | abstract | confirmed |
| C-021 | Checklist benchmark: E. M. Bik et al. | abstract | confirmed |
| C-022 | Checklist benchmark: N. Percie du Sert et al. | abstract | confirmed |
| C-023 | Checklist benchmark: J. P. A. Ioannidis | abstract | confirmed |
| C-024 | Checklist benchmark: Joint Committee for Guides in Metrology | abstract | confirmed |
| C-025 | Checklist benchmark: M. Rossner and K. M. Yamada | abstract | confirmed |
| C-026 | Checklist benchmark: K. S. Button et al. | abstract | confirmed |
| C-027 | Checklist benchmark: J. P. Simmons et al. | abstract | confirmed |
| C-028 | Checklist benchmark: J. B. Carlisle | abstract | confirmed |
| C-029 | Checklist benchmark: American Statistical Association | none | unverified |

## Appendix C: Limits of this review

- References other than [1] were read as abstracts only; downloads of repository and publisher copies of [30], [38], [39] and [40] were refused by this session's network settings. [33] and [29] had no open copy found. Other references were checked as records only, and [26] and [32], which have no DOI, were not checked.
- Ref. [1] was read as its arXiv v1; the published version was not opened.
- Raw data and fit codes are not available. Values from figures were read from 300–600 dpi renders.
- The hole-burning, stretched-fit and ionoluminescence results are not in the paper.
- Checklist benchmarks were read as abstracts, except the ASA statement, which could not be reached and is unverified. Items P-18 and P-19 rest on reviewer judgement.
