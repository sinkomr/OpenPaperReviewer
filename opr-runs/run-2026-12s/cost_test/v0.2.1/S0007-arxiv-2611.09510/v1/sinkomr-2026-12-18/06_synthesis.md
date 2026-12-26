# Review of "Superconducting Fluctuation Driven Quantum Transport in Bi2Sr2CaCu2O8+δ Thin Films"

| | |
|---|---|
| Paper | arXiv:2611.09510, v1 (6 Nov 2026) |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-18) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.1 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.352 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. Six sources stay unverified: the two original sources for the HLN and Halperin–Nelson forms (C-002, C-004), two background reviews (C-001, C-003), the source of the Bc2(0) range ([48], C-013) and [51] (C-024); only abstracts or records could be read for them, and what they would show is not claimed. No Critical or Contradicted verdict rests on them.

## 1. Summary

The paper reports magnetotransport on sputtered Bi2Sr2CaCu2O8+δ films (four samples; three superconducting) and concludes that superconducting fluctuations (SF) dominate the magnetoconductance (MC) near the transition, that a narrow window above it holds a weak-antilocalization-like (WAL-like) cusp described by the HLN formula, that BKT physics governs the transition, and that a Hall sign reversal marks a reorganization of transport. What holds: the cusp is real and large; the AL+MT field dependence reproduces the MC of one film at 68–78 K over three orders of magnitude; the R(T) foot and I–V exponent of one film are compatible with a BKT transition near 66–67 K; the Hall resistance of one film reverses sign near 78 K. What does not: the attribution of the 82–90 K cusp to quantum interference is not distinguished from a fluctuation tail (the sum of SF and WAL is never fitted and the same T/Tc range is fitted by SF in one sample and HLN in another), and the sole control is one insulating film measured at 2 K, so "WAL emerges only in conjunction with SF" has no evidence behind it. The single most important reason is that the control and the mechanism assignment do not test the claim they are used for.

**In plain language.** The authors measured how a thin film's electrical conductance changes with a magnetic field as it approaches superconductivity. They say that very close to the transition the change comes from short-lived electron pairs, and that slightly further away it comes from a quantum wave effect of single electrons. Their data show the shape of the curves clearly, but the same shape can be produced by pair fluctuations alone, and they did not run the test that would tell the two apart. Their comparison film was measured at a very different temperature, so it cannot show what they say it shows.

## 2. What the paper establishes

- A pronounced low-field MC cusp exists from about 27 to 90 K in these films (C-01, D-01, D-02) and in a third film (G-05 shows raw R(B)).
- For B08D at 68, 72 and 78 K the field dependence of ΔG has the AL+MT shape with free parameters, over ΔG from about −11 mS to −33 µS (C-04). That is a real descriptive result.
- A two-parameter HLN form describes the 82 and 90 K traces within ±0.8 T (D-01); a −B² law does not, and a classical orbital term is far too small by the paper's own τ: (ω_cτ)² ≈ 1.6e-7 against ΔG/G of about 6e-4 (D-05).
- For B18 the R(T) foot and the I–V exponent are compatible with a BKT transition near 66–67 K (B-12), a statement made as "consistent with".
- R_xy of B08D reverses sign near 78 K (E-01, E-02) and a sign change is not possible in a single-carrier Drude picture (E-05).
- Methods done well: delta-mode four-probe measurement, antisymmetrized Hall data, AFM thickness, fits drawn over the data, a stated −B² comparison, a residual plot, and the use of the label "WAL-like" for the functional form; the SI shows more samples than the main text does. These are properties of the work shown, not of the people.

## 3. Main problems

### 3.1 Critical

#### I-1: The control does not test that WAL "emerges only in conjunction with superconducting fluctuations" (D-08, D-09)

The only control (B59g, Fig. S5, p. 15) is one 120 nm film whose R rises on cooling from about 2000 Ω at 115 K to about 11 500 Ω at 3 K, measured in field only at 2 K, where it shows a WL-type (opposite-sign) cusp. The superconducting films show the cusp at 80–110 K. Nothing is measured on a non-superconducting film in that window, and the film differs in thickness, anneal (830 °C, 3 h) and state. The abstract says "samples"; one is shown. The inference "emerges only in conjunction with superconducting fluctuations" also sits against the paper's own statements: the abstract puts the WAL window "where SF does not exist", the SI says SF "are absent" above 100 K in B18 while the cusp persists (p. 12), and Table S3 lists SF and WAL as coexisting in three samples. Resolving it needs a matched non-superconducting film measured at 80–110 K and a direct test of the SF alternative in that window (I-2). The SI's reply (Sec. 5, p. 15: the control "demonstrates that the low-field cusp in the MC observed in the superconducting samples is fundamentally different in origin") compares the sign of a cusp at 2 K with a cusp at 80–110 K and does not test the SF or inhomogeneity alternative, so the objection stands.

### 3.2 Major

#### I-2: The 80–100 K cusp is assigned to WAL by choice of fit function (D-03, F-06, G-04)

The HLN form fits the 82 and 90 K traces of B08D, but α′ falls from 0.85 to 0.15 and ℓφ rises from 27.5 to 34.8 nm over 8 K (Fig. 2f–g), where dephasing would shorten it; ℓφ is about the 35 nm thickness, where the 2D form stops being appropriate. No SF form is fitted at those temperatures, and Eq. 8 (SF plus WAL) is never fitted, not even at 80 K where the paper says both act. For B18 the SF form is shown to fit 90, 95 and 100 K (T/Tc 1.18–1.31, Fig. S2b–d) while HLN is used at T/Tc 1.23–1.35 for B08D. Fluctuation signatures in Bi-2212 are reported to about 1.4 Tc (Nernst onset about 30 K above Tc at optimal doping: C-006; diamagnetism onset 1.4 Tc: C-008), although both papers favour phase fluctuations over Gaussian ones. Between samples the regimes differ by 20–30 K and T_BKT by 27 K (Table S3, G-04). The introduction itself argues the persistent cusp is "more naturally understood" as SF (p. 2). Resolving it needs the joint fit with a constant D and tabulated parameters at 78–110 K on at least two samples, and a field-orientation test.

#### I-3: SF dominance across the transition regime rests on three fitted temperatures with a free amplitude (C-07, F-05, F-07)

The AL term has a fixed amplitude, ΔG_AL(0) = e²/(16ħ ln(T/Tc)); at 68 K I estimate it is 0.73 mS and changes by at most 0.07 mS at 0.8 T for D ≤ 1e-4 m²/s, against −11 mS observed (calculation, treating ΔG as a sheet conductance; the geometry is not given). The data therefore come from the MT term with the extra coefficient C, which must be about 2–6 at 68 K and varies by one to two orders of magnitude to 78 K (range over D and τφ within the stated bounds). C and D are never reported. The excess conductance at 68 K is 4–6 times the normal-state value, outside the perturbative range. The equations come from [5], which fits SF and WL together and finds SF at about 77 % at T/Tc = 1.02, equal to WL near 1.2 Tc (C-011), and from [47], which fits AL, MT, DOS and WL together (C-010). Below 66.5 K the MC is not analysed although the abstract's claim covers the "transition regime" and its closing sentence includes "vortex-dynamics physics". The R(T) τφ (2.06e-9 s) is above the range the paper says it constrained to, and ℓφ(68 K) = 277.8 nm cannot be obtained from D ≤ 1e-4 m²/s and τφ ≤ 4e-10 s (C-05; ℓφ would be at most 200 nm). Resolving it needs tabulated fit parameters and a joint SF+WL fit with a constant D.

#### I-4: BKT and quasi two-dimensional transport said to be demonstrated (F-04)

Beyond R(T) fits, the evidence is B18's I–V. [41] says the α = 3 crossing has "no particular significance" in disordered films, that nonlinear I–V alone is not evidence of BKT, and that the α = 1 temperature should be compared with the zero-resistance Tc (C-005); in Fig. 1f α falls to about 1.1 at 76 K and 1.02 at 80 K, 5–8 K above the temperature (about 70–72 K) at which R vanishes in Fig. 1d; that ratio, about 1.1, is the value [41] finds for its BKT-like NbN film (1.1 Tc) and not that of its inhomogeneous interface (1.8 Tc), so this one criterion does not count against BKT in B18, but it is one film with no uncertainty. [24] warns that high-power I–V is heating-dominated (C-016) and the paper reports no power, sweep speed or heating check. T_BKT of B18 is 66.85, 66.15 or 67 K in the paper, with the arrow in Fig. 1d at about 72 K; B08D's 39.9 K (33 K in Table S3) is extrapolated 15–25 K below its fit window. The films are polycrystalline (Fig. S1b). Resolving it needs uncertainties, the α = 1 test, a stiffness or sharp-jump test, and a second film.

#### I-5: The Hall sign change is read as a change of carrier type (E-03, E-04)

Only R_xy of one film (B08D) is shown; no carrier density is computed; the sign change at about 78 K occurs where R_xx (about 205 Ω) is falling towards the transition and |R_xy| ≤ about 0.17 Ω. [52], the paper's precedent, attributes the reversal in BSCCO flakes to fluctuation (Magnus force) and vortex-core charge effects, reports no change of carrier type, and warns that the Hall coefficient is not straightforwardly related to carrier density (C-009); a published Comment argues for a vortex many-body mechanism (C-017). The paper's other citation for fluctuation Hall effects, [53], treats longitudinal resistivity (C-012). The reversal itself is established; its interpretation is not. Resolving it needs a second film, current and field dependence, and the comparison with the known vortex and fluctuation Hall anomaly.

## 4. Minor and cosmetic points

- ℓφ, D and τφ are inconsistent with each other: at 68 K the printed ℓφ² (7.7e-14 m²) is 1.9 times the most that D ≤ 1e-4 m²/s and τφ ≤ 4e-10 s allow, and ℓφ² changes by about 98 between 68 and 78 K while τφ is said to span 10 (if D is refitted at each temperature only the 68 K point stays inconsistent) (C-05, C-06). The allowed D range (1e-6–1e-4 m²/s) is 30 times wider than Bc2(0) = 50–150 T implies (3.4e-5–1.0e-4 m²/s; C-03, C-014).
- τ and τφ are not separately determined by the R(T) fit (Eqs. 4–5; B-01); the amplitudes of the earlier-work comparison are not shown (B-04); the cited [34] reports τ and τφ outside the quoted ranges (B-03; C-015; values of the arXiv preprint, the published article was not opened).
- Eq. 9's sign convention (a positive α′ gives positive ΔG as printed) and the panel letter cited for the 82 and 90 K values (D-02).
- Four values of T_BKT for B18, two for B08D, two Tc definitions for B08D (66.5 K and 74 K), thickness 35, 40 or ≈ 30 nm, and deposition conditions that differ between the methods and Table S2 (A-03, B-05, B-11, C-02).
- Fig. S2f (105 K) has ΔG of about −50 mS between 100 K (−0.3 mS) and 110 K (−6 µS) with no fit (D-10); the residual in Fig. S6b is mirror-symmetric and structured (D-07).
- Citations: [6] and [7], and [8] and [43], are the same papers; [53] does not support the Hall statement (G-07); [24] is cited for a WAL-to-SF crossover that it does not report (G-02); the cited basis for the Joule-heating description of α ≈ 1 (the end of B-07) is contradicted by [24] itself; the novelty statement that SF in BSCCO were reported only by spectroscopy is contradicted by Table S1 and [34] (G-03).
- The abstract and the Conclusion word the theoretical recommendation differently (F-08); "SSuperconducting" (abstract); "(iv)" with no "(iii)" in Table S1; Table S2 headings duplicated.
- No data, fit tables or code are available (P-1, P-2).

## 5. Concerns raised at intake

Not applicable: a standard review.

## 6. References

Opened at full text (as arXiv preprints, not the journal versions): [41] (C-005), [52] (C-009) and its Comment (C-017) and Reply (C-019), [47] (C-010), [5] (C-011), [53] (C-012), [49] (C-014), [34] (C-015), [24] (C-016), and, for the Nernst and diamagnetism onsets and the Hc2 values, C-006, C-008 and C-018. Abstracts only: [9] (C-020), [33] (C-021), [6]/[7] (C-022), [25] (C-023), [51] (C-024), [48] (C-013), the HLN paper [8]/[43] (C-002), Lee and Ramakrishnan [4] (C-003), Varlamov et al. (C-001) and Hagen et al. (C-007). Findings: [47] and [5] support the AL and one-term MT forms, and the paper's Eqs. 10–16 reproduce [5]; both fit weak localization jointly, which the paper does not; [41] supports the ideal-BKT relation but not the use of the α = 3 crossing; [52] supports a Hall reversal in BSCCO, not a carrier-type change; [53] does not support the Hall statement; [49] gives about 60 T at 0.2 Tc0, still rising, and no Hc2(0), and [48] could be read as an abstract only, which gives no values (C-013); [34] (preprint values) does not give the quoted τ and τφ ranges; [24] supports a sharp BKT transition in NbN but not a WAL-to-SF crossover; [6]/[7] reports a WAL-to-localization crossover and fluctuations above Tc (abstract), not a crossover to growing fluctuations; [33] treats the c-axis resistance, not the Hall effect. Not read: the full texts of [8]/[43] (HLN), [39] (Halperin–Nelson, record only, C-004), C-001, C-003 and [48], whose host sites were refused; the review's findings on Eq. 9 come from arithmetic, not from the source. The records of all 49 references with an identifier match their entries (re-run in Phase 7; the first lookup for [19] had hit a later Viewpoint, and the correct record, doi:10.1093/nsr/nwad249, matches).

## 7. Methods

Sound: delta-mode four-probe measurement, antisymmetrized Hall data, AFM thickness, fits drawn over the data and a residual plot, and more samples in the SI than in the main text. Gaps: geometry and currents not given, so ΔG cannot be placed on a per-square scale; no parameter tables or uncertainties; Eq. 8 not fitted; one control at the wrong temperature; no stiffness, heating or inhomogeneity test for BKT; Hall data on one film; and sample values that vary between sections (see 05_methods.md, Topics 1–8).

## 8. What would settle the open questions

Smallest set for the Critical finding and the central Major findings, most decisive first:

1. A non-superconducting film (same recipe, same thickness) measured at 80–110 K, with a joint SF+WAL (Eq. 8) fit with a constant D at 78–110 K on two films, tabulated parameters with uncertainties (resolves I-1, I-2, I-3).
2. A field-orientation test (tilted or parallel field) in the 80–100 K window (I-2).
3. Low-current V(I) with heating and sweep checks, the α = 1 temperature against the zero-resistance Tc, and a second film (I-4).
4. R_xy on a second film at several currents and fields, with R_xx alongside (I-5).
5. A single table of all samples' recipe, thickness, Tc, T_BKT, Tc0 and fit parameters, the Hall-bar geometry, and the data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-12: signatures consistent with BKT correlations | established |
| D-08: control samples show no WAL-like features | established in part |
| D-09: WAL emerges only in conjunction with SF | not established |
| E-04: sign reversal of the dominant carrier response | established in part |
| F-04: quasi two-dimensional transport demonstrated via BKT | established in part |
| F-05: SF dominant across the transition regime | established in part |
| F-06: WAL-like cusp above Tc well described by HLN | established in part |
| F-07: magnetotransport primarily SF and vortex dynamics; interference subordinate | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Our samples exhibit 2212 phase of BSCCO, as seen… | 1 | Partially Supported | Minor | Medium |
| A-02 | Transmission electron microscopy (TEM) imaging reveals crystal lattices with… | 1 | Partially Supported | Minor | Medium |
| A-03 | Thin films of Bi2 Sr2 CaCu2 O8+𝛿 (BSCCO) with… | 1 | Partially Supported | Minor | High |
| A-04 | Hall resistance was measured in both +𝐵 and −𝐵,… | 1 | Supported | none | High |
| B-01 | The combined SF fit yields 𝑇𝑐 = 76.19 K,… | 2 | Partially Supported | Minor | Medium |
| B-02 | The good agreement between experiment and the SF fit… | 2 | Partially Supported | Minor | Medium |
| B-03 | The fitting parameters 𝜏 and 𝜏𝜙 were constrained to… | 1 | Partially Supported | Minor | Medium |
| B-04 | The extracted amplitudes 𝐴AL , 𝐴MT , and 𝐴DOS… | 1 | Unsupported | Minor | High |
| B-05 | Applying this model over ≈ 68–78 K yields… | 2 | Partially Supported | Minor | Medium |
| B-06 | An excellent fit to the model implies that the… | 2 | Unsupported | Minor | Medium |
| B-07 | The transport measurements performed on the BSCCO thin films… | 2 | Partially Supported | Minor | Medium |
| B-08 | The intersection of the experimentally determined 𝛼(𝑇) curve with… | 2 | Partially Supported | Minor | Medium |
| B-09 | This value is in close agreement with 𝑇BKT =… | 2 | Partially Supported | Minor | Medium |
| B-10 | This minor temperature discrepancy (≈ 0.8 K) between the… | 1 | Unsupported | Minor | Medium |
| B-11 | The BKT analysis of the 𝑅(𝑇) data yields a… | 2 | Partially Supported | Minor | Medium |
| B-12 | Closer to the transition (𝑇BKT ), we observe signatures… | 2 | Supported | none | Medium |
| C-01 | A pronounced low-field cusp in the magnetoconductance (MC) is… | 1 | Supported | none | High |
| C-02 | The superconducting transition temperature obtained from the 𝑅(𝑇) measurements… | 2 | Partially Supported | Minor | Medium |
| C-03 | the corresponding 𝐷 was constrained to the range of… | 1 | Partially Supported | Minor | Medium |
| C-04 | Overall, the experimental MC in the temperature range of… | 2 | Partially Supported | Minor | Medium |
| C-05 | The extracted dephasing time, 𝜏𝜙 , increases from approximately… | 2 | Contradicted | Minor | Medium |
| C-06 | 𝓁𝜙 increases with decreasing temperature, reaching approximately 278 nm… | 2 | Partially Supported | Minor | Medium |
| C-07 | the MC is well described by the SF model,… | 2 | Partially Supported | Major | Medium |
| D-01 | The ∆𝐺(𝐵) curves in the temperature range of 90–82… | 2 | Supported | none | Medium |
| D-02 | The extracted prefactor 𝛼 ′ remains below unity (0.85… | 2 | Supported | none | High |
| D-03 | consistent with transport dominated by weak antilocalization (WAL).… | 2 | Unsupported | Major | Medium |
| D-04 | The genesis of WAL may be attributed to spin… | 2 | Unsupported | Minor | Medium |
| D-05 | The quadratic model fails to reproduce the measured field… | 2 | Supported | none | Medium |
| D-06 | These observations suggest a narrow crossover region around 80… | 2 | Partially Supported | Minor | Medium |
| D-07 | The residual is randomly distributed about zero and does… | 1 | Partially Supported | Minor | Medium |
| D-08 | Measurements on non-superconducting control samples show no WAL-like features… | 2 | Partially Supported | Major | Medium |
| D-09 | indicating that the WAL over narrow temperature window, emerges… | 3 | Unsupported | Critical | Medium |
| D-10 | Above 100 K, superconducting fluctuations are absent; however, a… | 2 | Partially Supported | Minor | Medium |
| E-01 | In marked contrast, the superconducting BSCCO films exhibit a… | 1 | Supported | none | High |
| E-02 | This behavior is most clearly evidenced by the temperature… | 1 | Supported | none | High |
| E-03 | Notably, in the vicinity of the superconducting transition temperature,… | 2 | Unsupported | Major | Medium |
| E-04 | Hall measurements further reveal a concomitant sign reversal of… | 2 | Partially Supported | Major | Medium |
| E-05 | Such a Hall sign reversal near the superconducting transition… | 2 | Supported | none | Medium |
| E-06 | pointing to a substantial reorganization of transverse transport coincident… | 2 | Partially Supported | Minor | Medium |
| E-07 | Together, the correlated appearance of WAL-like MC and Hall… | 2 | Partially Supported | Minor | Medium |
| F-01 | Upon cooling below ∼ 90 K, the transport enters… | 2 | Partially Supported | Minor | Medium |
| F-02 | The temperature range between 𝑇BKT and 𝑇𝑐 corresponds to… | 2 | Partially Supported | Minor | Medium |
| F-03 | the BSCCO thin film can be treated as a… | 2 | Partially Supported | Minor | Medium |
| F-04 | Furthermore, the results demonstrate a quasi two-dimensional transport as… | 2 | Partially Supported | Major | Medium |
| F-05 | establish SF as the dominant mechanism governing MC across… | 2 | Partially Supported | Major | Medium |
| F-06 | In the narrow temperature window well above 𝑇𝑐 where… | 2 | Partially Supported | Major | Medium |
| F-07 | Together, these observations establish that magnetotransport in BSCCO thin… | 3 | Partially Supported | Major | Medium |
| F-08 | Our results motivate theoretical treatments that prioritize the interplay… | 2 | Partially Supported | Minor | Medium |
| G-01 | In superconductors, the persistence of a cusp in MC… | 2 | Partially Supported | Minor | Low |
| G-02 | A crossover from WAL/WL-like feature to a rapidly growing… | 1 | Partially Supported | Minor | Medium |
| G-03 | SFs are indeed reported in BSCCO, however, the measurement… | 1 | Contradicted | Minor | Medium |
| G-04 | The results for sample B08D are in excellent agreement… | 2 | Partially Supported | Major | Medium |
| G-05 | The observation of the same evolution of the MC… | 2 | Unsupported | Minor | Medium |
| G-06 | Hall sign reversal has previously been reported in cuprate… | 1 | Partially Supported | Minor | Medium |
| G-07 | Moreover, superconducting fluctuations and vortex-like excitations are known to… | 1 | Unsupported | Minor | High |
| G-08 | the large-area films synthesized and used in the experiments… | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Varlamov, A. Galda, A. Glatz, Fluctuation spectroscopy: From Rayleigh-Jeans waves to Abrikosov vortex clust | abstract | unverified |
| C-002 | S. Hikami, A. I. Larkin, Y. Nagaoka, Spin-orbit interaction and magnetoresistance in the two dimensional rando | abstract | unverified |
| C-003 | P. A. Lee, T. V. Ramakrishnan, Disordered electronic systems, Rev. Mod. Phys. 57, 287 (1985) | abstract | unverified |
| C-004 | B. I. Halperin, D. R. Nelson, Resistive transition in superconducting films, J. Low Temp. Phys. 36, 599 (1979) | metadata | unverified |
| C-005 | G. Venditti, J. Biscaras, S. Hurand, N. Bergeal, J. Lesueur, A. Dogra, R. C. Budhani, M. Mondal, J. Jesudasan, | full_text | confirmed |
| C-006 | Y. Wang, L. Li, N. P. Ong, Nernst effect in high-Tc superconductors, Phys. Rev. B 73, 024510 (2006) | full_text | confirmed |
| C-007 | S. J. Hagen, C. J. Lobb, R. L. Greene, M. G. Forrester, J. H. Kang, Anomalous Hall effect in superconductors n | abstract | confirmed |
| C-008 | L. Li, Y. Wang, S. Komiya, S. Ono, Y. Ando, G. D. Gu, N. P. Ong, Diamagnetism and Cooper pairing above Tc in c | full_text | confirmed |
| C-009 | S. Y. F. Zhao, N. Poccia, M. G. Panetta, C. Yu, J. W. Johnson, H. Yoo, R. Zhong, G. D. Gu, K. Watanabe, T. Tan | full_text | corrected |
| C-010 | D. T. Harris, N. Campbell, R. Uecker, M. Brützam, D. G. Schlom, A. Levchenko, M. S. Rzchowski, C.-B. Eom, Supe | full_text | confirmed |
| C-011 | S. Yadav, B. Gajar, R. P. Aloysius, S. Sahoo, Interplay between superconducting fluctuations and weak localiza | full_text | confirmed |
| C-012 | D. Pelc, M. J. Veit, C. J. Dorow, Y. Ge, N. Barisic, M. Greven, Resistivity phase diagram of cuprates revisite | full_text | confirmed |
| C-013 | Y. Wang, S. Ono, Y. Onose, G. Gu, Y. Ando, Y. Tokura, S. Uchida, N. P. Ong, Dependence of upper critical field | abstract | unverified |
| C-014 | V. N. Zavaritsky, M. Springford, A. S. Alexandrov, Negative magnetoresistance and upper critical field of Bi2S | full_text | confirmed |
| C-015 | M. Truccato, A. Agostino, G. Rinaudo, S. Cagliero, M. Panetta, Possible dominance of the Maki-Thompson process | full_text | corrected |
| C-016 | A. Weitzel, L. Pfaffinger, I. Maccari, K. Kronfeldner, T. Huber, L. Fuchs, J. Mallord, S. Linzen, E. Il'ichev, | full_text | confirmed |
| C-017 | P. Ao, Comment on 'Sign-Reversing Hall Effect in Atomically Thin High-Temperature Bi2.1Sr1.9CaCu2.0O8+delta Su | full_text | confirmed |
| C-018 | R. Li, Z.-S. She, A quantitative description of Nernst effect in high-temperature superconductors (arXiv versi | full_text | confirmed |
| C-019 | S. Y. F. Zhao et al., Reply to P. Ao's Comment on 'Sign reversing Hall effect in atomically thin high temperat | full_text | confirmed |
| C-020 | Z. Li, D. Guo, K. Huang, G. Ma, X. Liu, Y. Wu, J. Yuan, Z. Tao, B. Wang, X. Wang, Z. Zou, N. Yu, G. Yu, J. Xue | abstract | confirmed |
| C-021 | L. B. Ioffe, A. I. Larkin, A. A. Varlamov, L. Yu, Effect of superconducting fluctuations on the transverse res | abstract | corrected |
| C-022 | J. Wang, W. Powers, Z. Zhang, M. Smith, B. J. McIntosh, S. K. Bac, L. Riney, M. Zhukovskyi, T. Orlova, L. P. R | abstract | corrected |
| C-023 | Y. He, S.-D. Chen, Z.-X. Li, D. Zhao, D. Song, Y. Yoshida, H. Eisaki, T. Wu, X.-H. Chen, D.-H. Lu, C. Meingast | abstract | confirmed |
| C-024 | E. Sterpetti, J. Biscaras, A. Erb, A. Shukla, Comprehensive phase diagram of two-dimensional space charge dope | abstract | unverified |

## Appendix C: Limits of this review

- The full text of the original HLN paper (C-002), the Halperin–Nelson paper (C-004), Varlamov et al. (C-001), Lee and Ramakrishnan (C-003) and [48] (C-013) could not be opened (publisher hosts refused by the session's network policy); C-004 was confirmed as a record only and the others through their abstracts. Statements about Eq. 9 come from arithmetic on the paper's printed equation; statements on the AL, MT and 2D conditions come from the sources that were opened ([47], [5]).
- Sources read as arXiv preprints, not journal versions: C-005, C-006, C-008, C-009, C-010, C-011, C-012, C-014, C-015 (a preprint whose title and authors differ from the published article), C-016, C-017, C-018, C-019. The supplement of [52] was not read. [48] was read as an abstract only.
- [32], [38], [42] and the other references listed as medium or low priority were not opened; [14], [15], [18] and [45] were judged from their titles.
- No data, code or fit tables are available; every number read from a figure carries the reading uncertainty given in `00_extraction.md`.
- Hall-bar geometry is not given, so the magnitude comparisons between ΔG and the sheet-conductance theory assume ΔG is a sheet conductance; the AL term accounts for under 1 % of the 68 K signal for length-to-width ratios above about 0.6, and under about 2 % above 0.3.
- The paper's SI was supplied inside the PDF; no ancillary files exist.
- Phase 7 was done in a fresh context and corrected the Fig. 3b sign-change temperature (about 78 K, not 75 K), the top-curve temperature of Fig. 2a (about 76 K, not 78 K; the cross-figure check then agrees), and several source statements; see `07_verification.md`.
