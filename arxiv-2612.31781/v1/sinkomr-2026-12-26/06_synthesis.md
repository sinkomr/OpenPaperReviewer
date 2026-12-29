# Review of "FeRh films on Ni-nanowire-filled porous alumina: substrate strain, out-of-plane remanence and a memory of the magnetic preparation carried through the metamagnetic transition"

| | |
|---|---|
| Paper | arXiv:2612.31781, v1 |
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

The paper compares FeRh films grown on Ni-nanowire-filled porous alumina, empty porous alumina and Si. Its magnetometry is the strong part: the composite's remanence stays near the film normal after out-of-plane saturation, and one composite shows a small in-plane moment that reverses with the preparation, with and without a measuring field, and is much weaker or undetectable in the controls. The headline structural claim, that the template doubles the lattice distortion, is not established: the two values differ by 1.1 standard uncertainties, and the plotted diffraction peak does not reproduce one of them. The memory term, the entropy values and the assignment of effects to the nanowires need narrowing.

**In plain language.** A magnetic film was grown on a sponge-like surface containing tiny nickel wires. It does seem to "remember" a little of how it was magnetized, but why is not yet known. The claim that the surface squeezes the film twice as much as silicon does is not shown by the measurements presented.

## 2. What the paper establishes

- Rh-rich B2 films (A-01) with a residual ferromagnetic fraction of 27% (S500) and 4% (S600tt) (B-01).
- The composite's remanence stays within 4° of the normal after out-of-plane saturation (B-05), and its net in-plane remanence is then a few percent of the in-plane-saturated value (B-07). In-plane remanence stays in plane (B-03).
- S600tt transforms over at most about half the temperature range of S500 (C-01).
- In S500, an odd remanent term appears that is the same at 0 and 25 Oe (D-01) and is far weaker in the controls with determinate values (D-05). Such a term can shift fitted transition temperatures (E-02).

Done well: films for each comparison grown in the same run; MR+ and MR− prepared with an identical magnet history by rotating the sample, which removes the electromagnet offset; a bare-template measurement; the excluded run and the excluded spike are declared; Si500's term is reported as undetermined; Sec. 4.2 states that the origin of the bias is not separated from preparation tilt.

## 3. Main problems

### 3.1 Critical

#### I-1: The doubling of the lattice distortion is not resolved (A-06)

Table 2 gives a = 2.971(4) Å on the composite and 2.977(4) Å on Si, that is −0.41 ± 0.13% and −0.20 ± 0.13%. The difference is 0.21 ± 0.19%. Separately, the S500 (110) maximum in the Fig. 1f inset is at 42.93 ± 0.02°, which for Cu Kα1 gives d = 2.1049 Å and a = 2.977 Å, the value tabulated for Si; 2.971 Å would need 43.02°. With the Kα mean wavelength the peak gives 2.979 Å, further from 2.971. A refinement or height correction not described could account for this, but none is given. What would resolve it: doublet-aware fits of several reflections for both films, with a position correction and uncertainties near 0.001 Å.

![S500 and S600tt B2 (110) reflections](figures/xrd_b2_110_inset.png)

*S500 (blue) peaks near 42.93°; S600tt (orange) has a flat double top. From the inset of Fig. 1f of Pessotto et al., arXiv:2612.31781v1; cropped and enlarged.*

### 3.2 Major

#### I-2: The S600tt two-phase assignment and the contrast in coexistence (A-03, A-04, A-05)

The S600tt maxima are about 0.08° apart, less than the Cu Kα1/Kα2 separation of 0.11° at this angle, and no doublet treatment is stated. The stronger maximum is at the higher angle, the reverse of a single doublet, so the doublet alone does not explain the top; but the two tabulated parameters would put the lines 0.15° apart. The two tabulated parameters differ by 0.010 ± 0.009 Å. The paper's magnetometry gives S600tt only a few percent FM at 200–300 K and S500 much more, so coexistence at room temperature does not distinguish the higher-temperature protocol, as Sec. 4.1 says it does. A minor FM fraction in S600tt remains plausible. Temperature-dependent XRD with fitted phase fractions would settle it.

#### I-3: "Protocol sets the sign" is not shown by Table 2 (A-07)

The AFM phase of Si600tt is tabulated at 0.00 ± 0.13%, not expanded. S600tt is +0.17 ± 0.13%. The two protocols also differ in composition and thickness.

#### I-4: The effect is not yet assignable to the nanowires (B-06)

The composite differs from the Si film in wires, porosity, roughness and strain. The paper says the rotation control on alumina without Ni was not measured, but the abstract still says the nanowires fix the remanent state. Rotation data on the existing no-Ni film would settle it.

#### I-5: The field slope, and so the entropies, are not established (C-03, C-04)

The slope is taken between dσ/dT maxima at 25 Oe and at 11 kOe. In S500 both are the narrow feature, but other features move differently: the broad component by −2.9 K/kOe, T10 by −3.6 and T90 by −1.9, against the quoted −1.8, and the 10–90% width is 60 K at 25 Oe against 79 K at 11 kOe. At 25 Oe the magnetization also reflects domain alignment. Literature slopes are 0.82–0.97 K/kOe [C-001]; if they applied to these films, the paper's Δσ would give ΔS of 4.1–5.4 (S500) and 7.9–9.9 J kg⁻¹ K⁻¹ (S600tt), against the printed 2.4 and 4.8. The larger magnetization change of S600tt, and probably its larger ΔS, stand; the factor of two and the absolute values do not. Calorimetry would settle it.

#### I-6: The size, carrier and explanatory reach of the memory term are stated more firmly than shown (D-02, D-03, D-04)

Read from Fig. 4b, Δm/mFM averages 3.1% between 250 and 450 K, with values from about 2.6 to 3.5% (the quoted ±0.2%, not defined, matches their standard deviation), and is about 1.6–1.9% at 200 K. mFM is the 11 kOe curve, whose transition the paper's own slope places about 20 K from the zero-field one, so below the transition the ratio is not to the FM fraction present. Presence of Δm before the transition is shown; that residual FM regions carry it and pass it on is inferred (the no-Ni film has residual FM and no term). The model reproduces 9 of 13 K of the T1 separation and 15 of 22 K in T10, about 70%. The paper's "within about 2 K", stated for the broad component, holds, and the shortfall is within about two uncertainties, so what is shown is that the term accounts for most of the shift. A real memory term is shown; these three statements need narrowing.

## 4. Minor and cosmetic points

- A-02: "no direct contact" rests on a qualitative, unshown RBS model.
- A-08: the growth-stress mechanism is asserted and explains an unresolved difference.
- B-02: S600tt coercivity falls on warming while the template's rises.
- B-04 (cosmetic): 41° and 23° are angles from the plane, not tilts toward it.
- B-08: the measured in-plane projection is small, but the 22° estimate assumes the film would keep its full in-plane-saturation remanence after relaxing from the normal.
- B-09: the doubling of the out-of-plane remanence may come from the wires.
- C-02: the S500 width depends on baseline and fit; it appears as 77, 78 and (from Table 5) 79 K.
- C-05: the causes named for ΔS below bulk are not quantified.
- D-06: "≤ 0.3%" is a central value; the data allow about 0.7%.
- D-07: the preparation temperature of the no-Ni film is unclear.
- D-08: the bare template's thermal history is not stated.
- D-09: "rules out an instrumental origin" holds for magnet offset, scatter and template signal. Preparation tilt is not excluded, as the same sentence and Sec. 4.2 say: a 2° tilt gives about 380 Oe in plane at 11 kOe, above the 303 Oe in-plane coercivity of S500 at 120 K, and a 3.1% projection corresponds to about 1.8°. This does not show that tilt is the cause; measuring Δm against deliberate tilt would test it.
- D-10: the dipolar-field argument holds for an ideal array.
- E-03 (cosmetic): reference [27] is a placeholder. a0 is also attributed to [19] in Sec. 2.3 and to [30] in Table 2.
- Not a registered claim: the cracks are attributed to cooling. Al expands more than alumina, so cracking of the template during heating before deposition is another possibility (reviewer's judgement, not checked against a source).
- Not a registered claim: equal deposition time and power gave 380 nm at 525 °C and 230 nm at 600 °C; this is not discussed.

## 6. References

[14], [15] and [16] support the memory mechanisms they are cited for (read as open copies; [15] through PubMed Central; the article does not use the word epitaxial, as the Introduction does). [3], [8] and [28] could not be read; the slope range they are cited for agrees with a compilation [C-001].

## 7. Methods

Same-run companions and the rotated-sample preparation are sound. XRD reduction is undescribed and its uncertainties swamp the reported differences. Sample-to-field tilt is not bounded. The two-field entropy estimate is not reliable here. M(T) processing is mostly transparent. Each condition is one film, and S500 memory runs are not repeated beyond the two field conditions. Data are available only on request.

## 8. What would settle the open questions

Smallest set for the Critical finding: item 1.

1. Doublet-aware XRD refinement with a position standard for S500, Si500 and the S600 pair.
2. Remanence rotation on the no-Ni film.
3. Δm against deliberate preparation tilt, with repeated preparations.
4. Calorimetry, or M(T) at two saturating fields.
5. Template measured after the same thermal cycle; temperature-dependent XRD on S600tt.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: coexistence after the 600 °C protocol | established in part |
| A-06: template doubles the distortion | not established |
| B-05: remanence within 4° of the normal | established |
| B-06: nanowires fix the remanent state | established in part |
| B-07: few percent in-plane remanence | established |
| C-01: half the transition range | established |
| C-04: twice the entropy | established in part |
| D-01: odd term independent of field | established |
| D-02: 3.1 ± 0.2% of the FM moment | established in part |
| D-03: carried by residual FM and inherited | established in part |
| D-04: accounts for the apparent shift | established in part |
| D-05: only in the 525 °C composite | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | composition and order | 1 | Supported | none | High |
| A-02 | no FeRh–Ni contact | 1 | Partially Supported | Minor | Medium |
| A-03 | split B2 reflection in S600tt | 1 | Partially Supported | Major | Medium |
| A-04 | room-temperature coexistence after the 600 °C protocol | 1 | Partially Supported | Major | Medium |
| A-05 | α′ − α″ difference | 2 | Unsupported | Major | High |
| A-06 | template doubles the distortion | 2 | Unsupported | Critical | High |
| A-07 | protocol sets the sign | 2 | Unsupported | Major | High |
| A-08 | mechanism of the larger compression | 2 | Unsupported | Minor | Medium |
| B-01 | residual FM fractions | 1 | Supported | none | High |
| B-02 | composite coercivity follows the wires | 1 | Partially Supported | Minor | High |
| B-03 | in-plane remanence stays in plane | 1 | Supported | none | High |
| B-04 | tilt on Si at low temperature | 1 | Partially Supported | Cosmetic | High |
| B-05 | composite remanence stays out of plane | 2 | Supported | none | High |
| B-06 | the nanowires fix the remanent state | 2 | Partially Supported | Major | High |
| B-07 | FeRh keeps a few percent in-plane remanence | 2 | Supported | none | Medium |
| B-08 | not just the wires outweighing the film | 2 | Partially Supported | Minor | Medium |
| B-09 | FeRh stays partly out of plane | 2 | Unsupported | Minor | Medium |
| C-01 | S600tt transforms over half the range | 1 | Supported | none | High |
| C-02 | S500 width 78 K | 1 | Partially Supported | Minor | Medium |
| C-03 | field shift of the transition | 2 | Unsupported | Major | Medium |
| C-04 | twice the transition entropy | 2 | Partially Supported | Major | Medium |
| C-05 | why ΔS is below bulk | 2 | Partially Supported | Minor | Medium |
| D-01 | field-independent odd term | 2 | Supported | none | High |
| D-02 | 3.1 ± 0.2% of the FM moment | 2 | Partially Supported | Major | Medium |
| D-03 | carried by residual FM and inherited | 2 | Partially Supported | Major | Medium |
| D-04 | accounts for the apparent shift | 2 | Partially Supported | Major | Medium |
| D-05 | found only in the 525 °C composite | 2 | Supported | none | Medium |
| D-06 | bound of 0.3% in the controls | 2 | Partially Supported | Minor | High |
| D-07 | same preparation for the no-Ni control | 1 | Cannot Evaluate | Minor | Medium |
| D-08 | three trivial origins excluded | 2 | Partially Supported | Minor | Medium |
| D-09 | instrumental origin ruled out | 2 | Partially Supported | Minor | Medium |
| D-10 | dipolar field of the wires | 2 | Partially Supported | Minor | Medium |
| E-01 | first FeRh on Ni-nanowire arrays | 1 | Supported | none | Low |
| E-02 | memory can mimic a shift | 2 | Supported | none | High |
| E-03 | hcp Ni citation | 1 | Cannot Evaluate | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zarkevich and Johnson, J. Alloys Compd. 802, 712 (2019) (read as arXiv:1702.03042v6) | full_text | confirmed |
| C-002 | Gray et al. (doi:10.1103/PhysRevMaterials.3.124407) | full_text | confirmed |
| C-003 | Ung et al. (arXiv:2606.03738) | full_text | confirmed |
| C-004 | Clarkson et al. (doi:10.1038/s41598-017-13760-y) | full_text | confirmed |
| C-006 | Kumar (doi:10.1109/TMAG.2013.2262040) | metadata | unverified |
| C-007 | Annaorazov et al. (doi:10.1063/1.360955) | metadata | unverified |
| C-008 | Maat (doi:10.1103/PhysRevB.72.214432) | metadata | unverified |

## Appendix C: Limits of this review

- [3], [8] and [28] were not readable after the searches recorded in `04_references/`; [31] and other background references were not opened. No Critical finding or Contradicted verdict rests on an unread source.
- C-001 is a preprint compilation of others' measurements. [14] was read as a preprint.
- Values from figures were read by eye from the embedded images; uncertainties are given where used.
- No raw data were available. No supplementary material exists.
- No person has checked this review.
