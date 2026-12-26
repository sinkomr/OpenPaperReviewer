# Review of "Structural supermodulation enables resonant Raman determination of crystalline orientation in Bi2Sr2CaCu2O8+x flakes"

| | |
|---|---|
| Paper | arXiv:2610.36995, v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper calibrates polarized Raman spectra of a Bi-2212 crystal against STEM to say which in-plane axis is a and which is b, argues that the contrast is a resonance caused by the structural supermodulation, and applies the recipe to an exfoliated flake. The bulk calibration holds: the ~27 and ~118 cm−1 intensities alternate 90° apart, and STEM puts the modulation along the direction where the 27 cm−1 line peaks, in line with a 1992 polarized Raman report. The causal mechanism does not hold as shown, because no measurement is made without the supermodulation, and this is the most important problem since the title and abstract assert it. The flake demonstration rests on one flake whose angle scan is not available, and the multi-wavelength evidence covers mainly the 118 cm−1 line.

**In plain language.** Shining polarized laser light on this superconductor and watching two vibration signals can tell its two nearly identical crystal directions apart; that part is convincing for a thick crystal. The paper's explanation of why it works has not been tested. That the trick works reliably on thin flakes has been shown only once, and not fully.

## 2. What the paper establishes

- On the bulk crystal the 27 and 52 cm−1 lines and the 118 cm−1 line have opposite polarization dependence (B-03, B-04).
- The modulation direction seen by STEM coincides with the 27 cm−1 maximum, so b can be assigned optically (B-05, C-01, F-02). Using an independent structural method on the same crystal is a sound design.
- The 118 cm−1 line is stronger along a, about 4.8 times in Fig. 4e (B-06), and its anisotropy differs between 458, 532 and 660 nm excitation.
- The symmetry channels are correctly labelled (D-04), and the 290 cm−1 feature is seen in crossed geometry (D-05).
- The supporting assignments of the low-frequency lines to the modulation agree with earlier work (B-02, E-09).

## 3. Main problems

### 3.1 Critical

#### I-1: The supermodulation is not shown to cause the resonance (E-06, E-10)

All measurements are on modulated material, so the modulation cannot be separated from the orthorhombic lattice or other anisotropic optics. The link offered is an argument from ARPES replica bands; reference 24 reports no optical selection rule [C-007], and "accessible for light polarized along b, but not along a" is asserted without calculation or measurement. A published polarimetry study, not cited, finds optical birefringence (peaking in the UV) decreasing when Pb substitution suppresses the modulation [C-010], so the hypothesis is plausible. The same multi-wavelength scans on modulation-suppressed crystals would test it. The orientation recipe for bulk crystals does not depend on this point.

### 3.2 Major

#### I-2: The excitation-energy evidence is narrower than the statements built on it (E-02, E-04, E-05, E-07)

At 660 nm, and for 27 cm−1 also at 458 nm, the modulation modes lie below the spectrometer cut-off (Fig. 4d,f), so "contrast peaks at 532 nm and nearly vanishes at 660 nm" is shown for the 118 cm−1 line only. The data come from two instruments without a reported polarization calibration, and the ratios 1.5, 2.2, 1.1 have no uncertainties. A change with wavelength implicates the electronic response but does not by itself isolate a Raman resonance from anisotropic absorption and reflectivity. The argument that a 0.3% lattice mismatch cannot produce the contrast is not a bound on a Raman tensor ratio. Calibrated, reference-normalized scans at more energies would settle it.

#### I-3: The flake transfer rests on one incompletely shown case (D-01, D-02, D-03, F-04)

The flake angle scan (14° and 104°) is only in Fig. S4, which was not supplied. In Fig. 3b the 118 cm−1 line is only about 1.5 to 1.7 times stronger in xx than in yy, against about 4.8 in the bulk, while 460 cm−1, nearly isotropic in bulk, is about twice as strong in yy. The Bi-2212 peaks in panel 3b also sit about 11 to 15 cm−1 above their positions in panel d on the shared axis, although the silicon peak does not move. A low-frequency line visible only in yy does support the labelling qualitatively. One flake, without diffraction or STEM verification, does not show that the method is robust. Several flakes of different thickness, verified independently, would.

## 4. Minor and cosmetic points

- A-01 (Minor): a = 5.401 > b = 5.397 Å contradicts (b − a)/a ≈ +0.3%.
- A-02 (Cosmetic): reference 26 reports b–c, not a–b, optical anisotropy.
- A-03 (Minor): nano-beam XRD has resolved the modulation on 2-unit-cell flakes [C-004].
- A-04 (Minor): the cited source does not state that a and b are ambiguous in bulk.
- A-05 (Minor, verdict Contradicted): the statement that no polarization-resolved study of the low-frequency modes exists conflicts with reference 38, which the paper cites and which reports the 28 and 47 cm−1 modulation modes "exclusively" in z(yy)z [C-001]; reference 52 shows angle-resolved data with a ~50 cm−1 mode, assigned there to Bi vibrations [C-003]. What may be new is the continuous scan of the 27 cm−1 line tied to STEM.
- B-07 (Minor): the factor of 40 at 27 cm−1 is a ratio near a null with no uncertainty.
- C-02 (Minor): the Bi-spacing explanation of the electronic transition is asserted.
- D-03 (Minor): flake spectra are anisotropic, but agreement with the bulk anisotropies is not shown and Fig. 3b needs its peak positions and scaling explained.
- D-06 (Cosmetic): Table I's Bi-O-layer label for ~290 cm−1 (parallel spectra) is given without support; the text's CuO2-plane assignment concerns the crossed channel.
- E-01 (Minor): the 52 cm−1 value at 458 nm sits on the filter edge.
- E-03 (Minor): the Fig. 4 caption's trend holds only in part, between 458 and 532 nm.
- E-07 (Minor): a 0.3% lattice mismatch does not bound a Raman tensor ratio; the excitation dependence carries the point instead.
- E-08 (Minor): reference 24 has no resonance profiles; reference 42 was not accessed.
- F-01 (Minor): "most reliable" is shown for three wavelengths, one mode, bulk.
- F-03 (Minor): laser damage was not checked.
- The right-hand x axis of Fig. 1d is labelled "a.u."; reference 9's volume (record lookup only [C-014]) and reference 34's pages differ from their records.

## 6. References

References 38 and 34 support the low-frequency assignments (abstracts). Reference 52 (preprint read) supports its uses. Reference 21 (preprint read) does not state the a/b ambiguity it is cited for. Reference 19 gives the 0.3% magnitude. Reference 24 (preprint read) supports superstructure bands, not resonance profiles. Reference 26 (abstract) does not address a–b anisotropy. Reference 40 (preprint read) supports the thickness dependence and the laser-power precaution it is used for. Reference 42 could not be accessed.

## 7. Methods

Sound: STEM calibration of the optical axes on the same crystal; counter-phase modes with a nearly flat 61 cm−1 line as an internal check at 532 nm. Gaps: no spectrometer polarization calibration, undescribed background subtraction, no uncertainties in Table I, no modulation-free control, one flake with no damage check, no data statement or attached supplement.

## 8. What would settle the open questions

1. Multi-wavelength polarized scans on Pb-substituted, modulation-suppressed crystals (resolves I-1, the Critical finding, by itself).
2. Flake scans on several thicknesses with independent verification, and Fig. S4 with data.
3. Calibrated, reference-normalized resonance profiles with filters passing 27 cm−1.
4. Raw spectra, background procedure and uncertainties for Table I; a corrected or explained Fig. 3b.
5. A scoped novelty statement and reconciled lattice parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-02: polarized Raman reveals a and b (bulk) | established |
| B-04: 27 and 118 cm−1 in counter-phase | established |
| B-05: b at the 27 cm−1 maximum | established |
| E-02: contrast peaks at 532 nm, vanishes at 660 nm | established in part |
| E-05: anisotropy from an electronic resonance | established in part |
| E-06: resonance induced by the supermodulation | not established |
| D-02: axes of exfoliated flakes determined | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Lattice parameters | 1 | Partially Supported | Minor | High |
| A-02 | Optical anisotropy citation | 1 | Partially Supported | Cosmetic | Medium |
| A-03 | XRD on flakes | 1 | Partially Supported | Minor | High |
| A-04 | Ambiguity in bulk | 1 | Unsupported | Minor | Medium |
| A-05 | Novelty of polarized study | 2 | Contradicted | Minor | Medium |
| B-01 | Laue reference frame | 1 | Supported | none | High |
| B-02 | 27 cm−1 mode origin | 1 | Supported | none | Medium |
| B-03 | Modes visible along b | 1 | Supported | none | High |
| B-04 | Counter-phase modulation | 1 | Supported | none | High |
| B-05 | b axis at SM-mode maximum | 2 | Supported | none | High |
| B-06 | Raa greater than Rbb | 1 | Supported | none | High |
| B-07 | Factor of 40 at 27 cm−1 | 2 | Partially Supported | Minor | Medium |
| C-01 | STEM modulation | 1 | Supported | none | High |
| C-02 | Bi spacing mechanism | 2 | Unsupported | Minor | Medium |
| D-01 | Flake angles | 1 | Cannot Evaluate | Major | High |
| D-02 | Flake axes determined | 2 | Partially Supported | Major | Medium |
| D-03 | Flake anisotropy | 2 | Partially Supported | Minor | Medium |
| D-04 | Symmetry channels | 1 | Supported | none | High |
| D-05 | 290 cm−1 in xy | 1 | Supported | none | High |
| D-06 | Table I assignment of 290 | 1 | Unsupported | Cosmetic | Medium |
| E-01 | 458 nm anisotropies | 1 | Partially Supported | Minor | Medium |
| E-02 | Contrast peaks at 532, vanishes at 660 | 2 | Partially Supported | Major | Medium |
| E-03 | Caption trend | 2 | Partially Supported | Minor | High |
| E-04 | Non-monotonic ratio as resonance | 2 | Partially Supported | Major | Medium |
| E-05 | Electronic resonance origin | 2 | Partially Supported | Major | Medium |
| E-06 | Resonance induced by SM | 2 | Unsupported | Critical | Medium |
| E-07 | Static anisotropy argument | 2 | Unsupported | Minor | Medium |
| E-08 | Cited resonance profiles | 1 | Cannot Evaluate | Minor | Medium |
| E-09 | 27 and 52 as SM excitations | 1 | Supported | none | Medium |
| E-10 | Optical selection rule | 2 | Unsupported | Major | Medium |
| F-01 | 532 most reliable | 2 | Partially Supported | Minor | Medium |
| F-02 | Axes revealed optically | 2 | Supported | none | High |
| F-03 | Non-destructive | 2 | Partially Supported | Minor | Medium |
| F-04 | Robust tool for flakes | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al. 1992 | abstract | confirmed |
| C-002 | Loa et al. 1996 | abstract | confirmed |
| C-003 | Lo Sardo et al. 2025 | full_text | confirmed |
| C-004 | Poccia et al. 2020 | full_text | confirmed |
| C-005 | Subramanian et al. 1988 | abstract | confirmed |
| C-006 | Devereaux and Hackl 2007 | full_text | confirmed |
| C-007 | Gao et al. 2020 | full_text | confirmed |
| C-008 | Tajima et al. 1993 | abstract | confirmed |
| C-009 | Sandilands et al. 2010 | full_text | confirmed |
| C-010 | Tokita et al. 2024 | full_text | confirmed |
| C-011 | Konstantinova et al. 2018 | full_text | confirmed |
| C-012 | Figueruelo-Campanero et al. 2024 | full_text | confirmed |
| C-013 | Boekholt and Güntherodt 1991 | none | unverified |
| C-014 | Ding et al. 1996 (record of reference 9) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material (S1, Figs. S2–S4) was not available; no published version was found.
- Reference 42 was not accessed; references 38, 34, 19 and 26 were read as abstracts only; references 52, 21, 24, 30, 40 and 55 as preprints.
- Peak heights and positions were read from the embedded figure images; no raw data exist for this review.
- Record checks for references 7, 32, 37 and 46 were not completed.
