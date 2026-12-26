# Review of "Emergent magnetism, heavy electrons and pressure-induced reentrant superconductivity in the iron substituted 4d transition-metal sulfides"

| | |
|---|---|
| Paper | arXiv:2609.12351v1 (listed journal version: Advanced Science, doi:10.1002/advs.77431; its supplement was used) |
| Notices on the paper | none found (arXiv abstract page and Crossref record; the publisher's page was not reachable) |
| Review | standard; 2026-12-23 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: high |
| Tool | Claude Code 2.1.356 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports weak ferromagnetism in the superconductor Rh17S15, its change into a spin glass with Fe substitution, a large rise of the Sommerfeld coefficient γ to 312 mJ mol⁻¹K⁻² at x = 0.67, superconductivity that returns or appears under pressure, and a suggestion of spin-fluctuation pairing. The transport observations largely stand: Tc falls with Fe, glassy freezing appears, and superconductivity is found above about 80 GPa in two doped compositions. The three most prominent interpretations do not. The value 312 comes from a fit above 8 K that the paper's own data fall far below, to about half at 2 K. The room-temperature ferromagnetism is at a parts-per-million level, was reported before, and is not shown to be intrinsic. No measurement probes the pairing mechanism. The single most important reason is the first: the heavy-electron headline and the ranking behind it rest on an extrapolation that the supplement itself contradicts (D-05).

**In plain language.** The authors added iron to a rhodium sulfide that superconducts and measured how it changes. They do see that iron creates a "frozen" kind of magnetism and that very high pressure produces superconductivity. The claim that the electrons become extraordinarily "heavy" is not borne out by their own low-temperature data. Whether the weak room-temperature magnetism belongs to the material itself, and what binds the superconducting electrons, remain open.

## 2. What the paper establishes

- **Ambient-pressure transport.** Tc decreases from 5.3 K to 1.85 K between x = 0 and 0.48 and is absent to 0.4 K at x = 0.67 (C-01, C-02). Upturns with minima at 33 and 35 K appear at x = 0.27 and 0.34 and vanish at higher x (C-05, C-06). The upturn is consistent with Kondo-like scattering over a narrow range and is partly reduced by field (C-07, C-08). Hall slopes at 10 K are negative (C-03) and low-field magnetoresistance is negative (C-10).
- **Thermodynamics.** Jumps at Tc show bulk superconductivity at x = 0 and 0.1 (D-01). The parent γ = 113 mJ mol⁻¹K⁻² agrees with independent work (D-02).
- **Magnetism.** A hysteresis loop exists at 300 K in the parent crystal (E-02); ZFC/FC splitting and a frequency-dependent ac peak support glassy freezing in the doped crystals, best at x = 0.67 (E-07, E-08).
- **Pressure.** Superconductivity returns above 80 GPa at x = 0.27 with Tc near 4–5 K (F-03) and appears at x = 0.67, reaching 4.5 K at 130.9 GPa (F-06). The parent keeps its cubic cell across the onset of its high-pressure superconductivity (F-04).
- **Calculations and samples.** Flat bands and sharp DOS peaks near the Fermi level (A-02) and a band γ of about 35 (A-03). The doped crystals keep the parent structure (B-04).

Methods done well: absolute magnetisation loops at many temperatures and compositions are shown in the supplement, together with the raw C(T) curves and fit windows, which is what allows the trends to be checked; the sample-holder background is measured and subtracted; the pressure study uses closely spaced pressures with field and current dependence.

## 3. Main problems

### 3.1 Critical

#### I-1: The heavy-electron values and ranking are not supported by the specific heat (D-05, D-07, D-08, D-06, D-03, G-02)

The γ of 312 at x = 0.67 is the intercept of a fit over 8–15 K (SI Fig. S14g). Below 8 K the data leave that curve: digitised C/T is about 310 at 8 K, 250 at 5 K and 150 ± 30 at 2 K. The window starts just above Tf = 7 K, where the broad magnetic anomaly of a spin glass is expected to extend and add to the electronic term [C-013]. So 312 is contradicted (D-05), and so are m* = 45 m0 (D-06) and the rank "second only to LiV2O4" (D-08).

For x = 0.27–0.48 the total C/T is larger than in the parent, but the excess can be Fe spin entropy: at x = 0.27 it amounts to 0.87 J mol⁻¹K⁻¹ up to 10 K, against 1.6–3.6 J mol⁻¹K⁻¹ available from 0.27 Fe. An electronic mass enhancement by Fe is therefore not shown (D-07). The comparisons are also per mole of a formula unit with 17 transition-metal atoms. Per atom, x = 0.67 gives at most 18 mJ K⁻², against about 214 for LiV2O4 [C-003] and 255 for Ca2−xSrxRuO4 [C-005] (D-03, D-08). What remains of "heavy-fermion features" is the moderate, previously known enhancement of the parent (G-02).

Resolution: C(T, H) to below 0.5 K, with the magnetic part separated, quoted per transition-metal atom.

#### I-2: Intrinsic or new ferromagnetism is not established (E-01)

The saturating component in the parent is about 10⁻⁵ µB per Rh, the moment of roughly 1.6 ppm by mass of metallic iron (Fig. 3e; SI S4h). It hardly changes from 10 to 300 K (SI S5d), and no ordering temperature is shown. The same hysteresis was published before, in work sharing authors with this paper [C-001]; its argument against impurities considers an impurity at one per ten formula units, not parts per million. Its four crystals from different batches do not exclude a source common to all of them: 99.99 % starting materials can carry up to 100 ppm of impurities. Trace contamination, including from handling [C-011], is not excluded, and the doping argument offered against it fails (I-4). The MOKE loops confirm a surface signal, not its origin (E-03).

Resolution: Rh-edge XMCD on a cleaved crystal and trace-Fe analysis of the same crystals.

#### I-3: The pairing mechanism is not probed (G-04)

The route to "likely mediated by the intrinsic spin fluctuations" runs through the magnetism, the mass enhancement, a Uemura plot built on one-band estimates and an Hc2 extrapolation. None measures spin fluctuations or the gap. Tc falling with Fe is expected for magnetic pair breaking in an ordinary superconductor. Published studies of the parent disagree on the gap: NMR concluded s-wave [C-008], thermal conductivity nodeless multigap [C-006], penetration depth line nodes [C-007]. The paper does not discuss the two nodeless results.

Resolution: NMR 1/T1T above Tc or neutron spectroscopy, with a gap-symmetry probe on doped crystals.

### 3.2 Major

#### I-4: The room-temperature trend with Fe is reversed in the absolute data (E-04, E-05, E-06)

Fig. 3f normalises each loop to its value at 2000 Oe. The absolute loops in the supplement show a saturating 300 K component of about 4×10⁻⁴ emu/g at x = 0, 3×10⁻² at 0.10, 1×10⁻² at 0.27, 1.3×10⁻³ at 0.34 and 3×10⁻³ at 0.48 (read to about ±30 %). So the signal does not "gradually" weaken (E-04), and the inference that it is therefore intrinsic does not follow (E-05). Fe clearly changes the magnetism and produces freezing, but tuning of an intrinsic ferromagnetism is not shown (E-06).

Resolution: background-subtracted saturation moments against x for several crystals each.

#### I-5: The exchange mechanism of the glass is assumed (E-09)

Competing random interactions are the textbook condition for a metallic spin glass [C-013], but no coupling is measured or calculated and no Curie-Weiss parameters are given for doped samples. The narrower statement is that the freezing is consistent with such competition.

#### I-6: The topological assignment, and with it the origin of the enhancement, does not hold as stated (A-06, G-01)

The indices (1;011) single out one cubic axis. The threefold axis of Pm-3m permutes the three weak indices, so they must be equal [C-010]. No Wilson loops are shown (A-06). The enhancement of γ over the band value is supported, but "arising from the flat topological band" is not (G-01); part of the factor of 3 is electron-phonon mass (A-04).

#### I-7: Coherence temperature (C-11)

T* = 7 K rests on a maximum of about 0.1 % in ρ(T) of a crystal with Fe on 1.6 % of the metal sites. A broad resistivity maximum above Tf is known for dilute spin-glass alloys from Kondo–RKKY competition [C-014]. Kondo-lattice coherence is not shown.

#### I-8: What the pressure data show about suppression and reentrance (F-01, F-02)

The doped high-pressure curves end at 2 K, about the ambient Tc of x = 0.27, so its suppression is not traced; the parent's is traced in ref. 19 [C-001]. Reentrance is shown here only for x = 0.27. x = 0.67 has no ambient superconductivity to re-enter, and the pristine reentrance is an earlier result. The narrower statement: superconductivity returns (x = 0.27) or is induced (x = 0.67) above about 80 GPa.

#### I-9: Pauli-limit excess (F-08)

Measured Hc2 reaches about 6 T at 2 K. The 9.9 T is the zero-temperature value of an empirical fit. The orbital estimate from the measured slope is 7.7 ± 1 T [C-016], below the weak-coupling 8.3 T, and a coupling-enhanced Pauli limit would be near 10 T [C-009]. "Unusual superconductivity" does not follow.

## 4. Minor and cosmetic points

- A-01: only one highlighted band crosses EF on the plotted path.
- A-04: the factor of 3 includes the phonon enhancement.
- A-05, A-07: surface-state and enforced-semimetal statements lack dispersions and representation analysis.
- B-01, B-03: EPMA values and doped lattice parameters are not given.
- B-02, B-05: maps and XRD exclude only coarse segregation and percent-level phases.
- C-04: the single-band Hall number is not a carrier density in this multiband metal.
- C-09, C-12: the square-root alternative is not shown; resonance splitting is not demonstrated.
- C-13: only x = 0.27 changes MR sign; x = 0.34 and 0.67 stay negative.
- D-04: the m* formula is not stated.
- D-09, D-10, D-11: ΘD, λ and the Uemura placement depend on fit window or one-band assumptions.
- F-05: a weak negative slope is not an insulating state.
- F-07: transport does not establish bulk superconductivity.
- G-03: cubic symmetry does not exclude frustration.
- G-05, G-06, G-07, G-08: local moments, DFT+U origin, band flattening and hole doping are not established.
- G-09: superconducting phases at 5.5 and 6 K are reported in meteorites [C-017].
- G-10: the topological-Kondo outlook rests on A-06 and C-11.
- Cosmetic: the Fig. 3 caption labels panel d as "f"; the Fig. 3f legend reads 0.09 for 0.10; the text cites Fig. S17 for the DFT+U results (Fig. S18); the SI Fig. S3 caption reads CeCoIn6.

## 5. Concerns raised at intake

None: standard review.

## 6. References

The list has 64 entries; 59 of the 61 with a DOI match their Crossref records (refs. 43 and 56 have author-name errors), and none carries a correction or retraction notice. Of those read for this review:

- Ref. 19 [C-001] supports the earlier hysteresis and the parent's pressure behaviour; it does not name ferromagnetic-fluctuation pairing, and it reports that dilute Fe suppresses hysteresis, unlike the absolute data here. Preprint read.
- Ref. 46 [C-002] supports γ ≈ 420 for LiV2O4, not a ranking.
- Ref. 9 [C-004] supports heavy-mass behaviour in ruthenates, at a much larger γ per atom [C-005].
- Ref. 45 [C-006] supports γ; its nodeless-gap conclusion is not discussed.
- Ref. 17 [C-007] supports natural occurrence, not the "highest Tc" ranking.
- Ref. 24 [C-008] (abstract) supports the mass enhancement; its s-wave conclusion is not discussed.

Refs. 19 and 45 share authors with this paper, so their agreement is not independent confirmation.

## 7. Methods

- **Specific heat:** sound for the parent; for doped samples no magnetic term is separated and the x = 0.67 fit misses its own low-temperature data.
- **Magnetometry and MOKE:** holder background handled and absolute loops shown; no trace analysis, MOKE control or repeat crystals in this paper.
- **Composition and structure:** EDX, XPS (Rh, S) and XRD support the phase; EPMA values and lattice parameters are missing.
- **Transport and Hall:** clear raw behaviour; one-band analysis feeds m*, T_F and the Uemura plot.
- **High pressure:** dense pressure coverage; no medium or run count stated and no magnetic probe.
- **Calculations:** basic settings stated; topology and DFT+U claims lack supporting output.
- **Uncertainty and availability:** one set of curves per composition, few error bars, no data-availability statement in the arXiv version.

## 8. What would settle the open questions

In order of weight. Items 1 and 2, with NMR or neutron data for item 3 or withdrawal of that claim, form the smallest set that resolves the Critical findings.

1. Specific heat of all compositions to below 0.5 K in zero and high field; electronic γ per transition-metal atom.
2. Rh L-edge XMCD and ICP-MS trace Fe on the measured crystals; saturation moments for several crystals per composition.
3. Spin-fluctuation (NMR 1/T1T, neutrons) and gap-symmetry measurements on parent and doped crystals.
4. Wilson loops and representation analysis of the calculated bands.
5. Low-pressure points below 0.3 K, a second pressure run, ac susceptibility under pressure, Hc2 below 0.5 K.
6. Deposited data with crystal counts and uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-05: γ reaches 312 at x = 0.67 | contradicted |
| D-07: Fe doping enhances γ and m* | not established |
| D-08: second only to LiV2O4 | contradicted |
| E-01: emergence of novel ferromagnetism | not established |
| E-06: ferromagnetism tuned by Fe | established in part |
| E-08: spin glass ground state | established |
| E-09: competing FM and AFM exchange | established in part |
| F-01: superconductivity first suppressed | established in part |
| F-02: reentrant in pristine and doped | established in part |
| G-01: γ from flat topological band and correlations | established in part |
| G-02: possible heavy-fermion features | established in part |
| G-04: spin-fluctuation-mediated pairing | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two bands cross the Fermi level (EF) with pronounced… | 1 | Contradicted | Minor | High |
| A-02 | Flat band regions near EF, highlighted along the R-X-M-R… | 1 | Supported | none | High |
| A-03 | The electronic specific heat coefficient is estimated to be… | 1 | Supported | none | Medium |
| A-04 | the experimental specific coefficient is 3 times larger than… | 2 | Partially Supported | Minor | Medium |
| A-05 | Surface state calculations for the (001) termination reveal multiple… | 2 | Unsupported | Minor | Medium |
| A-06 | the system is in a strong topological phase characterized… | 2 | Contradicted | Major | High |
| A-07 | conclusively identifies Rh17S15 as an enforced semimetal wherein the… | 2 | Unsupported | Minor | Medium |
| B-01 | The doping levels were cross-verified with the electron probe… | 1 | Cannot Evaluate | Minor | High |
| B-02 | EDX elemental mapping confirms the homogeneous spatial distribution of… | 1 | Partially Supported | Minor | High |
| B-03 | The diffraction peaks of Rh17-xFexS15 (x = 0.67) are… | 1 | Unsupported | Minor | Medium |
| B-04 | the crystal structure of Rh17-xFexS15 is essentially retained upon… | 1 | Supported | none | High |
| B-05 | with no impurity phases formed. | 1 | Partially Supported | Minor | Medium |
| C-01 | Tc), defined as the onset temperature of superconductivity, is… | 1 | Supported | none | High |
| C-02 | For x = 0.67, no superconductivity is observed down… | 1 | Supported | none | High |
| C-03 | the ρyx curves at 10 K for all samples… | 1 | Supported | none | High |
| C-04 | the carrier density ne initially increases with doping and… | 1 | Partially Supported | Minor | Medium |
| C-05 | a resistivity upturn appears in the ρ-T curves of… | 1 | Supported | none | High |
| C-06 | this upturn disappears for x = 0.48 and x… | 1 | Supported | none | Medium |
| C-07 | a clear-cut logarithmic increase in resistivity with decreasing temperature,… | 2 | Supported | none | Medium |
| C-08 | this resistivity upturn is suppressed by the application of… | 1 | Supported | none | High |
| C-09 | these mechanisms are unlikely to be the dominant origin… | 2 | Partially Supported | Minor | Medium |
| C-10 | samples with x = 0.27, 0.34, and 0.67 display… | 1 | Supported | none | High |
| C-11 | We therefore identify T* = 7 K as the… | 3 | Unsupported | Major | Medium |
| C-12 | reflecting the splitting of the Kondo resonance induced by… | 2 | Unsupported | Minor | Medium |
| C-13 | which crosses over to positive MR at higher fields. | 1 | Contradicted | Minor | High |
| D-01 | A characteristic jump associated with the superconducting transition at… | 1 | Supported | none | High |
| D-02 | The fitting yields γ = 113 mJ mol−1 K−2… | 1 | Supported | none | High |
| D-03 | This value is remarkably large among d-electron based materials… | 3 | Unsupported | Major | Medium |
| D-04 | For Rh17S15, the calculated m* reaches 28 m0 | 2 | Partially Supported | Minor | Medium |
| D-05 | At a doping level of x = 0.67 in… | 3 | Contradicted | Critical | High |
| D-06 | At x = 0.67, m* is enhanced to 45… | 3 | Contradicted | Major | High |
| D-07 | Fe doping results in a further enhancement of both… | 3 | Unsupported | Critical | Medium |
| D-08 | second only to the well-documented d-electron heavy-fermion material LiV2O4. | 3 | Contradicted | Critical | High |
| D-09 | ΘD remains nearly constant up to x = 0.34… | 1 | Partially Supported | Minor | High |
| D-10 | λe-p decreases gradually, mirroring the suppression trend of Tc | 2 | Partially Supported | Minor | High |
| D-11 | Rh17-xFexS15 samples with x ≤ 0.67 fall well within… | 2 | Partially Supported | Minor | Medium |
| E-01 | Here we report the emergence of novel ferromagnetism in… | 3 | Unsupported | Critical | Medium |
| E-02 | A clear hysteresis loop is seen for Rh17S15 at… | 1 | Supported | none | High |
| E-03 | The presence of WFM is further corroborated by the… | 2 | Partially Supported | Minor | Medium |
| E-04 | With increasing x, the room-temperature WFM gradually weakens and… | 2 | Contradicted | Major | High |
| E-05 | This observation also confirms that the WFM in Rh17S15… | 3 | Unsupported | Major | High |
| E-06 | the ferromagnetism can be tuned via Fe substitution at… | 2 | Partially Supported | Major | Medium |
| E-07 | for x ≥ 0.27, the ZFC and FC branches… | 1 | Supported | none | High |
| E-08 | leading to a spin glass ground state | 2 | Supported | none | Medium |
| E-09 | induced by the competing ferromagnetic and antiferromagnetic exchange interactions. | 2 | Partially Supported | Major | Medium |
| F-01 | upon applying pressure, superconductivity is first suppressed | 2 | Partially Supported | Major | Medium |
| F-02 | under high pressures, however, we observe the reentrant superconductivity… | 2 | Partially Supported | Major | High |
| F-03 | Above 80 GPa, resistivity drops sharply and superconductivity reemerges,… | 2 | Supported | none | High |
| F-04 | a structural transition as the origin of high-pressure superconducting… | 2 | Supported | none | Medium |
| F-05 | Between P1 and P2, the curves switch to insulating… | 2 | Partially Supported | Minor | Medium |
| F-06 | At higher pressures, zero-resistance superconductivity is observed, with the… | 2 | Supported | none | High |
| F-07 | The bulk nature of the observed superconductivity for x… | 2 | Unsupported | Minor | High |
| F-08 | This value is marginally higher than the weak-coupling Pauli… | 3 | Unsupported | Major | Medium |
| G-01 | characterized by an enhanced Sommerfeld coefficient γ arising from… | 2 | Partially Supported | Major | Medium |
| G-02 | possible heavy-fermion features in these frustration-free, d-based superconductors | 3 | Partially Supported | Major | Medium |
| G-03 | Rh17S15 possesses a highly symmetric cubic structure, disfavoring any… | 2 | Unsupported | Minor | High |
| G-04 | suggest that the superconductivity in this system is likely… | 3 | Unsupported | Critical | High |
| G-05 | the pronounced Curie-Weiss-like increase in susceptibility with decreasing temperature… | 2 | Partially Supported | Minor | Medium |
| G-06 | This finding strongly supports the notion that the local… | 2 | Unsupported | Minor | High |
| G-07 | When correlation effects are incorporated, the electronic bands become… | 2 | Unsupported | Minor | High |
| G-08 | Fe doping can introduce holes and push the system… | 2 | Unsupported | Minor | Medium |
| G-09 | this material clinches the highest superconducting Tc (= 5.0… | 1 | Contradicted | Minor | Medium |
| G-10 | could be further enriched by band topology in the… | 3 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. Xu et al., Abnormal normal state and pressure-driven reentrant superconductivity in the heavy d-electron superconductor Rh17S15, arXiv:2502.12416 (preprint of Phys. Rev. B 111, L161113, 2025) | full_text | confirmed |
| C-002 | S. Kondo, D. C. Johnston, C. A. Swenson et al., LiV2O4: a heavy fermion transition metal oxide, Phys. Rev. Lett. 78, 3729 (1997) | abstract | confirmed |
| C-003 | D. C. Johnston, C. A. Swenson, S. Kondo, Specific heat (1.2-108 K) and thermal expansion measurements of the 3d heavy fermion compound LiV2O4, Phys. Rev. B 59, 2627 (1999) | full_text | confirmed |
| C-004 | S. Nakatsuji et al., Heavy-mass Fermi liquid near a ferromagnetic instability in layered ruthenates, Phys. Rev. Lett. 90, 137202 (2003) | abstract | confirmed |
| C-005 | O. Friedt et al., Strongly enhanced magnetic fluctuations in a large-mass layered ruthenate, Phys. Rev. Lett. 93, 147404 (2004) | full_text | confirmed |
| C-006 | J. Y. Nie et al., Superconducting gap structure of the miassite Rh17S15: nodal or nodeless, arXiv:2405.08633 (2024); Phys. Rev. B 111, 174505 (2025) | full_text | confirmed |
| C-007 | H. Kim et al., Unconventional nodal superconductivity in miassite Rh17S15, arXiv:2306.00261 (2023); Commun. Mater. 5, 17 (2024) | full_text | confirmed |
| C-008 | T. Koyama et al., Electron correlations in superconductor Rh17S15 studied by 103Rh NMR and specific heat measurements, J. Phys. Soc. Jpn. 79, 114723 (2010) | abstract | confirmed |
| C-009 | H. R. Naren, A. Thamizhavel, S. Auluck, R. Prasad, S. Ramakrishnan, '17-15' superconductivity: Rh17S15 and Pd17Se15, arXiv:1011.4809 (2010) | full_text | confirmed |
| C-010 | L. Fu, C. L. Kane, Topological insulators with inversion symmetry, Phys. Rev. B 76, 045302 (2007) | full_text | confirmed |
| C-011 | D. W. Abraham, M. M. Frank, S. Guha, Absence of magnetism in hafnium oxide films, Appl. Phys. Lett. 87, 252502 (2005) | abstract | confirmed |
| C-012 | J. A. Mydosh, Spin glasses: redux: an updated experimental/materials survey, Rep. Prog. Phys. 78, 052501 (2015) | abstract | corrected |
| C-013 | N. Tahriri, V. Mahdikhah, J. Abouie, D. Vashaee, Spin glasses: disorder, frustration, and nonequilibrium complexity, arXiv:2512.19818 (2025) | full_text | corrected |
| C-014 | B. Gorshunov et al., Charge localization due to RKKY interaction in the spin glass AuFe, arXiv:cond-mat/0609547 (2006) | full_text | confirmed |
| C-015 | E. Şaşıoğlu, C. Friedrich, S. Blügel, Effective Coulomb interaction in transition metals from constrained random-phase approximation, Phys. Rev. B 83, 121101 (2011) | full_text | confirmed |
| C-016 | N. R. Werthamer, E. Helfand, P. C. Hohenberg, Temperature and purity dependence of the superconducting critical field, Hc2. III, Phys. Rev. 147, 295 (1966) | abstract | confirmed |
| C-017 | J. P. Wampler et al., Superconductivity found in meteorites, Proc. Natl. Acad. Sci. USA 117, 7645 (2020) | full_text | confirmed |
| C-018 | P. Bag, P. R. Baral, R. Nath, Cluster spin-glass behaviour and memory effect in Cr0.5Fe0.5Ga, arXiv:1810.03890 (2018) | full_text | confirmed |

## Appendix C: Limits of this review

- The publisher's page was refused by the network proxy. The text and supplement of the published version were obtained from Europe PMC; the review is of arXiv v1.
- Values marked as read or digitised come from figures; no raw data were available.
- Refs. 29, 34, 35 and 64 were not opened; no negative verdict rests on them.
- Six sources were read at abstract level only (Appendix B). Preprints stand in for several journal versions.
- The XRD detection limit quoted in B-05 and the saturation magnetisation of iron used in E-01 (218 emu/g) are textbook values from recollection, not checked sources.
- The expectation of a magnetic probe for bulk superconductivity under pressure, and of a stated pressure medium, is judgement without a benchmark opened.
- No calculation was rerun; the electronic-structure checks use the plotted results and symmetry.
