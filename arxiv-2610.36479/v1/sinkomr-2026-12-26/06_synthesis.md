# Review of "A pathway to improve Nb3Sn for SRF accelerator cavities via Zr inclusion"

| | |
|---|---|
| Paper | arXiv:2610.36479v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper co-sputters Zr into Nb3Sn films and reports fewer voids, better superconducting properties at an optimal Zr content, a thinner Nb surface oxide, and promise for SRF cavities. The void reduction and the presence of Zr-O precipitates are well supported by microscopy. The improvement in superconducting properties is not established. The main reason is Hc2: Table I gives 268 to 309 kOe, the fitted curves in Fig. 5(e) end at 350 to 379 kOe, and the points labelled "0% Zr" reproduce, at five of their six temperatures, the R(H) curves that the paper assigns to the 0.6 at.% film. The Tc gain rests on one film with a coarsely sampled transition. No RF property was measured.

**In plain language.** The authors added zirconium to a superconducting coating meant for particle accelerators. The images show that the coating has far fewer holes. The claim that it is also a better superconductor cannot be confirmed, because the graphs and the table disagree. Whether it works better in an accelerator cavity was not tested.

## 2. What the paper establishes

- Bright or dark inclusions in the Zr-containing films are Zr- and O-rich, plausibly ZrO2 (A-02), with oxygen supply routes offered as possibilities (A-03).
- The Nb buffer is textured with six-fold symmetry (A-12).
- Surface voids fall from about 18% of the imaged area at 0 at.% to 2.7% at 2.6 at.% and are not resolved above 20 at.% (B-01 to B-03).
- Resistivity rises and RRR falls in the 12.7 and 23.6 at.% films (C-01); Tc(ρ) changes little up to 4.5 at.% and then falls (C-04).
- XPS shows more Nb metal relative to Nb2O5 with Zr, with little further change from 2.4 to 23.6 at.% (D-01, D-02); Sn oxide to metal ratio changes little (D-04).
- The ~24 MV/m literature benchmark is correctly reported (E-03).

The FIB-patterned transport channels, the stated void threshold and the XPS fit residuals are useful documentation.

## 3. Main problems

### 3.1 Critical

#### I-1: The Hc2 enhancement is not established (C-12, C-10, C-11, C-14, C-16)

- **Table against figure.** Fig. 5(e) curves reach 367 (0 at.%), 379 (2.6 at.%) and 350 kOe ("24%"), read to ±4 kOe. Table I gives 268.4, 302.5 and 288.4 kOe (23.6 at.%). The gain of 2.6 at.% over undoped is 13% in the table and 3% in the figure, and the high-Zr film changes sign relative to undoped.
- **Undoped baseline.** The "0% Zr" points match the fields at 80% of normal resistivity in Fig. 5(c) within about 2 kOe at all five temperatures from 13 to 15 K (the sixth point, 15.5 K, has no curve in that panel). Text and caption assign Fig. 5(c) to the 0.6 at.% film. Their curve reaches zero near 15.8 K, while the undoped Tc is 17.5 K.
- **Panel identity.** The caption gives Fig. 5(d) as 23.6 at.% and the text as 2.6 at.%. The data fit 2.6 at.%. Fig. 5(c) also disagrees with the zero-field transition of the 0.6 at.% film.
- **Method.** The printed formula is the Maki-de Gennes-type empirical relation [C-002], not WHH; no resistive criterion, fit range or Tc input is given.
- **Size.** The figure's 0 and 2.6 at.% end values (36.7 and 37.9 T) lie above the highest binary Nb3Sn value in the review the paper cites, 35.7 T [C-001].

![Fig. 5(c) beside Fig. 5(e)](figures/fig5c_5e.png)

*Compare the field at which the curves on the left reach about 26 µΩ·cm with the diamonds on the right, and the curve end values at 0 K with Table I. From Fig. 5 of Tripathi et al., arXiv:2610.36479v1, CC BY 4.0; panels (c) and (e) cropped, enlarged and placed side by side.*

What would resolve it: raw R(H) identified by film, one criterion, the fit inputs, uncertainties, and a figure and table that agree.

### 3.2 Major

#### I-2: Tc and "optimal content" rest on one film (C-02, C-03, C-13)

The 2.6 at.% transition in Fig. 5(b) has points at 16.84, 17.55 and 18.38 K only. Its zero-resistance temperature is therefore not resolved, and the interpolated half-value (17.35 K, against 17.23 K undoped) differs by less than the point spacing. Table I gives Tc(m) 17.7 against 17.0 K, with the data in an unsupplied Fig. S4. The optimum is never defined, and the RRR of 3.4 does not follow from Fig. 5(a) together with ρ300K = 73.2 µΩ·cm. A higher onset and magnetic Tc for this one film is the narrower statement that stands.

#### I-3: Film composition is not reported (A-01)

No method for the Zr percentages and no Sn content are given. Tc of A15 Nb3Sn depends strongly on Sn content [C-001], so effects of Zr cannot be separated from Sn variation.

#### I-4: Surface states and A15 stabilization (C-06, C-07)

The two Tc steps at 16.3 and 17.2 K correspond, on the linear Tc–Sn relation in ref. [38], to Sn contents about 0.5 at.% apart (24.0 and 24.5 at.%; reviewer's calculation) [C-001]. This ordinary explanation is not considered. The inference that a little Zr stabilizes stoichiometric A15 has no composition measurement behind it.

#### I-5: Morphology and void claim (B-06)

The fall in surface void area is clear. Overall "improved morphology" is not measured: no roughness is given, particles cover the surface from 2.6 to 19.2 at.%, and high-Zr films contain about a quarter projected area of oxide precipitates.

#### I-6: Oxide thickness and oxygen diffusion (D-07, D-08, D-09)

XPS supports less Nb2O5 relative to metal. No thickness is measured. The SIMS reference panel is labelled 0.6 at.% while text and caption say 0 at.%. No diffusivity is measured, and the XPS shows no further change beyond 2.4 at.%, so the conclusion that increasing Zr reduces oxygen diffusion goes beyond the data.

#### I-7: SRF promise (E-01)

No surface resistance, quality factor, quench field or roughness is measured. The films are a candidate for RF tests; the data do not show that they advance cavity limits.

## 4. Minor and cosmetic points

- Precipitate trends and the 0.6 at.% carbide statement rest on material not shown (A-04, A-05, A-11, B-05, D-05).
- Oxygen incorporated during deposition is plausible, not shown (A-06).
- ZrO2 polymorph (A-08, A-09): two weak peaks are assigned to orthorhombic Pnma ZrO2 citing work that reports Pbc21 [C-003]. The Pbc21 cell accounts for the 30.1° peak but has no low-index line at 31.74° (reviewer's calculation). Related work reports near-cubic ZrO2 in Nb3Sn [C-005]. No matrix strain is measured. The conclusions name only ZrO2.
- The pole figures use the Nb(200) reflection of the buffer, so they do not show whether the Nb3Sn:Zr layer stays epitaxial (A-13).
- The SIMS panel used as the undoped reference is labelled 0.6 at.% and shows a strong ZrO⁻ signal; text and caption say 0 at.% (D-06).
- The extrapolation formula is named WHH but is the Maki-de Gennes-type relation; the cited source calls the latter a good approximation to Werthamer theory, so the name alone changes little (C-10) [C-002].
- Lattice parameter 5.273 Å against about 5.296 Å from Fig. 2(c) (A-07).
- The secondary-phase peak is given at Q = 2.24 Å⁻¹ but plotted at 2.54; NbC(004) cannot lie there (A-10).
- Some surface particles remain in Fig. 4(f) (B-04).
- Transition widths already grow below 4.5 at.% (C-05); oxide particles appear well below any "optimal" level (C-08); the two-Hc2 statement depends on the panel identity (C-09).
- The martensitic argument compares ρ(300 K) with a threshold that applies to low-temperature resistivity; several films lie at or below 27 µΩ·cm there (C-15) [C-004].
- Table II sub-oxide ratios do not follow from the quoted percentages (D-03).
- The RF-loss suggestion omits the added inclusions (E-02).
- Refs. [5]/[7] and [35]/[38] are duplicates; ref. [44] pages are garbled; Fig. 1 and text thicknesses differ; "maternistic", "de − gaussing", repeated sentences in Secs. II, III.B and III.C.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[23] supports its use. [22] and [42] support in part. [32] does not support the stated space group, and [38] does not support the surface-state attribution. [34] and [44] could not be read well enough to judge; [40] was read as an abstract, which does not address surface states.

## 7. Methods

Composition reporting is the main gap. Microscopy is sound for precipitate identification and the large void reduction. Diffraction supports the A15 phase and buffer texture only. The Hc2 analysis needs a criterion, a correctly named relation and agreement between table and figure. Surface analysis shows a trend without a thickness. No replicates, data statement or supplement.

## 8. What would settle the open questions

1. Raw R(H) for undoped and 2.6 at.% films, one criterion, refit with code and uncertainties (resolves the Critical finding).
2. Composition of every film, with Sn content.
3. Replicate films at 0 and 2.6 at.% with finely stepped ρ(T).
4. Supplementary Figs. S1, S2, S4.
5. Electron diffraction of precipitates; Nb3Sn pole figures.
6. Calibrated oxide thickness on matched films.
7. RF coupon measurements.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: morphology improved, voids decreased | established in part |
| C-03: moderate Tc improvement | established in part |
| C-12: significant Hc2 enhancement | not established |
| C-13: properties improved at optimal Zr | established in part |
| D-07: thinner surface Nb oxide | established in part |
| D-08: Zr reduces oxygen diffusion | established in part |
| E-01: promising SRF material | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | series varies only Zr | 1 | Partially Supported | Major | Medium |
| A-02 | precipitates are Zr-O | 1 | Supported |  | High |
| A-03 | two possible oxygen sources | 1 | Supported |  | Medium |
| A-04 | precipitates grow with Zr | 1 | Cannot Evaluate | Minor | High |
| A-05 | growth, not nucleation | 1 | Cannot Evaluate | Minor | High |
| A-06 | oxygen present in the film | 1 | Partially Supported | Minor | Medium |
| A-07 | A15 lattice parameter | 1 | Partially Supported | Minor | Medium |
| A-08 | orthorhombic Pnma ZrO2 | 2 | Unsupported | Minor | Medium |
| A-09 | matrix strain favours it | 2 | Unsupported | Minor | Medium |
| A-10 | secondary phases diminish | 1 | Partially Supported | Minor | Medium |
| A-11 | NbC in the 0.6 at.% film | 1 | Cannot Evaluate | Minor | High |
| A-12 | buffer texture | 1 | Supported |  | High |
| A-13 | epitaxy range | 2 | Unsupported | Minor | Medium |
| B-01 | voids at 0 at.% | 1 | Supported |  | Medium |
| B-02 | voids at 2.6 at.% | 1 | Supported |  | Medium |
| B-03 | voids negligible above 20 at.% | 1 | Supported |  | Medium |
| B-04 | particles leave the surface | 1 | Partially Supported | Minor | Low |
| B-05 | large voids only up to 2.6 at.% | 1 | Cannot Evaluate | Minor | High |
| B-06 | morphology and voids improve | 2 | Partially Supported | Major | Medium |
| C-01 | resistivity rises at high Zr | 1 | Supported |  | High |
| C-02 | Tc higher at 2.6 at.% | 2 | Partially Supported | Major | Medium |
| C-03 | optimal Zr improves Tc | 2 | Partially Supported | Major | Medium |
| C-04 | Tc flat then falls | 1 | Supported |  | Medium |
| C-05 | transition width | 1 | Partially Supported | Minor | Medium |
| C-06 | two steps are surface states | 2 | Unsupported | Major | Medium |
| C-07 | Zr stabilizes stoichiometric A15 | 2 | Unsupported | Major | Medium |
| C-08 | oxide above optimum lowers Tc | 2 | Partially Supported | Minor | Medium |
| C-09 | two Hc2 values at 0.6 at.% | 1 | Partially Supported | Minor | Low |
| C-10 | formula called WHH | 1 | Contradicted | Minor | High |
| C-11 | undoped Hc2 value | 2 | Contradicted | Major | High |
| C-12 | Zr significantly enhances Hc2 | 2 | Unsupported | Critical | High |
| C-13 | superconducting properties improve | 2 | Partially Supported | Major | Medium |
| C-14 | overall Hc2 enhancement | 2 | Unsupported | Major | Medium |
| C-15 | why no martensitic transition | 1 | Contradicted | Minor | Medium |
| C-16 | identity of R(H) panels | 1 | Partially Supported | Major | High |
| D-01 | XPS Nb metal and Nb2O5 | 1 | Supported |  | Medium |
| D-02 | no further change | 1 | Supported |  | Medium |
| D-03 | Table II ratios | 1 | Partially Supported | Minor | Low |
| D-04 | Sn oxides unchanged | 1 | Supported |  | Low |
| D-05 | Zr metal clusters | 1 | Cannot Evaluate | Minor | High |
| D-06 | SIMS sputter time halves | 1 | Partially Supported | Minor | Medium |
| D-07 | thinner Nb oxide | 2 | Partially Supported | Major | Medium |
| D-08 | Zr reduces O diffusion | 2 | Partially Supported | Major | Medium |
| D-09 | diffusivity confirmed | 2 | Unsupported | Major | High |
| E-01 | promising SRF material | 2 | Partially Supported | Major | Medium |
| E-02 | may reduce RF loss | 2 | Partially Supported | Minor | Medium |
| E-03 | gradient benchmarks | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Godeke 2006 | full_text | confirmed |
| C-002 | Li and Gao 2017 | full_text | confirmed |
| C-003 | Kisi et al. 1989 | abstract | confirmed |
| C-004 | Mentink et al. 2017 | abstract | confirmed |
| C-005 | Lee et al. 2024 | full_text | confirmed |
| C-006 | Xu et al. 2021 | full_text | confirmed |
| C-007 | Posen et al. 2022 | full_text | confirmed |
| C-008 | Posen et al. 2021 | full_text | confirmed |
| C-009 | Lechner et al. 2024 | abstract | confirmed |
| C-010 | Eusterholz et al. 2023 | abstract | confirmed |
| C-011 | Ren et al. 2017 | abstract | confirmed |
| C-012 | Werthamer, Helfand, Hohenberg 1966 | abstract | confirmed |
| C-013 | Perkins and Padgett 1977 | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Figs. S1, S2 and S4 were not available.
- No raw data. Plot values were read from the embedded figure images (192 ppi), with the stated uncertainties.
- Sources read as preprints or repository manuscripts: C-001, C-002, C-005, C-006, C-007, C-008. Abstract only: C-003, C-004, C-009 to C-012. Ref. [44] was not read.
- Refs. [31], [39], [43] and most background references were not opened.
