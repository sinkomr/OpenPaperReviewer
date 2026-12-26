# Review of "Impact of off-stoichiometry on magnetic damping in epitaxial Y3Fe5O12 films prepared by single-target sputtering"

| | |
|---|---|
| Paper | arXiv:2612.21347v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows YIG on GGG(111) from one stoichiometric target at seven Ar pressures and reports that below 1.5 Pa the films become Y-deficient, the out-of-plane spacing shrinks and the Gilbert damping rises. That central picture stands: damping goes from about 2e-4 to between 1.1e-3 and 1.9e-3, with two composition methods agreeing on the trend. The finer statements need narrowing. Below 1.5 Pa the damping and lattice spacing are monotonic in pressure but not in the plotted ICP composition; 2.02e-4 is the lowest single film, not a constant of the stoichiometric regime, and about 2.4 times the lowest single-target value in the cited work; and a one-film-per-pressure series cannot separate Y deficiency from other effects of low-pressure sputtering.

**In plain language.** The authors make thin magnetic-garnet films and change the gas pressure during deposition. Low pressure gives films with too little yttrium that lose magnetic energy faster. The overall result is convincing, but some exact numbers and comparisons are stated more strongly than the data allow.

## 2. What the paper establishes

- The films are coherent epitaxial garnet films with smooth surfaces (B-01, B-03, B-04, B-05).
- Lowering the Ar pressure below 1.5 Pa lowers Y/Fe to about 2.5 (B-06), seen by ICP-OES and, after a disclosed scaling, by XPS (B-09).
- Over the same range α rises several-fold and d111 falls (E-04, D-10), Meff falls by about 30% while Ms stays nearly constant (D-02, D-03, D-05), and the net anisotropy gains a perpendicular component without making the films perpendicularly magnetized (D-06, D-07).
- Near-stoichiometric films grown at 1.5 Pa or above have low damping, a usable growth window for this system (E-02, E-10).
- The Fe is mainly trivalent (C-01); the proposed defect explanations are worded as possibilities (B-11, E-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The dependence on composition is not monotonic as plotted (E-05)

The text says α decreases monotonically and √3 d111 increases as x goes from about 2.54 to 3.00. In Fig. 4 the film at x = 2.53 has α = 1.1e-3 and the film at x = 2.59 has 1.9e-3; d111 is also in reversed order. Both quantities are monotonic in Ar pressure below 1.5 Pa. The x error bars (about ±0.04) overlap, so the order in x is unresolved, not shown to be non-monotonic in truth. The authors can point to the text, which gives x = 2.54 to the 0.4 Pa film (Figs. 1e and 4 place it at 2.59, B-07), and to the scaled XPS values (2.44 at 0.4 Pa, 2.52 at 0.5 Pa): in that order the trend is monotonic. The two methods therefore disagree on the order, and the sentence's 'clearly' is not met. Repeating the composition measurement on the 0.4 and 0.5 Pa films would settle it.

![Damping against measured composition](figures/fig4b_alpha_vs_x.png)

*What to look at: the two leftmost red points. From Fig. 4b of Ueda et al., arXiv:2612.21347v1; cropped, otherwise unchanged.*

#### I-2: The 2.02e-4 value is one film at the low end of a spread (E-01, D-09)

In Fig. 3f the films at 1.5, 2.0, 2.5 and 3.0 Pa give 3.7±0.1, 2.1±0.7, 2.0±0.7 and 2.9±0.55 (1e-4). The 1.5 Pa film has x = 3.01. The text's inequality "1.5 < PAr" leaves it out of the regime, though the shading and Fig. 4 include it. For the 2.0 Pa film, a refit of the plotted linewidths gives (2.35±0.11)e-4 (D-04). The supported statement is that the best films near x = 3 reach about 2e-4, with a spread up to about 4e-4. Replicate films would settle the spread.

#### I-3: Y deficiency is not separated from other effects of pressure, and the thresholds rest on few films (E-08, E-09)

Ar pressure is the only variable, with one film per pressure. Thickness estimated from the fringes also differs between films, and low-pressure sputtering can change more than Y/Fe (stated here as general knowledge, not tested). The deficiency bands are drawn with no film between 1.3% and 9.9%. The plotted points match the stated factors roughly (3.3 at 9.9%, 9.2 at 13.8%), but each rests on one film, and the 15.7% film, just outside the 10-15% band, gives 5.5. A composition series at fixed pressure, with intermediate points, would settle both.

## 4. Minor and cosmetic points

- A-03: the cited sputtered films span 8.6e-5 to about 1e-3, wider than one order of 1e-4.
- D-11: 'comparable to the lowest value ever reported using single sputtering target' holds only as same order of magnitude. Ref. 8 reports (8.58±0.21)e-5 [C-001, abstract], 2.4 times lower; Ref. 9 reports (9.1±0.6)e-4 [C-002], 4.5 times higher. The abstract's weaker wording is supported (E-02).
- D-13: the strain in Ref. 40 is not comparable to that here, though the expectation drawn from it still holds.
- A-05: Ref. 5 shows the 40 μm transport, not magnon-based computation.
- B-02: fringe periods give about 51 to 68 nm, not uniformly 50 nm.
- B-08: with aYIG = 1.2376 nm and GGG 1.2383 nm the films are in slight tension relative to bulk, and the dashed "bulk" lines in Fig. 1d sit at 1.2393 and 1.2386 nm.
- D-12: Ref. 40 (preprint) states 0.72% strain on Y3Sc2Ga3O12, not 0.3%, and shows no GGG film; see D-13.
- D-04: stated α errors (±0.69, ±1.20) do not follow from the scatter in Fig. 3d.
- D-08: linearity limits two-magnon scattering only under a model; up to about a quarter of the 0.4 Pa slope is allowed by the review's Arias-Mills estimate.
- C-03: the abstract's Fe3+ statement should read "predominantly", as the body does.
- D-01: no magnetization loops are shown.
- B-10: the oxygen-deficiency statement from Ref. 26 could not be checked.
- E-03, E-06: the comparison with co-sputtering rests on Ref. 41, of which only the abstract was reached; it does not mention co-sputtering, and this work has no film between x = 2.70 and 2.96, where Ref. 41's deficient films lie.
- Cosmetic: Ref. 6 is printed with the title of Ref. 5 (its record is "Long-range pure magnon spin diffusion observed in a nonlocal spin-Seebeck geometry"); Fig. 2 axes read "Biding energy".

## 6. References

Refs. 15 and 38 support their use. Ref. 8 supports the "lowest value" comparison only as to order of magnitude, and Ref. 9 does not support it. Ref. 6 carries the wrong title [C-015]. Ref. 40, read as a preprint, does not support the strain figures. Ref. 41 could not be judged. Ref. 26 was not reached.

## 7. Methods

Diffraction, reciprocal-space mapping, a two-method composition trend and 20-frequency FMR fits are sound bases for the main trend. The gaps are one film per condition, no per-film thickness, unexplained uncertainties on x and α, no two-magnon test beyond linearity, and an unstated reference lattice constant for strain.

## 8. What would settle the open questions

No Critical findings. In order of weight:

1. A composition series at fixed Ar pressure, or oxygen and depth-profile data (I-3).
2. Repeat growths, including films between 2% and 10% deficiency (I-2, I-3).
3. Repeat composition measurement of the 0.4 and 0.5 Pa films with an uncertainty budget (I-1).
4. A table per film of pressure, thickness, x, d111, Ms, Meff, α and ΔB0, with the linewidth data.
5. Out-of-plane FMR on the deficient films.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: x tuned from 3.00 to 2.54 by Ar pressure | established |
| E-01: α ≈ 2.02e-4 at stoichiometry | established in part |
| E-02: comparable to single-target values | established |
| E-04: α rises and d111 falls as x decreases | established |
| E-05: the dependence on x is monotonic | established in part |
| E-08: off-stoichiometry plays a significant role | established in part |
| E-09: deficiency thresholds for film quality | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Y3Fe5O12 (YIG) has an extremely low Gilbert magnetic damping… | 1 | Supported | — | Medium |
| A-02 | One of the established ways to fabricate epitaxial YIG… | 1 | Supported | — | High |
| A-03 | the out-of-plane lattice spacings are not consistent and the… | 1 | Partially Supported | Minor | Medium |
| A-04 | The YIG films easily crystallize even when the Y… | 1 | Supported | — | Medium |
| A-05 | intriguing magnon spintronic device operations, such as magnon-based computation… | 1 | Partially Supported | Cosmetic | Medium |
| B-01 | As PAr decreases, the diffraction peak of YIG(444) shifts… | 1 | Supported | — | High |
| B-02 | The oscillation indicates flat surface and provides their thickness… | 1 | Partially Supported | Minor | Medium |
| B-03 | all the diffraction data illustrate that the YIG film… | 1 | Supported | — | High |
| B-04 | atomic force micrographs for PAr = 3.0 and 0.4… | 1 | Supported | — | Medium |
| B-05 | In the high PAr regime of 1.5 < PAr… | 1 | Supported | — | High |
| B-06 | By varying the Ar pressure during sputtering, we tune… | 2 | Supported | — | Medium |
| B-07 | Below PAr = 1.5 Pa, x decreases down to… | 1 | Contradicted | Minor | High |
| B-08 | the YIG films in the stoichiometric regime are under… | 1 | Contradicted | Minor | High |
| B-09 | The XPS-derived values of x range from 3.39 to… | 1 | Supported | — | High |
| B-10 | thermogravimetric measurements of bulk YIG have shown that oxygen… | 1 | Cannot Evaluate | Minor | Low |
| B-11 | Alternatively, Fe-on-Y antisite defects, which do not require oxygen… | 2 | Supported | — | Medium |
| C-01 | These results provide evidence that Fe is predominantly in… | 1 | Supported | — | Medium |
| C-02 | the Y 3d spectra for all the films have… | 1 | Supported | — | Low |
| C-03 | while all the films retain the valence state of… | 1 | Partially Supported | Minor | Medium |
| D-01 | The Ms was measured by MPMS at 300 K,… | 1 | Cannot Evaluate | Minor | Medium |
| D-02 | Ms remains nearly constant with PAr | 1 | Supported | — | Medium |
| D-03 | We find the Meff = 164.1 ± 0.2 mT… | 1 | Supported | — | Medium |
| D-04 | The slope yields α = (2.12 ± 0.69) ×… | 2 | Partially Supported | Minor | Medium |
| D-05 | it is comparable to Ms in the stoichiometric regime… | 1 | Supported | — | High |
| D-06 | The condition Meff < Ms for PAr < 1.5… | 2 | Supported | — | Medium |
| D-07 | The tensile strain in the off-stoichiometric regime examined in… | 2 | Supported | — | Medium |
| D-08 | The nearly linear dependence of ΔB on f in… | 2 | Partially Supported | Minor | Medium |
| D-09 | The almost constant value of α ~ 2.02 ×… | 2 | Partially Supported | Major | Medium |
| D-10 | in the off-stoichiometry regime, a tenfold increase of α… | 2 | Supported | — | High |
| D-11 | The almost constant value of α ~ 2.02 ×… | 2 | Partially Supported | Minor | Medium |
| D-12 | Previous study has shown that α is little affected… | 2 | Contradicted | Minor | Medium |
| D-13 | By considering that the strain magnitude is comparable to… | 2 | Partially Supported | Minor | Low |
| E-01 | At the stoichiometric composition, the damping constant is approximately… | 2 | Partially Supported | Major | Medium |
| E-02 | comparable to values reported for films prepared by a… | 2 | Supported | — | Medium |
| E-03 | lower than those reported using co-sputtering methods | 2 | Cannot Evaluate | Minor | Medium |
| E-04 | We also clearly observe an increase in the damping… | 2 | Supported | — | High |
| E-05 | Our single-target films clearly show a monotonic decrease of… | 2 | Partially Supported | Major | Medium |
| E-06 | the α values of our off-stoichiometric films were substantially… | 2 | Cannot Evaluate | Minor | Medium |
| E-07 | the observed increase in α may reflect enhanced Gilbert… | 2 | Supported | — | Low |
| E-08 | These findings highlight a significant role of off-stoichiometry in… | 2 | Partially Supported | Major | Medium |
| E-09 | For relative Y deficiencies up to 10%, α remains… | 2 | Partially Supported | Major | Medium |
| E-10 | Our results provide a guideline for fabrication of highly… | 1 | Supported | — | Medium |
| E-11 | Such low α-YIG films have also enabled quantitative imaging… | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Chang et al., doi:10.1109/LMAG.2014.2350958 | abstract | confirmed |
| C-002 | H. L. Wang et al., doi:10.1103/PhysRevLett.112.197201 | full_text | confirmed |
| C-003 | J. Lustikova et al., doi:10.1063/1.4898161 | full_text | confirmed |
| C-004 | T. Liu et al., doi:10.1063/1.4852135 | abstract | confirmed |
| C-005 | S. Guo et al., doi:10.1021/acs.nanolett.3c00959 | full_text | confirmed |
| C-006 | C. L. Jermain et al., arXiv:1612.01954 | full_text | corrected |
| C-007 | J. C. Gallagher et al., doi:10.1063/1.4961371 | full_text | confirmed |
| C-008 | S. Tan et al., doi:10.1063/5.0021862 | abstract | confirmed |
| C-009 | Q. Liu et al., doi:10.1103/PhysRevB.101.174431 | full_text | confirmed |
| C-010 | J. Santiso et al., doi:10.1002/cnma.202200495 | abstract | confirmed |
| C-011 | T. Su et al., doi:10.1103/PhysRevMaterials.5.094403 | abstract | confirmed |
| C-012 | L. J. Cornelissen et al., doi:10.1038/nphys3465 | full_text | confirmed |
| C-013 | Y. Xie et al., doi:10.1063/5.0202639 | abstract | confirmed |
| C-014 | K. Ogawa et al., doi:10.1103/PhysRevApplied.23.054001 | full_text | confirmed |
| C-015 | B. L. Giles et al., doi:10.1103/PhysRevB.92.224415 | abstract | confirmed |

## Appendix C: Limits of this review

- Refs. 6, 8, 12, 15, 16, 17 and 41 were read as abstracts only; Ref. 43 was not opened; Ref. 26 was not reached. Publisher and some repository hosts refused or are outside this session's network settings.
- Refs. 9, 10, 38, 40, 42 and 5 were read as preprints, Ref. 11 as an accepted manuscript. D-12 rests on a preprint.
- Background references without identifiers were not checked.
- Values from figures were read or digitized from the raster images in the PDF; the raw data are not available.
- The thickness estimates assume Cu Kα1 radiation. The two-magnon estimate assumes one model form.
- No supplementary material exists for this version.
