# Review of "Emergence of quantum transport in SnTe films upon structural refinement"

| | |
|---|---|
| Paper | arXiv:2610.14233, v2 (16 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page for v2 opened 2026-12-18: no correction, retraction or expression of concern; no ancillary files) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.2 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0–6). Phase 7 by a separate sub-agent on Claude Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed (the sub-agent's environment states no effort setting) |
| Tool | Claude Code 2.1.352 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material, which the paper cites for the XPS, EDS and some Hall and scaling data, was not available; claims that rest on it are marked Cannot Evaluate or noted.

## 1. Summary

The paper grows 50 nm SnTe films by pulsed laser deposition on a 10 nm Bi2Te3 buffer on sapphire, anneals one film at each of 100, 150 and 200 °C, and reports XRD, Raman, resistivity and Hall data, low-temperature weak-antilocalization (WAL) magnetoconductance analysed with the HLN model (phase-coherence length Lφ and number of coherent channels 2α), and the high-temperature magnetoresistance analysed with Kohler and extended-Kohler scaling. The measured transport data and the qualitative results hold: all films are p-type with 3–5.5 × 10²⁰ cm⁻³ holes, all show a WAL cusp at 2.5–10 K with Lφ of about 120–135 nm at 2.5 K, and the high-temperature MR violates Kohler scaling in a way that the Hall density alone cannot repair. The main problems are that the headline link between annealing, structural refinement and "emergence of quantum transport" is not shown (WAL is present in all films and is strongest in the least-annealed one, by modest margins and without replicates); that the reported absolute number of channels (2α = 2.7–3.5) is about twice what Eq. (1) as printed gives for the plotted curves, and its reading as Dirac-valley surface channels is untested in 50 nm films dominated by bulk holes and a Bi2Te3 buffer; and that phase purity and composition of the 100 °C film (Te:Sn ≈ 2:1 by EDS, Raman peaks coinciding with elemental Te, unassigned XRD peaks) are not established. The single most important reason is that one sample per condition, an unmeasured thickness and the absence of any surface-versus-bulk or buffer-layer control leave the structural and topological interpretations unsupported, although the data themselves are reproducible from the figures.

**In plain language.** The paper describes heating thin films of a material called tin telluride at three different temperatures and measuring how electricity flows through them at very low and moderately high temperatures. It reports a signature of a quantum interference effect in all three films and finds that heating changes the resistance and the structure of the films. It states that better crystal structure makes the quantum effect appear, but its own numbers show the effect is already present in the least-heated film and changes only slightly with heating, so that conclusion goes further than the data. The paper also cannot say whether the quantum effect comes from the special surface of this material or from the film as a whole.

## 2. What the paper establishes

- **Transport data.** All three films are p-type, metallic, with Hall densities of 5.55, 3.6 and 3.0 × 10²⁰ cm⁻³ and mobilities of 31.5, 16.7 and 16.0 cm² V⁻¹ s⁻¹ at 2.5 K (B-02, B-04; B-03 and B-05 with the caveat that the volume densities rest on a nominal thickness). The resistivity values, RRR and Hall mobility are mutually consistent when recomputed (B-01, B-04), and ρxx changes by a factor 3.6 between 100 and 200 °C (G-02, narrow form).
- **WAL cusp.** All three films show a WAL-type cusp in ΔG(B) at 2.5–10 K that is described by the HLN form (C-01), with α = 0.5 per channel for the symplectic class (C-05; C-001, C-003). Lφ at 2.5 K of 123–134 nm is reproduced by an independent refit of the digitised curves within 9 % (C-03). The ordering of the channel parameter, 2α larger in the 100 °C film than in the other two by about 25 %, stands (C-04, narrow form).
- **Dephasing.** Lφ ∝ T^−p with p = 0.70–0.72 over 2.5–10 K (D-03) and Lφ exceeds L_so by a factor 3–8 (D-02).
- **High-temperature MR.** The MR above 20 K is small (≤ 0.36 % at 9 T) and positive and violates Kohler scaling; the Hall-derived density changes by at most 11 % and cannot repair it; an empirical n_T collapses the curves approximately between 50 and 250 K (E-01, E-02, E-03), and the 150 °C film has n_T ≈ 1 over 50–250 K (E-05).
- **Structure.** The 200 °C film shows only the SnTe (222) reflection besides the substrate, whereas the 100 and 150 °C films also show (200) and (220) (A-05, A-06, narrow form; the XRD positions agree with a = 0.631 nm).
- **Methods done well.** The raw ΔG(B) points are plotted with the fits (Fig. 3). The Hall slope, ρxx and μ are consistent with each other and μ does not depend on the thickness. The paper states that n_T is an empirical factor and shows the earlier attempt with a shared exponent that failed (p. 12). It writes that a bulk contribution to WAL has been reported in SnTe films (p. 8), and its wording for the WAL interpretation is hedged ("suggestive of").

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form that its evidence supports.

### 3.2 Major

#### I-1: Absolute channel number and its surface-state interpretation (C-04, C-07, G-03; C-06 Minor)

The reported 2α of 2.84, 2.74 and 3.5 at 2.5 K (Fig. 4a) is about twice what Eq. (1) as printed gives for the plotted fits. Digitising the 2.5 K traces of Fig. 3a and 3c (redone in Phase 7) and fitting Eq. (1) gives 2α = 1.37 (200 °C) and 1.66 (100 °C) with Lφ = 126 and 146 nm, which agree with the reported Lφ (123 and 134 nm) within 2 % and 9 %. With the reported 2α and Lφ, Eq. (1) gives −0.31 e²/h at 0.1 T where the plotted curve reads −0.16 ± 0.02 e²/h, and no quadratic term closes the gap. A prefactor of half the printed one reproduces the figures. The authors could answer that the printed prefactor is a misprint; the paper cannot settle that, and if it is, the numbers stand and the equation needs a correction. The ordering of 2α between films is unaffected (C-04); the absolute value, which the abstract names as a target quantity, is undetermined by a factor of two.

The interpretation of 2α as Dirac-valley surface channels, with larger 2α meaning "weaker coupling between the Dirac-valley transport channels" (C-07; the companion remark on "lower disorder", C-06, is a hedged Minor point), is not supported: the 50 nm films have bulk hole densities of 3–5.5 × 10²⁰ cm⁻³ and a sheet conductance of 99–359 e²/h (nominal thickness); no tilted-field, thickness or gating test shows two-dimensional surface WAL; a 2D-coherent bulk of four L valleys can give 2α up to 4; the 10 nm Bi2Te3 buffer in parallel was not measured alone, and Bi2Te3 films can give WAL (C-006: a 2D component, α = −0.39, Lφ = 331 nm, in a 50 nm MBE film on GaAs/ZnSe); and Akiyama et al. needed bulk densities of 1.1 × 10¹⁸ and 6.5 × 10¹⁹ cm⁻³ to isolate surface WAL (C-001). The 100 and 150 °C films have the same Lφ (134 and 133 nm) and different 2α, and Assaf et al. report, in another regime ((001) films at different Fermi levels), that 2α falls as Lφ grows (C-003), the opposite of the trend drawn here. As a result the abstract's claim of a quantitative characterisation of the topological states (G-03) holds only for the total WAL of the film. What would resolve it: the fit code or fitted parameters, WAL versus tilt angle and film thickness, and the buffer layer alone after the same anneal.

#### I-2: The link between annealing, structural refinement and "emergence of quantum transport" (A-06, G-01, G-02)

All three films are annealed, no as-deposited reference is shown, and WAL is present in all of them. The coherence parameters are largest in the least-annealed film (Lφ at 2.5 K 134, 133, 123 nm for 100, 150, 200 °C; 2α 3.50, 2.84, 2.74), differ by under 10 % and 28 %, converge above 6 K, and carry no uncertainties or replicates (Figs. 3d, 4a). What annealing changes strongly is the classical transport (ρxx by 3.6×, n3D by 1.8×, μ by 2×). The structural evidence for "improved crystallinity and enhanced epitaxial alignment" is an ω–2θ scan without widths or in-plane scans: it shows that the 200 °C film has a single (222) orientation, not that the crystal quality or the epitaxy is better (A-06); the progression of (222) intensity is not monotonic (A-05). Texture, composition and an unmeasured thickness change together with one sample per condition, so the roles of stoichiometry and crystallinity are not separated. The title's "Emergence of quantum transport in SnTe films upon structural refinement" and the abstract's "demonstrate ... strongly influences" hold only in the narrow form: annealing at 100–200 °C changes texture and the classical transport strongly and the WAL parameters modestly. What would resolve it: an unannealed film, replicate samples at each temperature, rocking-curve and φ-scan widths, and Lφ and 2α with uncertainties.

#### I-3: Composition of the 100 °C film and its phase purity (A-10 Major; A-04 Minor)

The XRD patterns of the 150 and 200 °C films show cubic SnTe and substrate peaks only, but the 100 °C film shows additional peaks (about 22.8°, 26.7°, and unlabelled ones near 56° and 63.5°); two of the labelled ones, (101) and (015), are assigned to the Bi2Te3 buffer although they are not (00l) reflections. Fig. 1b labels these lines as Bi2Te3 and the conclusion claims only the formation of the cubic SnTe phase, so the phase-purity wording alone is a Minor point. The film is reported (Fig. S2, not supplied) to have Te:Sn ≈ 2:1, which at the measured hole density of 5.55 × 10²⁰ cm⁻³ cannot be Sn vacancies in the rock-salt lattice: a 50 % Sn-site deficit would give about 1.6 × 10²² cm⁻³ holes, 29 times the measured density, and the measured density corresponds to 1.7 % vacancies. The Raman peaks at 91, 119.3 and 139.2 cm⁻¹ (all films) coincide with the three first-order peaks of trigonal Te that C-005 reports at 92, 121 and 140 cm⁻¹ (in laser-damaged As2Te3, at frequencies similar to bulk Te; C-005 also attributes the anomalous bands of many tellurides to Te precipitates), so the Raman data do not discriminate SnTe from Te (A-07). EDS at 15 kV of a 50 nm film on a Te-containing buffer is not a quantitative composition (A-09). If the excess Te is lost on annealing at the density of elemental Te, the film loses about 35 % of its volume, which is not reflected in the use of a nominal 50 nm thickness. "Phase-pure SnTe without detectable secondary phases" holds for the 200 °C film; the vacancy picture holds qualitatively (p-type, higher density at 100 °C). The authors could answer that the abstract says only "suggestive of"; the hedge does not cover a 29-fold mismatch between the vacancy density implied by Te:Sn = 2:1 and the hole density. What would resolve it: a log-scale XRD with every peak indexed, a Te reference Raman spectrum, composition by RBS or WDS, and thickness by reflectivity for each film.

## 4. Minor and cosmetic points

- B-01: resistivity is described as increasing monotonically with temperature for all films; the 200 °C film has a minimum near 120 K and an upturn below 8 K (Fig. 2b).
- B-03: n3D and ρ use a nominal thickness after annealing; the sheet density is not given.
- C-02: L_e = 8–9 nm for all three films cannot be reproduced (free-electron estimate 2.2–5.3 nm), and B_tr is only about twice B_max.
- C-03: Lφ(10 K) of the 200 °C film is 47 nm in the text and about 43 and 40 nm in Figs. 3d and 4b; no uncertainties on Lφ, 2α, n_T.
- D-01: L_so = 16.54 nm in the text, 11–14.5 nm in Fig. 4b; no uncertainty. β_c = μ²B² is dimensionless and numerically negligible. Eq. (2) was not checked against its source.
- D-04: p = 0.7 is also close to the 3D electron–electron value (0.75, recalled from theory, C-010 unverified); Lφ approaches the thickness at 10 K.
- A-07: Raman assignment non-unique (above). A-08, A-09: XPS and EDS are in the missing supplement (Cannot Evaluate).
- A-04: the 100 °C XRD pattern has two inclined lines assigned to Bi2Te3, (101) and (015), and unlabelled lines near 56° and 63.5° that the paper does not discuss; "phase-pure ... without detectable secondary phases" is shown for the 200 °C film (lowered from Major in Phase 7; the consequences for the vacancy reading are in I-3).
- C-06: the remark that lower disorder explains the larger 2α is untested (equal Lφ at 100 and 150 °C but different 2α; the Hall mobility in Fig. 2f is the only disorder measure; lowered from Major in Phase 7).
- F-02, F-03: the "granular metal" description of the 123 K minimum rests on a four-parameter fit with data hidden under the fit lines in Fig. 2c; a structural (ferroelectric) transition, mentioned on p. 2, is not considered; Fig. 2c has a ρ scale 16 % above Fig. 2a/2b for the same film.
- E-03: the collapse uses one free shift per curve and n_T has no uncertainty or independent determination.
- E-06: composition part of the conclusion rests on the missing supplement.
- Wording: the target is stated as "SnTe2.2" (p. 3); "in-situ" annealing in the Introduction and "post deposition" in the abstract; reference [11] lists the journal series year "(1979)" before the article year; [42] has a placeholder URL. No claim carries the severity Cosmetic.

## 5. Concerns raised at intake

Not applicable: this was a standard review and no concerns were given.

## 6. References

Six references were deep-dived. [18] Akiyama et al. 2016, [19] Assaf et al. 2014, [65] Akiyama et al. 2014 and [69] Xu et al. 2021 were read in full: they support the uses made of them (α = 0.5 per channel, HLN analysis of SnTe films, 2α of order 1–4, the extended Kohler form), with the caveats that [18] reaches surface-dominated WAL at bulk densities 5–500 times lower than in the present films, that [19] reports the opposite trend of 2α with Lφ to the one drawn in C-06, and that [69] checks n_T against independent carrier density, which the present paper does not. [22] (Li et al. 2022) and [10] (HLN 1980) could not be opened. The reviewer's record check of 17 references was not saved and was not repeated in Phase 7 (unverified here); Crossref lists a correction for [5], which affects no claim. The Raman references [38]–[41], the granular-metal references [51]–[53] and the dephasing references [62]–[64] were not opened. A reference the paper does not cite (C-005) reports trigonal-Te Raman peaks at frequencies close to the three observed and attributes the anomalous bands of many tellurides to Te precipitates; another (C-006) shows that Bi2Te3 films can give WAL.

## 7. Methods

The Hall and resistivity analysis is sound and self-consistent; the thickness after annealing is not measured and one sample per condition is used, so the 3D densities, the trends and the comparisons between films are unreplicated. The XRD, Raman, XPS and EDS characterisation is insufficient to establish phase purity or composition for the 100 °C film. The HLN analysis reproduces Lφ, but the channel number as reported does not follow from Eq. (1) as printed, and the plotted high-field curve is carried by the free β term; surface and bulk origins and the buffer are not separated. The dephasing exponent is a fair summary of the data but not unique. The extended-Kohler analysis is described as empirical and is weak as a test, because each curve has one free shift. No data or code availability statement is given and the supplement was not available.

## 8. What would settle the open questions

1. The fit code or a table of α, Lφ, β with uncertainties and covariance per film and temperature (settles I-1's factor of two).
2. WAL versus tilt angle and for a thickness series, and the Bi2Te3 buffer alone after the same anneal (settles the surface/bulk/buffer origin in I-1). Smallest set for the Major findings together with item 1: these two.
3. An unannealed film plus replicate samples at 100, 150 and 200 °C, each with thickness by reflectivity, (222) rocking-curve width and a φ-scan (settles I-2).
4. A log-scale XRD with every peak indexed, a Te reference Raman spectrum with a laser-power series, and composition by RBS or WDS (settles I-3).
5. The supplement (Figs. S1–S4, Note S1), and numerical data for Figs. 2, 3 and 5.
6. Lφ(T) over a wider range and thickness series to discriminate 2D from 3D dephasing (D-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: improved crystallinity and enhanced epitaxial alignment along [111] | established in part (stronger out-of-plane (111) texture at 200 °C; widths and in-plane order not shown) |
| A-10: Sn vacancies in the 100 °C film; 200 °C film near 1:1 | established in part (p-type, higher density at 100 °C; composition not shown, 2:1 not compatible with vacancies) |
| C-01: WAL cusp described by HLN at T < 10 K | established |
| C-04: 2α values of 2.84, 2.74 and about 3.5 | established in part (ordering holds; absolute values about twice Eq. (1) as printed) |
| E-01: small positive MR above 20 K, Kohler violated | established |
| E-02: Hall density alone cannot account for the scaling | established |
| E-03: approximate collapse with an empirical n_T | established |
| G-01: title, emergence of quantum transport upon structural refinement | established in part (annealing modifies the films; WAL present in all and strongest in the least annealed) |
| G-02: annealing strongly influences stoichiometry, crystallinity and coherent transport | established in part (classical transport strongly; coherence parameters modestly) |
| G-03: quantitative characterisation of the topological states | established in part (Lφ and a channel number for the film's total WAL; surface origin not shown) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Films grown at room temperature, annealed at 100, 150, 200 °C | 1 | Supported | none | High |
| A-02 | Buffer layer reduces the mismatch from about 6 % to 2 % | 1 | Supported | none | Low |
| A-03 | Film loss at 250 °C, complete evaporation at 300 °C | 1 | Supported | none | Medium |
| A-04 | XRD shows phase-pure SnTe without detectable secondary phases | 2 | Partially Supported | Minor | Medium |
| A-05 | (111) intensity grows progressively with annealing temperature | 2 | Partially Supported | Minor | Medium |
| A-06 | Improved crystallinity and enhanced epitaxial alignment along [111] with annealing | 2 | Partially Supported | Major | High |
| A-07 | Raman peaks assigned to SnTe TO and LO vibrations | 2 | Unsupported | Minor | Medium |
| A-08 | XPS binding energies show a well-formed SnTe compound | 2 | Cannot Evaluate | Minor | Low |
| A-09 | EDS composition of the three films | 2 | Cannot Evaluate | Minor | Low |
| A-10 | Sn vacancies in the 100 °C film; 200 °C film near 1:1 | 2 | Partially Supported | Major | Medium |
| B-01 | Metallic, monotonic ρxx(T); RRR of 1.4, 1.25, 1.1 | 1 | Partially Supported | Minor | High |
| B-02 | Linear Hall resistivity of the 200 °C film | 1 | Supported | none | High |
| B-03 | Carrier density of the 100 °C film | 1 | Partially Supported | Minor | Medium |
| B-04 | Mobility of the 100 °C film | 1 | Supported | none | High |
| B-05 | Carrier density in agreement with the literature | 1 | Supported | none | Medium |
| C-01 | Cusp in the low-temperature magnetoresistance, WAL, HLN | 1 | Supported | none | High |
| C-02 | Mean free path and the HLN validity condition | 2 | Partially Supported | Minor | Medium |
| C-03 | Phase-coherence lengths | 2 | Partially Supported | Minor | Medium |
| C-04 | Number of coherent channels, 2α | 2 | Partially Supported | Major | Medium |
| C-05 | Symplectic class, α = 0.5 per channel, N = 2α | 1 | Supported | none | High |
| C-06 | Lower disorder in the 100 °C film explains the larger 2α | 2 | Unsupported | Minor | Medium |
| C-07 | Weaker valley coupling in the 100 °C film | 2 | Unsupported | Major | Medium |
| D-01 | Spin-orbit scattering length L_so = 16.54 nm | 2 | Partially Supported | Minor | Medium |
| D-02 | Lφ ≫ L_so, strong spin-orbit regime | 1 | Supported | none | Medium |
| D-03 | Exponent p = 0.7 | 1 | Supported | none | Medium |
| D-04 | Both electron–electron and electron–phonon dephasing, e–e dominant | 2 | Partially Supported | Minor | Low |
| E-01 | Small positive MR above 20 K that violates Kohler scaling | 1 | Supported | none | High |
| E-02 | Hall-derived carrier density alone cannot account for the scaling | 2 | Supported | none | High |
| E-03 | Approximate collapse with an empirical n_T | 2 | Supported | none | Medium |
| E-04 | The 20 K deviation as a crossover | 1 | Supported | none | Medium |
| E-05 | The 150 °C film shows the most consistent scaling | 1 | Supported | none | High |
| E-06 | The 150 °C film combines clear WAL, consistent scaling, composition near 1:1 | 1 | Partially Supported | Minor | Medium |
| F-01 | Minimum near 125 K and a dip near 8 K in the 200 °C film | 1 | Supported | none | Medium |
| F-02 | The logarithmic-plus-metallic form captures the minimum | 2 | Partially Supported | Minor | Medium |
| F-03 | Crossover between metallic scattering and Coulomb interaction in granular transport | 2 | Unsupported | Minor | Medium |
| G-01 | "Emergence of quantum transport in SnTe films upon structural refinement" | 3 | Partially Supported | Major | High |
| G-02 | Annealing strongly influences the interplay of stoichiometry, crystallinity and coherent transport | 2 | Partially Supported | Major | High |
| G-03 | Quantitative characterisation of the topological states by their coherence length and channel number | 2 | Partially Supported | Major | Medium |
| G-04 | Annealing of PLD-grown SnTe has not been studied at low temperature | 1 | Cannot Evaluate | Minor | Low |
| G-05 | TCIs are defined by crystalline symmetry protection | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Akiyama et al. / doi:10.1007/s12274-015-0930-8 | full_text | corrected |
| C-002 | R. Akiyama et al. / arXiv:1408.4226 | full_text | confirmed |
| C-003 | B. A. Assaf et al. / doi:10.1063/1.4895456 | full_text | confirmed |
| C-004 | J. Xu et al. et al. / doi:10.1103/PhysRevX.11.041029 | full_text | confirmed |
| C-005 | F. J. Manjón et al. et al. / arXiv:2102.11580 | full_text | confirmed |
| C-006 | H.-T. He et al. / arXiv:1008.0141 | full_text | corrected |
| C-007 | A. A. Taskin et al. / doi:10.1103/PhysRevB.89.121302 | full_text | confirmed |
| C-008 | X. Li et al. / doi:10.3390/cryst12060773 | metadata | unverified |
| C-009 | S. Hikami et al. / doi:10.1143/PTP.63.707 | metadata | unverified |
| C-010 | J. J. Lin et al. / doi:10.1088/0953-8984/14/18/201 | metadata | unverified |
| C-011 | L. Fu / doi:10.1103/PhysRevLett.106.106802 | metadata | unverified |
| C-012 | T. H. Hsieh et al. / doi:10.1038/ncomms1969 | metadata | unverified |
| C-013 | JCGM 100:2008 / doi:10.59161/JCGM100-2008E | metadata | unverified |
| C-014 | M. D. Wilkinson et al. / doi:10.1038/sdata.2016.18 | metadata | unverified |
| C-015 | M. R. Munafò et al. / doi:10.1038/s41562-016-0021 | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material (Figs. S1–S4, Note S1) was not supplied and the arXiv listing has no ancillary files; claims A-08 and A-09 are Cannot Evaluate for that reason and A-10, E-06, F-02, F-03 and G-02 rest partly on it.
- Sources not opened: [10] HLN 1980 (paywalled), [22] Li et al. 2022 (publisher host not reachable), [38]–[41] (Raman references), [43]–[46] (XPS references), [51]–[56] (granular-metal and grain-boundary references), [59], [61]–[64], [67]. Eq. (2) was not checked against its source. The reviewer's identifier check of 17 of the paper's references was not saved and was not repeated in Phase 7; only the records of the sources in `citations.json` were confirmed by lookup.
- Recalled and not opened in this run: the lattice constants of sapphire and Bi2Te3 (A-02), the elemental Te XRD peak positions and density (A-04, A-10), and the dephasing exponents for three dimensions (D-04). None is the basis of a Critical finding; the verdicts of A-02 and G-05, which rest on recall alone, are Low confidence.
- Values read from plots (Figs. 1–5) have the stated reading uncertainties (±0.02 e²/h in ΔG and ±0.02 T in B for the HLN refit of the 2.5 K traces of Figs. 3a and 3c). The Phase 7 refit used both branches (0.05–2 T), with a linear least-squares fit at each trial Bφ; the factor of about two between the printed Eq. (1) and the reported 2α is far larger than that uncertainty, but the cause (misprint, different convention, or other) cannot be found from the paper.
- Phase 7 was done by a separate agent that had the phase files but not the reasoning behind them; it opened the arXiv full texts of C-001 to C-007, re-digitised Figs. 3a and 3c, and could not reach the MDPI page of C-008 and did not open C-009 and C-010.
- No raw data or code were available; no replicate samples exist to judge sample-to-sample variation.
- The review had web access; searches for prior PLD work (G-04) were limited to two queries.
