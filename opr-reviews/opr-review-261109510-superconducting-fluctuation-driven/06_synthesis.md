# Review of "Superconducting Fluctuation Driven Quantum Transport in Bi2Sr2CaCu2O8+δ Thin Films"

| | |
|---|---|
| Paper | arXiv:2611.09510, v1 (6 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-13). The arXiv comment states that the paper's central inferences and figures changed relative to arXiv:2511.00803; that earlier record was withdrawn as v2 on 12 Aug 2026 [C-009]. That notice is on a different record and withdraws nothing in this paper. |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports R(T), I–V, magnetoconductance (MC) and Hall data on RF-sputtered Bi-2212 films. It concludes that superconducting fluctuations (SF) dominate MC across the transition, that a weak-antilocalisation-like (WAL-like) MC appears only in a narrow window above the SF regime, that BKT physics governs the resistive tail, and that the Hall sign reverses near Tc. What holds:
- a large negative MC that grows steeply toward Tc and has the shape of field-suppressed AL+MT fluctuation conductivity (C-08, C-13 in part);
- BKT-consistent R(T) and I–V in one film (B-05 in part);
- a clear Hall sign reversal within the transition (E-01);
- an HLN-shaped weak MC at 82–90 K (C-04).

What does not hold is the quantitative and mechanistic layer built on these fits. The fitted parameters are internally inconsistent: the D bound does not follow from the paper's own Eq. 13, D varies about tenfold, and τφ is 10²–10³ times the Bi-2212 transport value. The "SF-free WAL window" is asserted, not tested, and conflicts with the second film. The control film cannot isolate the role of superconductivity. The novelty claim that SF in BSCCO had been studied only spectroscopically is contradicted by the paper's own reference [34]. The most important reason is that each regime assignment rests on separate, loosely constrained fits rather than on a joint model with physically fixed parameters.

**In plain language.** Near the temperature where these films become superconducting, a magnetic field strongly reduces their conductance, and the paper shows this convincingly. The authors also see a much smaller effect at somewhat higher temperatures and interpret it as a quantum-interference effect that exists only alongside superconductivity. The numbers extracted from the fits do not behave as that interpretation requires, and the one comparison sample was measured under very different conditions. The broad picture, that superconducting fluctuations dominate near the transition, is plausible and partly shown. The finer claims are not yet established.

## 2. What the paper establishes

- **Material and films.** The films are predominantly c-axis Bi-2212: the (00l) spacing gives c ≈ 30.7 Å (A-01).
- **Fluctuation-shaped MC near Tc.** In B08D at 68–78 K (T/Tc ≈ 1.02–1.17), the AL+MT form reproduces the MC shape (C-08). The MC magnitude grows from ≈1 μS at 90 K to ≈12 mS at 68 K. A large, field-suppressed fluctuation contribution just above Tc is shown in shape and trend (C-13, narrower form).
- **HLN functional form at 82–90 K.** A weak negative MC (≈1–3 μS at 0.8 T) is well described by the HLN expression and not by a pure B² law (C-04, C-06). My recomputation of the HLN magnitude from the fitted α′ and ℓφ agrees with the plotted curve.
- **BKT-consistent behaviour in one film.** In B18 the Halperin–Nelson TBKT and the α = 3 crossing of the I–V exponent agree to within ≈0.8 K (66–67 K) (B-04, B-05 in part). That is a useful internal consistency check.
- **Hall sign reversal.** In B08D the Hall coefficient changes sign at ≈78 K within the resistive transition, and Rxy vanishes with Rxx. The data are properly antisymmetrised (E-01, E-05). This is consistent with the known Hall anomaly of Bi-2212 near Tc [C-006] (E-03, F-07).
- **Hedged exclusion of Fermi-surface reconstruction**, stated with appropriate caution (C-02).
- **Control film shows WL.** The non-superconducting film B59g shows weak localisation at 2 K (D-01).

## 3. Main problems

### 3.1 Critical

**K1. The control does not test whether WAL needs superconductivity (D-03, with D-02).** The abstract's inference that the WAL-like MC "emerges only in conjunction with superconducting fluctuations" rests on one non-superconducting film (B59g; Fig. S5, Table S3). That film was measured only at 2 K, not in the 80–90 K window, and it differs from the superconducting films in resistance (≈13 kΩ vs ≈0.2 kΩ), sign of dR/dT and thickness (120 nm vs 35–40 nm). It shows WL, which is expected for a strongly disordered film at 2 K whatever the role of superconductivity. The main text says controls "show no such cusp", while SI §5 describes "a pronounced low-field cusp". The paper also places the WAL-like window where "SF does not exist" (C-12), which sits uneasily with WAL arising "only in conjunction with" SF. No narrower form of the inference is established. Resolution: MC at 80–110 K on a metallic, non-superconducting BSCCO film of similar thickness, or on the same film with superconductivity suppressed.

### 3.2 Major

**M1. Fit parameters are internally inconsistent, so the SF analysis is not a quantitative test (C-09, C-10, C-13, B-01; Topic 3).**
- The D bound (10⁻⁶–10⁻⁴ m²/s) is said to follow from Hc2(0) = 50–150 T via Eq. 13. With Tc = 66.5 K, Eq. 13 gives 3.4 × 10⁻⁵ to 1.0 × 10⁻⁴ m²/s (paper: Eq. 13, p. 6).
- The quoted ℓφ and τφ imply D ≈ 1.9 × 10⁻⁴ m²/s at 68 K and ≈2 × 10⁻⁵ m²/s at 78 K, for what Eq. 13 treats as a material constant.
- τφ rises tenfold between 78 and 68 K.
- The R(T) τφ (2.06 × 10⁻⁹ s) exceeds its own stated bound and is ≈10³ times the τφ found in the Bi-2212 transport study the paper cites [C-004].
- At 68 K the MC (≈12 mS) exceeds the normal-state conductance and is ≈20 times the maximum single-layer AL conductance. The perturbative formulas are applied outside their regime, without conversion to sheet conductance per CuO2 layer.
- The free coefficient C that carries the MT magnitude is not reported.

Resolution: fits with D shared across temperatures and bounded by Eq. 13; AL at its theoretical per-layer amplitude; a parameter table with uncertainties.

**M2. The "WAL-like window where SF does not exist" is established only as a functional description (C-12, C-05, C-03, C-11, C-14).**
- Absence of SF at 82–90 K is asserted; no physically bounded SF fit is shown there.
- The second film (B18) is said to be SF-dominated up to T/Tc ≈ 1.31 (Fig. S2b), overlapping B08D's WAL window (T/Tc ≈ 1.20–1.35).
- Within the window, α′ falls from 3.76 to 0.15 and ℓφ rises with temperature (21.9 → 34.8 nm), both against WAL expectations. ℓφ is about the film thickness, so the 2D form is marginal.
- The combined model (Eq. 8) is defined but never fitted, so the "coexistence at 80 K" is inferred from two separate failures.
- In the SI, a B18 panel labelled 105 K (Fig. S2f) shows ≈ −48 mS, inconsistent with the claim that SF is absent above 100 K.

Resolution: a joint SF + HLN fit with physically fixed parameters across 72–110 K in both films, in reduced temperature; angle-dependent MC.

**M4. BKT is "consistent with", not "confirmed" (B-05, B-09, F-04, B-08).**
- α(T) falls smoothly over ≈15 K, with no jump. The exponents come from the high-current ends of curved traces at mA currents.
- The cited NbN study warns that such high-power exponents are "unrelated to BKT-physics" [C-002]. The paper's attribution of the Ohmic regime to Joule heating is the reverse of what that source says (B-07).
- The HN window for B18 extends above Tc.
- B08D's TBKT (39.9 K in the text, 33 K in Table S3) is extrapolated 15 K below a window in which R is already zero.
- TBKT/Tc differs widely between films (≈0.88 vs ≈0.60).

Resolution: low-current I–V with a heating check, and an independent superfluid-stiffness measurement.

**M5. Novelty claim contradicted (F-02; not a headline claim, since the abstract and conclusions do not rely on it).** The paper says SF in BSCCO has been measured "spectroscopic rather than via electronic transport". Its own reference [34] is a transport fluctuation-conductivity study of Bi-2212, and it states that earlier whisker, single-crystal and thin-film transport data exist [C-004]. Reference [25] reports spectroscopic, thermodynamic and magnetic evidence but does not show that transport studies are lacking [C-003].

**M6. Reproducibility and the Hall interpretation overstated (F-03, E-02, F-01).** The qualitative sequence repeats in two films, but the temperature boundaries do not. The third film (B06C) has no MC analysis. The Hall reversal occurs at ≈1.17 Tc, at a field-independent temperature, in one film. "Coincident with the onset of superconductivity" and "concomitant" with the WAL window are not tested, and the "correlation" with the WAL-like MC (E-04) is not shown.

## 4. Minor and cosmetic points

- TEM "supermodulation along the (119) axis" is not shown by an indexed pattern (A-02).
- B18 thickness: 35 nm (Fig. 1) vs 40 nm (Table S3) (A-03).
- The growth recipe in Section 4 does not match Table S2 (A-04).
- The B18 R(T) fit is over 78–88 K, but the conclusion covers 78–100 K (B-02). The amplitudes are not reported (B-03).
- B18 TBKT is 66.85, 66.15 and 67 K in different places; the Fig. 1(d) arrow sits at ≈72 K (B-04).
- The explanation of the 0.8 K TBKT difference is untested (B-06).
- The cusp is absent (the MC is dome-shaped) at 80–90 K (C-01). The μS-to-mS jump is between 78 and 72 K, not at 80 K (C-07).
- The HLN residual is small but mirror-symmetric, not shown to be random (C-15).
- The onset field in Fig. 2(a) is called Hc1 (C-16).
- Hall "carrier concentration" is used near Tc (E-01).
- The NbN case is cited to a BKT paper with no MC crossover (F-08). The τφ range is cited to a Bi-2212 source that reports values outside it (F-09).
- The device-readiness claim conflicts with the stated avoidance of lithography (F-06).
- Duplicate references: [6] = [7], [8] = [43]. Ref [40] journal given as "J. Phys." (J. Phys. C).
- The abstract begins "SSuperconducting".
- Table S3's "Tc0" has no stated criterion.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [5] Yadav et al. (TiN): supports its use for the SF–WL crossover and the free MT coefficient [C-001].
- [24] Weitzel et al. (NbN): supports in part. It supports I–V as a BKT probe, but it does not report an MC crossover, and it contradicts the Joule-heating explanation of the Ohmic regime [C-002].
- [25] He et al. (Bi-2212): supports in part. It reports spectroscopic, thermodynamic and magnetic SF evidence, but is not evidence that transport studies are lacking. Crossref records a publisher correction (2021-10-26), whose content was not seen [C-003].
- [34] Truccato et al. (Bi-2212 whiskers): does not support the τφ range it is cited for, and contradicts the novelty claim F-02 [C-004]. It was read as the arXiv preprint, whose title and authors differ from the published record.
- [48] Wang et al. (Hc2): could not access beyond the abstract. The C-10 issue does not depend on it [C-005].
- [52] Zhao et al. (Hall reversal): supports in part [C-006]. A published Comment and Reply exist; they were not read.

## 7. Methods

- Sound: phase identification by c-axis spacing; Hall antisymmetrisation; the use of two analyses for TBKT in B18; MC measured over a wide temperature range on more than one film.
- Gaps:
  - growth parameters inconsistent and doping not estimated (Topic 1);
  - no device geometry or excitation current, and MC not in sheet units (Topic 2);
  - fluctuation fits loosely constrained, with inconsistent parameters, and Gaussian theory applied where corrections exceed the normal conductance (Topic 3);
  - regime boundaries set by separate fits, with no joint model or selection criterion (Topic 4);
  - BKT analysis without heating checks or stiffness data (Topic 5);
  - control and replication weak (Topic 6);
  - Hall raw data not shown (Topic 7);
  - many values differ between text, figures and tables (Topic 8);
  - no data or code statement (Topic 9).

## 8. What would settle the open questions

In order of how much each would decide. The smallest set that would resolve the Critical finding (K1) is item 2.

1. A joint SF + HLN fit of the MC across 68–110 K for every film, with D shared across temperatures and bounded by Eq. 13, AL at its theoretical per-layer amplitude, MC in sheet conductance, and all parameters tabulated with uncertainties (M1, M2).
2. **[Resolves K1]** MC at 80–110 K on a metallic, non-superconducting BSCCO film of similar thickness (K1).
3. Low-current I–V with a heating test, plus kinetic-inductance or two-coil superfluid stiffness on the same film (M4).
4. Rxy(T) at several fields in more than one film, with the sign-change temperature against field and against Tc criteria (M6).
5. Corrections: the Fig. S2(f) temperature label, a single per-sample parameter table, and a restated novelty claim against the Bi-2212 fluctuation-conductivity literature (M2, M5, Topic 8).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-13: SF the dominant mechanism of MC across the transition | established in part |
| C-04: MC at 82–90 K well described by HLN | established |
| C-12: WAL-like cusp in a window where SF does not exist | established in part |
| B-05: BKT transition confirmed by I–V and R(T) | established in part |
| B-09: quasi-2D transport demonstrated via BKT | established in part |
| D-03: WAL emerges only in conjunction with SF (control) | not established |
| E-01: Hall sign change hole- to electron-like near Tc | established |
| E-02: sign reversal coincident with onset of superconductivity | established in part |
| F-01: magnetotransport governed by SF and vortex physics, QI subordinate | established in part |
| F-03: reproducible across multiple samples | established in part |
| F-04: BKT signatures underscore pairing-driven physics | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 2212 phase by XRD and TEM | 1 | Supported | none | Medium |
| A-02 | Supermodulation along (119) | 1 | Unsupported | Minor | Medium |
| A-03 | Thickness 35–100 nm | 1 | Partially Supported | Cosmetic | High |
| A-04 | Growth recipe | 1 | Partially Supported | Minor | High |
| B-01 | B18 SF fit values Tc, τ, τφ | 2 | Partially Supported | Minor | Medium |
| B-02 | R(T) 78–100 K governed by SF | 2 | Partially Supported | Minor | Medium |
| B-03 | Amplitudes consistent with literature | 1 | Unsupported | Minor | High |
| B-04 | HN fit; vortex unbinding | 2 | Partially Supported | Minor | Medium |
| B-05 | I–V confirms BKT | 2 | Partially Supported | Major | Medium |
| B-06 | 0.8 K difference explained | 2 | Unsupported | Minor | Medium |
| B-07 | α ≈ 1 from Joule heating | 1 | Contradicted | Minor | Medium |
| B-08 | B08D TBKT = 39.9 K | 2 | Unsupported | Minor | Medium |
| B-09 | Quasi-2D via BKT | 2 | Partially Supported | Major | Medium |
| C-01 | Cusp across broad T range | 1 | Partially Supported | Minor | High |
| C-02 | Fermi-surface reconstruction unlikely | 1 | Supported | none | Medium |
| C-03 | 2D from ℓφ ≫ thickness | 1 | Partially Supported | Major | Medium |
| C-04 | HLN describes 82–90 K | 1 | Supported | none | Medium |
| C-05 | WAL from SOC; α′ < 1 | 2 | Unsupported | Major | Medium |
| C-06 | HLN better than B² | 1 | Supported | none | Medium |
| C-07 | HLN fails below 80 K | 1 | Partially Supported | Minor | High |
| C-08 | SF model describes 68–78 K | 2 | Supported | none | Medium |
| C-09 | τφ, ℓφ values; long-range coherence | 2 | Unsupported | Minor | Medium |
| C-10 | D bound from Hc2 | 1 | Contradicted | Minor | High |
| C-11 | SF + WAL coexist at 80 K | 2 | Unsupported | Minor | Medium |
| C-12 | WAL-like where SF absent | 2 | Partially Supported | Major | Medium |
| C-13 | SF dominant across transition | 2 | Partially Supported | Major | Medium |
| C-14 | B18 SF 80–100 K, WAL 100–110 K | 2 | Contradicted | Major | Medium |
| C-15 | HLN residual random | 1 | Partially Supported | Minor | Medium |
| C-16 | Zero R up to Hc1 | 1 | Unsupported | Minor | Medium |
| D-01 | B59g semiconducting, WL at 2 K | 1 | Supported | none | High |
| D-02 | Controls show no such cusp | 1 | Partially Supported | Minor | High |
| D-03 | WAL only with SF | 2 | Unsupported | Critical | Medium |
| E-01 | Hall sign change near Tc | 1 | Supported | none | Medium |
| E-02 | Reversal coincident with onset | 2 | Partially Supported | Major | Medium |
| E-03 | Breakdown of single-band transport | 1 | Supported | none | Medium |
| E-04 | Correlated WAL-like MC and Hall reversal | 2 | Unsupported | Minor | Medium |
| E-05 | Strong T dependence of Hall slope | 1 | Supported | none | High |
| F-01 | SF and vortex physics govern; QI subordinate | 2 | Partially Supported | Major | Medium |
| F-02 | SF in BSCCO only spectroscopic | 2 | Contradicted | Major | High |
| F-03 | Reproducible across samples | 2 | Partially Supported | Major | Medium |
| F-04 | BKT underscores pairing physics | 2 | Partially Supported | Major | Medium |
| F-05 | Motivates pairing-first theory | 1 | Partially Supported | Minor | Medium |
| F-06 | Suitable for nanofabrication | 1 | Unsupported | Minor | Medium |
| F-07 | Prior Hall reversal attributed to vortices | 1 | Supported | none | Medium |
| F-08 | Prior crossovers in NbN, TiN, SnInTe | 1 | Partially Supported | Minor | Medium |
| F-09 | τ, τφ constraint ranges | 1 | Unsupported | Minor | Medium |
| F-10 | BKT describes such systems | 1 | Partially Supported | Minor | Low |

Verdict counts: 10 Supported, 21 Partially Supported, 12 Unsupported, 4 Contradicted, 0 Cannot Evaluate (47 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yadav et al., Nanoscale 16, 20319 (2024) | full_text | confirmed |
| C-002 | Weitzel et al., PRL 131, 186002 (2023) | full_text | confirmed |
| C-003 | He et al., PRX 11, 031068 (2021) | full_text | confirmed |
| C-004 | Truccato et al., JPCM 18, 8295 (2006) | full_text | confirmed |
| C-005 | Wang et al., Science 299, 86 (2003) | abstract | confirmed |
| C-006 | Zhao et al., PRL 122, 247001 (2019) | full_text | confirmed |
| C-007 | Venditti et al., PRB 100, 064506 (2019) | abstract | confirmed |
| C-008 | Larkin & Varlamov, Theory of Fluctuations in Superconductors (2005) | metadata | unverified |
| C-009 | arXiv:2511.00803 landing page | abstract | confirmed |
| C-010 | Wang et al., Natl. Sci. Rev. 11 (2023), ref [19] | metadata | unverified |
| C-011 | Kötzler & Kaufmann, PRB 56, 13734 (1997), ref [20] | metadata | unverified |
| C-012 | Wang et al., Nano Lett. 22, 792 (2022), refs [6]/[7] | metadata | unverified |
| C-013 | Halperin & Nelson, JLTP 36, 599 (1979) | metadata | unverified |

## Appendix C: Limits of this review

- **Sources.** References [4], [35] and [36] (cited for τ ranges) were not opened. Reference [48] was read as an abstract only. Reference [25]'s correction notice could not be read, because the publisher page was blocked. The Comment and Reply on [52] were not read. Truccato et al. [34] and the other arXiv sources were read as preprints, which may differ from the published versions; for [34] the preprint title and author list differ from the record.
- **Supplementary material.** The SI is included in the PDF. Items referred to but not found: TEM over "multiple regions"; more than one control film; the R(T) behind τ ≈ 1.8 × 10⁻¹⁵ s and τφ ≈ 2.4 × 10⁻¹⁰ s.
- **Data.** No raw data or fit parameters were available. Values were read from figures at 250–300 dpi, so read-off values carry a few per cent uncertainty.
- **The ad hoc benchmark on Gaussian fluctuation validity** [C-008] is unverified judgement. The finding it informs (C-13 (ii)) rests mainly on numbers in the paper.
- **Run.** No sub-agents were available. All phases ran in a single agent, so the Phase 7 check was done by the same agent that wrote the review (see 07_verification.md).
