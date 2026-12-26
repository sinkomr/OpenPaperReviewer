# Review of "Surface-dependent superconductivity and zero-energy end states in UTe2"

| | |
|---|---|
| Paper | arXiv:2611.36078, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The Supplemental Material (Table S1, Figs. S1-S14) was not available.

## 1. Summary

The paper reports STM on two surfaces of UTe2 exposed by one cleave: a disordered (001) surface and a tilted surface assigned to (013). The (013) assignment, its superconducting gap, a vortex lattice with single flux quanta and elongated cores, and zero-bias peaks at the ends of step-edge chains are supported by the figures. The interpretation is weaker than the observations: the chain-end peaks are consistent with Andreev bound states, but no temperature dependence or control separates that from a normal-state or impurity resonance, so they cannot yet carry an inference about the order parameter. The (001) surface shows no clear gap, though low-bias spectra that would test the shallow dip in one spectrum are not shown, and the Y-shaped splitting of the vortex-core peak is only partly resolved.

**In plain language.** The researchers looked at two faces of a crystal thought to be an unusual superconductor and found that they behave very differently. That part, and the pictures of magnetic vortices, hold up well. They also found a signal at the ends of tiny atomic ridges. The signal is real in the data, but what causes it has not been pinned down.

## 2. What the paper establishes

- The chain-like and rectangular regions of the flat surface are intact and half-occupied Te(2) layers (A-01, A-02).
- The (001) spectra shown have no clear superconducting gap feature (A-03); whether the shallow dip in one of them is a weak gap is left open.
- The tilted surface is (013): angle, 11.5 Å period and 3.6 Å step agree with the geometry, and the observed cell is shifted from the ideal one (B-01, B-02).
- That surface has a superconducting gap with coherence peaks near ±0.32 mV (B-04).
- Vortices appear at a density that favours h/2e over h/e, and their cores are elongated along a (C-01, C-02).
- The core peak weakens with field, gone by 5 T (C-08); similar non-split behaviour along a on (0-11) is consistent with published work (C-07).
- Step edges show an asymmetric resonance (D-01), and four chain ends show zero-bias peaks localised there, which fade with field (D-02, D-03).
- The surface matters for what tunneling sees in UTe2 (E-03).
- The cited systems with finite-distance splitting do report it (C-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The chain-end peaks do not yet identify an origin or a pairing property (D-04, E-01)

The only test of superconducting origin is suppression by field (Fig. 4e). No temperature series through Tc, no terminus on a non-superconducting surface and no comparison with other edge orientations is shown. For UTe2 step-edge resonances, earlier work used disappearance at Tc as well as field [C-001]. A field-sensitive normal-state or impurity resonance is therefore not excluded. The Andreev argument cites theory for an extended edge of a quasi-one-dimensional superconductor [C-005], while UTe2 is reported to have quasi-two-dimensional Fermi cylinders [C-010] and the reflecting object is a chain end about 0.5-1 nm wide, several times smaller than the transverse coherence length (the last point is the reviewer's estimate, not a calculation). A temperature series at a terminus, edges of other orientations and a calculation for this geometry would settle it.

#### I-2: The Y-shaped splitting is only partly resolved (C-03)

The zero-bias peak does persist along a. Farther out, the plotted spectra show one resolved maximum at negative bias and a shoulder at positive bias, not two clear peaks, and the forks in the colour maps are faint, marked by guide lines and drawn on one side of the core only (Fig. 3b-e). Fitted peak positions on both sides of several vortices would show whether the peak splits.

## 4. Minor and cosmetic points

- The line in Fig. 3j implies an area of about 6.4 × 10³ nm², while the 20 nm bars of Fig. 3g-i give about 8.2 × 10³ nm²; at 4 T that is 12.3 against 15.8 expected vortices. A field component B cos θ or a projected area would explain it, but neither is stated (C-10).
- No low-bias (001) spectra are shown: the three curves span ±10 mV, two have much wider suppressions that could hide a small gap, and the shallow narrow dip in the third is dismissed on a vortex test in Fig. S5, not supplied (A-03, a caveat; the claim stands as worded).
- The argument against pure B3u follows from the assumed pa-dominant scenario, which the data do not establish; a midgap state needs a sign change, not a particular gap magnitude. The paper does not discuss that the work it cites for the B3u nodes finds B3u the most consistent state, on condition that its a-axis scattering is internodal [C-006] (E-02).
- Splitting along b* is not resolved (C-04).
- The left-right asymmetry is not separated from the atomic-site dependence of the gap; no zero-field linecut is shown (C-06).
- Intervortex coupling is an untested explanation, also suggested for another UTe2 surface [C-004] (C-09). Persistence of core peaks to 8 T on another surface [C-003] is not compared.
- The causes offered for the (001) gap loss and the site dependence are untested (A-05, B-06); a preprint attributes similar Te-site filling to topological surface states [C-012].
- Cannot be judged without the supplement: absence of vortices on (001) (A-04), metastability (B-03), the comparison of gap depth with (0-11) (B-05).
- Temperature, resolution, tip, sample Tc and numbers of samples are not stated. The field is called perpendicular or out-of-plane for the vortex data, without saying to which plane or how it lies relative to the crystal axes. The supplement link is a generic placeholder.
- One cited review [8] carries a published correction (doi:10.1088/1361-6633/adb04d); it is used only as background.

## 6. References

Deep-dives read [9], [18], [22], [23], [24], [27], [28], [29], [30] and [32] as arXiv versions. [9], [18], [22], [23], [24], [27], [28] and [32] support the use made of them. [29] and [30] support it in part: each concerns a different system or geometry. [31] could not be opened. The other references were checked by record only, and [1] was not checked.

## 7. Methods

Surface identification is sound and well cross-checked. The ratio maps show vortex cores clearly; the zero-bias map and point spectra together localise the chain-end states; offsets and normalisations are disclosed. Gaps: measurement conditions, temperature dependence, controls for the chain-end peaks, the area and field geometry for vortex counting, replication numbers, data and supplement availability.

## 8. What would settle the open questions

1. Chain-end spectra against temperature through Tc (I-1).
2. Waterfall spectra with fitted peak positions across several vortex cores (I-2).
3. Termini and edges of other orientations, and a surface-state calculation for the chain-end geometry (I-1).
4. Low-bias (001) spectra with field or temperature dependence.
5. S, field direction and counting rule for Fig. 3j; the supplement and data.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: no clear gap on (001) | established |
| B-01: tilted surface is (013) | established |
| B-04: superconducting gap on (013) | established |
| C-01: single-flux-quantum vortices | established |
| C-02: cores elongated along a | established |
| C-03: Y-shaped splitting | established in part |
| D-02: zero-bias peaks at chain ends | established |
| D-03: field suppression without splitting | established |
| D-04: superconductivity-related origin | established in part |
| E-01: Andreev states, sign change along a | established in part |
| E-03: surface termination matters | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Intact Te(2) lattice | 1 | Supported | | High |
| A-02 | Half-occupied Te(2) | 2 | Supported | | Medium |
| A-03 | No clear gap on (001) | 2 | Supported | | Medium |
| A-04 | No vortices in type-1 regions | 2 | Cannot Evaluate | Minor | High |
| A-05 | Cause of gap loss | 2 | Unsupported | Minor | Medium |
| B-01 | (013) assignment | 2 | Supported | | High |
| B-02 | Half-period shift | 2 | Supported | | High |
| B-03 | Metastable structure | 2 | Cannot Evaluate | Minor | High |
| B-04 | Gap on (013) | 2 | Supported | | High |
| B-05 | Deeper gap than (0-11) | 2 | Cannot Evaluate | Minor | High |
| B-06 | Origin of site dependence | 2 | Unsupported | Minor | Medium |
| C-01 | Single flux quantum | 1 | Supported | | High |
| C-02 | Anisotropic core | 1 | Supported | | High |
| C-03 | Y-shaped splitting | 2 | Partially Supported | Major | Medium |
| C-04 | Decay and splitting along b* | 2 | Partially Supported | Minor | Medium |
| C-05 | Y shape elsewhere | 1 | Supported | | High |
| C-06 | Left-right asymmetry | 2 | Partially Supported | Minor | Medium |
| C-07 | No splitting on (0-11) | 1 | Supported | | High |
| C-08 | Weakening with field | 1 | Supported | | High |
| C-09 | Intervortex coupling | 2 | Partially Supported | Minor | Medium |
| C-10 | Line N = BS/Φ0 with imaging area | 1 | Partially Supported | Minor | High |
| D-01 | Step-edge resonance | 1 | Supported | | High |
| D-02 | Peaks at chain ends | 2 | Supported | | Medium |
| D-03 | Field suppression | 2 | Supported | | High |
| D-04 | Superconducting origin | 2 | Partially Supported | Major | Medium |
| E-01 | Andreev states, sign change | 3 | Partially Supported | Major | Medium |
| E-02 | Nodes away from a, against B3u | 3 | Partially Supported | Minor | Medium |
| E-03 | Termination matters | 1 | Supported | | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jiao et al. 2020 | full_text | confirmed |
| C-003 | Sharma et al. 2025 | full_text | confirmed |
| C-004 | Yang et al. 2025 | full_text | confirmed |
| C-005 | Sengupta et al. 2001 | full_text | confirmed |
| C-006 | Gu et al. 2025 | full_text | corrected |
| C-007 | Xu et al. 2015 | full_text | confirmed |
| C-008 | Liang et al. 2021 | full_text | confirmed |
| C-009 | Li et al. 2022 | full_text | confirmed |
| C-010 | Weinberger et al. (arXiv:2307.00568) | full_text | confirmed |
| C-011 | Christiansen et al. 2025 | full_text | confirmed |
| C-012 | Zhu et al. (arXiv:2604.04883) | full_text | confirmed |
| C-013 | Yin et al. 2026 | full_text | confirmed |
| C-014 | Kashiwaya and Tanaka 2000 | metadata | unverified |
| C-015 | Lewin et al. 2023 (correction notice) | metadata | unverified |

## Appendix C: Limits of this review

- Supplemental Material not available.
- Outside papers were read as arXiv versions, mostly by searching for the relevant passages, not cover to cover.
- [31] not opened; other background references checked by record only.
- No raw data; values read from 300-600 dpi renderings.
- The (013) geometry check uses lattice parameters from the reviewer's recall (a = 4.16, b = 6.12, c = 13.95 Å), consistent with those in the paper for a and b.
