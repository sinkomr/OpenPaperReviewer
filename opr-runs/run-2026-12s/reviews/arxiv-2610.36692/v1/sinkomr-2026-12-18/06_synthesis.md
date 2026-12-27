# Review of "Fracture Mechanics and Self-Healing in Molecular Crystal Resonators for Lasing"

| | |
|---|---|
| Paper | arXiv:2610.36692, version v1 |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-18) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The supplementary information (Supplementary Table 1, Figs. 1–19, Note 2, videos 1–5) was not supplied and has no ancillary files on arXiv; claims whose evidence is only there are marked Cannot Evaluate. Outside sources: refs. 27, 10 and 9 were opened in full text; refs. 4, 6, 8 and 32 and the confocal-microscopy benchmark source could not be reached (publisher hosts blocked) and are unverified; refs. 36, 35, 31, 34, 30, 15, 16–18 and 11 were checked as Crossref records only, and refs. 33 and 28 (books) were not looked up. Phase 7 re-opened refs. 27, 10 and 9 and confirmed every quotation used.

## 1. Summary

The paper pushes micrometre-sized HDMAC crystals apart with an AFM tip, pushes the pieces back together, and reports that the crack is no longer visible, that guided fluorescence still crosses the joint (≈ 80% of the pre-crack output in one waveguide), that a Fabry–Pérot mode comb that vanished on cracking returns in one resonator, and that the healed region is somewhat softer than pristine crystal. These observations are real and clearly shown for the crystals imaged. What does not stand as written is the framing: that this demonstrates self-healing as restored interface integrity (no strength of the rejoined interface is measured, and the crack-closure and optical evidence cannot tell bonding from close contact), that the crystals are "for Lasing" (no lasing is shown), that "fracture mechanisms" are identified (cracks are labelled by shape), and that the three measurements, on different crystals, make a "comprehensive assessment". Several numbers in the text do not follow from the paper's own data: the six-waveguide mean, the efficiency equation, the unit-cell conversion and the "50% greater" penetration depth. The most important single reason is that the central word, healing, is supported by evidence that the closest benchmark in the field (ref. 10) says is insufficient on its own.

**In plain language.** The authors broke tiny organic crystals with a needle, pressed the pieces back together, and showed that light still travels through the joint and that a pattern in the emitted light comes back. That is a nice demonstration of rejoining. But they did not test how strong the joint is, they did not show that these crystals act as lasers, and several of the numbers they quote do not add up. The claims should be narrowed to what the images and spectra show.

## 2. What the paper establishes

- Tip-induced cracks and fractures can be made in HDMAC microcrystals and the pieces can be re-aligned and pressed together so that the crack is not visible optically and only faintly in FESEM (B-01, B-02, B-03, B-05); residual steps of ≈ 16 nm and ≈ 36 nm and an offset of ≈ 250 nm are reported, not hidden (C-07, D-06).
- In a 271 µm waveguide, guided FL still reaches the far end after healing at ≈ 79% of the pre-crack peak (C-01, C-03, C-05), about 1 dB.
- In a 31 × 28 × 1.8 µm³ plate, the mode comb (FSR 17.8 nm) is nearly absent in the cracked state and returns at the same wavelengths after healing (D-02, D-03, D-04).
- Indentation shows the healed region carries load elastically but is softer: modulus ≈ 69% ± 10% and hardness ≈ 50% of pristine, 21% deeper at the same load (E-02, E-03).
- The structure and facets are those of the cited literature (A-01, A-02), and the literature values for earlier healing efficiencies are quoted correctly (F-06, F-07).
- Methods done well: crystals are imaged before and after in the same instrument (optical, FESEM, AFM), step heights and offsets are quoted, the paper's own Discussion carries sensible caveats (efficiency depends on crack type), and the figures are quantitatively readable.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form its evidence supports.

### 3.2 Major

#### I-1: Healing as restored interface strength is not shown (B-06, B-08, E-04)

The abstract's "We demonstrate the self-healing capability" (B-08) rests on crack disappearance in optical images and FESEM (Fig. 3), optical transmission (Fig. 4c), a mode comb (Fig. 5k) and indentation (Fig. 6). None measures whether the re-joined interface carries load. The one direct test, pushing healed crystals S1 and S2 (for S2 "in lateral (horizontal) and vertical directions", p. 7), is in unsupplied videos, records no force and as described could not tell bonding from contact (B-06). The indentation result is that the healed region is 21% deeper, ≈ 69% of the modulus and ≈ 50% of the hardness: a softer region, which the paper reads as "mechanical integrity" (E-04). The process is manual, not autonomous: fragments are aligned by hand and pressed with the tip (the paper reports immediate healing after a small push, p. 6, so the hours of constant compression that its Introduction criticises in earlier crystals, p. 2, are not needed). The paper does state the lower modulus and greater penetration (pp. 11, 13), but the Discussion calls the changes "slight variations in elastic modulus and hardness" although hardness is halved. Ref. 10 reports that a crack can vanish visually at 49% strength recovery and says mechanical tests are needed [C-002]. What stands: fragments rejoin into optically functional crystals with faint seams. What would resolve it: load-to-failure (tensile or shear) tests of healed against pristine crystals with the fracture path, on a counted set of crystals, and the supplementary videos with the push direction (B-07 asks for the count).

#### I-2: The "comprehensive assessment" and "fair evaluation" are not delivered (F-01, F-02)

The three measurements are on different crystals, no quantity combines them, none measures strength, and the paper itself says no single number can be given while quoting 80% and 88.5%. The Discussion presents the combination of techniques as a recommendation (p. 13); what is not shown is that such an assessment was established. The optical metric is a single before/after ratio with no uncertainty or control, and its equation is printed inverted (C-02, F-03). What would resolve it: all three measurements plus a strength test on the same crystals.

#### I-3: Lasing is not shown (D-05)

The title and abstract tie the work to lasing, but the spectra are spontaneous emission under a CW diode, with no pump dependence, threshold or linewidth narrowing. The abstract and p. 4 hedge ("essential for", "potential for"), but the title ("for Lasing") and the Results' "microcrystal lasers" (p. 9) do not. Ref. 27 shows lasing in HDMAC microwires and microdisks under pulsed pumping [C-001], not in these plates or in healed crystals. What stands: passive FP modes recover. What would resolve it: pulsed pump-power series on pristine, cracked and healed crystals.

#### I-4: Generality across orientations is stated beyond what is shown (B-09)

Healing "along the (010) and (001) planes … across distinct crystal orientations" rests on crystal C (both planes) and crystal B (broken (010) surfaces) with plane labels on optical images; no other crystal's crack plane is named, so (001) has one crystal. The text elsewhere describes the cracks as perpendicular to those planes. What would resolve it: several crystals per orientation with indexed fracture surfaces.

#### I-5: "Fracture mechanisms" are labels (B-10)

Five crystals are named with a bone-fracture taxonomy (transverse, longitudinal, oblique, avulsion). The Fig. 1 caption and the Discussion call them "proposed" (pp. 2, 12), but the abstract says "we identify". No force, stress, crack path against the lattice or growth is given, forces are not recorded, and "fracture mechanics" in the title is not measured. What would resolve it: calibrated loading and crack-path analysis.

#### I-6: Interior healing from confocal slices (E-01)

Seven FL slices 257 nm apart cannot resolve layers: an ideal confocal axial resolution at NA 0.9–0.95 is ≈ 0.5–0.6 µm (calculation in the claim block; NA not stated), and FL does not report bonding. What stands is that no resolvable crack signal is seen in the deeper slices of one crystal. What would resolve it: a cross-section of a healed crystal.

## 4. Minor and cosmetic points

- Equation for efficiency is inverted: as printed it gives ≈ 126% for Fig. 4c (C-02).
- Six waveguides with range 32–99% cannot have a mean of 88.5% (maximum ≈ 88%) (C-04). The individual values are in the unsupplied supplement.
- 36 nm is ≈ 30 cells along a (12.1 Å), not b, and "≈23,994 unit cells in the c-axis" is off by 10³ (C-08); 23,994 × c = 30.0 µm, so it counts cells along a 30 µm length.
- Discussion states "approximately 50% greater penetration depth"; the paper's own depths differ by 21% (E-05).
- The ± in the indentation values is undefined and the healed spread is larger than quoted; hardness uses maximum depth; "HDBP" appears in the nanoindentation Methods; the Sader method is cited for InvOLS (E-02).
- The printed FSR and thickness need a group index ≈ 7 (n = 1.8 in ref. 27); the FP assignment is in the unsupplied supplement (D-01).
- The "stronger" interaction along (001) differs by 0.4 kJ/mol, and the mechanism (E-06, E-07) is a hypothesis without a control; the cutoff is 10 kcal/mol in the Methods and 10 kJ/mol in the caption.
- Attribution of the efficiency spread to scattering (C-06), of the macrocrystal failure to crack pathways (F-05), and of lifetime benefits (F-09) is asserted.
- "Down to submicron and nanoscale dimensions" (Introduction, p. 3) is not supported by any crystal dimension in the main text (smallest 1.8 µm); the Discussion itself says "a few microns", and no conclusion depends on the phrase (F-04, Minor after Phase 7).
- The success rate ("nearly all") has no count (B-07); the macrocrystal and same-packing statements are in the supplement (A-03, B-11).
- Cosmetic: "Fig. 2h" does not exist; the 36 nm step is cited to Fig. 4d (it is 4e); "2-hydroxyacetophenone (912 mg, 806.5 mL)"; ref. 35 year 2008 against the record's 2009; the hardness equations are cited to a textbook and a paper on a flexibility figure of merit (refs. 33, 34).
- "Largely unexplored" overstates novelty slightly: ref. 9 already shows retained SHG in healed organic crystals at mm scale (F-08).

## 5. Concerns raised at intake

Not applicable: standard review; the intake question was not asked because the run is automated.

## 6. References

- Ref. 27 (Wang et al.): opened in full text. Supports in part: shows HDMAC lasing in microwires and microdisks, not in plates or healed crystals; the FP cavity across thickness is not in it [C-001].
- Ref. 10 (Al-Handawi et al.): opened in full text. Supports (the 6.7% and 67% values) and gives the field's benchmark for assessing healing [C-002].
- Ref. 9 (Mondal et al.): opened in full text. Supports the millisecond-healing statement [C-003].
- Refs. 4, 6, 8 (healing-efficiency numbers and the autonomous-healing example) and 32 (Oliver–Pharr): publisher hosts could not be reached, unverified. Refs. 36, 35, 31, 34, 30, 15 and 16–18: only their Crossref records were checked (titles and years match, apart from ref. 35's year). The records of 32 of the 33 DOI-bearing references match their reference text; ref. 35's year is off by one.

## 7. Methods

Sound: routine structure, imaging before and after, quoted step heights. Gaps: procedure and loading are manual and unrecorded; no strength test; the efficiency metric has no repeats or control and an inverted equation; n = 1 per modality; confocal sectioning below resolution; nanoindentation calibration and ± undefined; data only "on request" (05_methods.md, Topics 1–8).

## 8. What would settle the open questions

1. Load-to-failure tests of healed against pristine crystals, with failure locations, on a counted set (settles I-1, the smallest set that would resolve the main concern).
2. Pulsed pump-power series of pristine, cracked and healed crystals (I-3).
3. All three optical, resonator and mechanical measurements on the same crystals, with repeats and an untouched control (I-2).
4. Several crystals per crack orientation with indexed fracture surfaces (I-4); a sub-micron example if the scale statement is kept (F-04).
5. The supplement: the six efficiencies, the continuity videos, thickness-versus-FSR, the macrocrystal figure.
6. A cross-section of a healed crystal (I-6).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-08: "We demonstrate the self-healing capability of these crystals" | established in part |
| B-09: healing along (010) and (001), "versatility" | established in part |
| B-10: "we identify different fracture mechanisms" | established in part |
| C-05: "retaining their optical waveguiding" | established |
| D-03: "resonator properties, which are essential for lasing applications" | established |
| D-05: "potential for mechanically resilient self-healing micro lasers" | established in part |
| F-01: "comprehensive assessment of healing efficiency" | established in part |
| F-02: "fair evaluation of the recovery of structural integrity and photonic functionality" | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The single-crystal X-ray structure of the HDMAC crystal showed the mon… | 1 | Supported | none | Medium |
| A-02 | the facets were found to be (100), (010), and (001), which matched the… | 1 | Supported | none | Medium |
| A-03 | despite possessing the same crystallographic packing as the microcryst… | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | we employ a mechanophotonic approach to induce microscale cracks and c… | 1 | Supported | none | High |
| B-02 | when the side of the crystal was pushed inward with the cantilever tip… | 1 | Supported | none | Medium |
| B-03 | The FESEM micrograph revealed a nearly seamless repair of the oblique … | 1 | Supported | none | Medium |
| B-04 | The FESEM images established the self-healing of the fragments and the… | 2 | Partially Supported | Minor | Medium |
| B-05 | FESEM imaging revealed seamless healing of the oblique cracks along bo… | 1 | Supported | none | Medium |
| B-06 | The entire microcrystal moved as a single body without separation at t… | 2 | Cannot Evaluate | Major | Low |
| B-07 | nearly all the microcrystals successfully healed when the cracked surf… | 2 | Cannot Evaluate | Minor | Low |
| B-08 | We demonstrate the self-healing capability of these crystals | 2 | Partially Supported | Major | Medium |
| B-09 | HDMAC microcrystals exhibit self-healing of cracks introduced along th… | 2 | Partially Supported | Major | Medium |
| B-10 | Furthermore, we identify different fracture mechanisms | 2 | Partially Supported | Major | Medium |
| B-11 | self-healing was not observed in macrocrystals | 1 | Cannot Evaluate | Minor | Low |
| C-01 | showed a slight decrease in intensity after healing compared to the in… | 1 | Supported | none | High |
| C-02 | where s1 and s2 represent the areas under the guided FL spectra collec… | 1 | Contradicted | Minor | High |
| C-03 | The calculation indicated a healing efficiency of approximately 80% | 1 | Supported | none | Medium |
| C-04 | The healing efficiency ranged from 32% to 99%, with an average value o… | 1 | Contradicted | Minor | High |
| C-05 | retaining their optical waveguiding | 2 | Supported | none | Medium |
| C-06 | Variation in the measured healing efficiency arises due to light scatt… | 1 | Unsupported | Minor | Medium |
| C-07 | The tapping mode AFM topographic image revealed a step height of ≈36 n… | 1 | Supported | none | Medium |
| C-08 | This height mismatch corresponds to a displacement of ≈30 unit cells i… | 1 | Contradicted | Minor | High |
| D-01 | The free spectral range (FSR) increased with decreasing crystal thickn… | 2 | Cannot Evaluate | Minor | Low |
| D-02 | the FL spectrum exhibited a pronounced suppression of the optical reso… | 1 | Supported | none | Medium |
| D-03 | and resonator properties, which are essential for lasing applications | 2 | Supported | none | Medium |
| D-04 | the healed crystal fully recovered its FP resonance characteristics, w… | 2 | Supported | none | Medium |
| D-05 | highlighting HDMAC microcrystals’ potential for mechanically resilient… | 3 | Partially Supported | Major | High |
| D-06 | AFM topography of the healed region revealed a ≈16 nm step defect at t… | 1 | Supported | none | Medium |
| E-01 | substantial healing of the interior of the crystal was observed | 2 | Partially Supported | Major | Medium |
| E-02 | yielded a Young's modulus (E) of 2.15 ± 0.13 GPa and hardness (H) of 0… | 2 | Partially Supported | Minor | Medium |
| E-03 | The healed region exhibited a lower modulus, corresponding to approxim… | 1 | Supported | none | Medium |
| E-04 | provide complementary evidence of mechanical integrity in the healed r… | 2 | Partially Supported | Major | Medium |
| E-05 | the healed regions exhibit approximately 50% greater penetration depth… | 1 | Contradicted | Minor | High |
| E-06 | a stronger interaction of approximately −36.8 and 45.2 kJ mol−1 along … | 1 | Partially Supported | Minor | Medium |
| E-07 | are one of the driving forces contributing to the self-healing propert… | 2 | Unsupported | Minor | Medium |
| F-01 | establish a comprehensive assessment of healing efficiency by integrat… | 2 | Partially Supported | Major | Medium |
| F-02 | This multifaceted approach enables fair evaluation of the recovery of … | 2 | Partially Supported | Major | Medium |
| F-03 | We used optical loss as a quantitative metric to evaluate healing effi… | 2 | Partially Supported | Minor | Medium |
| F-04 | down to submicron and nanoscale dimensions | 2 | Unsupported | Minor | Medium |
| F-05 | whereas macro crystals (> 500 μm) did not exhibit healing under severe… | 1 | Unsupported | Minor | Medium |
| F-06 | exhibited a meager ~6.7% healing efficiency | 1 | Supported | none | Medium |
| F-07 | healing via rapid recombination of crystal fragments in just milliseco… | 1 | Supported | none | Medium |
| F-08 | the mechanisms and repair of microscopic cracks and fractures in organ… | 1 | Partially Supported | Minor | Medium |
| F-09 | this work offers new opportunities for developing self-repairing and r… | 1 | Unsupported | Minor | Medium |

Counts: 17 Supported, 13 Partially Supported, 5 Unsupported, 4 Contradicted, 5 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang et al., Sci. Rep. 4, 7011 (2014) (ref. 27) | full_text | confirmed |
| C-002 | Al-Handawi et al., Nat. Commun. 15, 8095 (2024) (ref. 10) | full_text | confirmed |
| C-003 | Mondal et al., Nat. Commun. 14, 6589 (2023) (ref. 9) | full_text | confirmed |
| C-004 | Oliver and Pharr, J. Mater. Res. 19, 3 (2004) (ref. 32) | metadata | unverified |
| C-005 | Pawley (ed.), Handbook of Biological Confocal Microscopy, 3rd ed. (2006) | metadata | unverified |
| C-006 | Commins, Hara, Naumov, Angew. Chem. Int. Ed. 55, 13028 (2016) (ref. 4) | metadata | unverified |
| C-007 | Commins et al., Chem. Sci. 11, 2606 (2020) (ref. 6) | metadata | unverified |
| C-008 | Bhunia et al., Science 373, 321 (2021) (ref. 8) | metadata | unverified |
| C-009 | Lee et al., Cryst. Growth Des. 4, 279 (2004) (ref. 36) | metadata | unverified |
| C-010 | Spackman and Jayatilaka, CrystEngComm 11, 19 (2009; printed 2008) (ref. 35) | metadata | unverified |
| C-011 | Sader et al., Rev. Sci. Instrum. 83 (2012) (ref. 31) | metadata | unverified |
| C-012 | Peng and Snyder, Science 366, 690 (2019) (ref. 34) | metadata | unverified |
| C-013 | Spackman et al., J. Appl. Crystallogr. 54, 1006 (2021) (ref. 30) | metadata | unverified |
| C-014 | Commins, Al-Handawi, Naumov, Nat. Rev. Chem. 9, 343 (2025) (ref. 15) | metadata | unverified |
| C-015 | Bigham-Sadegh and Oryan, Int. Wound J. 12, 238 (2014) (ref. 16) | metadata | unverified |
| C-016 | Pérez-Cano et al., J. Pers. Med. 14, 376 (2024) (ref. 17) | metadata | unverified |
| C-017 | Choi et al., J. Yeungnam Med. Sci. 38, 289 (2021) (ref. 18) | metadata | unverified |
| C-018 | Ding et al., Nat. Mater. 25, 285 (2025) (ref. 11) | metadata | unverified |
| C-019 | Landau et al., Theory of Elasticity (2012) (ref. 33) | none | unverified |
| C-020 | Chandrasekar, Mechanophotonics for organic photonic integrated circuits (2024) (ref. 28) | none | unverified |

## Appendix C: Limits of this review

- The supplementary information was not supplied and no ancillary files exist; five claims are Cannot Evaluate for that reason (A-03, B-06, B-07, B-11, D-01), and the six-waveguide values, raw spectra, continuity videos and thickness series could not be read.
- Refs. 4, 6, 8, 32 and the confocal-microscopy handbook could not be reached (publisher hosts blocked), and ref. 36 was not opened; the 6.7% and 67% values were checked against ref. 10 only.
- The confocal axial-resolution estimate assumes an NA of 0.9–0.95 (not given in the paper) and an ideal pinhole; the group-index and FSR checks use the thickness printed in Fig. 5i.
- Values read from plots (Figs. 4c, 5k, 6d) have reading uncertainties of a few percent of full scale.
- The nanoindentation and confocal standards in P-28 to P-30 are marked unverified judgement.
- No concerns were given; this standard review looked at all claims equally.
