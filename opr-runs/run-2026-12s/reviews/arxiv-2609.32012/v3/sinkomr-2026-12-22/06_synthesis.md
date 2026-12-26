# Review of "Chiral Weyl-Kondo semimetallic state through enhanced correlation in CeGaGe"

| | |
|---|---|
| Paper | arXiv:2609.32012v3 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetisation, specific heat, resistivity and Hall data on CeGaGe crystals, with DFT and a Kondo-lattice toy model, and concludes that CeGaGe is the first chiral Weyl–Kondo semimetal. The measurements of magnetic ordering, anisotropy, magnetoresistance and a hysteretic Hall signal stand. The topological and Kondo conclusions do not. The central observation, an anomalous Hall conductivity of about 500 Ω⁻¹cm⁻¹ that falls above 7 K, is the intercept of a 9–14 T straight line; that intercept equals the anomalous term only while the magnetisation is saturated, and the paper's own Fig. 2e shows that it is not above a few kelvin. A simple estimate shows that a temperature-independent Hall coefficient can give a fall of the same kind. The first-principles calculation gives no anomalous Hall signal at the Fermi level, and the chiral structure was not measured on these crystals.

**In plain language.** The paper says a cerium compound hosts an unusual quantum state, mainly because an electrical signal appears below about 7 K. That signal's temperature dependence may simply reflect how strongly the material is magnetised at each temperature. The crystal structure needed for the claimed state was also not checked on the samples used.

## 2. What the paper establishes

- A magnetic transition near 4.5–4.9 K with strong c-axis anisotropy and polarisation in under 0.4 T (B-01, B-04, B-05), with no frequency dependence in AC susceptibility (B-03).
- Negative and hysteretic magnetoresistance (C-13) and a remanent Hall signal at 1.8 K, absent at 6 K, not mirrored in M(H) at the same nominal temperature (C-01, C-02). The paper leaves its origin open, which matches the data (C-14).
- A large anomalous Hall response: the high-field intercept is flat below 7 K and falls above (C-05), with a Hall angle of about 1.6° (C-11).
- P43 symmetry permits the listed Weyl and Kramers–Weyl crossings (D-01).
- Methods done well: specific heat to 50 mK with a LaGaGe reference, magnetisation to 0.4 K, symmetrised transport to 14 T, and a written symmetry analysis.

## 3. Main problems

### 3.1 Critical

#### I-1: The 7 K crossover is not separated from loss of magnetisation saturation (C-06)

σA(T) is the H = 0 intercept of a line fitted over 9–14 T (p.6). M was measured only to 7 T; there Fig. 2e gives about 1.71 µB at or below 3 K, 1.45 at 10 K, 0.9 at 20 K and 0.6 at 30 K (±0.05). Where M is linear in H the intercept is zero whatever the anomalous coefficient is. With a constant coefficient times a mean-field model magnetisation (methods Topic 2), the apparent intercept is 0.99, 0.91, 0.80, 0.27 and 0.09 of its low-temperature value at 5, 8, 10, 20 and 30 K; the paper's is about 1.0 up to 7 K and 0.1 at 30 K. The onset temperature in the estimate depends on the assumed exchange parameter (without exchange the value is already 0.77 at 7 K), so it shows the alternative is open, not that it is proven. TK is not measured independently. **Resolve:** fit ρyx = R0H + Rs M(H,T) to every isotherm and show whether Rs or σA/M changes at 7 K.

#### I-2: The calculation does not identify a Kondo-driven origin (C-09)

The DFT puts 4f in the core, so it contains no Kondo effect. Fig. S5 gives σxy ≈ 0 at the Fermi level, with its 165 Ω⁻¹cm⁻¹ peak about 2.3 eV above. Earlier DFT on ferromagnetic CeGaGe (I41md) gives 467 Ω⁻¹cm⁻¹ without Kondo physics [C-003]. **Resolve:** a spin-polarised P43 calculation at the measured moment, with its time-reversal breaking stated.

#### I-3: Scalar spin chirality is not excluded (C-08)

The abstract rules it out. Results p.6–7 say the mechanism "can not be excluded" and "remains experimentally unverified", and the stated preference for a Kondo reading rests on C-06. **Resolve:** change the abstract, or provide a test.

#### I-4: Evidence for a chiral Weyl–Kondo state is missing (E-01)

No probe sees nodes or heavy bands, the chiral structure is unverified on these crystals, and earlier work accounts for CeGaGe's Hall signal and Weyl points without a Kondo mechanism [C-003, C-004]. **Resolve:** low-temperature diffraction on the measured crystals and ARPES or quantum oscillations.

#### I-5: The priority and novelty statements do not stand (E-02, E-03)

The abstract says no known material combines chirality, non-symmorphic symmetry and Kondo correlations. The paper's own ref. [21] names CePt2B, with all three, as a candidate [C-008]. Ref. [28] attributes Weyl–Kondo behaviour, from specific heat, to the chiral phase of Ce3Rh4Sn13 [C-002, abstract only]; the paper says it has no link to topology. "First realisation" is not shown, since the state itself is not. **Resolve:** state which requirement these compounds fail.

### 3.2 Major

#### I-6: The role of chirality is not tested (A-04)

Symmetry shows that P43 permits Kramers–Weyl crossings, but no chiral and achiral states are compared. **Resolve:** Hall data on crystals verified to be I41md and P43.

#### I-7: Correlations are moderate, not shown to be strong (B-09)

The body itself describes CeGaGe as moderately correlated with relatively weak c–f hybridisation; DFT+DMFT finds nearly localised f electrons [C-004].

#### I-8: The chiral structure of these crystals was not determined (A-01, A-02)

Only room-temperature XRD (refined in I41md) is shown. The cited structure study finds the P43 transition only in some flux-grown crystals, as a P43/P41 mixture, and says it is hard to see in bulk properties [C-001]. A dρ/dT kink at 230 K does not substitute for diffraction.

#### I-9: The Kondo scale and Kondo origin of the transport are not established (B-07, B-08)

The entropy construction for TK is applied below a magnetic transition, and field suppression of spin-disorder scattering explains ρ(T,H) equally. TK is quoted as 7 K and 8 K.

#### I-10: Side jump is not excluded (C-07)

σ-independence over about 9% in σxx disfavours skew scattering, but side jump shares it [C-006].

#### I-11: A 100 K Hall trace does not exclude multiband behaviour at low temperature (C-03)

Mobilities and band structure at 1.8 K can differ from those at 100 K.

#### I-12: Model results do not carry over to the material (C-10, D-02, D-04)

The DFT shortfall (160 Ω⁻¹cm⁻¹) is taken at 2.3 eV from EF in a paramagnetic calculation whose linear Hall response should vanish. The toy model has hand-chosen parameters, TK ≃ 0.2t with t ≃ eV, and a free Zeeman scale (mM = 0.01t is µB × 170 T for t = 1 eV).

## 4. Minor and cosmetic points

- AFM canted order is not shown, and earlier ferromagnetic TC = 6.0 K is not discussed (B-02).
- γ bounds (27 and 45 mJ/mol-K²) are not robust; an earlier value of 13 is quoted in C-001 (B-06).
- σA = 500 has no uncertainty; the saturation-field value is about 430 (C-04).
- Uniqueness of the transition among RXY compounds is unsurveyed (A-03).
- Fig. 4b does not test the origin of the AHC (C-12); no toy/DFT band overlay (D-03).
- TN is 4.9 K (text), 4.7 K (abstract, Discussion) and 4.5 K (resistivity).
- The ZFC/FC symbol legend of Fig. 2a is the reverse of Fig. 1b.
- "Ce3Ru4Sn13" (p.1) against "Ce3Rh4Sn13" (ref. [28]).
- No data or code statement.

## 6. References

[29] and [73] support their use in part; [49] supports the narrow point it is cited for; [21], the source of the proposal, names CePt2B as a candidate, against the abstract's statement that no material qualifies; [28] does not support the paper's description of it; [37] is a competing account the paper engages only on structure. [63] and [75] could not be judged from what was read; [36] was not reached.

## 7. Methods

Thermodynamic and magnetic measurements are broad and adequate for ordering and anisotropy. The gaps are low-temperature structure, the AHC extraction without M(H,T), missing uncertainties and sample count, a calculation whose time-reversal breaking is not stated, and a model with free parameters.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1–3 and 5.

1. Re-fit all Hall isotherms with measured M(H,T) and report Rs(T).
2. Diffraction below 100 K on the transport crystals.
3. Spin-polarised DFT (and DMFT) AHC for P43.
4. Hall data on verified I41md crystals and on a disorder series.
5. ARPES or quantum oscillations; an independent TK.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: chiral low-temperature structure | established in part |
| A-04: chirality's role highlighted | established in part |
| B-09: strong correlations | established in part |
| C-06: crossover tracks Kondo coherence | not established |
| C-07: not extrinsic scattering | established in part |
| C-08: not dynamic scalar spin chirality | not established |
| C-09: calculation identifies Kondo-driven AHC | not established |
| D-02: Kondo bands pin Weyl points at EF | established in part |
| E-01: evidence for cWKSM state | not established |
| E-02: first realisation | not established |
| E-03: no known material meets the requirements | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Chiral low-temperature structure | 2 | Partially Supported | Major | High |
| A-02 | Resistivity kink as the transition | 2 | Unsupported | Major | Medium |
| A-03 | Uniqueness of the transition | 2 | Unsupported | Minor | Medium |
| A-04 | Transition isolates the role of chirality | 3 | Partially Supported | Major | High |
| B-01 | Long-range order | 1 | Supported | none | High |
| B-02 | Antiferromagnetic canted structure | 2 | Partially Supported | Minor | Medium |
| B-03 | No glassiness | 1 | Supported | none | Medium |
| B-04 | Low-field polarised state | 1 | Supported | none | High |
| B-05 | Easy c axis | 1 | Supported | none | High |
| B-06 | Enhanced Sommerfeld coefficient | 2 | Partially Supported | Minor | Medium |
| B-07 | Kondo temperature | 2 | Unsupported | Major | Medium |
| B-08 | Kondo correlations from field dependence | 2 | Partially Supported | Major | Medium |
| B-09 | Strong correlations | 2 | Partially Supported | Major | Medium |
| C-01 | Spontaneous Hall signal | 2 | Supported | none | Medium |
| C-02 | Hall loop decoupled from magnetisation | 2 | Supported | none | Medium |
| C-03 | Multiband origin excluded | 2 | Unsupported | Major | High |
| C-04 | Value of the AHC | 2 | Partially Supported | Minor | Medium |
| C-05 | Plateau of the extracted intercept | 2 | Supported | none | Medium |
| C-06 | Crossover tracks Kondo coherence | 3 | Unsupported | Critical | High |
| C-07 | Not extrinsic scattering | 2 | Partially Supported | Major | High |
| C-08 | Not dynamic scalar spin chirality | 2 | Unsupported | Critical | High |
| C-09 | Calculation identifies Kondo-generated Berry curvature | 3 | Unsupported | Critical | High |
| C-10 | 4f bands required by DFT shortfall | 2 | Unsupported | Major | High |
| C-11 | Hall angle and conductivity regime | 1 | Supported | none | High |
| C-12 | Comparison supports large Berry curvature | 2 | Unsupported | Minor | Medium |
| C-13 | Magnetoresistance features | 1 | Supported | none | High |
| C-14 | Spontaneous Hall mechanism left open | 1 | Supported | none | Medium |
| D-01 | Symmetry-enforced crossings in P43 | 1 | Supported | none | Medium |
| D-02 | Kondo pinning of Weyl points at EF | 3 | Partially Supported | Major | Medium |
| D-03 | Toy model reproduces DFT features | 2 | Unsupported | Minor | Medium |
| D-04 | Toy AHC supports Kondo origin | 3 | Unsupported | Major | High |
| E-01 | Evidence for a cWKSM state | 3 | Unsupported | Critical | High |
| E-02 | First material realisation | 3 | Unsupported | Critical | Medium |
| E-03 | No known material meets the requirements | 2 | Contradicted | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Scanlon, L. J. et al., Structural characterization of the candidate Weyl semimetal CeGaGe, Phys. Rev. B 111, 184102 (2025) | full_text | confirmed |
| C-002 | Iwasa, K. et al., Weyl-Kondo semimetal behavior in the chiral structure phase of Ce3Rh4Sn13, Phys. Rev. Materials 7, 014201 (2023) | abstract | confirmed |
| C-003 | Xu, Z. et al., Rare-Earth-Tuned Evolution from d- to f-Orbital Dominance and Giant Anomalous Hall Effect in Topological RGaGe (R = Ce, Pr, and Nd) Semimetals, Chin. Phys. Lett. 43, 060705 (2026) | full_text | confirmed |
| C-004 | Li, H., Tunable Weyl semimetal states with long Fermi arcs in noncentrosymmetric RGaGe (R = La, Ce, and Pr), Phys. Rev. B 112, 115134 (2025) | abstract | confirmed |
| C-005 | Ram, D. et al., Magnetic, thermodynamic, and magnetotransport properties of CeGaGe and PrGaGe single crystals, Phys. Rev. B 108, 024428 (2023) | abstract | confirmed |
| C-006 | Nagaosa, N. et al., Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) | full_text | confirmed |
| C-007 | Forslund, O. K. et al., Anomalous Hall Effect due to Magnetic Fluctuations in a Ferromagnetic Weyl Semimetal, Phys. Rev. Lett. 134, 126602 (2025) | abstract | confirmed |
| C-008 | Lin, K.-S. et al., Chiral Weyl-Kondo semimetals and hexagonal heavy fermion systems, arXiv:2602.22185 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Ref. [36] (thesis) could not be looked up or opened; statements on the magnetic structure and the 100–300 K window that rest on it are unchecked.
- Refs. [22] and [82] are unpublished.
- C-002, C-004, C-005 and C-007 were read as abstracts (C-005 also its introduction); C-001, C-003, C-006 and C-008 were read as arXiv versions (C-006 and C-008 in the relevant sections).
- No raw data or code were available. Values from figures carry the reading uncertainties given in the extraction.
- The magnetisation estimate in Topic 2 is an illustrative model, not a re-analysis of the data.
- The B-07 and C-03 verdicts rest on standard physics without an opened source.
