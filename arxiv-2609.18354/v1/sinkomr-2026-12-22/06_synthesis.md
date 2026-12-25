# Review of "Complex magnetic properties of EuAgAs single crystals"

| | |
|---|---|
| Paper | arXiv:2609.18354v1 |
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

The paper reports XRD, heat capacity, ¹⁵¹Eu Mössbauer and ac/dc magnetization on flux-grown EuAgAs. The antiferromagnetic transition near 12 K, divalent Eu, an easy basal plane, several low-field anomalies for in-plane field and a phase diagram built from them are well shown. The structural conclusions are weaker. The 53° moment angle rests on a powder fit near the magic angle and disagrees with the paper's own along-c susceptibility and with both cited neutron studies, so it does not support non-collinearity. The stated resemblance to skyrmion-host compounds holds only in a generic form. No finding is Critical.

**In plain language.** The measurements show that this crystal becomes antiferromagnetic when cooled and changes its magnetic behaviour in small fields applied within its layers. They do not show how the atomic magnets are arranged. Its likeness to materials that form magnetic whirls called skyrmions goes no further than having several changes at low fields.

## 2. What the paper establishes

- Structure and lattice: A-01 to A-04.
- Antiferromagnetic order near 11.7–12 K with entropy close to R ln 8: B-01, B-05, D-01, F-02.
- Field dependence of the heat-capacity peak: B-06.
- Qualitatively anisotropic response, with metamagnetic features only for H⊥c: E-01, E-02, F-01. Using ac and dc data and three field-history branches is good practice and is what makes E-01 convincing.
- Moments not parallel to c (C-04), without fixing the angle.
- A phase diagram of anomaly-bounded regions in applied field (F-03); AF1–AF4 are not shown to be distinct thermodynamic phases.
- No net ferromagnetic moment along c (D-04); small losses (E-06); competing interactions as a hedged possibility (F-06).

Verdicts over 35 claims: 18 Supported, 10 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Mössbauer tilt angle and what it is taken to show (C-03, C-06)

β = 53° is within 2° of the magic angle, where the quadrupole shift nearly vanishes. In a simulation made for this review, the 4 K spectrum alone allows VZZ from 0 to −50×10²⁰ V/m² (misfit about 0.4 % of the line depth). The paramagnetic spectra can pin VZZ, and then β = 52–54°, but only for an assumed range of line widths. Along c the susceptibility stays at about 95 % of χ(TN) down to 2 K, against sin²53° = 0.64 expected in mean field for collinear antiferromagnetic moments at 53° [C-003]. Both neutron studies put the moments in the ab plane [C-001, C-002]. Even a correct angle would not show noncollinearity. Resolution: single-crystal Mössbauer or diffraction, and χ² contours in (β, VZZ).

#### I-2: Noncollinear structure (F-04)

The data are compatible with a noncollinear in-plane structure, and independent polarised-neutron work reports a helix [C-002], but another study reports collinear order [C-001] and nothing measured here decides between them.

#### I-3: Resemblance to skyrmion hosts (F-05)

No host compound, sequence or field scale is compared with Fig. 14. The EuAgAs transitions occur for field in the basal plane and none along c, whereas in the centrosymmetric hosts Gd2PdSi3 [C-004] and GdRu2Si2 [C-005] skyrmion phases are reported for field along c. Of the references cited for the comparison, two opened ones concern noncentrosymmetric magnets [C-006, C-007]; the third could not be opened [C-009]. What stands is narrower: like those hosts, EuAgAs has several field-induced transitions at low temperature and field. Resolution: say only this, or name the compounds and compare in matching geometry.

## 4. Minor and cosmetic points

- B-02: 22.70 J/mol K is the total Cp peak; the Cmag peak in Figs. 3 and 4 is about 21.4.
- B-03: the temperature where Cmag vanishes is set by the 27 K lower fit bound.
- C-01: give an upper limit on Eu3+. C-02: lattice contraction cannot give a factor 2.5 in VZZ. C-05: modulation is speculation, as the paper says.
- D-02: FC data only at 0.1 T. D-03: splitting does not show a ferromagnetic component; domain history suffices. D-05: no maximum at 1 T along c. D-06, D-07: Curie–Weiss interpretation.
- E-03: show the 555 and 1111 Hz data. E-04: quote internal fields. E-05: domain explanation not supported.
- Eq. 10 has µ0 in the denominator; Fig. 12(b) χ0 unit is inverted; Fig. 13(e) says 4 K; Fig. 11 caption mislabels panels (a–f); "EuAsAg", "colinear", "bisumth", "standarised".

## 6. References

[2], [4], [5] support their use. [29] supports only in part, as a chiral non-rare-earth system. [30] does not support use as a centrosymmetric skyrmion host. [31] could not be accessed. [4] and [5] lack identifiers in the list. Other references were not read.

## 7. Methods

Sound: Rietveld and V(T) analysis; heat-capacity entropy check; combined ac and dc magnetometry with field-history branches; full-Hamiltonian Mössbauer fitting. Gaps: Mössbauer parameter correlations; no demagnetization correction; no fit-range study for the phonon background; no uncertainties on Curie–Weiss values; no sample masses or crystal count; data only on request.

## 8. What would settle the open questions

1. Single-crystal polarised neutron diffraction (I-1, I-2), or single-crystal Mössbauer with γ along c (I-1).
2. χ²(β, VZZ) contours for the 4 K fit, with line width free (I-1).
3. A named, same-geometry comparison with skyrmion hosts, or Hall and resonant X-ray data for H⊥c (I-3; rewording also resolves it).
4. Demagnetization-corrected fields and susceptibilities with sample dimensions.
5. FC curves and remanence at low field; ac data at three frequencies; heat capacity for H⊥c.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: moments tilted from c | established |
| E-01: metamagnetic transitions for H⊥c | established |
| F-01: pronounced anisotropy | established |
| F-02: AFM order below TN | established |
| F-03: phase diagram with distinct regions | established |
| F-04: noncollinear low-field structure | established in part |
| F-05: resemblance to skyrmion hosts | established in part |
| F-06: competing interactions | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDX composition | 1 | Supported | none | Medium |
| A-02 | space group and lattice parameters | 1 | Supported | none | Medium |
| A-03 | no structural transition | 1 | Supported | none | Medium |
| A-04 | Debye fit of V(T) | 1 | Supported | none | High |
| B-01 | zero-field peak as AFM order | 1 | Supported | none | High |
| B-02 | height of the magnetic peak | 1 | Contradicted | Minor | High |
| B-03 | magnetic heat capacity above TN | 1 | Partially Supported | Minor | High |
| B-04 | Debye temperatures agree | 1 | Supported | none | Medium |
| B-05 | entropy and Eu2+ | 1 | Supported | none | Medium |
| B-06 | field evolution of the heat-capacity peak | 1 | Supported | none | High |
| C-01 | only divalent Eu | 1 | Partially Supported | Minor | High |
| C-02 | VZZ grows on cooling through contraction | 2 | Unsupported | Minor | High |
| C-03 | moment angle of 53 degrees | 2 | Unsupported | Major | Medium |
| C-04 | moments tilted from c | 2 | Supported | none | Medium |
| C-05 | modulation below TN | 2 | Unsupported | Minor | High |
| C-06 | tilt supports non-collinearity | 2 | Unsupported | Major | High |
| D-01 | susceptibility cusp at TN | 1 | Supported | none | High |
| D-02 | ZFC–FC splitting up to 2 T | 1 | Partially Supported | Minor | High |
| D-03 | splitting indicates a ferromagnetic component | 2 | Unsupported | Minor | Medium |
| D-04 | no ferromagnetic component along c | 1 | Supported | none | Medium |
| D-05 | broad maximum above TN from 1 T | 1 | Partially Supported | Minor | High |
| D-06 | effective moments | 1 | Partially Supported | Minor | Medium |
| D-07 | ferromagnetic nearest-neighbour interactions | 2 | Partially Supported | Minor | High |
| E-01 | metamagnetic transitions for H⊥c | 2 | Supported | none | High |
| E-02 | no anomalies along c | 1 | Supported | none | High |
| E-03 | slow reorientation | 2 | Partially Supported | Minor | Medium |
| E-04 | crossover fields | 1 | Partially Supported | Minor | Medium |
| E-05 | incomplete alignment from domains | 2 | Unsupported | Minor | High |
| E-06 | weak dissipation | 1 | Supported | none | Medium |
| F-01 | pronounced anisotropy | 1 | Supported | none | High |
| F-02 | AFM order below TN | 1 | Supported | none | High |
| F-03 | phase diagram with distinct regions | 2 | Supported | none | Medium |
| F-04 | noncollinear low-field structure | 2 | Partially Supported | Major | Medium |
| F-05 | resemblance to skyrmion hosts | 3 | Partially Supported | Major | Medium |
| F-06 | competing interactions | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | El Gazzah et al., arXiv:2605.16242 | full_text | confirmed |
| C-002 | Soh et al., arXiv:2605.19347 | full_text | confirmed |
| C-003 | Johnston, arXiv:1407.6353 | full_text | confirmed |
| C-004 | Kurumaji et al., arXiv:1805.10719 | full_text | confirmed |
| C-005 | Khanh et al., arXiv:2003.00626 | full_text | confirmed |
| C-006 | Bannenberg et al., arXiv:1811.11650 | full_text | confirmed |
| C-007 | Bauer et al., arXiv:2203.12453 | full_text | confirmed |
| C-008 | Laha et al., arXiv:2106.04710 | full_text | confirmed |
| C-009 | Huai and Tran, Chem. Mater. 38, 2115 | metadata | unverified |

## Appendix C: Limits of this review

- [31] was not opened. Other references of the paper were not read; some records could not be looked up (rate limit).
- The sources were read as arXiv preprints, searched for the relevant passages rather than read cover to cover.
- The Mössbauer simulation uses literature nuclear parameters from recall (ground and excited moments, quadrupole ratio 1.34), thin-absorber Lorentzians and no raw data; it tests parameter sensitivity, not the authors' fit. Phase 7 reran it with quadrupole ratios 1.31–1.42 with the same conclusions (misfit up to 0.46 %).
- Demagnetization estimates assume the plate normal is c and N between 0.9 and 0.97.
- No raw data were available.
