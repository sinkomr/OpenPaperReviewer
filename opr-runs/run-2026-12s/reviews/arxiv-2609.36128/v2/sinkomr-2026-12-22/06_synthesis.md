# Review of "Altermagnetism produces pair emission and absorption from dark excitons and magnons in La2O3Mn2Se2"

| | |
|---|---|
| Paper | arXiv:2609.36128, v2 |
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

The paper reports optical, neutron and computational work on La2O3Mn2Se2 and concludes that its emission near 1.46 eV and a temperature-induced absorption near 1.66 eV are exciton-magnon sidebands of a spin-forbidden dark exciton at 1.56 eV, giving direct optical evidence of altermagnetism. The measurements themselves (a broad emission far below the 1.74 eV bright absorption, its strong temperature quenching, no visible field effect, a magnon spectrum consistent with other work) largely stand. The interpretation does not. The single most important reason: the argument that only altermagnets allow such sidebands fails, because magnon sidebands are observed in antiferromagnets with combined inversion and time-reversal symmetry. In addition, 1.56 eV is the midpoint of the two features and not a measured line, the calculated spin-wave curve departs from the data, and the lineshape model misses the lower half of the emission band.

**In plain language.** The paper says light given off and absorbed by this magnetic crystal reveals a new kind of magnetic order. The light measurements are real, but the steps that connect them to that order are not shown. Similar optical signals occur in ordinary antiferromagnets, and some of the comparisons with theory do not match as closely as stated.

## 2. What the paper establishes

- A bright absorption peak at 1.74 eV and a second band at 2.54 eV (A-03), a strong emission near 1.46 eV and a weak one at 2.05 eV (B-01), with PLE following the bright peak (B-04).
- The emission falls steeply on heating with a change of slope near the Néel temperature (D-02), shows no visible change up to 7 T (D-05), and grows sublinearly without saturation with laser power (D-08). The 2.05 eV band behaves differently (D-04).
- A temperature-induced gain of absorption below the bright peak (B-06).
- A magnon spectrum consistent with independent neutron and RIXS work (C-01, C-02), and a three-magnon range that follows from it (C-05).
- Calculations giving spin-split bands and a spin-forbidden exciton below the bright one (A-05, A-06), within the known G-type order (A-02).
- Multiple experimental probes on one compound, including neutron data used to set the magnetic energy scale.

## 3. Main problems

### 3.1 Critical

#### I-1: Magnon sidebands do not identify an altermagnet (E-01, E-02, E-06)

The paper states that with combined inversion and time-reversal (PT) symmetry the exciton-magnon amplitude cancels exactly (p.3, p.8). Cubic RbMnF3 and KMnF3 have that symmetry in their G-type ordered state (by this review's symmetry reasoning) and show magnon sidebands [C-001, C-002]; the paper cites work on these compounds itself. So neither the premise nor the conclusion that the sidebands give direct evidence of altermagnetism, or a route to identify it, holds. The 1965 theory paper cited for the rule was not read. The altermagnetism of this compound is supported by other evidence, not by these optics.

#### I-2: The dark exciton and the sideband pair are not established (B-05, B-07, B-08)

No spectrum has a feature at 1.56 eV; it is the midpoint of 1.46 and 1.66 eV, and PLE does not reach it. The symmetry about it is therefore built in. In Fig. 3c the mirrored emission and the absorption difference agree only on the rising side: the mirrored curve has two maxima and extends beyond +250 meV, while the difference falls to zero near +135 meV, where it meets the loss of the bright peak, so the upper side cannot be tested. The difference lobe can arise from broadening of the bright exciton, which no fit excludes. A zero-magnon line, or fits of the absorption against temperature, would test this.

#### I-3: The emission assignment and the exclusion of alternatives (B-09, D-12)

The tests offered are the temperature law (I-4), the power law (sublinear exponents, outside the 1 to 2 that the cited model gives for excitons [C-003]), a field null (sub-meV shift on a 150 meV band), STEM (blind to dilute point defects) and a general statement about Franck-Condon emission. None separates a magnon sideband from defect, impurity or Franck-Condon emission. Time-resolved PL and a non-magnetic or diluted control would.

### 3.2 Major

#### I-4: The temperature dependence does not follow the calculated correlator quantitatively (D-03)

The theory line is drawn to about 70 K only and lies above the data by about 0.1 to 0.2 (normalised units) between 20 and 40 K. It falls to 0.2 by 70 K, although a mean-field estimate for a magnet ordering at 166 K gives about 0.74 for the squared nearest-neighbour correlator there, and short-range order in this compound persists far above the transition [C-005, C-006]. The estimate is this review's own and rough, but the data-to-line mismatch does not depend on it. What stands is that intensity and correlations both fall on heating, with agreement near 60 to 70 K. An independent neutron-based estimate is cited to the unavailable supplement.

#### I-5: The dark exciton in the headline is calculated, not observed, and the calculation agrees only in kind (A-01, A-07)

The calculated dark exciton is at 1.39 eV, 0.17 eV below the assigned 1.56 eV and 70 meV below the emission said to lie on its low-energy side. The calculated dark-bright splitting is 0.38 eV against 0.18 eV. A dark state below the bright one is consistent in kind; the energies are not, and the paper calls them consistent without discussing the difference.

#### I-6: Lineshape and energy-scale match overstated (C-03, C-04)

The convolution follows the upper side of the emission but misses the second maximum near -120 meV and most of the wing: at -150 meV data are about 0.5 and model about 0.15. Three-magnon energies are of the right order for a 100 meV shift, but the zero of that shift is chosen.

#### I-7: Emission shape is not temperature independent (D-01)

In Fig. 4a the maximum moves from 1.44 eV to about 1.50 eV and the shape changes; a pixel trace puts the intensity-weighted mean at about 1.43 eV cold and 1.49 eV hot. This bears on the contrast drawn with other magnets and on the use of one integrated intensity.

#### I-8: Defect emission not excluded (D-09)

Exponents of 0.83 and 0.72 are sublinear and do not exclude defect-related recombination. The absence of saturation disfavours only a dilute, saturable defect.

#### I-9: The link between emission and magnetism is a correlation (E-05)

The intensity follows temperature through the transition region; no direct or controllable coupling is demonstrated.

## 4. Minor and cosmetic points

- The field null cannot discriminate: the expected shift at 7 T is about 0.8 meV on a band about 150 meV wide. The paper says higher fields are needed (p.11-12), so "further supports" should go (D-06).
- The statement about Franck-Condon emission rests on unread references 52 and 53 (D-11).
- Calculated first-peak agreement is fitted through U and a 0.07 eV shift (A-04).
- Reproduction across laboratories and the interference origin of fringes rest on the unavailable supplement (B-02, B-03), as does the phonon comparison (C-07).
- Higher-order magnons for the extra features are asserted (C-06).
- In-plane insensitivity to 7 T does not imply strong anisotropy (D-07).
- STEM shows local order, not absence of point defects (D-10).
- The rarity and "untested" statements should be narrowed (E-04).
- Reference 40 concerns CrSb, not MnF2 (E-03, cosmetic).
- PL was kept below 20 uW to avoid heating, but the power series reaches 150 uW (D-08).
- Reference 71 (an erratum on a different pseudopotential paper) is cited for PseudoDojo. No uncertainties are given on peak energies or exponents.

## 6. References

References 57, 41, 42, 54 and 55 support their use. Reference 40 does not support the MnF2 statement. Reference 65 supports the excitonic exponent range only. References 36, 38 and 51, which carry the symmetry rule, the mirror symmetry and the intensity law, could not be read; no negative verdict rests on them.

## 7. Methods

Optics and PLE are adequate to locate the bright exciton and emission bands; the difference spectrum is not decomposed. The calculations give a sound qualitative symmetry result without stated convergence or U dependence. The neutron energy scale agrees with other work; the lineshape model's parameters and weights are not in the main text. The temperature, field and power tests are clearly measured but do not discriminate as claimed. Sample counts and a data repository are absent.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1 to 4.

1. A zero-magnon line, hot band or other independent measurement of the dark-exciton energy.
2. Time-resolved PL against temperature and a non-magnetic or diluted control, with the calculated correlator shown from 10 to 300 K.
3. A symmetry-selective optical observable with a stated null for a conventional antiferromagnet, or the same experiment on such a material.
4. Fits of alpha(T) separating bright-exciton broadening from any new band.
5. Lineshape parameters, weights and residuals.
6. A field or strain test with a resolvable expected shift.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: altermagnetic insulator with dark and bright excitons | established in part |
| B-05: dark exciton at 1.56 eV | not established |
| B-07: exciton-magnon absorption | not established |
| B-08: mirror-image sidebands | not established |
| B-09: exciton-magnon emission | not established |
| C-04: shifts and shapes match magnons | established in part |
| D-03: PL tracks the spin correlator | established in part |
| D-12: alternatives ruled out | not established |
| E-02: direct optical evidence of altermagnetism | contradicted |
| E-05: PL coupled to magnetism | established in part |
| E-06: new route to identify altermagnets | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | altermagnetic insulator with dark and bright excitons | 2 | Partially Supported | Major | Medium |
| A-02 | G-type order | 1 | Supported | none | Medium |
| A-03 | eps'' peaks | 1 | Supported | none | High |
| A-04 | BSE agreement | 1 | Partially Supported | Minor | High |
| A-05 | indirect gap | 1 | Supported | none | Medium |
| A-06 | calculated dark exciton | 2 | Supported | none | Medium |
| A-07 | experiment consistent with calculation | 2 | Partially Supported | Major | Medium |
| B-01 | two PL bands | 1 | Supported | none | High |
| B-02 | reproduction across labs | 1 | Cannot Evaluate | Minor | High |
| B-03 | Fabry-Perot fringes | 1 | Cannot Evaluate | Minor | High |
| B-04 | PLE follows the bright exciton | 1 | Supported | none | High |
| B-05 | dark exciton at 1.56 eV | 3 | Unsupported | Critical | High |
| B-06 | 1.66 eV difference feature | 1 | Supported | none | Medium |
| B-07 | exciton-magnon absorption observed | 3 | Unsupported | Critical | Medium |
| B-08 | mirror-image sidebands | 3 | Unsupported | Critical | High |
| B-09 | PL band is an exciton-magnon emission sideband | 3 | Unsupported | Critical | Medium |
| C-01 | magnon plume | 1 | Supported | none | High |
| C-02 | one-magnon DOS | 1 | Supported | none | Medium |
| C-03 | excellent agreement of the convolution | 2 | Contradicted | Major | High |
| C-04 | shifts and shapes match magnon scale and DOS | 3 | Partially Supported | Major | High |
| C-05 | three-magnon range | 1 | Supported | none | High |
| C-06 | extra features are higher-order magnons | 2 | Unsupported | Minor | High |
| C-07 | beyond phonon energies | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | shape, width and energy independent of temperature | 2 | Contradicted | Major | Medium |
| D-02 | fast decay to TN, weaker above | 1 | Supported | none | High |
| D-03 | PL tracks the equal-time correlator | 3 | Partially Supported | Major | Medium |
| D-04 | 2.05 eV band | 1 | Supported | none | High |
| D-05 | no field dependence | 1 | Supported | none | High |
| D-06 | field null supports the assignment | 2 | Unsupported | Minor | High |
| D-07 | in-plane field and anisotropy | 2 | Unsupported | Minor | High |
| D-08 | power-law exponents | 1 | Supported | none | High |
| D-09 | power law rules out defects | 2 | Unsupported | Major | High |
| D-10 | crystal quality from STEM | 1 | Partially Supported | Minor | High |
| D-11 | Franck-Condon excluded | 2 | Cannot Evaluate | Minor | Medium |
| D-12 | alternative processes ruled out | 3 | Unsupported | Critical | High |
| E-01 | PT symmetry forbids exciton-magnon transitions | 3 | Contradicted | Critical | High |
| E-02 | direct optical evidence of altermagnetic order | 3 | Contradicted | Critical | High |
| E-03 | MnF2 as established altermagnet | 1 | Partially Supported | Cosmetic | Medium |
| E-04 | rarely observed, predictions untested | 2 | Partially Supported | Minor | Medium |
| E-05 | PL coupled to magnetism | 2 | Partially Supported | Major | Medium |
| E-06 | new route for identifying altermagnets | 3 | Contradicted | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chiang et al., Solid State Commun. 26, 527 (1978) | full_text | confirmed |
| C-002 | Elliott et al., Phys. Rev. Lett. 21, 147 (1968) | abstract | confirmed |
| C-003 | Schmidt et al., Phys. Rev. B 45, 8989 (1992) | abstract | confirmed |
| C-004 | M. Schmidt et al., Phys. Rev. B 87, 224424 (2013), read as arXiv:1210.3938 | full_text | confirmed |
| C-005 | Ni et al., Phys. Rev. B 82, 214419 (2010) | abstract | confirmed |
| C-006 | Wei et al., Phys. Rev. Materials 9, 024402 (2025); has a correction notice, not seen | abstract | confirmed |
| C-007 | Asai et al., Phys. Rev. Materials 10, L011401 (2026) | abstract | confirmed |
| C-008 | Zhang et al., arXiv:2606.18731 (2026) | full_text | confirmed |
| C-009 | Biniskos et al., Nat. Commun. 16, 9311 (2025) | abstract | confirmed |
| C-010 | Morano et al., Phys. Rev. Lett. 134, 226702 (2025) | abstract | confirmed |
| C-011 | Tanabe et al., Phys. Rev. Lett. 15, 1023 (1965) | metadata | unverified |
| C-012 | Eremenko et al., Phys. Rep. 132, 55 (1986) | metadata | unverified |
| C-013 | Sell, J. Appl. Phys. 39, 1030 (1968) | metadata | unverified |

## Appendix C: Limits of this review

- The supplement (Sections 1 to 8, Figs. 1 to 14) was not available; model parameters, neutron DOS extraction, phonons, multi-sample data and the comparison with other sidebands were not seen.
- References 36, 38, 51, 64 and several others could not be read. Publisher and some repository hosts were blocked by the session's network settings.
- Values read from plots have the stated reading uncertainties; no raw data were available.
- The magnetic-symmetry argument about RbMnF3 and the mean-field estimate are this review's own reasoning and merit a specialist's check.
- Phase 7 was done in a fresh context. It changed five findings in the authors' favour; see `07_verification.md`.
