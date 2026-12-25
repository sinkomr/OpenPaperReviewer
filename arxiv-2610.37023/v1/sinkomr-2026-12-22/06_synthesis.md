# Review of "Prussian blue and Prussian white thin-film electrodes: Single-step electrodeposition for anode and cathode applications"

| | |
|---|---|
| Paper | arXiv:2610.37023v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows Prussian blue / Prussian white films at seven potentials and reports how composition, redox state, morphology and local structure change. A clear two-regime change between +0.3 and +0.2 V (vs SCE) is established by Raman, SEM-EDS, STEM-EDS and the archived XPS data. The abstract's surface K/Fe range, however, is contradicted by the paper's own text and ancillary data: at +0.3 and +0.4 V K/Fe is 0.59 and 0.26, not 1.25 and 1.18. This also reverses two conclusions drawn about XPS in Sec. 3.4. Two further problems matter: the stated 1.75 µm thickness is several times what 10 mC can deposit, and the reported Fe 2p fits do not show the nominally PW film to be more reduced. No electrochemical function of the films is tested.

**In plain language.** The films made at low voltage really do contain more potassium and look chemically reduced compared with those made at higher voltage. But one key table, and the sentence in the summary built on it, do not match the measurements the authors supply. The stated amount of electricity is also too small to make a film as thick as the one reported. The title's battery uses have not been tested.

## 2. What the paper establishes

- A K-richer, more reduced regime at ≤+0.2 V and a K-poorer regime at ≥+0.3 V (E-01, B-01, B-04, C-01).
- SEM morphology changes nonmonotonically, with larger crystals at +0.3 V and finer, cracked film at +0.4 V (A-05, E-02).
- The two examined cross-sections are continuous on Au, locally cubic, with uniform Fe and N (D-02, D-03, D-04); the line-profile thicknesses match the text where profiled (A-04, in part).
- Local lattice parameters of the two films cannot be told apart (D-01).
- STEM-EDS K fractions of 34 % and 46 % for the two lamellae, with lateral K variation in the PB-like one (D-05, D-06). The ratio-only treatment, the dose discussion and the stated meaning of the scatter are sound.
- Surface ratios above K/Fe = 1 need an explanation other than the ideal formula (B-06).
- Checked literature values for lattice parameters, C-AFM and memristor benchmarks are reported correctly (D-10, E-07, E-08).

## 3. Main problems

### 3.1 Critical

#### I-1: Surface K/Fe values at high potential do not follow from the data (B-03, B-05, D-07, D-08)

Table 1 and the abstract give K/Fe 1.13–1.32 (53–57 % K) across the series, with four analyses per potential. The ancillary file holds 13 analyses: four at −0.20 and −0.10 V and one at each other potential. It reproduces Table 1 at the first two potentials and reproduces its N/Fe, C/Fe and O/Fe at the other five, but the K columns there differ. From the data, +0.30 V has K 3.5 and Fe 5.9 at.% (K/Fe 0.593, 37 %), and +0.40 V has 1.2 and 4.6 (0.261, 21 %). The text of Sec. 3.2 states these same values. Section 3.4 uses the tabulated 55.5 % to argue that XPS surface K does not represent the PB-like interior and does not separate the two films; with 37.2 % the XPS and STEM values nearly agree (37 vs 34 %) and XPS separates the films more strongly (37 vs 57 %). The supplement calls the export earlier than the updated means, but no updated analyses are supplied, and Table 1's N/Fe, C/Fe and O/Fe at +0.30 V equal the single archived analysis exactly. Resolution: correct Table 1, the abstract and Sec. 3.4, or supply the analyses behind them.

### 3.2 Major

#### I-2: The deposition charge cannot account for the PB-like film (A-01)

10 mC on 0.5 cm² gives at most about 0.34–0.46 µm at full efficiency (calculation: h = (Q/A)·V_m/F, a = 10.31 Å, one electron per hexacyanoferrate). The stated thickness is 1.75 ± 0.50 µm (Fig. 8c about 1.7 µm). Fig. 6 shows thinner views, down to about 0.5 µm (Fig. 6c), so the film is very uneven and its mean thickness is not known; that view is comparable to the limit, so the size of the excess depends on the unmeasured mean. A same-bath study [C-001] reports 1.0 µm at five times the charge. The area-averaged thickness, charge, area, sample identity or growth mechanism needs to be settled; "common growth charge" comparisons depend on it. This does not remove the composition results.

#### I-3: The Fe 2p fits do not show a more reduced PW-like film (C-02)

Areas digitized from Fig. 4 (about ±15 %) give Fe(III) fractions of 0.33 (2p3/2) and 0.52 (2p1/2) at 0.0 V, against 0.08–0.24 and 0.19–0.35 at +0.3 V. The fits are unvalidated and photoreduction or air oxidation are possible, so this is not evidence that the PW-like film is less reduced; it shows that XPS does not support the opposite. The reduced-state assignment rests on Raman.

#### I-4: Crystal-structure correlation is not shown (E-03)

Only two potentials were examined and their lattice parameters overlap. The conclusion should be narrowed to "both are locally cubic".

#### I-5: The title's application claim exceeds the data (E-05)

The title names anode and cathode applications, but no electrochemical measurement of the films is shown. The abstract, Sec. 4 and Sec. 5 word applications as opportunities needing validation, which is what the data support; the title does not.

## 4. Minor and cosmetic points

- Sec. 4.2's statement that the method overcomes reproducibility and scalability bottlenecks and is indispensable has no replicate, scale-up or sensor data behind it (E-06).
- The stated PB-like thickness of 1.75 ± 0.50 µm does not cover Fig. 6c, about 0.5 µm (A-04).
- Table 1 states n = 4 at every potential, but the supplied data hold one analysis at five of seven, as Sec. 3.2 partly acknowledges (B-05, under I-1).
- Sec. 3.1's thickness range 0.2–1.0 µm excludes the 1.75 µm film (A-03).
- "Laterally homogeneous elemental distributions" holds for Fe and N, not K in the PB-like film (E-04).
- 216 cm⁻¹ is described as weak but is the strongest framework band of the low-potential spectra (C-03).
- XRD agreement is asserted with data not shown, while Sec. 3.4 reports no XRD phase analysis (A-06).
- No replicate results are shown (A-02). SEM-EDS N/Fe of 4.6–10 is implausible; treat Fe/K as semi-quantitative (B-02). The +0.4 V pie values give Fe/K 4.6–5.2, not 5.43.
- Raman literature positions could not be checked (D-09).
- The PW line profile shows about 9 at.% Si within the film without comment (D-04). Baggio et al. report rhombohedral peaks at −0.10 V, not mentioned (D-02).
- Several passages read as revision notes ("edited SDs", "resolves the contradictory presence/absence statements", "batch volume requires confirmation"). The journal header is an unfilled template.
- References 10–13 concern piezodynamic therapy and carbon dots and add little for PB films.

## 6. References

Lattice values [35], switching results [51, 55, 17] and morphology [6] support their use; the Fe 2p energies [25] support it in part (lithiated PBAs). Raman positions [30, 31] could not be checked beyond abstracts. Reference 4 was not opened.

## 7. Methods

Sound: cross-sectional ratio analysis, dose discussion, stated limits on lattice precision, and supplying numerical XPS data. Gaps: charge-thickness check, traceability of Table 1, Fe 2p fit reporting, EDS standards, replication, and raw data for SEM, Raman and TEM.

## 8. What would settle the open questions

1. Raw XPS analyses behind Table 1, or a corrected table (resolves I-1; the smallest set for the Critical finding).
2. Current transients and thickness for each potential at 10 mC (I-2).
3. Constrained Fe 2p fits with areas and a photoreduction time series (I-3).
4. XRD of the series (I-4).
5. Cyclic voltammetry and cycling of the films (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Fixed-charge single-step growth | established in part |
| A-05: Nonmonotonic morphology | established |
| B-01: More K at lower potential | established |
| B-03: Surface K/Fe range across the series | contradicted |
| C-01: Raman shows a more reduced state at low potential | established |
| D-01: Lattice parameters overlap | established |
| D-04: Uniform framework elements | established |
| E-01: Lower potential gives K-richer, reduced films | established |
| E-02: Potential correlates with morphology and composition | established |
| E-05: Anode and cathode applications | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fixed-charge single-step growth | 1 | Partially Supported | Major | Medium |
| A-02 | Replicates prove reproducibility | 1 | Unsupported | Minor | High |
| A-03 | Typical thickness | 1 | Contradicted | Minor | High |
| A-04 | TEM film thickness | 1 | Partially Supported | Minor | Medium |
| A-05 | Nonmonotonic morphology | 1 | Supported | — | High |
| A-06 | Grain sizes agree with XRD | 1 | Cannot Evaluate | Minor | High |
| B-01 | More K at lower potential | 2 | Supported | — | Medium |
| B-02 | SEM-EDS ratio values | 1 | Partially Supported | Minor | Medium |
| B-03 | Surface K/Fe range across the series | 2 | Contradicted | Critical | High |
| B-04 | K/Fe falls at high potential | 2 | Supported | — | High |
| B-05 | Four analyses per potential | 1 | Contradicted | Minor | High |
| B-06 | Ratios above 1 are not a bulk formula | 1 | Supported | — | High |
| C-01 | Raman shows a more reduced state at low potential | 2 | Supported | — | High |
| C-02 | Fe 2p shows a more reduced state | 2 | Contradicted | Major | Medium |
| C-03 | 216 cm⁻¹ band in PW-like films | 1 | Contradicted | Minor | Medium |
| D-01 | Lattice parameters overlap | 1 | Supported | — | Medium |
| D-02 | Locally cubic frameworks | 1 | Supported | — | Medium |
| D-03 | Continuous coatings | 1 | Supported | — | High |
| D-04 | Uniform framework elements | 1 | Supported | — | Medium |
| D-05 | STEM-EDS K fraction | 2 | Supported | — | Medium |
| D-06 | Lateral K heterogeneity in the PB-like film | 1 | Supported | — | Medium |
| D-07 | XPS surface K not representative of the interior | 2 | Contradicted | Major | High |
| D-08 | XPS does not separate the two films | 2 | Contradicted | Major | High |
| D-09 | Literature Raman positions | 1 | Cannot Evaluate | Minor | Medium |
| D-10 | Same-bath XRD lattice values | 1 | Supported | — | High |
| E-01 | Lower potential gives K-richer, reduced films | 2 | Supported | — | High |
| E-02 | Potential correlates with morphology and composition | 2 | Supported | — | Medium |
| E-03 | Potential correlates with crystal structure | 2 | Unsupported | Major | High |
| E-04 | Homogeneous elemental distributions | 1 | Contradicted | Minor | High |
| E-05 | Anode and cathode applications | 2 | Partially Supported | Major | High |
| E-06 | Overcomes reproducibility and scalability limits | 2 | Unsupported | Minor | High |
| E-07 | Prior C-AFM switching | 2 | Supported | — | Medium |
| E-08 | He et al. benchmark | 1 | Supported | — | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Baggio et al., Morphology and Structure of Electrodeposited Prussian Blue and Prussian White Thin Films, Materials 12, 1103 (2019) | full_text | confirmed |
| C-002 | Faita et al., Abnormal resistive switching in electrodeposited Prussian White thin films, Journal of Alloys and Compounds 896, 162971 (2022) | metadata | unverified |
| C-003 | Garcia et al., Electrodeposited Co and Ni Hexacyanoferrates: Insights into Structure and Morphology, Materials 18, 5547 (2025) | full_text | confirmed |
| C-004 | Avila et al., Resistive Switching in Electrodeposited Prussian Blue Layers, Materials 13, 5618 (2020) | abstract | confirmed |
| C-005 | Zhang et al., Lithiated Prussian blue analogues as positive electrode active materials for stable non-aqueous lithium-ion batteries, Nature Communications 13, 7790 (2022) | full_text | confirmed |
| C-006 | Samain et al., Relationship between the Synthesis of Prussian Blue Pigments, Their Color, Physical Properties, and Their Behavior in Paint Layers, J. Phys. Chem. C 117, 9693 (2013) | abstract | unverified |
| C-007 | Barsan et al., High-pressure studies of the micro-Raman spectra of iron cyanide complexes: Prussian blue, potassium ferricyanide, and sodium nitroprusside, Journal of Raman Spectroscopy 42, 1820 (2011) | abstract | unverified |
| C-008 | de Avila et al., Nanoscale resistive switching in Prussian blue analogs probed by C-AFM (arXiv preprint of ref. 51) | full_text | confirmed |
| C-009 | He et al., Printed High-Entropy Prussian Blue Analogs for Advanced Non-Volatile Memristive Devices, Advanced Materials 37, 2410060 (2025) | full_text | confirmed |
| C-010 | Major et al., Practical guide for curve fitting in X-ray photoelectron spectroscopy, J. Vac. Sci. Technol. A 38, 061203 (2020) | none | unverified |

## Appendix C: Limits of this review

- Raw spectra, SEM, TEM and fit files were not available. Fe 2p areas are digitized from the figure.
- References 30, 31 reached at abstract level; 4 at metadata only; 34 not opened; C-010 at abstract level only, which does not settle the specific practice attributed to it.
- Background references were not checked.
- C-002 is the paper's ref. 4; C-006 and C-007 are refs 30 and 31.
- Claims about XRD data not shown could not be evaluated.
