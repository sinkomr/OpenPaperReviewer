# Review of "Anomalous Field-induced Coherence beyond Single-ion Kondo Physics"

| | |
|---|---|
| Paper | arXiv:2611.31137, v1 (23 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a new heavy-fermion compound, Ce2Rh3Ga5, with local Ce3+ moments, a Kondo scale of a few kelvin, γ ≈ 2.2 J/mol K², a weak magnetic transition at about 0.45 K, and a zero-field resistance that stays high and flat instead of dropping as in a coherent Kondo lattice. Fields of 2 T and more produce Fermi-liquid behaviour (T² resistivity, constant C/T, A approximately linear in γ²), and the residual resistance falls by about 43% up to 18 T. The measurements behind these observations are clean, cover 20 mK-5 K and 0-18 T, and are supported. The paper shows that a single S = 1/2 Kondo-impurity curve with one field scale can describe γ(H) phenomenologically but not the residual resistance or the magnetoresistance isotherms. What it does not establish is its main interpretation: that this mismatch points to an additional scattering mechanism beyond single-ion Kondo physics, and that the large residual resistance cannot be due to static disorder. The most important reason is that ordinary explanations are not tested: a distribution of Kondo temperatures in a disordered lattice gives exactly this kind of large, incoherent, field-dependent scattering; the cited single-ion theory itself reports a similar high-field excess in a dilute Ce alloy; and the paper's own fits assign 57-61% of the residual resistance to field-independent static disorder. No finding is Critical; the headline interpretation survives in a narrower form.

**In plain language.** The authors made a new metal containing cerium in which electrons behave as if very heavy. Normally such metals conduct better as they are cooled, but this one does not, until a magnetic field is applied. The measurements showing this are convincing. The authors argue that a simple textbook model cannot explain how strongly the field improves conduction, and suggest a new scattering process; the review finds that more ordinary explanations, such as irregularities in the crystal, have not yet been ruled out.

## 2. What the paper establishes

- **A new compound with local Ce3+ moments and a Kondo scale of a few kelvin** (B-01, B-02, B-04, B-06, B-07): Curie-Weiss moment 2.56 µB (recomputed 2.57 µB), logarithmic R(T) from 45 to 2 K, half of Rln2 entropy at 2.7 K. The orthorhombic Ibam structure is plain from the Rietveld fit (A-02). Growth is described in useful detail (Topic 1).
- **A large Sommerfeld coefficient** of about 2.2 J/molCe K², nearly ten times C/T at 4 K and 260 times that of the La analogue (B-08). Using La2Rh3Ga5 for the phonon background is good practice, and raw C/T is shown alongside the processed data (Topic 3).
- **A transition near 0.45 K** seen consistently in resistance, specific heat and AC susceptibility and suppressed by 0.3-0.5 T (C-01, C-03, C-05).
- **No coherence drop in zero field**: the resistance levels off at about 1.19 times its room-temperature value (B-05); no superconductivity down to 20 mK (A-03).
- **A field-induced Fermi liquid for H ≥ 2 T** (D-01-D-04, D-06, D-07): T² resistivity whose range grows to above 5 K at 18 T, a flat Cel/T after nuclear subtraction, and a strong reduction of γ and A.
- **A large negative magnetoresistance**: R0 falls by 43% from 0 to 18 T without saturating (D-08); R0 is a near-perfect linear function of ln γ between 1 and 8 T (F-06).
- **Failure of the simplest single-ion description for transport** (F-14): γ(H) is described by Costi's spectral-density curve with H*γ = 2.25 T (E-02), but R0(H) needs 4.3 T and still misses the 18 T value, and the magnetoresistance isotherms do not collapse (F-07, F-08). Derived numbers (TK = 2.5 K, H*scaling = 6.9 T, msat = 0.544 µB, TK,γ(0) = 3.96 K, g ≥ 1.6) all recompute correctly (F-10-F-12, E-04, E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**M-1. The "additional scattering mechanism" is inferred without testing ordinary alternatives** (F-16, F-05, F-09; also F-01, F-02). The paper shows that one single-TK, S = 1/2 impurity curve with a constant background does not fit γ(H), R0(H) and the magnetoresistance together. It then argues that a 40% field-induced drop of R0 is "possible for a single Kondo impurity system, but not for a Kondo lattice" (F-01) and that disorder would give a field-independent residual resistivity (F-02). Neither statement is cited or tested, and the first rests on a coherent lattice that this compound, by its own zero-field data, is not. In a disordered Kondo lattice, "even moderate disorder leads to a rather broad distribution of Kondo temperatures" and transport becomes incoherent and single-impurity-like [C-007, full text]; such scattering is field-dependent and would give different effective field scales for γ and R0 without any new mechanism. Further, Costi, whose curves the paper uses, reports that the dilute alloy CexLa1−xAl2 also shows "too strong a suppression of the magnetoresistivity with increasing field at large fields as compared with both our calculations and with the T = 0 BA results" [C-001, full text], i.e. the same kind of excess in a single-ion system. The deviation of low-temperature isotherms from a 4 K-referenced scaling is also expected within single-ion physics, because the 4 K and 20 mK isotherms lie on opposite sides of T ≈ TK = 2.5 K, where single-impurity ρ(T,H) changes shape (F-09). The narrower statement that stands: the simplest single-ion model fails for transport (F-14). Resolution: repeat the R0(H) and γ(H) analysis on oriented crystals of different quality, and fit with a P(TK) distribution and finite-temperature single-ion curves as competing models.

**M-2. "Cannot be attributed to static disorder" conflicts with the paper's own analysis** (F-15). The paper's fits treat 61% (Fig. 3b) and 57% (Fig. 4) of the zero-field residual resistance as "static disorder induced" and field-independent (II.e), while Sec. III concludes that "the huge residual resistivity observed at H = 0 cannot be attributed to static disorder". Only the field-dependent ≈43% is shown not to be field-independent defect scattering, and even that part may come from disorder acting through Kondo scattering [C-007]. "Huge" cannot be quantified because no absolute resistivity is given (Topic 2); R(20 mK)/R(300 K) ≈ 1.19 is all that is known. Resolution: absolute resistivity and its field dependence on several crystals with measured disorder (site occupancies).

**M-3. The field-scale comparison rests on a proxy for γ(H) and on fits without uncertainties** (E-01, F-03, F-04, F-13). γ(H) is compared with Costi's impurity spectral density at the Fermi level, which the source ties to the phase shift (A(0,0,0) = 1/π irrespective of TK) and which is not a calculation of γ [C-001]; the paper states that no γ(H) calculation exists, but the abstract of its own reference [32] reports specific-heat curves for different fields [C-003]. The R0 comparison uses six theoretical points, only one above 7.2 T, with r0,∞ fixed and no uncertainties on H*r or H*γ, so "significantly larger, almost a factor of 2" (4.3/2.25 = 1.91) is not quantified. Fig. 3(b) also shows R0 at 12 and 14 T, fields that appear neither in Fig. 2(b) nor in Fig. S5, and its 1 T and 2 T values differ by about 0.02 from those implied by Fig. 2(b). Resolution: fit γ(H) with the Bethe-ansatz specific heat in field, give fit uncertainties with r0,∞ free, and state the origin of the 12 and 14 T data.

**M-4. The resemblance to UBe13 is qualitative and omits a key difference** (G-01, G-02, G-04). The shared features (large field-suppressed residual resistance, T² in field, strongly field-dependent A) are real [C-010, abstract]. But in UBe13 "the A(H) T2 terms of the resistivity are strongly field dependent although the specific heat of the normal phase is field independent" [C-005, abstract], whereas in Ce2Rh3Ga5 γ falls about sixfold between 1 and 8 T and A tracks γ². The paper's own reference [20] judged the UBe13 magnetoresistance scaling "inconsistent with both a Kondo model and a quadrupolar Kondo model" [C-006, abstract], which bears on G-04. Being a "platform" (G-02) holds as a candidate system; that its scattering is "anomalous" depends on M-1 and M-2. Resolution: quantitative comparison in reduced units.

## 4. Minor and cosmetic points

- AFM character of the order rests on a single-frequency χ′ cusp in arbitrary units; no microscopic probe or frequency test (C-02; the spin-glass benchmark [C-009] was read only as an abstract and is unverified). "Third-order type" is not demonstrated (C-04). Sharpness of the anomaly does not exclude disorder that reduces the ordered moment or volume (C-06).
- C/T ∝ T^−0.9 over less than a decade, no uncertainty, range written "3 K < T < 0.5 K" (B-09).
- A versus γ² has a small positive intercept; A/γ² rises by a factor of about 1.6-1.8 from 2 to 8 T as read from Fig. 2(c) (D-05). "Kadowaki-Woods relation" cannot be tested without absolute resistivity; A is labelled in µΩ K⁻² (D-09, [C-008]).
- The g-factor argument for an "enhanced field sensitivity" ignores the supplement's own msat = 1.04 µB (g ≈ 2.1, TK,H ≈ 3.1 K) and the unstated field orientation (E-06). The TK-definition check against [32] could not be verified (E-03).
- R0 decreases by 43%, not "almost 40%" (D-08).
- Weak localization is offered without any test (F-17); "rarely been observed" (G-03) and "more general interactions" (G-05) are unsupported.
- Inconsistent values: T0 = 0.45/0.5/0.4 K; suppression field 0.5 T / "< 0.5 T"; FL onset ">1 T", "≥1.5 T", "≥2 T", "≥3 T" (Topic 6).
- Typos: "Ki = a + b×Ki" (should be a + b·T); "supplementary section 4" (section d); Fig. 3(c) fit constants without units; Costi cited as "Costi et. al." though single-authored.
- References: [8] = [17] and [11] = [18] are duplicate entries; [16] has a garbled volume/page field; [14] "Fiouquet"; [35] lacks pages. The relation γ = π/(3TK) is attributed to [31], which does not contain it. Supplementary [S1] is titled as a study of RERhGa3; whether it reports Ce2Rh3Ga5 could not be checked (A-04).
- Specimen identity, orientation, mass and number of samples are not stated for specific heat and resistivity (A-01, Topic 1, Topic 7).

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [31] Costi (full text, preprint): supports in part. It supplies the single-impurity ρ(T → 0, H) and A↑(0,0,H) as used, but contains no γ(H) and no γ = π/(3TK), and it reports a high-field excess suppression in a dilute Ce alloy that weakens the paper's reading of the same feature (`04_references/ref_31.md`).
- [33] Schlottmann: could not access (metadata only); the Fig. 4 curve was not checked against it (`ref_33.md`).
- [34] Brison et al.: supports in part (abstract): high-temperature H/H*(T) scaling in UBe13, not identified as Kondo, and a field-independent normal-state specific heat in UBe13 that differs from Ce2Rh3Ga5 (`ref_34.md`).
- All 36 bibliographic records (35 main + [S1]) match their DOIs; no notices found.
- Uncited but relevant: Miranda, Dobrosavljević, Kotliar 1997 on Kondo disorder [C-007]; Jacko, Fjærestad, Powell 2009 on the Kadowaki-Woods ratio [C-008].

## 7. Methods

- Samples (Topic 1): growth well described; specimen identity, orientation, composition and refinement quality not reported.
- Transport (Topic 2): clean data over a wide T-H range; no absolute resistivity, field direction or heating check; data-provenance questions in Fig. 3(b).
- Specific heat (Topic 3): good use of a non-magnetic analogue and raw data shown; nuclear-subtraction window and γ uncertainties not given.
- Magnetic order (Topic 4): existence of a transition well supported by three probes; its nature not probed microscopically.
- Theory comparison (Topic 5): the weakest part: proxy for γ(H), sparse theory points, fixed backgrounds, T = 0 curves at finite T, no uncertainties.
- Consistency (Topic 6): every derived number recomputes correctly; several quantities are quoted with different values in different sections.
- Replication and data (Topic 7): single specimens, no uncertainties on fitted quantities, no data availability statement.

## 8. What would settle the open questions

1. Absolute resistivity, R0(H) and γ(H) on two or more independently grown, oriented crystals with different residual resistivities and measured site occupancies (settles M-1 and M-2: an intrinsic extra mechanism would persist with the same field scale; Kondo disorder would scale with sample quality).
2. Fits of γ(H) with the Bethe-ansatz specific heat in field and of R0(H) and the isotherms with finite-temperature single-ion curves at a common TK and g, with r0,∞ free, uncertainties and residuals, and a P(TK)-distribution model as the competing fit (settles M-3 and the remaining part of M-1).
3. The origin of the 12 and 14 T points and the R0 normalization at 1-2 T in Fig. 3(b) (M-3).
4. Neutron diffraction or µSR below 0.45 K, and χ′ at several frequencies (C-02).
5. Quantitative comparison with UBe13 in reduced units (M-4).

No Critical findings, so no smallest set is needed for them; items 1 and 2 together would resolve all Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: no superconductivity in the investigated range | established |
| B-05: no coherence drop at zero field; high residual value | established |
| B-08: C/T reaches about 2.2 J/molCe K² | established |
| C-01: magnetic transition at T0 ≈ 0.45 K | established |
| D-02: T² resistivity for H ≥ 2-3 T | established |
| D-06: field-induced Fermi liquid | established |
| D-08: large negative magnetoresistance (≈40%) | established |
| E-02: γ(H) described by a single-ion curve | established |
| F-14: the same description fails for R0 and magnetoresistance | established |
| F-15: residual resistivity cannot be due to static disorder | established in part |
| F-16: additional field-sensitive scattering beyond single-ion Kondo physics | established in part |
| G-01: striking resemblance to UBe13 | established in part |
| G-02: establishes a platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase-pure single crystals | 1 | Partially Supported | Minor | Medium |
| A-02 | Orthorhombic U2Co3Si5-type, Ibam | 1 | Supported | none | Medium |
| A-03 | No superconductivity in investigated range | 1 | Supported | none | High |
| A-04 | Only one prior report on Ce2Rh3Ga5 [S1] | 1 | Cannot Evaluate | Cosmetic | Low |
| B-01 | µeff = 2.56 µB, localized Ce3+ | 1 | Supported | none | High |
| B-02 | Saturation ≈ 0.8 µB above 4 T | 1 | Supported | none | High |
| B-03 | CEF splitting 200-300 K | 1 | Supported | none | Medium |
| B-04 | Log increase of R from 45 K to 2 K | 1 | Supported | none | High |
| B-05 | No coherence drop; high residual value | 2 | Supported | none | High |
| B-06 | Kondo scale ≈ 5 K from entropy | 1 | Supported | none | Medium |
| B-07 | Local-moment Kondo system, TK ≈ 5 K | 2 | Supported | none | Medium |
| B-08 | C/T ≈ 2.2 J/molCe K² | 2 | Supported | none | High |
| B-09 | C/T ∝ T^−0.9, quantum-critical fluctuations | 2 | Partially Supported | Minor | Medium |
| C-01 | Phase transition at T0 | 2 | Supported | none | Medium |
| C-02 | Transition is AFM | 2 | Partially Supported | Minor | Medium |
| C-03 | Order suppressed by ≈ 0.5 T | 2 | Supported | none | Medium |
| C-04 | Third-order type transition | 2 | Partially Supported | Minor | Medium |
| C-05 | Weak AFM on Kondo background | 2 | Supported | none | Medium |
| C-06 | Sharpness excludes disorder | 2 | Partially Supported | Minor | Medium |
| D-01 | Maximum near 2 K at 1 T | 1 | Supported | none | High |
| D-02 | T² resistivity for H ≥ 2-3 T | 2 | Supported | none | Medium |
| D-03 | T² range > 5 K at 18 T | 1 | Supported | none | Medium |
| D-04 | Constant Cel/T after nuclear subtraction | 2 | Supported | none | Medium |
| D-05 | A scales with γ² | 2 | Partially Supported | Minor | Medium |
| D-06 | Conclusive field-induced Fermi liquid | 2 | Supported | none | Medium |
| D-07 | Strong decrease of effective mass | 1 | Supported | none | High |
| D-08 | R0 decreases by almost 40% to 18 T | 2 | Supported | none | High |
| D-09 | Follows Kadowaki-Woods relation | 2 | Partially Supported | Minor | High |
| E-01 | γ(H) proportional to A↑(H) | 2 | Unsupported | Major | Medium |
| E-02 | Good agreement of γ(H) with Costi curve | 2 | Supported | none | Medium |
| E-03 | TK definitions in [31] and [32] agree | 1 | Cannot Evaluate | Minor | Low |
| E-04 | TK,γ(0) = 3.96 K | 1 | Supported | none | Medium |
| E-05 | g ≥ 1.6, TK,Hγ* = 2.42 K | 1 | Supported | none | High |
| E-06 | Enhanced field sensitivity of mass | 2 | Unsupported | Minor | Medium |
| F-01 | R0 drop impossible for a Kondo lattice | 2 | Unsupported | Major | Medium |
| F-02 | Disorder gives field-independent ρ0 | 2 | Unsupported | Major | Medium |
| F-03 | Single-ion fit fails above 8 T | 2 | Partially Supported | Major | Medium |
| F-04 | R0 field scale ≈ 2× γ field scale | 2 | Partially Supported | Major | Medium |
| F-05 | Not one identical mechanism | 2 | Partially Supported | Major | Medium |
| F-06 | R0 linear in ln γ | 2 | Supported | none | High |
| F-07 | Approximate scaling, systematic differences | 2 | Supported | none | Medium |
| F-08 | Schlottmann fits high-T, not low-T isotherm | 2 | Supported | none | Medium |
| F-09 | Single-ion at high T, extra mechanism at low T | 2 | Partially Supported | Major | Medium |
| F-10 | TK = 2.5 K from Ki(T) | 1 | Supported | none | High |
| F-11 | H*scaling = 6.9 T | 1 | Supported | none | Medium |
| F-12 | msat = 0.544 µB from b | 1 | Supported | none | High |
| F-13 | Analysis confirms larger resistivity field scale | 2 | Partially Supported | Minor | Medium |
| F-14 | Same description fails for R0 and MR | 2 | Supported | none | Medium |
| F-15 | Residual resistivity not static disorder | 3 | Partially Supported | Major | Medium |
| F-16 | Additional scattering beyond single-ion Kondo | 3 | Partially Supported | Major | Medium |
| F-17 | Weak localization as candidate | 2 | Unsupported | Minor | Medium |
| G-01 | Striking resemblance to UBe13 | 2 | Partially Supported | Major | Medium |
| G-02 | Establishes a platform | 2 | Partially Supported | Major | Medium |
| G-03 | Rarely observed | 2 | Unsupported | Minor | Low |
| G-04 | Kondo dominant at high T as in UBe13 | 2 | Partially Supported | Minor | Medium |
| G-05 | May reflect more general interactions | 2 | Unsupported | Minor | Medium |

Totals: 30 Supported, 17 Partially Supported, 7 Unsupported, 0 Contradicted, 2 Cannot Evaluate (56 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Costi, PRL 85, 1504 (2000), read as arXiv:cond-mat/0004302v2 | full_text | confirmed |
| C-002 | Schlottmann, Z. Phys. B 51, 223 (1983) | metadata | unverified |
| C-003 | Rajan, Lowenstein, Andrei, PRL 49, 497 (1982) | abstract | confirmed |
| C-004 | Desgranges & Schotte, Phys. Lett. A 91, 240 (1982) | metadata | unverified |
| C-005 | Brison et al., J. Phys. France 50, 2795 (1989) | abstract | confirmed |
| C-006 | Andraka & Stewart, PRB 49, 12359 (1994) | abstract | confirmed |
| C-007 | Miranda, Dobrosavljević, Kotliar, PRL 78, 290 (1997), read as arXiv:cond-mat/9609193 | full_text | confirmed |
| C-008 | Jacko, Fjærestad, Powell, Nat. Phys. 5, 422 (2009), read as arXiv:0805.4275 | full_text | confirmed |
| C-009 | Mydosh, Rep. Prog. Phys. 78, 052501 (2015) | abstract | unverified |
| C-010 | Remenyi et al., J. Phys. France 47, 367 (1986) | abstract | confirmed |
| C-011 | Seidel & Pöttgen, Z. Kristallogr. 235, 53 (2020) | metadata | unverified |

## Appendix C: Limits of this review

- Statements resting on unverified sources: the frequency-dependence test for spin freezing in C-02 (C-009, abstract does not state it); the Schlottmann curve in Fig. 4 (C-002) was not checked against its source, so F-08 and F-11 are judged on the paper's figure and arithmetic only; the entropy criterion for TK (C-004) is used as a standard estimate without reading [27]; the content of [S1] regarding Ce2Rh3Ga5 (C-011) is unknown, so A-04 is Cannot Evaluate.
- Several sources were read only as abstracts (C-003, C-005, C-006, C-009, C-010); verdicts that use them carry Medium or Low confidence. Publisher sites for APS, Springer, EDP Sciences and HAL were not reachable from this session; arXiv preprints were used where available.
- No absolute resistivity, raw data or code were available; numbers read from figures (e.g. the A and γ² values in D-05, R0 values in Fig. 3) are approximate.
- The supplementary material was complete in the PDF; nothing referred to was missing.
- No sub-agents were used; the whole review, including verification, ran in one context (see 07_verification.md).
