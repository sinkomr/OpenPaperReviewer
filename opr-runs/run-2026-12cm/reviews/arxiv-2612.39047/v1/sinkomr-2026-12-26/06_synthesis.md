# Review of "Odd-parity chiral magnons probed by circularly polarized x-rays"

| | |
|---|---|
| Paper | arXiv:2612.39047v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Mn L3 resonant inelastic x-ray scattering with circularly polarized light on a helimagnetic MnAu2 film, with two wires poled into opposite handedness and one left unpoled. The central observation holds: the magnon-region circular dichroism reverses between the poled wires, is absent in the unpoled one, reverses with momentum along the helix, and changes sign with energy. This supports chiral magnon modes of odd parity. What does not hold as written is the quantitative side. The calculated intensity maxima lie 10–12 meV below the measured ones at three of the angles, so the theory reproduces the sign structure but not the measured energy dispersion; and the stated splitting of more than 10 meV is not extracted from the data.

**In plain language.** The experiment shows that spin waves in this spiral magnet respond differently to left- and right-handed x-rays, and that the response flips when the spiral's handedness is flipped. A simple model explains why it flips. The model does not get all the energies right, and the size of the energy gap between the two kinds of spin wave has not been measured directly.

## 2. What the paper establishes

- Two wires can be poled into opposite handedness, seen by transport and by x-rays (A-04, B-01). The three wires are measured simultaneously (A-05).
- Circular dichroism that reverses with handedness and with momentum, with a sign change in energy (B-01, B-04, B-07), and an unpoled wire that shows none at θ = 31.7° (B-05). The control set ties the signal to the helix handedness (B-08).
- Modes of opposite chirality at different energies, ordered oppositely for opposite momentum or handedness (D-01, D-02).
- The selection rules and polarization factors of the spin-wave treatment are correct, and the calculation reproduces the qualitative sign structure (C-02, C-03, C-04, C-08). For this review the plotted curves were regenerated from the SI formulae and listed parameters.
- The symmetry argument for odd parity in coplanar helimagnets is consistent with the cited criteria (E-02, E-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The theory does not reproduce the measured energies or their angle dependence (C-05, C-06, C-07)

The text says the calculated curves capture the peak energies, the signal near 50 meV "including its θ dependence", and, in the conclusion, the measured energy and momentum dependence. In Fig. 3 the measured magnon-region maximum stays at about 43–51 meV for all θ up to 58.4°, while the calculated one rises from 32 to 50 meV. At θ = 8.8, 21.8 and 31.7° the calculation is low by 10–12 meV, at or above the 10.7 meV resolution (6–10 meV after subtracting a fitted elastic line). At 8.8 and 21.8° the calculated dichroism changes sign near 26 and 34 meV and the measured one near 46 and 49 meV. At 8.8° the calculated amplitude is also much less reduced than the measured one. Agreement within a few meV holds at θ = 40.1, 58.4 and 109.9°. The values were taken from the vector graphics of the figure (about ±2 meV for data, ±1 meV for curves). C-05 is Contradicted by the paper's own figure; C-06 and C-07 survive as statements about the sign pattern and momentum reversal. What would resolve it: a per-angle comparison of fitted and calculated energies, and either refitted exchange constants or an identified source of the shift.

![Fig. 3b and 3d: data and calculated spectra](figures/fig3_b_d.png)

*Compare the energy of the broad data peak (points, about 45–50 meV) with the calculated peak (lines, about 32–40 meV), and the energies of the dichroism lobes in the lower panels. From Fig. 3b and 3d of Sakamoto et al., arXiv:2612.39047v1; cropped from the page, other panels omitted.*

#### I-2: The splitting of more than 10 meV is not measured (D-03)

No fit, value or uncertainty is given. The distance between the two dichroism lobes is set largely by the line width: the difference of two broad peaks keeps well separated lobes even as their splitting goes to zero. Fits made for this review of two equal, opposite-sign Gaussians to the chirality-odd dichroism are equally good in shape for any splitting from 2 to about 20 meV at θ = 21.8–40.1°. Intensity limits how large the compensating amplitude can be. At θ = 31.7–40.1° this gives a floor of about 4 meV with no line-shape assumption, about 5–10 meV with Gaussian shapes or the calculated circular contrast, and above 10 meV once the calculated share of the non-dichroic third mode is also assumed. These are estimates from figure-extracted points. The calculation gives 14–18 meV at |L| ≥ 0.5, so the statement may well be right; it rests on the model's intensities and is not a measurement. In the same calculation the splitting is only 4 meV at L = −0.25, where the measured lobes are still 10–16 meV apart, so lobe separation is no measure of it.

## 4. Minor and cosmetic points

- B-03: the θ = 75° null is noisy (large elastic line); quote a bound.
- B-06: the dichroism falls about threefold by 330 K; no spectrum shows it vanished. The film transition in earlier work is near 335–340 K, not the quoted bulk 360 K.
- C-01: the listed exchange constants favour about 47° per layer, not the imposed 51°; the helix angle of MnAu2 is reported to depend on temperature.
- C-10: absolute handedness rests on the calculation and an unstated helicity convention.
- D-04: "at most a few meV" holds for MnTe and MnF2 but is contradicted as a general statement: a neutron preprint reports 27(2) meV in CrSb.
- D-06: nonreciprocity follows only helicity by helicity.
- E-04: the extension to general coplanar helimagnets is already in Ref. [25].
- E-06: Zenodo identifiers are missing.
- The temperature of the Fig. 3 spectra is not stated; the Extended Data link is a placeholder.
- Related polarized-neutron observations of chiral spin waves in helical magnets (Loire 2011; Weber 2019) are not cited.

## 5. Concerns raised at intake

None (standard review).

## 6. References

References for the splitting values ([39], [40]), the RIXS-CD method and theory ([36], [38], [52]), the poling method ([41]) and the symmetry criteria ([25]) support their use as far as read (preprint versions). Glasbrenner et al. ([47]) was read for structure and second-hand exchange values. Udvardi et al. ([48]) and Herpin and Mériel ([31]) were not opened.

## 7. Methods

The control design (simultaneous devices, opposite poling, unpoled wire, momentum reversal) is strong, and transport verifies the poling. A common self-absorption factor cannot create dichroism. Gaps: no line-shape analysis; missing measurement temperature, counting statistics, normalisation and helicity convention; no data or code identifiers.

## 8. What would settle the open questions

1. Joint line-shape fits of RCP and LCP spectra at each θ, giving peak energies and splitting with uncertainties (resolves I-2 and quantifies I-1).
2. Calculated against fitted energies for all θ, with refitted J1–J3 or a stated renormalisation (resolves I-1).
3. Temperature, helicity convention and calibration, and Zenodo DOIs.
4. Optional: swap the poling of the two wires; one spectrum above the film transition.

There are no Critical findings; items 1 and 2 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: odd-parity splitting of spin excitations previously unverified | established (low confidence: rests on searches) |
| B-01: circular dichroism that reverses with chirality | established |
| B-08: it originates from the chiral magnetic order | established |
| C-04: spin-wave theory reproduces the behaviour | established |
| C-07: theory reproduces measured energy and momentum dependence | established in part |
| D-01: observation of odd-parity chiral magnons | established |
| E-05: controllable platform for odd-parity magnons | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film growth | 1 | Supported | none | High |
| A-02 | Epitaxy | 1 | Supported | none | Medium |
| A-03 | Magnetization | 1 | Supported | none | Medium |
| A-04 | Chirality control | 2 | Supported | none | High |
| A-05 | Simultaneous measurement | 1 | Supported | none | High |
| A-06 | Energy gradient across devices | 1 | Supported | none | Medium |
| A-07 | Incident energy | 1 | Supported | none | High |
| A-08 | Self-absorption correction | 1 | Supported | none | Medium |
| B-01 | Chirality-dependent CD | 2 | Supported | none | High |
| B-02 | Magnetic origin of peaks | 1 | Supported | none | Medium |
| B-03 | Null at 75 degrees | 2 | Partially Supported | Minor | High |
| B-04 | Reversal with momentum | 2 | Supported | none | High |
| B-05 | Racemic null | 2 | Supported | none | High |
| B-06 | Disappearance near TN | 2 | Partially Supported | Minor | Medium |
| B-07 | Sign change in energy | 2 | Supported | none | High |
| B-08 | Origin in chiral order | 2 | Supported | none | High |
| C-01 | Parameters give observed order | 1 | Partially Supported | Minor | Medium |
| C-02 | Active modes | 1 | Supported | none | High |
| C-03 | Selective coupling | 1 | Supported | none | High |
| C-04 | Theory reproduces reversal | 2 | Supported | none | High |
| C-05 | Theory and peak energies | 2 | Contradicted | Major | High |
| C-06 | Theta dependence near 50 meV | 2 | Partially Supported | Major | High |
| C-07 | Energy and momentum dependence | 2 | Partially Supported | Major | High |
| C-08 | Phase shift mechanism | 2 | Supported | none | High |
| C-09 | Angular momentum transfer | 2 | Supported | none | Medium |
| C-10 | Handedness assignment | 2 | Partially Supported | Minor | Medium |
| D-01 | Observation of odd-parity chiral magnons | 2 | Supported | none | Medium |
| D-02 | Two counter-rotating bands | 2 | Supported | none | High |
| D-03 | Splitting above 10 meV | 2 | Partially Supported | Major | Medium |
| D-04 | Altermagnet splittings | 1 | Contradicted | Minor | Medium |
| D-05 | Scale set by exchange | 2 | Supported | none | Medium |
| D-06 | Nonreciprocal wavepacket | 2 | Partially Supported | Minor | Medium |
| E-01 | Previously unverified | 2 | Supported | none | Low |
| E-02 | Symmetry origin | 1 | Supported | none | High |
| E-03 | Universality for coplanar helimagnets | 2 | Supported | none | Medium |
| E-04 | Extension of scope | 2 | Partially Supported | Minor | High |
| E-05 | Controllable platform | 2 | Supported | none | Medium |
| E-06 | Data availability | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Biniskos et al., arXiv:2503.02533 | full_text | corrected |
| C-002 | Liu et al., arXiv:2408.16490 | full_text | confirmed |
| C-003 | Faure et al., arXiv:2509.07087 | full_text | confirmed |
| C-004 | Singh et al. (CrSb neutrons), arXiv:2511.16086 | full_text | confirmed |
| C-005 | Loire et al., arXiv:1010.2008 | full_text | confirmed |
| C-006 | Weber et al., arXiv:1906.00221 | full_text | confirmed |
| C-007 | Luo et al., arXiv:2510.05512 | full_text | confirmed |
| C-008 | Glasbrenner et al., arXiv:1408.4719 | full_text | confirmed |
| C-009 | Masuda et al., arXiv:2205.13112 | full_text | confirmed |
| C-010 | Furo et al., arXiv:2508.04388 | full_text | confirmed |
| C-011 | Hellenes et al., arXiv:2309.01607 | full_text | confirmed |
| C-012 | Udvardi et al., Phys. Rev. B 73, 104446 | metadata | unverified |
| C-013 | Herpin and Mériel, J. Phys. Radium 22, 337 | metadata | unverified |
| C-014 | Haverkort, arXiv:0911.0706 | full_text | confirmed |
| C-015 | Takegami et al., arXiv:2502.10809 | full_text | confirmed |

## Appendix C: Limits of this review

- Numbers read from the figures come from points and curves extracted from the PDF vector graphics, not from the authors' data files; error bars of the data were not used in the fits made here.
- Ref. [48] (searches: OpenAlex, arXiv title and author: none) and Ref. [31] (not searched further) were not opened.
- Other sources were read as arXiv versions, not the published ones, and only in the passages relevant to the claims.
- The data and code deposits could not be located.
- The absence of earlier observations (E-01) rests on a small number of searches.
- Background references were checked only as records, and many without identifiers were not checked.
