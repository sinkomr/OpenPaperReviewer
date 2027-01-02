# Review of "Chiral-helical junctions in screened graphene"

| | |
|---|---|
| Paper | arXiv:2512.13256, version v2 |
| Notices on the paper | none found (arXiv listing, https://arxiv.org/abs/2512.13256v2) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports low-field helical edge transport in monolayer graphene screened by a Bi2Se3 gate, uses top gates to make junctions between that phase and quantum Hall regions, and argues that contact doping is why some devices miss the quantized values. The central observation holds: two Hall bars show an end-to-end resistance of 3/2 h/e² at two temperatures, and gating the middle of a device raises the resistance in the expected direction. The quantitative claims built on this are weaker. The junction data in the two-terminal device fall below the range the paper's own model allows, and in the six-terminal device the prediction barely depends on the equilibration being tested. The contact model offered for the deviating devices cannot reach the measured adjacent-contact resistances. The most important reason for the reservations is that the models said to capture the data do not do so on the paper's own numbers.

**In plain language.** The team made graphene devices in which electricity should travel along the edges in two opposite-moving lanes, giving special fixed resistance values. Some measurements hit those values well. Where they do not, the explanation offered does not yet add up numerically. The broader statements, about the cause of the failures and readiness for superconducting devices, need more experiments.

## 2. What the paper establishes

- The device stack and planar contacts are documented by TEM and EELS (A-01), and hBN misalignment is used to avoid a moiré gap (A-07).
- A low-field conducting state at charge neutrality appears in Bi2Se3-screened devices; attributing it to screening agrees with published work (A-03).
- End-to-end resistance of 3/2 h/e² in two Hall bars, independent of temperature between 0.075 and 4.2 K (B-01, B-03, B-04), and a two-terminal device near 1/2 h/e² within its stated 8% (B-05).
- The bipolar quadrants of the junction map are offset, as a finite ν = 0 region under the gate would give (C-01); such a junction needs broken time-reversal symmetry (C-09).
- One multi-contact device clearly misses the counting values in both directions (D-02), which is a useful observation in itself.
- In tight-binding simulations, wider disordered contacts restore quantization, and removing contact disorder degrades it (E-01, E-04).
- The independent graphite-gate report cited in the closing note does report the helical phase (F-05).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The contact model does not reproduce the data it is said to explain (D-03, B-07)

The paper offers the model as a qualitative account (p. 5), and it does give the direction of both deviations; it does not give their size. With electrons fully transmitted, Eq. (14) puts an adjacent-contact pair among 12 contacts between 11/12 and 1 h/e², that is 23.7-25.8 kΩ. BK41 reads 26.8 kΩ in the text and about 27.5-28.8 kΩ in Fig. 4d. The two-segment value (36 kΩ) would need a hole transmission t = 0.59, which predicts 24.5 kΩ for one segment. In BK47, the SI says a model with contact-to-contact fluctuations explains the values, without showing it. In Eqs. (9)-(13) an adjacent-contact resistance cannot exceed h/e² for any set of per-contact transmissions, because the fully transmitted electron channel alone carries V/R_Q and the hole channel can only add current; the measured curve (expected 5/6 h/e²) is about 28-31 kΩ (Fig. S2c). The quoted range [3R_Q/4, R_Q] for the four-terminal curve also does not follow from the model, although the four-terminal data themselves are within what the model allows. Electron transmission below one, inter-edge backscattering or series resistance could close the gap; none is in the model. Bulk conduction could not. Resolving it needs a stated fit, per contact, to every configuration.

![Fig. 4d: back-gate cuts for the three contact pairs](figures/fig4d.png)

*All three neutrality peaks; the two adjacent-contact peaks (red, green) lie above the h/e² line, the model's upper limit for them. From Fig. 4d of Kousar et al., arXiv:2512.13256v2; cropped.*

#### I-2: Contact doping and contact width are not isolated as cause and cure (D-01, D-04, D-05, D-06)

The n-type doping at the contacts appears only in schematics; metal contacts can dope graphene with either sign [C-009], and a contact-specific resistance in this system had been raised before [C-004]. The width argument compares different samples: BK41 has a 3.7 nm spacer and 12 contacts, BK82 has 6.5 nm and 6, and BK47, whose side contacts are about 1.0-1.1 µm against BK82's 1.3 µm (Fig. S1) and so still much wider than BK41's, deviates by up to about 45% in side-contact configurations. The simulations show that wider disordered contacts equilibrate better but have no width sweep without doping. What stands is that doped, disordered, narrow contacts are a plausible mechanism, not a demonstrated generic one. A width series on one heterostructure, with the contact doping measured or tuned, would decide it.

#### I-3: The junction measurements are qualitative, not a quantitative confirmation (C-02, C-04, C-07, C-08)

In the six-terminal device (Fig. 3e) the values at ν_TG = ±2 (about 1.60 and 1.65 h/e²) are close to the predicted 1.62, but over the shaded ν = ±2 window the trace runs between 1.52 and 1.65, starting from 1.50. The review finds that the model gives 13/8 with full interface equilibration and 5/3 with none, so agreement at the few-per-cent level does not test equilibration. In the two-terminal device (Fig. S3d), where the two limits are 3/4 and 1 h/e², every curve lies at 0.56-0.69: below the model's range. The SI draws the 3/4 line and does not comment on the shortfall. The data support a gate response in the direction of partial backscattering of one channel; "quantitatively captured", "direct and definitive" and clean one-channel selectivity go further. The equilibration rule is also taken from work that found same-spin states not mixing along p-n interfaces [C-003] (C-05). Flat junction plateaus in a geometry that separates the limits, and non-local data, would settle it.

![Fig. S3d: two-terminal junction linecuts](figures/figS3d.png)

*The curves at ν_TG = ±2 sit well below the dashed 3/4 predictions, and near +10 about 0.8 against 0.97. From Fig. S3d of Kousar et al., arXiv:2512.13256v2; cropped and resized.*

#### I-4: "Robust and reproducible quantization" holds for a subset of configurations (B-06, F-01)

End-to-end plateaus reproduce in two Hall bars. Side-contact configurations of BK47 deviate by 20-45%, BK41 misses both of its values, many samples were moiré-gapped, and no device count or yield is given. The claim should be restricted to the configurations that quantize, with all measured configurations tabulated.

#### I-5: Compatibility with superconducting proximity is prospective (F-02)

No superconducting contact or measurement is reported, and the conclusion itself says contact doping is a significant obstacle for helical Josephson junctions. What is shown is a non-superconducting gate and an operating field near 1 T.

## 4. Minor and cosmetic points

- A-06: l_B < d_BN is not met at the transition. l_B = 25.7 nm/√(B/T) = 18 nm at 2 T, against 6.5 nm; equality needs about 16 T. The transition happens at l_B of about 3 d_BN.
- A-04: the cited calculation [C-006, preprint] concerns an antiferromagnet-Kekulé transition and is not an ab-initio demonstration of a screening-induced ferromagnet.
- A-02: linear, hysteresis-free gating is asserted without data.
- A-05: the charge-density-wave identity rests on STM of SrTiO3-screened samples.
- A-08: the BK41 spacer is 3.3 nm in the Fig. 4 caption and 3.7 nm in Table I; Methods gives 5-7 nm for bottom hBN.
- B-02: the 5/6 curve varies from about 21 to 29 kΩ; others agree closely.
- C-03: the ±6 shortfall may have causes other than N = 0/N = 1 partial equilibration.
- C-05: the borrowed mixing rule applies to unipolar regions in the source.
- C-06, C-11: the step in the two-terminal device is real; the bulk-leakage account is not tested.
- C-10: gate-defined helical/quantum-Hall junctions were studied in HgTe [C-007]; not cited.
- E-02, E-03: the w/l_B threshold does not transfer from a 100 T simulation; in Fig. S6b the long-path value does not move with width.
- F-03, F-04: implications stated without analysis.
- Wording: p. 5 cites SI Fig. S3 for the insulating device (it is S4); SI B writes BK87 for BK82; the SI site count does not match the stated rectangle.

## 6. References

Veyrat [C-001], Young [C-004], König [C-008], Domaretskiy [C-005] and Kane-Fisher [C-011] support their use. Coissard [C-002] supports the charge-density-wave statement in part (different substrate). Amet [C-003] supports the mixing rule in part (unipolar only). Wei [C-006], as read in preprint, does not support the ab-initio ferromagnet statement. Calvo [C-007] and Sanchez-Yamagishi [C-009] are uncited work brought in by the review. All were read as arXiv preprints.

## 7. Methods

- Devices and gating: structure well documented; no gate characterization or full dimensions.
- Transport: configuration and temperature checks are good; no circuit description, uncertainties or non-local test apart from one four-terminal curve. Flat 12.9 kΩ plateaus show small series resistance in BK41.
- Edge-network models: the arithmetic reproduces (13/8, 1.958, Eq. 14); their discriminating power and fit are the problem (I-1, I-3).
- Simulations: a useful disorder control; no zero-doping width sweep, parameter sensitivity or code.
- Sampling: no yield, selection rule, or data and code availability statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Per-contact fits (electron and hole transmission, any bulk term) to every configuration of BK41 and BK47.
2. Junction plateaus in a two-terminal or non-local geometry, against field and temperature.
3. A contact-width series on one heterostructure with contact doping measured or gate-tuned.
4. Non-local resistance in the Hall bars.
5. A table of all devices and configurations with uncertainties, including failures.
6. A superconductor-contacted device.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: Screening stabilizes the low-field phase | established |
| B-06: Robust, reproducible quantization | established in part |
| C-07: Direct and definitive evidence of helical edges | established in part |
| C-08: Gate-selective one-channel transmission/backscattering | established in part |
| C-09: Not available in TRS QSH systems | established |
| D-05: Contact doping as generic breakdown mechanism | established in part |
| D-06: Large contacts mitigate it | established in part |
| F-01: Platform with quantized, separable channels | established in part |
| F-02: Compatible with superconducting proximity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stack and planar contacts | 1 | Supported | none | High |
| A-02 | Linear, non-hysteretic gating | 1 | Unsupported | Minor | High |
| A-03 | Screening stabilizes the low-field phase | 2 | Supported | none | Medium |
| A-04 | Renormalization suppression supported by ab-initio work | 2 | Unsupported | Minor | High |
| A-05 | Transition to a charge-density-wave insulator | 2 | Partially Supported | Minor | High |
| A-06 | Transition where magnetic length falls below spacer | 2 | Contradicted | Minor | High |
| A-07 | Misalignment avoids the moiré gap | 1 | Supported | none | Medium |
| A-08 | Bottom hBN of the multi-contact device | 1 | Contradicted | Cosmetic | High |
| B-01 | Hall-bar plateau at 3/2 | 2 | Supported | none | High |
| B-02 | Other contact configurations | 2 | Partially Supported | Minor | High |
| B-03 | Temperature-independent, gapless edges | 1 | Supported | none | High |
| B-04 | Second Hall bar reproduces 3/2 | 2 | Supported | none | High |
| B-05 | Two-terminal device near 1/2 | 1 | Supported | none | Medium |
| B-06 | Robust and reproducible quantization | 2 | Partially Supported | Major | High |
| B-07 | Deviations explained by a contact model with fluctuations | 2 | Contradicted | Major | High |
| C-01 | Offset of bipolar quadrants | 2 | Supported | none | Medium |
| C-02 | Junction plateaus at ν_TG = ±2 | 2 | Partially Supported | Major | High |
| C-03 | Reduced values at ν_TG = ±6 | 2 | Partially Supported | Minor | Medium |
| C-04 | Backscattering quantitatively captured | 2 | Contradicted | Major | Medium |
| C-05 | Same-spin mixing taken from Amet et al. | 1 | Partially Supported | Minor | High |
| C-06 | Jump in the two-terminal device | 2 | Partially Supported | Minor | Medium |
| C-07 | Direct and definitive evidence of helical edges | 2 | Partially Supported | Major | High |
| C-08 | Selective transmission or backscattering of one channel | 2 | Partially Supported | Major | High |
| C-09 | Not available in time-reversal-symmetric QSH systems | 1 | Supported | none | High |
| C-10 | Previously inaccessible probe | 2 | Partially Supported | Minor | High |
| C-11 | Bulk leakage explains electron-hole asymmetry | 2 | Unsupported | Minor | Medium |
| D-01 | Contact n-doping blocks the hole-like channel | 2 | Unsupported | Major | Medium |
| D-02 | Multi-contact device misses the counting values | 2 | Supported | none | Medium |
| D-03 | Toy model consistent with the data | 2 | Partially Supported | Major | High |
| D-04 | Wider contacts account for the difference | 2 | Unsupported | Major | High |
| D-05 | Contact doping as generic breakdown mechanism | 3 | Partially Supported | Major | Medium |
| D-06 | Large contacts mitigate the breakdown | 2 | Partially Supported | Major | Medium |
| E-01 | Simulated resistance rises with contact width | 1 | Supported | none | Medium |
| E-02 | Experimental contacts wide enough | 2 | Unsupported | Minor | High |
| E-03 | Multi-terminal simulations capture the experiment | 2 | Partially Supported | Minor | High |
| E-04 | Contact disorder is key | 2 | Supported | none | Medium |
| F-01 | Platform with quantized, separable helical channels | 2 | Partially Supported | Major | High |
| F-02 | Compatible with superconducting proximity | 2 | Partially Supported | Major | High |
| F-03 | Prior measurements need re-evaluation | 2 | Unsupported | Minor | Medium |
| F-04 | Asymmetry suppresses local Andreev reflection | 2 | Unsupported | Minor | Medium |
| F-05 | Independent confirmation with graphite gate | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Veyrat et al., Helical quantum Hall phase in graphene on SrTiO3, Science 367, 781 (2020) | full_text | confirmed |
| C-002 | A. Coissard et al., Imaging tunable quantum Hall broken-symmetry orders in graphene, Nature 605, 51 (2022) | full_text | confirmed |
| C-003 | F. Amet et al., Selective Equilibration of Spin-Polarized Quantum Hall Edge States in Graphene, Phys. Rev. Lett. 112, 196601 (2014) | full_text | confirmed |
| C-004 | A. F. Young et al., Tunable symmetry breaking and helical edge transport in a graphene quantum spin Hall state, Nature 505, 528 (2014) | full_text | confirmed |
| C-005 | D. Domaretskiy et al., Proximity screening greatly enhances electronic quality of graphene, Nature 644, 646 (2025) | full_text | confirmed |
| C-006 | N. Wei et al., Landau-Level Mixing and SU(4) Symmetry Breaking in Graphene, Phys. Rev. Lett. 134, 046501 (2025) | full_text | confirmed |
| C-007 | M. R. Calvo et al., Interplay of chiral and helical states in a Quantum Spin Hall Insulator lateral junction, Phys. Rev. Lett. 119, 226401 (2017) | full_text | confirmed |
| C-008 | M. König et al., Quantum Spin Hall Insulator State in HgTe Quantum Wells, Science 318, 766 (2007) | full_text | confirmed |
| C-009 | J. D. Sanchez-Yamagishi et al., Helical edge states and fractional quantum Hall effect in a graphene electron-hole bilayer, Nature Nanotechnology 12, 118 (2017) | full_text | confirmed |
| C-010 | B. Özyilmaz et al., Electronic Transport and Quantum Hall Effect in Bipolar Graphene p-n-p Junctions, Phys. Rev. Lett. 99, 166804 (2007) | full_text | confirmed |
| C-011 | C. L. Kane and M. P. A. Fisher, Contacts and edge-state equilibration in the fractional quantum Hall effect, Phys. Rev. B 52, 17393 (1995) | full_text | confirmed |

## Appendix C: Limits of this review

- All outside sources were read as arXiv preprints; published versions were not opened. The A-04 finding on reference [17] rests on the preprint.
- No raw data or code were available; simulations were not rerun.
- Values read from figures carry the stated reading uncertainties, larger on logarithmic axes.
- The h/e² bound on an adjacent-contact pair follows from the paper's fully transmitted electron channel; the 0.75 R_Q bound on the four-terminal curve comes from numerical search only.
- The "detailed analysis" the SI defers to later publication was not available.
- Not every reference was read; background references were checked for record only.
