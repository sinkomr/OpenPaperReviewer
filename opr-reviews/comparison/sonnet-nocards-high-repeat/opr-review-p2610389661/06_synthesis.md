# Review of "Coexistence of superconductivity and magnetic order in BaFe$_2$S$_3$: evidence for orbital-selective delocalization"

| | |
|---|---|
| Paper | arXiv:2610.38966v1 (28 Oct 2026), including the Supplementary Information bound into the PDF |
| Notices on the paper | none found on the arXiv landing page (checked 2026-12-15) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified for an ablation test: technique and claim checklist cards removed, core cards kept |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Citation verification is partial: every outside source was looked up, but 15 of the 20 sources were read at abstract level or at metadata level only, and two could not be matched or reached (see Appendix B and 07_verification.md). Phases were all run by one agent; no sub-agents were used.

## 1. Summary

The paper combines single-crystal XRD (six pressures to 16.5 GPa), powder neutron diffraction (four pressures to 9.9 GPa), Fe Kbeta XES (to 20 GPa, 300 K) and resistivity (seven pressures to 12 GPa) on BaFe2S3 and concludes that superconductivity and long-range stripe order coexist, and that the contrast between a falling local moment and a constant ordered moment points to orbital-selective delocalization. The measurements themselves are mostly sound as reports of what was seen: a Pb21m to Cmcm change between 0.3 and 1.5 GPa, a stripe magnetic reflection that persists to a nominal 7.7 GPa and is absent at 9.9 GPa, an XES-derived moment that falls steadily with pressure, and resistive downturns at 7.5 and 8.2 GPa. The conclusions do not follow. Coexistence is inferred from an overlap of pressure windows measured on different samples, cells, media and pressure scales (Tables S1 and S2 imply the neutron scale is about 1.5 GPa lower than the XRD scale at 5.5 and 7.7 GPa), and the superconducting evidence is a 3% drop at 7.5 GPa and a 58% drop at 8.2 GPa without zero resistance, field dependence or shielding. Orbital selectivity is not tested by any orbital-resolved probe, and the paper's own Fig. 3b shows the local and ordered moments meeting near 7.7 GPa when read on the axes it draws. The single most important reason is that no experiment measures magnetic order and superconductivity in the same sample at the same pressure.

**In plain language.** The authors squeezed a crystalline iron compound and watched how its structure, magnetism and electrical resistance change. They saw magnetism persist up to a high pressure, saw the electrical resistance drop at two pressures that they take as superconductivity, and saw an X-ray signal linked to the size of the iron magnetic moment fall. From this they argue that magnetism and superconductivity exist together and that different electrons in the iron atoms behave differently. The experiments were done on different samples and pressure scales, and none shows the two phenomena in the same sample, so the claim of coexistence and the explanation are possible but not shown.

## 2. What the paper establishes

- The ambient low-temperature symmetry lowering and its loss on compression to 1.5 GPa (A-01, A-03), and Cmcm at 5.5 to 16.5 GPa with no sign of a further transition at those pressures (A-04). Refinement statistics and deposited CIFs allow this to be checked.
- A magnetic reflection at the stripe wave vector is present at 2, 5.5 and 7.7 GPa (nominal, Pb scale) and absent at 9.9 GPa, with a moment of 1.3 to 1.4 muB (+/- 0.2) at the three lower pressures (B-01, B-02 in its narrow form). This extends earlier neutron work from below 3 GPa to 7.7 GPa.
- The XES satellite weight decreases with pressure (C-02, C-03, C-04): about half the ambient value at 5 GPa, 0.3 to 0.45 at 7 to 9.4 GPa, about 0.2 above 12 GPa on the authors' IAD scale. The resistivity changes from insulating to metallic with pressure and shows incomplete metallization near 7.5 to 8.2 GPa (D-01, D-02).
- Numbers that can be recomputed agree: the Table S1 volumes, the midpoint arithmetic (6.5 +/- 1 and 9.0 +/- 0.8 GPa), the A coefficients, and the plotted S/S0 values against the text (07_verification.md).
- The Discussion states the limits honestly: no probe is orbital-resolved, the IAD is also sensitive to covalency, and the orbital picture is 'the most natural interpretation ... rather than a direct measurement' (F-06).
- Structural and neutron data are archived (CCDC and ILL DOIs).

## 3. Main problems

### 3.1 Critical

**Coexistence is not shown (E-02, E-03) and the superconducting evidence at 7.5 GPa is not established (D-03); related: D-04, B-04, F-03.** The text and abstract state that superconductivity 'sets in while long-range antiferromagnetic order is still present, showing that the two phases coexist'. The two properties were measured in separate experiments (a crystal in a DAC with Daphne 7373 and a ruby gauge for transport; ground powder in a Paris-Edinburgh press with ethanol-methanol and a Pb gauge for neutrons), at different temperatures and on different scales. Order is detected at a nominal 7.7 GPa; superconductivity-like downturns occur at nominal 7.5 and 8.2 GPa; the pressure at which order disappears between 7.7 and 9.9 GPa is not measured. Cell volumes in Tables S1 and S2 put the neutron 7.7 GPa at about 6.2 GPa on the XRD scale, and the ruby gauge alone has 0.4 GPa uncertainty at 8 GPa. Phase separation in a pressure-inhomogeneous sample, the main ordinary alternative, is dismissed by a citation to a different compound rather than by a volume-fraction measurement (F-03). The superconducting evidence is itself thin: at 7.5 GPa a 3% decrease after a resistive maximum (D-03, Unsupported); at 8.2 GPa a 58% decrease that does not reach zero, with no field or current dependence or susceptibility (D-04, Partially Supported). Earlier work on this compound used field and current dependence, zero resistance and a 64% shielding fraction [C-001]. What would resolve it is in Section 8.

### 3.2 Major

**Orbital selectivity is compatible but untested (F-01, C-06, C-05, C-07).** The conclusion rests on the contrast between S/S0 from XES at 300 K and the neutron ordered moment at 10 to 20 K. The two probes use different cells, media, pressure scales and units. On the axes the paper draws (4 muB on the left matches S/S0 = 1 on the right, the convention of the authors' BaFe2Se3 work [C-004]), the local moment at 7.1 GPa (S/S0 = 0.30, about 1.2 muB) equals the ordered moment of 1.3 muB at 7.7 GPa, so there is no excess local moment to 'decouple'. The headline 'nearly 80%' reduction is reached only at 12 GPa and above (S/S0 about 0.15 to 0.25), where the paper reports no order and no superconductivity; at 7 to 9.4 GPa the figure shows 55 to 70% (C-05). The IAD is referenced to FeS2, a compound of different Fe coordination, and its covalency sensitivity is not controlled; the SI promised for the XES details has no XES section (C-07). Alternatives such as a one-orbital Mott transition with fluctuation-reduced ordered moment, covalency changes in the satellite, and the 300 K versus 10 K mismatch are not tested.

**Pressure scales and the superconducting window (B-04, D-05, E-01, H-03).** Stated uncertainties of 0.2 to 0.3 GPa (Pb fit) do not include the 1.5 GPa disagreement with the XRD volumes at 5.5 and 7.7 GPa, the Pb EOS range limit of 8.9 GPa and 80 K [C-010], or the solid state of Daphne 7373 above 2.2 GPa. The superconducting window (6.5 to 9.0 GPa) lies 2 to 4 GPa below the reports of 10 to 15 GPa in refs 9 and 11 [C-001, C-005], and no downturn is shown at 12 GPa; the paper does not discuss this difference.

**Constant ordered moment and 'abrupt' loss (B-02).** The moment comes from one weak magnetic reflection on two instruments with R(mag) = 46.3% at 2 GPa; three pressures are equal within 0.2 muB, and the loss between 7.7 and 9.9 GPa rests on two points. The ambient value plotted in Fig. 3b has no stated source.

## 4. Minor and cosmetic points

- A-02: the transition is bracketed between 0.3 and 1.5 GPa only; 'near 1 GPa' is a midpoint. A-05: the cited 0.95 GPa anomaly [C-002] was not reproduced by [C-003], which the main text does not mention. A-06: Fe-S-Fe angles are not shown; the structural explanation of the TN anomaly is unsupported and the cited TN rises then falls above 0.95 GPa.
- F-07 (Unsupported, Minor): 'model system' and 'rare example' depend on E-02 and F-01 and add nothing independent.
- B-03, B-05, B-06: no peak widths or intensities; order persists through the insulating range, as a plain Mott scenario predicts; 'at all investigated pressures' conflicts with no order at 9.9 GPa.
- D-06: the Fermi-liquid fit at 12 GPa deviates visibly over 2 to 40 K with a 3.5 to 5.6% change in resistivity; no exponent or error. D-07, H-01: same-batch crystals do not guarantee comparable samples [C-015]; the authors' own sample paper reports TN = 95 K and a non-collinear structure [C-016], against 'about 120 K' here.
- F-04 (Contradicted): ref. 22 gives 2.1 and 1.9 muB under pressure for BaFe2Se3, not 'about 2.8 muB', which is its ambient-pressure value; F-05 rests on it. G-05: ref. 22 used XES, not RIXS, and found ordered and local moments comparable in the stripe phase.
- G-02, G-03, G-06: ref. 16 does not match its record; the moment of 1.3 to 1.5 muB is above the 1.0 to 1.3 muB in the opened literature; 24 K belongs to ref. 11 (ref. 9 gives 14 to 17 K); the DMRG statement attributed to ref. 20 could not be checked; ref. 18 (PRB 92, 054520) could not be found.
- Table S1: the 0.3 GPa lattice parameters (8.787, 11.225, 5.288 A) are identical to the printed digits to the 295 K ambient values in the supplementary information of ref. 9 [C-001], while 6 K ambient values elsewhere are 0.5 to 0.7% smaller [C-003]; their origin is not stated (A-01). Cosmetic: a(0.3 GPa) = 8.787(13) A cannot give V = 521.58(3) A^3; the SI caption of Fig. S2 and the text label the same peak (1/2 1/2 1) and (1/2,1/2,1) inconsistently in formatting; malformed author fields in refs 12 and 15.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

Opened as full text (arXiv versions or open-access main text; read for the passages that matter to the claims): refs 9 [C-001], 24 [C-002], Zheng et al. 2018 [C-003, SI ref. 6, not in the main text], 22 [C-004] (main text only). Abstract level: refs 11, 10, 28, 29, 44, 40, 27, 26, 32, 20, 21, 37, 23, 39. Ref. 9 supports the superconductivity background but not the 24 K figure. Ref. 24 supports a 1 GPa magnetic anomaly that ref. [C-003] did not find. Ref. 22 does not support the 2.8 muB value and uses XES, not RIXS. Ref. 44's abstract names Daphne 7474, not 7373. Ref. 16 as cited does not match its record (the DOI is a Ba1-xKxFe2Se3 paper). Ref. 18 could not be found. The full text of ref. 20 was not reached.

## 7. Methods

XRD: sound at the sampled pressures with archived CIFs; transition located only by a bracket. Neutrons: the moment from one peak, no temperature dependence at pressure, two instruments. Pressure: no cross-calibration and a Pb EOS used outside its stated range. XES: standard IAD method, but the reference, window and systematic errors are not documented and the SI has no XES section. Transport: clear curves, no zero resistance or field test. Samples: one batch, replication not described. Data: CIFs and neutron data archived; XES and transport on request. Details in 05_methods.md, with all 28 checklist items answered.

## 8. What would settle the open questions

The smallest set that resolves the Critical findings: (1) a single-sample, same-cell measurement of order and superconductivity near 8 GPa, for example neutron or muon spin rotation together with in-situ resistivity or susceptibility, with the pressure fixed by one gauge; (2) for the superconducting evidence, zero resistance or the field and current dependence of the 8.2 GPa transition and an ac susceptibility giving a shielding fraction. Next: (3) a common pressure standard in the XRD, neutron, XES and transport cells; (4) XES at 10 K with the absent XES methods section and an absolute S0; (5) neutron patterns at 8 to 9.5 GPa with the temperature dependence of the (1/2,1/2,1) peak; (6) an orbital-resolved probe under pressure; (7) XRD at 0.5 to 1.3 GPa and the Fe-S-Fe angles from the deposited CIFs.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Our results show that the stripe-type AFM structure remains remarkably robust up ... | established |
| B-02: the long-range ordered moment, µord , remains nearly constant at 1.4 ± ... | established in part |
| C-05: the local iron magnetic moment is suppressed by nearly 80% | established in part |
| C-06: We observe a striking pressure-induced decoupling: while the long-range stripe-type antiferromagnetic order ... | established in part |
| D-03: Superconductivity emerges from this anomalous normal state with an onset Tc ≈ ... | not established |
| D-04: strongly enhanced to approximately 22 K at 8.2 GPa | established in part |
| E-01: and overlaps with the pressure range in which neutron diffraction still detects ... | established in part |
| E-02: Superconductivity therefore sets in while long-range antiferromagnetic order is still present, showing ... | not established |
| E-03: Superconductivity emerges while long-range magnetic order is still present, revealing that the ... | not established |
| F-01: This dichotomy points to an orbital-selective mechanism, where specific Fe 3d electrons ... | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | At low pressure (0.3 GPa, 15 K), we ... | 2 | Supported | none | Medium |
| A-02 | Our data reveal a clear structural phase transition ... | 2 | Partially Supported | Minor | Medium |
| A-03 | Upon increasing pressure to 1.5 GPa, these specific ... | 2 | Supported | none | Medium |
| A-04 | our measurements confirm that the Cmcm symmetry remains ... | 2 | Supported | none | Medium |
| A-05 | the transition pressure (∼ 1 GPa) coincides remarkably ... | 2 | Partially Supported | Minor | Medium |
| A-06 | The transition to the Cmcm phase thus provides ... | 2 | Unsupported | Minor | Medium |
| B-01 | Our results show that the stripe-type AFM structure ... | 2 | Supported | none | Medium |
| B-02 | the long-range ordered moment, µord , remains nearly ... | 2 | Partially Supported | Major | Medium |
| B-03 | the magnetic reflections do not show significant broadening ... | 2 | Partially Supported | Minor | Medium |
| B-04 | The pressure uncertainty for each data point is ... | 2 | Unsupported | Major | Medium |
| B-05 | This persistence suggests that the localized electrons responsible ... | 2 | Unsupported | Minor | Medium |
| B-06 | yielding an ordered moment of m = 1.4(±0.2) ... | 2 | Partially Supported | Minor | High |
| C-01 | XES is an element-selective local probe that measures ... | 1 | Supported | none | Medium |
| C-02 | The satellite peak (Kβ ′ ) intensity, which ... | 2 | Supported | none | Medium |
| C-03 | By 5 GPa, the local moment is already ... | 2 | Supported | none | Medium |
| C-04 | Above 10 GPa, the local moment reaches a ... | 2 | Supported | none | Medium |
| C-05 | the local iron magnetic moment is suppressed by ... | 2 | Partially Supported | Major | High |
| C-06 | We observe a striking pressure-induced decoupling: while the ... | 3 | Partially Supported | Major | Medium |
| C-07 | The local spin state was quantified by the ... | 2 | Partially Supported | Major | Medium |
| D-01 | The results show a gradual suppression of the ... | 1 | Supported | none | Medium |
| D-02 | Around 7 GPa, a high-temperature metallic response develops ... | 1 | Supported | none | Medium |
| D-03 | Superconductivity emerges from this anomalous normal state with ... | 2 | Unsupported | Critical | High |
| D-04 | strongly enhanced to approximately 22 K at 8.2 ... | 2 | Partially Supported | Major | Medium |
| D-05 | Notably, superconductivity is observed at 7.5 and 8.2 ... | 2 | Partially Supported | Major | High |
| D-06 | At higher pressures (9.8 and 12 GPa), the ... | 1 | Partially Supported | Minor | Medium |
| D-07 | To ensure the validity of the comparison between ... | 1 | Partially Supported | Minor | Medium |
| E-01 | and overlaps with the pressure range in which ... | 2 | Partially Supported | Major | Medium |
| E-02 | Superconductivity therefore sets in while long-range antiferromagnetic order ... | 3 | Unsupported | Critical | High |
| E-03 | Superconductivity emerges while long-range magnetic order is still ... | 3 | Unsupported | Critical | High |
| F-01 | This dichotomy points to an orbital-selective mechanism, where ... | 3 | Partially Supported | Major | Medium |
| F-02 | Once a sufficient density of itinerant states is ... | 3 | Unsupported | Minor | Medium |
| F-03 | This orbital-selective framework can reconcile the persistence of ... | 3 | Unsupported | Major | High |
| F-04 | In the selenide, the ordered moment under pressure ... | 2 | Contradicted | Minor | High |
| F-05 | Conversely, the higher Tc of BaFe2 S3 could ... | 2 | Unsupported | Minor | Medium |
| F-06 | We note that none of our probes is ... | 1 | Supported | none | Medium |
| F-07 | This makes BaFe2 S3 a model system for ... | 3 | Unsupported | Minor | Medium |
| G-01 | These materials are the first iron-based superconductors lacking ... | 1 | Supported | none | High |
| G-02 | At ambient pressure, it is a Mott insulator ... | 1 | Partially Supported | Minor | Medium |
| G-03 | Applying pressure drives BaFe2 S3 through an insulator-to-metal ... | 1 | Partially Supported | Cosmetic | High |
| G-04 | Previous studies were limited to low pressure16, 24 ... | 1 | Supported | none | Medium |
| G-05 | In the related compound BaFe2 Se3 , resonant ... | 2 | Partially Supported | Minor | High |
| G-06 | Multiorbital Hubbard and density-matrix renormalization group calculations show ... | 2 | Cannot Evaluate | Minor | Low |
| G-07 | to map its structural, magnetic, and electronic evolution ... | 2 | Partially Supported | Minor | High |
| H-01 | All measurements reported here were performed on samples ... | 1 | Cannot Evaluate | Minor | Low |
| H-02 | Pressure was determined primarily by ruby fluorescence (relative ... | 1 | Supported | none | Medium |
| H-03 | Although Daphne 7373 undergoes a liquid-to-solid transition near ... | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | H. Takahashi et al., Pressure-induced superconductivity in the iron-based ladder material BaFe2S3, Nature Mate | full_text | confirmed |
| C-002 | S. Chi et al., Magnetic precursor of the pressure-induced superconductivity in Fe-ladder compounds, Phys. Rev. | full_text | confirmed |
| C-003 | L. Zheng et al., Gradual enhancement of stripe-type antiferromagnetism in the spin-ladder material BaFe2S3 und | full_text | confirmed |
| C-004 | W. G. Zheng et al., Universal stripe order as a precursor of the superconducting phase in pressurized BaFe2Se3 | full_text | confirmed |
| C-005 | T. Yamauchi et al., Pressure-induced Mott transition followed by a 24-K superconducting phase in BaFe2S3, Phys | abstract | confirmed |
| C-006 | J. Ying et al., Interplay of magnetism and superconductivity in the compressed Fe-ladder compound BaFe2Se3, Ph | abstract | confirmed |
| C-007 | S. Lafuerza et al., Chemical sensitivity of K-beta and K-alpha x-ray emission from a systematic investigation  | abstract | confirmed |
| C-008 | G. Vanko et al., Probing the 3d spin momentum with x-ray emission spectroscopy: the case of molecular-spin tra | abstract | confirmed |
| C-009 | S. Klotz et al., Hydrostatic limits of 11 pressure transmitting media, J. Phys. D: Appl. Phys. 42, 075413 (200 | abstract | confirmed |
| C-010 | T. Strassle et al., Equation of state of lead from high-pressure neutron diffraction up to 8.9 GPa and its imp | abstract | confirmed |
| C-011 | J.-P. Rueff et al., Pressure-induced high-spin to low-spin transition in FeS evidenced by x-ray emission spect | abstract | confirmed |
| C-012 | D. Ootsuki et al., Coexistence of localized and itinerant electrons in BaFe2X3 (X = S and Se) revealed by phot | abstract | confirmed |
| C-013 | L. Craco and S. Leoni, Microscopic description of localization-delocalization transitions in BaFe2S3, Phys. Re | abstract | confirmed |
| C-014 | L. Craco and S. Leoni, Pressure-induced orbital-selective metal from the Mott insulator BaFe2Se3, Phys. Rev. B | abstract | confirmed |
| C-015 | M. L. Amigo et al., Revisiting the influence of Fe excess in the synthesis of BaFe2S3, Phys. Rev. Materials 5, | abstract | confirmed |
| C-016 | Y. Oubaid et al., New insight on the properties of the superconducting iron spin ladder BaFe2S3, Frontiers of  | abstract | confirmed |
| C-017 | J.-M. Caron et al., Orbital-selective magnetism in the spin-ladder iron selenides Ba1-xKxFe2Se3, Phys. Rev. B  | metadata | unverified |
| C-018 | Reference 18 as cited: Nambu et al., Orbital-selective Mott transition in the iron-based ladder compound BaFe2 | none | unverified |
| C-019 | J.-P. Rueff et al., Magnetism of Invar alloys under pressure examined by inelastic x-ray scattering, Phys. Rev | abstract | confirmed |
| C-020 | G. Shen et al., Toward an international practical pressure scale: a proposal for an IPPS ruby gauge (IPPS-Ruby | abstract | confirmed |

## Citation verification

partial. All outside sources were looked up; 14 were confirmed at abstract level, 4 at full-text level (arXiv versions or open-access main text), 1 was reached at metadata level and 1 could not be reached (C-017, C-018 unverified). Statements that rest on unverified or abstract-only sources are marked in the claim blocks (G-02, G-06, H-03). No Critical severity and no Contradicted verdict rests on an unverified source: E-02 and E-03 rest on paper locations and on C-001 and C-003 (full text); F-04 rests on C-004 (full text). Reference records of the paper under review were checked with `scripts/verify_citations.py`: 37 matched, 1 mismatch (DOI guessed for ref. 42 was wrong and corrected), 1 not found (ref. 18); ref. 16 passes the script on author and year but the title does not match.

## Appendix C: Limits of this review

- The XES details that the paper says are in the SI are absent from the PDF; raw XES spectra, raw transport data and neutron patterns were not available beyond the figures.
- Full texts of refs 9, 11, 10, 28, 29, 44, 40, 20, 32, 27, 21, 23 were not available (publisher or repository access refused) except where noted; the Zheng 2022 Supplementary Notes were not read; the erratum of ref. 11 and the Publisher's Note of ref. 10 were not read.
- Refs 8, 25, 35, 36 and references 1 to 7, 12 to 15, 17, 19, 30 to 31, 33, 34, 38, 39, 41 to 43 were only checked as bibliographic records or not at all; none carries weight in a verdict.
- Values read from figures (Fig. 3b, Fig. 4b) are read to about 0.03 in S/S0 and about 0.02 mOhm cm in resistivity.
- The claim that XES-derived S0 corresponds to 4 muB is an inference from the figure's axis layout and from ref. 22, not a statement of the paper.
- All phases were run by one agent (no sub-agents); the Phase 7 check is therefore not independent of the earlier reasoning.
