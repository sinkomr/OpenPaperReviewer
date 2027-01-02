# Review of "Inversion of magnetization anisotropy in low magnetic fields for textured Bi2223 superconductor due to magnetic responses from superconducting crystallites and intercrystalline boundaries"

| | |
|---|---|
| Paper | arXiv:2611.20560v1 (published as J. Supercond. Nov. Magn. 39, 162 (2026); the preprint was reviewed) |
| Notices on the paper | none found (arXiv page, Crossref record) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures one textured Bi2223/Ag cube at 78 K and reports that the usual magnetic anisotropy reverses at low fields. That observation holds: loops and remanence both show it. The explanation, that platelet crystallites shield the intercrystallite boundaries when the field is along c, is plausible but not shown. The paper's own field equation, with one α in the quoted range of 10–20 and the measured moments, gives the opposite ordering, and the scaling offered as confirmation would follow from other causes too. The statement that the usual ordering holds up to 1 kOe is also at odds with Fig. 2d above about 400 Oe.

**In plain language.** A ceramic superconductor made of flat, aligned flakes responds differently depending on the direction of the magnetic field. In weak fields the usual difference flips, and the data show this clearly. The reason given may be right, but the paper has not yet demonstrated it.

## 2. What the paper establishes

- The low-field inversion, for this sample (C-01, C-02), and that it belongs to the intercrystallite boundaries (C-05, D-01, D-03).
- One field-scale factor per orientation collapses the low-field remanence curves (F-01).
- The sample is textured (A-01), and its cubic shape removes overall demagnetization as a cause (A-03).
- The usual anisotropy at moderate fields, attributed to crystallite misorientation (B-02, B-04, B-05), and the orderings at 30 Oe (C-03).

Done well: using a cube, comparing loops with a separate remanence sequence, and showing virgin and descending branches on a logarithmic scale.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The quantitative field argument does not give the claimed ordering (E-06, E-04, E-05)

Eq. (5) adds α4πM of the crystallites to the screened field. The measured grain moment is larger for H∥NTP: at 15 Oe the lower bound is 0.133 emu/g against an upper bound of 0.100 emu/g for H⊥NTP. With α = 10 for both, as eq. (5) is written, the effective field is at least 134 G against at most 109 G, the reverse of the stated inequality. That inequality needs α below about 2 (below 5 even if screening were complete). An α that differs between orientations could restore it (for example 10 at H∥NTP and 20 at H⊥NTP), but the paper gives no such dependence. The sign convention is also unclear, since M is negative. The value of α comes from references that could not be checked beyond the abstract of one (YBCO). What remains is an empirical statement: the boundaries behave as if the field were scaled by about 0.62. Screening by platelets is a fair hypothesis, supported by the larger diamagnetic slope for H∥NTP, but the field at the boundaries is drawn (Fig. 4), not calculated. Stating α(θ) and the sign, and calculating the field for the measured platelet geometry, would settle it.

#### I-2: Other causes are not excluded, and the confirmations are not specific (F-02, E-02)

The factor A is fitted, and the full penetration field is a second view of the same field scale. An orientation dependence of the junctions' own field response could give both. The equal saturated remanence argues against a different zero-field boundary critical current, but not against this. An untextured control, or low-field transport Jc(H) at both orientations, would separate the cases.

#### I-3: The high-field ordering is reversed in part of the stated range (B-01)

In Fig. 2d, ΔM(90°) exceeds ΔM(0°) from about 400 Oe to near 1 kOe: 0.085 against about 0.05 emu/g at 500 Oe. The abstract and conclusions need the field window narrowed, and the crossing deserves a sentence of explanation. The low-field result is not affected.

![Fig. 2d of the paper: the 90° curve lies above the 0° curve at high field](figures/fig2d_crossing.png)

*Look at |H| above 500 Oe: green (90°) is above black (0°). From Fig. 2d of Balaev et al., arXiv:2611.20560v1; cropped and resized.*

## 4. Minor and cosmetic points

- At 30 Oe the remanences are equal, not MR(H∥NTP) > MR(H⊥NTP) as p. 8 says (C-04).
- The derivative minimum at 32 ± 5 Oe is not defined for 90°; "about 30 Oe" works as a lower bound (D-02).
- Equal remanence does not by itself show that the same boundaries carry current (D-04).
- Dismissing crystallite demagnetization covers only local-field enhancement (E-01).
- The HFP ordering holds only above the noise floor; Fig. 6 caption and axis differ in sign (F-03).
- Tc and R = 0 values are given without data (A-02).
- The single-crystal anisotropy figure and α = 10–20 could not be checked (B-03, E-03).
- Reference list: ref. 26 year printed 2023 (record 2012); ref. 21 pages "59–55".

## 6. References

Ref. 21 (read as its arXiv preprint) supports the misorientation account. Ref. 23 (abstract) supports the argument against c-axis tunnelling only in part: it reports a lower, not absent, current across twist boundaries. Ref. 32 (abstract) supports flux amplification in YBCO; no α value was visible. Refs. 33, 41 and 8 could not be read for the numbers used. Ref. 19, apparently the closest earlier work by the same group, could not be opened, so what is new here relative to it was not assessed.

## 7. Methods

- Sample: one cube, no control, texture not quantified for this piece.
- Magnetometry: residual field and calibration not stated, though effects are read at a few oersted.
- Analysis: sound design; no uncertainties on Hc1G, A or HFP.
- Model: not evaluated against the data.
- No repeats or data statement.

## 8. What would settle the open questions

1. Evaluate eq. (5) with stated sign, α(θ) and measured grain moments. (Smallest set for I-1, with item 2.)
2. Magnetostatic calculation of the boundary field for stacked platelets, predicting A(θ).
3. An untextured control cube, or low-field Jc(H) by transport at both orientations.
4. ΔM ratio against H up to 1 kOe.
5. A second cube and remount; residual field; deposited data.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Anisotropy up to 1 kOe | established in part |
| C-01: Low-field inversion | established |
| D-03: Boundaries alone below 30 Oe | established |
| E-04: Explanation of the inversion | established in part |
| E-05: Screening of the interior | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Texture | 1 | Supported | none | High |
| A-02 | Characterization values | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Sample demagnetization | 1 | Supported | none | High |
| B-01 | Anisotropy up to 1 kOe | 1 | Partially Supported | Major | High |
| B-02 | Ordering of |M| | 1 | Supported | none | High |
| B-03 | Single-crystal anisotropy | 1 | Cannot Evaluate | Minor | Low |
| B-04 | Origin of reduced anisotropy | 1 | Supported | none | High |
| B-05 | Anisotropy is typical | 1 | Supported | none | Medium |
| C-01 | Low-field inversion | 2 | Supported | none | High |
| C-02 | Low-field window in M | 1 | Supported | none | High |
| C-03 | Ordering at 30 Oe | 1 | Supported | none | High |
| C-04 | Remanence order at 30 Oe | 1 | Contradicted | Minor | High |
| C-05 | Inversion belongs to the boundaries | 2 | Supported | none | Medium |
| D-01 | Two-step remanence | 1 | Supported | none | High |
| D-02 | Value of Hc1G | 2 | Partially Supported | Minor | High |
| D-03 | Boundaries alone below 30 Oe | 2 | Supported | none | Medium |
| D-04 | Same boundaries for all orientations | 2 | Partially Supported | Minor | Medium |
| E-01 | Crystallite demagnetization dismissed | 2 | Partially Supported | Minor | Medium |
| E-02 | Junction anisotropy dismissed | 2 | Partially Supported | Major | Medium |
| E-03 | Value of the compression parameter | 1 | Cannot Evaluate | Minor | Low |
| E-04 | Explanation of the inversion | 2 | Partially Supported | Major | Medium |
| E-05 | Screening of the interior | 2 | Partially Supported | Major | Medium |
| E-06 | Ordering of the effective field | 2 | Contradicted | Major | Medium |
| F-01 | Scaling of remanence | 1 | Supported | none | High |
| F-02 | Scaling as confirmation | 2 | Unsupported | Major | High |
| F-03 | Full penetration field ordering | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gokhfeld et al., doi:10.1007/s10948-022-06454-8 | full_text | confirmed |
| C-002 | Hensel et al., doi:10.1103/PhysRevB.51.15456 | abstract | confirmed |
| C-003 | Balaev et al., doi:10.1063/1.3657775 | abstract | confirmed |
| C-004 | Clayton et al., doi:10.1088/0953-2048/17/9/020 | abstract | confirmed |
| C-005 | Pérez et al., doi:10.1088/0953-2048/9/3/007 | abstract | confirmed |
| C-006 | Gokhfeld et al., doi:10.1134/S1063783420070069 | abstract | confirmed |
| C-007 | Petrov et al., doi:10.1088/0953-2048/21/10/105019 | abstract | confirmed |
| C-009 | Balaev et al., doi:10.61011/PSS.2025.07.61866.156-25 | none | unverified |
| C-011 | Balaev et al., doi:10.1007/s10948-023-06608-2 | metadata | unverified |
| C-012 | Balaev et al., doi:10.1007/s10948-021-05812-2 | metadata | unverified |
| C-013 | JCGM 100:2008 (GUM), dropped in Phase 7 | none | removed |

## Appendix C: Limits of this review

- The published version was not opened beyond its record and abstract; it may differ from the preprint.
- Refs. 19, 33 and 41 were not read; journals.ioffe.ru and a repository copy of ref. 23 were blocked by the network policy.
- Values were read from raster figures; no raw data are available.
- The grain-moment estimate rests on a sample mass inferred from Figs. 2 and 6, and on the cube being about 1 mm; the conclusion of I-1 survives a factor of five in the mass or density, but assumes one α for both orientations.
- Ad hoc checklist items are unverified judgement.
