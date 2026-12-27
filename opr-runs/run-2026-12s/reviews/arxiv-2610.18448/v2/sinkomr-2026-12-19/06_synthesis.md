# Review of "Substrate-controlled epitaxial-like growth of photochromic yttrium oxyhydride thin films"

| | |
|---|---|
| Paper | arXiv:2610.18448, version v2 (journal reference given on the preprint page: Surface & Coatings Technology 540 (2026) 133981) |
| Notices on the paper | none found on the arXiv page; the publisher page could not be opened (network refused), so a notice there was not checked |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The Supporting Information (Fig. S1 to S5, Table S1) was not available to this review. Of the six outside references the argument leans on, five could not be opened beyond their bibliographic records (publisher hosts refused) and one (ref. [19]) was read as an abstract only. See Appendix C.

## 1. Summary

The paper grows yttrium oxyhydride (YHO) films by reactive sputtering of yttrium hydride and oxidation in air on YSZ(111), YSZ(100) and on amorphous substrates, and reports out-of-plane and in-plane orientation to the substrate with broad widths ("epitaxial-like"), composition by ERDA, and photochromic contrast and bleaching times. The structural findings hold as stated: both YSZ films are biaxially oriented with 3.5° to 4.2° rocking-curve widths and 10° to 13° in-plane widths, and the YSZ(100) film is largely relaxed with a residual in-plane compression of about 0.7 %. The observation that the epitaxial-like films do not show higher photochromic contrast than the polycrystalline ones holds for this small set. The finding that the effective bleaching time constant rises about fifty-fold with contrast for one film also holds. The inference that contrast is "governed primarily by composition" rests on five unreplicated films with no uncertainties, one non-optimised film carries the trend, and thickness, hydrogen content, ageing and microstructure are not separated from composition. That is the one Major finding. Several quantities in the structure section (crystallite sizes, uncertainties of lattice parameters) do not follow from the printed peak widths, and one row of Table 3 is internally inconsistent.

**In plain language.** The authors made thin films of a material that darkens in sunlight, on crystals and on glass, and looked at whether films with a more ordered, crystal-like arrangement darken more. They found the order was rough, and the films that were more ordered did not darken more. They say the amount of oxygen matters most; their data are consistent with that but five films are too few to show it. They also show that the time such a film takes to clear depends on how dark it got, so the clearing time is not a fixed number for the material.

## 2. What the paper establishes

- **Orientation and epitaxial-like growth (B-03, B-04, B-05, B-07).** Out-of-plane texture with FWHM 4.2° (YSZ(111)) and 3.5° (YSZ(100)), in-plane alignment to the substrate with φ widths 10° to 13° against 2.4° to 2.7° for the substrate, and a 60° rotated domain set on YSZ(111). The paper's own hedge "epitaxial-like" matches these widths. The out-of-plane lattice parameters (0.532 and 0.538 nm) reproduce from the printed peak positions.
- **Relaxation and strain of the YSZ(100) film (B-11).** The in-plane parameter 0.531 nm is 3 % above the substrate and 0.007 nm below the out-of-plane one: the film is largely relaxed and, for an elastic film, compressed in plane by roughly 0.7 %.
- **Substrate effect (B-16, B-13, B-14).** At identical conditions (T, pressure, power, H2/Ar), the YSZ(100) film is oriented with rod-like crystallites and the SiO2 film is nearly random with pyramidal grains; the (111) and (100) films also differ strongly in microstructure (SEM).
- **Composition measurement and consistency (C-02, C-06).** For four of five films the stated stoichiometries follow from the at.% values; the hydrogen content exceeds both common formulas in every film; a crystal-density check from the paper's own XRD and ERDA data gives voids of 7 % to 10 % in the YSZ films, inside the stated 3 % to 20 %.
- **Photochromic response (D-01, D-02, D-04, D-05, D-06, D-11, D-13).** All five measured films are transparent, darken and recover; contrast values reproduce from Fig. 5b; the lowest O/Y film has the highest contrast; the two epitaxial-like films are not systematically above or below the polycrystalline ones.
- **Bleaching kinetics (F-01, F-02, F-04).** For one film the effective bleaching time constant rises from about 3 to 240 min as the contrast reached rises from about 4 % to 27 %, with a semi-logarithmic fit of R² = 0.94 on values read from the figure. That is enough to show it is not a constant of that film.

Methods done well: the choice of HR-XRD measurements for epitaxy (out-of-plane, rocking curve, in-plane φ-scan) with the substrate widths shown as the instrument reference; the same-condition control of YSZ(100) against SiO2; the explicit hedges on Scherrer sizes, ERDA hydrogen loss and thickness uncertainties; and a coloration/bleaching series that varies illumination time.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Governed primarily by composition" rests on five unreplicated films (E-01)

The claim is in the abstract and the conclusions. The structure half is supported (D-13). The composition half has these limits, from the paper's own tables and figures.

- Five films, one per condition. ΔTr,n against O/Y gives r = −0.95 (n = 5, p about 0.01), but one non-optimised film (S-SiO-RT, O/Y 1.26, ΔTr,n 6 %) carries it; the four optimised films alone give r = −0.75 (about p = 0.25 with n = 4), and r = −0.67 if O/Y of S-SL-RT is 0.92 as the at.% of Table 3 imply (C-01). Three films with O/Y 0.79 to 0.82 have contrast 14 % to 17 %, and S-YSZ111 and S-SL-RT share O/Y 0.82 with 17 % and 15 %.
- No uncertainty on composition or contrast. ERDA hydrogen loss "can be significant" and the depth window is not stated. Fig. 6 shows ΔTr,n error bars (origin not stated) of ±0.7 % to ±4.4 % (S-SL-RT the largest, S-SiO-200C ±3 %), as large as some of the differences interpreted.
- ΔTr,n depends on a thickness normalisation that the paper does not write out (it refers to Ref. [3], not read; the paper itself calls the values "subject to considerable uncertainty"); from Table 4 it behaves as (t + 350 nm), shifting S-SL-RT from 11.8 to 15 against proportional scaling (D-10).
- Other variables are not separated from composition: hydrogen content (H/Y 1.85 to 2.38), ageing (ΔTr after four months; ERDA age unstated; fresh data not shown, D-08), thickness (325 to 550 nm), and each film is tuned near its own Pc for contrast, so structure is not independent of composition.
- Evidence from the literature, [51], [37] and [52] to [55], could not be read.

The paper itself states part of this: it calls the normalised values "subject to considerable uncertainty" and the Eg contribution one that "cannot be unambiguously separated from other compositional and microstructural effects" (p. 22), says ERDA hydrogen loss "can be significant" (p. 17), and says its density analysis does not establish a link to oxygen content (p. 19). The text on p. 22 is hedged ("This suggests ... remains the primary parameter"), as is the abstract ("indicating"), and the conclusion adds "within the investigated sample set" (p. 24). These hedges are why the finding is a narrowing and not a rejection. The review's own additions are the leverage of the one non-optimised film (which also differs from the others in temperature, pressure, H2/Ar and thickness, so it is not a clean composition test), the lack of any uncertainty on O/Y, and the fact that the conclusion on p. 24 drops the "suggests".

What stands: contrast does not follow crystalline order in this set, and O/Y is the best single predictor of the five. What would resolve it: films of one microstructure with O/Y varied, and one composition with microstructure varied, with repeats, composition and contrast measured at the same age. Verdict Partially Supported, Major, Medium confidence.

## 4. Minor and cosmetic points

- **Crystallite sizes (B-08, B-09, B-12).** Scherrer sizes do not follow from the labelled widths with one shape factor: 1.46° at 29.06° gives 5.6 to 6.2 nm (K = 0.9 to 1.0) against 7.8 nm; 0.47° at 33.25° gives 17.6 to 19.6 nm against 20 nm; the in-plane 1.4° at 33.73° gives 5.9 to 6.6 nm against 10 nm (so the ratio is about 3, not 2). The ordering is established. The statement that substrate crystallinity does not increase size conflicts with the larger size on YSZ(100).
- **Lattice-parameter uncertainties (B-01, B-10).** ±0.0005 nm is about ten times smaller than the spread between the two orders of one film (0.009 and 0.013 nm); the in-plane value would need a peak position known to 0.003°, for a 1.4° wide noisy peak. A realistic error is ±0.0015 nm or more; the compression conclusion stands.
- **Table 3, S-SL-RT row (C-01).** The at.% (Y 23.3, H 55.2, O 21.5) give O/Y 0.92, H/Y 2.37, O/H 0.39; the table lists 0.82, 2.23, 0.37. The abstract's upper bound of O/Y 0.82 either holds or is 0.92.
- **Critical pressure (A-01 to A-03).** The values of Pc are stated without the pressure series. The YSZ(111) value, 1.80 Pa, is the upper end of the explored range (0.65 to 1.80 Pa).
- **Pressure confound (B-16).** The two YSZ films differ by a factor 1.9 in deposition pressure, so their microstructure difference cannot be assigned to orientation alone.
- **Rotated domains (B-06).** The anion-sublattice explanation is untested; ordinary twin variants about [111] are not discussed. The fraction of the rotated set is not given.
- **Hydrogen (C-03).** The charge count H/Y + 2·O/Y of 3.5 to 4.5 requires non-hydride hydrogen; its form is not measured.
- **Porosity and density (C-05, C-07, C-08).** nY has no uncertainty and is measured after 7 % to 11 % lattice swelling; "leading to similar compositions" is stated although Section 3.2 says no density–oxygen correlation was established.
- **Ageing (D-07 to D-09).** Contrast was measured four months after deposition (not stated in the abstract); the fresh-film results are not shown; the attribution to oxidation and hydrogen loss is untested; the abstract's "These films ... 7 to 22 %" includes a non-optimised film (the optimised range is 14 % to 22 %).
- **Kinetics (F-01, F-03).** The definition of τb,eff was not available; values from Fig. 5b by single exponentials (33 and 21 min) differ from Table 4 (70 and 11 min); τ = 366 min exceeds the 30 min recovery window. Across samples the points deviate from the single-film line by factors 0.36 to 6.8, and S-SL-RT appears at τ = 8 min (Table 4) and about 24 min (series) at similar contrast.
- **Premise (G-03).** The "model system without grain boundaries" rationale is not met by films with 8 to 20 nm crystallites and 4° mosaic spread.
- **Cosmetic (Q-4, Q-11).** The film {420} peak is quoted at 2θ = 84.03°, the substrate's position (the film should be near 80°); 0.93 Pa in the text against 0.95 Pa in Table 1; Fig. 1g's 1.17 % mismatch is for the unmeasured precursor (the oxidised films have 3.5 % to 4.7 %, B-20).
- **Phase identification (B-02).** XRD alone cannot exclude a minority Y2O3-like phase on YSZ(111) (222 at 29.15° and 444 at 60.4° against film peaks at 29.06° and 60.12°); ERDA shows O/Y of about 0.8, so it is not the majority.

## 5. Concerns raised at intake

Not applicable: standard review (the run was automated and no concerns were given).

## 6. References

Six high-priority references were on the reading list: [3], [19], [56], [37], [30], [51]. Their publisher hosts were refused by the network or returned 403, and no open copy was reached. For [19] the abstract was read through the Crossref record; it confirms epitaxial YOxHy films and a UV-laser-induced insulator-to-metal transition, and is silent on substrates and on whether other epitaxial reports exist (citation verdict: supports in part). For [3], [56], [37], [30] and [51] only the record was confirmed (could not access). So the thickness law behind ΔTr,n, the definition of τb,eff, the relaxed-lattice range, the reference densities and the composition–contrast relation were not checked against their sources, and no verdict rests on them negatively. Of 54 references with a DOI, 53 records match; the one flagged difference was a spelling fold in the input, not in the paper (see Phase 1). No notices were found on any record. The paper's novelty statements (G-01, G-02) could not be checked.

## 7. Methods

HR-XRD epitaxy characterisation is sound in design (Topic 1); lattice-parameter uncertainties, Scherrer analysis and strain are a gap in reporting, though the conclusions survive (Topic 2); the structure-against-response comparison has one clean same-condition control and otherwise mixes pressure, thickness, H2/Ar and substrate, with one film per condition (Topic 3); ERDA compositions have no uncertainties and one inconsistent row (Topic 4); the contrast normalisation function is not written out (Topic 5); photochromic and bleaching measurements lack temperature, history, fresh-film data and a retrievable τb,eff definition (Topic 6); numbers recompute in most places with a few slips (Topic 7); data are "on request" and the Supporting Information was unavailable (Topic 8). Details in `05_methods.md`.

## 8. What would settle the open questions

1. Replicate films and uncertainties on composition (ERDA with depth window and hydrogen-loss bound) and on ΔTr, with ERDA and contrast measured on the same film at the same age; this is the smallest set that would resolve I-1.
2. A composition series at fixed microstructure and a microstructure series at fixed composition (for example the same O/Y on YSZ and on glass), to separate the two (I-1).
3. A pressure series on YSZ(111) extending above 1.80 Pa, and one YSZ(100) film at 1.80 Pa, to separate orientation from pressure and to locate Pc.
4. The fit parameters for Scherrer sizes, a Williamson–Hall separation, peak-position errors, and the twin fraction on YSZ(111).
5. The fresh-film photochromic data, the normalisation function with its source data, the definition and window of τb,eff, and the temperature and run history of the Fig. 6 series; a repeat of that series on a 200 °C film.
6. The Supporting Information; a corrected Table 3.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: epitaxial-like growth with mosaic spread ~3 to 4° | established |
| B-11: residual in-plane compressive strain, largely relaxed (YSZ(100)) | established |
| B-16: strong influence of substrate orientation on microstructure and texture | established, with the pressure confound noted for the (111) against (100) microstructure |
| D-13: no systematic improvement for the epitaxial-like films | established for this set |
| E-01: contrast governed primarily by composition | established in part |
| F-04: τb,eff rises exponentially with contrast, not an intrinsic constant | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | "Systematic optimisation" of the YSZ films | 1 | Partially Supported | Minor | Medium |
| A-02 | Pc values per substrate | 2 | Unsupported | Minor | Medium |
| A-03 | Pc increases with temperature and differs between orientations | 2 | Unsupported | Minor | Medium |
| A-04 | Thickness from ellipsometry | 1 | Supported | none | Medium |
| A-05 | Reference films optimised for photochromic performance | 1 | Supported | none | Medium |
| B-01 | Out-of-plane lattice parameters | 1 | Partially Supported | Minor | High |
| B-02 | Phase assignment | 1 | Supported | none | Medium |
| B-03 | Mosaicity values | 1 | Supported | none | High |
| B-04 | In-plane alignment | 2 | Supported | none | Medium |
| B-05 | Rotated domains on YSZ(111) | 1 | Supported | none | Medium |
| B-06 | Anion-sublattice explanation of the 60° domains | 1 | Unsupported | Minor | Medium |
| B-07 | Epitaxial-like growth (headline) | 2 | Supported | none | Medium |
| B-08 | Out-of-plane crystallite sizes | 1 | Partially Supported | Minor | Medium |
| B-09 | In-plane crystallite size and anisotropy | 1 | Partially Supported | Minor | Medium |
| B-10 | In-plane lattice parameter | 1 | Partially Supported | Minor | Medium |
| B-11 | Residual in-plane compressive strain and relaxation (headline) | 2 | Supported | none | Medium |
| B-12 | Temperature and substrate crystallinity do not increase crystallite size | 2 | Partially Supported | Minor | Medium |
| B-13 | SEM of the YSZ(111) film | 1 | Supported | none | High |
| B-14 | SEM of the YSZ(100) film | 1 | Supported | none | High |
| B-15 | Star-like features as 60° rotated crystallites | 1 | Supported | none | Medium |
| B-16 | Strong influence of substrate orientation (headline) | 2 | Supported | none | Medium |
| B-17 | H2/Ar ratio as the main difference between the two RT films | 1 | Unsupported | Minor | Medium |
| B-18 | Peak shift to lower angle from oxygen incorporation | 1 | Partially Supported | Minor | Medium |
| B-19 | S-YSZ100-2 has additional 111 and 222 reflections | 1 | Cannot Evaluate | Minor | Low |
| B-20 | Fig. 1g mismatch of 1.17 % | 1 | Partially Supported | Minor | Medium |
| C-01 | O/Y and O/H ranges for the optimised films | 1 | Partially Supported | Minor | Medium |
| C-02 | Hydrogen content exceeds both formulas | 1 | Supported | none | High |
| C-03 | Explanation of the hydrogen excess | 2 | Unsupported | Minor | Medium |
| C-04 | Impurity levels | 1 | Cannot Evaluate | Minor | Low |
| C-05 | Y atomic densities against SEM porosity | 2 | Partially Supported | Minor | Medium |
| C-06 | Porosity 3 % to 20 % | 1 | Supported | none | Medium |
| C-07 | nY as an indicator of precursor density | 2 | Partially Supported | Minor | Medium |
| C-08 | Comparable Y densities leading to similar compositions | 2 | Partially Supported | Minor | Medium |
| D-01 | Transparency from the edge to 2500 nm | 1 | Supported | none | High |
| D-02 | Transmittance 57 % to 82 % | 1 | Supported | none | High |
| D-03 | Transparency correlates well with oxygen content | 1 | Partially Supported | Minor | Medium |
| D-04 | Band gap 2.9 to 3.1 eV | 1 | Supported | none | Medium |
| D-05 | No clear correlation of Eg with composition | 1 | Supported | none | Medium |
| D-06 | All films photochromic, confirming YHO | 1 | Supported | none | Medium |
| D-07 | Photochromic range 7 % to 22 % | 1 | Partially Supported | Minor | Medium |
| D-08 | Contrast decreased with ageing | 1 | Unsupported | Minor | Medium |
| D-09 | Ageing attributed to oxidation and hydrogen loss | 1 | Unsupported | Minor | Medium |
| D-10 | Linear thickness dependence and normalisation | 1 | Partially Supported | Minor | Medium |
| D-11 | ΔTr,n range and highest contrast at lowest O/Y | 1 | Supported | none | Medium |
| D-12 | Eg of S-YSZ111 and its contrast | 1 | Unsupported | Minor | Medium |
| D-13 | No systematic improvement for the epitaxial-like films (headline) | 2 | Supported | none | Medium |
| E-01 | Contrast governed primarily by composition (headline) | 2 | Partially Supported | Major | Medium |
| E-02 | Composition set by precursor density and deposition pressure | 2 | Unsupported | Minor | Medium |
| E-03 | Substrate and temperature coupled to response through precursor density, oxidation and composition | 2 | Partially Supported | Minor | Medium |
| E-04 | Earlier reports show no texture-contrast correlation | 1 | Cannot Evaluate | Minor | Low |
| F-01 | 200 °C films bleach slower | 1 | Supported | none | Medium |
| F-02 | Exponential increase of τb,eff with contrast for S-SL-RT | 2 | Supported | none | Medium |
| F-03 | Cross-sample consistency with the trend | 2 | Partially Supported | Minor | Medium |
| F-04 | τb,eff depends exponentially on contrast, not an intrinsic constant (headline) | 2 | Supported | none | Medium |
| G-01 | Only Komatsu et al. report epitaxial YHO | 1 | Cannot Evaluate | Minor | Low |
| G-02 | YSZ(100) not yet investigated | 1 | Cannot Evaluate | Minor | Low |
| G-03 | Epitaxial films as a model system without grain boundaries | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Moldarev et al., Materialia 11, 100706 (2020), ref. [3] | metadata (record only) | unverified |
| C-002 | Komatsu et al., Chem. Mater. 34, 3616 (2022), ref. [19] | abstract (Crossref record) | confirmed |
| C-003 | Zubkins et al., ACS Appl. Nano Mater. 9, 7459 (2026), ref. [56] | metadata (record only) | unverified |
| C-004 | Baba et al., Phys. Rev. Mater. 4, 025201 (2020), ref. [37] | metadata (record only) | unverified |
| C-005 | Pishtshev et al., Cryst. Growth Des. 19, 2574 (2019), ref. [30] | metadata (record only) | unverified |
| C-006 | You et al., Sol. Energy Mater. Sol. Cells 166, 185 (2017), ref. [51] | metadata (record only) | unverified |
| C-007 | Harrington and Santiso, J. Electroceram. 47, 141 (2021), ref. [34] | metadata (record only) | unverified |
| C-008 | Langford and Wilson, J. Appl. Cryst. 11, 102 (1978) | metadata (record only) | unverified |
| C-009 | Arstila et al., Nucl. Instrum. Methods B 331, 34 (2014), ref. [28] | metadata (record only) | unverified |
| C-010 | Mongstad et al., J. Alloys Compd. 509 (2011), ref. [29] | none (not opened) | unverified |
| C-011 | Chai et al., Sci. China Mater. 63, 1579 (2020), ref. [52] | none (not opened) | unverified |
| C-012 | La et al., Scr. Mater. 142, 36 (2018), ref. [53] | none (not opened) | unverified |
| C-013 | Colombi et al., ACS Photonics 8, 709 (2021), ref. [54] | none (not opened) | unverified |
| C-014 | You et al., Sol. Energy Mater. Sol. Cells 143, 623 (2015), ref. [55] | none (not opened) | unverified |
| C-015 | You et al., Appl. Phys. Lett. 105 (2014), ref. [7] | none (not opened) | unverified |
| C-016 | Zubkins et al., Vacuum 248, 115214 (2026), ref. [22] | none (not opened) | unverified |
| C-017 | Moldarev et al., Sol. Energy Mater. Sol. Cells 177, 66 (2018), ref. [49] | none (not opened) | unverified |
| C-018 | Strods et al., Sol. Energy Mater. Sol. Cells 307, 114664 (2026), ref. [23] | none (not opened) | unverified |

## Appendix C: Limits of this review

- The Supporting Information (Fig. S1 to S5, Table S1) was not available: the arXiv page lists no ancillary files and the publisher page could not be reached. Claims B-18 (in part), B-19, C-04 and in part B-06 and D-04 depend on it.
- Of the six reading-list references, five were confirmed only as bibliographic records and one (ref. [19]) only as an abstract; the publisher hosts were refused by the network. Twelve further references the paper cites (C-007 to C-018) were named in the review as unread or as benchmarks and were not opened. No negative verdict rests on an unopened source.
- Values read from plots (Fig. 1, 2, 5b, 6) carry reading uncertainties of about ±0.5 % (Fig. 5b), ±0.3 % in x and ±10 % in y on the log axis (Fig. 6); the recomputations of peak positions use the labels printed in the figures.
- The estimates labelled mine (strain from an elastic model with Poisson ratio 0.25 to 0.35; the thickness normalisation offset of about 350 nm inferred from Table 4; the single-exponential τ estimates; the Y2O3 reflection positions) are calculations from the paper's numbers and a standard cell, not statements by the paper.
- No literature search for other epitaxial YHO reports was possible beyond one general web search that returned nothing relevant, so the novelty statements (G-01, G-02) are not assessed.
- Phase 7 was done by a separate agent (see 07_verification.md).
