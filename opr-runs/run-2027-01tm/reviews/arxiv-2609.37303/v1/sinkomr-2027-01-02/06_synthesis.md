# Review of "Vapor-phase growth and characterization of van der Waals Bi2-xSbxTe3−ySey platelets on semiconducting MoS2"

| | |
|---|---|
| Paper | arXiv:2609.37303v1 |
| Notices on the paper | none found (arXiv page; Crossref record of the listed journal DOI). A journal version is listed (doi:10.1016/j.jcrysgro.2026.128857) and was not read |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports vapor growth of (Bi,Sb)2(Te,Se)3 (BSTS) platelets on cleaved MoS2, Raman spectra with an MoS2 contribution visible even through 246 nm, and a composition that changes with platelet thickness, with a crossover near 49 nm matched by a change in one Raman component. The growth of faceted platelets with tetradymite-like Raman bands is shown. The composition–thickness result is not established: a 20 kV electron beam reaches about 2 μm (estimate), far below 25–246 nm platelets, the tabulated compositions have 25–36 at.% cations where the formula requires 40, and Fig. 5c disagrees with Table S1 for the thinnest platelets. The claim that the MoS2 signal is seen through 246 nm is not established: at 633 nm a film of this material class that thick should pass essentially no substrate signal. A narrow band near 180 cm⁻¹ points to some MoS2 signal in some spectra, but the assignment of the other extra bands to MoS2 is not established.

**In plain language.** The authors grew tiny flat crystals on another crystal and measured them with an electron beam and a laser. The crystals are clearly there. The measurements of what they are made of are probably mixed with signal from what lies underneath, and the laser should not be able to see through the thicker crystals at all.

## 2. What the paper establishes

- A source powder with an XRD pattern matching the rhombohedral tetradymite phase and a composition close to nominal (A-01, A-02).
- A simple pumped-furnace process without organometallics or carrier gas (A-05) that gives faceted hexagonal and truncated-triangular platelets on multilayer MoS2 (A-04, B-04), so that MoS2 is reasonably called a promising platform (F-01).
- AFM thicknesses of 25–246 nm for 20 platelets, each with a Raman spectrum; all fits are shown. Mode positions are in the usual tetradymite ranges (C-01), and a weak upward A21g trend with thickness is visible (C-06). The fitted substrate-assigned bands show no thickness trend (C-09).
- An MoS2-like band near 180 cm⁻¹, sharp and strong in the 32.5 and 54.5 nm spectra, so some substrate signal is collected (part of C-04).
- Te/Se in the EDS output is higher in thin than in thick platelets (D-05); whether that is the platelets' composition is open (I-1).
- A two-component description of the Eg band with literature precedent (C-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The EDS composition trend and what is built on it (D-01, D-02, E-01)

At 20 kV the Kanaya–Okayama range in this material is about 2.2 μm (estimate from A ≈ 128 g/mol, Z ≈ 53, ρ ≈ 7.0 g/cm³; formula recalled, not checked against a source), 9 to 90 times the platelet thickness. The MoS2 below (and the glass, if the MoS2 is thin enough) must contribute, by a fraction that falls as platelets thicken. Yet Table S1 has no Mo or S and sums to 100 at.%, and no treatment of substrate lines, overlaps or standards is described. Every column has 24.9–35.7 at.% Bi+Sb; Bi2-xSbxTe3-ySey has 40. Substrate lines close in energy to Bi Mα (recalled values) could also produce the "not quantifiable" Bi below 49 nm and the rise of Bi/Sb with thickness. The paper notes added uncertainty for the thinnest platelets only. Te/Se, which falls from about 9 to 1, would not change by simple dilution and is the hardest part to dismiss, but it comes from the same unvalidated quantification. Standardless SEM-EDS is subject to large systematic errors [C-011]. The proposed composition origin of the Raman change (E-01) depends on this trend.

The trend may be real; these data cannot separate it from the measurement. Applying the same procedure to exfoliated source flakes of 25–250 nm on MoS2 would show how much of it is artefact.

#### I-2: Visibility of the substrate through thick platelets (C-05)

For the related Bi2Se3, k = 3.30 at 633 nm [C-001], so 1/α = λ/(4πk) ≈ 15 nm and the round-trip transmission exp(−2αd) is about 0.04 at 25 nm and 1×10⁻¹⁴ at 246 nm. BSTS constants will differ, but even k = 1 gives only 6×10⁻⁵ at 246 nm. The evidence for transmission is the presence of bands C, D, F at 246 nm, where the MoS2 band G is absent. G does appear in some other thick platelets (for example 143 and 180 nm), but by this estimate it cannot have come through them. The MoS2 first-order lines near 380–406 cm⁻¹ through platelets of several thicknesses, with a laser-power series, would decide.

### 3.2 Major

#### I-3: Which extra bands are MoS2 (C-04)

Bare MoS2 shows a strong band near 178 cm⁻¹ and weak ones near 124, 136 and 151 cm⁻¹ (Fig. 4). In platelet spectra the strong one ranges from dominant (32.5 and 54.5 nm, Fig. S3) to undetectable (246 nm), while the weak-band positions are prominent and move widely (F: about 134–160 cm⁻¹). The narrow 180 cm⁻¹ band is evidence of some MoS2 signal. The rest is open: platelets grown on quartz, with no MoS2, also show intensity at 120–140 and near 178 cm⁻¹ (Fig. S1f, other growth conditions); trigonal Te, with modes near 91, 120 and 140 cm⁻¹ [C-006], disorder-activated modes [C-004] and light from beside a platelet about 1.4 μm wide are other possibilities.

#### I-4: The platelets are not identified as stoichiometric BSTS (B-01, F-02)

Diffraction was done on the source only. The compositions do not fit the formula (I-1). Tetradymite-like Raman bands support a narrower statement: Sb-, Te-, Se- and, in thicker ones, Bi-containing platelets with such bands grew on MoS2. The baseline offered is morphological, not structural or compositional.

#### I-5: Fig. 5c and Table S1 do not agree (D-05, D-03)

Te/Se from Table S1 at 25, 32.5 and 35 nm is 4.95, 9.17, 7.52; Fig. 5c plots about 9.2, 7.5, 5.0. The two regimes remain with the table's values (slopes about −0.10 and −0.013 per nm), but the steady fall from 25 nm does not. At 73 nm the table gives Te/Se = 4.1, as large as in the thin platelets, and no such point is visible in Fig. 5c. The Bi/Sb rise is real in the table but inherits I-1.

#### I-6: The Raman thickness claims are stronger than the data (C-07, C-08)

"Highest sensitivity" has no defined measure; A21g has the largest scatter and fit error bars and a weak trend (R² = 0.30). The change of the low E2g component below 49 nm rests mainly on the two thinnest platelets (104.7 and 101.8 cm⁻¹); it is a weak shoulder with no stated uncertainty.

## 4. Minor and cosmetic points

- A-02: source ratios differ from nominal by up to about 15 %, far beyond the quoted errors.
- A-03: Ref. [21] (preprint version) reports more than four Raman humps, not three [C-003].
- B-02: the 4 nm end comes from AFM steps of unidentified features; the conclusion says 25–246 nm.
- B-03: 1.4 μm is the peak of the size histogram; its mean is about 1.76 ± 0.1 μm.
- D-04: the R² labels of 0.99 can be reproduced as weighted fits to the plotted points, not as unweighted fits to Table S1 (0.25–0.91); weighting and error bars are not defined, and 0.81 was not reproduced (0.58–0.76).
- E-02: the volatility explanation is untested and the cited volatility statements could not be checked (abstracts only); the conclusion's "most likely" should read as a hypothesis. Thickness is also treated as a proxy for growth time although nucleation times may differ.
- E-05: the split E2g is compatible with disorder; "pronounced" disorder is not quantified and the compositional gradients are not established.
- B-05: a nucleation sequence is inferred from one end-point sample.
- C-02: the E2g shift compares a one-component fit of the source with a multi-component fit of platelets.
- D-06, E-03, E-04: read correctly from the table or weakly suggested, but resting on I-1.
- Ref. [26] carries a ResearchGate DOI that the DOI registry does not know.
- The Table S1 title calls the platelets "epitaxial"; no orientation relation is shown.
- Substrate temperature, number of growths, meaning of error bars and EDS processing are not stated.

## 6. References

The records of 48 of the 49 references match; that of [26] does not resolve. [21], [30], [33], [43] were read as arXiv versions: [30] and [43] support their uses in part, [33] supports that bare MoS2 has second-order bands here, and [21] contradicts the "three peaks" statement. [37], [47], [22] and [38] were read as abstracts only; the statements on incongruent sublimation, relative volatility and Se-induced shifts could not be checked. The other references were checked as records only.

## 7. Methods

Sound: a simple, mostly specified growth; a single heterogeneous region chosen to reduce gradients; AFM–Raman correlation with every fit shown; source and bare-substrate spectra; a full EDS table that allows checking. Gaps: EDS quantification on a substrate (largest); no structural identification of platelets; no laser-power series or stated fit constraints; undefined error bars and fit weighting; one growth region; no data statement.

## 8. What would settle the open questions

The first two form the smallest set that addresses the Critical findings.

1. Composition by cross-section TEM-EDS, or low-kV EDS/WDS with thin-film modelling and standards, plus exfoliated source flakes on MoS2 as a thickness control.
2. MoS2 E2g1/A1g lines and bare-MoS2 spectra beside each platelet under identical settings, with a laser-power series.
3. Electron diffraction or microfocus XRD of platelets, including orientation to MoS2.
4. A corrected, consistent Fig. 5c and Table S1 with fit ranges, weights and defined error bars.
5. Repeat growths and a growth-time series, with analysis of the spent source.
6. Identification of the 4–5 nm features.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: BSTS platelets grown on MoS2 | established in part |
| C-04: MoS2 contributes to platelet spectra | established in part |
| C-05: substrate signal through 246 nm | not established |
| C-07: A21g most sensitive | established in part |
| C-08: low E2g behaviour changes at 49 nm | established in part |
| D-02: composition crossover near 49 nm | not established |
| E-01: composition origin of the Raman change | not established |
| F-01: MoS2 a promising platform | established |
| F-02: structural and compositional baseline | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Source phase R-3m | 1 | Supported | — | Medium |
| A-02 | Source composition near nominal | 1 | Partially Supported | Minor | High |
| A-03 | Earlier studies show three peaks | 1 | Contradicted | Minor | Medium |
| A-04 | MoS2 is multilayer | 1 | Supported | — | Medium |
| A-05 | Simple process, no organometallics | 1 | Supported | — | High |
| A-06 | No earlier BSTS growth on MoS2 | 2 | Supported | — | Low |
| B-01 | BSTS platelets grown on MoS2 | 2 | Partially Supported | Major | High |
| B-02 | Thickness 4–246 nm | 1 | Partially Supported | Minor | High |
| B-03 | Average size 1.4 μm | 1 | Partially Supported | Minor | Medium |
| B-04 | Hexagonal / truncated shapes | 1 | Supported | — | High |
| B-05 | Island nucleation then thickening | 2 | Unsupported | Minor | High |
| C-01 | Mode positions agree with literature | 1 | Supported | — | Medium |
| C-02 | Shifts relative to source | 2 | Partially Supported | Minor | High |
| C-03 | Two-component Eg | 1 | Supported | — | Medium |
| C-04 | MoS2 contributions in spectra | 1 | Partially Supported | Major | Medium |
| C-05 | Substrate seen through 246 nm | 3 | Unsupported | Critical | High |
| C-06 | Weak A21g thickness trend | 1 | Supported | — | Medium |
| C-07 | A21g most sensitive | 2 | Partially Supported | Major | Medium |
| C-08 | Low E2g changes at 49 nm | 2 | Partially Supported | Major | Medium |
| C-09 | Substrate bands: no thickness trend | 1 | Supported | — | High |
| D-01 | EDS gives platelet composition | 2 | Unsupported | Critical | High |
| D-02 | Composition crossover at 49 nm | 2 | Unsupported | Critical | Medium |
| D-03 | Bi/Sb linear to 2.2 | 2 | Partially Supported | Major | High |
| D-04 | R² of fits | 2 | Partially Supported | Minor | Medium |
| D-05 | Te/Se two regimes | 2 | Partially Supported | Major | Medium |
| D-06 | Bi/Sb near 1 at 120–157 nm | 1 | Partially Supported | Minor | High |
| E-01 | Composition origin of Raman change | 2 | Unsupported | Critical | Medium |
| E-02 | Volatility explains gradients | 2 | Unsupported | Minor | Medium |
| E-03 | Growth-regime transition | 2 | Unsupported | Minor | High |
| E-04 | A21g red shift with less Se | 1 | Partially Supported | Minor | Medium |
| E-05 | Disorder evidenced by extra features | 2 | Partially Supported | Minor | Medium |
| F-01 | MoS2 a promising platform | 1 | Supported | — | Medium |
| F-02 | Structural and compositional baseline | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | G. A. Ermolaev et al., Broadband Optical Properties of Bi2Se3, Nanomaterials 13, 1460 (2023) | full_text | confirmed |
| C-002 | T. Livneh and J. E. Spanier, A comprehensive multiphonon spectral analysis in MoS2, 2D Materials 2, 035003 (2015) | full_text | confirmed |
| C-003 | N. H. Tu et al., Van der Waals epitaxial growth of topological insulator Bi2-xSbxTe3-ySey ultrathin nanoplate on electrically insulating fluorophlogopite mica, Appl. Phys. Lett. 105, 063104 (2014) | full_text | confirmed |
| C-004 | R. German et al., Phonon mode calculations and Raman spectroscopy of the bulk-insulating topological insulator BiSbTeSe2, Physical Review Materials 3, 054204 (2019) | full_text | confirmed |
| C-005 | D. Sharma et al., Raman spectroscopy of Bi2Se3-xTex (x = 0-3) topological insulator crystals, Physica B 600, 412492 (2021) | full_text | confirmed |
| C-006 | F. J. Manjon et al., Anomalous Raman modes in tellurides, Journal of Materials Chemistry C (2021) | full_text | confirmed |
| C-007 | E. Kahn et al., Selective Synthesis of Bi2Te3/WS2 Heterostructures with Strong Interlayer Coupling, ACS Applied Materials & Interfaces (2020) | abstract | confirmed |
| C-008 | H. Noro et al., The thermoelectric properties and crystallography of Bi-Sb-Te-Se thin films grown by ion beam sputtering, Journal of Applied Physics 73, 1252 (1993) | abstract | confirmed |
| C-009 | N. Abdelrahman et al., Controlled growth of 3D topological insulator BiSb(Te1-ySey)3 nanocrystals via chemical vapor transport, Journal of Materials Chemistry C 12, 18416 (2024) | abstract | confirmed |
| C-010 | M. M. Hammo et al., Tunable chemical vapor transport growth of 2D Bi2Te3/MoS2 van der Waals heterostructures, Nanoscale 18, 16622 (2026) | abstract | confirmed |
| C-011 | D. E. Newbury and N. W. M. Ritchie, Is Scanning Electron Microscopy/Energy Dispersive X-ray Spectrometry (SEM/EDS) Quantitative?, Scanning (2012) | abstract | confirmed |
| C-012 | J. Zhang et al., Raman Spectroscopy of Few-Quintuple Layer Topological Insulator Bi2Se3 Nanoplatelets, Nano Letters 11, 2407 (2011) | abstract | confirmed |

## Appendix C: Limits of this review

- The journal version was not read; some findings may have been changed there.
- References on the reading list [21], [30], [33], [43] were read as arXiv versions; [22], [31], [37], [38], [47] as abstracts. The finding on A-03 rests on a preprint. Other references were not opened.
- The optical constants are for CVD Bi2Se3, not BSTS.
- The electron-range formula and X-ray line energies are recalled, not checked against an opened source.
- Values read from figures (Figs. 2b, 5a, 5c) carry the stated reading uncertainties; raw spectra were not available.
- The scientific judgements have not been checked by a person.
