# Review of "Tuning Carrier Type and Density in Highly Conductive and Infrared-Transparent (Bi1-xSbx)2Te3 films"

| | |
|---|---|
| Paper | arXiv:2512.16064v1 (journal version: ACS Appl. Electron. Mater., doi:10.1021/acsaelm.5c02020, not read) |
| Notices on the paper | none found on arXiv or in the Crossref record; publisher page not readable |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows 20 nm (Bi1-xSbx)2Te3 films at six compositions on BaF2 and reports transport, one ARPES spectrum and infrared transmission. The central measurements hold: conductivity and Hall sign tune as expected from n-type to p-type, and the Sb2Te3 film combines about 960 S/cm at 300 K with 92.3 % transmittance (relative to bare substrate) over 8-13 um, the highest figure of merit in the series. What is not established is why. The optical dielectric constant, named as one of the two keys, is not measured, and the reviewer's estimate shows that the higher mobility alone could produce a contrast with Bi2Te3 as large as the one observed. Two of the four literature figures of merit used for comparison are about 2.3-2.7 times lower than in the cited paper's main figure, and the closing proposal of MnSb2Te4 as an "ideal" material has no data behind it.

**In plain language.** The authors made very thin films that conduct electricity and let heat-band infrared light through, and the best one (antimony telluride) does both reasonably well. The measurements look consistent. The explanation for why that film is best has not been tested, and the advantage over earlier materials is smaller than stated.

## 2. What the paper establishes

- Oriented films across the series (A-02 in part: c-axis peaks for every composition).
- Carrier density and conductivity tune strongly with Sb content (B-01), with an n- to p-type sign change between x = 0.62 and 0.81 (B-02).
- Sb2Te3 conducts at about 960 S/cm (300 K) and 2045 S/cm (2 K) (B-03), with mobility about 389 and 624 cm²/Vs (C-05). The densities and mobilities in Fig. 3 recompute from the raw Hall and conductivity data (C-01), and the mobility accounts for Sb2Te3's conductivity (C-07). The metallic end members (B-05) and the literature trend for mobility near neutrality (C-02) are correct.
- The Sb2Te3 film transmits 92.3 % relative to BaF2 (E-02); doping changes conductance far more than transmittance (E-04); density alone does not order the transmittance (E-06); the MnTe film transmits most (E-10).
- The figure of merit of Sb2Te3 recomputes to 2.4×10^-2 Ω^-1 and is the highest in the series, Bi2Te3 second, x = 0.62 lowest (F-01, F-03, F-04).
- Sb2Te3 is a reasonable candidate infrared transparent conductor (G-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The role of the optical dielectric constant is not tested (E-07, G-02)

εopt is not measured or fitted for any film; it is inferred because carrier density does not explain the transmittance. The one cited value comes from ref. 16's compilation (about 44 for Sb2Te3, 33 for Bi2Te3) [C-001], while a compilation of far-infrared fits gives ε∞ = 51 and 85, the opposite order [C-008]. Mobility, and so scattering time, differs fivefold between the two films at 300 K. In a thin-film Drude estimate with identical m* and ε∞ (05_methods, Topic 4; calculation with assumed inputs, not a fit), that alone places Sb2Te3 13-21 points above Bi2Te3 for m* = 0.07-0.15 and ε∞ ≤ 50 (observed 8.8, so the model overshoots). The contrast vanishes for m* ≈ 0.4, and the same model does not reproduce the ordering of the intermediate films, so it shows an untested alternative, not a replacement explanation. The supportable statement is that the highest-mobility film also has the best conductivity and transmittance. Fitting each spectrum (ε∞, plasma frequency, scattering rate) would settle it.

#### I-2: Transmittance is not shown to be controlled by carrier density (E-03)

From x = 0 to 0.26 both density and transmittance fall; x = 0.81 has less carrier density than x = 1 and 8 points less transmittance (Figs. 3b, 4b). Transmittance does change with composition (79-92 %), but m*, τ, ε∞, thickness (20 ± 2 nm) and surface state may all change too, and there is one film per composition with no uncertainty. The paper itself says density is not the only factor; the sentence that transmittance "can be tuned by carrier density" should be narrowed to tuning with composition.

## 4. Minor and cosmetic points

- Two of the four literature figures of merit disagree with the cited source (F-02). The paper gives 5.35×10^-3 (Bi2Se2.4) and 5.41×10^-3 (Bi2Se1.8Te0.7); ref. 16's Fig. 5c shows about 12.2×10^-3 and 14.8×10^-3 [C-001]. Sb2Te3's 2.35×10^-2 stays highest on the paper's definition, by about 1.6 times rather than 2.5 times over the best earlier value. Bands (8-13 vs 8-12 um), substrates and possibly transmittance definitions differ; with the absolute stack transmittance Sb2Te3 would give about 1.2×10^-2. Ref. 16's supplement was not opened.
- MnSb2Te4 as an "ideal" material has no sample or calculation behind it (G-03). Published crystals carry about 5×10^20 holes cm^-3 [C-009], roughly 30 times the density of the Sb2Te3 film. "A candidate worth measuring" is what the paper supports.
- (009) is not forbidden in Bi2Te3; it is weak by near-cancellation (A-03). Not all (00 3l) peaks are in range or visible (A-02).
- Eq. 1 has its square root on the wrong side of the fraction, and λp scales as sqrt(m*ε/n) (G-04).
- Ref. 23, cited for "surface states guarantee a high mobility", reports the opposite for the guarantee (G-05).
- x = 0.62 is still n-type; neutrality lies between 0.62 and 0.81 (B-06). Agreement with refs. 24 and 28 is qualitative: their neutrality compositions differ (B-10).
- The x = 1 cusp is at the noise level (B-07); WAL alone does not identify surface states (B-08); linear Hall traces to 1 T do not show a single carrier type (B-09); the x = 0.45 mobility explanation is untested (C-04); "generally increases" has exceptions at 2 K (C-03).
- ARPES: one unfitted cut on a TiN substrate (D-01, D-02).
- T_film/T_substrate is a relative transmittance (about 85.6 % for the Sb2Te3 stack); say so in the abstract (E-01).
- The 300 K conductivity does not exceed the 1000 S/cm requirement quoted by ref. 16 (B-04).
- The 0.45/0.62 pair is also an exception to the stated trade-off; "x = 0.25" should read 0.26 (E-05).
- εopt literature value is definition-dependent (E-08).
- Not checkable from what was available: XPS compositions (A-01), ref. 16 mobilities (C-06), the InHfO comparison (E-09), MnTe and Bi4Te3 conduction (E-11).
- Wording: 8-13 um is usually called long-wave, not far, infrared; "J. Phys. Appl. Phys." in ref. 24 should be J. Phys. D: Appl. Phys.
- The σ(T) curve of Bi2Te3 has an unexplained step near 200 K.

![Figure-of-merit bar chart from Hu et al.](figures/ref16_fig5c.png)

*What to look at (F-02): the Bi2Se2.4 and Bi2Se1.8Te0.7 bars stand above 1.0×10^-2, not near 5×10^-3. From Fig. 5c of Hu et al., doi:10.1038/s41377-023-01139-w; CC BY 4.0; cropped.*

## 6. References

Refs. 16, 28, 24, 23, 33 and 21 were read (all but 16 as arXiv versions). Ref. 16 supports the design idea, the εopt ordering and two FOM values, not the other two. Refs. 28 and 24 support the trends but place neutrality elsewhere. Ref. 23 contradicts the "guarantee" it is cited for. Ref. 33 supports a surface-state WAL only with a tilted-field test not done here. Ref. 35 could not be read. The other references resolved to matching records with no notices found; their content was not checked.

## 7. Methods

Growth and XRD establish oriented films; composition and per-film thickness rest on material not available. The transport data are internally consistent, with single-band analysis and no replicates. ARPES is qualitative. The relative transmission measurement ranks films adequately but no optical model supports the assigned causes. The figure of merit recomputes; benchmarking needs correction and like-for-like conditions. No data availability statement, uncertainties or sample counts are given.

## 8. What would settle the open questions

1. (Most decisive) Drude-Lorentz or ellipsometry fits for every film, with the substrate measured: ε∞, plasma frequency, τ (I-1, I-2).
2. Replicate films with per-film thickness and uncertainties on σ, n, µ, T (I-2).
3. Correct the ref. 16 values and tabulate band, thickness and T definition (F-02).
4. Transmission and transport of an MnSb2Te4 film (G-03).
5. High-field Hall with two-carrier fits; compositions between x = 0.62 and 0.81.

There are no Critical findings; items 1-2 cover the Major findings, items 3-5 Minor ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: density and conductance tuned | established |
| B-02: n to p with Sb content | established |
| B-03: Sb2Te3 conductivity | established |
| C-05: Sb2Te3 mobility | established |
| E-02: Sb2Te3 transmittance 92.3 % (relative) | established |
| E-03: transmittance tuned by carrier density | established in part |
| E-04: conductance more tunable than transmittance | established |
| G-01: Sb2Te3 a promising transparent conductor | established |
| G-02: mobility and εopt are the key | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition by XPS | 1 | Cannot Evaluate | Minor | High |
| A-02 | (00 3l) peaks all visible | 1 | Partially Supported | Minor | High |
| A-03 | (009) called forbidden | 1 | Contradicted | Minor | High |
| A-04 | Triangular terraces and quality | 1 | Partially Supported | Minor | Medium |
| B-01 | Carrier density and conductance tuned | 1 | Supported |  | High |
| B-02 | n- to p-type crossover | 1 | Supported |  | High |
| B-03 | Sb2Te3 conductivity | 2 | Supported |  | High |
| B-04 | Exceeds application requirement | 2 | Partially Supported | Minor | Medium |
| B-05 | Metallic end members | 1 | Supported |  | High |
| B-06 | x = 0.62 as CNP | 1 | Partially Supported | Minor | High |
| B-07 | Cusp in all samples | 1 | Partially Supported | Minor | High |
| B-08 | WAL and surface states | 2 | Partially Supported | Minor | High |
| B-09 | Single carrier type | 1 | Unsupported | Minor | High |
| B-10 | Agreement with previous reports | 1 | Partially Supported | Minor | High |
| C-01 | Minimum carrier densities | 1 | Supported |  | Medium |
| C-02 | Mobility extremum in literature | 1 | Supported |  | High |
| C-03 | Mobility rises with x | 1 | Partially Supported | Minor | High |
| C-04 | Cause of x = 0.45 mobility | 2 | Unsupported | Minor | Medium |
| C-05 | Sb2Te3 mobility | 2 | Supported |  | Medium |
| C-06 | Mobility above earlier materials | 2 | Cannot Evaluate | Minor | Medium |
| C-07 | Mobility explains conductance | 1 | Supported |  | High |
| D-01 | Dirac surface state | 2 | Partially Supported | Minor | Medium |
| D-02 | Dirac point and neutrality | 2 | Partially Supported | Minor | Medium |
| E-01 | Substrate normalisation | 1 | Partially Supported | Minor | High |
| E-02 | Sb2Te3 transmittance 92.3 % | 2 | Supported |  | Medium |
| E-03 | Transmittance tuned by carrier density | 2 | Partially Supported | Major | High |
| E-04 | Conductance more tunable than transmittance | 1 | Supported |  | High |
| E-05 | Only end members break the trade-off | 1 | Partially Supported | Minor | High |
| E-06 | Density not the only factor | 1 | Supported |  | High |
| E-07 | εopt explains transmittance | 2 | Unsupported | Major | High |
| E-08 | Literature εopt of Sb2Te3 | 1 | Partially Supported | Minor | Medium |
| E-09 | Above InHfO | 1 | Cannot Evaluate | Minor | High |
| E-10 | MnTe transmits most | 1 | Supported |  | High |
| E-11 | MnTe and Bi4Te3 conduction | 1 | Cannot Evaluate | Minor | High |
| F-01 | Sb2Te3 FOM highest in series | 2 | Supported |  | High |
| F-02 | Literature FOM values | 2 | Contradicted | Minor | Medium |
| F-03 | Bi2Te3 second | 1 | Supported |  | High |
| F-04 | x = 0.62 lowest FOM | 1 | Supported |  | High |
| G-01 | Sb2Te3 as transparent conductor | 2 | Supported |  | Medium |
| G-02 | Mobility and εopt are key | 2 | Partially Supported | Major | High |
| G-03 | MnSb2Te4 proposed as ideal | 3 | Unsupported | Minor | High |
| G-04 | Eq. 1 and λp scaling | 1 | Contradicted | Minor | High |
| G-05 | Surface states guarantee mobility | 2 | Contradicted | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | C. Hu et al., Far-infrared transparent conductors, Light: Science & Applications 12, 98 (2023) | full_text | confirmed |
| C-002 | J. Zhang et al., Band structure engineering in (Bi1-xSbx)2Te3 ternary topological insulators, Nature Communications 2, 574 (2011) | full_text | confirmed |
| C-003 | X. Yao et al., Suppressing carrier density in (BixSb1-x)2Te3 films using Cr2O3 interfacial layers, Journal of Physics D: Applied Physics 54, 504007 (2021) | full_text | confirmed |
| C-004 | N. P. Butch et al., Strong surface scattering in ultrahigh-mobility Bi2Se3 topological insulator crystals, Physical Review B 81, 241301 (2010) | full_text | confirmed |
| C-005 | R. Bi et al., Visible and infrared transparent conductive films with passive cooling capabilities, Infrared Physics & Technology 132, 104765 (2023) | metadata | unverified |
| C-006 | H.-T. He et al., Impurity effect on weak antilocalization in the topological insulator Bi2Te3, Physical Review Letters 106, 166805 (2011) | full_text | confirmed |
| C-007 | J. Xiong et al., High-field Shubnikov-de Haas oscillations in the topological insulator Bi2Te2Se, Physical Review B 86, 045314 (2012) | full_text | confirmed |
| C-008 | Y. Deshko, L. Krusin-Elbaum, V. Menon, A. Khanikaev, J. Trevino, Propagation of Surface Plasmon Polaritons in Thin Films of Topological Insulators, arXiv:1601.05026 (2016) | full_text | confirmed |
| C-009 | J.-Q. Yan et al., Evolution of structural, magnetic and transport properties in MnBi2-xSbxTe4, arXiv:1905.00400 (2019) | full_text | confirmed |

## Appendix C: Limits of this review

- The paper's supporting information (XPS, AFM of all films) was not available; the journal version was not read.
- Ref. 16's supplement was not opened; ref. 35 was not read. Refs. 28, 24, 23, 33, 21 were read as arXiv versions.
- The original fits behind the ε∞ values in C-008 were not opened.
- Ref. 16's main text does not state how its transmittance is normalised, so the figure-of-merit ranking is not established like for like.
- Values read from plots carry the stated reading uncertainties; the optical estimate rests on assumed m*, ε∞ and substrate index and neglects interband and phonon absorption.
- Literature coverage was targeted, not exhaustive.
