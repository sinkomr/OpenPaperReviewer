# Review of "Growth and anisotropic directional dependent transport properties of Altermagnetic CrSb"

| | |
|---|---|
| Paper | arXiv:2611.27072, v1 (submitted 20 Nov 2026) |
| Notices on the paper | none found (arXiv listing opened 2026-12-18: no correction, withdrawal or retraction notice, no ancillary files) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (skill, unmodified) |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Phase 7 agent | claude-sonnet-5-5, separate context; effort: none exposed |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial. Two outside sources are recorded at metadata level only (C-007, C-008) and three are used at abstract level (C-006, C-009, C-011); statements resting on them are marked in the text.

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows CrSb crystals by Sb self-flux, Bi flux and iodine vapour transport, and compares their structure, magnetization, resistivity, magnetoresistance (MR) and Hall effect, using one crystal per route in the main figures. It establishes that the three recipes give three different crystal habits, that all three crystals have the NiAs-type structure and a small, antiferromagnet-like susceptibility, that all are metallic with positive non-saturating MR, and that the Hall coefficient has opposite sign for B ∥ c and B ∥ b at 300 K and in low field, as reported by others. The central comparative conclusions do not follow from the data as they stand: the Bi-flux crystal has a lower RRR and MR than the Sb-flux and CVT crystals shown, but the paper's own second Sb-flux crystal (RRR 10.8, MR about 90% against 6.7 and 16%) varies within one route by amounts of the same order as the routes differ from each other, so attributing the differences to growth conditions, calling the results "reproducible" across routes, and offering a "framework for selecting" crystals by transport are not supported. A smaller set of internal inconsistencies (the CVT X-ray temperature, a quoted MR value, the absent EDX) needs correction.

**In plain language.** The authors made CrSb crystals in three different ways and measured their electrical and magnetic behaviour. The crystals look different but have the same atomic structure, and they share some basic behaviours that other groups have also reported. They found that one type of crystal conducts more poorly and responds less to a magnetic field, and conclude that how the crystal is grown changes how electrons scatter. But they measured one crystal of each type, and a second crystal of the same type shown in an appendix differs by a similar amount, so the conclusion about growth is not yet shown.

## 2. What the paper establishes

- **Growth and habit (A-01, A-03).** The three recipes give rods (Sb flux), needles (Bi flux) and plates (CVT), with c along the long dimension of the flux crystals and normal to the CVT plates (orientation by Laue diffraction, stated but not shown). For these three recipes only (A-02); another Sb self-flux recipe gives plates [C-001].
- **Structure (B-01, B-02, B-04, B-05).** SC-XRD gives the same hexagonal P63/mmc NiAs-type structure for the three crystals, with a differing by under 0.06% and c by 0.67% among the crystals measured. The tables are internally consistent (bond lengths recompute from the lattice parameters), and the SAED values agree with SC-XRD within 2.3σ.
- **Magnetization (C-01, C-02, C-03, C-04, C-06).** Small susceptibilities, χab (5-8 × 10⁻⁴) above χc (0.1-1.6 × 10⁻⁴) at all temperatures to 400 K, linear M(B) to 7 T and no transition in range, with a distinct paramagnetic-like term at 1.8 K for B ∥ c in the Bi-flux crystal (about ten times the M at 7 T of the other two).
- **Transport (D-01, D-02, D-03, D-04, E-01, E-02, E-03, E-06, E-07, E-08).** All crystals are metallic with positive, non-saturating MR. The Sb-flux and CVT crystals shown have the same RRR (6.3-6.7) and MR (16-20%) within about 6%. The Bi-flux crystal has RRR 2.6-4.0 and 3.6-6.3% MR in two geometries, in line with the established link between RRR and MR [C-001]; "consistent with stronger carrier scattering" is the usual reading of that pattern.
- **Hall effect (F-01, F-03, F-06, F-07, F-08, F-09).** ρyx is nonlinear below about 200 K; the Hall coefficient has opposite sign for B ∥ c and B ∥ b at 300 K and in low field in all three crystals, with the values of Table III recomputing from Fig. 6 within 5%. This reproduces the direction-dependent conduction polarity of [31] [C-002], whose calculation and Seebeck data supply the intrinsic-origin argument. A second Sb-flux crystal differs strongly in MR and RRR (F-06).
- **Methods done well.** A fully described symmetrisation protocol for MR and Hall data; internally consistent crystallographic tables; magnetization data consistent between χ(T) and M(B); a stated disclosure of the Ga/FIB effect on the Bi-flux device; and the appendix presentation of a second Sb-flux crystal that shows within-route variation.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Differences between three single crystals are presented as an effect of the growth route (E-05, F-10, G-01, G-02, G-04)

What is wrong. The abstract and conclusion state that Bi-flux crystals "show enhanced residual resistivity and a substantially reduced magnetoresistance", that the results "establish the reproducibility of anisotropic magnetotransport across distinct growth routes" and highlight "the sensitivity of carrier scattering to crystal-growth conditions" (E-05, G-01, G-02). The data are one crystal per route (the number of crystals grown and measured per route is not stated). The paper's own Fig. 7 and p. 9 show a second Sb-flux crystal with RRR 10.8 (6.4-6.7 in the first), MR about 90% (16-20%) and a different Hall curvature, so that within the Sb-flux route (I ∥ c, the one geometry measured on both crystals) RRR varies by a factor 1.6-1.7 and MR by 5.6, against Bi-flux versus Sb-flux factors of 2.6 (RRR) and 4.4 (MR) in the same geometry (1.6-2.6 and 3.2-4.4 over both geometries): of the same order, with the MR spread within a route the larger. The paper says that most Sb-flux samples resemble Figs. 3-5 and only "a subset" resembles Fig. 7, without giving the size of the subset or the number of Bi-flux crystals measured, and it says so ("sensitive not only to the growth method but also to sample-to-sample variations"), which leaves the route effect unseparated (F-07). CVT crystals from three other laboratories span RRR 3.7-8.9 (a factor 2.4) and MR 27-53% [C-002, C-004, C-005] against RRR 6.3-6.7 and MR 17-20% in this paper's CVT crystal, and RRR and MR move together across CrSb samples [C-001], so the Bi-flux differences are of a size seen within one route. The Bi-flux ρxx data come from a FIB device with Ga and Pt processing, whose ρ(300 K) (about 136 µΩ cm) is twice that of the other crystals, and neither composition (the EDX is not shown) nor Bi content was measured. Paper locations: Figs. 4(b), 5(b), (e), 7; pp. 7-9. A narrower form stands: the Bi-flux crystal measured has a lower RRR and MR than the Sb-flux and CVT crystals shown, with the lower RRR and MR going together as expected from scattering; the Hall sign pattern (F-03, F-08) is present in all three. The claim that transport magnitude and field dependence are set by growth (F-10, G-04) holds only in the broad sense that crystals differ with each growth run (Fig. 7, p. 9); that the route sets them is not shown (Partially Supported).

What would resolve it. RRR, ρ(T), MR and Hall data for at least three crystals from each route, measured in one geometry, with composition and a Kohler plot, so that the spread within a route is set against the difference between routes.

#### I-2: A "framework for selecting" crystals for transport and spintronic work is not provided (G-03)

What is wrong. The abstract, Sec. I and the conclusion offer a "comparative framework" and a "practical guide" for choosing a route by crystal morphology, orientation "and transport characteristics". The morphology and orientation parts stand: the habit and size of crystals from the three recipes are given (A-01, A-03), though one other self-flux recipe gives plates [C-001] (A-02). The transport part rests on I-1, on conditions that are not equivalent between routes (different precursor purity, composition, profile and measured geometry, including a FIB device) and on no measurement bearing on spintronic or altermagnetic properties (no AHE, ARPES, spin-dependent or magnon data). A guide for selection would give yield and the spread of properties over repeated growths. Paper locations: Abstract; p. 2; Sec. IV.

What would resolve it. Yield, size and property distributions from repeated growths of each recipe, or a narrowing of the claim to the habit, size and orientation of the three recipes.

## 4. Minor and cosmetic points

- **Temperature of the CVT SC-XRD (B-06, Minor; Contradicted).** Table I (p. 3) lists 250.00 K for the CVT crystal; Sec. II (p. 2) says 120 K. The c-axis comparison (B-02, B-03) depends on which is right; the effect of temperature on c is not quantified here [C-006, abstract only].
- **c-axis sensitivity (B-03, Minor).** The 0.67% spread in c rests on three crystals, fixed occupancies and no composition; "particularly sensitive to growth conditions" is not shown.
- **Bi-flux MR at 1.8 K (E-04, Minor).** The text says about 8% at 1.8 K for I ∥ a, B ∥ c; Fig. 5(b) gives about 6.3% at 1.8 K and 8.5% at 10 K. The 1.8 K MR is below the 10 K MR in that panel only.
- **Resistivity anisotropy (D-05, Minor; D-04).** ρzz/ρxx is 0.83, 0.70 and 1.9 (Sb-flux, Bi-flux, CVT), as plotted; geometry factors are not stated, CVT ρzz is 2.2 times that of the Sb-flux crystal while ρxx agrees, and CVT crystals elsewhere show equal in-plane and cross-plane resistivity [C-002]. A growth cause is not shown.
- **Hall details (F-02, F-04, F-05, Minor).** The Bi-flux ρxz is sublinear below 100 K; Table III gives nH to four digits with no uncertainty, and thickness errors (10-20% is my estimate) are as large as the differences between crystals; the nonlinearity ranking is visual. The polarity at 1.8 K and 9 T is field-dependent for ρyx (positive above about 4 T in Bi-flux and CVT), and the paper does not say which slope defines the sign (F-03).
- **Bi-flux upturn (C-05, Unsupported, Minor).** Observed (C-01); its origin is a list of possibilities, with no Curie fit or composition result.
- **Citation of the spin splitting (H-01, Minor).** "∼ 1 eV [6, 17]": [6] reports 0.6 eV [C-009]; [17] states 1200 meV, quoted from other work [C-010]; 0.93 eV is reported in [9] [C-011]. "About 1 eV" is a rounding of that range.
- **Cosmetic.** CVT ρxx RRR is 6.3 in Fig. 4(c), 6.4 in the text; Sb Ueq in Table II (0.001(1)) does not match Table IV (about 0.003 Å²); Sb z is 0.75 in Table II and 0.25 in Tables VI and IX, all labelled 2c; "b is used for [001]" on p. 7 should read c; the DOI of [16] has a space; [33] has no title; SHELXL is not cited; a small upturn also appears in the Sb-flux χ(T) in Fig. 3(a) though the text says it is absent; the Introduction calls the Bi-flux RRR "slightly lower" (4.0 and 2.6 against 6.3-6.7).
- **Missing results.** The EDX named in Sec. I is not shown; the Laue patterns are not shown; no data availability statement.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [31] Rai et al. [C-002] (full text): supports the use for the direction-dependent Hall polarity; the same low-field sign pattern in CVT crystals, with DFT, Seebeck and a doping test. In its crystals ρ in-plane and cross-plane coincide.
- [29] Urata et al. [C-003] and [28] Bai et al. [C-004] (full text): support multicarrier conduction and MR comparison; their MR (above 30%, 27%) is higher than the paper's 16-20%, so "comparable" is loose. [28] also reports a field-dependent sign of the in-plane Hall coefficient, as in Fig. 6(b), (c).
- [30] Peng et al. [C-005] (full text): supports the MR use; TN 712 K; CVT crystals with RRR 8.94 and MR 52.6%.
- [37] Yuan et al. [C-006] (abstract only): the neutron-diffraction attribution for the moment direction could not be checked; the moment direction is stated in [C-002].
- [6] Reimers et al. [C-009] and [9] Ding et al. [C-011] (abstract only), [17] Zhou et al. [C-010] (full text, relevant passage): see H-01.
- Not cited by the paper: Paul et al. [C-001] (full text), relevant for self-flux growth, RRR and MR.
- [35], [36], [38], [18], [20], [25]-[27], [23]: not opened.

## 7. Methods

Sound: the structure determination and its tables; the magnetization data as measured; the MR and Hall symmetrisation protocol; internal consistency of the Hall densities with the figure; the sign pattern of the Hall effect. Gaps: one crystal per route and no count (Topic 1); no composition data despite the EDX statement; the CVT temperature entry; geometry and its uncertainty not given, and a ρzz bar cut from a plate whose c-axis is normal to it not described (Topic 4); no uncertainties on RRR, MR or nH (Topic 7); a Hall-polarity criterion not stated and no multicarrier fit (Topic 6); no data statement.

## 8. What would settle the open questions

Smallest set for I-1 (the Major finding): ρ(T), MR and Hall data for at least three crystals per route in one geometry, with the geometry and its uncertainty, composition (EDX or similar) and a Kohler plot. In order of decisiveness:

1. Repeated crystals per route, same geometry (I-1).
2. The CVT SC-XRD temperature, and SC-XRD of the three crystals at one temperature with refined occupancies (B-06, B-03).
3. Composition of each measured crystal, including Bi (E-05, C-05).
4. Geometry factors with uncertainty, and the anisotropy by a contact-independent method (D-04, D-05).
5. A Hall analysis giving the sign by a stated criterion, with a two- or three-band fit (F-03, F-04).
6. A Curie and Brillouin fit of the Bi-flux upturn (C-05).
7. For G-03: yield and spread from repeated growths, or a narrower claim.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: distinct crystal morphologies | established |
| B-01: same hexagonal NiAs-type structure | established |
| C-01: broadly consistent AFM response, Bi-flux low-temperature term | established |
| D-01: metallic in all three | established |
| E-01: positive, nonsaturating MR | established |
| E-02: Sb-flux and CVT comparable RRR and MR | established (for the two crystals shown) |
| E-05: Bi-flux enhanced residual resistivity, reduced MR | established in part |
| E-06: consistent with stronger carrier scattering | established |
| F-03: field-current configuration dependence, opposite Hall polarities | established |
| G-01: reproducibility of anisotropic magnetotransport | established in part |
| G-02: sensitivity of carrier scattering to growth conditions | established in part |
| G-03: comparative framework for selecting crystals | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Distinct morphologies from the three routes | 1 | Supported | none | High |
| A-02 | Growth method governs morphology | 1 | Partially Supported | Minor | Medium |
| A-03 | c-axis along the long dimension (flux) and out of plane (CVT) | 1 | Supported | none | Medium |
| A-04 | No systematic comparison under equivalent conditions exists | 1 | Supported | none | Low |
| B-01 | Same hexagonal NiAs-type structure for all three routes | 1 | Supported | none | High |
| B-02 | In-plane variation below 0.06%, c-axis variation about 0.67% | 1 | Supported | none | High |
| B-03 | c-axis particularly sensitive to growth conditions | 2 | Partially Supported | Minor | Medium |
| B-04 | SAED lattice parameters agree with SC-XRD | 1 | Supported | none | Medium |
| B-05 | Additional diffraction features in SAED and the precession image | 1 | Supported | none | Medium |
| B-06 | SC-XRD at T = 120 K | 1 | Contradicted | Minor | High |
| C-01 | Broadly consistent antiferromagnetic response, with an extra low-temperature contribution in Bi-flux crystals | 1 | Supported | none | Medium |
| C-02 | χab > χc throughout | 1 | Supported | none | High |
| C-03 | Anisotropy consistent with moments along c, per neutron diffraction [37] | 1 | Supported | none | Medium |
| C-04 | No transition up to 400 K, TN ∼ 700 K | 1 | Supported | none | High |
| C-05 | Origin of the Bi-flux upturn | 1 | Unsupported | Minor | Medium |
| C-06 | Linear M(B) to 7 T | 1 | Supported | none | High |
| D-01 | Metallic behaviour in all three samples | 1 | Supported | none | High |
| D-02 | RRR 6.7 and 6.4 for ρzz and ρxx (Sb-flux and CVT) | 1 | Supported | none | High |
| D-03 | Bi-flux crystals: higher residual resistivity, RRR 4.0 and 2.6 | 2 | Supported | none | Medium |
| D-04 | ρzz > ρxx in CVT crystals, opposite to the flux crystals | 2 | Supported | none | Medium |
| D-05 | Anisotropy may be sensitive to growth conditions | 2 | Unsupported | Minor | Medium |
| E-01 | Positive, nonsaturating, roughly quadratic MR to 9 T in all three | 1 | Supported | none | High |
| E-02 | Sb-flux and CVT crystals have comparable RRR and MR | 1 | Supported | none | Medium |
| E-03 | MR about 16% and about 20% for Sb-flux and CVT | 1 | Supported | none | High |
| E-04 | Bi-flux MR about 8% and 3.5% at 1.8 K and 9 T | 1 | Partially Supported | Minor | High |
| E-05 | Bi-flux crystals show enhanced residual resistivity and substantially reduced MR | 2 | Partially Supported | Major | Medium |
| E-06 | Consistent with stronger carrier scattering | 2 | Supported | none | Medium |
| E-07 | Orbital MR, compatible with multicarrier conduction [29] | 1 | Supported | none | Medium |
| E-08 | MR magnitudes comparable to [28, 29] | 1 | Supported | none | Medium |
| F-01 | Nonlinear ρyx below about 200 K in all three, consistent with multicarrier transport | 2 | Supported | none | Medium |
| F-02 | ρxz predominantly linear with a positive Hall coefficient | 2 | Partially Supported | Minor | High |
| F-03 | Hall response depends on field-current configuration: nonlinear, with opposite polarities | 2 | Supported | none | Medium |
| F-04 | Effective Hall carrier densities in Table III | 1 | Partially Supported | Minor | Medium |
| F-05 | Degree of nonlinearity: CVT largest, Bi-flux smallest | 2 | Partially Supported | Minor | Medium |
| F-06 | A subset of Sb-flux crystals: larger nonlinear Hall response, MR about 90%, RRR about 10.8 | 1 | Supported | none | High |
| F-07 | Transport sensitive to sample-to-sample variation within a route | 2 | Supported | none | Medium |
| F-08 | Consistent with direction-dependent conduction polarity in CrSb [31] | 1 | Supported | none | High |
| F-09 | Hall polarity primarily associated with intrinsic electronic structure | 2 | Supported | none | Medium |
| F-10 | Growth-dependent scattering influences magnitude and field dependence | 2 | Partially Supported | Major | Medium |
| G-01 | Reproducibility of anisotropic magnetotransport across routes | 2 | Partially Supported | Major | Medium |
| G-02 | Sensitivity of carrier scattering to crystal-growth conditions | 2 | Partially Supported | Major | Medium |
| G-03 | A comparative framework for selecting crystals | 2 | Partially Supported | Major | Medium |
| G-04 | Growth-sensitive and robust features of charge transport | 2 | Partially Supported | Major | Medium |
| H-01 | Large spin splitting of about 1 eV [6, 17] | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Paul et al., Thermodynamic and transport properties of high-quality single crystals of the altermagnet CrSb, arXiv:2603.02835v2 (2026) | full text | confirmed |
| C-002 | B. Rai et al., Direction-dependent conduction polarity in altermagnetic CrSb, Adv. Sci. 12, 2502226 (2025); arXiv:2502.02231v2 | full text (arXiv version) | confirmed |
| C-003 | T. Urata, W. Hattori, H. Ikuta, High mobility charge transport in a multicarrier altermagnet CrSb, arXiv:2403.19233v2 | full text | confirmed |
| C-004 | Y. Bai et al., Nonlinear field dependence of Hall effect and high-mobility multi-carrier transport in an altermagnet CrSb, Appl. Phys. Lett. 126 (2025); arXiv:2409.14855 | full text (arXiv version) | confirmed |
| C-005 | X. Peng et al., Scaling behavior of magnetoresistance and Hall resistivity in the altermagnet CrSb, Phys. Rev. B 111, 144402 (2025); arXiv:2412.12263 | full text (arXiv version) | confirmed |
| C-006 | J. Yuan, Y. Song, X. Xing, J. Chen, Magnetic structure and uniaxial negative thermal expansion in antiferromagnetic CrSb, Dalton Trans. 49, 17605 (2020) | abstract | confirmed for the lattice-temperature dependence only; the neutron attribution of C-03 is unverified |
| C-007 | H. C. Montgomery, Method for measuring electrical resistivity of anisotropic materials, J. Appl. Phys. 42, 2971 (1971) | metadata | unverified |
| C-008 | G. M. Sheldrick, Crystal structure refinement with SHELXL, Acta Cryst. C 71, 3 (2015) | metadata | unverified |
| C-009 | S. Reimers et al., Direct observation of altermagnetic band splitting in CrSb thin films, Nat. Commun. 15, 2116 (2024); arXiv:2310.17280 | abstract | confirmed |
| C-010 | Z. Zhou et al., Crystal design of altermagnetism, arXiv:2403.07396 (2024) | full text (relevant passage) | confirmed (the source states a splitting of 1200 meV, quoted from other work) |
| C-011 | J. Ding et al., Large band-splitting in g-wave type altermagnet CrSb, arXiv:2405.12687 | abstract | confirmed |

## Appendix C: Limits of this review

- References not opened: [35], [36], [38], [18], [20], [25]-[27], [23] and all background references. The reading of [37], [6], [9] is at abstract level; [17] was read in full in Phase 7 for the passage on the splitting only. The published journal versions of [28], [30], [31] were not read; the arXiv versions were. The supplementary figure of [28] (replication of the Hall features) was not read.
- Benchmark sources for two ad hoc checklist items (P-26, P-28) were reached at record level only; the items stay as unverified judgement.
- The paper's data files were not available; every value was read from the figures at the stated uncertainty. The Hall slopes, RRR and MR in this review were read from rendered plots and are not fits.
- No supplementary material was supplied and none is referred to. The Laue patterns and the EDX data that the text mentions are not in the paper.
- Literature on absence of a growth comparison (A-04) was not surveyed beyond the sources opened.
- Phase 7 (verification) is recorded in 07_verification.md.
