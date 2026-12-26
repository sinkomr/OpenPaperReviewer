# Review of "Dependence of characteristics of alloyed nanocrystalline Cu films on the choice of alloying metal (Zr, Ta, W)"

| | |
|---|---|
| Paper | arXiv:2612.14739v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper sputters Cu films with small additions of Zr, Ta or W under common conditions and compares XRD grain size, lattice parameter, TEM, hardness and resistivity, with DFT and MD support. The central comparison holds: over the range they share, hardness follows about the same curve of grain size for all three metals, Zr refines grains most per atom percent, and Cu-Zr pays the least resistivity. The headline numbers do not hold for all three metals. Only Cu-Ta reaches 22 nm; Cu-W stops at 48 nm and 3.6 GPa; the resistivity factor of 17 for Cu-W is a fit extrapolated to a size no Cu-W film has (measured: about 13 at 48 nm). The deposited data also undo the lattice-parameter argument for Ta, and the location of solute (Zr at boundaries, W in particles) is largely inferred.

**In plain language.** Adding a little of another metal makes copper harder by making its crystal grains smaller, at the price of worse electrical conduction. The paper's comparison of three added metals is useful and mostly sound. Some summary numbers, though, were reached by only one of the three, and one was calculated from a fitted curve rather than measured.

## 2. What the paper establishes

- Three film series made and measured the same way, with plotted data deposited openly (A-01, F-01, F-02).
- Grain size falls with solute content, fastest for Zr, then Ta, then W (C-02; C-01 as XRD domain sizes).
- Within about 0.2 to 0.3 GPa one hardness-grain size curve serves all three metals over their common range, with Cu-Zr slightly higher (E-01, E-03).
- At equal size the resistivities differ strongly, so boundary scattering is not the only source (E-07).
- Ta particles are seen at 5 % Ta (B-02).
- DFT lattice parameters are insensitive to solute arrangement; Cu-Zr follows volume averaging and lies on the measured values to about 1 % Zr (D-01 to D-04).
- MD growth shows no Zr clustering and clustering of Ta and W; a check of the deposited coordinates agrees (B-03, Methods).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The headline size, hardness and resistivity numbers do not apply to all three metals (E-05, E-06)

The abstract says d went from 221 to 22 nm and hardness from 2.5 to 4.2 GPa "independently of the alloying metal", at 5 to 17 times the resistivity. The deposited values, and Figs. 3 and 5a, give smallest sizes of 22 nm (Ta), 35 nm (Zr) and 48 nm (W), and largest hardness of 4.25, 4.13 and 3.65 GPa [C-012]. The factors 5, 11, 17 are quadratic fits evaluated at 22 nm (p. 10). Measured values are:

| Film series | Size | Hardness | Resistivity / pure Cu |
|---|---|---|---|
| Cu-Zr | 35 to 37 nm | 4.0 to 4.1 GPa | 4.1 to 5.5 |
| Cu-Ta | 22 nm | 4.16 GPa | 11.2 |
| Cu-W | 48 to 50 nm | 3.6 GPa | 13.3 to 13.5 |

The two Cu-W resistivities in the last row lie above the top of Fig. 5b's axis and cannot be seen there. What stands: hardness near 4.1 GPa with Zr or Ta, at about 5 and 11 times the resistivity; Cu-W reaches less hardness at higher cost. This would be resolved by restating the range per metal, or by Cu-W films that reach it.

#### I-2: The Ta and W lattice parameters are not steeper than calculated (D-05, D-06)

Page 8 says the measured Ta and W trends are steeper than the all-substitutional calculation and concludes that other defects dominate. Fig. 4a ends at 3 %. The deposited values at 4.1, 5 and 6 % Ta lie 0.005, 0.012 and 0.016 Å below the calculated line (errors 0.004 to 0.005 Å); Cu-W at 3.9 and 4.9 % lies on it [C-012]. Below 3 % most Ta and W points do sit up to 0.003 Å above their lines, as Fig. 4a shows, but by at most about 1.3 error bars each, and the excess does not grow with content: the Ta slope is shallower than calculated even in that range. A small shared offset cannot be excluded, but it does not show that another defect dominates, and the Ar explanation (D-07, minor) loses most of its motive. Showing all contents in Fig. 4a and describing the stress correction (A-03) would settle it.

#### I-3: Solute location is inferred more than observed (B-04, B-05, C-03)

For Zr, no map or boundary image shows segregation. The paper's ref. [34] concluded from the same kind of films and simulations that much of the Zr up to 3 % is in solid solution and that refinement follows from slower growth rather than segregation [C-001]; page 6 attributes the steep refinement to segregation, although page 8 adds that slower growth of the solid solution matters, "perhaps even more" (C-03, minor). MD is shown from 5 % Zr, above the films' 2.3 %. For W, no TEM or XRD evidence of W particles is given; the claim rests on MD with a general-purpose potential. For Ta, particles are clear at 5 %, but an earlier preprint by the same group reports, besides particles from 2.2 % Ta, a supersaturated solid solution with boundary enrichment across the series [C-002, abstract]. What stands: Zr largely dissolved (the rest unlocated); Ta particles at higher content; W location unknown. Atom probe or STEM-EDS on one film of each system would resolve it.

## 4. Minor and cosmetic points

- A-02: the Cu-W potential [43] comes from a multilayer study and a general mixing-rule set; it is not shown to be fitted to Cu-W.
- A-03: how the "stress-free" lattice parameter was obtained is not stated.
- A-04 (contradicted): page 2 calls the Cu-W mixing enthalpy slightly positive and Cu-Ta large positive. Sources opened here give Ta-Cu +2 and W-Cu +22 kJ/mol [C-009], with other Cu-Ta values of +2 [C-013] and +12 [C-010]. The cited table [32] could not be opened. The conclusions use only the signs, which are right.
- B-01: one bright-field image cannot exclude nanometre Zr clusters.
- C-03: that Zr refines most per atom percent is shown; that segregation is the reason is not.
- C-04 (contradicted): with the order above, refinement effectiveness (Zr, Ta, W) does follow mixing enthalpy, the opposite of the statement on page 6. No conclusion repeats that statement.
- C-05: the melting-point correlation is three confounded points.
- E-02: one Hall-Petch line through all data (H = 1.78 + 12.7 d^-1/2) fits as well as the three-parameter quadratic.
- E-04: the Zr hardness offset (0.31 ± 0.27 GPa in intercept against Ta) does not isolate solid-solution hardening.
- E-08 (cosmetic): item (i) on p. 10 names W where Zr is meant.
- E-09: "many small nanoparticles" of W were not observed.
- Note on E-01: the quoted fit and r² = 0.90 are reproduced only when the single pure-Cu film is counted three times (counted once, r² = 0.88); the quadratic turns upward near 190 nm.

## 6. References

[34] supports the simulations and solid solution but not segregation-driven refinement. The abstracts of [31] and [10] partly support and partly qualify the location claims. [32] could not be opened beyond its abstract, so the cited support for the mixing-enthalpy order was not checked; [33]'s main text gives no values for these pairs. [43] was read as an abstract only. [45] shows the same potential used for Cu-Zr-W, not a test of dilute Cu-W. All checked bibliographic records match, apart from a year difference for [28], whose entry gives no year, and [51], which is not in the DOI registry queried but resolves at Zenodo.

## 7. Methods

Sound: one deposition system for all series; WDS with standards; at least 20 indents at shallow depth; DFT with several arrangements; stated MD time-scale limit; open deposit. Gaps: no uncertainty on grain size and a Scherrer value at 221 nm that is likely poorly determined [C-011]; lattice-parameter procedure not given; no solute mapping and no Cu-W microscopy; one film per composition; fits used beyond their data.

## 8. What would settle the open questions

1. Restate sizes, hardness and resistivity factors from measured films, per metal (I-1).
2. Redraw Fig. 4a to 6 % and state the XRD stress procedure (I-2).
3. STEM-EDS or atom probe on one film of each system, including Cu-W (I-3).
4. Quote the mixing enthalpies and their source (A-04, C-04).
5. Grain sizes by TEM or EBSD, or multi-reflection XRD analysis; hardness error bars in Fig. 5.

No finding is Critical. Items 1 to 3 address the Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: grain size at 1 % solute | established |
| E-01: common hardness-size relation | established |
| E-05: 221 to 22 nm, 4.2 GPa, any metal | established in part |
| E-06: resistivity factors 5, 11, 17 | established in part |
| B-04: Zr segregation and solid solution | established in part |
| B-05: Ta and W nanoparticles | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | co-sputtering | 1 | Supported | none | High |
| A-02 | potentials fitted per binary | 1 | Partially Supported | Minor | Medium |
| A-03 | stress-free lattice parameters | 1 | Cannot Evaluate | Minor | High |
| A-04 | Cu-Ta has larger Hmix than Cu-W | 1 | Contradicted | Minor | Medium |
| B-01 | no Zr nanoparticles | 1 | Partially Supported | Minor | Medium |
| B-02 | Ta particles at 5 % | 1 | Supported | none | Medium |
| B-03 | MD: Zr dispersed, surface-enriched | 1 | Supported | none | Medium |
| B-04 | Zr: boundary segregation and solution | 2 | Partially Supported | Major | Medium |
| B-05 | Ta, W nanoparticles | 2 | Partially Supported | Major | High |
| C-01 | d 221 to 22 nm | 1 | Supported | none | Medium |
| C-02 | d at 1 % solute | 1 | Supported | none | High |
| C-03 | segregation causes Zr refinement | 2 | Partially Supported | Minor | Medium |
| C-04 | refinement not tied to Hmix | 2 | Contradicted | Minor | Medium |
| C-05 | refinement vs melting point | 2 | Partially Supported | Minor | High |
| D-01 | DFT insensitive to arrangement | 1 | Supported | none | High |
| D-02 | Zr follows volume average | 1 | Supported | none | High |
| D-03 | Ta, W DFT above averages | 1 | Supported | none | High |
| D-04 | Cu-Zr lattice trend | 1 | Supported | none | High |
| D-05 | Ta, W a(x) steeper than DFT | 2 | Contradicted | Major | High |
| D-06 | substitutional Ta, W not main defect | 2 | Unsupported | Major | Medium |
| D-07 | Ar-induced defects | 2 | Unsupported | Minor | High |
| E-01 | common H(d) | 2 | Supported | none | Medium |
| E-02 | quadratic better than Hall-Petch | 1 | Unsupported | Minor | High |
| E-03 | Cu-Zr slightly harder | 1 | Supported | none | High |
| E-04 | Zr solid-solution hardening | 2 | Unsupported | Minor | Medium |
| E-05 | 221 to 22 nm, 4.2 GPa, any metal | 2 | Partially Supported | Major | High |
| E-06 | resistivity x5, x11, x17 | 2 | Partially Supported | Major | High |
| E-07 | resistivity not only boundaries | 1 | Supported | none | High |
| E-08 | W named for cheapest case | 1 | Contradicted | Cosmetic | High |
| E-09 | many W nanoparticles | 2 | Unsupported | Minor | High |
| F-01 | more general than single-metal work | 1 | Supported | none | Medium |
| F-02 | data openly available | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Houska, M. Zhadko, R. Cerstvy, D. Thakur, P. Zeman, Role of Zr in Cu-rich single-phase and nanocomposite Cu-Zr: Molecular dynamics and experimental study, Comp. Mater. Sci. 247, 113548 (2025) | full_text | confirmed |
| C-002 | M. Zhadko, A. Benediktova, R. Cerstvy, J. Houska, J. Minar, P. Baroch, P. Zeman, On the tailoring of nanostructure and properties of Cu-based films via Ta alloying, preprint SSRN (2026) | abstract | confirmed |
| C-003 | M. Zhadko et al., Unveiling effects of Zr alloying on structure and properties of nanocrystalline Cu-Zr films, Mater. Design 253, 113949 (2025) | abstract | confirmed |
| C-004 | R.F. Zhang et al., An informatics guided classification of miscible and immiscible binary alloy systems, Sci. Rep. 7, 9577 (2017) | full_text | confirmed |
| C-005 | M.A. Atwater, K.A. Darling, A visual library of stability in binary metallic systems: the stabilization of nanocrystalline grain size by solute addition: Part 1 (2012) | abstract | confirmed |
| C-006 | X.W. Zhou, R.A. Johnson, H.N.G. Wadley, Misfit-energy-increasing dislocations in vapor-deposited CoFe/NiFe multilayers, Phys. Rev. B 69, 144113 (2004) | abstract | confirmed |
| C-007 | E.J. Weiss, L. Ward, C. Oberdorfer et al., Rapid Production of Accurate Embedded-Atom Method Potentials for Metal Alloys, arXiv:2208.02223 (2022) | full_text | confirmed |
| C-008 | H. Ataalite, J. Houska, D. Thakur, M. Cervena, P. Zeman, Effect of W in Cu-Zr-W thin films: Molecular dynamics simulations and experimental verification, Phys. Rev. Mater. 10, 043402 (2026) | full_text | confirmed |
| C-009 | Yongxin Zhang, Weihan Zhang, Luneng Zhao et al., Understanding the atomically precise evolution of the miscibility of newly prepared face-centered cubic W-Cu nanoalloys and its asymmetry, arXiv:2508.21317 (2025) | full_text | confirmed |
| C-010 | Daniel Karpinski, Tomas Polcar, Andrey Bondarev, Exploring nanoscale metallic multilayer Ta/Cu films: Structure and some insights on deformation and strengthening mechanisms, arXiv:2508.18928 (2025) | full_text | confirmed |
| C-011 | A.P. Miranda, J.M. Sasaki, The limit of application of the Scherrer equation, Acta Cryst. A 74, 54 (2018) | abstract | confirmed |
| C-012 | J. Houska, M. Zhadko, R. Čerstvý, P. Zeman, Dataset for publication Dependence of characteristics of alloyed nanocrystalline Cu films on the choice of alloying metal (Zr, Ta, W), Zenodo (2026) | full_text | confirmed |
| C-013 | R. Das, P.K. Dubey, R.B. de Oliveira et al., Nano-size fragmentation of Tantalum in Copper composite using additive manufacturing, arXiv:2502.04373 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- [10], [31], [32], [43] were read only as abstracts; publisher, SSRN and DTIC copies were refused or blocked, and no other open copy was found.
- [34] and [45] were read as arXiv versions. Supplement of [33] not opened. [41], [42], [46], [47], [8], [50] were not opened beyond their records.
- XRD patterns are not available, so grain sizes and lattice parameters could not be re-derived. The beta-Ta indexing was not re-derived.
- The MD check was a simple neighbour count, not a boundary-resolved analysis.
- Whether the Cu-Zr and Cu-Ta data points are those of [10] and [31] could not be determined.
