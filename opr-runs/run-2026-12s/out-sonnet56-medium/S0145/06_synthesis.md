# Review of "Unconventional magnetoelastic behavior in Al rich CoFeAl Films with inverse Heusler like local order for flexible spintronics"

| | |
|---|---|
| Paper | arXiv:2609.31545v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that bending an Al-rich Co-Fe-Al film rotates its in-plane easy axis (positive magnetostriction) and changes its saturation magnetization Ms "the wrong way", up in compression and down in tension, and explains this with density-functional calculations on an ordered Al2CoFe model. The easy-axis rotation and positive sign are shown by the loops. The Ms result, the central novelty, is not established: the main text gives no raw loops, uncertainties or method for measuring bent films (C-01). The anisotropy constant and the magnetostriction value are inconsistent with the paper's own loops and fit plot, and the calculation matches the experiment only in sign, at strains several times larger. The most important reason is that the headline effect rests on one plot of unstated uncertainty.

**In plain language.** Bending the film clearly changes which direction it prefers to magnetize. The claim that bending also strongly changes how much it can be magnetized is not yet demonstrated. The computer model offered as explanation does not quantitatively match the film.

## 2. What the paper establishes

- Strain rotates the easy axis by about 90° between tension and compression (B-01, B-04, B-05, B-06), from two field geometries, remanence and angular coercivity agreeing.
- The magnetostriction sign is positive (C-04).
- In the calculations, stoichiometric Co2FeAl responds weakly to strain (D-04), and the ordered Al2CoFe cell has an antiparallel Co-Fe solution at zero strain whose Co moment flips in compression (D-05, D-06).
- The two-variable Landau description is appropriate for a single-sublattice sign change (E-01).
- The general idea that strain changes orbital overlap and exchange (C-07).

## 3. Main problems

### 3.1 Critical

#### I-1: The inverted Ms response is not demonstrated (C-01, C-02, D-08, D-11)

Fig. 4a gives Ms of 10.22 (0%), 7.99 (+0.25%) and 11.65 (-0.25%) ×10^5 A/m: -22% and +14% for a quarter per cent of strain, with no error bars, no M-H loops in the main text (the supplement, not available, is cited for SQUID loops only in connection with anisotropy), and no account of how a bent film was measured in the magnetometer, how volume was fixed or how the substrate signal was removed. Some films may have been separately deposited on pre-bent substrates (p.2). The 0% value exceeds that measured for stoichiometric Co2FeAl on Kapton, 820 kA/m [C-001], although the film holds 52 at.% Al. These do not show the data are wrong; they show ordinary explanations have not been excluded.

The claim that the trend is opposite to what Heusler alloys commonly do (C-02) rests on three references of which one is a calculation for stoichiometric Co2FeAl [C-002], one concerns Co/Pt multilayers [C-003] and one is a review that never mentions Heusler alloys [C-004]. The calculated explanation (D-08, D-11) shares only the sign: model Ms is 4.0×10^5 A/m at zero strain and at most 6.3×10^5, the strain is 1-5% against 0-0.25%, and the model is flat beyond 1% where experiment is smooth. No exchange or crystal-field splitting is quantified. These claims are Major; C-01 is Critical.

### 3.2 Major

#### I-2: Reversibility and composition control are not shown (B-02, F-01)

No strain-released measurement or cycling is shown. Only one composition was measured, so the statement that composition changes the magnetoelastic behaviour has no experimental comparison, and the anisotropy response resembles that of stoichiometric films [C-001].

#### I-3: Ku and λ do not follow from the data (C-03, C-05)

Fig. 4b says Ku falls with tension, but Fig. 2c shows the perpendicular (hard-axis) loop going from saturating at about 5-7 mT to about half saturation at 30 mT, which means a much larger in-plane Ku. A value of 0.85 MJ/m^3 would need µ0Hk ≈ 1.66 T. Fig. 4c has a negative slope, implying λ < 0 under the stated Ku ∝ λσ, while λ = +4.8×10^-6 is quoted; the stress axis has no unit. With E = 243 GPa the plotted slope gives about -2.6×10^-4; reading the axis as units of 10 MPa, which its proportionality to strain suggests, gives -3.0×10^-4. Hypothesis: Ku is an out-of-plane, shape-dominated quantity (it is 1.1-1.3 × µ0Ms^2/2); an out-of-plane loop with its analysis would test this. The positive sign of λ stands from the loops.

#### I-4: The structural model is not tied to the films (D-01)

The films are stated to be amorphous and no local-order probe is reported, so "inverse-Heusler-like local order" is an assumption. The paper says the models are not the exact structure (p.4), but its abstract still states the origin without that limit.

#### I-5: Table I does not show the tensile suppression (D-07)

Co+Fe moments in Table I are 1.18 µB at 0% and 1.41-1.89 µB at 1-5% tension, while Fig. 5b falls from 1.98 to 1.40. Agreement would need an Al moment of about +0.80 µB at zero strain and -0.49 to -0.01 elsewhere. A different self-consistent DFT+U solution at 0% is one possibility [C-010].

#### I-6: The PDOS mechanism cannot be checked (D-10)

It rests on Fig. S9, which was not available.

## 4. Minor and cosmetic points

- A-02, A-03, A-04, B-07, D-02, D-03, D-09: evidence is only in the supplement.
- A-01: the EDXS composition data and uncertainty are not in the material supplied.
- B-03: parallel squareness falls (1.00 to 0.89) under tension; only coercivity rises.
- C-06: the cited experimental λ is 14×10^-6, three times the quoted value [C-001].
- E-02: by Eq. 7 a larger aCo raises the net moment; the sentence after it says the opposite.
- E-03: proximity to an instability is asserted with no fitted coefficient.
- Ref. [36] is PBEsol, cited for PBE [C-011]. PDF links of refs [9] and [45] do not resolve to those papers (printed [45] record is correct). Ref. [27] is an empty "Supplemental material" entry. "Table I in SM" (p.4) refers to a main-text table. Fig. 1 moulds are described in the opposite order to the panels (p.2). "increase in the increase" (p.4).

## 6. References

[24] supports in part; [25] does not support (Co/Pt, not Heusler); [26] does not support (no mention of Heusler alloys); [47] and [48] support in part; [42], [44] support in part (other materials); [36] is a different functional.

## 7. Methods

Sound: both strain signs and both field geometries measured; DFT cutoff, mesh, convergence and U values stated. Gaps: strain radii and method per data point; Ms procedure and uncertainty; Ku formula and stress units; DFT disorder, initialisation and strain range; no supplement or data statement.

## 8. What would settle the open questions

Smallest set resolving the Critical finding:
1. SQUID M-H loops to saturation on one film at 0, ±0.25% and released, repeated on several films, with volume, substrate subtraction and uncertainty.

Then:
2. Ku and λ recomputed from in-plane loops with formula, modulus and units.
3. A stoichiometric control and Al series.
4. EXAFS or Mössbauer for local order, and element-resolved moments under strain.
5. DFT with disordered cells at 0.1-0.5% strain, several initial moments, all site moments reported.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: strain rotates easy axis | established |
| B-02: reversible tuning | established in part |
| C-01: inverted Ms strain dependence | not established |
| C-02: opposite to common Heusler behaviour | established in part |
| C-04: positive magnetostriction | established |
| D-06: model compression raises moment | established |
| D-07: model tension suppresses moment | established in part |
| D-08: model consistent with experiment | established in part |
| D-11: origin of experimental response | established in part |
| F-01: composition alters behaviour | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Al content | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Amorphous films | 1 | Cannot Evaluate | Minor | Low |
| A-03 | No cracking or buckling | 1 | Cannot Evaluate | Minor | Low |
| A-04 | In-plane anisotropy | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Easy-axis rotation | 2 | Supported | none | High |
| B-02 | Reversible tuning | 2 | Partially Supported | Major | High |
| B-03 | Tensile coercivity and squareness | 1 | Partially Supported | Minor | High |
| B-04 | Compressive reversal | 1 | Supported | none | High |
| B-05 | Remanence values | 1 | Supported | none | High |
| B-06 | 90° switching | 1 | Supported | none | Medium |
| B-07 | Domain images | 1 | Cannot Evaluate | Minor | Low |
| C-01 | Ms inverted strain dependence | 3 | Unsupported | Critical | Medium |
| C-02 | Opposite to common Heusler behaviour | 3 | Partially Supported | Major | Medium |
| C-03 | Ku vs strain | 2 | Contradicted | Major | High |
| C-04 | Positive magnetostriction sign | 1 | Supported | none | High |
| C-05 | λ value | 2 | Contradicted | Major | High |
| C-06 | Consistency with reports | 1 | Partially Supported | Minor | Medium |
| C-07 | Strain and hybridization | 1 | Supported | none | Medium |
| D-01 | Model representativeness | 2 | Unsupported | Major | High |
| D-02 | Stability | 2 | Cannot Evaluate | Minor | Low |
| D-03 | U insensitivity | 1 | Cannot Evaluate | Minor | Low |
| D-04 | Co2FeAl response | 1 | Supported | none | High |
| D-05 | Antiparallel moments at 0% | 2 | Supported | none | Medium |
| D-06 | Compression raises the model moment | 2 | Supported | none | Medium |
| D-07 | Tension suppresses the model moment | 2 | Partially Supported | Major | Medium |
| D-08 | Model agrees with experiment | 3 | Partially Supported | Major | High |
| D-09 | Coordination and distance | 1 | Cannot Evaluate | Minor | Low |
| D-10 | PDOS mechanism | 3 | Cannot Evaluate | Major | Low |
| D-11 | Origin of the experimental response | 3 | Partially Supported | Major | Medium |
| E-01 | Two order parameters | 1 | Supported | none | Medium |
| E-02 | Sign in Eq. 7 | 1 | Contradicted | Minor | High |
| E-03 | Soft instability | 2 | Unsupported | Minor | Medium |
| F-01 | Composition alters magnetoelastic behaviour | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gueye et al., doi:10.1063/1.4893157 | full_text | confirmed |
| C-002 | Ahmad et al., doi:10.1088/1361-648X/ab9f4f | full_text | confirmed |
| C-003 | Martinez Outomuro et al., doi:10.1002/aelm.70423 | abstract | confirmed |
| C-004 | Oh et al., doi:10.1038/s44306-025-00122-y | abstract | confirmed |
| C-005 | Mahfouzi et al., doi:10.1103/PhysRevB.102.094401 | full_text | confirmed |
| C-006 | Jena et al., doi:10.1038/s41598-022-06346-w | abstract | confirmed |
| C-007 | Luo et al., doi:10.1080/00150193.2018.1497417 | abstract | confirmed |
| C-008 | Nawa et al., doi:10.1039/c9ra05212g | abstract | confirmed |
| C-009 | Capdevila-Cortada et al., doi:10.1021/acscatal.6b01907 | abstract | confirmed |
| C-010 | Meredig et al., doi:10.1103/PhysRevB.82.195128 | abstract | confirmed |
| C-011 | Perdew et al., doi:10.1103/PhysRevLett.100.136406 | abstract | confirmed |
| C-012 | Şaşıoğlu et al., doi:10.1103/PhysRevB.88.134402 | abstract | confirmed |
| C-013 | Zhao et al., doi:10.1021/acsnano.8b03097 | abstract | confirmed |
| C-014 | Hirohata et al., doi:10.1016/j.jmmm.2020.166711 | abstract | confirmed |
| C-015 | Cullity and Graham, doi:10.1002/9780470386323 | metadata | unverified |

## Appendix C: Limits of this review

The supplemental material was not available (not on arXiv v1; no published version known), so structure, composition, out-of-plane loops, domains, phonons, PDOS and Table S2 could not be checked. No data are deposited. Sources read only at abstract level: C-003, C-004 and C-006 to C-014 (the text of C-004 was also searched). C-015 (ref. [41], the book) was checked as a record only: its DOI record gives 2008 against the printed 2011; no finding rests on it. References [1]-[23], [28]-[35], [37]-[41], [43], [45], [46] mostly had record checks only. Stress and Hk estimates rest on the assumed modulus and on extrapolating unsaturated loops.
