# Review of "A nickel- and molybdenum-lean austenitic stainless steel with enhanced strength and hydrogen resistance"

| | |
|---|---|
| Paper | arXiv:2612.28208v2 (Yang et al.) |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares a commercial lean grade, 316plus, with a 316L sheet after identical-duration cathodic pre-charging of a thin surface layer. The direct measurements largely stand: 316plus is stronger (B-01), releases about twice as much hydrogen (D-01), loses less total elongation (2.2 against 9.7 %, B-02), carries fewer and shorter edge cracks (E-02) and forms far less α′-martensite (F-02). So, in this pair and this test, total hydrogen uptake does not rank the damage (D-04). The broader statements are weaker. That austenite stability mainly controls hydrogen resistance, and is a design criterion, rests on two sheets that differ in many ways at once, and the 316L sheet has only 9.43 wt% Ni, which by the paper's own Md30 formula has a large effect on the stability contrast. The mechanism assignments (decohesion in 316L, enhanced plasticity in 316plus) are not established.

**In plain language.** The newer, cheaper steel did better than the reference steel in a mild hydrogen test that affects only the outer skin of the sample. That result is measured and believable. Why it did better, and whether it would also do better in thick parts exposed to hydrogen for a long time, is not yet shown.

## 2. What the paper establishes

- **Strength.** Yield and tensile strength of 316plus exceed those of the 316L sheet by about 120 MPa, reproducibly (B-01). Nitrogen solid solution and finer grains can account for the yield difference (C-01, C-03, C-04, C-05, C-06).
- **Uptake.** Equal coupons of 316plus released about twice the hydrogen (D-01); integrating the plotted spectra gives the same ratio. The paper correctly declines to interpret the Kissinger energies (D-02).
- **Damage.** Elongation loss is smaller for 316plus (B-02, B-03, B-04), charged 316L necks and cracks as described (E-01, E-02, E-04, E-05, E-08), and uptake does not rank the two (D-04).
- **Transformation.** Ferritescope and EBSD agree that 316L forms roughly ten times or more as much α′, including within twins and during uniform strain (F-02, F-03, F-04, F-07). The Md30 values recompute (F-01).
- **Also sound.** Charging conditions shared (A-02), the depth estimate (A-03), the hedged nitrogen–grain-size remark (C-02), the reported values from the other 316plus study (G-06), the qualified literature comparison (G-07) and the 690 USD/t raw-material sum (G-08).
- **Method.** Individual tensile curves are shown, three replicates and tests are given, and the text states that only a surface layer is probed.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Two sheets cannot isolate stability or define a design rule (G-02, G-04)

N, Cr, Mo, Ni, grain size, strength, twinning and uptake all change together (Table 1, Table 3). The association with α′ is consistent with the paper's explanation, but no measurement varies stability alone, and §3.3 itself says the contributions of grain refinement, elements and stacking fault energy "remain unclear". One charging condition on two sheets cannot set a design criterion. The one other 316plus study read here, Li et al. (arXiv:2604.08751v2), found about 21 % loss of reduction of area after deep charging with almost no martensite. Narrower statement established: in this pair, under surface pre-charging, the steel that transforms more was damaged more. Resolution: tests on one sheet at temperatures that change its stability, or a heat series at matched grain size.

#### I-2: The comparator is a low-nickel 316L, and the title is broader than the test (A-01, G-01)

Table 1 gives 9.43 wt% Ni. Li et al. describe conventional 316L as having about 12 wt% Ni. The EN 10088 range for 1.4404 is, as recalled and as summarized by a web search (not opened), 10.0–13.0 wt%.

Calculation, from Eq. 1 with all else fixed: Md30(316L) = −47.4 − 29 × (w_Ni − 9.43) °C.

| Ni in 316L (wt%) | Md30 (°C) | Contrast to 316plus (−103.7 °C) |
|---|---|---|
| 9.43 (as measured) | −47 | 56 °C |
| 10.0 | −64 | 40 °C |
| 10.5 | −78 | 25 °C |
| 11.0 | −93 | 11 °C |
| 12.0 | −122 | −18 °C (316L more stable) |

The measured reading may be biased; a certificate or second analysis would tell. Either way, "316plus resists better than 316L" is shown for this sheet only. The title's "enhanced hydrogen resistance" is also shown only as a smaller relative loss under pre-charging of about 5 % of the thickness; charged 316L still has the larger absolute elongation (57.7 against 52.9 %). §2.2 and §3.5 state these limits; the title and Conclusion 6 do not carry them. Resolution: mill certificates; slow-strain-rate tests in high-pressure hydrogen or on full-thickness charged specimens with an in-specification 316L.

#### I-3: The crack path through martensite rests on one crack (E-03)

Fig. 7 maps one edge crack per steel. The 316L crack lies in a BCC/BCT band, but crack-tip strain itself produces α′, and the 316plus map has much non-indexed area around the crack. Resolution: several cracks per steel, including small ones from tests interrupted before necking.

#### I-4: The fracture mechanisms are not established (E-06, E-07, G-03)

- **HELP in 316plus (E-06).** The evidence is an elongated void. Estimated from the scale bar, it lies about 110 µm (±20) below the top of the field, against a charged depth of 36 µm. A second void at the left spans about 50–100 µm. This assumes the top of panel g is the edge side. §3.4 proposes that edge cracks trigger an earlier shear band in which voids form; such voids would follow from the cracks and would not themselves show enhanced plasticity. The paper also reports elongated voids in uncharged 316L (§3.3, Fig. S1).

![Fig. 6g with a line 36 µm below the top of the field](figures/fig6g_depth.jpg)

*The elongated voids lie below the dashed line. From Fig. 6g of Yang et al., arXiv:2612.28208v2; cropped, enlarged, with a dashed line and label added.*

- **Decohesion in 316L (E-07).** §3.4 says fractography alone does not single out a mechanism; Conclusion 3 then assigns decohesion from quasi-cleavage.
- **Martensite cracking "more damaging because it can act before necking" (G-03).** No test times the cracks or locates hydrogen in α′; the supersaturation argument is a hypothesis.

It would be falsified, for example, if interrupted tests showed no edge cracks in charged 316L before maximum force. Resolution: interrupted tests with crack counts, hydrogen mapping, TEM below facets, void statistics against depth.

## 4. Minor and cosmetic points

- C-07: that grain refinement "suppresses shear fracture" is not tested.
- D-03: the manganese evidence is for high-Mn steels (abstract of Ismer et al.); no contribution to the higher uptake is separated.
- F-05: hydrogen "accelerating" transformation rests on one EBSD field each; calculation: the 4.9 wt% ferritescope rise, averaged over the section, would need about 80 extra percentage points inside a shell of 6 % of the section.
- F-06: "SFE too close to explain" depends on the correlation chosen (the other correlation's values are recalled, not opened).
- F-08: Md30 predicts the difference but does not measure a driving force.
- G-05: whether the −80 °C bound applies could not be evaluated (source not read).
- G-09: thinner walls follow from strength only if hydrogen-service qualification succeeds, as the paper says.
- Charged 316L scatters strongly (UTS ±24 against ±0.4 MPa). A 6 % shell would need to be about 440–600 MPa stronger to explain the higher strength (calculation), so something else differs between specimens; the paper does not discuss it (B-02, B-04).
- Unreported: which potential (−490 or −503 mV) belongs to which steel, current density, charging-to-test delay, meaning of ± on hydrogen contents, crack-counting rules.
- TDS contents imply surface concentrations of about 500 and 1100 wppm (erfc estimate with D = 1.25×10⁻¹⁵ m²/s on the 14×4×0.85 mm coupon). This is high and worth a depth-profile check; it scales as D^−½.
- The strengthening budget overshoots the absolute yield strength (about 490 against 318 MPa for 316L); only the differences are informative.
- Cosmetic: the 1.7 ferritescope factor, calibrated for α′, also appears applied to the sheets' δ-ferrite; values are labelled wt%.
- Cosmetic, from background knowledge and not checked: the introduction says hydrogen combustion gives water "rather than polluting NOx"; combustion in air can form NOx.

## 6. References

All 75 references with a DOI resolve and match their records; no notices were reported. That checks records, not content. Content checks: Li et al. [33] supports its use (read as the arXiv version). Nohara et al. [36] supports Eq. 1 (abstract). Ismer et al. [32] supports the Mn statement only for high-Mn steels (abstract). Eliasson and Sandström [49] agrees in sign (abstract). Izawa et al. [30] (the −80 °C bound), Moriyama et al. [31] and San Marchi [38] could not be read: their hosts are blocked in this run.

## 7. Methods

Sound: replicated tensile tests with individual curves; two independent methods for α′; equal TDS coupons; cautious Kissinger reading; arithmetic throughout recomputes. Gaps: no depth profile against which to test what is assigned to the charged layer; comparator composition not certified; single EBSD fields and single mapped cracks; no uncharged crack counts; TDS calibration and delay unstated; data only on request.

## 8. What would settle the open questions

Smallest set for the Major findings: items 1–3.

1. Mill certificates or ICP analysis of both sheets.
2. Tests that vary stability alone (test temperature on one sheet, or a heat series).
3. Interrupted tensile tests with crack counts and phase maps of many cracks.
4. Hydrogen depth profile or microhardness traverse; more charged 316L specimens.
5. Full-thickness charging or in-hydrogen testing with an in-specification 316L.
6. Void statistics against depth, charged and uncharged; TEM below quasi-cleavage facets.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: 316plus is stronger | established |
| B-02: elongation loss 2.2 vs 9.7 % | established |
| C-06: strength from solid solution and grain size | established |
| D-01: twice the hydrogen uptake | established |
| D-04: uptake does not rank these two | established |
| E-02: fewer, shorter edge cracks | established |
| F-02: far less α′ in 316plus | established |
| E-03: cracks run through martensite | established in part |
| G-01: enhanced hydrogen resistance (title) | established in part |
| G-02: stability mainly controls resistance | established in part |
| G-04: stability as design criterion | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Comparator is 316L | 1 | Partially Supported | Major | Medium |
| A-02 | Same charging for both | 1 | Supported | none | Medium |
| A-03 | Charged depth | 1 | Supported | none | Medium |
| B-01 | 316plus is stronger | 1 | Supported | none | High |
| B-02 | Elongation loss 2.2 vs 9.7 % | 2 | Supported | none | Medium |
| B-03 | 316plus loses only after necking | 1 | Supported | none | High |
| B-04 | 316L loses before necking too | 1 | Supported | none | Medium |
| C-01 | Finer grains, more Σ3 | 1 | Supported | none | High |
| C-02 | Nitrogen and grain refinement | 1 | Supported | none | Low |
| C-03 | Hall–Petch share 17 MPa | 1 | Supported | none | Medium |
| C-04 | Solid solution +107 MPa | 1 | Supported | none | Medium |
| C-05 | Dislocations matter little | 1 | Supported | none | Medium |
| C-06 | Source of the strength gain | 1 | Supported | none | Medium |
| C-07 | Refinement suppresses shear fracture | 2 | Unsupported | Minor | Medium |
| D-01 | Twice the hydrogen | 2 | Supported | none | Medium |
| D-02 | Kissinger energies not interpreted | 1 | Supported | none | Medium |
| D-03 | Why uptake is higher | 2 | Partially Supported | Minor | Low |
| D-04 | Uptake does not rank resistance | 2 | Supported | none | Medium |
| E-01 | Edge cracks are hydrogen-induced | 1 | Supported | none | Medium |
| E-02 | Fewer, shorter cracks | 2 | Supported | none | High |
| E-03 | Cracks run through martensite | 2 | Partially Supported | Major | Medium |
| E-04 | Blunt and sharp tips | 1 | Supported | none | Low |
| E-05 | Quasi-cleavage in charged 316L | 1 | Supported | none | Medium |
| E-06 | 316plus void as HELP signature | 2 | Unsupported | Major | Medium |
| E-07 | 316L quasi-cleavage as HEDE | 2 | Unsupported | Major | Medium |
| E-08 | Less necking when charged | 1 | Supported | none | Medium |
| F-01 | Md30 values | 1 | Supported | none | High |
| F-02 | 316plus barely transforms; 316L does | 1 | Supported | none | High |
| F-03 | α′ within twins | 1 | Supported | none | Medium |
| F-04 | Transformation during uniform strain | 1 | Supported | none | Medium |
| F-05 | Hydrogen accelerates transformation | 2 | Unsupported | Minor | Medium |
| F-06 | SFE cannot explain difference | 1 | Partially Supported | Minor | Low |
| F-07 | One tenth per twin length | 2 | Supported | none | Medium |
| F-08 | Why 316plus transforms less | 2 | Partially Supported | Minor | Medium |
| G-01 | Enhanced hydrogen resistance | 2 | Partially Supported | Major | Medium |
| G-02 | Stability mainly controls resistance | 2 | Partially Supported | Major | Medium |
| G-03 | Martensite cracking more damaging | 2 | Unsupported | Major | Medium |
| G-04 | Design criterion | 2 | Partially Supported | Major | Medium |
| G-05 | Straddling −80 °C | 2 | Cannot Evaluate | Minor | Low |
| G-06 | Deep charging is another regime | 1 | Supported | none | High |
| G-07 | Low HEI against literature | 1 | Supported | none | Medium |
| G-08 | Raw-material saving | 1 | Supported | none | Medium |
| G-09 | Thinner vessel walls | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al. 2026 [33], arXiv:2604.08751v2 | full_text | confirmed |
| C-002 | Nohara et al. 1977 [36] | abstract | confirmed |
| C-003 | Eliasson and Sandström 2000 [49] | abstract | confirmed |
| C-004 | Ismer et al. 2010 [32] | abstract | confirmed |
| C-005 | Astafurova et al. 2023 [57] | abstract | confirmed |
| C-006 | Izawa et al. 2019 [30] | metadata | unverified |
| C-007 | Moriyama et al. 2024 [31] | metadata | unverified |
| C-008 | San Marchi 2005 [38] | none | unverified |
| C-009 | Odnobokova et al. 2023 [48] | abstract | confirmed |
| C-010 | Talonen et al. 2004 [43] | abstract | confirmed |
| C-011 | EN 10088-2 (1.4404 composition range) | none | unverified |
| C-012 | Liu and Lian 2021 [56] | abstract | confirmed |
| C-013 | Zhang et al. 2008 [29] | metadata | unverified |
| C-014 | Pu et al. 2019 [26] | metadata | unverified |
| C-015 | Lee et al. 2021 [60] | metadata | unverified |
| C-016 | Pontini 1997 [64] | metadata | unverified |
| C-017 | Nagao et al. 2018 [77] | metadata | unverified |
| C-018 | Astafurova et al. 2017 [58] | metadata | unverified |
| C-019 | Schramm 1975 [68] | metadata | unverified |
| C-020 | Luo et al. 2018 [65] | metadata | unverified |
| C-021 | Ogawa et al. 2026 [54] | metadata | unverified |

## Appendix C: Limits of this review

- The session's network settings blocked publisher, repository and laboratory hosts. Apart from [33] (read as a preprint), outside sources were read only as abstracts or not at all. [30], [31], [38], [29], [26], [54], [58], [60], [64], [65], [68], [77] and the EN composition range are unverified; no Major finding depends on them alone.
- References [26], [57], [58], [60]–[64], [66]–[77] were not read in full.
- Raw data are available only on request and were not seen. Image-based depths and values carry the stated reading uncertainties.
- Prices in G-08 were not checked.
