# Review of "Destructive Interference of a Charge Density Wave in the Skyrmion Magnet GdRu2Si2"

| | |
|---|---|
| Paper | arXiv:2610.16682v1 |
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

The paper follows six magnetic and charge satellites of GdRu2Si2 with temperature. The central result holds: below the lower transition the second-harmonic signal on one arm collapses while that on the other grows, and cancellation between the two components of a helix explains it. What holds less well is the quantitative and structural superstructure. The Landau curves follow the trends above 25 K but miss the data by several error bars, and the specific relation behind the interfering term is not obeyed by the measured amplitudes. The general moment direction reported for the upper phase rests on a marginal R-factor difference, and the stated route from that phase to the ground state does not match the moment directions given.

**In plain language.** In this magnet the electron spins form waves, and the electron charge can ripple along with them. When one spin wave turns into a corkscrew on cooling, its charge ripple nearly cancels, and the data show this clearly. The mathematical fit and the detailed spin directions in the warmer phase are less secure than the text suggests.

## 2. What the paper establishes

- Odd harmonics scatter magnetically and even harmonics in the charge channel (A-02), consistent with symmetry (A-03, A-06) and with earlier STM.
- The second harmonic on the collinear arm follows the square of its magnetic amplitude closely (B-01).
- In Phase 4 the two fundamentals behave alike (A-04, and B-02 in part); below the transition one second harmonic is strongly suppressed and the other grows (B-03), explained by destructive interference (B-04, B-05).
- The mixed harmonics follow simple products of the measured amplitudes (C-03), and q1+2q2 survives at 39.5 K (C-05).
- The upper phase is not a circular helix (D-01), and within the constant-moment form the published ground-state basis is preferred (D-06).
- The background statements E-01, E-02 and E-03 hold.

The use of the second arm as an internal control, the polarisation analysis and the set of trial refinements are sound practice.

## 3. Main problems

### 3.2 Major

#### I-1: The Landau model is reproduced only in trend (C-01, C-02)

The abstract states that one exponent and two temperatures reproduce all six order parameters. The curves also need nine amplitudes that are not listed, and data below 25 K are excluded. A refit of the plotted points gives residuals of 0.05 to 0.10 a.u. against error bars near 0.01 (reduced chi-square about 30). Eqs. 4-7 imply G2q1 = |G2q2 - k (Gq1^2 - Gq2^2)| with constant k; with the amplitude ratios seen in Phase 4 the data give k from 0.54 at 25.5 K to 1.50 at 36.5 K; other amplitude ratios and temperature offsets of up to 1 K reduce the variation but leave at least a factor of 1.5. The qualitative interference picture is not affected. Publishing amplitudes and residuals, and testing the relation on interleaved measurements, would resolve it.

#### I-2: The general moment direction in Phase 4 is not established (D-02)

The three-irrep model has Rwp 22.6 % and the b-c model 23.2 %, both below Rexp 25.9 %. An independent refinement finds the same direction but equal fit quality without the longitudinal component. That source's a-axis value, 1.00(23), is some support for the third component. What the data support firmly is b and c components of the moment. Single-crystal data would decide.

#### I-3: The route from Phase 4 to the ground state (D-03)

The ground state has a pure a-axis SDW on q2. The stated Phase 4 direction, applied to an equivalent q2 arm, has a large c component. More must change at the transition than one added helical component on q1, unless the arms are inequivalent or Phase 4 is single-Q. Polarisation analysis of q2 on both sides would settle it.

## 4. Minor and cosmetic points

- A-01: the null scans showing a single domain are not shown.
- B-02: in Phase 4 the second harmonics differ by about 20 percent at 41.5 K (0.72 and 0.59), on very few 2q2 points.
- A-05: equal rocking widths, probably resolution-limited, do not show a common origin.
- C-04: the permitted C1 coupling for q1+q2 is not discussed.
- C-06: parameter uncertainties omit the fit-window dependence (beta 0.27 to 0.35).
- C-07: beam heating is asserted, not tested; offsets are 1.3 and 0.9 K.
- D-04: the double-Q assignment of Phase 4 rests on one point, and q1+q2 is absent there.
- D-05: the cited refinement preferred the two-component model.
- D-07: the cited resistivity feature is an upturn at TN.
- E-04: "must" is stronger than the evidence.
- No data availability statement; Ref. [48] link is a placeholder; Table SI first heading names ρq1, ρq2 for the second harmonics; p.3 writes G2q2 where G_q2 squared is meant.

## 6. References

[28] and [35] support their use; [33] supports its use. [42] and [38] support theirs in part. [47] was not opened beyond its record. Background references were not checked.

## 7. Methods

Polarisation analysis is sound for the fundamentals; a second-order resonant contribution at 2q is not excluded by energy or azimuth scans. Thermometry lacks a protocol and heating test. The global fit lacks residuals and window study. The powder refinement is systematic but cannot justify its third component. No data statement.

## 8. What would settle the open questions

1. Release the amplitudes and data, or show residuals and the Eq. 7 relation (I-1).
2. Single-crystal or azimuthal REXS refinement of both arms above and below T1-4 (I-2, I-3).
3. Longer counting of q1+q2 and q1+2q2 in Phase 4.
4. Energy and azimuth dependence of the 2q peaks.
5. Beam-attenuation series.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: even harmonics are charge, odd magnetic | established |
| B-01: SDW drives charge order | established |
| B-03: 2q1 suppressed, 2q2 grows | established |
| B-04: destructive interference | established |
| C-01: Landau model reproduces six order parameters | established in part |
| D-01: Phase 4 is an SDW phase | established |
| D-02: general moment direction, three irreps | established in part |
| D-03: ground state by one helical component | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single domain | 1 | Partially Supported | Minor | Medium |
| A-02 | charge and magnetic channels | 2 | Supported | | Medium |
| A-03 | parity rule | 1 | Supported | | High |
| A-04 | wavevectors merge | 1 | Supported | | High |
| A-05 | widths show unified state | 2 | Unsupported | Minor | Medium |
| A-06 | trilinear table | 1 | Supported | | Medium |
| B-01 | G2q2 follows Gq2 squared | 2 | Supported | | High |
| B-02 | curves coincide in Phase 4 | 1 | Partially Supported | Minor | High |
| B-03 | 2q1 suppressed | 2 | Supported | | High |
| B-04 | destructive interference | 2 | Supported | | Medium |
| B-05 | residue permitted | 1 | Supported | | Medium |
| C-01 | model reproduces six | 2 | Partially Supported | Major | Medium |
| C-02 | Eq. 7 | 2 | Partially Supported | Major | Medium |
| C-03 | q1+q2 onset | 2 | Supported | | High |
| C-04 | C2 channel | 2 | Partially Supported | Minor | Medium |
| C-05 | q1+2q2 above T1-4 | 2 | Supported | | Medium |
| C-06 | fit parameters | 1 | Partially Supported | Minor | High |
| C-07 | beam heating | 1 | Unsupported | Minor | Medium |
| D-01 | Phase 4 SDW | 2 | Supported | | Medium |
| D-02 | general direction | 2 | Partially Supported | Major | Medium |
| D-03 | helical component route | 2 | Partially Supported | Major | Medium |
| D-04 | Phase 4 double-Q | 2 | Unsupported | Minor | Medium |
| D-05 | agreement with Paddison | 1 | Partially Supported | Minor | High |
| D-06 | random-basis search | 2 | Supported | | Medium |
| D-07 | resistivity bump | 1 | Partially Supported | Minor | Medium |
| E-01 | STM modulations | 1 | Supported | | High |
| E-02 | no higher-order exchange seen | 1 | Supported | | Medium |
| E-03 | higher-order terms from coupling | 1 | Supported | | High |
| E-04 | implication for models | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yasui et al. 2020 (preprint) | full_text | confirmed |
| C-002 | Wood et al. 2023 (preprint) | full_text | confirmed |
| C-003 | Paddison et al. 2024 (preprint) | full_text | confirmed |
| C-004 | Gries et al. 2025 (preprint) | full_text | confirmed |
| C-005 | Dong et al. 2025 (preprint) | full_text | confirmed |
| C-006 | Wood et al. 2025 magnons (preprint) | full_text | confirmed |
| C-007 | Bouaziz et al. 2022 (preprint) | full_text | confirmed |
| C-008 | Pelissetto and Vicari 2002 | metadata | unverified |
| C-009 | Hill and McMorrow 1996 | metadata | unverified |

## Appendix C: Limits of this review

- Hill and McMorrow, Pelissetto and Vicari and the other ad hoc benchmarks were not read; the point about a second-order resonant term is recollection.
- Cited works were read as arXiv preprints, not published versions, in the passages relevant here.
- Values were read from the figure graphics; raw data were not available. The refit depends on the plotted error bars.
- Table SI was not re-derived.
- The checklist core cards' own benchmark sources were not opened and no finding rests on them.
- Background references without printed identifiers were not checked.
