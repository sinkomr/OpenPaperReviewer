# Review of "Superconducting Fluctuation Driven Quantum Transport in Bi2Sr2CaCu2O8+δ Thin Films"

| | |
|---|---|
| Paper | arXiv:2611.09510, v1 (6 Nov 2026) |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-18); its Comments field says the central inferences and figures changed significantly from an earlier arXiv entry, which was not opened |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.2 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0–6); Phase 7 sub-agent: Claude Sonnet 5.5 (claude-sonnet-5-5); effort: none exposed |
| Tool | Claude Code 2.1.352 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports R(T), I–V, magnetoconductance (MC) and Hall data on sputtered BSCCO films and concludes that magnetotransport near the transition is governed by superconducting fluctuations (SF) and vortex dynamics, with weak antilocalization (WAL) confined to a narrow window some tens of kelvin above Tc, and that a Hall sign reversal and a BKT transition accompany it. What holds: the MC close to Tc (68–78 K in B08D) is millisiemens-scale, far above any interference correction, and is fitted by an AL plus Maki–Thompson (MT) expression; R(T) and I–V are consistent with a BKT-type transition; Rxy changes sign at 77.6 K. What does not hold as written: the assignment of the 80–110 K cusp to WAL where "SF does not exist", because in this regime the paper's own MT term has the same functional form as the HLN expression and SF absence is assumed from a fit window; the single control is an insulating film measured at 2 K; the BKT transition is "confirmed" and the Hall reversal read as a change of carrier type, though neither is shown beyond what the data allow. The single most important reason is the first: the central distinction between "WAL-like" and "SF" MC is not made by the data analysed.

**In plain language.** Near the superconducting transition the electrical resistance of these thin films changes with magnetic field in a way that looks the same whether it comes from superconducting fluctuations or from an electron-interference effect called weak antilocalization. The authors say the interference effect shows up only in a narrow temperature band, but the mathematics they use for the fluctuations gives the same curve in that band, so their measurements cannot tell the two apart. Near the transition itself, the magnetic-field effects are too large to be interference, which supports the fluctuation picture there. Other claims (a "confirmed" BKT transition, a changed carrier type) are stated more strongly than the data allow.

## 2. What the paper establishes

- Near and just above Tc (68–78 K, sample B08D) the field-induced change of conductance is of order mS to tens of μS (C-04), far above the interference scale e²/(πh) = 12.3 μS, so an SF-type origin is the plausible one there; AL plus MT expressions with free parameters fit three curves closely (C-01, narrower form).
- R(T) of B18 lies below a linear normal-state extrapolation near the transition and is described by an SF-type form over 78–88 K (B-02, narrower form); R(T) and I–V show signatures consistent with a BKT-type transition (B-10) and Rxy changes sign at 77.6 ± 1 K in B08D (F-01); the statement that Hall sign reversal in cuprates has been attributed to vortex dynamics is supported by [52] (F-05).
- The HLN form fits the 82 and 90 K curves closely (D-01) and is visibly better than a −B² law (D-04); the HLN fit is a good description of the shape, with origin undetermined.
- Methods done well: delta-mode excitation and antisymmetrised Hall data; an HN fit and an I–V analysis on the same sample; a residual plot for one HLN fit; the paper says openly that a cusp is not by itself proof of WAL (G-05, p. 1).
- The XRD peaks are consistent with a mainly 2212 film with mixed orientation (A-01, in part) and the B08D thickness agrees with its AFM profile (A-02).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form the evidence supports.

### 3.2 Major

#### I-1: The HLN-shaped cusp is not shown to be WAL, nor SF shown to be absent (D-05, D-06, G-01)

*What is wrong.* In the 80–110 K "WAL window" the paper's own Maki–Thompson expression (Eq. 14) reduces, for BSF ≫ B, to the HLN expression (Eq. 9) with α′ ≡ G1 = Cβ (calculation from the paper's equations). With D in the paper's own range (10⁻⁶–10⁻⁴ m²/s, Eq. 13), BSF is 8–44 T at 80–90 K against a fit field of ≤ 0.8 T; the two brackets differ by less than 0.05 % for BSF ≥ 14 T and less than 0.4 % at 5 T. The cited Harris et al. (C-002) state the same equivalence. A good HLN fit therefore cannot separate WAL from MT-type SF. The statement that SF "does not exist" above 80 K (B08D) rests on the choice of fit window; R(T) of B08D lies 10–12 % (80 K), 5.6 % (85 K) and 2.8–3.2 % (90 K) below the paper's own normal-state line (R0 + AT from Fig. S3a; readings from Fig. 2h ±3 Ω; the kink of R(T) at 80 K does not make the excess zero above it). Fitted parameters do not behave as WAL: ℓφ rises from 27.5 to 34.8 nm between 82 and 90 K while the introduction says phase coherence lengths shrink with temperature, ℓφ equals the film thickness (35 nm) so the 2D form is marginal, and α′ falls from 3.76 to 0.85 to 0.15 (80, 82, 90 K). In B18 the SF/WAL boundary lies 20 K higher than in B08D. The SF fit fails at 80 K (Fig. 2e) although the HLN curve fits, and this failure is what defines the 80 K boundary. The paper itself says on p. 5 that SF and WAL give "qualitatively similar low-field MC signatures" and that MC curves alone cannot separate them, yet its abstract and p. 6 assign the cusp to WAL and say interference "dominate[s]" (D-06) and that its role is "subordinate ... confined to a narrow precursor regime" (G-01); the limitation is stated and then not carried into the conclusions. These conclusions therefore do not follow.
*Evidence.* Eqs. 9, 11–14; Fig. 2e–h; Fig. S2; Fig. S3a; C-002. The narrower form that stands: an HLN-shaped cusp exists at 82–90 K (B08D) and 100–110 K (B18), origin undetermined; the total MC bounds any interference term in size (≤ 7 μS at 80–90 K, ≲ 50 μS against 12 mS at 68 K), which supports "subordinate" in size only.
*What would resolve it.* Amplitude against T at fixed C against the theoretical 1/(ε − δ) scaling; excess conductivity above 80 K against a fixed baseline; a metallic non-superconducting control over 80–110 K.

#### I-2: SF as the dominant mechanism "across the transition regime" goes beyond the analysed range and rests on unreported fits (C-04)

*What is wrong.* The SF fits cover three temperatures in B08D (68, 72, 78 K) and four in B18 (80–100 K; SI), all above Tc. No MC analysis is shown below Tc (the BKT and SC regimes of Fig. 2h); the SI offers only the statement that the cusp there "can be attributed to vortex-driven transport". C, D, τφ and Tc of the fits are not reported; the AL part contributes under 1 % (at 0.8 T it is at most 58 μS at 68 K against about 12 mS measured; 1.5 μS at 72 K against 3.2 mS), so the fits are carried by the MT term with a free coefficient C; the model is applied to ε up to 0.27 in B18 although the formula is valid for ε ≪ 1, and |ΔG| at 1 T in Fig. S2 rises with temperature between 90 and 100 K. Inhomogeneity and Tc distributions are not tested. If "the transition regime" means only the SF regime above Tc of Fig. 2h, the point about analysis below Tc falls away and the other limits remain.
*Evidence.* Figs. 2b–d, S2b–f; Eqs. 10, 14–16; C-001, C-002. The narrower form that stands: SF-type MC dominates in size at 68–78 K in B08D and plausibly at 80–100 K in B18.
*What would resolve it.* The fitted parameters with uncertainties and their temperature dependence; a below-Tc analysis.

#### I-3: The control sample does not test the claim (E-01)

*What is wrong.* One control, B59g (120 nm, a different anneal), is an insulating-type film (R rising to 11 kΩ at 2 K) measured at 2 K only (Fig. S5), not over 80–110 K. It shows a cusp of weak-localisation sign. The main text says control films "show no such cusp", the SI says "A pronounced low-field cusp" is observed. No metallic non-superconducting film and no high-temperature data from the superconducting films (e.g. B18 above 110 K) are shown. The abstract's "control samples" is one film.
*Evidence.* Fig. S5; Tables S2, S3; p. 5. The narrower form that stands: an insulating BSCCO film shows only a WL-sign cusp at 2 K.
*What would resolve it.* MC of a metallic non-superconducting film or of a superconducting film well above Tc over 80–110 K.

#### I-4: BKT is consistent with the data, not confirmed, and quasi-2D is not demonstrated (B-08, B-11)

*What is wrong.* The α = 3 crossing (66.06 K) and the HN value (66.85 K) agree, but α(T) rises smoothly from 1 to 3.3 over ≈ 14 K with no jump; Venditti et al. (C-003) say the intersection then "has no particular meaning". I–V fits use currents of 1–2.3 mA where V/I ≈ 43 Ω (≈ 0.2 mW), heating is not excluded (C-004), and inhomogeneity is not tested although it is the subject of the cited [41]. The value of TBKT of B18 is 66.85 K (text), 66.15 K (SI), 67 K (Table S3) and ≈ 71.7 K (Fig. 1d arrow); TBKT/Tc is 0.88, 0.60 and 0.95 for B18, B08D and B06C. The jump criterion corresponds to a Pearl length of ≈ 0.29 mm at 66.85 K (calculated, thickness-independent) which should be compared with the mm-scale bar (dimensions not given). For dimensionality, ℓφ ≈ 277 nm (and even the 200 nm that the stated bounds allow) is ≫ 35 nm near Tc, but that applies near Tc only; in the WAL window ℓφ ≈ thickness; the films have non-c-axis grains.
*Evidence.* Fig. 1d–f; Table S3; SI Sec. 2; C-003, C-004. The narrower form that stands: R(T) and I–V are consistent with BKT.
*What would resolve it.* Superfluid stiffness (penetration depth) or a finite-size scaling of α(T); a thickness series.

#### I-5: The Hall sign reversal is read as a change of carrier type (F-02, F-03)

*What is wrong.* No carrier density is extracted. The paper's own reference [52] (C-005) attributes the sign reversal to SF above Tc and vortices below Tc, and the paper says so (p. 6); a published comment (C-011) disputes even the vortex model. The reversal is at 77.6 ± 1 K (Fig. 3b), inside the region labelled SF in Fig. 2h and 2–12 K below the claimed WAL window; it is not at the onset of superconductivity, where R(T) falls from 266 Ω to 35 Ω between 100 and 66.5 K. The paper's own reading on p. 6 (a "breakdown of simple single-band transport", "collective excitations") hedges but does not retract the hole-like to electron-like sentence, and the abstract carries "the dominant carrier response" into a headline claim. Hall data exist for one film (B08D). "Concomitant" with WAL (F-04) is unsupported because the temperatures do not coincide.
*Evidence.* Fig. 3b; Fig. 2h; C-005; C-011. The narrower form that stands: Rxy changes sign at 77.6 K in the fluctuation region of B08D.
*What would resolve it.* Normal-state Hall number above the SF region; a vortex or SF model fit of Rxy(T, B); a second film.

## 4. Minor and cosmetic points

- Eq. 9 as printed gives ΔG > 0 for α′ > 0 (bracket ln x − Ψ(1/2 + x) is negative); the plotted ΔG is negative (sign typo).
- TBKT and Tc values differ between text, SI and Table S3 (B-04; Q-2); B18 thickness 35 vs 40 nm; Table S1 says ≈ 30 nm; growth parameters in Methods differ from Table S2 (Q-4); normal-state line fitted over "110–300 K" (Fig. S3 caption) or "110–130 K" (text).
- Fit parameters AAL, AMT, ADOS, A, b, C, D and all uncertainties are missing (B-01, B-03, C-01); τφ = 2.06 × 10⁻⁹ s exceeds its stated 10⁻⁹ s bound and is 690–1900 times the τφ of 1–3 × 10⁻¹² s reported by [34], one of the sources it cites for the range (B-01); ℓφ = 277.81 nm is above the maximum √(10⁻⁴ × 4 × 10⁻¹⁰) = 200 nm allowed by the stated D and τφ (C-02).
- The text says that below 80 K the HLN model fails; Fig. 2e (80 K) shows the SF curve failing and the HLN curve following the data, with α′ = 3.76 > 1 as the stated reason (D-07; no HLN fit is shown below 80 K).
- Fig. S2f (B18, "105 K") shows ΔG ≈ −48 mS with no fit, 150 times the 100 K value and about 8000 times the 110 K value (D-08); the caption says fit parameters are in the legend, they are not.
- Hc1 is said to set the onset of resistance without measurement (B-13); the cause of the 0.8 K difference in TBKT is asserted (B-09); the SOC origin of WAL is asserted (D-03); the amplitudes are said to agree with earlier work without values (B-03).
- Novelty statement contradicted by the paper's own Table S1 and ref. [34] (G-03); device and "large-area" claims untested (G-04).
- References: [6] and [7], [8] and [43] are duplicates; [53] (C-010) does not carry the statement it is cited for (F-06); [14], [15], [18] are not about BSCCO; the abstract on the arXiv listing is truncated before its last two sentences.
- TEM d = 0.264 nm for (119) differs by about 3.5 % from the XRD value (≈ 0.255 nm); TEM from "multiple regions" is one image (A-01).
- Reproducibility across samples is asserted; B06C has no MC analysis (E-03).

## 5. Concerns raised at intake

Not applicable: standard review; no concerns were given.

## 6. References

Record checks: 49 DOIs matched their records (Crossref); the record of [25] lists a publisher correction (2021-10-26, content not read), and no other notice was found; [3], [17], [50] (books) and [29] (no DOI) were not checked, and [37] (book) has a Crossref record only. Opened in full text: [5] (supports in part: same coefficient C, but SF and WL separated there by opposite sign), [47] (supports; states that MT, DOS and WL share one form), [41] (supports in part: the α = 3 crossing is meaningless for a smeared jump), [24] (supports in part: BKT method as cited; no WAL-to-SF MC crossover found), [52] (supports for the statement it is cited for; a Comment exists), [6] (supports in part), [53] (does not support the statement it is cited for), [34] (read through its arXiv version in Phase 7; supports in part: a transport study of SF in Bi-2212, with τφ of 1–3 × 10⁻¹² s, below the range it is cited for), [20] and [25] (read through their arXiv versions in Phase 7; [20] supports in part, [25] supports for the statement it is cited for), and [49] (corrected: the full text read in the first pass was a different paper by the same authors, C-009; the cited paper was not opened, C-018). Not reachable beyond the record or abstract: [8]/[43], [39], [48], [4], [37], [46], [51]. [26] was checked at abstract level only.

## 7. Methods

Sound: delta-mode excitation, antisymmetrised Hall signal, HN and I–V on one sample, a −B² comparison, one residual plot. Gaps: no device dimensions or excitation currents, I–V fit windows in the dissipative regime, fits without reported parameters or uncertainties, HN windows above Tc, a control that does not share the measurement window, replicates without parallel analysis, and no data statement (Topics 1–8 of `05_methods.md`).

## 8. What would settle the open questions

1. MC amplitude α′ (= G1 for MT) against T at fixed C, compared with C β(T); with excess conductivity above 80 K against a fixed baseline. Smallest set that decides I-1.
2. A metallic non-superconducting film (or the superconducting films far above Tc) measured over 80–110 K. Decides I-3 and part of I-1.
3. Fit parameters with uncertainties for every fit; MC analysis below Tc (I-2).
4. Superfluid stiffness or a current-window and heating test of α(T); a second device (I-4).
5. Normal-state Hall number and a vortex/SF model of Rxy; a second film (I-5).

No Critical finding is open; the smallest set to turn the Major findings into settled ones is items 1, 2 and 4.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-10: signatures consistent with BKT correlations | established |
| B-11: quasi-2D transport demonstrated via the BKT transition | established in part |
| C-04: SF the dominant mechanism of MC across the transition regime | established in part |
| D-05: WAL-like cusp where SF does not exist, described by HLN | established in part |
| E-01: controls show no WAL-like features; WAL only with SF | established in part |
| F-03: Hall sign reversal, reorganization of transverse transport at onset of superconductivity | established in part |
| G-01: transport governed by SF and vortex dynamics, QI subordinate | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase identification | 1 | Partially Supported | Minor | Medium |
| A-02 | Thickness by AFM | 1 | Supported | none | Medium |
| B-01 | SF fit of R(T), sample B18 | 1 | Partially Supported | Minor | Medium |
| B-02 | SF governs 78–100 K in B18 | 2 | Partially Supported | Minor | Medium |
| B-03 | Amplitudes consistent with earlier work | 1 | Unsupported | Minor | High |
| B-04 | HN fit value TBKT = 66.85 K, sample B18 | 1 | Partially Supported | Minor | Medium |
| B-05 | "An excellent fit to the model implies" a vortex-antivortex origin | 2 | Unsupported | Minor | Medium |
| B-06 | I–V power laws "consistent with" BKT | 2 | Partially Supported | Minor | Medium |
| B-07 | Intersection with α = 3 | 2 | Supported | none | Medium |
| B-08 | "further confirming" a BKT transition | 2 | Partially Supported | Major | Medium |
| B-09 | Origin of the 0.8 K discrepancy | 1 | Unsupported | Minor | High |
| B-10 | Signatures consistent with BKT | 2 | Supported | none | Medium |
| B-11 | Quasi-2D transport "as observed via the BKT transition" | 2 | Partially Supported | Major | Medium |
| B-12 | 2D theories appropriate for MC | 2 | Partially Supported | Minor | Medium |
| B-13 | Zero resistance up to Hc1 | 1 | Unsupported | Minor | Medium |
| C-01 | SF model describes 68–78 K | 2 | Partially Supported | Minor | Medium |
| C-02 | ℓφ ≈ 278 nm at 68 K | 2 | Partially Supported | Minor | Medium |
| C-03 | Bc2(0) of 50–150 T | 1 | Cannot Evaluate | Minor | Low |
| C-04 | SF dominant "across the transition regime" | 2 | Partially Supported | Major | Medium |
| C-05 | SF model for B18, 80–100 K | 2 | Partially Supported | Minor | Medium |
| D-01 | HLN describes 82–90 K | 1 | Supported | none | Medium |
| D-02 | α′ below unity, "consistent with transport dominated by weak antilocalization (WAL)" | 2 | Partially Supported | Minor | Medium |
| D-03 | Spin-orbit coupling from heavy Bi | 1 | Unsupported | Minor | High |
| D-04 | Quadratic model fails, HLN better | 1 | Supported | none | Medium |
| D-05 | WAL-like cusp where "SF does not exist" | 2 | Partially Supported | Major | High |
| D-06 | "quantum interference effects dominate the low-field transport" | 2 | Unsupported | Major | High |
| D-07 | HLN "fails" below 80 K | 1 | Partially Supported | Minor | Medium |
| D-08 | B18, 100–110 K WAL | 2 | Unsupported | Minor | Medium |
| E-01 | Non-superconducting controls show no WAL-like features | 2 | Partially Supported | Major | High |
| E-02 | Control's cusp is weak localisation | 1 | Partially Supported | Minor | Medium |
| E-03 | "highly reproducible across different samples" | 2 | Partially Supported | Minor | High |
| F-01 | Rxy sign reversal | 1 | Supported | none | Medium |
| F-02 | "Hall carrier concentration changes sign" | 2 | Unsupported | Major | High |
| F-03 | Concomitant Hall sign reversal and "reorganization" | 2 | Partially Supported | Major | High |
| F-04 | Correlated appearance of WAL-like MC and Hall sign reversal | 2 | Unsupported | Minor | High |
| F-05 | Hall reversal in cuprates attributed to vortices [52] | 1 | Supported | none | High |
| F-06 | SF modify transverse transport [53] | 1 | Supported | none | Medium |
| G-01 | SF and vortex dynamics govern; QI subordinate | 2 | Partially Supported | Major | Medium |
| G-02 | Results motivate a different theory focus | 1 | Partially Supported | Minor | Medium |
| G-03 | SF in BSCCO known only by spectroscopy | 1 | Contradicted | Minor | High |
| G-04 | Large-area films and devices | 1 | Unsupported | Minor | High |
| G-05 | A persistent cusp more naturally SF than WAL | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Yadav, B. Gajar, R. P. Aloysius, S. Sahoo, Interplay between superconducting fluctuations and weak localization in disordered TiN thin films, Nanoscale 16, 20319 (2024) | full_text | confirmed |
| C-002 | D. T. Harris et al., Superconductivity-localization interplay and fluctuation magnetoresistance in epitaxial BaPb1-xBixO3 thin films, Phys. Rev. Mater. 2, 041801 (2018) | full_text | confirmed |
| C-003 | G. Venditti et al., Nonlinear I-V characteristics of two-dimensional superconductors: Berezinskii-Kosterlitz-Thouless physics versus inhomogeneity, Phys. Rev. B 100, 064506 (2019) | full_text | confirmed |
| C-004 | A. Weitzel et al., Sharpness of the Berezinskii-Kosterlitz-Thouless transition in disordered NbN films, Phys. Rev. Lett. 131, 186002 (2023) | full_text | confirmed |
| C-005 | S. Y. F. Zhao et al., Sign-reversing Hall effect in atomically thin high-temperature Bi2.1Sr1.9CaCu2O8+δ superconductors, Phys. Rev. Lett. 122, 247001 (2019) | full_text | confirmed |
| C-006 | M. Truccato, A. Agostino, G. Rinaudo, S. Cagliero, M. Panetta, Possible dominance of the Maki-Thompson process in the fluctuation conductivity of Bi-2212 superconducting whiskers, J. Phys.: Condens. Matter 18, 8295 (2006) (read through its arXiv version, cond-mat/0409717) | full_text | confirmed |
| C-007 | M. Truccato et al., arXiv:cond-mat/0409717 (2004): the arXiv version of C-006, first recorded as a separate related preprint | full_text | removed (duplicate of C-006) |
| C-008 | J. Wang et al., Observation of coexisting weak localization and superconducting fluctuations in strained Sn1-xInxTe thin films, Nano Lett. 22, 792 (2022) | full_text | confirmed |
| C-009 | V. N. Zavaritsky, M. Springford, A. S. Alexandrov, c-axis negative magnetoresistance and upper critical field of Bi2Sr2CaCu2O8, Europhys. Lett. 51, 334 (2000) (a related paper by the same authors; first recorded in error as the cited Physica B paper) | full_text | corrected (misattributed) |
| C-010 | D. Pelc et al., Resistivity phase diagram of cuprates revisited, Phys. Rev. B 102, 075114 (2020) | full_text | confirmed |
| C-011 | P. Ao, Comment on 'Sign-Reversing Hall Effect in Atomically Thin High-Temperature Bi2.1Sr1.9CaCu2.0O8+δ Superconductors', Phys. Rev. Lett. 124, 249701 (2020) | full_text | confirmed |
| C-012 | S. Hikami, A. I. Larkin, Y. Nagaoka, Spin-orbit interaction and magnetoresistance in the two dimensional random system, Prog. Theor. Phys. 63, 707 (1980) | metadata | unverified |
| C-013 | Y. Wang et al., Dependence of upper critical field and pairing strength on doping in cuprates, Science 299, 86 (2003) | abstract | confirmed |
| C-014 | B. I. Halperin, D. R. Nelson, Resistive transition in superconducting films, J. Low Temp. Phys. 36, 599 (1979) | metadata | unverified |
| C-015 | S.-D. Chen et al., Incoherent strange metal sharply bounded by a critical doping in Bi2212, Science 366, 1099 (2019) | abstract | confirmed |
| C-016 | S. Y. Wang et al., Oscillating paramagnetic Meissner effect and Berezinskii-Kosterlitz-Thouless transition in underdoped Bi2Sr2CaCu2O8+δ, Natl. Sci. Rev. 11, nwad249 (2023) | abstract | confirmed |
| C-017 | Y. He et al., Superconducting fluctuations in overdoped Bi2Sr2CaCu2O8+δ, Phys. Rev. X 11, 031068 (2021) (read through its arXiv version; the Crossref record lists a publisher correction) | full_text | confirmed |
| C-018 | V. N. Zavaritsky, M. Springford, A. S. Alexandrov, Negative magnetoresistance and Hc2 of Bi2Sr2CaCu2O8, Physica B 294-295, 363 (2001) | metadata | unverified |
| C-019 | J. Kötzler, M. Kaufmann, Two-dimensional fluctuations close to the zero-field transition of Bi2Sr2CaCu2O8, Phys. Rev. B 56, 13734 (1997) (arXiv version) | full_text | confirmed |
| C-020 | N. Shyaga et al., Multi-channel conduction in electron transport dynamics of three dimensional topological insulators, J. Phys.: Condens. Matter 37, 275701 (2025) | metadata | unverified |
| C-021 | P. A. Lee, T. V. Ramakrishnan, Disordered electronic systems, Rev. Mod. Phys. 57, 287 (1985) | metadata | unverified |
| C-022 | A. Larkin, A. Varlamov, Theory of Fluctuations in Superconductors, Oxford University Press (2005) | metadata | unverified |
| C-023 | E. Sterpetti et al., Comprehensive phase diagram of two-dimensional space charge doped Bi2Sr2CaCu2O8+x, Nat. Commun. 8 (2017) | metadata | unverified |
| C-024 | S. Y. F. Zhao et al., Reply to the Comment on the sign-reversing Hall effect, Phys. Rev. Lett. 124, 249702 (2020) | metadata | unverified |
| C-025 | Z.-A. Ren et al., Superconductivity at 52 K in iron-based F-doped layered quaternary compound Pr[O1-xFx]FeAs, Mater. Res. Innov. 12, 105 (2008) | metadata | unverified |
| C-026 | Y. A. Izyumov, E. Z. Kurmaev, FeAs systems: a new class of high-temperature superconductors, Phys.-Usp. 51, 1261 (2008) | metadata | unverified |
| C-027 | P. Zareapour et al., Proximity-induced high-temperature superconductivity in the topological insulators Bi2Se3 and Bi2Te3, Nat. Commun. 3, 1056 (2012) | metadata | unverified |

## Appendix C: Limits of this review

- Web access was available, but publisher sites (APS, IOP, Springer, OUP, Science) were refused by the network policy, so [8]/[43], [39], [48], [26], [49] and the other sources marked unverified in Appendix B were reached at record or abstract level only; the sources opened in full text are arXiv versions (C-001 to C-006, C-008 to C-011, C-017, C-019; C-009 is a related paper, not the cited one), which may differ from the published versions. Citation verification is therefore partial.
- The theoretical forms of the AL, MT and DOS terms were not checked against [37], [27]–[33], [38]; only the zero-field limit of Eq. 10 and its prefactor G00π²/(8ε) = e²/(16ħε) were checked, and the equivalence of Eqs. 9 and 14 was checked numerically with the paper's own parameter ranges.
- The HLN formula was not compared with the original paper (C-012). The statement that the MT and HLN forms are the same rests on C-002 and on the paper's own Eqs. 9 and 14.
- Values read off plots (Figs. 1d, 1f, 2, 3b, S2) carry reading uncertainties of 1–3 % of full scale; the R(T) deficit below the normal-state line (10–12 % at 80 K, 5.6 % at 85 K, 2.8–3.2 % at 90 K, 1.5–2.7 % at 95 K) is 1–10 times the reading uncertainty (±1.2 %), so the values at 90 and 95 K are marginal; it is an indication, not a measurement. Bar dimensions are not given, so the comparison of the measured ΔG with the AL bound assumes G is the conductance of a square (sensitivity: a geometry factor L/W below 0.06 would be needed for the AL part alone to reach 12 mS at 68 K).
- The Pearl length of 0.29 mm is computed from the universal-jump criterion and does not use a measured penetration depth.
- No raw data or code were available; no fit was redone.
- The earlier arXiv entry mentioned in the paper's Comments field was not opened.
- Phase 7 was done by a separate sub-agent in a fresh context (see run.json and 07_verification.md); it recomputed the review's numbers, re-read four plot values from the images, and corrected the items listed in its Section 6.
