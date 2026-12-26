# Review of "Noncollinear spin order, field-induced transitions, and short-range correlations in Cu4SO4(OH)6"

| | |
|---|---|
| Paper | arXiv:2612.08919v1 (5 Dec 2026); journal reference Phys. Rev. B 114, 014414 (2026), doi:10.1103/l362-1h1r |
| Notices on the paper | none found (arXiv page and Crossref record checked; APS landing page not reachable) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps the field–temperature phase diagram of the natural spin-1/2 mineral brochantite up to 24.1 T, for several field directions, and finds one field-induced transition in the ab-plane whose critical field moves smoothly from 5 T (a) to 13.9 T (b). This part is well supported by two independent bulk probes. Polarized neutron diffraction shows magnetic scattering consistent with k = 0 and with an in-plane moment having components beyond the a-axis, and constrained refinements favour noncollinear arrangements; but the refinement does not determine the moment size (0.6–1.1 µB fit equally well), reports no agreement factor for any collinear alternative, and the text's moment range and uncertainties disagree with its own Table S3. The proton NMR evidence for "quasi-static short-range correlations" above TN, and for the high-field H∥a state "resembling" that regime, is the weakest part: the paper's own two-frequency spectra show line shifts that scale with the applied field, as a field-induced shift does, not as a spontaneous internal field does. The single most important reason the noncollinear and short-range-correlation headlines are only partly established is that the alternatives (collinear order tilted in the ab-plane; field-induced paramagnetic shifts) were not tested quantitatively against data the paper already has.

**In plain language.** The authors measured how a copper mineral's magnetism changes with temperature and with strong magnetic fields pointed in different directions, and that map is solid. They also argue that the tiny magnetic moments point in several different directions rather than along one line, and that magnetic correlations form above the ordering temperature. The neutron data make the first idea plausible but do not prove it, and the magnetic-resonance data, read carefully, look more like the field simply polarizing the material than like spontaneous short-range order.

## 2. What the paper establishes

- **Phase diagram and field-induced transition (A-10, A-15, A-02–A-08, A-11–A-14).** SH maps to 24.1 T along a, b, c and at angles (Figs. 2, 3), and dc magnetization at five in-plane angles (Fig. 4), give a consistent H–T diagram (Fig. 5). The anomaly is suppressed for H∥a and H∥b (at ~5 T and ~13–14 T), unaffected for H∥c to 24.1 T, and the in-plane critical field and step size evolve continuously with angle. The magnetization roughly doubles at Ha and stays above the c-axis value to 30 T (with [C-001] for 20–30 T). Calibration of the thermometer in field and of the rotation angle is described. Values agree with [C-001] and with synthetic crystals [C-003].
- **Magnetic scattering is magnetic and commensurate (B-01, B-02).** Px polarization analysis with temperature scans cleanly separates weak magnetic intensity on strong nuclear peaks, e.g. (1 2 0); unpolarized maps show no superlattice peaks.
- **Refinement results as stated (B-06, B-09).** Within Γ4, equal moments and in-plane moments, all solutions in Table S3 are noncollinear.
- **NMR observations (C-01, C-03, C-04, C-06, C-08, C-10).** For H∥a* the proton spectrum develops a separated component below ~20 K at both 3.5 and 7.4 T, not seen for H∥b at 3.5 T; below TN spectra are complex and commensurate-like; at 1.7 K spectra on both sides of Ha are multi-component.
- **Hedged H∥b interpretation (D-01).** The H∥b magnetization and energy scale are consistent with a spin-flop-like reorientation.
- **Citations to DFT (E-01, E-02, A-16)** are accurate [C-004].
- The paper is candid that its refined structures are not unique and that NMR line-shape analysis is incomplete, and it supplies the refinement table (SM Table S3) that allows the moment question to be checked.

## 3. Main problems

### 3.1 Critical

**The short-range-correlation headline (C-05, D-06).** The title's third element, "short-range correlations", rests on two headline claims that are not established: that the NMR spectral change below ~20 K comes from quasi-static AFM short-range order (C-05), and that these are quasi-2D correlations in the bc-planes (D-06, which depends on C-05 and has no dimensionality measurement). The paper's own two-frequency spectra (Figs. 9a, 9b) show shifts that scale with the applied field, as a field-induced shift does; the evidence is set out under 3.2(b). The observation itself (a separated line below ~20 K for H∥a*, C-03) stands; its attribution does not. The paper's other headlines (phase diagram, noncollinear order in part) do not depend on these claims.

### 3.2 Major

**(a) Noncollinear ground state not established (B-10, B-11, B-12, B-03, E-05).** The refinement fixes all four moments equal, confines them to the ab-plane, and refines four angles at fixed moments (SM S3). Collinear alternatives are not quantitatively excluded: the only one tried (a P-1 collinear-chain model) is "significantly worse" with no R-factor (B-12), and no collinear Γ4 model with its common direction free in the ab-plane (the "rotated" model the Introduction mentions) is reported. The (2 0 0) signal said to "directly" show a b-component also receives a contribution from the a-component's 0.23 projection perpendicular to a* in this monoclinic cell, which the SM acknowledges in another context (B-03). The paper itself states the structures are not unique (Sec. III.C, IV), which conflicts with "unambiguously demonstrates" (Sec. I). DFT exchange in the cited [C-004] favours collinear order, which is not discussed. Independent support for an in-plane b-component exists in [C-003]. Resolve by refining a collinear ab-tilted Γ4 model and a b = 0 model against the same reflections, with a significance test.

**(b) Evidence behind the Critical finding: "quasi-static AFM short-range correlations" from NMR not shown (C-05 and D-06 Critical; C-09, D-05, D-07).** The spectral change below ~20 K is real, but its interpretation as spontaneous quasi-static SRO is not tested. Reading the line positions in Figs. 9a and 9b, the most-shifted line moves by −0.016/−0.021/−0.026 T at 3.5 T and by −0.044/−0.053/−0.058 T at 7.4 T (15/10/8 K): ratios 2.3–2.8 for a field ratio of 2.1. A spontaneous internal field would give a ratio near 1; a field-induced (Knight-type) shift, which is fractional [C-005], scales with field. The line is also one-sided, unlike the ± pairs of static antiferromagnetic fields. No T1/T2 or shift-versus-susceptibility analysis is shown. Consequently the claims that the correlations persist above Ha "where long-range order is suppressed" (C-09; also resting on SH data not shown, A-06), that the H∥a high-field state "resembles" the SRO regime (D-05), and that they are quasi-2D in the bc-planes (D-06; no dimensionality measurement) are not established. Resolve with shift-vs-χ and shift-vs-field analysis at both frequencies and T1/T2 between 6 and 40 K; diffuse neutron scattering above TN for dimensionality.

**(c) NMR arguments against collinear order and against a spin flop are not derived (C-07, D-03).** The "six lines for collinear order" count assumes three site classes; there are six H sites, and the operations of P2′1/a give one ± pair per site for any Γ4 structure, collinear or not, so the count cannot discriminate. Likewise, a flopped state is asserted to give a "much simpler" spectrum without simulation, while any polarized state has site-dependent shifts. Resolve with dipolar-field simulations for the candidate structures.

**(d) Exclusion of g-anisotropy rests on one ESR direction (D-02), weakening "different mechanism" for H∥a (D-04).** g = 2.03 along a* (spectrum not shown) cannot show isotropy. The large magnetization jump and low Ha for H∥a are real (A-12, A-13), so a different character of the H∥a transition is suggested, but the specific arguments (D-02, D-03) are unsupported and no field-dependent structure was measured. Resolve with ESR along b and c and neutron diffraction in field along a.

**(e) Model statements without calculation (E-03, E-04, D-08, A-09).** That the XXZ model "cannot explain" the ground state and transitions, that noncollinearity requires further-neighbour exchange, that the structure and M(H) are "mutually consistent" (and in the Conclusion, that the connection "has been established"), and that smooth Hc(θ) "confirms" noncollinearity are argued qualitatively. The need for interchain coupling is established (and was known [C-001]); the rest awaits a calculation of the XXZ + DM model with interchain couplings and of Hc(θ) for candidate structures.

**(f) Absence of order above Ha for H∥a rests on data not shown (A-06).** SH from 0.3 K at 5–9 T is "not shown"; the 2–8 K maps support only T ≥ 2 K.

## 4. Minor and cosmetic points

- B-07 (Contradicted, Minor): "0.45 to 0.9 µB … almost the same reliability factors" disagrees with SM Table S3 (RwF2 = 19.0% at 0.47 µB vs 14.1–15.0% for 0.6–1.1 µB). The best fits reach or exceed the spin-only Cu2+ moment, and 0.4 µB (near the earlier 0.30 ± 0.15 µB) fits much worse; this tension with [C-001] is not discussed.
- B-08 (Unsupported, Minor): 0.47(1) and 0.70(1) µB uncertainties are not consistent with a moment that the SM says was fixed and that the data do not constrain.
- B-15 (Contradicted, Minor, Medium confidence): Hb is said to match "a Zeeman energy of 1.5 meV corresponding to the observed gap"; the cited source reports a gap of 1.0(1) meV [C-001], also quoted by [C-003], which would correspond to 8.5 T. The erratum [C-002] could not be read.
- B-14 (Partially Supported): Jb ≈ 1.5 meV and Ja < 0.5 meV are bandwidth estimates attributed to [25, 26], which give no such values.
- B-05: Fig. 7c is captioned as all collected reflections but shows 15, against 23 in the text.
- B-13: the gap closing at TN is "not shown".
- C-02: two-class assignment of proton sites untested.
- A-01: twinning and stacking disorder, reported for crystals from the same source [C-001], are not characterised for the measured crystal or included in the refinement.
- Fig. 2 and Fig. 3 captions define ΔCp with different 24.1 T references; Fig. 4 and Fig. 1d captions omit the measurement temperature.
- The Discussion's "small moment canting off the ab-plane" for H∥c sits uneasily with "confined to the ab-plane".
- Reference [48] could not be found under its DOI (10.1201/9781003063049-204); the closest record is Tanaka and Motizuki, J. Phys. Soc. Jpn. 67, 1755 (1998), on Bi2CuO4.
- Supplementary material is only in the arXiv source archive, not as an ancillary file; data are "available from the authors upon reasonable request".

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [25] Nikitin et al. (read as arXiv:2407.12767v1, full text) [C-001]: supports in part. It supports the metamagnetic fields, INS model, prior collinear Γ4 model and the existence of low-dimensional correlations; it reports a gap of 1.0(1) meV (not 1.5 meV) and gives no Jb or Ja values.
- [26] Erratum to [25] [C-002]: could not access (metadata only; APS PDF blocked). Its content is unknown.
- [27] Chakkingal et al. (arXiv:2501.09654v2, full text) [C-003]: supports; it also argues independently for a b-component and in-plane moments.
- [17] Ginga et al. (arXiv:2504.12057v1, full text) [C-004]: supports the three statements cited; its conclusion that the computed exchange explains collinear order is not discussed by the paper.
- Standard-practice source: Curro, NMR review (arXiv:0812.1031, full text) [C-005], for the definition of the Knight shift as a fractional shift.
- Not read: [16] Vilminot et al., [46] dioptase, [47]–[49] g-factor references; none carries a verdict alone.

## 7. Methods

- Samples (Topic 1): composition and phase purity shown; twinning/stacking disorder and specimen identity not addressed (gap).
- SH and magnetization (Topic 2): sound for transition locations; reporting gaps (masses, temperatures, error bars, 0.3 K data not shown).
- Polarized neutrons (Topic 3): appropriate technique, clean magnetic signals; correction parameters, hydrogen incoherent background and the full reflection list missing.
- Refinement (Topic 4): the main gap; moment undetermined (0.6–1.1 µB), best fits at or above the spin-only value, no collinear alternative with R-factors, no significance tests, untested equal-moment and in-plane constraints.
- NMR (Topic 5): good data, two-frequency design not exploited; no shift, relaxation or simulation analysis.
- Consistency (Topic 6): Ha, Hb, TN consistent; gap, moment and Jb/Ja attributions inconsistent with [25].
- Statistics (Topic 7): few uncertainties; model preferences without criteria.
- Availability (Topic 8): data on request only.

## 8. What would settle the open questions

1. Refine, against the same 23 reflections, the best collinear Γ4 model with free in-plane direction, a b = 0 model, and the Fig. 8 models; report RwF2/χ², parameter counts and a significance test, and the moment interval (B-10, B-12, B-03, B-07, B-08).
2. From the existing NMR data, plot line shifts at 149.65 and 315.1 MHz against T and against bulk χa; add T1/T2 between 6 and 40 K (C-05, C-09, D-05, D-07).
3. Simulate 1H spectra from dipolar fields for the collinear model of [25], the Fig. 8 models, and a flopped state at 7.4 T (C-07, D-03).
4. Neutron diffraction in field along a above 5 T, and the 0.3 K SH data at 5–9 T (A-06, C-09, D-04).
5. ESR g-values along b and c (D-02).
6. Diffuse neutron scattering between TN and 20 K for correlation dimensionality (D-06).
7. A calculation of the XXZ + DM chain with interchain couplings for the ground state and M(H) (E-03, E-04, D-08, A-09).
8. Reconcile the gap value with [25]; list the source of Jb and Ja (B-15, B-14).

Item 2 (with item 6 for D-06) would resolve the Critical finding; item 1 would settle the main Major finding.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-10: H–T phase diagram to 24.1 T from M and SH | established |
| A-15: in-plane field-induced transition with critical field and character evolving continuously with angle | established |
| B-10: polarized neutrons reveal a noncollinear ground state confined to the ab-plane | established in part |
| C-05: spectral change below ~20 K due to (quasi-static) short-range AFM order | not established |
| D-01: H∥b transition might be spin-flop-like | established |
| D-04: H∥a transition arises from a different mechanism | established in part |
| D-05: H∥a high-field state resembles the SRO regime above TN | established in part |
| D-06: configuration related to quasi-2D correlations in bc-planes | not established |
| E-03: XXZ single-exchange model cannot explain ground state and field-induced phases; interchain and anisotropic interactions needed | established in part |
| E-05: brochantite established as low-symmetry Cu magnet with noncollinear order and complex field-induced behaviour | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | High-quality natural crystals | 1 | Partially Supported | Minor | Medium |
| A-02 | λ peak at TN = 6 K | 1 | Supported | none | High |
| A-03 | Anomaly shifts down for H∥a, b | 1 | Supported | none | High |
| A-04 | H∥b anomaly to ~13 T, none to 24.1 T | 1 | Supported | none | High |
| A-05 | H∥c anomaly unchanged | 1 | Supported | none | High |
| A-06 | No anomalies 5–9 T down to 0.3 K (not shown) | 2 | Unsupported | Major | Medium |
| A-07 | Continuous angular variation of SH anomaly | 1 | Supported | none | High |
| A-08 | Single transition at intermediate angles | 1 | Supported | none | High |
| A-09 | Smooth Hc(θ) confirms single noncollinear system | 2 | Partially Supported | Major | Medium |
| A-10 | H–T phase diagram to 24.1 T | 1 | Supported | none | High |
| A-11 | Ha = 5 T, Hb = 13.9 T | 1 | Supported | none | High |
| A-12 | Magnetization roughly doubles at Ha | 1 | Supported | none | High |
| A-13 | Ma > Mc up to 30 T | 1 | Supported | none | High |
| A-14 | Field components at angles (4.5 T, ≈14 T) | 1 | Supported | none | High |
| A-15 | Field-induced transition evolving continuously | 2 | Supported | none | High |
| A-16 | Polymorphs magnetically similar [17] | 1 | Supported | none | High |
| B-01 | No extra superlattice reflections | 1 | Supported | none | High |
| B-02 | Magnetic SF intensity at (1 2 0) | 1 | Supported | none | High |
| B-03 | (2 0 0) directly shows b-component | 2 | Partially Supported | Major | Medium |
| B-04 | Flipping ratio ~20 | 1 | Supported | none | Medium |
| B-05 | 23 reflections collected | 1 | Partially Supported | Minor | Medium |
| B-06 | Γ4 (P2′1/a) best | 1 | Supported | none | Medium |
| B-07 | 0.45–0.9 µB almost same R | 2 | Contradicted | Minor | High |
| B-08 | Moments 0.47(1), 0.70(1) µB | 2 | Unsupported | Minor | High |
| B-09 | All refined structures noncollinear | 2 | Supported | none | High |
| B-10 | Noncollinear ab-plane ground state | 2 | Partially Supported | Major | Medium |
| B-11 | "Unambiguously demonstrates" noncollinear | 2 | Partially Supported | Major | Medium |
| B-12 | P-1 collinear model significantly worse | 2 | Unsupported | Major | Medium |
| B-13 | Gap closes at TN (not shown) | 1 | Unsupported | Minor | High |
| B-14 | Jb ≈ 1.5 meV, Ja < 0.5 meV | 2 | Partially Supported | Minor | Medium |
| B-15 | Hb matches Zeeman energy of 1.5 meV gap | 1 | Contradicted | Minor | Medium |
| C-01 | Two-Gaussian line at 100 K | 1 | Supported | none | Medium |
| C-02 | Two classes of proton sites | 1 | Partially Supported | Minor | Medium |
| C-03 | Splitting below ~20 K for H∥a* | 1 | Supported | none | High |
| C-04 | No comparable evolution for H∥b | 1 | Supported | none | High |
| C-05 | Spectral change due to SRO | 2 | Unsupported | Critical | Medium |
| C-06 | Evolution also above Ha | 1 | Supported | none | High |
| C-07 | Collinear AFM inconsistent with NMR | 2 | Unsupported | Major | Medium |
| C-08 | Multi-component spectra at 1.7 K both sides of Ha | 1 | Supported | none | High |
| C-09 | Correlations persist where LRO suppressed | 2 | Unsupported | Major | Medium |
| C-10 | Commensurate-like splitting for H∥b | 1 | Supported | none | Medium |
| D-01 | H∥b might be spin-flop-like | 1 | Supported | none | Medium |
| D-02 | g = 2.03 implies isotropic g | 2 | Unsupported | Major | High |
| D-03 | Multi-component NMR disfavors spin flop for H∥a | 2 | Unsupported | Major | Medium |
| D-04 | H∥a transition from a different mechanism | 2 | Partially Supported | Major | Medium |
| D-05 | H∥a high-field state resembles SRO regime | 2 | Partially Supported | Major | Medium |
| D-06 | Quasi-2D bc-plane correlations | 2 | Unsupported | Critical | Medium |
| D-07 | SRO regime is a crossover | 1 | Partially Supported | Minor | Medium |
| D-08 | Structure and M(H) mutually consistent | 2 | Unsupported | Major | High |
| E-01 | DFT: J1 larger by factor 3–100 | 1 | Supported | none | High |
| E-02 | FM and AFM J2 from ab initio | 1 | Supported | none | High |
| E-03 | XXZ single-exchange model cannot explain | 2 | Partially Supported | Major | Medium |
| E-04 | Noncollinearity implies J1 alone insufficient | 2 | Unsupported | Minor | Medium |
| E-05 | Establishes noncollinear low-symmetry Cu magnet | 2 | Partially Supported | Major | Medium |

Totals: 27 Supported, 13 Partially Supported, 12 Unsupported, 2 Contradicted, 0 Cannot Evaluate (54 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Nikitin et al., Phys. Rev. Research 5, 033111 (2023) [paper's ref. 25], read as arXiv:2407.12767v1 | full_text | confirmed |
| C-002 | Nikitin et al., Erratum, Phys. Rev. Research 6, 039001 (2024) [paper's ref. 26] | metadata | unverified |
| C-003 | Chakkingal et al., Phys. Rev. Materials 9, 054407 (2025) [paper's ref. 27], read as arXiv:2501.09654v2 | full_text | confirmed |
| C-004 | Ginga et al., Phys. Rev. Materials 9, 094412 (2025) [paper's ref. 17], read as arXiv:2504.12057v1 | full_text | confirmed |
| C-005 | Curro, Rep. Prog. Phys. 72, 026502 (2009), read as arXiv:0812.1031v1 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material was not in the PDF and had no ancillary entry; it was obtained from the arXiv source archive and read in full. Items the paper says are "not shown" (SH at 5–9 T to 0.3 K, ESR spectrum, gap temperature dependence) are unavailable anywhere.
- The erratum to [25] (C-002) could not be read (APS returned a browser check), so whether it altered values used here (e.g. the gap) is unknown; B-15 is held at Medium confidence for that reason. [25], [27] and [17] were read as their arXiv versions, which may differ from the published versions.
- The APS landing page of the paper itself could not be opened; notices were checked via arXiv and Crossref only.
- NMR line positions were read from the published figure (±0.001 T); no raw data were available. The symmetry argument in C-07 is the reviewer's own derivation from the magnetic space group in SM Table S2, not a calculation from the paper.
- Raw data are available only on request; no reanalysis of neutron intensities was possible.
- References [16], [46]–[49] were not read; no verdict rests on them.
- Single-agent run: no sub-agent tool was available, so Phase 7 was not done in a fresh context.
