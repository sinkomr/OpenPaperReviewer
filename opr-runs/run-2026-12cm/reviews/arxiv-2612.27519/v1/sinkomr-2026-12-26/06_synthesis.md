# Review of "Electron localization and near-infrared absorption in WO3-x thin films"

| | |
|---|---|
| Paper | arXiv:2612.27519 v1 |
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

The paper studies seven WO3-x films with XRD, W L3 XAS and RIXS, and NIR optics, decomposes the RIXS maps into WO2, WO3 and one free component, and models the absorption of the amorphous films with three pairwise terms. The RIXS observations and the need for a third spectral component hold up: an independent re-fit of maps recovered from the figures gives the printed R2 values and weights. The quantitative interpretation built on them is weaker than stated. The XAS valence scale is pinned by assigning V-650 the valence 4, although that film shows a second phase in XRD and 36% WO3-like weight, and the reported XAS-RIXS agreement depends on that choice; the reference spectra that the paper says support it are not shown. The absorption model fits three coefficient spectra to four films, so its success is mostly built into the fit; the need for a W4+/W6+ term holds only as a statement about that model.

**In plain language.** The authors heated thin tungsten oxide films in different gases and measured how their electrons behave and how much infrared light they absorb. The measurements clearly show that films which have lost more oxygen behave differently and absorb more. How many tungsten atoms are in each charge state, and which electron jumps cause the absorption, is much less certain than the paper's numbers suggest.

## 2. What the paper establishes

- The treatments give amorphous and crystalline films (A-01), with a clear range of XAS edge positions (B-01).
- W L3 RIXS separates a low-loss d-d region from charge transfer (C-01); it is strong in reduced amorphous films and nearly absent in A-300, A-400 and N-650 (C-02 to C-05, F-04).
- Within the pair model, a W4+/W6+ term is needed for A-300 (E-06), and the absorption correlates with reduced-tungsten weight, supporting an association with intervalence transfer (F-02); neither identifies the microscopic transition.
- Two references do not reproduce the reduced amorphous films; one extra component does (D-01, D-02, D-04). Its W5+ label is offered as tentative (D-03).
- Absorption is highest for V-650 and lowest for the two oxidized crystalline films (E-01); among amorphous films it follows the d-d intensity (E-03); the fitted coefficients are ordered c45 > c56 > c46 (E-05); the model's failures on polycrystalline films are reported openly (E-09, E-10).
- Cited statements checked at abstract level agree with their sources (G-01, G-03).

## 3. Main problems

### 3.1 Critical

None. Each headline claim that fails as written survives in a narrower form.

### 3.2 Major

#### I-1: The valence scale rests on assigning V-650 the valence 4 (B-02, B-03, D-06)

Eq. 9 scales edge shifts between A-400 = 6 and V-650 = 4. V-650 is called monoclinic WO2 "Based primarily on XRD", but its pattern in Fig. 1 has a reflection near 23.1° that the WO2 pattern lacks and the WO3 pattern has, and its own decomposition gives 36% WO3-like weight (v_RIXS = 4.73). The paper's support is that A-400 and V-650 are separated by the same 1.3 eV as the WO3 and WO2 powders; those spectra are not shown, so this cannot be checked. If it is right, V-650's edge is at the WO2 position. As a test of sensitivity, with V-650 anchored at 4.73 instead, v_XAS - v_RIXS for the amorphous films changes from at most 0.15 to as much as 0.48 (As-dep). The ordering of the films is unaffected. Resolve with an independent oxygen content for V-650 and standards measured in the same way.

#### I-2: Reading the weights as populations, and the polycrystalline differences as delocalization (D-05, D-07)

The paper states that the populations assume similar L3 RIXS cross-sections, which unit-mean normalization cannot test. Beyond that stated limit, the W4+ reference is WO2, which is metallic with W-W dimers [C-004]; and no W5+ standard exists. A-300 comes out as W4+ plus W6+ with no W5+. Raman work on other sputtered films found mainly W4+ and W6+ as deposited [C-003], unlike the 94% W5+-like found here. For the polycrystalline films, delocalization is offered for v_RIXS exceeding v_XAS, but V-650 has the strongest d-d signal of all films (it is below the WO2 powder, which its 36% WO3-like weight would also explain), and its difference depends on the assigned anchor (I-1). For N-650 it remains one possibility.

#### I-3: The pair model is close to a parametrization of four spectra (E-04)

With the printed weights, As-dep, N-400 and A-300 each have only one non-zero product in Eq. 11:

| Film | f4 f5 | f5 f6 | f4 f6 |
|---|---|---|---|
| V-400 | 0.067 | 0.031 | 0.003 |
| As-dep | 0.056 | 0 | 0 |
| N-400 | 0 | 0.128 | 0 |
| A-300 | 0 | 0 | 0.109 |

Three coefficients per photon energy on four films leave one spare degree of freedom. The c46 term is A-300's spectrum divided by 0.109, so A-300 is matched by construction, and the "required" W4+/W6+ contribution is a property of the product form plus A-300's weights (12.5% W4+; 9% in an unweighted re-fit). The trend itself does not need the model: a one-coefficient d-count description gives 8.9, 9.1, 7.3 and 2.1 against measured 10.3, 8.1, 6.6 and 2.9×10^4 cm^-1 at 1.2 eV (V-400, As-dep, N-400, A-300). The pair model fits better, with three coefficients. The paper words the requirement as holding "Within this model", and as such it stands (E-06); what is missing is a test of the model among the amorphous films. Resolve with more amorphous films than coefficients and held-out predictions.

#### I-4: Whether N-650 shows an effect of structural order (F-01)

That N-650 is still oxygen deficient rests on a 0.39 eV edge shift through Eq. 9, with no uncertainty. The shift is measured against A-400, also polycrystalline, which counts in the paper's favour. But N-650's main XRD lines (WO3) and its 100% WO3-like RIXS are also what a film re-oxidized during the N2 anneal would give, and the structural-order conclusion rests on this film. Resolve with oxygen content and conductivity of N-650.

## 4. Minor and cosmetic points

- V-650 has a reflection near 23.1° that WO2 does not explain, so its phase description needs a second phase (A-03; the effect on the anchor is I-1).
- IVCT is not separated from vacancy-related excitations, which have been proposed for one NIR band in nanocrystalline WO3-x [C-005]; a temperature or line-shape study would test this (F-02).
- The W4+/W6+ requirement rests on A-300 alone, matched by construction, with weights carrying no uncertainty (E-06).
- N-650 has reflections near 20.8°, 21.8° and 30.8° not explained by the WO3 pattern (A-02).
- Eq. 5 neglects interference; A-400 goes slightly negative near 0.52 eV; SiO2 film thicknesses are not given (E-02).
- "Closely reproduces … three samples" includes N-400, matched by construction (E-07).
- The relaxed fit that improves V-400 and As-dep is not shown (E-08).
- The free-carrier explanation for V-650 is untested; its spectrum does not rise toward low energy as a simple Drude tail would (E-11).
- The XPS comparison gives no numbers, and its sources could not be opened (D-08). The peak energies quoted from [20] could not be checked (G-02).
- The novelty sentence in §I is broader on its own than its context (F-03).
- Reference [38] lists its authors wrongly: the record has G. Leftheriotis, S. Papaefthimiou, P. Yianoulis and A. Siokou [C-007].
- No uncertainties are given on any fitted or derived quantity [C-010].

## 6. References

[18] supports its use (abstract). [19] supports the corner-sharing statement (abstract); its ranking of channels differs from the paper's fitted coefficients. [20] supports the three-transition description; the energies could not be checked. [37] and [38] could not be read. WO2's metallic character comes from a preprint the paper does not cite [C-004].

## 7. Methods

Sound: a reference-constrained decomposition whose numbers can be reproduced; a test of fitted coefficients on films left out of the fit; deposit of the ID20 data. Gaps: assigned XAS anchors (Topic 2), no independent composition or full phase identification (Topic 1), an interpretive step from spectral weights to populations (Topic 3), a nearly saturated optical model (Topic 4), and no uncertainties (Topic 5).

## 8. What would settle the open questions

1. Independent O/W on every film (RBS/ERDA or depth-profiled XPS): tests I-1, I-2 and I-4. (There are no Critical findings; with item 2 this is the smallest set for the Major ones.)
2. More amorphous films than model coefficients, with predictions for held-out films: tests I-3.
3. WO2 and WO3 XAS standards shown, measured like the films.
4. Conductivity of N-650 and V-650.
5. Phase identification of N-650 and V-650.
6. Uncertainties on weights, edge energies and coefficients.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: d-d and charge-transfer features resolved | established |
| D-02: a third component is needed | established |
| D-06: v_RIXS agrees with XAS for amorphous films | established in part |
| D-07: polycrystalline differences suggest delocalization | established in part |
| E-04: IVCT model captures NIR trends | established in part |
| E-06: W4+/W6+ term required (within the model) | established |
| F-01: stoichiometry and order both affect localization | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No sharp reflections are visible in the four traces. | 1 | Supported |  | High |
| A-02 | N-650 has reflections near 20.8°, 21.8° and 30.8° where the WO3 stick pattern has no strong line. | 1 | Partially Supported | Minor | Medium |
| A-03 | V-650 has a reflection near 23.1°, absent from the WO2 pattern and coincident with a strong WO3 line. | 2 | Partially Supported | Minor | High |
| B-01 | The shift of V-650 and the ordering of the edges are visible in the raw spectra. | 1 | Supported |  | High |
| B-02 | The reference XAS spectra that support the calibration are not shown. | 2 | Cannot Evaluate | Major | High |
| B-03 | Absolute values depend on V-650 being exactly 4+, which its XRD and RIXS do not show; no uncertainties. | 2 | Partially Supported | Major | Medium |
| C-01 | Separate low-loss and high-loss features are visible and behave differently with reduction. | 1 | Supported |  | High |
| C-02 | The three maps have closely similar shape and low-loss fraction. | 1 | Supported |  | High |
| C-03 | Low-loss fractions of these three are far below those of the reduced films. | 1 | Supported |  | High |
| C-04 | The general increase holds, with N-650 as the stated exception. | 2 | Supported |  | Medium |
| C-05 | The intensity difference is large; the valence ordering is XAS-based. | 2 | Supported |  | Medium |
| D-01 | Re-fitting the recovered maps gives R2 of 0.79-0.84 for the two-component model, as printed. | 1 | Supported |  | High |
| D-02 | Reproduced independently: R2 rises to 0.997 with one free component. | 2 | Supported |  | High |
| D-03 | Stated as tentative; intermediate d-d weight is compatible with a 5d1 assignment but does not prove it. | 2 | Supported |  | Low |
| D-04 | Reproduced as spectral weights (63/37 unweighted); no uncertainties are given. | 2 | Supported |  | Medium |
| D-05 | Equal cross-sections, a metallic WO2 reference and an unverified W5+ component leave the populations unestablished. | 2 | Partially Supported | Major | Medium |
| D-06 | The agreement holds only if V-650 is exactly 4+; anchoring it at its own RIXS value gives differences up to 0.5. | 2 | Partially Supported | Major | Medium |
| D-07 | Plausible for N-650; for V-650 the difference depends on the assigned anchor and no suppression relative to other films is seen. | 2 | Partially Supported | Major | Medium |
| D-08 | The cited XPS studies could not be opened and the comparison gives no numbers. | 1 | Cannot Evaluate | Minor | Medium |
| E-01 | Fig. 2 shows this directly. | 1 | Supported |  | High |
| E-02 | A-400 goes negative near 0.52 eV and no film thickness or error estimate is given. | 1 | Partially Supported | Minor | Medium |
| E-03 | Absorption and d-d intensity rank the four films the same way, apart from a near-tie. | 2 | Supported |  | High |
| E-04 | Three coefficient spectra fitted to four films: the curves are largely a fit, not a test of the pair model. | 2 | Partially Supported | Major | Medium |
| E-05 | True of the fitted curves; their values are poorly constrained. | 1 | Supported |  | Medium |
| E-06 | True within Eq. 11; it rests on A-300 alone, which the model matches by construction. | 3 | Supported |  | Medium |
| E-07 | N-400 is matched by construction; As-dep and V-400 deviate by about 5-10%. | 2 | Partially Supported | Minor | High |
| E-08 | The relaxed fit is not shown or quantified. | 1 | Cannot Evaluate | Minor | High |
| E-09 | Follows from Eq. 11 and is visible in Fig. 2b. | 1 | Supported |  | High |
| E-10 | The predicted curve is far below the data. | 1 | Supported |  | High |
| E-11 | No transport data or spectral test of a free-carrier term is offered. | 2 | Unsupported | Minor | Medium |
| F-01 | N-650's oxygen deficiency rests on one edge shift; a near-stoichiometric film would also explain its XRD and RIXS. | 2 | Partially Supported | Major | Medium |
| F-02 | The correlation supports an association with IVCT; it does not exclude other defect transitions. | 2 | Supported |  | Medium |
| F-03 | A novelty statement about W RIXS/emission studies; a limited search found no counterexample but cannot establish it. | 1 | Cannot Evaluate | Minor | Low |
| F-04 | The d-d region responds strongly to treatment. | 2 | Supported |  | Medium |
| G-01 | The source's abstract says this. | 1 | Supported |  | Medium |
| G-02 | The abstract confirms three Gaussian components but not the energies. | 1 | Cannot Evaluate | Minor | Medium |
| G-03 | The source's abstract says this. | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Berggren and Niklasson 2006 | abstract | confirmed |
| C-002 | Guo et al. 2021 | abstract | confirmed |
| C-003 | Lee et al. 1999 | abstract | confirmed |
| C-004 | Muramatsu et al. 2025 (preprint) | full_text | confirmed |
| C-005 | Johansson et al. 2016 | abstract | confirmed |
| C-006 | Stolze et al. 2002 | metadata | unverified |
| C-007 | Leftheriotis et al. 2001 | metadata | unverified |
| C-009 | Wang et al. 2016 | abstract | confirmed |
| C-010 | JCGM 100:2008 | abstract | confirmed |

## Appendix C: Limits of this review

- No full text of the paper's cited sources was opened; [C-001, C-002, C-003, C-005, C-009, C-010] were read as abstracts, [C-006, C-007] not at all.
- The RIXS re-fit uses maps recovered from the colour-mapped images (8-bit), unweighted because uncertainties are not published. Absorption values were read from a 600 dpi render (about ±0.1×10^4 cm^-1).
- XRD peak positions were read by eye (about ±0.2°); PDF cards were not consulted.
- XAS spectra, edge fits and reference spectra were not available. The ESRF data deposit was not opened.
