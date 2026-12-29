# Review of "Enhancement of Photoluminescence and Low Phytotoxicity of Carbon Dots Synthesized from Industrial Orange By-product and Functionalized with Citric Acid and Ascorbic Acid"

| | |
|---|---|
| Paper | arXiv:2612.01549, v1 |
| Notices on the paper | none found on the arXiv listing (https://arxiv.org/abs/2612.01549v1) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper makes three liquid carbon-dot preparations from orange by-product (no added acid, ascorbic acid, citric acid), characterises them and screens them on tomato germination. The ascorbic-acid preparation does give the strongest raw emission at 350 nm, about 1.5 times the unmodified one, and no treatment fell below a germination index of 80. Several statements do not match the paper's own figures. Most important, the areas of the plotted Raman D and G curves put the ascorbic-acid sample highest in disorder ratio, not lowest. The explanation of the brighter emission (better passivation, faster radiative recombination) has no measurement that separates it from concentration, absorption or molecular by-products, which were not removed.

**In plain language.** The authors made tiny glowing carbon particles from orange waste, and one version glows more brightly than the others. The reasons given for this are not tested, and some numbers in the text disagree with the graphs. A short seed test found no strong harm, but it lacks statistics.

## 2. What the paper establishes

- Three microwave preparations from the same orange by-product are described (A-01), and their infrared and optical spectra differ.
- The ascorbic-acid preparation gives the highest PL signal as made (B-05; an intensity, not an efficiency), and Fig. 3b's 72.4 % fit fraction is as stated (B-10).
- The germination indices of Table 2 are arithmetically consistent and span 80.0-114.1 % (E-01).
- The ascorbic-acid preparations kept germination at or above the water control while shortening radicles at all four doses (E-06).
- The germination study includes a water control and a four-dose series, and the conclusion states that longer-term plant studies are still needed.

## 3. Main problems

### 3.1 Critical

#### I-1: The Raman disorder ranking is not what the plotted fits show (D-01, D-05)

Table 1 gives AD/AG of 1.34 (CDs), 1.29 (CDs-AA) and 1.52 (CDs-CA). Fitting the D and G curves read from the vector drawing of Fig. 6 gives area ratios of 1.49, 1.84 and 1.52. The CDs-CA value agrees with the table, which checks the procedure; CDs-AA is highest, not lowest. Restricting to the plotted window, or adding D′ to G, keeps CDs-AA highest. Table 1's D*, D″ and D positions for CDs-AA also differ from Fig. 6b (D-02, minor). The claim of lowest structural disorder, and the passivation account built on it, need the fit output and repeat spectra.

![Raman fits of the three samples](figures/fig6_raman.png)

*Compare the width of the red G curve with the blue D curve in panel b. From Fig. 6 of Rondan et al., arXiv:2612.01549v1; cropped from the page, otherwise unchanged.*

#### I-2: Better passivation and radiative recombination are not measured (B-16)

The only support is a larger raw signal (Fig. 2d). Concentration, absorbance at 350 nm, quantum yield and lifetime are absent, and the liquids were only centrifuged and filtered. Molecular fluorophores formed during bottom-up synthesis are a known alternative (shown for citric acid with urea or ethylenediamine) [C-006, abstract]. Quantum yield and lifetime on dialysed samples would decide it.

### 3.2 Major

#### I-3: What the brighter emission establishes (G-01)

The CDs-AA preparation is the brightest as made (Fig. 2d, about 1.5 times the control). Without matched concentration or absorbance this is not a measure of emission efficiency, so "improved optical performance" holds only as higher raw brightness.

#### I-4: The mechanism offered for the enhancement (B-15, C-05, C-07)

CDs-AA is not shown to be more uniform in size than the control. The nitrogen-related infrared component offered as part of the explanation is also fitted in the control (Fig. 5b), and no test links any infrared band to emission. The ORB:total ratio is lowest for CDs-CA, which emits least.

#### I-5: Particle sizes (A-03)

The histograms have non-integer counts, the CDs one sums to about 15 particles, and circles drawn on the images are about 4-7 nm against means of 3.1-4.1 nm. Nanoscale features are visible; the means cannot be checked. Raw diameters would settle it.

#### I-6: Surface functionalities (C-01)

The spectra differ, but unreacted acids, their oxidation products and ammonium salts were not removed, so the bands are not shown to belong to particle surfaces.

#### I-7: Germination counts and interpretation (E-02, E-03, E-04)

Methods give both 30 and 25 seeds per dish. Table 2 has germinated-seed means of 19.5, 20.5, 21.5 and 23.5, which three integer counts cannot average to. No statistics are given. "Not phytotoxic" holds as GI ≥ 80, though radicle length fell by up to 21 %. Values above 100 mostly rest on one or two extra seeds (5.5 for CDs-CA at 100 mg/L, offset by shorter radicles), with no test, so stimulation is not established.

#### I-8: Potential uses (G-02)

No sensing experiment is reported, and the agricultural evidence is a 5-day germination test.

## 4. Minor and cosmetic points

- A-02: 115 °C for 24 h is drying or mild heating; "carbonized" is not shown.
- A-04: text exchanges the SDs of CDs-AA and CDs-CA relative to Fig. 4. A-05, A-06: the width comparison is untested and says nothing about where groups sit.
- B-01, B-02: the 340 nm feature is at most a faint shoulder, and no curve has a maximum there. B-03, B-04, B-17 rest on unresolved or unmeasured features.
- B-06: "nearly doubling" is about 1.47 times in Fig. 2d.
- B-07: CDs-CA is lowest in Fig. 2d only under unmatched conditions.
- B-08: Fig. 2b places the CDs-CA maximum near 478 nm, Fig. 2d and Fig. 3b near 415 nm, all described as 350 nm excitation.
- B-12: the 474-484 nm band is "more prominent" in CDs-AA (43.6 %) than in CDs-CA (27.6 %), not than in the control (50.3 %).
- C-04: the CDs-CA fit lacks the lactone and N-H components, but that this causes its low emission is not shown.
- B-09, B-11, B-13, B-14: two Gaussians in wavelength do not identify two electronic states; no fit uncertainties or band gap.
- C-02: Fig. 5c ranks the C-O bands opposite to the text. C-03: lactone and ester assignments are tentative. C-06: full-range fits are not shown (Cannot Evaluate).
- D-03: the cited set does not establish a typical area ratio. D-04: a five-component fit is not unique.
- E-05: Table 2 rates "enhances ... radicle growth" where RRG is below 100 %. E-07, E-08: concentration and chemistry effects are untested, and [13] has nothing on germination.
- F-01: [27] did not use citric acid and reports poorly defined ascorbic-acid dots. F-02, F-03: cited sources are partly on a different subject or method.
- Figure labels: Fig. 3 x axis reads cm-1 for nm, its caption swaps panels b and c, Fig. 5a writes "CDs-AC", and the Fig. 6c legend exchanges the D* and D′ colours.

## 6. References

[13] does not support the germination comparison; [27] contradicts the sentence it is cited for; [29] does not concern UV-Vis of carbon dots; [28] is a hydrothermal, not microwave, method; [1] has no Raman ratios in the text read; [5] and [39] use intensity rather than area ratios; [38] supports the band names. [2], [4], [17], [23] and [37] could not be judged.

## 7. Methods

Sound: water control, dose series, the absorbance conversion, and reproducible germination-index arithmetic. Gaps: no purification beyond filtration; no quantum yield or absorbance matching; fits without uncertainties and partly not shown; particle sizing without particle numbers; germination without statistics or consistent seed numbers. Radicle lengths averaging 113 mm after 5 days in a 90 mm dish are worth confirming, including units.

## 8. What would settle the open questions

1. **Release the Raman fit reports and replicate spectra** (resolves I-1).
2. **Dialyse, then measure quantum yield and lifetime** of the three samples, with acid-plus-ammonia blanks (resolves I-2; also I-3, I-6). Items 1 and 2 are the smallest set for the Critical findings.
3. Provide raw spectrofluorometer files, explaining the Fig. 2b and 2d difference.
4. Provide per-particle diameters and lattice images.
5. Provide per-dish germination data with a stated statistical test.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Three syntheses | established |
| A-03: Particle size from TEM | established in part |
| B-05: CDs-AA gives the highest PL | established |
| B-16: Passivation and radiative recombination | not established |
| C-01: Distinct surface functionalities | established in part |
| D-01: Raman disorder ranking | contradicted |
| E-01: Germination index range | established |
| E-03: No treatment phytotoxic | established in part |
| E-04: Stimulatory responses | established in part |
| E-06: CDs-AA keeps germination, reduces radicle growth | established |
| G-01: Improved optics, preserved compatibility | established in part |
| G-02: Potential for sensing and agriculture | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Three syntheses | 1 | Supported | none | Medium |
| A-02 | "Carbonized" precursor | 1 | Partially Supported | Minor | Medium |
| A-03 | Particle size from TEM | 1 | Partially Supported | Major | Medium |
| A-04 | Standard deviations of AA and CA | 1 | Contradicted | Minor | High |
| A-05 | Narrower distributions | 1 | Partially Supported | Minor | Medium |
| A-06 | Uniform incorporation of acid groups | 2 | Unsupported | Minor | High |
| B-01 | Bands near 270 and 340 nm | 1 | Partially Supported | Minor | High |
| B-02 | Maximum at 340 nm | 1 | Contradicted | Minor | High |
| B-03 | Sharper band and uniform sp2 domains | 2 | Unsupported | Minor | Medium |
| B-04 | Weaker n-pi* band in CDs-AA | 2 | Unsupported | Minor | Medium |
| B-05 | CDs-AA gives the highest PL | 1 | Supported | none | Medium |
| B-06 | "Nearly doubling" | 1 | Contradicted | Minor | High |
| B-07 | CDs-CA lowest | 1 | Partially Supported | Minor | Medium |
| B-08 | Same excitation, different spectra | 1 | Partially Supported | Minor | High |
| B-09 | Two electronic contributions | 2 | Unsupported | Minor | Medium |
| B-10 | 72.4 % in CDs-CA | 1 | Supported | none | Medium |
| B-11 | Core pi-pi* assignment | 2 | Unsupported | Minor | Medium |
| B-12 | Band 2 "significantly more prominent" | 1 | Partially Supported | Minor | Medium |
| B-13 | Red shift to 484.1 nm | 1 | Partially Supported | Minor | Medium |
| B-14 | Red shift, size and absorption | 2 | Partially Supported | Minor | Medium |
| B-15 | Enhancement from homogeneity | 2 | Unsupported | Major | High |
| B-16 | Passivation and radiative recombination | 2 | Unsupported | Critical | High |
| B-17 | Charge-transfer coupling | 2 | Unsupported | Minor | High |
| C-01 | Distinct surface functionalities | 1 | Partially Supported | Major | Medium |
| C-02 | Ordering of oxygen bands | 1 | Unsupported | Minor | High |
| C-03 | Carbonyl species only in CDs-AA | 2 | Partially Supported | Minor | Medium |
| C-04 | Nitrogen centres found only in CDs-AA | 2 | Unsupported | Minor | Medium |
| C-05 | Surface optimisation explains the enhancement | 2 | Unsupported | Major | High |
| C-06 | ORB:total values | 1 | Cannot Evaluate | Minor | Medium |
| C-07 | Lower ORB:total means better passivation | 2 | Unsupported | Major | High |
| D-01 | Raman disorder ranking | 2 | Contradicted | Critical | High |
| D-02 | CDs-AA band positions in Table 1 | 1 | Contradicted | Minor | High |
| D-03 | Ratios typical in the literature | 1 | Unsupported | Minor | Medium |
| D-04 | Extra defect bands | 1 | Partially Supported | Minor | Medium |
| D-05 | Ascorbic acid limits defect formation | 2 | Unsupported | Major | High |
| E-01 | Germination index range | 1 | Supported | none | Medium |
| E-02 | Triplicate design | 1 | Contradicted | Major | High |
| E-03 | No treatment phytotoxic | 2 | Partially Supported | Major | Medium |
| E-04 | Stimulatory responses | 2 | Partially Supported | Major | Medium |
| E-05 | "Enhances germination and radicle growth" | 1 | Contradicted | Minor | High |
| E-06 | CDs-AA keeps germination, reduces radicle growth | 1 | Supported | none | Medium |
| E-07 | Concentration and chemistry both matter | 2 | Unsupported | Minor | Medium |
| E-08 | Agreement with [13,17] | 1 | Unsupported | Minor | High |
| F-01 | What [27] compared | 1 | Contradicted | Minor | High |
| F-02 | UV-Vis assignment sources | 1 | Partially Supported | Cosmetic | Medium |
| F-03 | Method cited to [23,28] | 1 | Partially Supported | Minor | Medium |
| G-01 | Improved optics, preserved compatibility | 2 | Partially Supported | Major | High |
| G-02 | Potential for sensing and agriculture | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | O. Dimitriev et al., doi:10.1039/D4NA00033A | full_text | corrected |
| C-002 | S. Cailotto et al., doi:10.1021/acsmedchemlett.8b00240 | full_text | confirmed |
| C-003 | Q. Zhang et al., doi:10.1038/s41467-021-27071-4 | full_text | confirmed |
| C-004 | W.G. Gao et al., doi:10.1039/C7RA04587E | abstract | confirmed |
| C-005 | A. Prasannan et al., doi:10.1021/ie402421s | abstract | confirmed |
| C-006 | J.B. Essner et al., doi:10.1021/acs.chemmater.7b04446 | abstract | corrected |
| C-007 | P. Zhang et al., doi:10.3390/nano14110970 | full_text | confirmed |
| C-008 | A.B. Siddique et al., doi:10.1039/D1NR04301C | abstract | confirmed |
| C-009 | K. Sekioka et al., doi:10.1039/D5MA00021A | abstract | confirmed |
| C-010 | C.R. Minitha et al., doi:10.4028/www.scientific.net/AMR.678.56 | abstract | confirmed |
| C-011 | T.S. Pinheiro et al., doi:10.1007/s13538-025-01781-2 | full_text | confirmed |
| C-012 | L. Qin et al., doi:10.1016/j.jcis.2024.10.091 | metadata | unverified |
| C-013 | P.M. Olmos-Moya et al., doi:10.1016/j.carbon.2021.11.003 | metadata | unverified |
| C-014 | A.Y. Lee et al., doi:10.1016/j.apsusc.2020.147990 | metadata | unverified |

## Appendix C: Limits of this review

- No raw data exist for the review to check; no supplementary material is referred to.
- Raman areas were computed from the curves in the vector drawing of Fig. 6 and PL ratios from the figure image, not from data. The Raman check tests the plotted fit against Table 1, not the fit against the measurement.
- [2], [4], [29], [28], [39] and the Essner paper [C-006] were read as abstracts; [17], [23], [37] only as records; [38] as its arXiv version. [1], [13], [27] were read through a page-fetching agent. Other references were checked for their records only.
- The germination-index thresholds and typical tomato radicle lengths were not checked against an outside source.
- TEM circle sizes are approximate; the circles may be drawn generously.
