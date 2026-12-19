# Review of "Emergence of quantum transport in SnTe films upon structural refinement"

| | |
|---|---|
| Paper | arXiv:2610.14233, v2 (16 Oct 2026) |
| Notices on the paper | none found on the arXiv abstract page (opened 2026-12-18); no published version found |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplementary material the paper cites (Figs. S1 to S4, Note S1: XPS, EDS composition, the granular-metal fit, Hall data of two films, n_T details) was not available, and publisher sites other than arXiv could not be opened. Claims that rest only on the supplement are judged Cannot Evaluate; sources not opened are marked unverified in Appendix B.

## 1. Summary

The paper reports PLD-grown SnTe films (nominally 50 nm) on a Bi2Te3-buffered sapphire substrate, annealed at 100, 150 or 200 C, and measures out-of-plane XRD, Raman, resistivity and Hall effect to 9 T, a low-field weak-antilocalization (WAL) cusp analysed with the HLN formula, and the temperature dependence of the magnetoresistance against Kohler's rule. It concludes that annealing "strongly influences" the link between stoichiometry, crystallinity and coherent transport. What holds: the transport measurements are internally consistent (resistivity, Hall density and mobility agree within 3 %); all three films show a WAL-shaped low-field cusp; the Kohler rule is plainly violated; and the Hall density does not explain the empirical scaling factor. What does not hold as written: the reported number of coherent channels (2 alpha of 2.7 to 3.5) is about twice what the paper's own plotted fits require under its own Eq. (1) (2 alpha of 1.3 to 1.6); the WAL is not shown to come from surface states, or to be two-dimensional, or to exclude the conducting Bi2Te3 buffer; the composition claim rests on EDS data that are not available and on an interpretation that the sampling depth and the buffer make unsafe; and the title's "emergence ... upon structural refinement" is not what the data show, because WAL is present in all three films and the best coherence parameters belong to the least annealed one. The single most important reason is the mismatch between the reported WAL parameters and the plotted curves, together with the absence of any test that separates a 2D surface channel from bulk or buffer conduction.

**In plain language.** The authors heated thin tin-telluride films at three temperatures and measured how electricity flows in them at very low temperature, where a small quantum effect can be seen. All three films show the effect. The numbers the authors extract from it do not match their own plotted curves by about a factor of two, and the experiments cannot say whether the effect comes from the special surface of this material, from the bulk of the film, or from the extra layer underneath. The claim that heating "refines" the film and thereby brings the effect into being is not supported: the effect is present in all three films and is, if anything, strongest in the least heated one.

## 2. What the paper establishes

- **Transport baseline (B-02, B-04, B-05, B-06, B-07, B-09).** All three films are p-type metals with hole densities of 2.5 to 5.5 x 10^20 cm-3 and Hall mobilities of 15 to 31 cm2/Vs. Resistivity, Hall density and mobility are mutually consistent to 3 % (recomputed), and the values lie inside the ranges reported for MBE and sputtered SnTe (the mobility range of the MBE benchmark is confirmed in the opened source). The 200 C film has a resistivity minimum near 120 K and a small feature near 8 to 10 K.
- **WAL-shaped cusp (C-01).** All three films show a low-field negative magnetoconductance with the WAL line shape between 2.5 and 10 K, of size 0.6 to 0.9 e^2/h at 2 T. The HLN functional form with free alpha, L_phi and beta reproduces the 2.5 K curves to 0.002 e^2/h (refit from values read off the figure).
- **Phase-coherence trend (C-05, C-09, C-12, C-13, C-14).** L_phi falls as T^-0.7 over 2.5 to 10 K; the exponent is the same in all films within error. The 100 C film has the largest fitted 2 alpha in both the paper's values and this review's refit. The cited theory (alpha = 0.5 per symplectic channel, up to eight valleys) and the existence of a bulk WAL contribution in related SnTe nanostructures are correctly reported.
- **Kohler analysis (D-01 to D-05).** MR is small and positive (0.17 to 0.35 % at 9 T) and does not obey Kohler's rule by a factor of about 2, more than the change in rho_0 explains. An empirical thermal factor collapses the 50 to 250 K curves approximately, and the Hall-density ratio (within 10 to 20 %) is not that factor (n_T runs from 0.45 to 2.55). The paper reports its failed first attempts, calls n_T empirical, and does not over-attribute the 20 K deviation.
- **Methods done well.** The lattice-mismatch argument for the buffer is correct (6.2 % to 1.7 %, A-02). The fit exponents carry errors. The tests of the paper's own explanations (Hall density, a single power law) are shown, not hidden.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form that its evidence supports.

### 3.2 Major

#### I-1: The reported number of coherent channels does not match the plotted fits (C-08)

Eq. (1) as printed, with the reported alpha = 1.37 and L_phi = 123 nm for the 200 C film at 2.5 K, gives a magnetoconductance of -1.3 to -1.4 e^2/h at 2 T. Fig. 3(a) shows -0.60 (reading uncertainty 0.015). Reading six points on the 2.5 K trace of each of Fig. 3(a), (b), (c) and fitting Eq. (1) with all parameters free reproduces the curves to 0.0003 to 0.0014 e^2/h rms and gives 2 alpha = 1.32, 1.40, 1.61 for the 200, 150, 100 C films, against the reported 2.74, 2.84, ~3.5 (a factor of 2.0 to 2.2). The fitted quadratic coefficient (0.027 e^2/h per T^2) agrees with Eq. (2) at the paper's own L_so and L_e (0.0285), so the plot is internally coherent; only alpha is off. Holding alpha at the reported value leaves residuals several times the data scatter. The three other papers opened that use the same prefactor (C-001, C-002, C-003) rule out a convention difference. The ordering (100 C largest) survives; the absolute channel count, which the paper then reads as valley structure and compares with other SnTe films, does not. Resolved by the raw Delta G(B) data and fit output (Phase 3, C-08).

#### I-2: WAL is not shown to be two-dimensional, surface-derived or free of the buffer (C-02, C-11)

Only perpendicular-field data are shown. There is no field-angle or in-plane-subtraction test (used by C-002 and, for SnTe nanoplates, by C-009, which found the WAL to be a bulk effect), no film-thickness series, and no measurement of the 10 nm Bi2Te3 buffer, which on sapphire is a degenerate n-type conductor (C-004) and a topological insulator itself. With illustrative MBE-buffer values it would carry 15 to 40 % of the conductance (B-03); the paper's single-carrier Hall analysis and its use of 50 nm as the film thickness treat the stack as one SnTe layer. L_phi falls to the nominal thickness at 9 to 10 K, and the strong-SO condition is shown for one of three films. The most the data support is an HLN-type cusp in the stack. The reading of 2 alpha as a count of Dirac-valley channels and the statement about "the contribution of topological surface states" are assumptions of the analysis, not results. Resolved by a field-angle dependence of the cusp on each film and a bare-buffer control.

#### I-3: The title and the closing claim go beyond the data (E-01, E-02)

"Emergence of quantum transport ... upon structural refinement" needs quantum transport to appear, or strengthen, as the structure improves. Here a WAL cusp is present in all three films; L_phi at 2.5 K is 123, 134, 134 nm (200, 150, 100 C) with no uncertainty; the exponent is the same in all films; and the largest 2 alpha and equal-largest L_phi belong to the 100 C film, which the paper itself describes as the least ordered. Annealing changes n, rho and mu by factors of 1.8 to 3.6, but coherent transport differs by about 10 to 25 %. There is one film per condition, no repeat, and no as-deposited reference; composition, thickness, carrier density, structure and the buffer's share of conduction change together. What stands: annealing at 100 to 200 C changes the sheet transport and, partly, the texture, and WAL-type behaviour is present throughout. Resolved by an as-deposited film, repeats, and uncertainties on L_phi and 2 alpha.

#### I-4: The composition claim rests on unavailable data and an interpretation that the sampling depth does not allow (A-08)

The EDS result (Te:Sn about 2:1 for the 100 C film, about 1:1 for the others) is in Fig. S2, which was not available. The main text suggests three problems: 15 kV electrons penetrate about 1.5 um, so the signal contains the 10 nm buffer, whose Te alone is about 22 % of the film's Sn atoms in areal terms (a stoichiometric film would read about 1.2:1); no uncertainty is given; and 2:1 means a third to a half of the Sn sites missing (depending on whether the excess Te sits on Sn sites or the Te sublattice is full), against about 1.7 % implied by the Hall density and against a "phase-pure" single rock-salt XRD pattern. The statement about vacancies (A-09) is hedged and the direction is plausible, so it is only Minor. Resolved by Fig. S2 with the Bi signal, or RBS or depth-profiled XPS.

#### I-5: The texture and crystallinity progression is not monotonic and epitaxy is not shown (A-04)

In Fig. 1(b) the 200 C film is purely (222)-textured and has the narrowest (222) line, but the (222) peak of the 100 C film is stronger than that of the 150 C film, and the 150 C film is the one with several orientations ((200), (220), (222), (422)). The statement that the (111) intensity "increases progressively" is not what the figure shows. No peak width, area, rocking curve or phi-scan is given. Resolved by FWHM, integrated intensity and rocking-curve width on a common scale, and a phi-scan.

## 4. Minor and cosmetic points

- A-03: "phase-pure" is not shown by an out-of-plane scan; the labelled Bi2Te3 (101), (015) reflections of the 100 C film are unexplained. (Minor)
- A-05: "epitaxial" is not shown; only out-of-plane texture is. (Minor)
- A-06: the Raman modes at 91, 119.3, 139.2 cm-1 are also those of elemental Te (92, 121, 143; two opened sources); Raman does not separate SnTe from Te. (Minor)
- A-07: XPS spectra are in the missing supplement. (Cannot Evaluate, Minor)
- A-09: the vacancy picture and the EDS value do not match quantitatively. (Minor)
- B-01: RRR of the 100 C film reads 1.49, not 1.4; "monotonically increasing" is not true of the 200 C film. (Cosmetic)
- B-03: n and mu are effective values of a stack. (Minor)
- B-08: the granular-metal interpretation of the 125 K minimum is not evidenced in the main text; Fig. 2(c) is offset 17 % from Fig. 2(a, b) for the same film. (Cannot Evaluate, Minor)
- C-03: L_phi (10 K) is 47 nm in the text, about 43 and 40 nm in Figs. 3(d), 4(b). (Minor)
- C-04, C-09, C-10: no uncertainties on L_phi or 2 alpha; 100 and 150 C films have identical L_phi; the explanation of 2 alpha by "lower disorder" runs opposite to the trend in the cited benchmark (C-001). (Minor)
- C-06, C-07: the exponent p = 0.7 does not apportion dephasing mechanisms. (Minor)
- C-15, C-16, C-17: L_e of 8 to 9 nm for all films is not reproduced from the paper's n and mu (2 to 27 nm depending on assumptions); L_so of 16.54 nm differs from the 11 to 14.5 nm of Fig. 4(b); L_phi >> L_so holds by 4 to 8 for one film. (Minor)
- E-03: no criterion ranks the 150 C film as best. (Minor)
- E-04: the claim that only three PLD reports exist cannot be checked here. (Cannot Evaluate, Minor)
- Reference list: [46] and [55] print a year one earlier than their records; crossref also lists an erratum for [8] and corrections for [5], [33]. (Cosmetic)

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Opened in full text (arXiv versions): [19] Assaf et al. (Supports), [18] Akiyama et al. 2016 (Supports), [65] Akiyama et al. 2014 (Supports), [69] Xu et al. (Supports), [67] Nakamichi et al. (Supports: generic criterion, different material; corrected in Phase 7), [58] Shen et al. (Supports), [17] Taskin et al. (Supports what it is cited for; it also provides the buffer fact used here), [47] Wei et al. (Supports in part: p-type but no vacancy attribution). Two uncited sources on the Raman modes of elemental Te were opened for the A-06 finding. Not opened (record check only): [10], [22], [38] to [41], [46], [57], [59] and the rest; all 67 listed records match their reference text. Statements that depend on [22] (comparison values) and [57] stay unverified.

## 7. Methods

Sound: transport measurements and their mutual consistency, the lattice-mismatch argument, the candid treatment of the Kohler analysis, errors on the exponent fits. Gaps: no measured thickness and an unknown share of conduction in the buffer (Topic 1, 4); EDS depth and quantification (Topic 3); structural data without widths, rocking curves or in-plane scans, and Raman without a Te reference (Topic 2); HLN fit without a stated window, uncertainties or a dimensionality test, and with parameters that do not reproduce the plotted curves (Topic 5); one film per condition and no replicate (Topic 7); no data or code statement and no supplement (Topic 8).

## 8. What would settle the open questions

1. The raw Delta G(B) data and fit output for each film (settles I-1, and gives L_phi and 2 alpha with uncertainties).
2. Field-angle dependence (tilted or in-plane field) of the cusp on each film (settles the 2D question of I-2).
3. A bare Bi2Te3 buffer on sapphire, grown and annealed identically, with Hall and WAL (settles the parallel-conduction part of I-2).
4. Measured thickness of every film (XRR or profilometer) and an as-deposited film plus a repeat of each anneal (settles I-3).
5. Fig. S2 with spectra, voltage, Bi and Al signals and uncertainties, or RBS (settles I-4).
6. FWHM, integrated intensity and rocking curves of (222), a phi-scan, and a Raman spectrum of an elemental Te reference (settles I-5 and A-05, A-06).

The smallest set that resolves the Major findings on the WAL analysis is items 1 to 3; the others bear on the annealing claims.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: texture and crystallinity increase progressively with anneal temperature | established in part |
| A-08: EDS composition, 200 and 150 C near 1:1, 100 C Te:Sn about 2:1 | not established (data not available) |
| C-01: low-field cusp suggestive of WAL in all films | established |
| C-02: interpreted by HLN in the strong spin-orbit limit | established in part |
| D-01: positive small MR that deviates from Kohler scaling | established |
| D-02: approximate collapse with an empirical factor | established |
| D-03: the Hall density alone does not account for the scaling | established |
| E-01: annealing strongly influences stoichiometry, crystallinity and coherent transport | established in part |
| E-02: "emergence of quantum transport ... upon structural refinement" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Growth and annealing protocol | 1 | Supported | — | High |
| A-02 | Lattice mismatch with and without the buffer | 1 | Supported | — | Medium |
| A-03 | Phase purity from XRD | 1 | Partially Supported | Minor | Medium |
| A-04 | Texture and crystallinity increase with anneal temperature | 2 | Partially Supported | Major | Medium |
| A-05 | Epitaxial alignment | 2 | Unsupported | Minor | High |
| A-06 | Raman identification | 1 | Partially Supported | Minor | Medium |
| A-07 | XPS shows a well-formed compound | 1 | Cannot Evaluate | Minor | Low |
| A-08 | Composition by EDS | 2 | Cannot Evaluate | Major | Low |
| A-09 | Sn vacancies as the origin of the carrier density | 2 | Partially Supported | Minor | Medium |
| B-01 | Metallic resistivity and RRR | 1 | Partially Supported | Cosmetic | High |
| B-02 | Linear, hole-dominated Hall effect (200 °C film) | 1 | Supported | — | High |
| B-03 | Effective single-carrier model | 1 | Partially Supported | Minor | Medium |
| B-04 | Carrier density and mobility values | 1 | Supported | — | Medium |
| B-05 | Carrier densities against the literature | 1 | Supported | — | Medium |
| B-06 | Mobilities against the literature | 1 | Supported | — | Medium |
| B-07 | Resistivity minimum near 125 K and a dip near 8 K | 1 | Supported | — | Medium |
| B-08 | Granular-metal interpretation of the minimum | 2 | Cannot Evaluate | Minor | Low |
| B-09 | Magnetoresistance at low temperature | 1 | Supported | — | Medium |
| C-01 | Low-field cusp suggestive of weak antilocalization | 1 | Supported | — | High |
| C-02 | HLN framework in the strong spin-orbit limit | 2 | Partially Supported | Major | Medium |
| C-03 | L_φ values of the 200 °C film | 1 | Partially Supported | Minor | Medium |
| C-04 | Which film has the longest L_φ | 1 | Partially Supported | Minor | Medium |
| C-05 | Power-law exponents | 1 | Supported | — | Medium |
| C-06 | Mechanism of dephasing from p = 0.7 | 2 | Unsupported | Minor | Medium |
| C-07 | Consistency with 2D Nyquist dephasing | 2 | Partially Supported | Minor | Medium |
| C-08 | The reported 2α values and the plotted fits | 2 | Contradicted | Major | Medium |
| C-09 | The 100 °C film has the largest 2α | 1 | Supported | — | Medium |
| C-10 | "Lower disorder" and independent channels | 2 | Unsupported | Minor | Medium |
| C-11 | Contribution of topological surface states | 2 | Unsupported | Major | Medium |
| C-12 | α = 0.5 per channel and N = 2α | 1 | Supported | — | High |
| C-13 | Maximum 2α of 8 | 1 | Supported | — | Medium |
| C-14 | Bulk contribution to WAL in SnTe | 1 | Supported | — | Medium |
| C-15 | Elastic length and the B_tr condition | 1 | Unsupported | Minor | Medium |
| C-16 | The spin-orbit length | 2 | Partially Supported | Minor | Medium |
| C-17 | L_φ much larger than L_so | 1 | Partially Supported | Minor | Medium |
| D-01 | Small positive MR that violates Kohler scaling | 1 | Supported | — | Medium |
| D-02 | Approximate collapse with an empirical scaling factor | 2 | Supported | — | Medium |
| D-03 | The Hall density alone does not account for the scaling | 2 | Supported | — | Medium |
| D-04 | The 20 K deviation as a crossover | 1 | Supported | — | Medium |
| D-05 | What the extended Kohler factor means (Xu et al.) | 1 | Supported | — | High |
| E-01 | Annealing strongly influences stoichiometry, crystallinity and coherent transport | 2 | Partially Supported | Major | Medium |
| E-02 | The title: emergence of quantum transport upon structural refinement | 2 | Partially Supported | Major | Medium |
| E-03 | The 150 °C film as the best | 1 | Unsupported | Minor | Medium |
| E-04 | Novelty of annealed PLD SnTe transport | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Assaf et al., Appl. Phys. Lett. 105, 102108 (2014); arXiv:1403.1810 (paper's [19]) | full_text | confirmed |
| C-002 | Akiyama et al., Nano Res. 9, 490 (2016); arXiv:1508.02926 (paper's [18]) | full_text | confirmed |
| C-003 | Akiyama et al., J. Phys.: Conf. Ser. 568, 052001 (2014); arXiv:1408.4226 (paper's [65]) | full_text | confirmed |
| C-004 | Taskin et al., Phys. Rev. B 89, 121302(R) (2014); arXiv:1305.2470 (paper's [17]) | full_text | confirmed |
| C-005 | Xu et al., Phys. Rev. X 11, 041029 (2021); arXiv:2109.08089 (paper's [69]) | full_text | confirmed |
| C-006 | Nakamichi et al., J. Phys. Soc. Jpn. 95, 063703 (2026); arXiv:2605.07085 (paper's [67]) | full_text | corrected |
| C-007 | Wang et al., Nat. Electron. 1, 228 (2018); arXiv:1704.06202 | full_text | confirmed |
| C-008 | Aljalham et al., arXiv:2302.14394 | full_text | confirmed |
| C-009 | Shen, Xie, Cha, Nano Lett. 15, 3827 (2015); arXiv:1410.4244 (paper's [58]) | full_text | confirmed |
| C-010 | Wei et al., Phys. Rev. B 98, 161301(R) (2018); arXiv:1805.01992 (paper's [47]) | full_text | confirmed |
| C-011 | Li et al., Crystals 12, 773 (2022) (paper's [22]) | metadata | unverified |
| C-012 | Liu et al., npj Quantum Mater. 9, 57 (2024) (paper's [57]) | metadata | unverified |
| C-013 | Hikami, Larkin, Nagaoka, Prog. Theor. Phys. 63, 707 (1980) (paper's [10]) | metadata | unverified |
| C-014 | Assaf et al., Appl. Phys. Lett. 102, 012102 (2013) (paper's [59]) | metadata | unverified |
| C-015 | Sugai, Murase, Kawamura, Solid State Commun. 23, 127 (1977) (paper's [38]) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material (Figs. S1 to S4, Note S1) was not available. Claims A-07, A-08, B-08 were judged Cannot Evaluate; B-03 and D-03 rely partly on it.
- Publisher sites other than arXiv could not be reached in this run. Sources [10], [22], [38] to [41], [46], [49], [51] to [57], [59] to [64] and [66] were checked at record level only; the comparison with [22] (B-05, B-06) and with [57] (C-14) is therefore unverified in part.
- The values read off plots (Figs. 1 to 5) carry the reading uncertainties stated in 00_extraction.md and the Phase 3 files. The factor-of-two finding (C-08) depends on reading six points on each 2.5 K trace and assuming Eq. (1) as printed was the fitted form; the raw data were not available. It is not a statement about how the paper's authors produced their numbers.
- The estimate of the buffer's conductance share uses MBE values from another group (C-004) as an illustration; the evaporated buffer's properties are unknown.
- The lattice constants of Al2O3 and Bi2Te3 (A-02) and the positions of trigonal-Te reflections (A-03) are standard values recalled, not opened; no verdict rests on them as a basis for a negative finding.
- A short Crossref search for further PLD reports on SnTe (E-04) found none; it does not show that none exist.
