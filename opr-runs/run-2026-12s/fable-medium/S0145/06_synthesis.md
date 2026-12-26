# Review of "Unconventional magnetoelastic behavior in Al-rich Co–Fe–Al Films with inverse-Heusler-like local order for flexible spintronics"

| | |
|---|---|
| Paper | arXiv:2609.31545v1 (submitted 25 Sep 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Fable 5.2 (claude-fable-5-2); effort: medium |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

Citation verification: all

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that 25 nm Co–Fe–Al films with about 52 at.% Al on polyimide show (i) an in-plane easy axis that follows tensile strain and turns by about 90° under compressive strain, with positive magnetostriction, and (ii) a saturation magnetization that is higher "under compressive strain" and lower "under tensile strain"; DFT+U calculations on an ordered Al2CoFe cell are said to reveal the origin of (ii) in a strain-driven reconfiguration of Co and Fe sublattice moments. Point (i) is well shown by MOKE on one film bent after growth (B-05, B-07). Point (ii) is shown only as a difference between separately prepared films that were grown on curved molds and then flattened (C-01); no film had its magnetization measured with and without strain, there is no stoichiometric control film, and no uncertainties are given. The attribution to the calculated mechanism does not stand (D-10): the model's magnetization is 2.6 times below the measured one (which equals that of stoichiometric Co2FeAl), its strains are 1–5% against at most 0.25% in the experiment, its table and figure of moments disagree, and no measurement probes local order or sublattice moments. The single most important reason is that the magnetization data are not from a strain experiment on one sample. In addition, the reported anisotropy constant and magnetostriction value (Fig. 4b, c) cannot be reconciled with the paper's own in-plane loops (B-08, B-09).

**In plain language.** Bending these magnetic films changes the direction in which they prefer to be magnetized, and the paper shows this clearly. It also says that squeezing the film makes it more strongly magnetic and stretching makes it less so, which would be unusual; but the films compared were made separately on differently shaped holders, so the differences may come from how each was made rather than from the strain. The computer model offered as the explanation describes a much weaker magnet than the one measured, at strains many times larger. The unusual result and its explanation therefore remain open.

## 2. What the paper establishes

- **Strain sets the in-plane easy axis (B-03, B-05).** With the field along the strain axis, loops are square under tension and hard-axis-like under compression; perpendicular to it the reverse (Figs. 2, S6). The remanence ratios exchange values across zero strain (Fig. 3a), and the angular coercivity at ±0.12% shows maxima about 90° apart (Fig. 3b). These measurements were made on one film bent after deposition, at several strain magnitudes and both signs, so the design carries its own control.
- **The magnetostriction is positive (B-07).** The easy axis lies along tensile stress, which fixes the sign independently of any fit. From the paper's in-plane loops this review estimates λ of order 2 × 10^-5.
- **The films are in-plane magnetized (B-01)** and coercivity along the strain axis rises under tension, from about 1.7 to 4.5 mT (B-02, in part).
- **Bending by molds gives the stated strain range (A-03)**; the implied radii, 5–42 mm, are practical.
- **The DFT reference case behaves as known (D-01, D-02).** Co2FeAl has 5 µB/f.u. and a weak strain dependence, matching the paper's reference [24] [C-003]; this validates the computational set-up for the stoichiometric compound.
- **In the Al2CoFe model, the tabulated Co moment is negative at zero strain and positive under 1–5% compression (D-08)**, as a property of the calculation.
- **The Landau algebra is correct (E-02)**, and the paper states itself that the Landau model is interpretive and unfitted.
- **Films deposited on convex, flat and concave molds differ in Ms (C-01, in part):** about +14% and −22% at nominal −0.25% and +0.25% relative to the flat-deposited film, with out-of-plane saturation fields that order the same way.

## 3. Main problems

### 3.1 Critical

#### I-1: The calculations are not shown to explain the films (D-10, D-06, D-07, D-11, A-02)

The abstract says first-principles calculations "reveal" that the response originates from a competition between exchange splitting and crystal-field effects in an inverse-Heusler-like local environment created by Al enrichment (D-10). The chain from calculation to film breaks at several checkable points.

- **Magnetization scale (D-07).** The model's zero-strain moment is 1.98 µB/f.u. (Fig. 5b) in a cell of 46.06 Å^3 per formula unit (a = 5.69 Å, p. 2), that is 4.0 × 10^5 A/m. The measured Ms is 10.2 × 10^5 A/m (Fig. 4a), 2.6 times larger and equal to 5.08 µB per formula-unit volume, the value of stoichiometric Co2FeAl. The mechanism needs a film in a low-moment state with Co antiparallel to Fe; the measured film is not in such a state.
- **Composition (A-02).** With 47 at.% Co + Fe, the measured Ms means 2.69 µB per transition-metal atom, above the Slater–Pauling maximum of 2.45 µB/atom for Fe–Co alloys [C-006]. The composition rests on one EDXS spectrum (Fig. S5) with no uncertainty, in which the Al K peak is small and sits beside a much larger peak. Either the film is less Al-rich than stated, or the Ms scale is off, or the density differs greatly from the model's; in each case the model cell does not represent the film.
- **Strain scale (D-07).** The calculation covers ±1–5%; the experiment 0.03–0.25%. The calculated change is a step between 0 and ±1%, flat beyond; the measured change grows gradually with strain. No calculated point lies in the experimental range.
- **Internal consistency of the calculation (D-06).** For Al2CoFe the Co + Fe sums from Table I (1.18 µB at 0%; 1.59, 1.89, 1.75, 1.65, 1.41 at +1 to +5%) differ from the totals in Fig. 5(b) (1.98; 1.48 to 1.40) by amounts between +0.80 and −0.50 µB, while for Co2FeAl the difference is a steady −0.3. On the table's numbers, tensile strain raises the Co + Fe moment relative to zero strain; site-projected moments need not sum to the total, but the changing remainder is not explained. The zero-strain row is discontinuous with both neighbours, no total energies show which magnetic solution is the ground state at each strain, and the stated insensitivity to U is not shown (A-05, Minor).
- **Mechanism and local order.** Neither the exchange splitting nor the crystal-field splitting is extracted; the density-of-states figure matches the description only on the compressive side (D-09, Minor). The films are stated to be amorphous, without data (A-01, Minor), and no experiment probes local order or sublattice moments (D-11).

What stands in a narrower form is covered by other claims: the sign of the calculated change at ≥1% strain agrees with the sign of the measured differences (D-07), and the model shows a Co sign change under compression (D-08). What would resolve it: element-resolved moments (XMCD) of Co and Fe on one film flat and bent, a stoichiometric control film, composition by a second method, and a calculation table with all moments and energies at experimental strains.

### 3.2 Major

#### I-2: The Ms data are not a strain measurement on one sample, and there is no control (C-01, C-03, E-04)

The SM (Table S1, section S7) states that SQUID magnetometry was done on films deposited on convex or concave molds and then flattened. Each point of Fig. 4(a) is therefore a different film, deposited on its own mold. The main text mentions deposition on pre-bent substrates as a second way of straining (p. 2) but does not say that the magnetometry used it. Film thickness, area and composition were not measured per film; there are no repeat films and no error bars. The out-of-plane loops (Fig. S8) suggest the films do differ in magnetization itself, but nothing separates strain from other differences between depositions on curved substrates of radius down to about 5 mm. The size of the effect, +14% and −22% for 0.25% strain, is some 50–90 times larger per unit strain than the calculated change in Co2FeAl in the paper's own reference [24] (under 1% for ±1% strain) [C-003], which makes an ordinary non-strain cause more worth excluding. No film of another composition was measured, so attributing the trend to "the Al-rich regime" (C-03) has no experimental basis, and "reversible tuning" of Ms by "mechanical bending" (E-04) describes an experiment that was not done. The "commonly reported" opposite trend is itself supported by only one of the three cited references, a calculation (C-02, Minor). Resolution: SQUID loops of one flat-deposited film measured flat, bent both ways and flat again, reporting the moment; the same on a stoichiometric film.

#### I-3: The plotted anisotropy constant is not the strain-induced anisotropy, and the magnetostriction value does not follow from the data (B-08, B-09)

Fig. 4(b) gives Ku ≈ 0.9 × 10^6 J/m^3 at zero strain, falling with tensile strain. The in-plane MOKE loops saturate within about 5 mT at zero strain (Ku ≈ 3 × 10^3 J/m^3) and are not saturated within the 30 mT plotted at ±0.25% (about 55 mT by extrapolation; Ku ≈ 2 × 10^4 J/m^3): the strain-induced anisotropy is some twenty to three hundred times smaller than plotted and rises with strain (B-09). The plotted values are 1.13–1.34 times µ0Ms²/2, so they appear to be the out-of-plane shape anisotropy, whose strain dependence is that of Ms; SM S7 says Ku was taken from the SQUID loops, and for that quantity the trend stated in the text holds, but it is not the magnetoelastic anisotropy that Ku ∝ λσ refers to. The fit of Fig. 4(c) has a negative slope; in the printed units it gives λ = −3.0 × 10^-4, not +4.8 × 10^-6, and its stress axis has no unit (B-08). The value in reference [47] with which it is said to agree is 14 × 10^-6 [C-001] (B-10, Minor). The sign of λ is unaffected (B-07). Resolution: in-plane hard-axis saturation field against stress, with units and uncertainty.

#### I-4: The general conclusions go beyond one composition and one kind of measurement (E-03)

The abstract's final sentence says the results demonstrate that compositional tuning can alter magnetoelastic behaviour and establish strain-controlled sublattice compensation as a route to programmable functionality. One composition was made; no sublattice moment was measured; the Ms trend is not shown to be reversible or caused by strain (I-2); and the films' anisotropy response is conventional. The composition dependence exists only as a DFT comparison of two ordered cells (I-1). Resolution: a composition series on one bending stage with element-resolved magnetometry.

## 4. Minor and cosmetic points

- A-01: "amorphous" is asserted; the cited SM figures hold no diffraction data.
- A-04: absence of cracks is shown for one tensile SEM image; nothing under compression.
- A-05: insensitivity to U is asserted without data; reference [39], cited for the U range, is a paper on catalytic materials.
- B-02, B-04: squareness along the strain axis does not increase under tension (about 1.0 at 0%); "increases from 0.22 to 0.89" spans compressive to tensile, not the tensile branch.
- B-06: reversibility of the easy-axis rotation is assumed, not shown.
- B-10: the earlier report gives λ = 14 × 10^-6 for stoichiometric Co2FeAl; the elastic constants used (234 GPa; ν = 0.33 in SM S2, 0.3 in SM S8) are not those of the cited source (243 GPa, no ν).
- C-02: references [25] (Co/Pt multilayers, anomalous Nernst effect; abstract only read) and [26] (a sensor review with no mention of Heusler alloys) do not support the stated conventional trend.
- D-03: Fig. S3 shows five of twelve phonon branches; the formation energy is not quantified and stability against competing phases is not tested.
- D-04, D-05: the zero-strain antiparallel state is not shown to be the ground state; a non-integer moment does not indicate Stoner-type magnetism.
- D-09: the +3% density of states is not sharper near E_F than at 0%.
- E-01, E-05: the smaller free-energy curvature is assumed (the paper says the model is unfitted); "promising platform" has no testable content.
- Field axis of Fig. S8: labelled mT, but the out-of-plane saturation at 13 on that axis is a hundred times below µ0Ms = 1.28 T and the in-plane loops show no coercivity; consistent only if the axis is in kOe (B-01).
- Fig. 4(c) stress values correspond to an effective modulus of 215 GPa, not 234 GPa/(1 − ν²).
- Cosmetic: the strain sentence on p. 2 is printed twice; Fig. 1 caption and text give opposite mold assignments for tensile and compressive strain; "Fig. 2 (b) and (c)" should be (b) and (d); "Table I in SM" does not exist; SM S3 has "4-Si" and "a pair of Co atoms"; SM section number S9 is used twice; reference [43] is printed as Adv. Electron. Mater. but its record is Adv. Funct. Mater.; reference [36] (PBEsol) is cited for PBE; reference [41] has no publisher and a year that differs from the registry record.

## 5. Concerns raised at intake

None: this is a standard review, and the intake question was not asked because the run was automated.

## 6. References

Five references were read (files in `04_references/`).

- [24] (Ahmad et al., 2020) supports in part: a DFT study of Co2FeAl in which the moment falls under uniform compression and rises slightly under uniform tension, by under 1% per 1% strain, and does not change under tetragonal distortion [C-003].
- [25] (Martinez Outomuro et al., 2026) could not be accessed beyond its abstract, which concerns the anomalous Nernst effect of Co/Pt multilayers [C-004].
- [26] (Oh et al., 2026) does not support its use: a review of flexible sensors with no mention of Heusler alloys or of Ms changing with strain [C-005].
- [47] (Gueye et al., 2014) supports in part: positive λ = 14 × 10^-6 for stoichiometric Co2FeAl on Kapton, measured on one film at several bending radii with a single Ms [C-001].
- [48] (Mahfouzi et al., 2020) supports in part: a DFT study giving positive magnetostriction for Co2FeAl in a figure; it also shows that U changes the result by about half [C-002].

Record checks: 43 of the 47 references with a DOI match; [43] is printed with the wrong journal name, [41] with a different year, and the bibliography-file DOI of [9] has no registry record. No notices were found on any record.

## 7. Methods

- Strain application (Topic 1): sound for MOKE (one film, bent after growth); a gap for magnetometry (separate films grown on molds).
- Magnetometry (Topic 2): no uncertainties, dimensions or temperature; the field axis of Fig. S8 appears mislabelled.
- MOKE (Topic 3): sound; two field directions, both strain signs, several magnitudes, three kinds of data.
- Ku and λ extraction (Topic 4): the plotted Ku is essentially the shape anisotropy; the λ fit is not reproducible.
- Composition and structure (Topic 5): one EDXS spectrum; no diffraction; no local probe.
- DFT+U (Topic 6): settings reasonable and the reference compound reproduced; for the Al-rich model, competing solutions, U-dependence and table–figure consistency are open.
- Model against measurement (Topic 7): magnetization and strain scales do not match.
- Availability (Topic 8): no data statement; the SM is only in the arXiv source package.

## 8. What would settle the open questions

Most decisive first; items 1–3 are the smallest set that would resolve the Critical finding.

1. Element-resolved magnetometry (XMCD at the Co and Fe L edges) on one film, flat and bent, to test whether sublattice moments reconfigure.
2. SQUID loops of one flat-deposited film measured flat, on convex and concave holders, and flat again, reporting moment; this tests whether Ms changes with strain at all and whether it is reversible.
3. The same measurement on a stoichiometric Co2FeAl film made in the same way, with composition of both films by a second method and thickness by X-ray reflectivity.
4. A DFT table with all site and interstitial moments, totals and the energies of ferro- and ferrimagnetic solutions at strains from 0.03% to 5%, for two or three values of U.
5. In-plane hard-axis saturation fields against stress, with units and uncertainties, for λ.
6. XRD or TEM for the structure; the Curie temperature and the temperature of the magnetometry.
7. Corrected axes for Figs. 4(c) and S8 and the raw loops for all seven SQUID samples.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: about 90° switching of the in-plane easy axis between tensile and compressive strain | established |
| B-07: positive magnetostriction coefficient | established |
| C-01: Ms increases under compressive and decreases under tensile strain | established in part (a difference between separately prepared films; not shown as a strain response of one film) |
| D-10: calculations reveal the origin in an inverse-Heusler-like local environment created by Al enrichment | not established |
| E-03: compositional tuning alters magnetoelastic behaviour; sublattice compensation as a route | established in part (only as a calculated difference between two ordered model cells) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Films are amorphous | 1 | Unsupported | Minor | High |
| A-02 | Composition about 52 at.% Al | 2 | Partially Supported | Major | Medium |
| A-03 | Strain by bending, 0–0.25% | 1 | Supported | none | Medium |
| A-04 | No cracks, delamination or buckling up to 0.25% | 1 | Partially Supported | Minor | High |
| A-05 | Results insensitive to U | 2 | Unsupported | Minor | High |
| A-06 | Construction of the Al-rich model cell | 1 | Supported | none | Medium |
| B-01 | In-plane anisotropy | 1 | Supported | none | High |
| B-02 | Tensile strain, field parallel | 1 | Partially Supported | Minor | High |
| B-03 | Compressive strain reverses the trend | 1 | Supported | none | High |
| B-04 | Remanence-ratio values | 1 | Partially Supported | Minor | High |
| B-05 | About 90° switching of the easy axis | 1 | Supported | none | High |
| B-06 | Reversibility of the rotation | 1 | Partially Supported | Minor | High |
| B-07 | Positive magnetostriction | 1 | Supported | none | High |
| B-08 | λ = 4.8 × 10^-6 | 2 | Unsupported | Major | High |
| B-09 | Strain dependence of Ku | 2 | Partially Supported | Major | Medium |
| B-10 | Consistency of λ with earlier reports | 1 | Partially Supported | Minor | High |
| C-01 | Ms rises under compression and falls under tension | 3 | Partially Supported | Major | Medium |
| C-02 | The cited conventional trend | 1 | Partially Supported | Minor | Medium |
| C-03 | The inversion indicates a modified magnetoelastic response in the Al-rich regime | 3 | Unsupported | Major | High |
| D-01 | Co2FeAl moments vary weakly with strain | 1 | Supported | none | High |
| D-02 | Integer moment of Co2FeAl | 1 | Supported | none | High |
| D-03 | Stability of the Al2CoFe model | 2 | Partially Supported | Minor | Medium |
| D-04 | Antiparallel Co–Fe state with reduced moment at zero strain | 2 | Partially Supported | Minor | Medium |
| D-05 | Non-integer moment indicates Stoner-type magnetism | 1 | Unsupported | Minor | Medium |
| D-06 | Model moment rises under compression and falls under tension | 2 | Partially Supported | Major | Medium |
| D-07 | Model behaviour consistent with experiment | 2 | Partially Supported | Major | High |
| D-08 | Co moment reverses sign under compression | 2 | Supported | none | Medium |
| D-09 | Strain reshapes the DOS near E_F | 2 | Partially Supported | Minor | Medium |
| D-10 | The origin of the response | 3 | Unsupported | Critical | Medium |
| D-11 | Sublattice-dependent state and reconfiguration of Co and Fe moments | 3 | Partially Supported | Major | Medium |
| E-01 | A smaller free-energy curvature amplifies the strain response | 2 | Unsupported | Minor | High |
| E-02 | Eq. (5) and the stiffness matrix | 1 | Supported | none | High |
| E-03 | Compositional tuning alters magnetoelastic behaviour; sublattice compensation as a route | 3 | Partially Supported | Major | Medium |
| E-04 | Reversible tuning of anisotropy, coercivity and Ms by bending | 2 | Partially Supported | Major | High |
| E-05 | A promising platform | 1 | Unsupported | Minor | Medium |
## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gueye et al., Appl. Phys. Lett. 105, 062409 (2014) (the paper's [47]); read as arXiv:1408.0379v1 | full_text | confirmed |
| C-002 | Mahfouzi, Carman, Kioussis, Phys. Rev. B 102, 094401 (2020) (the paper's [48]); read as arXiv:2008.03005v1 | full_text | confirmed |
| C-003 | Ahmad, Srivastava, Das, J. Phys.: Condens. Matter 32, 415606 (2020) (the paper's [24]); read as arXiv:2005.04634v2 | full_text | confirmed |
| C-004 | Martinez Outomuro et al., Adv. Electron. Mater. 12, e70423 (2026) (the paper's [25]) | abstract | confirmed |
| C-005 | Oh, Kim, Ha, npj Spintronics 4, 3 (2026) (the paper's [26]) | full_text | confirmed |
| C-006 | Monachesi et al., Phys. Rev. B 88, 054420 (2013); read as arXiv:1307.6667 | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material is not part of the PDF; it was read from the arXiv source package (TeX file and nine figure files). If a later version of the SM differs, findings that rest on it (above all the statement that SQUID samples were made by pre-strained deposition) would need rechecking.
- Three items the text or SM promises were not found: "Table I in SM", the "complete dataset" of MOKE loops, and the full set of SQUID loops.
- Reference [25] was read as an abstract only; the publisher's site was not reachable. References [24], [47], [48] and source C-006 were read as arXiv preprints, not the journal versions. Reference [26] was searched by keyword, not read sentence by sentence.
- Values were read from figure images; reading uncertainties are given in `00_extraction.md`. The estimate λ ≈ 2 × 10^-5 from MOKE loops uses loops that are not saturated at ±0.25% and is good to perhaps a factor of two.
- Two checklist items (P-25, out-of-plane saturation field; P-26, EDXS practice) rest on the reviewer model's knowledge of standard practice, with no source opened; they are marked as unverified judgement and no Critical finding or Contradicted verdict rests on them alone.
- No data files were available; no calculation was rerun.
- No person has checked this review.
