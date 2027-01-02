# Review of "Antiferromagnetic phase of MnTe2: spin-order-induced renormalization of phonon Raman spectrum"

| | |
|---|---|
| Paper | arXiv:2611.33156v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Raman spectra of MnTe2 from 5 to 300 K, at 10 K against polarization angle, and in fields to 16 T, and proposes a spin-phonon model for phonon shifts below the Néel temperature (TN). The clearest result stands: the Eg phonon falls about 1.3 cm-1 below the extrapolated anharmonic (Klemens) curve. The other three departures are small, rest on few points, or lack uncertainties. The main problem is the model. Its spin term is positive for every mode and so can only raise frequencies; in the fits, softening comes from a baseline frequency and an "anharmonic" constant that are refitted below TN, the latter changing sign for three modes. The model therefore does not show that spin-phonon coupling produces the observed shifts.

**In plain language.** The crystal's vibrations shift slightly when its magnetic moments order. One shift is clearly seen. The formula offered to explain the shifts matches the curves mainly by adjusting other numbers that should not depend on the magnetism, so the explanation is not established.

## 2. What the paper establishes

- Five Raman-active phonons are seen at 5 K (A-03), on crystals consistent with the pyrite structure (A-02). Above TN they follow anharmonic behaviour (B-02), and Ag does so at all temperatures to within about 0.1 cm-1 (B-07).
- Eg and Tg(3) are distinct modes present without magnetic order, not a splitting of Eg (B-08).
- Two low-energy magnetic modes appear on cooling (D-01, D-02, D-07). The upper one splits linearly in field (D-03), the lower one softens by about 0.2 cm-1 at 16 T (D-04), and the upper one shows a twofold angular dependence in crossed geometry, as also reported elsewhere (D-05).
- The fine temperature series below TN and the ± field series are useful new data.
- The 1/Ω scaling of the coupling term is the expected one (C-05), and the earlier Mössbauer values are quoted as the source's abstract gives them (E-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The model does not account for the observed renormalization (C-01, C-02, C-03, C-04)

Eq. (4) adds C<S^z>0/Ω to a Klemens term. All fitted C in Table 2 are positive, and the plotted hardening of Tg(1) requires a positive <S^z>0, so this term raises frequencies. Eg and Tg(2) soften. Their fits obtain this from Ω lowered by 2.4 and 1.8 cm-1 below TN and from G turning negative. In a reconstruction of the Eg curve, cooling from 80 to 5 K changes the G term by −0.41 cm-1 and the spin term by +0.08: the spin term works against the softening (Methods Topic 3; the reconstruction assumes a Brillouin-function shape for <S^z>0, which the paper does not give). For Tg(3), a −4.5 cm-1 change of Ω is offset by a +4.1 cm-1 spin term.

The correlator entering the model is stated to be linear in <S^z>. As defined in the paper (transverse, between different sites) it vanishes in a zeroth effective field, and the longitudinal nearest-neighbour correlation is quadratic in <S^z>, the usual mean-field form [C-009] (C-03). Table 2 cannot be reproduced from the paper alone (TN and the approximation are named, but not S or <S^z>0(T), and there are no uncertainties), and its paramagnetic Tg(3) row gives 109.44 cm-1 at 0 K where the plotted curve shows 110.0 (C-04). The curves do follow the Tg(1) and Eg data (C-02), which three free parameters allow regardless of mechanism.

*The strongest reply* is that Ω below TN may include a static magnetostrictive shift. Eq. (4) has no such term, the paper does not propose it, and it would leave the change of sign of G unexplained. The authors may also say that decay channels differ in the ordered phase, or that the Conclusions call the agreement qualitative; neither makes the spin term of Eq. (4) the source of the softening.

**Resolves it:** hold Ω and G at paramagnetic values and fit a single magnetic term, of either sign, tied to <S^z>² or a computed spin correlation.

### 3.2 Major

#### I-2: Only the Eg anomaly is firmly shown (B-01, B-03, C-08)

At low temperature the departures from Klemens read from Fig. 1 are: Eg −1.30, Tg(1) +0.18, Tg(2) −0.14 (5 K) to −0.55 (30 K) with non-monotonic scatter, Tg(3) zero at 5–40 K and up to about −0.9 at 70 K; Ag, the reference, up to about 0.1. No uncertainties are given. "Abrupt" does not describe the smooth Tg(1) change. The narrower statement established is: Eg departs clearly, Tg(1) slightly; Tg(2) and Tg(3) need error bars and repeats. The conclusion of a "strong" interplay holds as a measurable coupling of about 1% for Eg.

#### I-3: The Tg(3) drop is not established (B-05)

The "abrupt drop of approx. 1 cm-1" from 80 to 70 K compares a point of this study at 70 K with open circles taken from Ref. [15]; the paper also states that the peak is not resolved at 60–90 K. Points at 50–70 K do lie 0.3–0.9 cm-1 below the Klemens curve, but there is no same-instrument point at 80–90 K and no fit constraint or uncertainty for the doublet.

*The strongest reply* is that the 50, 60 and 70 K points fall steadily below a baseline that this study's own data support at 5–40 K and above 100 K. That supports a departure, not an abrupt one of 1 cm-1 with the precision implied.

**Resolves it:** resolved Tg(3) fits on one instrument from 100 to 40 K, with uncertainties.

## 4. Minor and cosmetic points

- A-01: the second sample batch is mentioned but not shown.
- A-04: symmetry conservation across TN is read from faint 10 K maps.
- A-05: Table 1 crossed Eg intensity should be 3b² sin²2(θ+φ); Tg(3) is listed at 108 cm-1 but plotted at 110.
- B-04: the Eg trend is not linear; p. 4 (1.3 cm-1) and p. 7 (0.25 cm-1) quote different quantities.
- B-06: the open circles in Fig. 1E sit about 0.49 cm-1 above the Tg(3) values in the preprint of [15] [C-001] (11 temperatures, 123–323 K), with no offset stated. They agree with this study's own paramagnetic points, so a calibration shift is the likely reason and should be stated. The published version of [15] was not opened.
- E-04: "proves" that lattice and spin are locked is not supported: the rotation rests on a 1982 Mössbauer study [C-008], and Ref. [13] concluded from neutron and Mössbauer data that the moments point along the body diagonals from TN to 4.2 K [C-007] (abstract read). The paper offers the mechanism as tentative, and no conclusion depends on the word.
- F-01: the introduction says no cited report shows phonon variations across TN. Ref. [19] shows spectra above and below TN and reports a mode splitting with order [C-003], and p. 4 itself credits [18] with similar observations. What appears new is the finer temperature series and the comparison with an anharmonic baseline.
- B-09: Tg(1) is 0.2% and Tg(2) 0.08–0.3%, not 0.1% each.
- C-06, C-07: Ag shows no shift above about 0.1 cm-1; sharing the symmetry of the order allows, not forbids, coupling.
- D-06: Ref. [16] reports a twofold part in crossed M1 too.
- D-07 (noted within): M2 is given as 3.5 meV, 28 cm-1 and about 30 cm-1.
- E-01: Ref. [26] (MnPS3) does not report magnon–phonon hybridization.
- E-02: the field map is too faint to show that Tg(3) does not split.
- E-05: symmetry lowering is a tentative, untested proposal, as the paper says.
- F-02: Ref. [20] is about α-MnTe.
- F-03: the MnF2 percentages could not be checked.

## 6. References

[14], [27] support their use. [15], [16], [28] support in part. [19] supports the magnon statements and contradicts the priority sentence. [20] and [26] do not support their use. [12] is quoted correctly in its abstract, but [13] disagrees with the inference. [7], [8] were read only as abstracts and [18] not at all.

## 7. Methods

Sound: temperature and field coverage, and use of the paramagnetic phase and Ag mode as internal references. Gaps: no frequency uncertainties or calibration statement; fit constraints for the Eg/Tg(3) doublet not given; baseline not held fixed; angle dependence without profiles; data from [15] displaced without statement; no data availability.

## 8. What would settle the open questions

1. Refit with paramagnetic Ω and G fixed and a magnetic term ∝ <S^z>² or <Si·Sj> (resolves I-1; needs no new data).
2. Fit uncertainties and the second batch's frequencies (I-2; needs no new data).
3. Resolve Tg(3) between 100 and 40 K on one instrument, and state the offset applied to [15]'s data (I-3; B-06).
4. Diffraction below TN on these crystals (the mechanism proposed in the Discussion; E-04, E-05).

Items 1 and, for the narrowed data claims, 2 are the smallest set.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: four of five modes depart from Klemens | established in part |
| C-01: new model explains the renormalization | not established |
| C-02: model follows hardening and softening | established in part |
| C-08: strong spin–lattice interplay | established in part |
| D-04: M1 softens in field | established |
| D-05: twofold M2 anisotropy | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two batches agree | 1 | Cannot Evaluate | Minor | High |
| A-02 | Pyrite structure | 1 | Supported | — | Medium |
| A-03 | All five phonons observed | 1 | Supported | — | High |
| A-04 | Symmetries unchanged across TN | 1 | Partially Supported | Minor | Medium |
| A-05 | Table 1 intensity relations | 1 | Partially Supported | Minor | High |
| B-01 | Four of five modes depart from Klemens | 2 | Partially Supported | Major | Medium |
| B-02 | PM phase follows Klemens | 1 | Supported | — | Medium |
| B-03 | Abrupt Tg(1) blueshift, distinct Tg(2) redshift | 2 | Partially Supported | Major | High |
| B-04 | Eg softens linearly by 1.3 cm-1 | 2 | Partially Supported | Minor | High |
| B-05 | Abrupt Tg(3) drop and recovery | 2 | Unsupported | Major | Medium |
| B-06 | Open circles are data of Ref. [15] | 1 | Partially Supported | Minor | Medium |
| B-07 | Ag follows Klemens | 1 | Supported | — | High |
| B-08 | Two modes, not an Eg splitting | 2 | Supported | — | Medium |
| B-09 | Size of the shifts relative to MnF2 | 1 | Partially Supported | Minor | High |
| C-01 | New model explains the renormalization | 2 | Unsupported | Critical | High |
| C-02 | Model follows hardening and softening | 2 | Partially Supported | Major | High |
| C-03 | Correlator linear in <S^z> | 2 | Contradicted | Major | Medium |
| C-04 | Table 2 parameters | 2 | Partially Supported | Major | High |
| C-05 | Spin term scales as 1/Ω | 1 | Supported | — | Medium |
| C-06 | No Ag spin-phonon binding | 2 | Partially Supported | Minor | Medium |
| C-07 | Symmetry reason for the Ag null | 2 | Unsupported | Minor | Medium |
| C-08 | Strong spin–lattice interplay | 2 | Partially Supported | Major | Medium |
| D-01 | M1 and M2 emerge below 60 K | 1 | Supported | — | High |
| D-02 | Order-parameter-like magnon energies | 1 | Supported | — | Medium |
| D-03 | M2 Zeeman splitting | 1 | Supported | — | High |
| D-04 | M1 softens in field | 2 | Supported | — | Medium |
| D-05 | Twofold anisotropy of M2 in crossed geometry | 2 | Supported | — | Medium |
| D-06 | M2 and M1 anisotropy as in Ref. [16] | 2 | Partially Supported | Minor | Medium |
| D-07 | Magnon energies | 1 | Supported | — | High |
| E-01 | Resemblance to magnon–phonon anticrossing | 1 | Partially Supported | Minor | High |
| E-02 | Tg(3) does not split in field | 1 | Cannot Evaluate | Minor | Medium |
| E-03 | Mössbauer spin angle | 1 | Supported | — | Medium |
| E-04 | Lattice and spin locked, proven | 3 | Contradicted | Minor | Medium |
| E-05 | Symmetry breaking as driving force | 3 | Unsupported | Minor | Medium |
| F-01 | No earlier phonon variation across TN shown | 2 | Contradicted | Minor | High |
| F-02 | Prior Raman studies below TN | 1 | Partially Supported | Minor | High |
| F-03 | MnF2 reference deviations | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Palasyuk et al., Paramagnetic phase of MnTe2: complete one phonon Raman spectrum, J. Alloys Compd. 1077, 189349 (2026) | full_text | confirmed |
| C-002 | D. Wulferding et al., Plaid-like spin splitting and chirality of magnon bands in antiferromagnetic MnTe2, Advanced Science (2026) | full_text | confirmed |
| C-003 | A. E. Fahmy et al., Weyl magnons in the non-coplanar antiferromagnet MnTe2 (2025) | full_text | confirmed |
| C-004 | E. Uykur et al., Revisiting the symmetry and optical phonons of altermagnetic α-MnTe (2026) | full_text | confirmed |
| C-005 | B. Thapa, K. D. Belashchenko, I. I. Mazin, Mystery of the 175 cm-1 Raman mode in MnTe altermagnet (2026) | full_text | confirmed |
| C-006 | Y.-P. Zhu et al., Observation of plaid-like spin splitting in a noncoplanar antiferromagnet, Nature 626, 523 (2024) | full_text | confirmed |
| C-007 | P. Burlet et al., Noncollinear magnetic structure of MnTe2, Phys. Rev. B 56, 14013 (1997) | abstract | confirmed |
| C-008 | N. Kasai, Y. Nishihara, S. Ogawa, Mössbauer and X-ray study of MnTe2, J. Phys. Soc. Jpn. 51, 452 (1982) | abstract | confirmed |
| C-009 | A. Khan et al., Emergence of spin-phonon coupling in a Gd-doped Y2CoMnO6 double perovskite oxide: a combined experimental and ab-initio study (2024) | full_text | confirmed |
| C-010 | M. Balkanski, R. F. Wallis, E. Haro, Anharmonic effects in light scattering due to optical phonons in silicon, Phys. Rev. B 28, 1928 (1983) | abstract | confirmed |
| C-011 | T. T. Mai et al., Magnon-phonon hybridization in 2D antiferromagnet MnPSe3, Science Advances 7, eabj3106 (2021) | full_text | confirmed |
| C-012 | D. Vaclavkova et al., Magnon polarons in the van der Waals antiferromagnet FePS3, Phys. Rev. B 104, 134437 (2021) | full_text | confirmed |
| C-013 | D. Vaclavkova et al., Magnetoelastic interaction in MnPS3 studied by first principles calculations and Raman experiments, 2D Materials 7, 035030 (2020) | full_text | confirmed |
| C-014 | E. Granado et al., Magnetic ordering effects in the Raman spectra of La1-xMn1-xO3, Phys. Rev. B 60, 11879 (1999) | abstract | confirmed |
| C-015 | D. J. Lockwood, M. G. Cottam, The spin-phonon interaction in FeF2 and MnF2 studied by Raman spectroscopy, J. Appl. Phys. 64, 5876 (1988) | abstract | unverified |
| C-016 | M. G. Cottam, D. J. Lockwood, Spin-phonon interaction in transition-metal difluoride antiferromagnets: theory and experiment, Low Temp. Phys. 45, 78 (2019) | abstract | unverified |
| C-017 | Y. Li, Terahertz and Raman spectroscopy studies on quantum magnets, PhD thesis, The Ohio State University (2024) | none | unverified |

## Appendix C: Limits of this review

- No raw spectra or fitted values are available; numbers were read from the figures (about ±0.05 cm-1 on enlarged panels).
- Refs. [7], [8], [12], [13] were read as abstracts only; [18] was not read. Which sources were read as preprints is noted in the citations table; the B-06 finding rests on the preprint of [15].
- <S^z>0(T) in the reconstruction of Eq. (4) is the reviewer's assumption.
- No second person has checked this review.
