# Review of "Varying A-site radius and size disorder to tune magnetic ordering in compositionally complex perovskite oxides"

| | |
|---|---|
| Paper | arXiv:2609.39303v1 |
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

The paper reports four AM7O3 perovskites with seven B-site transition metals, including a twelve-cation A5 compound, and relates their magnetic behaviour to A-site radius, size disorder and rare-earth content. The synthesis and Pnma structure are supported, and all four show a DC magnetisation anomaly between about 89 and 120 K that falls with mean radius. Ferrimagnetic long-range order is not distinguished from glassy or canted states, although an earlier study of the LaM7O3 composition, cited by the paper, reports glassy, inhomogeneous behaviour; a separate size-disorder effect is not isolated; and the quoted agreement of effective moments fails for A5. The main reason is that the evidence is DC magnetometry on one sample per composition, in a set where radius, disorder and 4f content change together.

**In plain language.** The authors made a material that mixes twelve kinds of metal atoms in one crystal, and three simpler relatives. All become magnetic in some sense when cooled to around 100 K. The measurements do not show which kind of magnetic arrangement forms. They also cannot separate the effect of the average atom size from the effect of mixing different sizes.

## 2. What the paper establishes

- A single majority perovskite phase containing all twelve cations, with 0.2 wt% Gd2O3 (A-01, A-02), and a regular fall of cell volume with radius (A-03, A-04).
- A-site ratios in A5 close to 0.20 each (A-07), and micrometre-scale homogeneity from 10-spot analyses of all four and maps of A5 (A-08).
- A DC anomaly with ZFC/FC irreversibility in all four compounds (B-01), and a temperature that falls with mean radius among these four (D-01), in line with related work (D-03).
- The mixed-oxidation-state caveat is stated and matches the cited study (E-04).
- No earlier report of the A5 composition was found (E-01); magnetic order is commonly reported in such oxides (E-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The magnetic state is not identified (C-01, C-02, B-02)

**What is wrong.** The evidence for long-range ferrimagnetic order is DC magnetisation: a step, ZFC/FC splitting and, for three compounds, curved unsaturated M(H). Glassy and cluster states, and canted or uncompensated antiferromagnetism, give the same signatures. No criterion for TN is given.

**Evidence.** Figs 3 and 4; Table 3. A sample with the composition of the paper's LaM7O3, studied in the paper's ref 20, showed ZFC memory dips (glassy behaviour) without a clear glass-transition onset, attributed to magnetic inhomogeneity [C-004]. The SmM7O3 analogue is described, with ac susceptibility, as antiferromagnetic with a small excess moment [C-002]. That analogue supports ordering in this family, but not ferrimagnetism in these four samples.

**What would resolve it.** Neutron diffraction below TN, or heat capacity with ac susceptibility and memory tests; a stated TN criterion.

#### I-2: A separate effect of size disorder, and of A-site mixing, is not isolated (D-05, E-07)

**What is wrong.** Radius, σ² and 4f content change together, and no two of the new samples share a radius. The mixed compounds lie about 6-8 K below the line between the La and Gd end members, and SmM7O3 (σ² = 0) lies above them, as a disorder effect would give. But TN need not be linear in radius, the Sm and La1/2Nd1/2 points come from other studies, and the offsets do not scale with σ².

**Evidence.** Tables 1 and 3; Fig. 5.

**What would resolve it.** A series at fixed mean radius spanning σ², with replicates.

## 4. Minor and cosmetic points

- A-05: Most values are near nominal, but Cu is 15-30 % low in all four samples and accuracy is not given.
- A-06: Table 2 itself lists 0.18 for Cr and 0.17 for Mn, outside the stated range.
- A-09: La is nearer the ideal x position, but both ions lie on the y = 1/4 mirror plane by symmetry.
- A-10: The angles of the mixed compounds are only in Table S13.
- B-03: LaM7O3 ZFC and FC curves stay split up to about 160 K, far above its 115 K transition, as the paper itself notes.
- C-03: With the paper's B-site moment of 3.1(1) µB, sqrt(µA² + µB²) gives 8.52, 6.41 and 6.90 µB for Gd, La1/2Gd1/2 and A5, against measured 8.9(1), 6.2(1) and 6.2(1) µB. A5 is 0.70 µB low (calculation by this review). Refit with one window and χ0 term.
- D-02: SmM7O3 (105 K at 1.24 Å) orders above A5, La1/2Gd1/2 and La1/2Nd1/2, which have larger radii [C-002]. The paper notes the La1/2Nd1/2 case and invokes σ²; the radius-only sentence should say Sm is an exception.
- E-02: La1/2Nd1/2M7O3 is not the only other AM7O3 compound studied; ref 20 prepared and measured LaM7O3 [C-004].
- E-03: The cited sources were not opened; their titles concern manganites, while the sentence speaks of compounds in general.
- B-04: The fits, fit range and any temperature-independent term are not available.
- B-05: Rare-earth samples have far larger low-temperature signals than La, but A5 has about 4.8 4f electrons against 7 for Gd.
- B-06: Inhomogeneity is a plausible cause, but XRD cannot exclude a trace magnetic phase and Cu is deficient.
- B-07: Shown for three compounds; the La curve looks linear at the plotted scale.
- B-08: The values rise as stated, but the relevant count is 4f electrons, not valence electrons: all A cations are trivalent.
- B-09: Figure S5 was not supplied.
- C-04: The end values are right, but the change follows 4f content and is not monotonic in radius.
- D-04: The cited sources could not be opened, and no common radius window is stated.
- D-06: No local-structure or low-temperature data connect σ² to a spread of distortions in these samples.
- E-05: The cited review gives 1.61R as an early definition and says 1.5R has been carried over to oxides.
- Rwp for A5 is 6.7 % in Fig. 2 and 7.30 % in Table 1.
- One GdM7O3 angle has uncertainty (4) in §3.1 and (5) in the Discussion.

## 6. References

Refs 14, 26, 20 and 21 support their use; ref 20 also reports glassy behaviour in the LaM7O3 composition, which the paper does not mention. Ref 30 supports the entropy threshold only in part. Ref 22's abstract does not settle the statement it is cited for. Refs 13, 15, 23 and 24 could not be read beyond their records, so the statements resting on them (the La1/2Nd1/2 data, the σ² background) are unchecked. No retraction or correction notice was returned for the records looked up; ref 12 and some background references were not checked.

## 7. Methods

Cell parameters and phase identification from XRD are sound, and the text rightly notes that neutrons would fix oxygen positions better. Gaps: no test of long-range order, no stated TN or Curie-Weiss procedure, EDS accuracy not stated and Cu low in every sample, variables confounded across the series, and supplement and data not available.

## 8. What would settle the open questions

1. Neutron diffraction below TN on LaM7O3 and one rare-earth compound, or heat capacity plus ac susceptibility and memory tests (I-1).
2. A series at fixed mean radius with varying σ², and one TN criterion for all compounds including SmM7O3 (I-2).
3. Refit of Curie-Weiss data with a common window and χ0, with 1/χ shown.
4. EDS maps for all four and a standards-based or ICP composition check.
5. Post Figs S4, S5 and Table S13 and deposit the data.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: single-phase twelve-cation perovskite | established |
| A-08: homogeneity in all compounds | established |
| B-01: transition-like inflections and irreversibility | established |
| B-02: ordering temperatures in Table 3 | established in part |
| C-01: long-range order | established in part |
| C-02: ferrimagnetic ground state | established in part |
| D-01: T_N falls with radius in the four compounds | established |
| D-05: size disorder influences magnetic properties | established in part |
| E-01: compound previously unreported | established |
| E-07: A-site mixing gives tunability | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single-phase twelve-cation perovskite | 2 | Supported | none | Medium |
| A-02 | no additional cation order | 1 | Supported | none | Medium |
| A-03 | volume decreases with radius | 1 | Supported | none | High |
| A-04 | tilts grow as radius falls | 1 | Supported | none | Medium |
| A-05 | compositions close to nominal | 1 | Partially Supported | Minor | Medium |
| A-06 | B-site ratio range | 1 | Contradicted | Minor | High |
| A-07 | A-site homogeneity in A5 | 1 | Supported | none | High |
| A-08 | homogeneity in all compounds | 1 | Supported | none | Medium |
| A-09 | La sits nearer the ideal position than Gd | 1 | Partially Supported | Cosmetic | High |
| A-10 | radius-angle relation is not linear | 1 | Cannot Evaluate | Minor | High |
| B-01 | transition-like inflections and irreversibility | 1 | Supported | none | High |
| B-02 | ordering temperatures in Table 3 | 2 | Partially Supported | Major | Medium |
| B-03 | paramagnetic with no correlations above TN | 2 | Contradicted | Minor | High |
| B-04 | Curie-Weiss temperatures | 1 | Cannot Evaluate | Minor | High |
| B-05 | low-temperature signal dominated by rare earths | 1 | Partially Supported | Minor | Medium |
| B-06 | La irreversibility above TN ascribed to inhomogeneity | 2 | Partially Supported | Minor | Medium |
| B-07 | non-linear unsaturated M(H) | 1 | Partially Supported | Minor | High |
| B-08 | 50 kOe magnetisation series | 1 | Partially Supported | Minor | High |
| B-09 | exchange-bias-type behaviour in GdM7O3 | 2 | Cannot Evaluate | Minor | High |
| C-01 | long-range order | 2 | Partially Supported | Major | Medium |
| C-02 | ferrimagnetic ground state | 2 | Partially Supported | Major | Medium |
| C-03 | moments agree with A plus B expectation | 2 | Contradicted | Minor | High |
| C-04 | moment rises with falling radius | 1 | Partially Supported | Minor | High |
| D-01 | T_N falls with radius in the four compounds | 2 | Supported | none | Medium |
| D-02 | trend holds including literature compounds | 2 | Contradicted | Minor | High |
| D-03 | agreement with simple and complex perovskites | 1 | Supported | none | Medium |
| D-04 | narrower temperature range than other B-sites | 1 | Cannot Evaluate | Minor | Medium |
| D-05 | size disorder influences magnetic properties | 2 | Partially Supported | Major | Medium |
| D-06 | lower σ² of A5 implies fewer distortions | 2 | Unsupported | Minor | Medium |
| E-01 | compound previously unreported | 1 | Supported | none | Low |
| E-02 | only one other AM7O3 studied | 1 | Contradicted | Minor | High |
| E-03 | sigma2 linear depression at constant radius | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | XPS could not fix oxidation states | 1 | Supported | none | High |
| E-05 | high-entropy threshold | 1 | Partially Supported | Minor | High |
| E-06 | magnetic order more common than spin glass | 1 | Supported | none | Low |
| E-07 | A-site mixing gives tunability | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Witte et al., Phys. Rev. Materials 3, 034406 (2019) | full_text | confirmed |
| C-002 | Dokala et al., SmM7O3, arXiv:2604.08163 | full_text | confirmed |
| C-003 | Clulow et al., Inorg. Chem. 63, 6616 (2024) | full_text | confirmed |
| C-004 | Pramanik et al., Sci. Rep. 14, 3382 (2024) | full_text | confirmed |
| C-005 | Aamlid et al., preprint arXiv:2302.04394 | full_text | confirmed |
| C-006 | Das et al., Phys. Rev. Materials 7, 024411 (2023) | metadata | unverified |
| C-007 | Booth et al., Mater. Res. Bull. 44, 1559 (2009) | metadata | unverified |
| C-008 | Mugiraneza and Hallas, arXiv:2205.07107 | full_text | confirmed |
| C-009 | Newbury and Ritchie, J. Mater. Sci. 50, 493 (2015) | full_text | confirmed |
| C-010 | Arndt et al., J. Mater. Chem. C 12, 13474 (2024) | abstract | confirmed |
| C-011 | Cedervall et al., J. Solid State Chem. 300, 122213 (2021) | metadata | unverified |
| C-012 | Rodríguez-Martínez and Attfield, Chem. Mater. 11, 1504 (1999) | metadata | unverified |
| C-013 | Maignan et al., Phys. Rev. B 60, 15214 (1999) | metadata | unverified |
| C-014 | Kimura et al., Phys. Rev. B 68, 060403 (2003) | metadata | unverified |

## Appendix C: Limits of this review

- Figs S4, S5 and Table S13 were not available: no supplement or ancillary files with the preprint.
- Refs 13, 15, 23, 24, 40 and 41 were not read. Copies of ref 13 in two repositories were refused by the session's network policy.
- The SmM7O3 and entropy-review sources were read as preprints, not journal versions.
- The supplementary figures of ref 20, which show the LaM7O3 memory test, were not seen; the statement rests on its main text.
- No raw data were available; values from figures carry reading uncertainty.
- The novelty search was limited.
