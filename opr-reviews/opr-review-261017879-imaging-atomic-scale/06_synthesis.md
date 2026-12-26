# Review of "Imaging atomic-scale surface structure and superconducting gap of the misfit layered compound (SnS)1.17NbS2"

| | |
|---|---|
| Paper | arXiv:2610.17879, v1 |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM/STS on cleaved crystals of the misfit superconductor (SnS)1.17NbS2, with XRD, STEM and resistivity for bulk characterization. It identifies SnS- and NbS2-terminated terraces convincingly, and shows that the two terminations give the same superconducting spectrum at 2 K. Its main structural claim, that the SnS surface has a registry with NbS2 different from the bulk (a 0.33 nm square unit commensurate with the NbS2 lattice constant), does not hold up against its own Fourier transform. In Fig. 2(e) the square and the hexagonal Bragg peaks have the same radius. For a square lattice that radius means a period d = 1/|q|; for a hexagonal lattice it means a lattice constant a = 2/(√3|q|). The two cannot both be 0.33 nm. The coincidence the paper sees is the one the bulk structure predicts along its commensurate b axis, where both row spacings are b/2 ≈ 0.288 nm. The paper's own NbS2 lattice also comes out ≈15% too large in its scale, which points to a calibration problem. The superconductivity results stand in a narrower form: the absolute gap depends on unreported fit parameters, and the null result on gap modulation comes from one small map.

**In plain language.** The authors split crystals of a naturally layered material and looked at the exposed surfaces atom by atom. They correctly find two kinds of surface layer, and both show the same superconducting energy gap. Their claim that the top layer has rearranged itself relative to the bulk rests on a misreading of the pattern of spots in their image analysis: the pattern is what the normal bulk arrangement would produce. Their finding that the gap does not vary with the atomic mismatch is plausible but comes from a patch too small to test it well.

## 2. What the paper establishes

- **Two terminations, identified by lattice symmetry and morphology** (B-01, B-04, B-05; B-03 for the assignment). Fig. 2(a) shows terraces tens of nanometres across separated by a ≈0.6 nm step, about half the c repeat. The upper, cleaner terraces show a square net (SnS), and the lower ones a sixfold lattice (NbS2) in an unfiltered FFT.
- **Bulk superconductivity** (C-01, C-02). Four-probe resistivity shows a metallic normal state and a transition from 2.7 K to zero resistance at ≈2.25 K, in line with Tc = 2.75 K reported in [18] [C-002].
- **The same superconducting spectrum on both terminations** (D-01). The raw normalized spectra in Figs. 3(b,c) have the same depth, width and coherence-peak height at the same set point, and their noise differs as independent measurements should.
- **Bulk stacking** (A-01, A-02, A-04; A-03 in part). The (00l) XRD and the cross-sectional HAADF-STEM confirm the alternating SnS/NbS2 stacking and a c repeat consistent with the bulk structure [C-001].
- **Background on CDW and Josephson STM** (E-03, E-05). These are correctly drawn from the cited literature [C-006, C-007, C-008, C-009].
- **Data deposited** in a public repository with a DOI (Topic 7).

## 3. Main problems

### 3.1 Critical

**Surface registry "different from bulk" (B-07 Contradicted; B-08, B-09 Unsupported).**

- *What the paper says.* The SnS-termination FFT (Fig. 2(e)) shows a square set of peaks at "0.33 nm" plus weaker hexagonal NbS2 peaks. One pair of each coincides. The paper concludes that the 0.33 nm square unit is "commensurate with the lattice constant of the underlying NbS2 layer", so that the sublattices match along a new direction, "in stark contrast" with the bulk, which matches along b with a 0.57 nm period.
- *Why the geometry fails.* Measured against the printed 5 nm⁻¹ bars, the square and hexagonal peaks in Fig. 2(e) lie at the same radius, ≈3.0 nm⁻¹. Equal radii imply d(square) = (√3/2)·a(hex), so a square unit equal to the NbS2 lattice constant is excluded by the figure itself.
- *What the bulk structure predicts.* With a(NbS2) = 0.332 nm [C-001], the NbS2 row spacing along b is 0.2876 nm and SnS b/2 = 0.2875 nm. Their reflections therefore coincide in the bulk, along the commensurate b direction. The other square pair (a/2 = 0.2837 nm) is within ≈1.3% of the same radius, below the figure's resolution. Fig. 2(e) is thus what the bulk registry predicts.
- *Comparison and calibration.* The "0.57 nm" contrast compares a second-order spacing (b/2) with the first-order lattice parameter b of the same commensurate direction. In the paper's own scale the NbS2 lattice reads ≈0.38–0.39 nm (Fig. 2(d) spacings; Fig. 2(f) peak radius), ≈15% above 0.332 nm. Using NbS2 as internal calibration, the square period becomes ≈0.29 nm, which lies within the bulk in-plane Sn–S distances of 0.274–0.301 nm [C-001].
- *Missing controls.* No scanner calibration, peak indexing or second method is given (Topics 1, 2).
- *Consequence.* The surface-relaxation explanation (B-09) explains a difference that has not been shown. Its cited theory concerns bulk SnS polymorphs [C-004] and bulk misfit approximants [C-003], not a cleaved surface.
- *What would resolve it.* The ratio of square to hexagonal peak radii in Fig. 2(e), which does not depend on calibration. Also a simulated FFT of the bulk-registry surface, and a measurement of the incommensurate a-axis ratio, which is 1.708 in bulk.

### 3.2 Major

- **Square period of 0.33 nm (B-06, Partially Supported).** The peaks exist as described, but the period is quoted in a scale that makes the NbS2 reference lattice ≈15% too large. No calibration or uncertainty is given.
- **Null result on misfit-modulated gap (D-05, Partially Supported).** It rests on one 4 × 4 nm² map on the SnS termination only, which the abstract does not say.
  - The map spans one to two of the expected misfit periods: a ≈2.0 nm beat between SnS and NbS2 rows, and a ≈4.0 nm near-commensurate supercell from 7a(SnS) ≈ 12a(NbS2) [C-001].
  - No FFT of the map and no detection limit are given.
  - The per-pixel scatter (≈0.02 meV) is comparable to the fit uncertainty (D-04).
  - What would resolve it: maps spanning several periods on both terminations, with a Fourier analysis at the misfit wavevector.
- **Overall "atomic-scale picture" (F-01, Partially Supported).** The termination identification and the equal gaps stand. The surface-structure part of the picture does not.
- **Bulk misfit structure only partly confirmed (A-03, Partially Supported; headline claim in narrower form, hence Major).** (00l) XRD cannot confirm the in-plane misfit structure. The caption of Fig. 1(b) says "single crystal" while Methods says "powder sample". No composition is measured.
- **NbS2 lattice parameter (B-03, Partially Supported; headline assignment stands, the quoted number does not, hence Major).** The stated NbS2 "lattice parameter of approximately 0.33 nm" does not follow from Fig. 2(f) as plotted. Either it is a row spacing, or the scale is off. The Fourier filter used for Fig. 2(d) is not described.
- **Absolute gap values (D-02, Partially Supported; headline equality stands, the absolute value is conditional, hence Major).** The Dynes fit parameters (Γ, temperature, which were fixed) and the meaning of the ± are not given. By the reviewer's calculation, a zero-bias conductance of ≈0.80 at 2.0 K with Δ = 0.33 meV requires Γ ≈ 0.25 meV or a higher effective temperature. The absolute Δ therefore depends on unreported choices; the equality between the terminations does not.

## 4. Minor and cosmetic points

- B-02: identifying the adsorbates as mobile sulfur atoms is explicitly speculative and has no supporting measurement.
- D-03: the BCS agreement holds for the onset Tc (recomputed: Δ0 = 0.410 meV; Δ(0.75Tc) = 0.318 meV). With the midpoint or zero-resistance Tc the expected gap is 0.25 or 0.19 meV. The junction temperature is not independently known.
- D-04: the "moderate nanoscale variations" are not shown to exceed fitting noise.
- E-01, E-02: the alternative is not addressed that the SnS-termination gap is the NbS2 gap seen through a single SnS layer. The ξc ≈ 2 nm value [25] is for 2H-NbS2 and could not be verified (C-005). [18] describes the superconductivity of this compound as two-dimensional [C-002].
- E-04: the absence of a CDW is extrapolated from bulk 2H-NbS2 to the 1H layer of the misfit. The paper's own Fig. 2(f), which shows no superlattice peaks, would support this but is not used.
- The numbers of crystals, cleaves, tips, areas and spectra behind Figs. 2–4 are not stated.
- Cosmetic: the DOI of [16] in the reference list ends with a stray "、" character.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- **Read in full:** [18] [C-002] supports Tc and the anisotropy. [27] [C-006] and [22] [C-007] support the absence of a static CDW in bulk 2H-NbS2.
- **Read as abstracts:** [15] [C-001] supports the bulk structure the paper attributes to it, and its lattice parameters are the basis of the Critical finding. [19] [C-004] concerns bulk SnS polymorphs. [29] [C-008] and [30] [C-009] support the outlook. [20] [C-003] could not be judged from its abstract for the relaxation argument; the publisher site was unreachable.
- **Not verified:** [25] [C-005]: the abstract does not contain the cited coherence length.
- **Records only:** [21], [23], [24] and [26] were not opened. All 30 bibliographic records match their DOIs and none carries a notice.

## 7. Methods

- **Sound:**
  - STM terminations are identified by symmetry and morphology.
  - Spectra are acquired at a stated set point and modulation.
  - Resistivity is measured with four probes and falls to zero.
  - The data are deposited in a public repository.
- **Gaps:**
  - The STM scale is not calibrated (Topic 1).
  - The FFT peaks are not indexed against the bulk model (Topic 2).
  - The Dynes fits are incompletely reported (Topic 3).
  - The gap map is small and its sensitivity is not quantified (Topic 4).
  - There is no in-plane structural or compositional characterization (Topic 5).
  - The Tc criterion and the junction temperature are not discussed in the BCS check (Topic 6).
  - Replication counts are not given (Topic 7).

## 8. What would settle the open questions

1. **(Resolves the Critical finding.)** Measure the ratio of the square-peak radius to the NbS2-peak radius in Fig. 2(e), with an uncertainty. Bulk registry predicts ≈1.00 for the shared direction, and √3/2 ≈ 0.87 would be needed for the paper's model of a square unit equal to the NbS2 lattice constant. Index all peaks against a simulated FFT of the bulk surface.
2. **(Resolves the Critical finding.)** Calibrate the scanner and measure the incommensurate a-axis ratio of the SnS and NbS2 lattices on the SnS termination (bulk 1.708).
3. Gap maps of ≥15–20 nm on both terminations, with an FFT of the map and a detection limit at the misfit wavevector.
4. Full Dynes fit parameters with covariances, and spectra at lower temperature.
5. Spectroscopy that determines whether the SnS-termination gap resides in SnS states.
6. In-plane diffraction and composition analysis of the crystals.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: XRD and STEM confirm the bulk misfit structure | established in part |
| B-03: lower termination is NbS2 (lattice parameter ≈0.33 nm) | established in part |
| B-04: upper termination is SnS | established |
| B-05: large SnS- and NbS2-terminated terraces | established |
| B-08: surface registry differs from bulk misfit structure | not established |
| B-09: difference due to surface relaxation | not established |
| C-01: bulk superconductivity, onset 2.7 K, zero at ≈2.25 K | established |
| D-01: nearly identical gaps on both terminations | established |
| D-02: Δ = 0.334 / 0.331 meV, no resolvable difference | established in part |
| D-05: no visible gap modulation corresponding to the misfit lattice | established in part |
| F-01: an atomic-scale picture of surface structure and superconducting states | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sharp (00l) XRD reflections | 1 | Supported | none | High |
| A-02 | STEM layer alternation, no observable faults | 1 | Supported | none | High |
| A-03 | XRD and STEM confirm bulk misfit structure | 1 | Partially Supported | Major | High |
| A-04 | Bulk match along b ≈0.575 nm, incommensurate along a | 1 | Supported | none | High |
| B-01 | Two regions with distinct heights and morphology | 1 | Supported | none | High |
| B-02 | Adsorbates are mobile sulfur atoms | 2 | Unsupported | Minor | High |
| B-03 | Lower termination NbS2, lattice parameter ≈0.33 nm | 2 | Partially Supported | Major | Medium |
| B-04 | Upper termination SnS | 2 | Supported | none | High |
| B-05 | Large terraces of both terminations | 1 | Supported | none | High |
| B-06 | SnS FFT: square 0.33 nm plus NbS2 peaks | 2 | Partially Supported | Major | Medium |
| B-07 | 0.33 nm unit commensurate with NbS2 lattice constant | 2 | Contradicted | Critical | Medium |
| B-08 | Surface registry differs from bulk | 2 | Unsupported | Critical | Medium |
| B-09 | Difference due to surface relaxation | 2 | Unsupported | Critical | Medium |
| C-01 | Metallic; Tc onset 2.7 K, zero at 2.25 K | 1 | Supported | none | High |
| C-02 | Prior Tc ≈ 2.7 K and anisotropy [18] | 1 | Supported | none | High |
| D-01 | Very similar gaps on both terminations | 2 | Supported | none | Medium |
| D-02 | Δ = 0.334 ± 0.012 / 0.331 ± 0.014 meV | 2 | Partially Supported | Major | Medium |
| D-03 | Consistent with weak-coupling BCS | 1 | Partially Supported | Minor | High |
| D-04 | Moderate gap variations, no pattern with topography | 2 | Partially Supported | Minor | Medium |
| D-05 | No visible misfit-related gap modulation | 2 | Partially Supported | Major | Medium |
| E-01 | Coherence extends across the layers | 2 | Unsupported | Minor | Medium |
| E-02 | Proximity effect via ξc ≈ 2 nm | 2 | Unsupported | Minor | Medium |
| E-03 | Bulk 2H-NbS2 has no static long-range CDW | 1 | Supported | none | High |
| E-04 | Hence no CDW complication in the misfit | 2 | Partially Supported | Minor | Medium |
| E-05 | Josephson STM is a more direct probe | 1 | Supported | none | Medium |
| F-01 | Establishes an atomic-scale picture | 2 | Partially Supported | Major | Medium |

Counts: 11 Supported, 9 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate (26 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Meetsma et al., Acta Cryst. A 45, 285 (1989) [15] | abstract | confirmed |
| C-002 | Li et al., PRB 106, 224513 (2022) [18] | full_text | confirmed |
| C-003 | Fang, Crystals 14, 756 (2024) [20] | abstract | confirmed |
| C-004 | Skelton et al., J. Phys. Chem. C 121, 6446 (2017) [19] | abstract | confirmed |
| C-005 | Ivanova et al., APL 128, 202602 (2026) [25] | abstract | unverified |
| C-006 | Leroux et al., PRB 97, 195140 (2018) [27] | full_text | confirmed |
| C-007 | Guillamón et al., PRL 101, 166407 (2008) [22] | full_text | confirmed |
| C-008 | Cho et al., Nature 571, 541 (2019) [29] | abstract | confirmed |
| C-009 | Gao, Lin, Lee, PRB 110, 224509 (2024) [30] | abstract | confirmed |
| C-010 | Edmond dataset doi:10.17617/3.IMYAUM | metadata | unverified |
| C-011 | Dynes et al., PRL 41, 1509 (1978) [21] | metadata | unverified |
| C-012 | Heil et al., PRL 119, 087003 (2017) [26] | metadata | unverified |
| C-013 | Hegde et al., Physica B 406, 1143 (2011) [23] | metadata | unverified |
| C-014 | Shi et al., PRB 111, 174107 (2025) [24] | metadata | unverified |

## Appendix C: Limits of this review

- **Measurements from the figures.** The figure-based measurements behind the Critical finding were made by hand on rendered images of the PDF: peak radii in Fig. 2(e,f) and atomic spacings in Fig. 2(d). The deposited raw data were not analysed. The key point, that the square and hexagonal peaks in Fig. 2(e) lie at the same radius, is visible directly and is also stated in the text ("aligned"). The ≈15% scale discrepancy carries an estimated reading uncertainty of a few percent.
- **Sources not opened in full.**
  - Full text of [15] was not available; its abstract gives all the numbers used.
  - [20] could not be reached beyond its abstract (publisher host not reachable from this session).
  - [25] full text was not accessible, so the ξc ≈ 2 nm value is unverified.
  - [21], [23], [24] and [26] were checked only as bibliographic records.
- **Data.** The Edmond dataset was not opened.
- **Supplementary material.** None exists, and none is referred to in the paper.
- **Run.** The review ran in a single agent, without sub-agents.
