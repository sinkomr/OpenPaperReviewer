# Review of "Interplay of Oxygen Incorporation and Crystalline Coherence in Governing the Magnetic, Electronic and Thermoelectric Properties of Epitaxial LaCoO3 Thin Films"

| | |
|---|---|
| Paper | arXiv:2612.03451, version v1 (2 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page read 2026-12-19; no ancillary files listed) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50, unmodified) |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows four LaCoO3 films by oxide MBE on SrTiO3 with different oxidizing conditions (10^-6 Torr; 10^-5 Torr with plasma off, 200 W or 400 W) and measures structure, ferromagnetism and in-plane resistivity on the three perovskite films. It claims that oxygen incorporation sets the average lattice state and the overall magnetic and transport response, and that, once the lattice state is the same, a larger rocking-curve width ("reduced crystalline coherence") further lowers the magnetization and raises the resistivity, so that the two are "complementary degrees of freedom". The oxygen arm holds up as an association: turning on the plasma contracts the out-of-plane lattice by about 0.5 %, raises the saturation magnetization from 0.65 to 1.1 µB/u.c. and lowers the resistivity about 25-fold (E-01 to E-04). The coherence arm is one comparison between two unreplicated films whose oxygen and cation content are not measured, whose rocking-curve difference is smaller in the plotted data than the quoted 0.07 against 0.10°, and whose proposed mechanisms (domain-wall pinning, reduced mobility) are not tested (E-06, D-07). The "thermoelectric properties" of the title are, as the paper itself says, estimates: the Seebeck coefficient and power factor are computed from the resistivity with an assumed mobility (D-08, D-09), so they carry no information beyond the resistivity. The most important reason is that the central contrast cannot be separated from other differences between the 200 W and 400 W films, because the paper provides no oxygen or cation measurement of them, no replicate and no film that changes coherence alone.

**In plain language.** The authors made thin films of a cobalt oxide under different amounts of oxygen. Films made with oxygen plasma are more magnetic and conduct much better than the film made without it, which fits the idea that missing oxygen hurts. A film made with a stronger plasma, though, was less magnetic and conducted worse than the 200 W one even though its crystal spacing looked the same. The authors blame a slightly less orderly crystal. That may be right, but the films were not shown to be otherwise identical, only one film was grown for each condition, and the claimed difference in crystal order is smaller in their own figure than in their text. Their "thermoelectric" numbers are calculations from the resistivity, not measurements.

## 2. What the paper establishes

- **Oxygen arm.** A larger out-of-plane lattice parameter without plasma (3.786 Å against 3.766-3.768 Å, A-05) goes with a weaker lattice-oxygen XPS signal (B-03), a lower saturation magnetization (0.65 against 1.1 µB/u.c., C-03, E-02, with consistent field-cooled and hysteresis data) and a resistivity 25 times higher (E-03, D-01), as expected for oxygen vacancies (A-10, E-01, E-04). The plasma-free film is a useful control, and the poly film (10^-6 Torr) shows no 85 K transition (C-02).
- **Structure and surface.** All three perovskite films are single (001)-oriented and largely strained to SrTiO3 (A-04, A-08), with a very smooth LCO_400 surface (A-03), and Co is predominantly Co3+ in all (B-02). The XPS La/Co ratio is constant to about 5 % near the surface (B-01).
- **Magnetism.** All three perovskite films order near 85 K (C-01), with the same ordering of coercive fields as the text (C-05).
- **Transport set-up.** The substrate does not conduct appreciably in parallel (D-03), and ρ falls with temperature in all films (D-04). Table S2 reproduces arithmetically from ρ (D-06).
- **Method done well.** The paper states the limits of XPS for oxygen content (p. 6, SI p. 5), of the standard transport system (p. 3), and that the mechanism of conduction cannot be identified uniquely (p. 9). The SI gives the equations and a table that can be recomputed; two kinds of magnetic measurement agree.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form: in each case a narrower statement is supported by the paper's own data.

### 3.2 Major

#### I-1: Cation and oxygen content of the films are not established, and the premise that LCO_200 and LCO_400 have equal oxygen content is an inference (A-01, E-07)

The abstract states that "a constant cation stoichiometry is maintained". The evidence is a near-surface XPS comparison of Co 3p areas (agreement to about 5 %, Fig. 5b, p. 6); ICP-MS, SEM-EDX and RBS are named on p. 10 but no data are shown. The paper's own ref. 12 reports that, in LaCoO3 films grown at different oxygen pressures, lattice expansion and weaker magnetization can come from cation off-stoichiometry while the Co valence state and structure "remain almost unchanged" [C-002]; the authors of ref. 12 take this to rule out oxygen vacancies, whereas the present paper attributes the same signature (expansion, weaker magnetization, unchanged Co 2p) to them. The pairwise argument then needs LCO_200 and LCO_400 to have the same oxygen content; the paper states on p. 5 that XRD "does not allow a clear distinction of their oxygen contents" and uses their equal cOOP on p. 10 as "comparable oxygen incorporation". Equal cOOP within ±0.003 Å does limit an oxygen difference that acts through c (if c varies linearly with vacancy content, 10 % of the LCO_0-LCO_200 change, at most 25 % within the stated error, which would change ρ by a factor of only 1.4 to 2.2 against the observed 7.6), but c also depends on cation content and strain, a value of 3.767 Å is reported for films in which ordered vacancies are observed by microscopy [C-008, secondary], and the paper's own O 1s lattice intensity is about 15 % lower for LCO_400 than for LCO_200 (B-03), the same order as Ms and ρ. What would resolve it: La/Co by RBS or ICP-MS with uncertainty on each film (the authors name these) and an oxygen-sensitive measurement on LCO_200 and LCO_400.

#### I-2: The coherence variable is smaller than stated, is confounded with plasma power, and is not isolated (A-06, E-05, E-08, F-02)

The rocking-curve widths are given as 0.07, 0.07 and 0.10° with no definition or uncertainty (Fig. 3c, p. 5). Read from the 300 dpi panel, the half-maximum widths are 0.063, 0.064 and 0.075° (reading uncertainty about ±0.005°), a ratio LCO_400/LCO_200 of about 1.17 rather than 1.43, and the integral breadths do not separate LCO_0 from LCO_400 (A-06). The causal claim rests on one pair of films, one film each, grown at different plasma powers: no film changes mosaicity alone, none is repeated, and the four combinations of (cOOP, mosaicity) are not covered (E-08). The paper's data allow a simpler reading in which LCO_400 simply has less oxygen (I-1; the O 1s ordering 200 > 400 > 0 equals the ordering of Ms and ρ). A different in-plane relaxation (the stated volume error of 0.04 Å3 covers only c, A-09) or a different ferromagnetic volume fraction [C-009] are further candidates. The Conclusions' "demonstrate" and "resolves the apparent discrepancy" (F-02) and the abstract's "identifies ... complementary degrees of freedom" (E-08) go beyond this. What would resolve it: replicate 200 and 400 W films with intermediate powers, a series at one power with different mosaicity, and an oxygen anneal of both to equalize oxygen content followed by repeat measurements.

## 4. Minor and cosmetic points

- E-06 (lowered from Major in Phase 7): the domain-wall pinning and exchange-network explanation is an untested hypothesis, which the paper words as "may" and "a plausible explanation" (p. 8). The pinning term cannot lower a saturated moment (Ms is taken at 5 T), and the coercive field of LCO_0 (about 3.3 kOe, read from Fig. 6c) is the highest although its rocking width equals that of LCO_200; the paper itself ascribes the LCO_0 behaviour to oxygen-related lattice expansion (p. 8), so the data do not contradict it. What would resolve it: minor loops, Hc(T) or magnetic force microscopy on both films.
- D-07 (lowered from Major): the inference that LCO_400 has "a reduced effective mobility" cannot follow from a calculation that fixes the mobility (hSPH is ρ⁻¹ rescaled), and it needs the equal oxygen content of E-07; a hopping mobility is itself thermally activated, so a 0.09 eV difference in activation energy alone would give a factor of up to 32. The paper hedges it ("more likely", "consistent with") and says on p. 9 that "the present measurements do not allow the transport mechanism to be uniquely identified".
- D-08 (lowered from Major): the "3.9 % error" benchmark is one bulk point at a hole fraction of 1.7 x 10^-3, four orders above the films' (1.4 x 10^-7 to 3.4 x 10^-6); a factor 3 in μ moves S by only about 8 %, so the estimated S and PF stand as estimates, but "high reliability" is not shown.
- D-09 (Supported in Phase 7; was Partially Supported, Major): the power factor is calculated from ρ, as p. 10, the Fig. 8 caption and the SI heading state. Caveats: the title's unqualified "Thermoelectric Properties"; the author contributions credit "Seebeck measurements" that are not shown; PF of LCO_400 (5.5 x 10^-5 µW·cm⁻¹·K⁻²) is below LCO_200, so PF does not simply follow oxygen incorporation.
- A-08, A-09: the films have slight, unquantified relaxation; the volume error omits it.
- B-03: the O 1s lattice ordering is surface-weighted (the paper says so).
- C-04, D-10: the Ms comparison with ref. 1 and the PF comparison with ref. 36 could not be checked (record and abstract only); ref. 36's abstract describes films with incoherent growth on MgO.
- C-06: ref. 14, used to exclude surface ferromagnetism, concerns 1-10 unit cells; with three films a correlation test has no power; a dead layer thick enough to matter would be about 9 nm (calculation).
- C-07: "without oxygen vacancies" is not shown.
- D-01: LCO_0 at 303 K (1.05 x 10^5 Ω·cm) is at or above the maximum resistivity implied by the stated limit for a 30 nm film; values are labelled 300 K but measured from 303 K.
- D-02: two-terminal pressed contacts and geometry not given; contact resistance is probably small but not bounded; ref. 20 is a preprint on pellets.
- D-05: in every film the highest-temperature point lies off the trend (local Ea 0.55-2.1 eV against 0.1-0.4 eV), the refit without it gives Ea 0.24-0.27 (LCO_0), 0.20-0.23 (LCO_200), 0.34-0.37 eV (LCO_400); the Arrhenius label for LCO_400 (0.355 eV) is inconsistent with its SPH value (0.45 eV) and the data (0.42 eV).
- F-03: an expectation without evidence.
- Coercive-field values (1960, 2925 Oe) lie 0.15-0.3 kOe above the readings of Fig. 6c; Tc is drawn from the literature; the ρ(T) range is given as 300-350 K and as 300-355 K.
- Exponents and multiplication signs are lost in the text of pp. 2 and 8 of the PDF (for example "10 4 to 10 2", "1 105"); check the typesetting.
- Data are "available ... upon reasonable request"; no code.

## 5. Concerns raised at intake

None: a standard review, the intake question was not asked because the run was automated.

## 6. References

Of eight cited references on the reading list, content could be checked for five at the level of the abstract (Crossref abstracts, re-opened in Phase 7): ref. 12 supports its use for tensile strain and also reports a cation off-stoichiometry effect the paper does not discuss, with the authors of ref. 12 reading the unchanged Co valence as ruling out oxygen vacancies [C-002]; ref. 17 supports its use [C-003]; ref. 14 supports in part, as it concerns 1-10 unit cells [C-004]; ref. 20 supports in part (an apparatus for pellets) [C-010]; ref. 36's abstract does not contain the quoted number [C-007]. Refs. 1, 18 and 32 were reached only as bibliographic records, so the Ms comparison, the bulk thermopower benchmark and the mobility could not be checked [C-001, C-006, C-005]. All the paper's references for which a record was sought matched, except ref. 20 (author order) and refs. 30 and 34 (not found). Two outside sources were brought in [C-008, C-009]; both were read in full text in Phase 7 (C-008: the c = 3.767 Å passage and its reference to Mehta et al.; C-009: an 11.3 nm film with vacancies below 2 %, which is a different film from the paper's, so it is an analogy for a volume-fraction alternative, not a measurement on these films).

## 7. Methods

The growth, XRD, RSM, XPS and SQUID work are standard and mostly well described; the paper is open about the limits of XPS and of the standard transport instrument and chose a suitable method for high resistances. Gaps: one film per condition with no replicate; no uncertainty on mosaicity, Ms, ρ and Hc; FWHM, Ms normalization and in-plane parameters not described; no quantitative cation analysis shown; end points of ρ(T); and the calculated thermoelectric quantities (Topics 1-8 of 05_methods.md).

## 8. What would settle the open questions

1. La/Co by RBS or ICP-MS (as named on p. 10) with uncertainties, and an oxygen-sensitive measurement of LCO_200 and LCO_400. These two address I-1 and part of I-2, and would resolve the central premise.
2. Replicate films at 200 and 400 W, intermediate plasma powers, and a series at fixed power with different mosaicity; fitted rocking-curve widths with uncertainties. These address I-2.
3. The Seebeck measurements the authors appear to have, and a Hall measurement. These bear on D-07 to D-09.
4. Minor loops, Hc(T) or magnetic force microscopy; in-plane lattice parameters per film; ρ(T) on heating and cooling; Ms normalization. These bear on E-06 and the minor points.

The smallest set that would settle the most serious open question (I-1 and I-2) is items 1 and 2. No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: constant cation stoichiometry is maintained | established in part (near-surface XPS to about 5 %) |
| E-01: increased oxygen incorporation contracts the out-of-plane lattice | established |
| E-02: strengthened ferromagnetism up to 1.1 µB/u.c. | established |
| E-03: resistivity reduced about 25-fold | established |
| E-04: oxygen-deficiency-induced expansion accompanies weaker ferromagnetism and higher resistivity | established |
| E-05: reduced coherence further suppresses magnetism and transport | established in part (association in one pair) |
| E-08: oxygen incorporation and coherence as complementary degrees of freedom | established in part |
| D-09: power factor rises by more than an order of magnitude | established as a calculated quantity (from ρ and an assumed mobility, as the paper states) |
| F-02: resolves the apparent discrepancy | established in part (a candidate explanation) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Constant cation stoichiometry | 2 | Partially Supported | Major | Medium |
| A-02 | Same protocol for all films | 1 | Supported | none | Medium |
| A-03 | Atomically smooth LCO_400 | 1 | Supported | none | Medium |
| A-04 | Perovskite phase, single (001) orientation | 1 | Supported | none | Medium |
| A-05 | Out-of-plane lattice parameters | 1 | Supported | none | Medium |
| A-06 | Rocking-curve widths | 2 | Partially Supported | Major | Medium |
| A-07 | Meaning of the broader rocking curve | 1 | Supported | none | Medium |
| A-08 | In-plane lattice parameter equals the substrate | 1 | Partially Supported | Minor | Medium |
| A-09 | Similar unit-cell volume for LCO_200 and LCO_400 | 2 | Partially Supported | Minor | Medium |
| A-10 | Larger cOOP in LCO_0 suggests more oxygen deficiency | 2 | Supported | none | Medium |
| B-01 | Constant La/Co ratio within XPS sensitivity | 1 | Supported | none | Medium |
| B-02 | Predominantly Co3+, no Co2+ satellite | 1 | Supported | none | Medium |
| B-03 | Oxygen incorporation ordering from O 1s | 2 | Partially Supported | Minor | Medium |
| C-01 | Ferromagnetism near 85 K in the 10^-5 Torr films | 1 | Supported | none | Medium |
| C-02 | No transition in the 10^-6 Torr film | 1 | Supported | none | High |
| C-03 | Saturation magnetizations | 2 | Supported | none | Medium |
| C-04 | Agreement with the literature value | 1 | Cannot Evaluate | Minor | Low |
| C-05 | Coercive fields | 1 | Supported | none | Medium |
| C-06 | No correlation between AFM surface morphology and Ms | 2 | Partially Supported | Minor | Medium |
| C-07 | LCO_200 without oxygen vacancies | 2 | Unsupported | Minor | Medium |
| D-01 | 25-fold drop in resistivity from LCO_0 to LCO_200 | 2 | Partially Supported | Minor | Medium |
| D-02 | Linear I-V confirms ohmic contact | 1 | Partially Supported | Minor | Medium |
| D-03 | Substrate conduction negligible | 1 | Supported | none | High |
| D-04 | Thermally activated semiconducting behaviour | 1 | Supported | none | Medium |
| D-05 | Activation energies | 2 | Partially Supported | Minor | Medium |
| D-06 | Order of effective hole concentration | 1 | Supported | none | High |
| D-07 | Reduced mobility in LCO_400 | 2 | Unsupported | Minor | High |
| D-08 | "High reliability" of the Seebeck estimate | 2 | Partially Supported | Minor | Medium |
| D-09 | Power factor rises by more than an order of magnitude | 2 | Supported | none | Medium |
| D-10 | Comparison with Sr-doped films | 1 | Cannot Evaluate | Minor | Low |
| E-01 | Increased oxygen incorporation contracts the out-of-plane lattice | 2 | Supported | none | Medium |
| E-02 | Strengthened ferromagnetism up to 1.1 µB/u.c. | 2 | Supported | none | Medium |
| E-03 | Resistivity reduced about 25-fold | 2 | Supported | none | Medium |
| E-04 | Oxygen-deficiency-induced expansion accompanies weaker ferromagnetism and higher resistivity | 2 | Supported | none | Medium |
| E-05 | Reduced crystalline coherence suppresses magnetism and hinders transport | 2 | Partially Supported | Major | Medium |
| E-06 | Low-angle boundaries weaken exchange and pin domain walls | 2 | Unsupported | Minor | Medium |
| E-07 | Nearly identical cOOP indicates comparable oxygen incorporation | 2 | Partially Supported | Major | Medium |
| E-08 | Complementary degrees of freedom | 2 | Partially Supported | Major | Medium |
| F-01 | Multifunctionality from coupling of lattice, spin state and transport | 1 | Supported | none | Medium |
| F-02 | Resolution of the discrepancy between oxygen chemistry and functional response | 2 | Partially Supported | Major | Medium |
| F-03 | Broad applicability | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Russell et al., Understanding the Effects of Tensile Strain on the Structure and Magnetism of Stoichiometric LaCoO3 Films, Chemistry of Materials 38, … | metadata | unverified |
| C-002 | Huang et al., Manipulation of the Ferromagnetism in LaCoO3 Thin Films Through Cation-Stoichiometric Engineering, Advanced Electronic Materials 9, 2201… | abstract | confirmed |
| C-003 | Meng et al., Strain-induced high-temperature perovskite ferromagnetic insulator, Proceedings of the National Academy of Sciences 115, 2873 (2018) [ref… | abstract | confirmed |
| C-004 | Li et al., On the Emergence of Ferromagnetism in LaCoO3 Ultrathin Films, Advanced Functional Materials 34, 2406037 (2024) [ref. 14] | abstract | confirmed |
| C-005 | Wang et al., Correlation between the Structural Distortions and Thermoelectric Characteristics in La1-xAxCoO3 (A = Ca and Sr), Inorganic Chemistry 49,… | metadata | unverified |
| C-006 | Maignan et al., Sign change of the thermoelectric power in LaCoO3, European Physical Journal B 39, 145 (2004) [ref. 18] | metadata | unverified |
| C-007 | Viskadourakis et al., Thermoelectric properties of strained, lightly-doped La1-xSrxCoO3 thin films, Journal of Applied Physics 125, 055102 (2019) [ref… | abstract | confirmed |
| C-008 | A. O. Fumega and V. Pardo, Ferromagnetic and insulating behavior of LaCoO3 films grown on a (001) SrTiO3 substrate. A simple ionic picture explained a… | full_text | confirmed |
| C-009 | Q. Feng et al., Direct Imaging Revealing Halved Ferromagnetism in Tensile-Strained LaCoO3 Thin Films, arXiv:1906.03825 (2019) | abstract | confirmed |
| C-010 | S. Pailhès, B. Xu et al., High Resistivity measurements in [Cu(x-SPhCO2H)]n: Influence of the Carboxylic Group Position (x = o, m, p) on the Electroni… | abstract | confirmed |
| C-011 | Fuchs et al., Tuning the magnetic properties of LaCoO3 thin films by epitaxial strain, Physical Review B 77, 014434 (2008) [ref. 10] | metadata | unverified |
| C-012 | Moram and Vickers, X-ray diffraction of III-nitrides, Reports on Progress in Physics 72, 036502 (2009) | metadata | unverified |
| C-013 | Sawicki, Stefanowicz and Ney, Sensitive SQUID magnetometry for studying nanomagnetism, Semiconductor Science and Technology 26, 064006 (2011) | metadata | unverified |
| C-014 | Chaikin and Beni, Thermopower in the correlated hopping regime, Physical Review B 13, 647 (1976) | metadata | unverified |
| C-015 | Koshibae, Tsutsui and Maekawa, Thermopower in cobalt oxides, Physical Review B 62, 6869 (2000) | metadata | unverified |
| C-016 | Shard, Practical guides for x-ray photoelectron spectroscopy: Quantitative XPS, Journal of Vacuum Science & Technology A 38, 041201 (2020) | metadata | unverified |
| C-017 | Sterbinsky et al., Local atomic and electronic structures of epitaxial strained LaCoO3 thin films, Physical Review B 85, 020403 (2012) [ref. 28] | metadata | unverified |
| C-018 | Yan, Zhou and Goodenough, Ferromagnetism in LaCoO3, Physical Review B 70, 014402 (2004) [ref. 13] | metadata | unverified |
| C-019 | Señarı́s-Rodrı́guez and Goodenough, LaCoO3 Revisited, Journal of Solid State Chemistry 116, 224 (1995) [ref. 8] | metadata | unverified |
| C-020 | Biskup et al., Insulating Ferromagnetic LaCoO3-d Films: A Phase Induced by Ordering of Oxygen Vacancies, Physical Review Letters 112, 087202 (2014) [r… | metadata | unverified |
| C-021 | Mehta et al., Long-range ferromagnetic order in LaCoO3-d epitaxial films, Physical Review B 91, 144418 (2015) [ref. 16] | metadata | unverified |
| C-022 | Wu et al., Strain-oxygen vacancies coupling in topotactic (La,Sr)CoO3-d thin films, Applied Surface Science Advances 24, 100644 (2024) [ref. 21] | metadata | unverified |
| C-023 | Sun et al., Oxygen content dependence of the transport property of La2/3Sr1/3CoO3-d film, Journal of Applied Physics 90, 2831 (2001) [ref. 22] | metadata | unverified |
| C-024 | Cai, Wu and Gao, Effect of oxygen content on structural and transport properties in SrTiO3-d thin films, Chemical Physics Letters 467, 313 (2009) [ref… | metadata | unverified |
| C-025 | Lee, Seo, Choi and Rouleau, Growth control of oxygen stoichiometry in homoepitaxial SrTiO3 films by pulsed laser epitaxy, Scientific Reports 6, 19941 … | metadata | unverified |
| C-026 | Perez-Casero et al., Thin films of oxygen-deficient perovskite phases by pulsed-laser ablation of strontium cobaltite, Physical Review B 75, 165317 (2… | metadata | unverified |

## Appendix C: Limits of this review

- The full text of refs. 1, 12, 14, 17, 18, 32 and 36 was not reached (publisher pages are not reachable from this environment). Refs. 1, 18 and 32 were reached as records only; refs. 12, 14, 17, 20 and 36 as abstracts; the two outside preprints (C-008, C-009) in full text in Phase 7.
- The benchmark sources for the ad hoc checklist items were reached as records only and are unverified judgement.
- Values read from plots (Figs. 3c, 4, 5, 6, 7b) were read from 300 dpi crops with the stated reading uncertainties; the FWHM was digitized by colour masks and may differ from the authors' fit.
- Ref. 16's c = 3.767 Å is known only through a secondary source.
- The bulk pseudocubic parameter of LaCoO3 (3.805 Å) used in a sensitivity estimate is recalled, not opened.
- The raw data and the ICP-MS, EDX and RBS results were not available.
- Phase 7 was run in a fresh sub-agent; see 07_verification.md.
- The Phase 7 sub-agent could see its model (Claude Sonnet 5.5) but no reasoning-effort setting, so its effort is recorded as "none exposed" in run.json.
