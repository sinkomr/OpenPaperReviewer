# Review of "Tetragonal-to-orthorhombic distortion in CeRh2As2"

| | |
|---|---|
| Paper | arXiv:2611.12873v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports longitudinal thermal expansion of one octagonal CeRh2As2 crystal along four in-plane directions and concludes that fourfold symmetry breaks at T0 with an orthorhombic distortion of order 1e-7. The central observation holds: at T0 the length anomaly has opposite sign along ⟨100⟩ and ⟨110⟩. The step from there to a spontaneous distortion of that size is not yet closed. All runs were under about 3 MPa; the plotted orthorhombicity is larger above T0 than below it; and the two equivalent ⟨100⟩ directions differ by about as much as the claimed distortion. A simple estimate suggests the force-induced elastic term is too small to explain the anomaly by itself, so a real symmetry-breaking response remains the leading reading. Separately, the supplement's DFT results do not match the main text, and the phase II Ehrenfest estimate omits the transverse expansion.

**In plain language.** The crystal stretches differently in different directions when it enters a low-temperature ordered state, which suggests its square atomic lattice becomes slightly rectangular or skewed. The measurement presses on the crystal, and the paper has not fully shown how much of the effect comes from that pressing. Some supporting calculations contradict what the main text says about them.

## 2. What the paper establishes

- Superconducting anomalies in all four directions (B-01) and opposite-sign anomalies at T0 for the two direction families (B-02).
- α/T rises on cooling above T0 (B-07); magnetostriction shows both transitions (D-01); the sample expands below T1 (D-03).
- B2g is favoured over B1g under the force-selected domain picture (C-01, in part), with independent support from the C66 anomaly in ref. 26 (C-05).
- The band-response calculation shows a sign-changing B2g response (E-04, E-05).

Cutting one crystal into an octagon to compare four directions on the same material is a well-chosen design, and the curves have low scatter.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Spontaneous distortion is not separated from the response to the dilatometer force (B-03, C-03, C-04, F-02)

Fig. 1c reaches 1.8e-7 at 1 K, above its 1.3e-7 maximum at Tc, although the crystal is taken to be tetragonal above T0. It is the difference of two length curves zeroed near T0, with no background or force correction. The method the paper cites removes a force-induced term [C-007]. With the paper's own dashed backgrounds removed, the four pairings of directions give 0.7-1.7e-7 at 0.35 K (digitized), so the order of magnitude is stable, but it is an anisotropy under load. An estimate with an assumed modulus puts the elastic step at a few 1e-8. The restriction on the order parameter (F-02) depends on this. A force series, remounting and a corrected δ would resolve it.

#### I-2: Equivalent directions disagree (B-04)

At 0.35 K the anomaly is +0.145e-6 along [100] and +0.055e-6 along [010]. The paper reads this as evidence of domains, but for B2g strain these two lengths do not depend on domain population, as p. 4 itself implies. The cause is open: a B1g component, force, mounting or irreproducibility. The paper's p. 4 caveat (misalignment, unequal pressures) concerns the size of δ; misalignment alone gives at most about 0.6-0.8e-7 of the 0.9e-7 difference. Repeat runs are needed.

#### I-3: Anisotropy above T0 is attributed to nematic fluctuations (B-08)

A stress-free tetragonal crystal has isotropic in-plane expansion whatever its fluctuations (a fourfold rotation forces α11 = α22 and α12 = 0). The difference must involve the applied force, the apparatus or a symmetry already broken. None is tested.

#### I-4: Explanation of the earlier Ehrenfest sign conflict (B-05)

The paper says ref. 27 used only [110]. The arXiv version of ref. 27 indicates the in-plane length was along the a axis [C-002]; the published version could not be opened. No corrected estimate is computed.

#### I-5: Phase II Ehrenfest estimate (D-05)

The volume coefficient adds two longitudinal runs with the field along each measured direction. At a fixed field the second in-plane term and the c-axis term must be transverse. The value −0.5 ± 0.1 K/GPa is therefore not established.

#### I-6: DFT results do not match the text (E-01, E-03)

The supplement finds [100] moments more stable than [110] from U = 1 to 2 eV (by about 5 meV at 1 eV), and [110] lower by 0.2 meV only at U = 0.5 eV. The main text reports a [110] ground state. A [110] configuration that stays tetragonal conflicts with the symmetry coupling in the introduction and in ref. 26 [C-001], so the conclusion that dipoles alone cannot drive B2g is not established. The methods also say only internal positions were relaxed.

#### I-7: Implication for the superconducting order parameter (F-01)

The abstract says the order parameter might not be multi-component. p. 3 conditions this on the distortion being large enough, and p. 6 says it may well not be. No splitting is estimated. The abstract's "might" softens this; the rating also rests on the premise (B-03) being established only in part.

## 4. Minor and cosmetic points

- Hcr cannot calibrate the cut angle to 7° (A-03).
- Domain state is not observed (A-05); dT0/dp limitation is misattributed to twinning (B-06).
- B2g is stated firmly on p. 4 and as "suggests" in the conclusion (C-01).
- 2-3 T data: [110] taken at 3 T; T0 differs by direction without comment (D-02).
- Ref. 57 reports no ambient-pressure symmetry breaking in URu2Si2; the temperature ratio is about 40, not 100 (C-06).
- dT1/dp from two points has about ±0.7 K/GPa; figure says −1.2, text −1.25 (D-06, D-07).
- DFT relaxation description (E-02); basal-plane B1g response on the large sheet (E-06).
- "Proving" and "kink" overstate ref. 26 (F-03); "unaltered" overstates ref. 43 (F-05); assumptions behind the [110] moment argument (F-06).
- The crystal is "intermediate quality" on p. 3 and "high-quality" on p. 6.

## 6. References

Refs. 26, 32, 43 support their use in part; ref. 27 (preprint) does not support the stated measurement direction; ref. 56 supports and ref. 57 contradicts the URu2Si2 value as cited; refs. 48 and 49 support the domain picture and method, with 49 including a force correction not applied here. All 54 references with identifiers matched their records, with no notices reported. The thesis behind α001 and published versions of preprint-read papers were not opened.

## 7. Methods

Sound: four-direction design on one crystal, low noise, clear symmetry analysis of band response. Gaps: no force dependence, repeats or cell-effect description; δ not background-corrected; no uncertainties; volume coefficient built from longitudinal runs; DFT settings inconsistent; no data statement.

## 8. What would settle the open questions

1. Force-dependent dilatometry with remounting on both direction families, and a corrected δ that vanishes above T0 (smallest set for I-1 to I-3).
2. High-resolution diffraction as an independent bound, noting that 1e-7 is below usual diffraction resolution.
3. Ehrenfest analysis with ref. 27's direction stated, and transverse expansion in field.
4. A DFT energy table and cell-shear relaxation.
5. A splitting estimate for the superconducting transition.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: opposite-sign anomalies at T0 | established |
| B-03: fourfold symmetry broken below T0 | established in part |
| C-03: δ of order 1e-7 | established in part |
| F-01: order parameter might not be multi-component | established in part |
| F-02: distortion restricts phase-I order parameter | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sample quality | 1 | Supported | none | Medium |
| A-02 | cut orientation | 1 | Supported | none | Medium |
| A-03 | Hcr as orientation check | 2 | Unsupported | Minor | Medium |
| A-04 | force on sample | 1 | Supported | none | Medium |
| A-05 | sample stayed twinned | 2 | Partially Supported | Minor | Medium |
| B-01 | downturn at Tc | 1 | Supported | none | High |
| B-02 | sign of anomaly at T0 | 2 | Supported | none | Medium |
| B-03 | fourfold symmetry broken below T0 | 2 | Partially Supported | Major | Medium |
| B-04 | [100]/[010] difference shows several domains | 2 | Unsupported | Major | High |
| B-05 | why the earlier Ehrenfest estimate failed | 2 | Unsupported | Major | Medium |
| B-06 | dT0/dp cannot be computed | 2 | Partially Supported | Minor | Medium |
| B-07 | non-Fermi-liquid rise above T0 | 1 | Supported | none | High |
| B-08 | nematic fluctuations above T0 | 3 | Unsupported | Major | High |
| C-01 | B2g type | 2 | Partially Supported | Minor | Medium |
| C-02 | force selects domains | 1 | Supported | none | High |
| C-03 | orthorhombicity of order 1e-7 | 2 | Partially Supported | Major | Medium |
| C-04 | Fig. 1c as orthorhombicity | 2 | Contradicted | Major | Medium |
| C-05 | C66 supports B2g | 2 | Supported | none | High |
| C-06 | comparison with URu2Si2 | 1 | Partially Supported | Minor | High |
| D-01 | magnetostriction signatures | 1 | Supported | none | High |
| D-02 | distortion present in field | 2 | Partially Supported | Minor | Medium |
| D-03 | expansion below T1 | 1 | Supported | none | High |
| D-04 | B2g in phase II open | 2 | Supported | none | Medium |
| D-05 | Ehrenfest dT1/dp | 2 | Unsupported | Major | High |
| D-06 | measured dT1/dp | 2 | Partially Supported | Minor | High |
| D-07 | qualitative agreement for phase II | 1 | Unsupported | Minor | Medium |
| E-01 | DFT magnetic ground state | 2 | Contradicted | Major | High |
| E-02 | [100] moments favour B1g | 1 | Partially Supported | Minor | Medium |
| E-03 | B2g not from dipoles alone | 3 | Unsupported | Major | Medium |
| E-04 | momentum-dependent B2g response | 1 | Supported | none | High |
| E-05 | zone-boundary sheet less sensitive | 2 | Supported | none | Medium |
| E-06 | Γ sheet prefers B2g | 2 | Partially Supported | Minor | Medium |
| F-01 | SC order parameter implication | 3 | Partially Supported | Major | Medium |
| F-02 | restrictions on phase I | 2 | Partially Supported | Major | Medium |
| F-03 | ultrasound proves single component | 2 | Partially Supported | Minor | High |
| F-04 | SC1 single component possible | 2 | Supported | none | Medium |
| F-05 | same order parameter in both structures | 2 | Partially Supported | Minor | High |
| F-06 | moments along [110] | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Galeski et al., arXiv:2602.08038 | full_text | confirmed |
| C-002 | Hafner et al., arXiv:2108.06267v1 (PRX 12, 011023) | full_text | confirmed |
| C-003 | Pfeiffer et al., PRL 133, 126506 (arXiv v3) | full_text | confirmed |
| C-004 | Semeniuk et al., arXiv:2601.10414 | full_text | confirmed |
| C-005 | Tonegawa et al., Nat. Commun. 5, 4188 | full_text | confirmed |
| C-006 | Choi et al., PRB 98, 241113 | full_text | confirmed |
| C-007 | Böhmer et al., Nat. Commun. 6, 7911 | full_text | confirmed |
| C-008 | Fisher et al., Rep. Prog. Phys. 74, 124506 | full_text | confirmed |
| C-010 | Nye, Physical Properties of Crystals (dropped; replaced by a derivation) | none | removed |

## Appendix C: Limits of this review

- Curve values were digitized from the figures; no raw data exist for this review, and dashed-background extrapolation error is not quantified.
- The elastic-term estimate assumes a shear modulus of order 50 GPa or more; a softer modulus raises it proportionally.
- The published versions of the preprints read, and the thesis with α001 were not opened.
- Molar volume used in one check is from memory.
