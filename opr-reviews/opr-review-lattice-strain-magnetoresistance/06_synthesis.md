# Review of "Lattice-Strain-Induced Magnetoresistance from Decohering Quantum Geometry"

| | |
|---|---|
| Paper | arXiv:2612.10253, v1 (7 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

One source the review mentions, [28] of the paper (C-013), was confirmed only as a bibliographic record; no verdict rests on it. Every other source was opened (full text or abstract). The paper's Supplemental Material (Notes S1–S7, Fig. S8) was not available.

## 1. Summary

The paper reports that epitaxial Fe85Mn15 and Fe50Co50 films on MgO(001) show, beyond cubic anisotropic magnetoresistance, an extra twofold magnetoresistance present only when the magnetization tilts out of the film plane, and that its size follows the out-of-plane lattice strain across thickness series. It names this lattice-strain-induced magnetoresistance (LMR) and attributes it to decoherence of strain-generated Rashba spin–orbit coupling. The measurements establish the extra term cleanly, and its close correlation with measured strain in both alloys. They do not separate strain from interface or size effects that change with thickness and give the same symmetry, and a strain-dependent term of this kind was already described in tetragonally distorted ferromagnets. The microscopic mechanism is not supported. The single most important reason: the one quantitative link between theory and data uses ratios ρε/ρD that the paper's own numbers contradict by a factor of 11 or more (E-06).

**In plain language.** When the magnetization of these thin metal films is tilted out of the plane, their resistance changes in a way that ordinary theory for cubic crystals does not predict. The size of this extra change follows how much the film's crystal lattice is squeezed, which depends on thickness. The paper shows the extra effect and the correlation well, but it changes strain only by changing thickness, so other thickness effects (especially the film's surfaces) are not ruled out. Its proposed quantum explanation is not backed by the numbers given.

## 2. What the paper establishes

- **Epitaxial films with thickness-dependent out-of-plane spacing** (A-01, A-02, A-04): RHEED, θ-2θ and φ-scans show cube-on-cube epitaxy rotated by 45° and a (002) peak that relaxes with thickness.
- **An additional MR term beyond cubic AMR** (B-01 to B-05). The method is well designed: three cubic parameters fitted from in-plane rotations at two current directions predict four out-of-plane rotations with no free parameter, and the data deviate in all four by the same twofold term (about 0.057 μΩ·cm in the 10-nm film), with maximum resistivity for M along the normal. In the θ = 0° yz rotation, where cubic symmetry forbids any twofold term, it is present. This is decisive evidence for a non-cubic, uniaxial contribution along the film normal.
- **A close correlation with measured strain** (C-01 to C-03). In Fe85Mn15, ρε/ε stays between 0.044 and 0.051 μΩ·cm per % over eight films from 3 to 40 nm, including a plateau between 10 and 25 nm where both are flat; in Fe50Co50 the magnitude follows strain with opposite sign. A single interface (1/t) term would not reproduce the Fe85Mn15 plateau.
- **The symmetry is that of a single uniaxial mz² term** (D-02 in part, D-03 in part): one coefficient describes all four out-of-plane curves.
- **Two model-internal statements are correct**: an in-plane exchange field is removable by a momentum shift in a linear Rashba model (E-03), and the cited decoherence theory gives σxx^off ∝ ni (E-04).

## 3. Main problems

### 3.1 Critical

**The quantitative estimate supporting the mechanism is inconsistent with the paper's own values (E-06, E-07; E-01, F-03).** On p.5 the paper takes ρD ≈ 640 μΩ·cm (Fe85Mn15) and 400 μΩ·cm (Fe50Co50) and "experimental ratios" ρε/ρD ≈ +1.0×10⁻³ and −3.0×10⁻³. With ρε = 0.0567 μΩ·cm (p.2), 0.0567/640 = 8.9×10⁻⁵; the largest Fe50Co50 value in Fig. 3(b), about 0.047 μΩ·cm, gives 1.2×10⁻⁴. With these, Eq. (11) gives σxx^off ≈ 0.007 and 0.015 e²/h, not +0.1 and −0.4 e²/h, the values said to be "consistent with" Supplementary Fig. S8 (not available). The ρD values are not traced to any measured resistivity and convert to the stated σxx^dia only for an unstated 10-nm thickness (E-05). What would resolve it: the ρε and measured ρD actually used, recomputed consistently, and Fig. S8 with its parameters.

**The microscopic mechanism is not supported (E-01, F-03).** Beyond the estimate, the derivation is in missing S7 (E-02); the source of inversion asymmetry needed for "strain-generated Rashba" SOC in a uniformly strained, centrosymmetric bcc film is not stated (E-02; [C-010], abstract only); no prediction specific to the mechanism, such as the σxx^off ∝ ni scaling of the cited theory [C-007], is tested; and the sign of ρε in each alloy is accommodated, not predicted (E-08). The cited theory treats a 2D Rashba gas with the exchange field fixed along z [C-007], not strained metal films. What would resolve it: ρε against residual resistivity (disorder) at fixed strain, compared with the model's scaling.

### 3.2 Major

**Strain is not separated from other thickness-dependent causes (C-05, F-01, F-02).** Strain was changed only by changing thickness. The paper's own framework reference [25] [C-002] derives the same mz² term from "an interfacial field perpendicular to the heterostructure interface", and [24] [C-003] reports such MR in single-layer metals; [27] [C-004] reports thickness-, interface- and morphology-dependent angular MR correlations in Fe films. Films of equal thickness and different strain (substrate, buffer, piezo) would isolate strain, as was done for strained (Ga,Mn)As [C-001].

**The symmetry fit does not identify strain (D-03, B-09).** In Eqs. (5)–(6) ε enters only as a unit vector along z; any z-directed vector gives the same ρ9 cos2β = ρ9 cos2γ term. The statement that the symmetry "cannot be explained by established magnetoresistance mechanisms" (B-09) is not supported: tetragonal-distortion AMR with strain-linear parameters [C-001] and interfacial two-vector MR [C-002, C-003] give it.

**Novelty overstated (F-01, B-06).** A phenomenological expansion for cubic ferromagnets with tetragonal distortion, with parameters linear in εzz, and measured AMR parameters that vary systematically with strain, were published for (Ga,Mn)As [C-001] and are not cited. What is new here is the isolation of a pure Δρ1 ≈ 0 term in metal films, which [25] described as not yet observed [C-002].

**Absolute strain values not established (A-03, C-04).** The reference [32] is a first-principles study whose abstract lists x = 0, 0.25, 0.5, 0.75, 1, not 0.85 [C-006]; no reference is named for Fe50Co50; only the out-of-plane parameter is measured; no uncertainties. The proportionality of ρε to ε and the "zero strain" of thick Fe50Co50 both depend on this reference.

**Size-effect exclusion holds only for Fe85Mn15 (B-07).** In Fe50Co50, ρε < 0 means ρ(M∥z) < ρ(M∥y), the sign the paper itself gives for the geometric size effect.

**Missing supplementary evidence (E-02, E-05).** The Rashba-plus-exchange derivation (S7) and the ρD values cannot be assessed.

## 4. Minor and cosmetic points

- D-01: Eq. (6) contains "D0 mz", linear in m, which gives a cos β term and violates reciprocity; Eqs. (8)–(9) and the data are twofold. Under the parity rule of [25] D0 must be odd in mz [C-002]; state this.
- D-02: the cos2β result is right for an mz² term but does not follow from Eq. (6) as printed; S6 missing.
- D-04, D-05: the transverse "independent validation" uses only the in-plane planar Hall effect, which the cubic theory predicts equally, after a 1.15 normalization; Eq. (13) has a ρ6 not in Eq. (7).
- E-09: the intro attributes the opposite signs to "opposite strain states", but Fig. 3 plots positive strain for both alloys.
- E-08: the mechanism allows either sign; it does not predict which.
- B-08: the field dependence ruling out ordinary MR is only in missing S2.
- C-04: "residual strain approaches zero" for Fe50Co50 needs a stated reference; two films.
- B-06: novelty of Δρ1 ≈ 0 is supported by [25] but prior strain-linear tetragonal terms should be cited.
- Temperature of Figs. 2–3 not stated; no uncertainties anywhere; one device per thickness; zero-field resistivities never reported.
- Fig. 3 dual axes start at non-zero values; a direct plot of ρε against ε would show the proportionality.
- Reference [33] is cited as "New galvanomagnetic effects…"; the DOI record title is "Extraordinary galvanomagnetic effects…". [11] lists "and et al.".

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [25] Wang et al. 2023 (C-002, full text): supports its use (framework; "Δρ1≃0 is yet to be observed"), and also supplies the interfacial-field alternative and the parity rule Eq. (6) does not follow.
- [22] Miao et al. 2024 (C-009, abstract): supports in part; the cubic-theory predictions were checked by recomputation.
- [32] Jing et al. 2003 (C-006, abstract): supports in part; a first-principles study, not a measured bulk value for x = 0.85.
- [35] (C-007, full text) and [37] (C-008, full text): unrefereed preprints; support in part. [35] gives the decoherence correction and its ni scaling for a 2D Rashba gas with the exchange field along z; [37] treats the anomalous Hall effect, not the longitudinal correction it is cited for.
- [26], [27] (C-005, C-004, abstracts): the sign of the size effect could not be checked from the abstracts; [27] bears on the alternatives. [28] (C-013) not opened.
- All 40 references with identifiers have matching records; no notices.

## 7. Methods

- Angle-dependent transport (Topic 1): sound design, with the θ = 0° yz rotation a decisive symmetry test; reporting gaps (temperature, current, dimensions, resistivity, uncertainties).
- Growth and strain (Topic 2): epitaxy well shown; absolute strain not established (one lattice parameter, computed reference, no uncertainties).
- Separating strain from thickness effects (Topic 3): the main experimental gap.
- Phenomenological theory (Topic 4): correct symmetry conclusion, inconsistent printed step, strain not distinguished from any z vector.
- Microscopic theory and estimate (Topic 5): internal numerical inconsistency; no distinctive test.
- Data and supplementary material (Topic 6): none posted.

## 8. What would settle the open questions

1. **(Resolves the Critical findings.)** Report the measured zero-field resistivity and thickness for each film and recompute ρε/ρD and σxx^off consistently; provide Fig. S8 and the S7 model parameters.
2. **(Resolves the Critical findings.)** Test a mechanism-specific prediction: ρε against residual resistivity or controlled disorder at fixed strain.
3. Vary strain at fixed thickness (different substrates, buffers, or piezoelectric strain) and vary interfaces at fixed strain (cap or substrate).
4. Measure both lattice parameters with uncertainties against measured bulk references for each composition.
5. Estimate the size-effect contribution in Fe50Co50.
6. Correct Eq. (6) and supply the S6 derivation; compare out-of-plane transverse data with Eqs. (14)–(15).
7. Post the supplementary notes and the data behind Figs. 2, 3 and 5.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: additional MR beyond conventional cubic AMR | established |
| C-02: strain follows ρε with thickness in Fe85Mn15 | established |
| C-03: magnitude of ρε tracks strain in Fe50Co50, with negative sign | established |
| C-05: strain is the key parameter controlling the MR | established in part |
| D-03: symmetry agreement identifies the response as LMR | established in part |
| E-01: decohering quantum geometry is the mechanism | not established |
| E-07: σxx^off ≈ +0.1, −0.4 e²/h agrees with calculations | not established |
| F-01: a previously unexplored lattice-strain-induced MR | established in part |
| F-02: lattice strain established as a degree of freedom for MR | established in part |
| F-03: a quantum-geometric mechanism revealed | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | High-quality epitaxial Fe85Mn15 with thickness-dependent strain | 1 | Supported | none | High |
| A-02 | 45°-rotated cube-on-cube epitaxy | 1 | Supported | none | High |
| A-03 | Out-of-plane compressive strain vs bulk constant [32] | 2 | Partially Supported | Major | Medium |
| A-04 | Fe50Co50 films as in [21] | 1 | Supported | none | Medium |
| B-01 | ρ1, ρ2, ρ3 values | 1 | Supported | none | High |
| B-02 | Parameter-free out-of-plane predictions | 2 | Supported | none | Medium |
| B-03 | Out-of-plane data deviate from predictions | 1 | Supported | none | High |
| B-04 | Common twofold residual, 0.0567 μΩ·cm | 2 | Supported | none | Medium |
| B-05 | Additional MR beyond cubic AMR | 2 | Supported | none | High |
| B-06 | "Previously unexplored regime Δρ1 ≈ 0" | 2 | Partially Supported | Minor | Medium |
| B-07 | Geometric size effect excluded by sign | 2 | Partially Supported | Major | Medium |
| B-08 | Field independence rules out ordinary MR | 1 | Cannot Evaluate | Minor | Low |
| B-09 | Not explained by established mechanisms | 3 | Unsupported | Major | Medium |
| C-01 | ρε decreases with thickness | 1 | Supported | none | Medium |
| C-02 | Strain has same thickness dependence as ρε | 2 | Supported | none | Medium |
| C-03 | ρε negative in Fe50Co50, tracks strain | 2 | Supported | none | Medium |
| C-04 | Relaxed above 26.8 nm, ρε vanishes | 2 | Partially Supported | Minor | Medium |
| C-05 | Strain is the key controlling parameter | 3 | Partially Supported | Major | Medium |
| D-01 | Eq. (6) with "D0 mz" | 2 | Contradicted | Minor | Medium |
| D-02 | ρ9 cos2β, cos2γ, θ-independent | 2 | Partially Supported | Minor | Medium |
| D-03 | Symmetry agreement identifies LMR | 2 | Partially Supported | Major | High |
| D-04 | Theory reproduces transverse resistivity | 2 | Partially Supported | Minor | Medium |
| D-05 | Independent validation of extended theory | 2 | Unsupported | Minor | Medium |
| E-01 | Decohering quantum geometry is the mechanism | 3 | Unsupported | Critical | Medium |
| E-02 | Berry connection from strain-induced Rashba SOC | 3 | Cannot Evaluate | Major | Low |
| E-03 | In-plane exchange removable by momentum shift | 2 | Supported | none | Medium |
| E-04 | σdia ∝ 1/ni, σoff ∝ ni | 2 | Supported | none | High |
| E-05 | ρD ≈ 640, 400 μΩ·cm; σdia ≈ 40.3, 64.5 e²/h | 2 | Unsupported | Major | Medium |
| E-06 | ρε/ρD ≈ +1.0e-3, −3.0e-3 | 2 | Contradicted | Critical | High |
| E-07 | σoff ≈ +0.1, −0.4 e²/h agrees with Fig. S8 | 2 | Unsupported | Critical | High |
| E-08 | Mechanism accounts for opposite signs | 2 | Unsupported | Minor | Medium |
| E-09 | Opposite signs reflect opposite strain states | 2 | Unsupported | Minor | Medium |
| F-01 | Previously unexplored LMR | 3 | Partially Supported | Major | Medium |
| F-02 | Strain established as degree of freedom for MR | 3 | Partially Supported | Major | Medium |
| F-03 | Quantum-geometric mechanism revealed | 3 | Unsupported | Critical | Medium |

Counts: 13 Supported, 10 Partially Supported, 8 Unsupported, 2 Contradicted, 2 Cannot Evaluate (35 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Limmer et al., PRB 77, 205210 (2008) (not cited by the paper) | full_text | confirmed |
| C-002 | Wang, Wang, Wang, Sci. Rep. 13, 309 (2023) [25] | full_text | confirmed |
| C-003 | Zhu, Liu, Wang, Natl. Sci. Rev. 12, nwaf240 (2025) [24] | abstract | confirmed |
| C-004 | Zou et al., PRB 93, 075309 (2016) [27] | abstract | confirmed |
| C-005 | Chen and Marsocci, JAP 43, 1554 (1972) [26] | abstract | confirmed |
| C-006 | Jing, Cao, Zhang, PRB 68, 224407 (2003) [32] | abstract | confirmed |
| C-007 | Zhang et al., arXiv:2604.17672 (2026) [35] | full_text | confirmed |
| C-008 | Zhang et al., arXiv:2603.29690 (2026) [37] | full_text | confirmed |
| C-009 | Miao et al., PRL 132, 206701 (2024) [22] | abstract | confirmed |
| C-010 | Manchon et al., Nat. Mater. 14, 871 (2015) (not cited by the paper) | abstract | confirmed |
| C-011 | Wang et al., PRB 107, 094418 (2023) [21] | abstract | confirmed |
| C-012 | Miao et al., JAP 133, 103902 (2023) [23] | abstract | confirmed |
| C-013 | Mai et al., PRL 136, 116704 (2026) [28] | metadata | unverified |

## Appendix C: Limits of this review

- Supplemental Material (Notes S1–S7, Fig. S8) was not supplied and is not on arXiv; B-08 and E-02 are Cannot Evaluate, and A-03, C-01, C-03, C-04, D-02, D-04 and E-07 are judged without it.
- APS, AIP and OUP publisher pages were not reachable from this session; [22], [24], [26], [27], [32], [21], [23] were read only as abstracts (via OpenAlex). [28] was not opened. The sign of the geometric size effect (B-07) therefore rests on the paper's statement.
- Values from Figs. 2 and 3 were read from rendered images (about ±0.002 μΩ·cm and ±0.03 %); no data files were available.
- The point that uniform strain does not break inversion symmetry is the reviewer's crystallographic reasoning, supported only by an abstract-level source [C-010].
- No sub-agents were available in this session: all phases, including the Phase 7 verification, were run by one agent; Phase 7 was therefore not done in a fresh context.
