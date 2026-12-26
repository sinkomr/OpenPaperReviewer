# Review of "Emergent low-energy thermodynamics and universal B/T scaling in α-RuCl3"

| | |
|---|---|
| Paper | arXiv:2610.16961v1 |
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

The paper reports specific heat of α-RuCl3 to 35 T and argues that one energy scale proportional to field gives universal B/T scaling from the antiferromagnetic boundary upward, casting doubt on a perturbative Kitaev starting point away from the c axis. The measurements show a clear field-induced hump whose position moves roughly linearly with field and strongly with field angle. The stronger statements go further than the data. The scaling is demonstrated only for the hump at 11-25 K after a temperature-dependent amplitude and background; B*/T drifts upward near the ordered phase; and the data below 11 K do not follow the fitted two-level form. The most important reason is that the paper's own low-temperature and near-boundary data depart from the claimed range of validity.

**In plain language.** The experiment sees a bump in how much heat the crystal absorbs, and the bump moves to higher magnetic field as temperature rises. That behaviour is real in the data. The claim that one simple rule describes it over the whole range is only partly shown. The data also cannot yet rule out the more exotic explanation in all its forms.

## 2. What the paper establishes

- A broad field-induced hump in C(B), from about 8 to 22.5 K, seen in raw sweeps (A-01).
- Its position keeps B*/T between 1.17 and 1.27 T/K over 11-22.5 K (B-04), and two-level fits describe the sweeps above about 9 T at 11-25 K (B-05, C-01).
- The fitted lattice term agrees closely with the independent estimate of Ref. [1] (C-03); C falls and saturates at high field at 1.4-6.7 K (C-04).
- The peak field depends strongly on angle, with no maximum near c up to 35 T (D-01, D-03); the two-level weight is small (D-04).
- The cited calculations and measurements are represented correctly in E-03, E-04, F-01, F-02.

The angle series of sixteen orientations is a good internal check that the hump is set by the field's coupling to the spins.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Scaling is shown over a narrower range than claimed (B-01, B-02)

The magnetic term is A(T) f(B/T) with A rising about 70% from 11 to 25 K, on a background fitted at each temperature, and no overlay tests the collapse. At matched B/T ≈ 2.24 the non-lattice part is about 82 mJ/mol-K at 6.7 K and 120 at 11.09 K. With g = 2.86 and A = 0.083 the model exceeds the measured excess 2-3.5 times at 4.5-6.7 K and falls three orders short at 1.37 K (assumes A stays flat below 11 K). Would resolve: C - Cph against B/T at all temperatures.

#### I-2: B* is not proportional to T near the boundary (A-05, E-06)

The twelve B* points of Fig. 1c, digitized, give B*/T from 1.39 at 7.9 K to about 1.19 above 14 K, and a free-intercept fit of B* = (1.09 ± 0.03 T/K) T + (1.8 ± 0.4) T (errors from scatter only). This narrows A-05 and the statement in the discussion (E-06) that a proportional relation continues to the boundary: the relation stays roughly linear there but is not proportional. It is a departure of the kind the paper says calculations predict, though smaller than a scale closing near 7 T. Would resolve: tabulated B* with errors and a free-intercept fit.

#### I-3: The case against a perturbative Kitaev description lacks a quantitative comparison (E-01)

The paper states the leading-order expectation (a field-independent flux gap, a Majorana gap cubic in field) but computes no C(B,T) or B*(T) from it, and the in-plane field direction is not given although the low-energy gap is reported to depend on it [C-005]. The hump position at high field is unlike a field-independent flux gap, which disfavours a purely perturbative reading there; it does not choose between non-perturbative Kitaev and other descriptions [C-003]. Would resolve: both predictions for the stated direction against the data.

#### I-4: No second energy scale is not the same as none present (E-07)

The B* offset, the drift of A and the low-temperature mismatch are not analysed as possible second scales. Ref. [11], cited by the paper, reports for H∥a a low-temperature gap that peaks near 15 T and then falls [C-003]; this is a different observable and is not discussed. Would resolve: a stated detection limit and a comparison with that result.

## 4. Minor and cosmetic points

- A-02: no measured maximum at 24.76 K.
- A-03: no resolved maximum in Cm(T) at 35 T.
- A-04: T* and B* differ by about 3 K at 12 T.
- B-03: "almost entirely" omits the low-field upturn.
- B-06: 17° and 26° curves deviate from the collapse.
- B-07: deviations reach about 8 T, not 5 T.
- C-02: growth of A has other possible causes.
- C-05: 35 T values near 11 K still contain about 0.06-0.08 J/mol-K of tail.
- D-02: gab ≈ 2.8 and strong anisotropy hold, but no data lie below 26°: a fit of the digitized points gives gc² = 0.10 ± 0.31 and the paper's second fit gc ≈ 0. Quote a bound (gc below about 1, ratio at least about 3) instead of 0.4 and 7.
- E-02: the difference from the perturbative picture is qualitative (peak position against leading-order gaps), with no quantitative prediction.
- E-05: only linearity matches a polarized state.
- E-08: the low-field limit is excluded from the scaling function.
- F-03: Ref. [1] says the remaining entropy is not recovered, not recovered later.
- F-04: Refs. [33], [35] do not report B/T scaling.
- Fig. 4c caption is mislabelled; no methods section, sample description or data statement.

## 6. References

Refs. [1], [2], [8], [9], [20], [29], [31], [34], [38] support their use (Ref. [1] only in part, on entropy). Refs. [11], [24], [25] support part of what they are cited for or carry results the paper does not discuss. Refs. [33], [35] do not report the scaling they are cited for. Ref. [32] was not opened.

## 7. Methods

Sound: the raw sweeps are smooth, the lattice term is cross-checked against the literature, and the angle series is dense. Gaps: no methods section or sample information, in-plane direction unstated, no uncertainties on B*, α or g, no fit windows or residuals, no collapse overlay, no data statement.

## 8. What would settle the open questions

1. Overlay of the subtracted magnetic specific heat against B/T for 1.4-25 K (with I-1, decides the range of scaling).
2. Tabulated B*(T) with errors and a free-intercept fit.
3. The in-plane direction, and data along both a and b.
4. Perturbative and non-perturbative predictions against the data.
5. Fields above 35 T near c.
6. Methods, sample characterization and data deposit.

No Critical finding was made; items 1-4 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: B* = αT from the AFM boundary up | established in part |
| B-01: universal B/T scaling with one scale | established in part |
| B-02: persists from the AFM boundary to highest fields | established in part |
| E-01: perturbative Kitaev may not be the starting point | established in part |
| E-07: no exchange-set scale resolved | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | broad field-dependent feature | 1 | Supported | none | High |
| A-02 | maximum at each temperature | 1 | Partially Supported | Minor | High |
| A-03 | maximum in Cm(T) | 1 | Partially Supported | Minor | High |
| A-04 | T* and B* mutually consistent | 2 | Partially Supported | Minor | Medium |
| A-05 | B* = αT, α = 1.17 T/K | 2 | Partially Supported | Major | Medium |
| B-01 | universal B/T scaling with one scale | 2 | Partially Supported | Major | Medium |
| B-02 | persists from the AFM boundary to the highest fields | 2 | Partially Supported | Major | Medium |
| B-03 | controlled almost entirely by the Zeeman-like energy | 2 | Partially Supported | Minor | High |
| B-04 | maximum at the same B/T | 2 | Supported | none | High |
| B-05 | Schottky form at higher fields | 2 | Supported | none | High |
| B-06 | scaling across all fields except low | 2 | Partially Supported | Minor | Medium |
| B-07 | deviations only below 5 T | 1 | Partially Supported | Minor | High |
| C-01 | amplitude values | 2 | Supported | none | High |
| C-02 | growth of A means more states | 2 | Partially Supported | Minor | Medium |
| C-03 | fitted lattice term | 1 | Supported | none | High |
| C-04 | low-temperature decrease and saturation | 1 | Supported | none | High |
| C-05 | 35 T values coincide with fitted lattice term | 2 | Partially Supported | Minor | Medium |
| D-01 | strong anisotropy | 2 | Supported | none | High |
| D-02 | geff,c ≈ 0.4 and ratio 7 | 2 | Partially Supported | Minor | High |
| D-03 | c-axis crossover beyond 35 T | 2 | Supported | none | Medium |
| D-04 | small entropy | 2 | Supported | none | Medium |
| E-01 | perturbative Kitaev limit may not be the starting point | 3 | Partially Supported | Major | Medium |
| E-02 | differs from the Majorana-flux picture | 3 | Partially Supported | Minor | Medium |
| E-03 | DMRG slope nearly twice | 2 | Supported | none | Medium |
| E-04 | c-axis spin liquid in calculations | 1 | Supported | none | High |
| E-05 | consistent with a polarized state | 2 | Partially Supported | Minor | Medium |
| E-06 | single proportional relation down to the boundary | 2 | Partially Supported | Major | Medium |
| E-07 | no exchange-set scale resolved | 2 | Partially Supported | Major | Medium |
| E-08 | no power law in either limit | 2 | Partially Supported | Minor | Medium |
| F-01 | perturbative window 0.03|K| | 1 | Supported | none | Medium |
| F-02 | magnetotropic scaling | 1 | Supported | none | High |
| F-03 | entropy budget from Ref. [1] | 1 | Partially Supported | Minor | High |
| F-04 | B/T scaling in other magnets | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Widmann et al., Thermodynamic evidence of fractionalized excitations in α-RuCl3, Physical Review B 99, 094415 (2019) | full_text | confirmed |
| C-002 | H. Li et al., Identification of magnetic interactions and high-field quantum spin liquid in α-RuCl3, Nature Communications 12, 4007 (2021) | full_text | confirmed |
| C-003 | K. Imamura et al., High-field fate of the Kitaev quantum spin liquid in α-RuCl3, arXiv:2608.18530 (2026) | full_text | confirmed |
| C-004 | K. A. Modic et al., Scale-invariant magnetic anisotropy in RuCl3 at high magnetic fields, Nature Physics 17, 240 (2021) | full_text | confirmed |
| C-005 | O. Tanaka et al., Thermodynamic evidence for a field-angle-dependent Majorana gap in a Kitaev spin liquid, Nature Physics 18, 429 (2022) | full_text | confirmed |
| C-006 | D. A. S. Kaib, S. M. Winter, R. Valentí, Kitaev honeycomb models in magnetic fields: Dynamical response and dual models, Physical Review B 100, 144445 (2019) | full_text | confirmed |
| C-007 | L. Janssen, M. Vojta, Heisenberg-Kitaev physics in magnetic fields, J. Phys.: Condens. Matter 31, 423002 (2019) | full_text | confirmed |
| C-008 | J. S. Gordon et al., Theory of the field-revealed Kitaev spin liquid, Nature Communications 10, 2470 (2019) | full_text | confirmed |
| C-009 | T. Sato et al., Scale-invariant magnetic anisotropy in α-RuCl3: A quantum Monte Carlo study, Physical Review B 110, L201114 (2024) | full_text | confirmed |
| C-010 | J. C. Inácio et al., Dynamical magnetotropic susceptibility as a new probe of Kitaev materials and beyond, arXiv:2605.00568 (2026) | full_text | confirmed |
| C-011 | H. Murayama et al., Universal scaling of the specific heat in S=1/2 quantum kagome antiferromagnet herbertsmithite, Physical Review B 106, 174406 (2022) | full_text | confirmed |
| C-012 | J. P. Sheckelton et al., Local magnetism and spin correlations in the geometrically frustrated cluster magnet LiZn2Mo3O8, Physical Review B 89, 064407 (2014) | full_text | confirmed |
| C-013 | M. Klanjšek et al., A high-temperature quantum spin liquid with polaron spins, Nature Physics 13, 1130 (2017) | full_text | confirmed |
| C-014 | I. Kimchi et al., Scaling and data collapse from local moments in frustrated disordered quantum spin systems, Nature Communications 9, 4367 (2018) | full_text | confirmed |
| C-015 | K. Imamura et al., Physical Review X 14, 011045 (2024) | none | unverified |
| C-016 | K. Kitagawa et al., Nature 554, 341 (2018) | none | unverified |
| C-017 | A. Shragai et al., Nature 652, 1166 (2026) | metadata | unverified |

## Appendix C: Limits of this review

- No tabulated data: values were read from the embedded figure rasters; fit errors reflect scatter only.
- Outside sources were read as arXiv versions, several only in part, and not compared with the published versions.
- Refs. [3], [13] and [32] of the paper were not opened; correction notices were not searched for beyond the record lookup.
- The low-temperature model comparison assumes g = 2.86 and A = 0.083 below 11 K.
- No supplementary material exists for this paper.
