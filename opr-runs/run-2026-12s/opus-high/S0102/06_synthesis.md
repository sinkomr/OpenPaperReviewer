# Review of "Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by µSR and Machine-Learned Muon-Site Calculations"

| | |
|---|---|
| Paper | arXiv:2610.12726, version v1 (8 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-21) |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: seven outside sources were read in full and confirmed. Three were not read beyond their record: Doi & Hinatsu 2002 (C-008, publisher host unreachable), Slichter's textbook (C-009) and Hayano et al. 1979 (C-010). No verdict rests on those three.

## 1. Summary

The paper reports zero- and longitudinal-field µSR on polycrystalline Ba3HoRu2O9 and zero-field µSR on Ba3GdRu2O9, together with muon-site and dipolar-field calculations from the authors' MEOWN code. It concludes that the Ho compound has a multi-scale inhomogeneous ground state, the Gd compound a homogeneous one, and the rare-earth ion is a tuning parameter. The data establish bulk quasi-static magnetic order in both compounds (≈ 75 % and ≈ 69 % loss of asymmetry below 10 K and ≈ 14.5 K), critical slowing down at those temperatures, two relaxation channels in Ho at all temperatures, and partial LF decoupling at 5 K. The step from these observations to "inhomogeneous" versus "homogeneous" is not established. Each observation offered as a signature of inhomogeneity also appears, or is expected, in an ordinary ordered magnet measured at a pulsed source: two components, missing oscillations, incomplete decoupling at 3 kG, finite LF relaxation. The comparison of the two compounds uses different fit models. The single most important reason is internal: the Redfield parameters in Table I do not reproduce the paper's own fitted curves in Fig. 7. Eq. (4) with the tabulated values gives zero-field rates of 47–691 µs⁻¹ against plotted plateaus of 0.28–0.84 µs⁻¹, implying local fields of ≈ 40–70 G rather than 0.8–1.5 kG. That undoes both the "strong local fields" of the abstract and the claimed quantitative agreement with the calculated dipolar fields.

**In plain language.** The authors fire muons into two closely related magnetic oxides and watch how the muons' spins wander, to learn whether the internal magnetism is uniform or patchy. The measurements show clearly that both materials become magnetically ordered at low temperature. The paper's argument that one is patchy and the other uniform rests on features that ordinary uniform magnets also produce in this kind of experiment, and on fitting the two materials with different formulas. A key table of fitted numbers is not consistent with the curves the paper plots, and the computer calculation of where muons sit is compared with those numbers.

## 2. What the paper establishes

- **Bulk quasi-static order in Ba3HoRu2O9 below ≈ 10 K** (B-04, B-05, C-02, C-12): A1 + A2 drops from ≈ 19.5 % to ≈ 4.4–5.3 % (Fig. 3a). Both rates peak at 10–11 K (Fig. 3b), and a 3 kG longitudinal field partly restores the polarization at 5 K (Figs. 5a, 6a). This is a clean, model-independent result and agrees with the neutron TN2 ([18], C-002).
- **Bulk order in Ba3GdRu2O9 near 14.5 K** (D-04, D-06, D-07): ≈ 69 % of the sample asymmetry is lost between 15 and 12 K (Fig. 3c), with a rate peak at 15 K (Fig. 3d), consistent with the TN of [22] (C-005).
- **Relaxation and LF behaviour of Ba3HoRu2O9** (B-01, C-03, C-07, C-04 in part): two-exponential fits describe the spectra; relaxation is finite from 2 to 100 K; decoupling is incomplete at the 3 kG maximum, and the finite rates there show that spin dynamics persist at 5 K; λ1 is too irregular for a Redfield fit, a choice the paper states and shows.
- **The correlation-time scale** (C-09, in part): the τc values match the knee positions of the fitted λ2(H) curves and fall from ≈ 20 ns at 5 K to ≈ 6 ns at 30 K.
- **Cited facts** (E-12, F-07, F-08, F-09, C-16): the neutron coexistence of K1 and K2 below TN2, Zorko et al.'s α-NaMnO2 result, the similar magnetocaloric response of the heavy members, and the uniqueness of the Ho member are reported accurately.
- **Sound practice**: raw spectra are shown for every data set (Figs. 2, 5, 8). The Ho ZF temperature coverage is dense (≈ 30 points, 2–100 K). The α calibration is standard. The muon-site calculation is reported with coordinates and Wyckoff labels, so anyone can repeat it with DFT+µ.

## 3. Main problems

### 3.1 Critical

#### I-1: The Redfield parameters do not reproduce the paper's own fits, and inhomogeneity does not follow from them (C-10, C-08, C-11, E-08)

With γµ = 0.0852 µs⁻¹ G⁻¹, Eq. (4) and the Table I values give λ(0) = 691, 362, 108, 57, 47 µs⁻¹ at 5, 10, 30, 50, 60 K. The fitted curves in Fig. 7 plateau at 0.61, 0.835, 0.39, 0.313, 0.275 µs⁻¹ (C-08, calculation). The tabulated τc values do match the knees of the curves (H½ = 1/(γµτc) = 546–2216 G), so the τc appear to be fitted values while the Hloc values are inconsistent by a factor of 13–34 that changes with temperature. The curves imply Hloc ≈ 40–70 G. Taking γµ without 2π still gives only ≈ 280–430 G. With the tabulated values, γµHlocτc = 2.7 and 1.5 at 5 and 10 K, outside the fast-fluctuation regime Eq. (4) assumes. Three conclusions rest on these numbers. (a) "Strong local magnetic fields" (C-10, abstract) is not supported. (b) "Excellent quantitative agreement" of the 776–1678 G calculated dipolar fields with Hloc ≈ 1412–1488 G (E-08) fails. It also compares different quantities, static ordered-state fields with the amplitude of a fluctuating field, and Hloc is just as large (781–842 G) at 50–60 K, where no K1 or K2 order exists. (c) The 50–60 K values are read as proof of short-range correlations (C-11), although a sizeable fluctuating field near paramagnetic Ho3+ moments needs no correlation. Apart from the numbers, one τc per temperature fits λ2(H), so the analysis gives no evidence of "distributed spin fluctuation timescales" at a given temperature, and finite fields with finite dynamics are not "inconsistent with a homogeneous magnetic state" (p. 7). Resolution: report the fit parameters with uncertainties and the γµ used, plot Eq. (4) with them, add fields between 1 and 10 kG, and test a single-τ model against a distribution (stretched exponential or two τ).

### 3.2 Major

#### I-2: The LF data do not separate a static field distribution from dynamics, and the ZF lost fraction leaves no room for fluctuating regions (C-05, C-13, F-02)

The highest LF is 3000 G (Figs. 5–7). That is about 2 times the paper's own Hloc and 1.8–3.9 times its calculated static fields. The 2000 G temperature scan was chosen because the field is "comparable to the characteristic internal field" (p. 7). A field comparable to a static width cannot restore the polarization (C-001), so incomplete decoupling is expected for a purely static state. Some longitudinal relaxation (spin-wave T1) is present in any ordered magnet: the finite LF rates do show that spin dynamics persist at 5 K, as the paper says (C-04, Minor), but not that they are anomalous or confined to regions. The ZF data also bound the volume: at 2–8 K the remaining asymmetry is ≈ 21–26 % of full, which, with (1 − f) + f/3 for a static fraction f, requires f ≈ 1 (C-05, calculation). The headline description (F-02) lists four characteristics. Each is observed, but none is specific to inhomogeneity. Below TN2 the inhomogeneity that is established comes from neutron diffraction (two coexisting static phases, C-002), and µSR is consistent with it. Resolution: weak-TF volume fractions from 2 to 60 K; LF to ≥ 1 T at 2–5 K analysed with a static-plus-dynamic (dynamic Kubo-Toyabe) model.

#### I-3: Two components and missing oscillations are read as broad, inhomogeneous fields (B-02, B-03, B-06)

The paper attributes the two components to "a broad range of local magnetic environments" (p. 3). It later attributes them to two crystallographic sites, 24l and 12j (p. 9, E-07). Two components persist into the paramagnetic range up to 100 K (Fig. 3a,b), which fits sites better than magnetic regions. In the ordered state a powder also gives a transverse and a longitudinal part with different relaxation (C-001). The absence of oscillations is read in the Conclusion as evidence of a broad distribution. But the paper's own calculated fields correspond to 10.5–22.7 MHz (Ho) and 44–69 MHz (Gd), beyond what a pulsed source resolves (C-001), an alternative the paper itself mentions on p. 3. Resolution: continuous-source ZF below 10 K; a TF measurement in the paramagnetic state resolving two sites.

#### I-4: Different fit models and non-unique amplitudes carry the Ho–Gd contrast and the ratio tests (A-03, B-10, C-14, C-15, E-01, E-02, F-01)

Ho is fitted with two exponentials and Gd with exponential plus Gaussian; no fit with the other model and no χ² is shown. "Ba3HoRu2O9 exhibits only exponential relaxation" (B-10) is therefore a property of the model. LF was measured only on Ho (p. 2), so "LF µSR measurements reveal fundamentally different magnetic behavior in the two compounds" (F-01) has no LF comparison behind it. In ZF both compounds share the main signatures: lost asymmetry of ≈ 2/3 or more, a rate peak at the ordering temperature, finite relaxation above it. The amplitudes are not uniquely determined. At 50 K, ZF gives A1 ≈ A2 ≈ 10.5 % while 25 G LF gives A1 ≈ 2.5 %, A2 ≈ 18 %, and A1/A2 swings between adjacent temperatures (C-14). The A1/A2 tests then fail on their own terms. For Ho the ratio departs from 2:1 at every temperature, including 25–100 K, where no phase coexistence exists, so its departure below TN2 cannot confirm coexistence (E-01). For Gd the claimed "perfect match with the 1:2 geometric expectation" conflicts with the paper's own two 24l sites (1:1), and the Gd components are exponential vs Gaussian, not sites (E-02). The paper states that covariance does not affect its interpretation because its conclusions rest on rates (C-15), but its p. 5 conclusions rest on the amplitude ratio. For Gd an 11 % background, about twice the sample signal below TN, is degenerate with the slow Gaussian, and no sensitivity test is shown (A-03). Resolution: fit both compounds with both models; constrained or global fits with correlation coefficients; background fixed from calibration; LF on Gd.

#### I-5: The Gd Gaussian is not a static field distribution, and the calculated Gd fields contradict the use made of them (D-02, D-03, E-06)

σ(T) peaks at TN (≈ 0.26 µs⁻¹ at 15 K) and falls on both sides, mirroring λ(T), and is non-zero at 50 K (Fig. 3d). Its width σ/γµ ≈ 1.2–3.1 G is nuclear-dipolar in size. It sits in the ≈ 1/3 of the asymmetry that survives below TN, where static fields in a powder do not relax the polarization (C-001). The paper's own Gd-site fields (3248 and 5095 G, p. 9) imply 277–434 µs⁻¹ dephasing, which accounts for the lost asymmetry, not for a 0.13 µs⁻¹ Gaussian (E-06). What stands for Gd is bulk order near 14.5 K (D-03 in its narrower form). The calculation also uses the effective moment 7.94 µB in place of the saturation moment 7 µB, and an unstated magnetic structure, the Ho K1 vector according to [35] (C-004), while [22] says the Gd ordering is "speculated" (C-005). Resolution: LF scans at 5 K up to ≈ 50 G (a static Gaussian of 1–3 G decouples by ≈ 10–20 G); continuous-source ZF to resolve the precession.

#### I-6: The muon-site calculation does not confirm a domain origin, and it is applied outside the regime of the coexisting phases (E-09, E-10)

The paper itself says K1 and K2 coexist "below TN2" (p. 9), as do [18] and [20] (C-002, C-003). Yet it attributes incomplete LF decoupling "up to 46 K" to muons sampling coexisting K1 and K2 phases (E-09). Decoupling is equally incomplete at 50–60 K, above both orderings. The calculation itself cannot be checked: the code is unavailable, the input structures are unstated, and the only benchmark for these compounds in [35] is this paper (C-004). What it shows is that, below TN2, two candidate sites in the neutron-refined structures see static fields of ≈ 0.8–1.7 kG. That is consistent with the lost asymmetry, but it is not a measured field distribution, and the "confirmation" in the abstract rests on the comparison in I-1 (E-10). Resolution: DFT+µ check of the sites, release of inputs, and comparison with continuous-source precession frequencies.

#### I-7: The 46 K energy scale is a one-point anomaly, and the µSR data show no static K1 fields between 10 and 46 K (B-09)

The 10 K scale is clear. At 46 K the evidence is a single point in λ1 and λ2 (Fig. 3b) and an opposite swing in A1 and A2 at 43–46 K (Fig. 3a), without repeat or error analysis, and A1 + A2 does not change. [18] reports static K1 order at 30 K with Ho ≈ 1.04 µB and Ru ≈ 0.82 µB (C-002). Scaling the paper's own K1 dipolar fields gives ≈ 150–700 G static fields (calculation, sensitivity factor ≈ 2). That would show at ISIS as a large fast-relaxing or lost fraction, yet the data show full asymmetry and λ1 ≈ 1 µs⁻¹ at 20–40 K. The paper does not discuss this discrepancy between the two techniques. The 46 K scale and its "correlated Ru-Ho" character are imported from neutrons, not identified by µSR. Resolution: a dense ZF and weak-TF scan from 35 to 60 K with uncertainties, and a discussion of why static K1 fields are absent in µSR.

#### I-8: Paramagnetic Ho3+ fluctuations are not excluded as the source of relaxation above 46 K (C-06)

At 50–60 K both rates stay finite and are partly suppressed at 3 kG (Fig. 7d,e). Finite relaxation near large-moment paramagnetic ions (Ho3+, gJ = 10 µB) is expected without any correlation, and nothing in the paper separates "correlated spin fluctuations" or "clusters" from single-ion dynamics. Resolution: the same measurements on a non-magnetic-Ln analogue (e.g. Ba3YRu2O9 or Ba3LuRu2O9), or a single-ion model for τc(T).

#### I-9: Mechanism and tuning conclusions go beyond two compounds (F-03, F-04, F-05)

Two compounds that differ in anisotropy, moment size, ionic radius and phase diagram cannot isolate a mechanism. On p. 10 the paper argues that the Ho state "is not just a basic result of Ho being anisotropic" but is driven by 4d–4f competition (F-03). The Conclusion then attributes it to "the strong spin-orbit coupling and rare earth anisotropy of Ho3+" (F-04). No µSR observable is tied to either mechanism. "Establish that varying the rare-earth ion ... acts as a powerful tuning factor" (F-05) rests on two members, with the labels homogeneous and inhomogeneous not established (I-2, I-4, I-5). Resolution: the same µSR study on further members (e.g. Tb, Er, a non-magnetic Ln), analysed identically.

## 4. Minor and cosmetic points

- TN1 is given as 46 K in the abstract while the cited neutron work gives ≈ 50 K. The 46 K value is this paper's µSR anomaly (A-05).
- "Persists up to nearly TN1 ∼ 46 K": relaxation is finite at every temperature up to 100 K (B-07). The intermediate phase between 10 and 50 K is established by neutrons, not by the µSR relaxation (B-08).
- At 5 K, A2 does not decrease with LF as stated; it stays ≈ 2 % and rises to ≈ 3 % at 3000 G (C-01).
- The finite LF relaxation at 3000 G does show persistent spin dynamics at 5 K, but the premise that 3 kG is "sufficiently high" for complete decoupling of a static state is not met (C-04).
- τc above 30 K rests on the single 3000 G point and has no uncertainty (C-09).
- The 80³ grid is said to map the potential "accurately" without a convergence test or the input structure (A-04).
- The moments called "saturation" for Ho are the 8.1 K refinement values of [18]; the Ho and K2 dipolar fields cannot be recomputed from what is given (E-03, E-04). For Gd, 7.94 µB is the effective, not the saturation, moment, and Ru = 1.7 µB has no source (E-05).
- The two-site explanation of the two components is plausible but untested (E-07).
- "Smooth variation" of the Gd asymmetry rests on two points 3 K apart (D-05).
- Novelty and application statements cannot be tested as written (E-11, F-06, F-11). "Without fully freezing" conflicts with the ≈ 75–80 % ZF asymmetry loss at 2 K (F-10).
- Figure references in the text do not match the captions. λ2(H) is cited as "Fig. 6a" but is in Fig. 7a; the 2000 G temperature scan is cited as "Fig. 7a-c" and "Fig. 7(b)" but is Fig. 8; the Redfield fits are cited as "Fig. 6(a-e)" but are in Fig. 7. Table I is cited as "Table 1" (cosmetic).
- Fig. 2a labels two curves "2 K"; the y-axis of Fig. 3a reads "Initial asimmetry %" (cosmetic).
- "Electric dipolar fields" (p. 3), "electronic dipolar field" (p. 9) and "electrostatic field stability plots" are used where the computed quantity is the magnetic dipolar field (cosmetic).
- In Fig. 9 the stars marking the sites sit on the high flank of the plotted "stability" surface, not in its trough, although the caption calls them potential minima. Panels (b) and (c), and (e) and (f), appear to show the same surface (P-19).
- Backgrounds of 0.907 %, 1.5 % and 2.4 % are used for the same sample on the same instrument in different data sets without comment.
- References [6] and [22] lack volume and page; the arXiv listing abstract differs in wording from the PDF abstract.
- No text addressed to a reviewer or an AI system was found in the paper.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [18] Basu et al. 2020 (C-002, full text of arXiv version): supports in part. It supports TN1 ≈ 50 K, K1 order between 10 and 50 K, and K1/K2 coexistence below TN2. It does not support coexistence up to 46 K. Its moments are 8.1 K values rather than saturation moments, and its 30 K K1 moments imply static fields the µSR data do not show.
- [35] Pandey et al. (C-004, full text v2): supports in part. It describes the method, but its benchmark for Ba3HoRu2O9 and Ba3GdRu2O9 cites the paper under review, so no independent validation exists. It confirms that the Gd calculation used the Ho K1 vector.
- [20] Kushwaha et al. 2024 (C-003): supports F-09 and places the k2 phase below TN2.
- [22] Kumar et al. 2026 (C-005): supports F-08 and TN = 14.5 K for Gd, and states that the Gd and Ru ordering is "speculated".
- [41] Zorko et al. 2014 (C-006): supports F-07.
- [37] Jeevan et al. 2011 (C-007): supports in part. It shows amplitude redistribution, between components of distinct shape.
- [21] Doi & Hinatsu 2002 (C-008): could not access (publisher host unreachable); record matches.
- [36] Slichter (C-009): not opened; Eq. (4) was checked against the paper's own data instead.
- Records of 42 references were checked with the verification script; all exist, none carries a notice. The script flags [4] for a year difference that comes from online vs issue date, which is not an error.
- Not cited but expected: Hayano et al., PRB 20, 850 (1979) on ZF/LF relaxation (C-010, record only).

## 7. Methods

- **µSR as used** (Topic 1): sound raw data and calibration. The ZF asymmetry loss is the strongest, model-independent result. Gaps: no identification of the 1/3 tail, LF only to 3 kG, no comparison of the absence of oscillations with the pulsed-source cutoff, no weak-TF volume fractions, no LF on Gd.
- **Samples** (Topic 2): no characterization of the measured batches.
- **Fitting** (Topic 3): different models for the two compounds, an 11 % Gd background, amplitude covariance not tested; the 10 K rate anomaly does not depend on the model.
- **Redfield** (Topic 4): Table I inconsistent with Fig. 7; validity condition fails at 5–10 K; τc above 30 K rests on one field point.
- **Muon sites** (Topic 5): code unavailable, inputs unstated, no independent validation, Gd magnetic structure assumed; calculated static fields compared with non-static quantities.
- **µSR vs neutron** (Topic 6): K2 range exceeded; static K1 fields between 10 and 46 K not seen in µSR and not discussed.
- **Uncertainty** (Topic 7): none on derived quantities that conclusions use.
- **Availability** (Topic 8): no data DOIs; code closed.

## 8. What would settle the open questions

1. **Corrected Redfield fit with uncertainties**, the γµ used, and Eq. (4) plotted with the tabulated values (I-1). *Smallest set for the Critical finding: this item alone, plus a test of a single-τ model against a distribution at fixed temperature.*
2. Weak-TF (≈ 20–50 G) temperature scans on both compounds from 2 to 60 K, giving the static volume fraction through each transition (I-2, I-7).
3. ZF at a continuous-beam source (e.g. PSI GPS) below 10 K (Ho) and 14.5 K (Gd), to resolve the precession and its linewidth and compare with the calculated site fields (I-3, I-5, I-6).
4. Both compounds fitted with both models, with χ² and parameter correlations; Gd background fixed from calibration (I-4).
5. LF to ≥ 1 T at 2–5 K on Ho, and LF up to ≈ 50 G and to kG on Gd, analysed with a static-plus-dynamic model (I-2, I-5).
6. DFT+µ cross-check of the muon sites; release of MEOWN inputs and outputs; the assumed Gd magnetic structure stated (I-6).
7. ZF/LF on a non-magnetic-Ln analogue and on further magnetic members (I-8, I-9).
8. A dense ZF scan at 35–60 K with repeats (I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-09: two energy scales near 46 and 10 K, from µSR | established in part |
| C-10: Redfield analysis shows strong local fields and distributed timescales, confirming inhomogeneity | not established |
| D-03: Ba3GdRu2O9 is a comparatively homogeneous AFM with a narrow static Gaussian distribution | established in part |
| E-10: muon-site calculations confirm the domain origin of the broad field distribution | established in part |
| F-01: ZF and LF µSR reveal fundamentally different behaviour of the two compounds | established in part |
| F-02: Ba3HoRu2O9 has a multi-scale inhomogeneous magnetic state | established in part |
| F-05: the rare-earth ion tunes the ground state from homogeneous to inhomogeneous | established in part |

"Established in part" means the narrower statement given in the claim's block: for example, bulk order in each compound, two relaxation channels in Ho, and calculated kG fields at candidate sites below TN2. It does not mean the inhomogeneous/homogeneous distinction.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Synthesis of the two samples | 1 | Supported | none | Medium |
| A-02 | Background asymmetry for the Ho fits | 1 | Supported | none | Medium |
| A-03 | The 11 % background for Ba3GdRu2O9 "will not affect much" | 1 | Unsupported | Major | Medium |
| A-04 | MEOWN grid "to accurately map" the potential | 2 | Partially Supported | Minor | Medium |
| A-05 | TN1 = 46 K and TN2 = 10 K | 1 | Partially Supported | Minor | High |
| B-01 | Two-exponential fits describe the ZF spectra | 1 | Supported | none | Medium |
| B-02 | Two components mean a broad range of local environments | 2 | Unsupported | Major | Medium |
| B-03 | Two components at all temperatures mean a heterogeneous magnetic state | 2 | Unsupported | Major | Medium |
| B-04 | Loss of about two thirds of the asymmetry at 10 K | 1 | Supported | none | High |
| B-05 | Rate maxima near 10 K are critical slowing down | 1 | Supported | none | High |
| B-06 | Absence of oscillations means broadly distributed fields | 2 | Unsupported | Major | High |
| B-07 | Finite relaxation persists up to nearly 46 K | 1 | Partially Supported | Minor | High |
| B-08 | Magnetic correlations survive far above 10 K | 2 | Partially Supported | Minor | Medium |
| B-09 | Two energy scales near 46 K and 10 K | 2 | Partially Supported | Major | Medium |
| B-10 | Ba3HoRu2O9 shows only exponential relaxation | 2 | Unsupported | Major | High |
| C-01 | Field dependence at 5 K | 1 | Partially Supported | Minor | High |
| C-02 | LF decoupling shows quasi-static fields at 5 K | 1 | Supported | none | High |
| C-03 | Decoupling incomplete at the highest field | 1 | Supported | none | High |
| C-04 | Residual relaxation shows dynamics deep inside the ordered phase | 2 | Partially Supported | Minor | High |
| C-05 | Static and fluctuating regions coexist at low temperature | 2 | Unsupported | Major | Medium |
| C-06 | Correlated fluctuations and clusters above 46 K | 2 | Unsupported | Major | Medium |
| C-07 | Redfield fit only to λ2 | 1 | Supported | none | Medium |
| C-08 | Hloc ≈ 1488, 1412 and 1102 G | 2 | Contradicted | Major | High |
| C-09 | τc decreases from 0.0215 µs to 0.0053 µs | 1 | Partially Supported | Minor | Medium |
| C-10 | Redfield analysis confirms magnetic inhomogeneity | 2 | Unsupported | Critical | Medium |
| C-11 | Hloc at 50–60 K shows short-range correlations | 2 | Unsupported | Major | Medium |
| C-12 | Incomplete recovery at 2 K in 2000 G | 1 | Supported | none | High |
| C-13 | Incomplete decoupling at 2000 G shows persistent dynamic regions | 2 | Unsupported | Major | High |
| C-14 | Amplitude trading is redistribution of muon fractions | 2 | Unsupported | Major | Medium |
| C-15 | Conclusions rest on rates, so covariance does not matter | 2 | Contradicted | Major | High |
| C-16 | Amplitude redistribution is common in multi-component µSR | 1 | Supported | none | Medium |
| D-01 | Exponential plus Gaussian fits describe the Gd spectra | 1 | Supported | none | Medium |
| D-02 | The Gaussian term is a static field distribution | 2 | Contradicted | Major | Medium |
| D-03 | Ba3GdRu2O9 is a comparatively homogeneous antiferromagnet | 2 | Partially Supported | Major | Medium |
| D-04 | Loss of initial asymmetry below 14.5 K | 1 | Supported | none | High |
| D-05 | Smooth asymmetry means a continuous, homogeneous transition | 2 | Unsupported | Minor | Medium |
| D-06 | Rate peak at 14.5 K is critical slowing down | 1 | Supported | none | High |
| D-07 | Single ordering at TN = 14.5 K for Gd | 1 | Supported | none | High |
| E-01 | Ho A1/A2 departs from 2:1, confirming phase coexistence | 2 | Unsupported | Major | High |
| E-02 | Gd A1/A2 ≈ 0.5 is a "perfect match" with 1:2 | 2 | Contradicted | Major | High |
| E-03 | Ho muon sites and K1 dipolar fields | 2 | Cannot Evaluate | Minor | Medium |
| E-04 | K2 dipolar fields of 1273 G and 776.8 G | 2 | Cannot Evaluate | Minor | Medium |
| E-05 | Gd muon sites with "saturation moments of Gd = 7.94 µB and Ru = 1.7 µB" | 2 | Partially Supported | Minor | High |
| E-06 | Large discrete Gd fields "align perfectly" with the Gaussian relaxation | 2 | Contradicted | Major | High |
| E-07 | Two sites (24l, 12j) explain the two components | 2 | Partially Supported | Minor | Medium |
| E-08 | Dipolar fields in "excellent quantitative agreement" with Redfield Hloc | 2 | Contradicted | Major | High |
| E-09 | Decoupling up to 46 K reflects coexisting K1 and K2 phases | 2 | Contradicted | Major | High |
| E-10 | Muon-site calculations confirm domain origin of the broad field distribution | 2 | Partially Supported | Major | Medium |
| E-11 | Machine-learning muon-site prediction is "novel and cutting-edge" | 1 | Unsupported | Minor | Medium |
| E-12 | Neutron diffraction shows K1 and K2 coexisting below TN2 | 1 | Supported | none | High |
| F-01 | ZF and LF µSR reveal fundamentally different behaviour in the two compounds | 2 | Partially Supported | Major | Medium |
| F-02 | Ba3HoRu2O9 has a multi-scale inhomogeneous magnetic state | 2 | Partially Supported | Major | Medium |
| F-03 | The inhomogeneity is driven by competing 4d–4f interactions | 2 | Unsupported | Major | Medium |
| F-04 | Ho anisotropy stabilizes distributed dynamics; Gd isotropy favours conventional order | 2 | Unsupported | Major | Medium |
| F-05 | The rare-earth ion tunes the ground state from homogeneous to inhomogeneous | 2 | Partially Supported | Major | Medium |
| F-06 | "Not reported in any d-f coupled magnetic systems" | 2 | Unsupported | Minor | Low |
| F-07 | Zorko et al. showed frustration-induced nanoscale inhomogeneity | 1 | Supported | none | High |
| F-08 | Similar magnetocaloric response of Ho, Tb and Gd | 1 | Supported | none | High |
| F-09 | Ba3HoRu2O9 is unique in its family | 1 | Supported | none | High |
| F-10 | Domains survive without fully freezing, implying intense frustration | 2 | Unsupported | Minor | Medium |
| F-11 | An atomic-level view relevant to spintronic and quantum applications | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Blundell, Spin-polarized muons in condensed matter physics, Contemp. Phys. 40, 175 (1999), arXiv:cond-mat/0207699 | full_text | confirmed |
| C-002 | Basu et al., Cooperative Ru(4d)-Ho(4f) magnetic orderings and phase coexistence in the 6H-perovskite multiferroic Ba3HoRu2O9, PRB 102, 020409 (2020) | full_text | confirmed |
| C-003 | Kushwaha et al., Origin of spin-driven ferroelectricity ... Ba3HoRu2O9, PRB 109, 224418 (2024) | full_text | confirmed |
| C-004 | Pandey et al., MEOWN, arXiv:2609.17063 (2026) | full_text | confirmed |
| C-005 | Kumar et al., Intriguing magnetocaloric effect in Ba3RRu2O9, ACS Appl. Energy Mater. (2026) | full_text | confirmed |
| C-006 | Zorko et al., Frustration-induced nanometre-scale inhomogeneity, Nat. Commun. 5, 3222 (2014) | full_text | confirmed |
| C-007 | Jeevan et al., µSR and neutron diffraction of YbRu2Ge2, PRB 84, 184405 (2011) | full_text | confirmed |
| C-008 | Doi & Hinatsu, Magnetic and calorimetric studies on Ba3LnRu2O9 (Ln = Gd, Ho–Yb), J. Mater. Chem. 12, 1792 (2002) | metadata | unverified |
| C-009 | Slichter, Principles of Magnetic Resonance, 3rd ed. (Springer, 1990) | none | unverified |
| C-010 | Hayano et al., Zero- and low-field spin relaxation studied by positive muons, PRB 20, 850 (1979) | metadata | unverified |

Phase 7 records the final status of each source in `citations.json` and `07_verification.md`.

## Appendix C: Limits of this review

- The published versions of [18], [20], [22], [37] and [41] were not opened; their arXiv versions were. The supplementary material of [18] was not read.
- [21] (publisher host unreachable), [36] and Hayano et al. 1979 were not read beyond their records; [38] and [42]–[46] were not opened.
- No supplementary material exists for the paper. The µSR data and the MEOWN code were not available, so no fit or dipolar sum could be repeated. Values were read from 300 dpi crops of the figures, with the reading uncertainties given in `00_extraction.md`.
- The estimate of static K1 fields between 10 and 46 K (I-7) scales the paper's own dipolar fields with the neutron moments. It assumes linear scaling and the paper's sites, and is uncertain by about a factor of 2.
- The ISIS frequency cutoff is used qualitatively, from C-001. No instrument-specific number was verified in this run.
