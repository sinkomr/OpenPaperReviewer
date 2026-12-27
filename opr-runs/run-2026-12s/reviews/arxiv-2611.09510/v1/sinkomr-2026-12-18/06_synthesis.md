# Review of "Superconducting Fluctuation Driven Quantum Transport in Bi2Sr2CaCu2O8+δ Thin Films"

| | |
|---|---|
| Paper | arXiv:2611.09510, version v1 (6 Nov 2026) |
| Notices on the paper | none found on the arXiv listing (no correction, retraction or expression of concern); the listing's Comments field refers to a change of "Central Inferences and Figures" relative to an earlier arXiv entry, which this review did not look up |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (phases 0–6); effort: none exposed (phase 7, separate agent) |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetotransport of sputtered, annealed Bi2Sr2CaCu2O8+δ films (35–100 nm) near the superconducting transition. It claims that superconducting fluctuations (SF) are "the dominant mechanism governing MC across the transition regime", that a narrow window above them has a weak-antilocalisation-like (WAL-like) cusp "well described by" the Hikami–Larkin–Nagaoka (HLN) form, that R(T) and I–V show Berezinskii–Kosterlitz–Thouless (BKT) signatures, that control films show no such cusp, that the Hall sign reverses near the transition, and that quantum interference plays "at most a subordinate" role. What holds: the films show a low-field negative magnetoconductance over about 68–110 K; an AL+MT form with four adjustable parameters reproduces it at three isotherms near Tc in one sample; the R(T) foot and the I–V of one sample have BKT-like features whose two estimates of T_BKT agree within about 1 K; and R_xy of one sample changes sign near 77 K. What does not: the attributions. The SF and WAL assignments rest on fits to smooth curves with several free or loosely bounded parameters, no uncertainties, no test of inhomogeneity or other ordinary alternatives, and fitted "WAL" parameters that do not behave as WAL parameters (ℓφ rising with temperature, a prefactor that varies 5.7-fold in 8 K, and an Eq. 9 whose printed sign gives the wrong-signed MC). The "control" is a different film measured at 2 K, outside the temperature window it is meant to test. No claim is found Critical; eleven are Major.

**In plain language.** The authors cooled thin films of a copper-oxide superconductor and measured how their electrical resistance changes in a magnetic field just above the temperature where they become superconducting. They argue that short-lived electron pairs, not the interference of electron waves, explain most of what they see. The measurements are real and the curves are fitted well, but the fits have so much freedom, and so few competing explanations were tested, that the data do not yet show which mechanism is responsible. Several numbers also disagree between figures, tables and text.

## 2. What the paper establishes

- **Structure and set-up (A-01, A-04, A-05, A-06).** The XRD peaks match the 2212 c-axis and (119)/(319) spacings; the thickness step of B08D is about 35 nm; the normal-state background is a straight-line fit to R(T) above about 110 K; the Hall signal is correctly anti-symmetrised in field.
- **A negative low-field MC with SF-like shape near Tc (C-01, partly).** For B08D at 68, 72 and 78 K the AL+MT form reproduces ΔG(B) within ±0.8 T; for B18 SF-type curves are shown from 80 to 100 K. This supports the weaker statement that the MC near Tc is consistent with a fluctuation contribution (C-05 in its narrower form).
- **BKT-consistent signatures in one sample (B-09, Supported as hedged).** An HN form describes the foot of R(T) in three samples; for B18 the I–V exponent crosses 3 at 66.0 ± 0.3 K, within about 1 K of the HN parameter (B-06, narrower form).
- **HLN form fits, and −aB² fits worse, at 82 and 90 K in B08D (D-01, D-04).** This is a statement about a two-parameter function.
- **R_xy of B08D changes sign near 77 K (F-01),** a feature known in BSCCO from fluctuation and vortex contributions to the Hall response [C-001].
- **Methods done well.** Every figure is paired with fit parameters on the panels (T/Tc, ℓφ, α′), which allowed the checks in this review; the SI shows the HLN residual, the normal-state fit and the control R(T) and R(B); the study reports negative results of its own method (the HLN fit with α′ = 3.76 at 80 K; the failure of the SF form at 80 K).
- **Established generally (G-10, Supported):** SF can dominate the MC near Tc [C-005, C-006].

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: SF dominance is described by flexible fits but not shown against inhomogeneity and other mechanisms (C-05, B-03, G-03)

The R(T) fit of B18 (Eqs. 3–6, window 78–88 K) has six free quantities, two of which (τ, τφ) enter only as constants multiplying free amplitudes and so are not determined by the fit; the fitted τφ = 2.06 × 10⁻⁹ s lies above its own bound; no amplitude is printed (B-01, B-02). The MC fits (Eqs. 10–17) have four free parameters including an amplitude C "introduced to improve the agreement" that is not reported, a diffusion-constant bound 30 times wider than its stated justification (D from 10⁻⁶ to 10⁻⁴ m²/s against 3.4 × 10⁻⁵–10⁻⁴ for B_c2 = 50–150 T, by the paper's Eq. 13) and an ℓφ(68 K) = 278 nm that the stated bounds cap at 200 nm (C-02, C-04). At 68 K in B08D, R = 42 ± 6 Ω against R_N = 246 Ω, so G is 5.9 G_N and ΔG(0.8 T) is −48 % of G: the fit is applied where the fluctuation term is not a small correction, at the edge of the Gaussian regime. (A single-sheet AL excess e²/16ħε is about 0.7 mS at ε = 0.021 and about 20 bilayers in 35 nm would give the observed order, so the size is not itself inconsistent; the number of planes and the bar geometry that set it are not given.) The transitions are 35–60 K wide on Tc of 66–82 K, which an opened benchmark [C-003] shows can arise from inhomogeneity and produce smooth nonlinear I–V without fluctuation formulae. Flux-flow MR, heating and normal-state (pseudogap) MR are not tested. The "vortex-dynamics" half of G-03 has no analysis at all below Tc (G-02). What survives is that a fluctuation-type form describes the MC near Tc. **Would resolve it:** a global SF+WAL fit with Tc and D fixed from independent data, residuals and uncertainties; a test of a distributed-Tc model; a flux-flow analysis below Tc.

#### I-2: The WAL-like and "quantum interference" statements rest on a function that fits, not on parameters that behave as WAL parameters (D-03, D-06, D-07, D-09, G-04)

The HLN form fits B08D at 82 and 90 K, and also at 80 K, where the paper calls α′ = 3.76 unphysical (D-05). Eq. 9 as printed gives positive ΔG for positive α′ (I evaluated 6.8, 2.8, 0.86 µS for the printed parameters against −6.7, −2.65, −0.78 µS plotted); WAL needs α = −1/2 per channel [C-004], and the fits give 0.15, 0.85, 3.76. ℓφ increases with temperature, 21.9 → 27.5 → 34.8 nm at 80, 82, 90 K (ℓφ ∝ T^2.5 between 82 and 90 K), opposite to dephasing, and is of the order of the film thickness (35 nm), so the 2D justification given (ℓφ(68 K) ≫ t) does not cover the HLN window. The maxima at 82–90 K are rounded rather than cusp-shaped. B18's HLN evidence is one noisy panel at 110 K with no ℓφ (its α = 0.58 is near the single-channel 1/2, but one isotherm cannot show a stable α); its 105 K panel shows ΔG ≈ −48 mS against a conductance of about 4.5 mS. The precedent cited ([5], TiN) is weak localisation of positive MC, not a WAL window above SF [C-005]. Whether quantum interference plays any role, and how large, is not established, so "at most a subordinate" (G-04) is untested in both directions. **Would resolve it:** HLN fits at every isotherm 80–110 K on several samples with stable |α| and ℓφ falling with T, the sign of Eq. 9 stated, and an in-plane-field or thickness-dependence check.

#### I-3: "SF does not exist" in the WAL window and that WAL "emerges only in conjunction with superconducting fluctuations" are not measured (D-08, E-03)

The window boundary is where the SF fit stops working. B18 is fitted with SF to 100 K (T/Tc = 1.31) while B08D at 90 K (T/Tc = 1.35) is assigned "no SF"; an opened source finds fluctuation signatures to about 20 K above a Tc of 66 K in overdoped crystals [C-006] (different doping and sample type: a tension, not a contradiction). The control is one 120 nm semiconducting film (12.9 kΩ at 2 K), measured at 2 K only, which shows a low-field cusp of opposite (WL) sign; the main text says controls "show no such cusp", which holds only for a WAL-sign cusp (E-02: the SI describes a WL dip). Neither a film with SF removed nor the superconducting films far above the window was measured in 80–110 K. **Would resolve it:** MC of B08D from 110 to 300 K, and of a Tc-suppressed film of the same growth over 80–110 K; an SF-free probe (diamagnetism or Nernst signal) of fluctuations at 82–90 K.

#### I-4: The "quasi two-dimensional" and BKT reading of 35–100 nm films on 5 mm substrates is argued circularly and not tested for screening or stiffness (G-01)

2D is argued from ℓφ(68 K) ≫ t and from BKT behaviour; BKT is itself a 2D concept. A BKT transition in a film needs the Pearl length Λ = 2λ²/d to be comparable to the sample size [C-003]; for a recalled λ ≈ 0.2–0.3 µm (not opened) Λ is a few µm against a Hall bar of at most 5 mm (the substrate size; the bar dimensions are not given). The stiffness estimate k_B T_J = Φ0² d/(8π µ0 λ²) gives ~3.8 × 10³ K at d = 35 nm, and ~160 K for a single 1.5 nm bilayer, both above Tc, so a T_BKT/Tc of 0.60 (B08D) needs an effective λ of about 3 µm, which points to inhomogeneous or granular superfluid response. (A factor-3 error in λ changes these by ×9.) **Would resolve it:** a penetration-depth or kinetic-inductance measurement of J_s(T), and the Pearl-length comparison.

## 4. Minor and cosmetic points

- A-02: the single recipe of the Methods (850 °C for 1 h, 100 W) does not hold for three of four samples (Table S2).
- A-03: thickness of B18 is 35 nm in the Fig. 1 caption and 40 nm in Table S3.
- B-01: fitted Tc of B18 and the τ, τφ values: τφ exceeds its bound; no uncertainties.
- B-02: the amplitudes A_AL, A_MT, A_DOS are never printed, so the stated agreement with earlier work cannot be checked.
- B-04: the HN fit window extends above the fitted Tc for B18 and sits far from T_BKT for B08D.
- B-05: power-law fits sit at the high-current end of Fig. 1e; heating not excluded; one sample.
- B-06: "further confirming the occurrence of a BKT transition" overstates a ~1 K agreement of two estimates in one sample; the T_BKT of B18 takes values 66.15, 66.85, 67 K and an arrow at 71.7 K.
- B-07: the explanation of a 0.8 K difference is untested; the difference is 0.1 K with the SI value.
- B-08: T_BKT of B08D is 39.9 K (figure and text) and 33 K (Table S3), from a window 0.4–0.6 above T_BKT in T/T_BKT − 1.
- C-01: SF fits are shown for three isotherms; stated for 68–78 K.
- C-02: Eq. 13 maps 50–150 T to 3.4 × 10⁻⁵–10⁻⁴ m²/s, not 10⁻⁶–10⁻⁴.
- C-03: τφ values 4 × 10⁻¹¹–4 × 10⁻¹⁰ s are asserted, not shown.
- C-04: ℓφ(68 K) = 278 nm exceeds √(10⁻⁴ × 4 × 10⁻¹⁰) = 200 nm.
- C-06: coexistence of SF and WAL near 80 K is suggested from two failed single-term fits; no joint fit.
- D-01, D-02, D-05, D-10: HLN fits shown for two isotherms; α′ values quoted against the wrong panel and the sign of Eq. 9; HLN fits 80 K too; the spin–orbit origin is a conjecture.
- E-01, E-02, E-05, E-06: control is one unmatched film at 2 K; "no such cusp" holds only for a WAL-sign cusp, since the SI shows and describes a WL-sign dip in the control (a wording problem); B06C has no analysis and a ~5 K offset between R(B) and R(T); the residual in Fig. S6b is structured.
- E-04 (first rated Major, lowered to Minor in Phase 7, see `07_verification.md`): B08D and B18 are called "in excellent agreement" and the evolution "highly reproducible", but Tc is 66.5 against 76.19 K; T_BKT 39.9 against 66.15–66.85 K; the SF and WAL bands 66.6–80 and 80–90 K against about 76–100 and 100–110 K (T/Tc 1.20–1.35 against 1.31–1.44); thickness 35 against 40 nm; Table S3 gives other values. The qualitative sequence is shared and the paper prints the differences; the wording should be "qualitatively similar". Replication is one sample in detail (C-05, G-03).
- F-02–F-05: the Hall sign change is at 77 K, 10 K above Tc and 2–4 K below the WAL band (F-04, Unsupported: "correlated" is untested and the offset is at the resolution of Fig. 3b); it is read as a change of carrier concentration, which the cited source does not claim.
- G-02, G-05, G-06, G-07, G-08: the "BKT regime" band is a label; the call for new theory depends on I-1 and I-2; Table S1 and ref. [34] of the paper list transport studies of fluctuations in BSCCO, against the novelty statement; the device claim has no support; the NbN citation supports the crossover only in part (an R(T) crossover with weak localisation, in its supplement; no WAL, no magnetoconductance).
- G-09 (cosmetic): ref. [18] is a proximity-effect paper, not a source on BSCCO's correlations or Fermi surface.
- Duplicate references (6 and 7; 8 and 43), "Fig. 2(e)" cited for values in 2(f, g), colour bars and caption of Fig. 1e differ, "SuppMat.docx" named but not supplied, no data or code statement.

## 5. Concerns raised at intake

Not applicable: standard review; no concerns were given.

## 6. References

Opened in full text through arXiv: [52] Zhao et al. (Hall sign reversal): supports in part (it attributes the reversal to fluctuations above Tc and vortices below, not to a carrier change). [25] He et al. (SF in overdoped Bi2212): supports in part (spectroscopic, thermodynamic and magnetic evidence; resistivity only for Tc); also reports fluctuation signatures to about 20 K above Tc. [41] Venditti et al.: supports the I–V method and supplies the inhomogeneity and Pearl-length tests the paper does not run. [24] Weitzel et al.: supports the I–V method; supports in part the crossover it is cited for (its supplement fits R(T) with SF terms plus weak-localisation and interaction corrections, but it has no WAL and no magnetoconductance crossover); warns that heating can mimic a power law. This description was corrected in Phase 7 (the earlier text said the source had no field-dependent data and no crossover). [5] Yadav et al. (TiN): supports the crossover and the practice of fitted SF and WL weights (a WL, positive-MC precedent). [18] Zareapour et al.: does not support the BSCCO-properties statement it is cited for. Brought in by the review: Lu, Shi, Shen (HLN prefactor convention). Not opened and unverified: [16], [17], [26], [34], [47]–[49], [6]/[7], and the HLN original (record only). Full reading list and quotations are in `04_references/`.

## 7. Methods

Summary of `05_methods.md`. Sound: XRD phase identification; AFM thickness of B08D; anti-symmetrised Hall signal; an R(T) and I–V comparison for one sample. Gaps: geometry, current, thermometry and a sheet-conductance conversion are not given (the HLN fits treat the bar conductance as sheet conductance for a single sheet); the R(T) fit does not determine two of its parameters; windows for HN and I–V fits are far from the quantity fitted; the controls are not matched; replication is qualitative; no uncertainty on any fitted quantity; no data or code availability statement; and values for one quantity differ between text, figures, captions and tables (T_BKT of B18: 66.15, 66.85, 67 K and an arrow at ≈ 71.7 K; B08D Tc 66.5 against 74 K).

## 8. What would settle the open questions

Most decisive first. The smallest set that would resolve the Major findings is marked ★.

1. ★ Parameter tables with uncertainties for every SF and HLN fit, with all isotherms shown and residuals, and a joint SF+WAL fit with Tc and D fixed independently (I-1, I-2).
2. ★ Matched controls in 80–110 K: the superconducting films from 110 to 300 K and a Tc-suppressed film of the same growth (I-3).
3. ★ A test of an inhomogeneous-Tc description (effective-medium or distributed Tc) against the SF description, using the existing R(T), I–V and MC (I-1, I-4).
4. An in-plane-field or thickness-dependence measurement of the HLN feature, and the sign convention of Eq. 9 (I-2).
5. A penetration-depth or kinetic-inductance measurement of J_s(T), and the Pearl length against the bar size (I-4).
6. One table of per-sample values (Tc, T_BKT, windows, thickness) and a third sample analysed the same way (E-04, Minor).
7. Geometry, current and thermometry statements; data and code deposition.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-09: "we observe signatures consistent with … (BKT) correlations" | established (as a hedged statement) |
| C-05: "establish SF as the dominant mechanism governing MC across the transition regime" | established in part (a fluctuation-type form describes the MC near Tc; dominance is not shown against alternatives) |
| D-06: "a cusp in MC can be attributed to WAL-like signature well described by the … HLN framework" | established in part (HLN functional form fits at two isotherms; WAL parameters do not behave as WAL) |
| G-03: "primarily governed by superconducting-fluctuation and vortex-dynamics physics" | established in part (SF-type fits near Tc; no vortex-dynamics analysis) |
| G-04: "quantum interference playing at most a subordinate, non-universal role confined to a narrow precursor regime" | established in part (no QI term was needed in 68–78 K; its role in 80–90 K is not established) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Our samples exhibit 2212 phase of BSCCO, as seen via X-ray diffractio… | 1 | Supported | none | Medium |
| A-02 | Following deposition, the films were annealed in an oxygen atmosphere… | 1 | Contradicted | Minor | High |
| A-03 | Temperature-dependent resistance of the BSCCO thin film (thickness t… | 1 | Contradicted | Minor | Medium |
| A-04 | Film thicknesses were determined using atomic force microscopy (AFM)… | 1 | Supported | none | Medium |
| A-05 | The normal-state conductance was obtained from a linear fit to the hi… | 1 | Supported | none | Medium |
| A-06 | Hall resistance was measured in both +B and −B, so that any spurious… | 1 | Supported | none | High |
| B-01 | The combined SF fit yields Tc = 76.19 K, with extracted scattering ti… | 2 | Partially Supported | Minor | Medium |
| B-02 | The extracted amplitudes AAL , AMT , and ADOS are consistent with pre… | 1 | Unsupported | Minor | High |
| B-03 | The good agreement between experiment and the SF fit indicates that t… | 2 | Partially Supported | Major | Medium |
| B-04 | An excellent fit to the model implies that the transition is because… | 2 | Partially Supported | Minor | Medium |
| B-05 | The transport measurements performed on the BSCCO thin films exhibit… | 2 | Partially Supported | Minor | Medium |
| B-06 | obtained independently from the resistive transition measurements, fu… | 2 | Partially Supported | Minor | Medium |
| B-07 | This minor temperature discrepancy (≈ 0.8 K) between the two experime… | 1 | Unsupported | Minor | High |
| B-08 | The BKT analysis of the R(T) data yields a … temperature of TBKT ≈ 39… | 2 | Partially Supported | Minor | Medium |
| B-09 | we observe signatures consistent with Berezinskii–Kosterlitz–Thouless… | 2 | Supported | none | Medium |
| C-01 | Overall, the experimental MC in the temperature range of 68 K– 78 K i… | 2 | Partially Supported | Minor | Medium |
| C-02 | the corresponding D was constrained to the range of 10−4 –10−6 m2 /s… | 1 | Contradicted | Minor | High |
| C-03 | The extracted dephasing time, τφ , increases from approximately 4 × 1… | 1 | Unsupported | Minor | Medium |
| C-04 | ℓφ increases with decreasing temperature, reaching approximately 278… | 2 | Contradicted | Minor | Medium |
| C-05 | that establish SF as the dominant mechanism governing MC across the t… | 3 | Partially Supported | Major | Medium |
| C-06 | These observations suggest a narrow crossover region around 80 K, whe… | 2 | Unsupported | Minor | Medium |
| D-01 | The ∆G(B) curves in the temperature range of 90–82 K are well describ… | 2 | Partially Supported | Minor | Medium |
| D-02 | The extracted prefactor α′ remains below unity (0.85 at 82 K, 0.15 at… | 1 | Partially Supported | Minor | High |
| D-03 | consistent with transport dominated by weak antilocalization (WAL) | 2 | Unsupported | Major | Medium |
| D-04 | The quadratic model fails to reproduce the measured field dependence… | 1 | Supported | none | Medium |
| D-05 | However, below 80 K, the HLN model fails to adequately describe the e… | 1 | Partially Supported | Minor | Medium |
| D-06 | a cusp in MC can be attributed to WAL-like signature well described b… | 2 | Partially Supported | Major | Medium |
| D-07 | Upon cooling below ∼ 90 K, the transport enters a WAL regime spanning… | 2 | Unsupported | Major | Medium |
| D-08 | In the narrow temperature window well above Tc where SF does not exist | 2 | Unsupported | Major | Medium |
| D-09 | Therefore, two-dimensional theories of SF and WAL are appropriate for… | 2 | Partially Supported | Major | Medium |
| D-10 | The genesis of WAL may be attributed to spin orbit coupling arising f… | 1 | Unsupported | Minor | Medium |
| E-01 | Measurements on non-superconducting control samples show no WAL-like… | 2 | Partially Supported | Minor | Medium |
| E-02 | Non-superconducting control films show no such cusp, so we refer to t… | 2 | Partially Supported | Minor | Medium |
| E-03 | indicating that the WAL over narrow temperature window, emerges only… | 2 | Unsupported | Major | Medium |
| E-04 | The results for sample B08D are in excellent agreement with those obt… | 2 | Partially Supported | Minor | High |
| E-05 | Similar to samples B18 and B08D, a pronounced low-field dip in R(B) (… | 1 | Partially Supported | Minor | Medium |
| E-06 | The residual is randomly distributed about zero and does not exhibit… | 1 | Contradicted | Minor | Medium |
| F-01 | This behavior is most clearly evidenced by the temperature at which R… | 1 | Supported | none | Medium |
| F-02 | Notably, in the vicinity of the superconducting transition temperatur… | 2 | Unsupported | Minor | High |
| F-03 | Hall measurements further reveal a concomitant sign reversal of the d… | 2 | Partially Supported | Minor | Medium |
| F-04 | Together, the correlated appearance of WAL-like MC and Hall sign reve… | 2 | Unsupported | Minor | Medium |
| F-05 | Hall sign reversal has previously been reported in cuprate supercondu… | 1 | Partially Supported | Minor | High |
| G-01 | Since the phase coherence length extracted from the MC analysis at 68… | 2 | Partially Supported | Major | Medium |
| G-02 | The temperature range between TBKT and Tc corresponds to the … BKT re… | 2 | Unsupported | Minor | Medium |
| G-03 | Together, these observations establish that magnetotransport in BSCCO… | 3 | Partially Supported | Major | Medium |
| G-04 | with quantum interference playing at most a subordinate, non-universa… | 3 | Partially Supported | Major | Medium |
| G-05 | Our results motivate theoretical treatments that prioritize the inter… | 2 | Partially Supported | Minor | High |
| G-06 | the measurement methods are spectroscopic rather than via electronic… | 1 | Contradicted | Minor | Medium |
| G-07 | the large-area films synthesized and used in the experiments here are… | 1 | Unsupported | Minor | High |
| G-08 | A crossover from WAL/WL-like feature to a rapidly growing SFs contrib… | 1 | Partially Supported | Minor | Medium |
| G-09 | is a prototypical layered superconductor characterized by strong elec… | 1 | Partially Supported | Cosmetic | Medium |
| G-10 | can dominate the magnetoconductance (MC) of superconducting thin film… | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhao et al., Sign-reversing Hall effect in atomically thin high-temperature Bi2.1Sr1.9CaCu2O8+δ superconductors, Phys. Rev. Lett. 122, 247001 (2019); arXiv:1809.06944 | full_text | confirmed |
| C-002 | Weitzel et al., Sharpness of the Berezinskii-Kosterlitz-Thouless transition in disordered NbN films, Phys. Rev. Lett. 131, 186002 (2023); arXiv:2303.10639 | full_text | corrected |
| C-003 | Venditti et al., Nonlinear I–V characteristics of two-dimensional superconductors: BKT physics versus inhomogeneity, Phys. Rev. B 100, 064506 (2019); arXiv:1905.01221 | full_text | confirmed |
| C-004 | Lu, Shi, Shen, Competition between weak localization and antilocalization in topological surface states, Phys. Rev. Lett. 107, 076801 (2011); arXiv:1101.5437 | full_text | confirmed |
| C-005 | Yadav et al., Interplay between superconducting fluctuations and weak localization in disordered TiN thin films, Nanoscale 16, 20319 (2024); arXiv:2410.05950 | full_text | confirmed |
| C-006 | He et al., Superconducting fluctuations in overdoped Bi2Sr2CaCu2O8+δ, Phys. Rev. X 11, 031068 (2021); arXiv:2009.10932 | full_text | confirmed |
| C-007 | Zareapour et al., Proximity-induced high-temperature superconductivity in the topological insulators Bi2Se3 and Bi2Te3, Nat. Commun. 3, 1056 (2012); arXiv:1211.0288 | full_text | confirmed |
| C-008 | Hikami, Larkin, Nagaoka, Spin-orbit interaction and magnetoresistance in the two dimensional random system, Prog. Theor. Phys. 63, 707 (1980); doi:10.1143/PTP.63.707 | metadata | unverified |

## Appendix C: Limits of this review

- The separate supplementary file named by the paper ("SuppMat.docx") was not supplied; the Supplementary Text inside the arXiv PDF was reviewed in full. No ancillary files exist on the listing.
- Not opened (unverified): the paper's refs. [1]–[4], [6]–[17], [19]–[23], [26]–[40], [42]–[51], [53]–[56] and the original HLN paper (record only). The statements about the typical penetration depth of Bi2212 (λ_ab ≈ 0.2–0.3 µm), about standard dephasing behaviour (ℓφ decreasing with T) and about the 2D criterion ℓφ > t are recollection of the field and are marked as such; no Critical severity and no Contradicted verdict rests on them.
- The G-06 verdict (Contradicted) rests on the paper's own Table S1 and reference list; the works named there were not opened.
- Values read from plots carry reading uncertainties stated in `00_extraction.md`; the T_BKT arrow of Fig. 1d (71.7 ± 0.5 K), the R values of Fig. S3b and the zero crossing of Fig. 3b (77 ± 1.5 K) were read at 300–400 dpi.
- Raw data were not available, so no fit was repeated; the checks are algebraic (Eqs. 9, 13, 18) and on printed parameters.
- Phases 0–6 ran in one context; Phase 7 ran in a separate agent (see `07_verification.md`).
