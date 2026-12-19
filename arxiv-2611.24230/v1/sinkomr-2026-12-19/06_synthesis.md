# Review of "Large Single Crystal Growth and Transport Properties of KCd4As3 and RbCd4As3"

| | |
|---|---|
| Paper | arXiv:2611.24230, version v1 (two-page short note, J. Phys. Soc. Jpn. format) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-19; no correction, retraction or ancillary files) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review; the intake question was not asked because the run was automated) |
| Method | OpenPaperReviewer 0.2.3 (commit 1fbbf50), unmodified |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification: partial. Every outside source was read at abstract level at most (publisher pages were blocked), and one source (the X-ray Data Booklet, C-009) could not be opened; statements resting on C-009 (C-02, the line overlap remark) are marked unverified and no verdict rests on it.

## 1. Summary

The paper reports flux growth of KCd4As3 (plates up to about 10 × 9 × 0.2 mm³) and RbCd4As3 (about 5 × 3 × 0.3 mm³) crystals from a Cd2As flux, a Laue pattern from one K crystal, EDX ratios, and Seebeck coefficient and resistivity of one crystal of each compound. The growth of centimeter-scale K plates, the negative Seebeck coefficient, the metal-like resistivity and the power-factor values are supported by the paper's own data. Two headline conclusions need narrowing: that Cd2As was "determined" to be the appropriate flux (the runs change the flux and the composition together, with one Cd-flux run), and that the PF "demonstrates" a high-performance thermoelectric (no thermal conductivity is measured, and PF is only plotted to 473 K). The quantitative single-crystal/polycrystal comparison is off: Fig. 2(b) gives ρa/ρp ≈ 0.42–0.47, not the stated 2/3, and the low- and high-temperature resistivity instruments disagree at 300 K by 15–20 %.

**In plain language.** The authors grew thin plate-like crystals of two metal-like arsenides, the larger ones about one centimetre across, and measured how they conduct electricity and heat-driven voltage. The crystals conduct like metals and carry current by electrons, and the measured "power factor" is promising. The paper does not measure heat conduction, so it cannot yet say the crystals are good thermoelectrics, and some of its explanations (why one crystal is more resistive than the other, why single crystals beat the polycrystal by a given factor) are not tested.

## 2. What the paper establishes

- **Crystals grown (B-01, B-03, C-01, C-04).** Plate-like KCd4As3 crystals up to about 10 × 9 × 0.2 mm³ and RbCd4As3 crystals of 5 × 3 × 0.3 mm³ were grown, with a sharp three-fold Laue pattern from a K crystal and structure type matching the literature (C-003). Sizes and compositions of the starting mixtures are clearly stated and match the ternary diagram of Fig. 1(a), which I checked.
- **Transport (D-01, D-02, D-03, D-04, E-01).** The Seebeck coefficient is negative at every plotted point for both crystals (−38 to −55 µV/K, 312–473 K), and the resistivities rise with temperature (RRR 37 and 11), with an approximately linear dependence. The Rb crystal is 2.1–2.4 times less resistive than the polycrystal of ref. 7.
- **Power factor (F-05).** The PF values of 0.49 and 0.58 mW/mK² follow from the plotted S and ρ (I recompute 0.48 and 0.58 ± 0.03).
- **Background (A-01, A-03, A-04).** The introductory statements on 143-Zintl thermoelectrics, Hall mobility and topology agree with the abstracts of the cited work.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Cd2As flux "determined" appropriate; size gain not separated from composition (B-02)

The conclusion in the abstract rests on one Cd-flux run (KAs:Cd:As = 1:8:2, 3 × 3 × 0.2 mm³, with KCdAs) and two Cd2As-flux runs that also differ in ratio (5 × 3 and 10 × 9 mm). The step in size from the Cd2As 1:3 run to the 1:1 run (factor about six in area) is much larger than the step from the Cd-flux run to the first Cd2As run (factor 1.7); the paper itself says the ratio was reduced towards stoichiometry to enlarge the crystals. No Cd-flux run near stoichiometry and no replicate is described, and the KCdAs by-product is not shown (B-04). The authors' best reply is that, counted as excess atoms over KCd4As3, the Cd-flux run (33 %) lies between the two Cd2As runs (53 % and 27 %) yet gave the smallest crystals and a KCdAs by-product, so the flux itself matters. That is evidence in their favour, and is why the verdict is Partially Supported, but it does not isolate the flux: the Cd-flux size is a "typical size" while the Cd2As sizes are the grown sizes (p. 1, growth paragraph), the compositions also differ in As content, and each composition is a single run. What stands: Cd2As flux at KCd4As3:Cd2As = 1:1 gave KCdAs-free plates of about 10 × 9 × 0.2 mm³. What would resolve it: a Cd-flux growth at K:Cd:As = 1:5:3, replicate runs, and a diffraction pattern of each product.

#### I-2: "High-performance" and "maximum PF" are not shown (F-07)

The closing sentence of the paper (the abstract does not use the term) concludes that the PF of 0.58 mW/mK² is "demonstrating its promising potential as a high-performance thermoelectric material". No thermal conductivity or ZT is measured, PF(T) is not plotted, and the highest temperature is 473 K, so "maximum" is the end of the measured range (from the plotted values the PF levels off at 0.58 above about 425 K). A PF of this size is comparable to that of the best 143 compound of ref. 2 (0.52 mW/mK² at 797 K, ZT 0.53; C-002), which supports "promising". The authors' reply that the family has a low thermal conductivity concerns the lattice part only: from the Wiedemann–Franz relation (verifier's estimate, from the plotted S and ρ) the electronic κ of the crystal is about 2.5 W/mK at 472 K, which caps ZT at about 0.11 (0.18 for a smaller Lorenz number), so high performance at 472 K is not merely unmeasured but unlikely. What stands: PF ≈ 0.58 ± 0.03 mW/mK² at 473 K, 2.5 times the polycrystal. What would resolve it: in-plane κ and ZT of the crystal.

## 4. Minor and cosmetic points

- A-02: the ZT values 0.53 and 0.43 belong to Cu-doped RbZn4−xCuxAs3 (797 K) and Zn-doped RbCd4−xZnxAs3 (x = 0.4, 620 K), not to the undoped compounds named (C-001, C-002).
- A-05, C-03, E-05, F-03: numbers or sizes from earlier work (Na crystal sizes, lattice constants of earlier reports, effective-mass ratios) are in publisher text that could not be opened; verdict Cannot Evaluate.
- B-04: the KCdAs by-product is not shown by any data.
- B-05: "centimeter-order" for ACd4As3 holds for K only; Rb is 5 × 3 mm.
- C-02: EDX "±0.01" on atomic ratios and "stoichiometric" for K = 1.03(1); K Kα and Cd Lβ lines lie close in energy (not verified, C-009).
- D-05: K above Rb in resistivity holds above 300 K only; below 300 K the two curves coincide within about 5 %; the instruments differ at 300 K by +15 % (K) and −18 % (Rb).
- E-02, E-03, E-04: 3/2 is a lower bound for blocked c-axis conduction (effective-medium value 2); Fig. 2(b) gives ρa/ρp = 0.42–0.47, not "approximately 2/3"; grain-boundary suppression is untested.
- F-01, F-02, F-04: carrier density, effective mass of K and the alkali-mass trend are inferred without Hall or mass data.
- F-06: the PF ratio is 2.5, not "approximately three".
- No data-availability statement; no uncertainty on S, ρ, PF or RRR.
- Cosmetic: the unit "mm" in "10 × 9 × 0.2 mm" lacks the superscript 3; Fig. 1(a) circles are not labelled with their compositions; no scale in the Fig. 1 caption.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns were given.

## 6. References

- Ref. 7 (C-001, abstract): supports in part. ZT = 0.43 and μH = 2.0 × 10³ cm²/Vs appear in the abstract, but the ZT is for x = 0.4 at 620 K; the effective-mass ratio and lattice constants could not be read.
- Ref. 2 (C-002, abstract): supports in part (ZT 0.53 is for Cu-doped RbZn4As3 at 797 K).
- Ref. 14 (C-003, abstract): supports the structure type for both compounds; lattice constants not read.
- Refs 8, 9, 12 (C-004 to C-006, abstract): the topological statements are supported; the effective-mass ratio could not be checked.
- Records for all 14 references match as cited; no notices were found (refs 2, 7, 8, 9, 12, 14 are in the table of sources; the other eight were re-checked by record only in Phase 7).
- Outside sources used only by the review (C-007, C-008, abstract level): C-007 supports only that flux choice is reasoned in the literature; C-008 supports only that the techniques for the transport properties behind zT are reviewed (its abstract does not name κ; a statement to that effect was corrected in Phase 7).

## 7. Methods

- Growth: clearly described temperature program and compositions; comparison between fluxes thin (I-1).
- Characterization: clean Laue pattern from one K crystal; lattice constants plausible; EDX uncertainty too small; no Laue for Rb.
- Transport: the signs of S and dρ/dT are robust; the magnitudes of ρ depend on the instrument (15–20 %) with no stated uncertainty.
- Comparison with the polycrystal: sample differences are not controlled; the 3/2 factor is a bound.
- No data availability statement.

## 8. What would settle the open questions

In order of decisiveness (the first two resolve the Major findings):

1. In-plane thermal conductivity and ZT of the RbCd4As3 crystal over 300–473 K or higher (I-2).
2. A Cd-flux growth at K:Cd:As = 1:5:3 with replicates, plus an XRD pattern of the by-product and the product of each flux (I-1).
3. Both crystals measured in both resistivity setups over 250–350 K, with the geometric uncertainty (D-05, F-05).
4. Hall measurements on the same crystals (F-01, F-02) and ρc on a thick crystal (E-02).
5. Laue or rocking-curve data for the Rb crystal and the largest K crystal (B-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Large-size KCd4As3 and RbCd4As3 single crystals were grown using the flux method | established |
| B-02: Cd2As is the appropriate flux, giving centimeter-size KCd4As3 | established in part |
| D-02: metal-like resistivities | established |
| D-01: negative Seebeck coefficients, n-type | established |
| F-05: PF = 0.49 and 0.58 mW/mK² at 472 K | established |
| F-07: maximum PF and promising high-performance potential | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 143-Zintl phase compounds AM4 X3 (A: alkali metal, M: transi… | 1 | Supported | none | Medium |
| A-02 | the dimensionless ﬁgure-of-merit (ZT = S 2 T/ρκ) of 0.53 and… | 1 | Partially Supported | Minor | Medium |
| A-03 | the 143-Zintl phases also present extremely high Hall mobili… | 1 | Supported | none | Medium |
| A-04 | NaCd4 As3 has been proposed as a topological insulator and ﬁ… | 1 | Supported | none | Medium |
| A-05 | Thus far, NaZn4 As3 and NaCd4 As3 single crystals have been … | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Large-size KCd4 As3 and RbCd4 As3 single crystals were grown… | 2 | Supported | none | Medium |
| B-02 | Appropriate ﬂux for growing single crystals was determined t… | 2 | Partially Supported | Major | Medium |
| B-03 | Larger single crystals were obtained from a starting composi… | 1 | Supported | none | Medium |
| B-04 | However, KCdAs was precipitated as an extra phase inhibiting… | 1 | Unsupported | Minor | Medium |
| B-05 | In this study, we demonstrate that single crystals of ACd4 A… | 2 | Partially Supported | Minor | High |
| C-01 | Single crystals of KCd4 As3 and RbCd4 As3 crystallized in th… | 1 | Supported | none | Medium |
| C-02 | EDX measurements on the single KCd4 As3 and RbCd4 As3 crysta… | 1 | Partially Supported | Minor | Medium |
| C-03 | the lattice constants of KCd4 As3 and RbCd4 As3 were determi… | 1 | Cannot Evaluate | Minor | Low |
| C-04 | The back-reﬂection Laue X-ray photograph demonstrated a thre… | 1 | Supported | none | Medium |
| D-01 | The Seebeck coeﬃcients of the KCd4 As3 and RbCd4 As3 single … | 1 | Supported | none | High |
| D-02 | The KCd4 As3 and RbCd4 As3 crystals exhibited metal-like tem… | 1 | Supported | none | High |
| D-03 | The electrical resistivities along the a-axis were linear fu… | 1 | Supported | none | Medium |
| D-04 | The values of RRR, deﬁned as ρa (300 K)/ρa (5 K), were 37 an… | 1 | Supported | none | Medium |
| D-05 | KCd4 As3 single crystal exhibited a higher electrical resist… | 1 | Partially Supported | Minor | Medium |
| E-01 | The RbCd4 As3 single crystal exhibited a smaller electrical … | 1 | Supported | none | High |
| E-02 | The electrical resistivity in the polycrystalline sample (ρ … | 1 | Partially Supported | Minor | Medium |
| E-03 | In fact, the electrical resistivity along the a-axis in sing… | 1 | Contradicted | Minor | Medium |
| E-04 | Slight downward deviation might be due to the suppression of… | 1 | Unsupported | Minor | Medium |
| E-05 | The anisotropic conduction was supported by the band calcula… | 1 | Cannot Evaluate | Minor | Low |
| F-01 | The magnitudes of the Seebeck coeﬃcients including that of p… | 1 | Partially Supported | Minor | Medium |
| F-02 | possibly attributable to the heavier eﬀective mass of KCd4 A… | 1 | Unsupported | Minor | Medium |
| F-03 | The eﬀective mass of NaCd4 As3 8, 9) is approximately twice … | 1 | Cannot Evaluate | Minor | Low |
| F-04 | suggesting that the eﬀective mass increases with decreasing … | 1 | Unsupported | Minor | Medium |
| F-05 | At T = 472 K, the power factors of the KCd4 As3 and RbCd4 As… | 2 | Supported | none | Medium |
| F-06 | The PF of single crystal RbCd4 As3 was approximately three t… | 2 | Partially Supported | Minor | High |
| F-07 | RbCd4 As3 delivered the maximum PF (0.58 mW/mK2 ) at T = 472… | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ono et al., Acta Mater. 307, 121968 (2026) (ref. 7) | abstract | confirmed |
| C-002 | Ono et al., ACS Omega 8, 42900 (2023) (ref. 2) | abstract | confirmed |
| C-003 | He, Tyson, Bobev, Inorg. Chem. 50, 8375 (2011) (ref. 14) | abstract | confirmed |
| C-004 | Wang et al., Phys. Rev. B 102, 115122 (2020) (ref. 8) | abstract | confirmed |
| C-005 | Yang et al., Appl. Phys. Lett. 125, 203101 (2024) (ref. 9) | abstract | confirmed |
| C-006 | Sachdeva, Kumar, Singh, AIP Conf. Proc. 3044, 050006 (2024) (ref. 12) | abstract | confirmed |
| C-007 | Kanatzidis, Pöttgen, Jeitschko, Angew. Chem. 44, 6996 (2005) | abstract | confirmed |
| C-008 | Borup et al., Energy Environ. Sci. 8, 423 (2015) | abstract | corrected |
| C-009 | Thompson et al., X-ray Data Booklet, LBNL (2009) | none | unverified |

## Appendix C: Limits of this review

- Publisher pages (ACS, Elsevier, APS, AIP) were blocked, so every outside source was read at abstract level; numerical values inside earlier work (lattice constants, effective-mass ratios, sizes of Na crystals) were not reached (A-05, C-03, E-05, F-03: Cannot Evaluate).
- The X-ray Data Booklet could not be opened (C-009), so the remark on K Kα/Cd Lβ is unverified.
- Values read from Fig. 2 have the uncertainties stated in each block (±1 µV/K, ±0.1 µΩm, ±5 K); no raw data are available.
- The paper has no supplementary material; none was missing.
- Only four of the paper's fourteen references were deep-dived (7, 2, 14, 8); the other ten were checked for records only, and refs 9 and 12 at abstract level.
