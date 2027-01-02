# Review of "Large Anomalous Hall Response with Pronounced Thickness Dependence in EuTi3Bi4"

| | |
|---|---|
| Paper | arXiv:2612.20417, v1 |
| Notices on the paper | none found (arXiv abstract page, read in this run) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Hall, resistivity and magnetization measurements on EuTi3Bi4 samples from micrometres to hundreds of micrometres thick, and reads them as a large intrinsic anomalous Hall effect carried by a surface channel and unrelated to magnetization. The measurements show that the nominal conductivities and the total Hall angle rise strongly as the samples get thinner. They do not show an anomalous, intrinsic or surface effect. The most important reason is that the surface model, with the paper's own numbers, requires a negative bulk conductivity and a surface Hall sheet conductance near 10⁷ e²/h. No ordinary Hall contribution is removed anywhere, so the total Hall signal is treated as anomalous.

**In plain language.** Thinner pieces of this metal appear to conduct much better and deflect current more in a magnetic field than thick ones. The paper says this happens at the surface and is of an unusual kind. The numbers do not allow that surface explanation, and the usual, ordinary causes have not been ruled out.

## 2. What the paper establishes

- A-01 to A-04: the crystals have the expected structure and composition and are metallic with an anomaly near 11 K.
- B-02, B-07: the nominal σxy at 8 T rises monotonically on thinning, from 0.0005 to 0.6 µΩ⁻¹cm⁻¹, at all temperatures measured.
- B-03, B-04, B-09: the total Hall angle reaches about 0.4 in the flakes, at least eight times that of the thickest crystals.
- C-01: the nominal σxx scales approximately as 1/t over 6.5-580 µm.
- D-01, D-03, D-04, D-05: the transition temperature does not change with thickness; all pieces approach a similar moment; the total σxy at 20 K is not proportional to the magnetization.
- E-01, E-02, E-04: the calculated intrinsic bulk value near the Fermi level is small, far below the measured total.
- G-02: the cited even-odd dependence in MnBi2Te4.

Done well: the Hall symmetrization and tensor inversion are stated explicitly, all field sweeps for the five-thickness series are shown, the logarithmic view of the scaling is included, the k-mesh dependence of the calculation is shown, and the paper says that its slab calculation does not explain the data.

## 3. Main problems

### 3.1 Critical

#### I-1: The surface channel does not follow from the data (C-03, C-04, C-05, E-03)

With σs_xx = 9.4 and σs_xy = 3.9 µΩ⁻¹cm⁻¹·µm (Fig. 2c, 1.8 K), the surface sheet conductances are 940 S and 390 S, that is 2.4×10⁷ and 1.0×10⁷ e²/h. This is the conduction of the whole flake, not of surface states. A fixed non-negative bulk plus surface term also cannot let σxx·t fall with t, yet it falls from about 9.6 to 6.0. Reading the term as a near-surface layer does not help: 940 S in 1 µm needs a resistivity about 400 times below that of the 370-µm crystal. The same fit gives σbulk = σ(580 µm) − σs/580 = 0.0104 − 0.0162 = −0.0058 µΩ⁻¹cm⁻¹ for σxx, which is impossible, and −0.0062 for σxy (Eq. S3; Figs. S5e, S6e). So the 580-µm sample is not a bulk reference within the model. The calculated bulk intrinsic value being small (Fig. 4c) does not locate the signal at the surface.

The data instead show a measured resistance that depends little on thickness. Hypotheses, none tested here: current confined to a layer of fixed depth under top contacts in an anisotropic or delaminated crystal; a geometry or thickness error; flakes that differ from crystals in quality or exposure. Any of the first two scales σxx and σxy together; the fall of tan θH from 0.42 to 0.05 shows that something else also differs between samples. Fig. 1a, about 100 times less resistive than the 370-µm crystal of Fig. S2a and than Ref. [17] [C-001], points to the same question. A single crystal thinned in steps with full-thickness contacts would separate these: a surface channel predicts conductance linear in t with a positive intercept of fixed size.

![Measured conductivities against thickness with the paper's fit](figures/scaling.png)

*Log-log view. The surface term alone (dashed) lies above the measured 580-µm points, so the model needs a negative bulk term. Right: the fit misses the 280-µm Hall point by a factor of 2.3. Redrawn by the reviewer from values read from Figs. S5, S7a, S7c and 2c of Chen et al., arXiv:2612.20417v1; not a reproduction of a figure.*

#### I-2: The origin is not shown to be intrinsic or unconventional (B-05, D-07)

The thin-flake σxy is 6×10⁵ Ω⁻¹cm⁻¹ at σxx ≈ 1.5×10⁶ Ω⁻¹cm⁻¹. That is about 1000 times the intrinsic scale e²/(h a) and more than 1000 times the paper's calculated value near E_F. At this conductivity skew scattering and the ordinary Hall effect dominate [C-002]. A Hall angle of 0.42 at 8 T needs only a mobility near 530 cm²/(V·s) from the Lorentz force. A mismatch between total σxy and M is expected from the ordinary Hall effect alone, so it does not indicate a new mechanism.

### 3.2 Major

#### I-3: Total Hall signal treated as anomalous (B-01, B-06, D-06)

No ordinary term is fitted or subtracted. The statement that the profile rules out Drude multiband transport has no fit behind it, and the 12-µm and 280-µm curves have the broad maximum the text says is absent. An earlier study of the same compound reports only ordinary Hall effect below the ordering temperature, fitted with one band below 20 K and two above [C-001]. 'Bears no relation to magnetization' is shown only for the total signal, on two specimens, and the text itself finds correspondence at 2 K.

#### I-4: The 1/t law for σxy holds only for the thinner samples (C-02)

σxy·t falls from 4.0 to 0.30 across the series; the local exponent goes from about −1.1 to −2.5. The linear plot of Fig. 2b cannot show this.

#### I-5: Thickness dependence of the magnetization is not secured (D-02)

The curves fall into two groups (8-57 µm and 110-370 µm), one piece per thickness, and the Curie-Weiss fits of the thinnest pieces need χ0 down to −0.03 emu/mol, about 100 times the expected core diamagnetism (reviewer's recollection, not verified). A background, mass or orientation problem is not excluded.

#### I-6: Significance as a platform for intrinsic and surface transport (F-01)

What stands is a strongly thickness-dependent total Hall response. 'Intrinsic' and 'surface' rest on I-1 and I-2.

## 4. Minor and cosmetic points

- B-08: σxx changes by 20-37% with field at low temperature in several samples, not 'weakly' (only a few per cent at 580 µm).
- C-06: the first-observation statement cannot be judged.
- D-08: the legend of Fig. S11e is permuted (red is H75, green H50, blue H25).
- D-09: moments agree with Eu2+, but the thin-piece χ0 is unphysical.
- G-01: Ref. [15], read as a preprint, puts the crossover below 4 nm, not 'a few hundred nanometers'.
- Fig. 1(a), inset: the photograph appears to be the same image as the sample photograph in Fig. 1(b) of Ref. [17] [C-001] (same outline, surface marks and grid lines; arXiv v2 compared, published version not opened). The paper gives no source and presents it as showing the morphology of the EuTi3Bi4 crystals. Its origin should be stated and, if it is not of these crystals, the image replaced. No verdict rests on it.

![The two sample photographs side by side](figures/fig1a_inset.png)

*Left: inset of Fig. 1(a), Chen et al., arXiv:2612.20417v1. Right: inset of Fig. 1(b), Shu et al., arXiv:2501.02743v2. Both cropped and enlarged by the reviewer for comparison.*

- Not registered as claims: Fig. S9d is labelled 'Out-of-plane' for H∥a; Fig. S13 axis labels mix σxy(7 T) and σxy(8 T); Tm is quoted as 11, 10.9 and 10.7 K.

## 6. References

Ref. [17] supports the background it is cited for, but its transport results (conventional Hall effect below the ordering temperature) are not discussed. Ref. [2] supports general background only. Ref. [16] supports its sentence; Ref. [15] in part (preprint). Ref. [21] is consistent with the structural and basic magnetic statements. Ref. [13], a thermal Hall study of insulating MnPS3, is a loose background citation. Ref. [8] carries a correction notice; no claim depends on it. Ref. [18] was not checked.

## 7. Methods

Sound: Hall antisymmetrization and inversion; the Tm determination; the stated FM reference and k-mesh comparison in the calculation. Gaps: no sample dimensions, raw resistances or current-path check; no ordinary Hall separation; a constrained fit with no physical check; one piece per thickness in magnetometry with an unexplained background term; data only on request.

## 8. What would settle the open questions

The first three are the smallest set that would resolve the Critical findings.

1. Publish dimensions, contact geometry and raw Rxx, Rxy for every sample, including that of Fig. 1a.
2. Thin one crystal in steps (or FIB-define bars with full-thickness contacts) and follow conductance against t.
3. Fit ordinary multiband plus M-linked Hall terms for each sample, to higher field if possible.
4. Refit the scaling with a free, non-negative bulk term on logarithmic residuals, with several samples per thickness.
5. Repeat magnetometry with weighed pieces, measured backgrounds and checked orientation, and measure M on the transport specimens.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: pronounced, thickness-sensitive anomalous Hall response | established in part |
| B-02: σxy enhanced on thinning | established |
| B-03: Hall angle near 0.42 | established |
| B-04: order of magnitude above bulk | established |
| B-05: intrinsic Berry curvature origin | contradicted |
| C-01: 1/t in σxx | established |
| C-02: 1/t in σxy | established in part |
| C-03: substantial surface channel | contradicted |
| D-01: Tm unchanged | established |
| D-02: field scale evolves with thickness | established in part |
| D-06: AHE unrelated to magnetization | established in part |
| D-07: unconventional origin | not established |
| E-02: calculated bulk value much smaller | established |
| E-03: surface-derived mechanism | not established |
| F-01: platform for intrinsic and surface transport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | space group | 1 | Supported | none | High |
| A-02 | Laue and orientation | 1 | Supported | none | Medium |
| A-03 | EDX composition | 1 | Supported | none | Medium |
| A-04 | metallic resistivity | 1 | Supported | none | High |
| B-01 | pronounced anomalous Hall response depending on thickness | 2 | Partially Supported | Major | High |
| B-02 | σxy rises as thickness falls | 2 | Supported | none | Medium |
| B-03 | Hall angle 0.42 | 2 | Supported | none | Medium |
| B-04 | order of magnitude above bulk | 2 | Supported | none | Medium |
| B-05 | intrinsic Berry curvature origin | 3 | Contradicted | Critical | High |
| B-06 | profile rules out Drude multiband response | 2 | Unsupported | Major | High |
| B-07 | σxy at 8 T larger in thinner samples | 1 | Supported | none | High |
| B-08 | weak field dependence of σxx | 1 | Partially Supported | Minor | High |
| B-09 | flake Hall angle 0.38 near 5 K | 1 | Supported | none | High |
| C-01 | 1/t dependence of σxx | 2 | Supported | none | Medium |
| C-02 | 1/t dependence of σxy | 2 | Partially Supported | Major | High |
| C-03 | substantial surface transport channel | 3 | Contradicted | Critical | High |
| C-04 | 580-µm sample as bulk-dominated reference | 2 | Contradicted | Major | High |
| C-05 | surface conductivities from the slopes | 2 | Unsupported | Major | High |
| C-06 | first 1/t observation in a kagome metal | 2 | Cannot Evaluate | Minor | Low |
| D-01 | Tm nearly unchanged | 2 | Supported | none | High |
| D-02 | field scale evolves strongly with thickness | 2 | Partially Supported | Major | Medium |
| D-03 | high-field moment near expectation | 1 | Supported | none | High |
| D-04 | similar shapes at low temperature | 1 | Supported | none | Medium |
| D-05 | no simple proportionality between σxy and M | 2 | Supported | none | Medium |
| D-06 | anomalous Hall effect bears no relation to magnetization | 3 | Partially Supported | Major | High |
| D-07 | unconventional origin | 3 | Unsupported | Critical | High |
| D-08 | labels of H25, H50, H75 | 1 | Contradicted | Cosmetic | High |
| D-09 | effective moments near Eu2+ value | 1 | Partially Supported | Minor | Medium |
| E-01 | finite calculated bulk AHC | 1 | Supported | none | Medium |
| E-02 | calculated bulk value much smaller than measured | 2 | Supported | none | High |
| E-03 | surface-derived mechanism | 3 | Unsupported | Critical | High |
| E-04 | surface-weighted states in slab calculation | 1 | Supported | none | Medium |
| F-01 | platform for intrinsic and surface Hall transport | 3 | Partially Supported | Major | High |
| G-01 | Fe3GeTe2 thickness crossover | 1 | Partially Supported | Minor | Medium |
| G-02 | MnBi2Te4 even-odd dependence | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shu et al., PRB 111, 155103 (read as arXiv v2) | full_text | corrected |
| C-002 | Nagaosa et al., RMP 82, 1539 (read as arXiv v1) | full_text | confirmed |
| C-003 | Fei et al., Nat. Mater. 17, 778 (read as arXiv v1) | abstract | confirmed |
| C-004 | Zhao et al., Nano Lett. 21, 7691 (read as arXiv v1) | abstract | confirmed |
| C-005 | Ortiz et al., Chem. Mater. 35, 9756 (read as arXiv v2) | full_text | confirmed |
| C-006 | Bain and Berry, J. Chem. Educ. 85, 532 | metadata | unverified |

## Appendix C: Limits of this review

- All opened sources were preprints; published versions were not opened.
- The size of core diamagnetism used in D-09 and I-5 is recollection; C-006 was not opened.
- Plot values were read by eye from renders (about 2-10%).
- Raw data, sample dimensions and contact geometry are not available, so the cause of the thickness dependence cannot be determined.
- The novelty statement (C-06) was checked only by a brief web search.
