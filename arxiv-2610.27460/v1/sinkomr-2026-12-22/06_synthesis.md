# Review of "Nanocrystalline cubic boron arsenide growth on GaAs(100) by gas source molecular beam epitaxy"

| | |
|---|---|
| Paper | arXiv:2610.27460, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports nanocrystalline cubic BAs (c-BAs) films on GaAs(100) with Volmer-Weber growth, preferential alignment and a sharp, Ga-free interface. The measurements show a continuous layer about 15 nm thick containing B and As, with no Ga above background beyond a few-nm transition. They do not show that this layer is c-BAs. The composition is boron-rich (B/As about 1.7–2.4 before oxide removal), the reflectivity fringes do not fit the described two-layer film at c-BAs density, the cross-section images show no film lattice, and the RHEED frames shown fade to diffuse scattering. The case for c-BAs rests mainly on one weak diffraction peak whose width and azimuthal behaviour are not explained.

**In plain language.** The authors grew a very thin coating of boron and arsenic on a gallium arsenide wafer. The coating is continuous and the wafer's gallium does not spread into it to any detectable degree. The data do not yet show that the coating is the crystalline material with the exceptional heat conduction.

## 2. What the paper establishes

- A continuous B–As layer of about 13–16 nm, under a thin oxide, on GaAs, with reflectivity and TEM agreeing within a few nm (C-02 in part, D-01 in part, D-05).
- No Ga above background in the layer beyond the interface region (D-04, A-11).
- Films grown below about 400 °C are much less boron-rich than those grown above (A-02, A-03 in narrowed form).
- A surface with sparse three-dimensional protrusions up to about 70 nm, seen by AFM and SEM in more than one region (B-01, B-02, B-04 in part).
- A reflection at the c-BAs(220) position, visible at shallow incidence, with one preferred azimuth (C-05, C-08 and C-09 in part).
- Sound elements: a single-crystal XPS reference measured the same way; an incidence-angle series; three competing reflectivity models; an explicit statement that interface structures could not be identified (D-06).
- Claims judged Supported: A-01, A-07, A-08, A-09, A-10, A-11, B-01, B-02, B-06, C-01, C-05, C-11, D-04, D-05, D-06, E-03, E-04.

## 3. Main problems

### 3.1 Critical

#### I-1: The film is not shown to be crystalline c-BAs (E-01; also C-03, D-02)

The abstract's synthesis claim needs a phase identification. (a) XPS gives B/As of about 1.7–2.4 for unsputtered films and 1.75–2.15 after oxide removal for the analysed growth range (Fig. 1a); B 1s cannot distinguish compound from element. (b) Calculation: c-BAs and GaAs have electron densities within 2% of each other (1.39 and 1.42 e/Å³ from the paper's lattice constants), so the oxide/c-BAs/GaAs structure the paper describes cannot give the deep fringes of Fig. S1a. It fits with a film density near 0.8 of c-BAs. Dense material over an unmodelled 3–6 nm low-density sublayer also fits, so reflectivity alone does not fix the density (C-03, Major; methods Topic 3). (c) Figs. S5a,d resolve the GaAs lattice but none in the body of the film, and the paper's own FFT of the film shows only a central spot (D-02, Major). (d) The diffraction peak is about 0.13 ± 0.05° wide, implying roughly 50–110 nm of coherent material along the scattering vector, more than a 16 nm layer offers (about 18 nm).

The strongest point for the authors is that a distinct peak appears at shallow incidence within 0.2% of the c-BAs(220) spacing. Some crystalline c-BAs may be present, for example in surface particles. Nothing ties it to the continuous film. **To resolve:** electron diffraction or lattice images of the film with c-BAs spacings, fitted XRR density, and quantitative composition. Film diffraction rings at c-BAs spacings and B/As near 1 would overturn this finding.

### 3.2 Major

#### I-2: Volmer-Weber growth is not demonstrated (B-04, B-03)

Only the final surface and cross-section are shown: sparse islands on a continuous layer. Three-dimensional island morphology stands; nucleation on bare GaAs does not follow. The interface pyramids of Fig. S5 are unidentified. The text says the RHEED streak becomes an array of dots; the frames of Fig. 2b lose the GaAs pattern and end in diffuse scattering. **To resolve:** interrupted growths imaged at low coverage, and full-resolution indexed RHEED.

#### I-3: Alignment with the substrate is not established (C-09, C-06, C-07, C-08, C-10)

One film reflection is reported. Its single β maximum shows the diffracting material is not randomly oriented. But the β scan has one peak in 360°, although the GaAs(001) surface symmetry implies a repeat at least at 180°. The feature assigned to GaAs(311) is recorded 1.2–1.4° from the Bragg condition of a single crystal (required incidence 1.63°, used 0.20–0.40°), which suggests an unreported tilt. The 18.2° "tilt" is set by the scan angles; no orientation distribution is measured. A single large particle would also give one azimuth. **To resolve:** pole figures with a substrate reference.

#### I-4: Composition is described as near stoichiometric (A-03, A-05)

Fig. 1a supports lower boron excess below 400 °C, not near 1:1. The quoted ratio of about 1.2 does not match the analysed films (1.75–2.15), and the sputtering bias seen on the reference crystal (1.1 to 1.2) cannot account for the plotted excess (A-06, Minor).

#### I-5: Interface sharpness (D-03)

The EELS Ga edge is about 3–4 nm wide (10–90%), and Fig. S5 shows an undulating interface. Abrupt at the few-nm level is what is shown.

#### I-6: Growth recipe and integration outlook (E-06, E-07)

No comparison tests the low-temperature seed and ramp, and coalescence is not observed. The integration statement holds for a B–As layer as a starting point, not yet for c-BAs.

## 4. Minor and cosmetic points

- A-02: the "flat plateau" rises about 30% across the window.
- A-06: the sputtering explanation fails for the plotted ratios (blocked by A-05); the paper also offers amorphous boron.
- A-04: approach to 1:1 near 250 °C rests on one low point among three.
- A-12: the layer is covered, not shown to be "coherent".
- A-13 (cosmetic): Ga 3d and As 3d escape depths differ by about 1%.
- B-05: no structural data for high-temperature films.
- B-07: the film strain would be tensile, not compressive.
- C-02: fitted XRR parameters are missing; the reviewer's total is about 15 nm against 16 + 2 nm.
- C-04: text 54.27° (GaAs 53.73°), figure 54.15° (53.85°).
- D-01: "BAs film" should be "B–As layer".
- D-07: projection overlap can explain the "lower mass crystalline region".
- E-02: lattice constants do not "closely match" GaAs; the abstract of ref. 7 makes no GaAs comparison.
- E-05: the abstract of ref. 18 does not state the temperature trend attributed to it (Low confidence).
- Ref. 2's printed title differs from the record's title.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Ref. 18 supports the amorphous-growth history but, in its abstract, not the As-loss trend; its best layers were grown near 750 °C. Ref. 6 supports the higher thermal conductivity. Ref. 21's abstract reports that BAs formation turns endothermic at 984 K; it does not show the subarsenide preference. Ref. 13's abstract gives no diffraction angle. Ref. 7's abstract concerns GaN, not GaAs. Other cited works were checked as records only, or not at all.

## 7. Methods

XPS: reference crystal is a strength; calibration and uncertainties are missing. XRD: depth series is useful; identification and texture rest on too little. XRR: thickness roughly consistent with TEM; density unreported, and below c-BAs in the two-layer structure described. TEM: continuity and Ga exclusion sound; no phase evidence. Growth mode: no time series. Sample numbers and uncertainties are mostly absent; data are on request.

## 8. What would settle the open questions

Items 1–3 address the Critical finding, 2, 4 and 6 the main Major ones:

1. Plan-view and cross-section electron diffraction or 4D-STEM of the film.
2. BAs(111), (220), (311) pole figures and the same scans on bare GaAs.
3. XRR fit parameters, including film density.
4. Interrupted growth series with AFM and RHEED.
5. RBS/NRA or ERDA composition.
6. Quantified EELS with detection limit and interface width.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: nanocrystalline c-BAs films synthesised | not established |
| A-03: 250–400 °C window, near stoichiometry | established in part |
| B-04: Volmer-Weber growth | established in part (3D islands only) |
| C-09: alignment with GaAs | established in part (preferred azimuth only) |
| D-03: chemically sharp interface | established in part |
| D-04: no Ga in the layer | established |
| E-07: initial step for integration | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Flux conditions | 1 | Supported | none | Medium |
| A-02 | Compositional plateau and step at 400 °C | 2 | Partially Supported | Minor | Medium |
| A-03 | Optimal window and near stoichiometry | 2 | Partially Supported | Major | High |
| A-04 | Approach to 1:1 at 250 °C | 2 | Unsupported | Minor | High |
| A-05 | Ratio after oxide removal | 2 | Contradicted | Major | Medium |
| A-06 | Excess B from preferential sputtering | 2 | Unsupported | Minor | Medium |
| A-07 | Amorphous boron as alternative | 1 | Supported | none | Medium |
| A-08 | No arsenic oxide | 1 | Supported | none | High |
| A-09 | Surface boron oxide | 1 | Supported | none | High |
| A-10 | B 1s cannot distinguish compound from element | 1 | Supported | none | Medium |
| A-11 | No Ga in XPS survey | 1 | Supported | none | High |
| A-12 | Coherent layer | 2 | Contradicted | Minor | Medium |
| A-13 | Ga 3d depth | 1 | Partially Supported | Cosmetic | High |
| B-01 | Island height and roughness | 1 | Supported | none | Medium |
| B-02 | Features consistent across film | 1 | Supported | none | Medium |
| B-03 | RHEED transforms into dots | 2 | Unsupported | Major | Medium |
| B-04 | Volmer-Weber growth | 2 | Partially Supported | Major | Medium |
| B-05 | High-temperature films lack order | 1 | Unsupported | Minor | High |
| B-06 | Mismatch favours islands | 1 | Supported | none | Medium |
| B-07 | Sign of the mismatch strain | 1 | Contradicted | Minor | High |
| C-01 | XRR critical angle | 1 | Supported | none | Medium |
| C-02 | XRR layer thicknesses | 2 | Partially Supported | Minor | Medium |
| C-03 | XRR shows a c-BAs layer | 2 | Unsupported | Major | Medium |
| C-04 | Quoted 2θ of c-BAs(220) | 1 | Contradicted | Minor | High |
| C-05 | Depth dependence of peaks | 1 | Supported | none | Medium |
| C-06 | Broad hump assigned to GaAs(311) | 2 | Unsupported | Major | Medium |
| C-07 | 18° tilt from strain relaxation | 2 | Unsupported | Major | High |
| C-08 | Single β peak shows in-plane orientation | 2 | Partially Supported | Major | Medium |
| C-09 | Alignment with substrate | 2 | Partially Supported | Major | Medium |
| C-10 | Single tilted low-misfit orientation | 3 | Unsupported | Major | High |
| C-11 | Out-of-plane mosaic width | 1 | Supported | none | High |
| D-01 | Continuous uniform film | 2 | Partially Supported | Minor | High |
| D-02 | Columnar contrast means nanocrystalline | 2 | Unsupported | Major | Medium |
| D-03 | Chemically sharp interface | 2 | Partially Supported | Major | Medium |
| D-04 | No Ga in the layer | 2 | Supported | none | Medium |
| D-05 | Uniform composition through the film | 1 | Supported | none | High |
| D-06 | Interface structures unidentified | 1 | Supported | none | High |
| D-07 | Lower-mass crystalline region | 2 | Unsupported | Minor | Medium |
| E-01 | Synthesis of nanocrystalline c-BAs films | 3 | Unsupported | Critical | Medium |
| E-02 | Lattice match to GaAs and GaN | 1 | Unsupported | Minor | Medium |
| E-03 | Thermal conductivity of c-BAs | 1 | Supported | none | Medium |
| E-04 | State of prior film growth | 1 | Supported | none | Medium |
| E-05 | Prior work: disorder and As loss | 1 | Partially Supported | Minor | Low |
| E-06 | Route via low-temperature seed and ramp | 2 | Unsupported | Major | High |
| E-07 | Initial step for integration | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. S. Cheng et al. | abstract | confirmed |
| C-002 | D. Lee et al. | abstract | unverified |
| C-003 | A. B. Niyikiza et al. | abstract | confirmed |
| C-004 | H. Ziyaee et al. | abstract | corrected |
| C-005 | A. G. Shard | metadata | unverified |
| C-006 | J. S. Kang et al. | abstract | confirmed |
| C-007 | I. L. Singer et al. | metadata | unverified |
| C-008 | R. Kelly and D. E. Harrison | metadata | unverified |
| C-009 | V. Domnich et al. | metadata | unverified |
| C-010 | K. J. Ahn et al. | metadata | unverified |
| C-011 | M. P. Seah and W. A. Dench | metadata | unverified |
| C-012 | M. Volmer and A. Weber | none | unverified |
| C-013 | F. C. Frank and J. H. van der Merwe | metadata | unverified |
| C-014 | J. S. Blakemore | metadata | unverified |
| C-015 | I. Petrov et al. | metadata | unverified |
| C-016 | L. Correia et al. | metadata | unverified |

## Appendix C: Limits of this review

- Raw data, fit files and full-resolution RHEED were not available.
- The full text of ref. 18 was blocked by the network policy; abstracts only for refs. 6, 7, 13, 18, 21.
- Figure values were read from the PDF; the Parratt fits are the reviewer's own (digitised model curve, no anomalous-scattering tables), with the assumptions stated.
- Verification was done by a separate agent context using the same model family.
- Technique checklist items largely rest on unverified judgement.
