# Review of "Detection of Threading Dislocations at the surface of crystalline Ge via Spatially Selective Low-Voltage SEM-REELS"

| | |
|---|---|
| Paper | arXiv:2612.26451v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares low-voltage reflection energy-loss spectra of a bulk Ge(001) crystal and of an annealed Ge film on Si, and attributes the differences to threading dislocations. The spectra are reproducible from area to area and the film gives a somewhat higher signal. The attribution is not established. One sample of each kind is compared, the two differ in more than dislocations, and at the quoted density of 9×10⁶ cm⁻² dislocations cover far too small a fraction of the surface to change an area average by about 10 %. That estimate is the most important point.

**In plain language.** Two pieces of germanium gave slightly different electron spectra. The paper says line-like crystal defects in one of them are the reason. There are too few of those defects to make a difference that large, and other differences between the two pieces were not ruled out.

## 2. What the paper establishes

- Loss spectra at 190, 325 and 1002 eV can be recorded in this Auger microscope over 20–55 µm areas with ZLP widths of 1.36, 2.1 and 6 eV and area-to-area scatter below 5 % (A-08, A-09).
- They show a shoulder near 7–8 eV and Ge bulk-plasmon structures near 17 and 34 eV, assigned in the usual way (B-01, B-02).
- On the two samples as measured, the film gives a higher signal, slightly higher normalised elastic maxima and a larger normalised plasmon peak at the same energy, and more relative weight at 7–12 eV (B-03, D-01, D-03, E-01, E-02, E-03, E-06).
- Sputtering removes the oxygen and carbon signals (A-04), and Cherenkov losses are correctly excluded (E-10).

Showing raw spectra alongside processed ones, and Auger spectra before and after sputtering, lets a reader check several steps.

## 3. Main problems

### 3.1 Critical

#### I-1: The differences are not shown to come from dislocations (B-05, C-01, F-03, G-03)

The comparison is one bulk crystal against one epilayer. Strain (tensile strain is expected in Ge on Si after cooling, C-012), contaminant load (the film carries less), growth history and possibly doping and miscut also differ. Sample height and analyser focus are not reported; the Ge-LMM lines of the two samples are offset by about 1 eV (Fig. S1d) and their elastic-peak widths differ by a few per cent (Fig. 3).

The size does not fit. 9×10⁶ cm⁻² is 0.09 dislocations per µm². Even if each changed the signal by 100 % within 100 nm, the average would move by 0.3 %; within the 20 nm reach of a plasmon perturbation measured in TEM (C-002), by 0.01 %. The raw elastic and plasmon maxima differ by about 9–16 %. A 10 % change would need each dislocation to double the signal out to about 0.6 µm. The proposed channelling mechanism comes with no calculation, orientation series or imaging, and strain tilts of order 10⁻³ rad or less at 100 nm are negligible against degree-wide diffraction features at 190 eV.

What follows: the title, the "fingerprints" and the detection claim do not stand. What would resolve it: spectra located on and off individual dislocations, or a series of films of different density on one holder.

### 3.2 Major

#### I-2: The argument against contamination is incomplete (B-04)

The paper is right that a ZLP contrast rising with energy (1.6, 4.3, 4.6 %) is not what a thinner attenuating film gives. But with its own thicknesses and mean free paths that model predicts about 29, 22 and 10 %, so it does not describe the data at all. Ruling out two overlayer models does not rule out elastic scattering in the overlayer, patchy cover or differences between the two mountings, so the step to an intrinsic, dislocation-related cause does not follow.

#### I-3: The 7–12 eV feature (F-02)

The second derivative shows one peak near 6.6 eV in both samples, broader on the film, not a separate new feature. The difference is close to the noise and follows Tougaard subtraction with unstated parameters and smoothing with 2 eV effective resolution, without error bands. Oxide-related losses near 7.2 eV are known on Ge (C-005) and surface condition is not controlled, although the film carries less oxygen. A line-shape difference is established in part; its link to dislocations is not (I-1).

#### I-4: Spatial selectivity and priority (G-01)

Each spectrum averages over an area holding about 40 to 150 dislocations. Spatially resolved REELS in scanning Auger microscopes (REELM) is established (C-014). The narrower claim, a first low-voltage REELS comparison of such a film with bulk Ge, may hold; the literature search here was not exhaustive.

## 4. Minor and cosmetic points

- Normalised spectra: the higher maxima are as stated (D-01), but much of the elastic difference is a narrower line, and normalising to unit area forces a deficit somewhere, so "cascaded processes are reduced" does not follow (D-04).
- A single-scattering distribution holds no multiple-scattering events to deplete (F-01). No energy-loss function was extracted, only a loss distribution (F-05).
- Ge:O:C ratios reproduce from the Ge-LMM line although the factor 0.140 is assigned to Ge-MVV; from the MVV line they would be about 1:2.0:5.0 and 1:0.9:2.0 (A-03).
- Eq. 1 lacks cos θ (4.6 Å would become 3.4 Å); the LMM line does not rise on sputtering as a 4.5 Å film predicts; Ge-disl sputter data for MVV are not shown (A-06).
- Etch-pit data, REELS acquisition time and CASINO settings are missing (A-01, A-07, A-11).
- "Complete" relaxation ignores thermal strain (A-02). Carbon origin is only partly tested (A-05). Low RSD does not show Ge origin (A-10).
- Statements on convergence, line shape, excess width, asymmetry, 11 and 22 eV losses and the double plasmon are untested or unshown (C-02, D-02, E-05, E-07, E-08, E-09).
- The Si(111) analogy pairs more plasmon loss with less specular reflection (E-04); the diamond result is at 6–12 eV (F-04).
- "Reported REELS [7–9] analyses rely on > 500 eV" could be checked for [9] only; the introduction should say that low-energy REELS of Ge exists, as the paper's own [26] and [27] show (G-02).
- No data support in operando actuation or high-throughput detection (G-04, G-05).
- Labels: insets of Fig. 3 read ×10⁻³ for ×10⁻²; Fig. 4a heights appear a factor of ten below Fig. 3; Fig. 5 caption says 109 eV for 190 eV; S1.3 cites "Figure S3" for S4; the DOI of reference [1] leads to a review of the book (C-016).

## 5. Concerns raised at intake

None (standard review).

## 6. References

All lookups of the listed DOIs matched; [18] and [38] have no identifier. Spalding (C-002) supports a local, small dislocation effect. French and King [7] (C-024) and Vos et al. [8] (C-025) could not be read. Horio (C-003), Fall (C-004), Thirlwell (C-001) and von Wienskowski (C-005) support their uses only in part, read as abstracts. Rosenblad [13] (C-020), Marchionna [16] (C-021), Powell and Jablonski [19] (C-022) and Hinz and Raether [29] (C-019) could not be read and remain unverified.

## 7. Methods

Sound: raw spectra shown, five areas per sample, sputter check of the contaminants. Gaps: no control isolating dislocations or replication across mountings; no record of analyser focus or current; no signal-per-defect estimate; AES quantification not reproducible as described; processing parameters and robustness not given; no data availability statement.

## 8. What would settle the open questions

1. **(Resolves I-1)** Correlated ECCI and spatially resolved REELS on and off identified dislocations.
2. **(Resolves I-1)** Films of several measured densities and the bulk crystal co-mounted, with alignment and current records, repeated after remounting.
3. REELS of both samples after in-situ cleaning (I-2, I-3).
4. Absolute or current-normalised loss probabilities with uncertainties, and parameter variation for the background removal (I-3).
5. A dynamical-scattering estimate of the channelling signal per dislocation.
6. Etch-pit images, acquisition times, peak heights and software settings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: dislocations raise yield and scattering probabilities | not established |
| C-01: channelling changes cause the contrast | not established |
| D-01: higher normalised elastic and inelastic maxima | established (as maxima) |
| E-03: bulk plasmon more probable on the film (as measured) | established |
| F-02: extra 7–12 eV feature | established in part |
| F-03: enhancements are dislocation fingerprints | not established |
| G-01: first spatially selective analysis of dislocations | established in part |
| G-03: technique for detecting defects | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TDD after annealing | 1 | Cannot Evaluate | Minor | High |
| A-02 | Complete structural relaxation | 1 | Partially Supported | Minor | Medium |
| A-03 | AES atomic ratios | 1 | Partially Supported | Minor | High |
| A-04 | Oxygen is surface-confined | 1 | Supported | none | High |
| A-05 | Carbon comes from air exposure | 2 | Partially Supported | Minor | Medium |
| A-06 | Overlayer thickness 0.45 and 0.22 nm | 2 | Partially Supported | Minor | Medium |
| A-07 | Electron dose ratio | 1 | Cannot Evaluate | Minor | High |
| A-08 | Energy resolution | 1 | Supported | none | High |
| A-09 | RSD below 5 % | 1 | Supported | none | High |
| A-10 | Low RSD shows Ge origin | 2 | Unsupported | Minor | High |
| A-11 | Penetration depths | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Three spectral features | 1 | Supported | none | High |
| B-02 | Feature assignments | 1 | Supported | none | Medium |
| B-03 | Higher signal on Ge-disl | 1 | Supported | none | High |
| B-04 | ZLP trend against overlayer models | 2 | Partially Supported | Major | Medium |
| B-05 | Dislocations modify the spectrum | 3 | Unsupported | Critical | High |
| C-01 | Channelling enhancement by dislocations | 3 | Unsupported | Critical | High |
| C-02 | Convergence at high loss | 2 | Partially Supported | Minor | Medium |
| D-01 | Higher normalised maxima | 2 | Supported | none | Medium |
| D-02 | Double-plasmon enhancement not shown | 1 | Cannot Evaluate | Minor | High |
| D-03 | 7–12 eV weight and tail | 1 | Supported | none | High |
| D-04 | Channels enhanced, cascades reduced | 3 | Unsupported | Minor | High |
| E-01 | Plasmon share against energy | 1 | Supported | none | Medium |
| E-02 | Same plasmon energy | 1 | Supported | none | High |
| E-03 | Plasmon more probable on Ge-disl | 1 | Supported | none | Medium |
| E-04 | Analogy with Si(111) diffraction | 2 | Unsupported | Minor | Medium |
| E-05 | Lorentzian line shape | 1 | Unsupported | Minor | High |
| E-06 | Broader at 190 eV | 1 | Supported | none | Medium |
| E-07 | Surface-assisted broadening | 2 | Partially Supported | Minor | Medium |
| E-08 | Asymmetry and narrowing | 2 | Partially Supported | Minor | Medium |
| E-09 | Losses at 11 and 22 eV | 2 | Unsupported | Minor | Medium |
| E-10 | Cherenkov excluded | 1 | Supported | none | High |
| F-01 | Single losses up, multiple down | 2 | Partially Supported | Minor | High |
| F-02 | Extra feature at 7–12 eV | 2 | Partially Supported | Major | Medium |
| F-03 | Fingerprints of dislocations | 3 | Unsupported | Critical | High |
| F-04 | Diamond precedent | 1 | Partially Supported | Minor | Medium |
| F-05 | ELF of the dislocated layer | 2 | Partially Supported | Minor | Medium |
| G-01 | First spatially selective analysis of dislocations | 2 | Partially Supported | Major | Medium |
| G-02 | REELS relies on > 500 eV | 1 | Cannot Evaluate | Minor | Low |
| G-03 | A technique for detecting defects | 3 | Unsupported | Critical | Medium |
| G-04 | In operando actuation | 2 | Unsupported | Minor | High |
| G-05 | High-throughput detection | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Thirlwell, The characteristic energy losses of slow electrons reflected from aluminium, germanium, copper and gold, Proc. Phys. Soc. 91, 552 (1967) | abstract | confirmed |
| C-002 | D. R. Spalding, Electron microscopy evidence of plasmon-dislocation interactions, Philos. Mag. 34, 1073 (1976) | abstract | confirmed |
| C-003 | Y. Horio et al., Correlation between Plasmon Excitations and Wavefields under Reflection High-Energy Electron Diffraction Condition, e-J. Surf. Sci. Nanotechnol. 20, 76 (2022) | abstract | confirmed |
| C-004 | C. J. Fall et al., Dislocations in diamond: Electron energy-loss spectroscopy, Phys. Rev. B 65, 205206 (2002) | abstract | confirmed |
| C-005 | J. von Wienskowski and H. Froitzheim, Oxidation of clean cleaved Ge (111) surfaces, Phys. Status Solidi B 94, 429 (1979) | abstract | confirmed |
| C-006 | R. Ludeke and A. Koma, Low-energy-electron-loss spectroscopy of Ge surfaces, Phys. Rev. B 13, 739 (1976) | abstract | confirmed |
| C-007 | C. J. Powell, The Origin of the Characteristic Electron Energy Losses in Ten Elements, Proc. Phys. Soc. 76, 593 (1960) | abstract | confirmed |
| C-008 | F. Yubero and S. Tougaard, Quantitative analysis of reflection electron energy-loss spectra, Surf. Interface Anal. 19, 269 (1992) | abstract | confirmed |
| C-009 | S. Tougaard and I. Chorkendorff, Differential inelastic electron scattering cross sections from experimental reflection electron-energy-loss spectra, Phys. Rev. B 35, 6570 (1987) | abstract | confirmed |
| C-010 | P. D. Nguyen et al., Quantum confinement of volume plasmons and interband transitions in germanium nanocrystals, Phys. Rev. B 86, 245316 (2012) | abstract | confirmed |
| C-011 | L. H. Yang et al., Optical properties of silicon and germanium determined by high-precision analysis of REELS spectra, Phys. Rev. B 100, 245209 (2019) | abstract | confirmed |
| C-012 | Y. Ishikawa et al., Strain-induced band gap shrinkage in Ge grown on Si substrate, Appl. Phys. Lett. 82, 2044 (2003) | abstract | confirmed |
| C-013 | C. J. Powell and A. Jablonski, Effective Attenuation Lengths for Different Quantitative Applications of X-ray Photoelectron Spectroscopy, J. Phys. Chem. Ref. Data 49, 033102 (2020) | abstract | confirmed |
| C-014 | E. Paparazzo, Reflected electron energy loss microscopy (REELM) studies of metals, semiconductors and insulators, J. Electron Spectrosc. Relat. Phenom. 143, 219 (2005) | abstract | corrected |
| C-016 | Record of reference [1]: Reimer, Scanning Electron Microscopy (2nd ed.), Meas. Sci. Technol. 11, 1826 (2000) | abstract | confirmed |
| C-017 | K. Mukherjee et al., Rapid imaging of misfit dislocations in SiGe/Si in cross-section and through oxide layers using electron channeling contrast, Appl. Phys. Lett. 110, 232101 (2017) | abstract | corrected |
| C-018 | H. R. Philipp and E. A. Taft, Optical Constants of Germanium in the Region 1 to 10 eV, Phys. Rev. 113, 1002 (1959) | abstract | confirmed |
| C-019 | H.-J. Hinz and H. Raether, Line shape of the volume plasmons of silicon and germanium, Thin Solid Films 58, 281 (1979) | metadata | unverified |
| C-020 | C. Rosenblad et al., Silicon epitaxy by low-energy plasma enhanced chemical vapor deposition, J. Vac. Sci. Technol. A 16, 2785 (1998) | metadata | unverified |
| C-021 | S. Marchionna et al., Defect imaging of SiGe strain relaxed buffers grown by LEPECVD, Mater. Sci. Semicond. Process. 9, 802 (2006) | metadata | unverified |
| C-022 | C. J. Powell and A. Jablonski, The NIST Electron Effective-Attenuation-Length Database, J. Surf. Anal. 9, 322 (2002) | metadata | unverified |
| C-023 | J. Hwang et al., A Cylindrical Lens Spectrometer with Parallel Detection for Reflection Electron Energy Loss Spectroscopy, Microsc. Microanal. 31, ozae118 (2025) | abstract | confirmed |
| C-024 | B. L. French and S. W. King, Detection of surface electronic defect states in low and high-k dielectrics using REELS, J. Mater. Res. 28, 2771 (2013) | metadata | unverified |
| C-025 | M. Vos et al., Measurement of the band gap by reflection electron energy loss spectroscopy, J. Electron Spectrosc. Relat. Phenom. 212, 74 (2016) | metadata | unverified |

## Appendix C: Limits of this review

- Outside sources were read as abstracts only, or not at all; several publisher and repository hosts were blocked by the session's network policy. No verdict of Contradicted or Critical rests on an unverified source.
- Values read from figures were taken from the embedded images; reading uncertainties are about ±0.02 in ratios of curve heights and ±5 % in Auger peak heights.
- The order-of-magnitude dislocation estimate is the reviewer's calculation; it assumes dislocations act independently and only near their cores.
- No raw data or software settings were available.
