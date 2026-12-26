# Review of "Structural supermodulation enables resonant Raman determination of crystalline orientation in Bi2Sr2CaCu2O8+x flakes"

| | |
|---|---|
| Paper | arXiv:2610.36995v1 (submitted 27 Oct 2026) |
| Notices on the paper | none found (arXiv abstract page opened 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper shows, on one bulk Bi-2212 crystal, that in polarized Raman at 532 nm the weak ~27 cm−1 supermodulation (SM) mode peaks along the b axis and the strong ~118 cm−1 Bi/Sr mode peaks along a. HAADF-STEM on two lamellae from the same crystal confirms which direction carries the modulation. This bulk correspondence is the paper's firmest result and is supported (C-05). The paper then applies the 118 cm−1 criterion to one exfoliated flake without an independent check, so the flake claim holds only as an application of an untested transfer (D-02). It measures xx/yy contrast at three wavelengths and interprets the wavelength dependence as an electronic resonance induced by the SM. The data are consistent with an excitation-dependent contrast for the 118 cm−1 mode, but the 532 nm data and the 458/660 nm data come from two different instruments with no polarization cross-calibration, the 660 nm value rests on one mode on a filter edge, and no measurement tests whether the SM causes the resonance (F-06). The single most important reason the mechanism in the title is not established is that no control without (or with altered) SM, and no optical measurement along a and b, was made.

**In plain language.** The authors found a reliable way to tell the two in-plane directions of one large Bi-2212 crystal apart with a laser, and they checked it with an electron microscope. They then used the same trick on a thin flake, but did not check the flake with a second method. They also claim that the effect comes from a resonance caused by a wave-like distortion of the crystal; their measurements at three laser colours are suggestive but were made on two different instruments and do not test that cause directly.

## 2. What the paper establishes

- **Bulk a/b assignment by two independent probes (C-03, C-05, B-05, B-07, G-07).** On one crystal, the ~27 cm−1 maximum and the ~118 cm−1 minimum coincide (~45°), and the reverse at ~135°; STEM shows the modulated BiO layers in the lamella that corresponds to 45° and flat layers in the other. Combining a spectroscopic signal with real-space imaging on the same specimen is a sound design, and the projection geometry matches a modulation along b* [C-002].
- **An internal check against instrumental artefacts at 532 nm (E-02, E-07, Methods Topic 8).** At 532 nm the ~61 and ~460 cm−1 modes are nearly isotropic (5%, 3%) while 27, 52 and 118 cm−1 are strongly anisotropic, so the 532 nm anisotropy is mode selective and not a uniform effect of the setup.
- **Internally consistent arithmetic (E-05, E-06).** The factors ~5 and ~40 and the tensor ratios 1.5, 2.2, 1.1 follow correctly from Table I.
- **Correct symmetry-channel conventions (D-03, G-06, B-06).** With x, y along a, b, crossed xy is B1g (antinodal) and x′y′ is B2g (nodal) in the D4h description [C-001]; a 118 cm−1 maximum along a means |Raa| > |Rbb|.
- **The orthorhombicity value used (A-04)** agrees with its source [C-004].

## 3. Main problems

### 3.1 Critical

**SM-induced resonance is not tested (F-06; also F-07, F-08, F-03).** The abstract states that the anisotropy "originates from an electronic resonance induced by the supermodulation", and the title rests on it. The paper offers an argument, not a measurement: SM-folded bands exist along b* [24], so optical transitions involving them are said to be "accessible for light polarized along b, but not along a" (p. 6), and the 118 cm−1 mode is said to couple to them "with the opposite weighting" (p. 6). The cited ARPES work concerns replica bands within meV of the Fermi level measured at 7 eV photon energy; it does not report optical transitions at 1.9–2.7 eV or their polarization selection [C-003]. No crystal with suppressed or altered SM, and no polarized optical measurement along a and b, was used. Two ordinary alternatives are not excluded: a resonance of the ordinary electronic structure with anisotropic matrix elements, and a non-resonant SM-structural tensor anisotropy whose measured size changes with wavelength through anisotropic optical constants (F-01, F-02). The paper also gives two different mechanisms for the 118 cm−1 anisotropy (p. 4, order along a; p. 6, opposite weighting), which it does not reconcile (C-04, F-08). The orientation method itself does not depend on this mechanism. What would resolve it: the same single-setup multi-wavelength protocol on an SM-suppressed crystal (for example Pb-substituted Bi-2212), and a- and b-polarized reflectivity or ellipsometry at the three wavelengths.

### 3.2 Major

**Flake axes assigned without validation (D-02, D-01, G-01, G-02, G-03).** The flake was oriented from the ~118 cm−1 minimum alone, using the sign found on one bulk crystal; no STEM, diffraction or 27 cm−1 measurement was made on the flake, although the introduction says a flake's anisotropy "cannot simply be assumed" (p. 1). The flake angle data are only in missing Fig. S4 (D-01). In Fig. 3b, the ~118 cm−1 band looks of similar height in xx (aa) and yy (bb), whereas the bulk shows a factor ~5 at 532 nm. "Robust", "rapid" and "non-destructive" (G-02) are not tested on more than one flake, and laser damage was avoided by choosing power, not checked. What would resolve it: a blind test on several flakes whose axes are afterwards determined by STEM or diffraction, with the flake r values shown.

**Wavelength comparison confounded with a change of instrument (E-01, E-03, E-04, F-04, F-05, D-06).** 532 nm data come from a WITec setup described as polarized; 458 and 660 nm data from a HORIBA setup described only as backscattering, with no polarization calibration. The reference modes that are isotropic at 532 nm become 22–25% anisotropic at 458 nm, exactly where an uncalibrated instrument response would show. At 660 nm only the 118 cm−1 mode is reported, on a filter edge in a noisy spectrum (Fig. 4f), so "in-plane contrast ... nearly vanishes at 660 nm" rests on one mode. The "non-monotonic" tensor ratio (F-04) is three single measurements without uncertainties from two setups. The established statement is narrower: for the 118 cm−1 mode, the measured contrast was 40%, 65%, 9% at 458, 532, 660 nm on the setups used. What would resolve it: all wavelengths on one setup, or both setups cross-calibrated on an isotropic reference, with several energies and repeated scans.

**Optical anisotropy not separated from the Raman tensor (F-01, F-03, E-06).** Bi-2212 absorbs at all three wavelengths and, as the paper says (p. 1), its in-plane optical response is anisotropic. The measured xx/yy ratio then includes wavelength-dependent coupling factors for a- and b-polarized light, so a wavelength-dependent ratio does not by itself show a wavelength-dependent tensor, and "must therefore reside in the electronic part of the Raman vertex" overstates the argument.

## 4. Minor and cosmetic points

- Lattice parameters on p. 2 (a = 5.401, b = 5.397 Å, from [54]) give (b − a)/a ≈ −0.07%, inconsistent with the paper's own ≈ 0.3% (A-03, A-04); [19] gives a = 5.399, b = 5.414 Å [C-004]; [20] gives b > a as well [C-002].
- The Fig. 4 caption (higher energies enhance higher-frequency modes, lower energies shift to lower frequencies) contradicts Table I and the text on p. 7 (F-11).
- "Clearly resolved" for the 285–290 cm−1 band in xy overstates a weak, broad feature also present in yy and x′y′ (D-04); "significantly weaker" x′y′ features are not visible in Fig. 3f, and B1g/B2g differences would reflect selection rules, not a/b anisotropy (D-05).
- Extremum uncertainties (±1.1°, ±4.7°) are fit statistics only (B-04); no r value carries an uncertainty (E-02); Fig. 1e shows fits without data, and its 27 cm−1 curve shows much less modulation than r = 95% implies, presumably because of background (Q-2).
- The ~52 cm−1 "second-order amplitude mode" assignment has no citation or test (B-03).
- Flake thickness method not stated (A-05).
- The rotation scheme is described inconsistently (Fig. 1c: polarization rotated; Fig. 1e: polarization fixed, sample rotated); analyzer use in the angle scans not stated (Methods Topic 2).
- The novelty statement that no polarization-resolved study of the SM modes exists conflicts with the paper's own citation of a/b-polarized spectra in [34] (G-04).
- The mechanism given for the 118 cm−1 anisotropy on p. 4 is untested (C-04).
- Citation forms: [9] gives volume 352 (record: Nature 382, 51–54); [34] gives pp. 306–314 and four authors (record: pp. 248–252, five authors); [42] gives Physica C 185, 965–966 (the record with this title is Physica C 181, 179–185). Several citations are attached to statements they do not obviously concern ([17], [28], [33]; [24] for resonance profiles). Fig. 1d's second panel axis reads "Raman shift (a.u.)". Cosmetic.
- No text addressed to reviewers or AI systems was found.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

- [20] Poccia et al. (2011): Supports. Modulation along b*, with micrometre-scale amplitude variation and 0.5–1.1% orthorhombicity in an overdoped crystal [C-002].
- [24] Gao et al. (2020): Supports in part. Superstructure bands along b* exist; the source says nothing about Raman resonance profiles or optical selection rules, for which the paper also cites it [C-003].
- [19] Subramanian et al. (1988): Supports the 0.3% orthorhombicity (abstract) [C-004].
- [52] Lo Sardo et al. (2025): Supports its use for relative twist angles from the ~116 cm−1 mode (abstract) [C-008].
- [54] Konstantinova et al. (2018): Could not access the lattice parameters (abstract only) [C-005].
- [34] Loa et al. (1996) and [42] Boekholt and Güntherodt (1991): Could not access (records only), and both records differ from the citations in pages, volume or author list [C-006, C-007]. These are the main outside supports for the SM-mode assignment and the resonance profiles; their content is unverified.

## 7. Methods

- Laue–Raman–STEM correlation on one crystal: sound design; lamella positions and dose not stated (Topic 1).
- Polarization geometry: rotation scheme and analyzer use unclear; polarization leakage into crossed channels not quantified (Topic 2).
- Two instruments: no polarization cross-calibration; this confounds the wavelength comparison (Topic 3).
- Low-wavenumber cut-off not stated; the 660 nm conclusion rests on one mode on a filter edge (Topic 4).
- Processing: background method, intensity definition and fit settings not given; uncertainties statistical only or absent (Topic 5).
- One crystal, one flake; doping, flake thickness and history not reported (Topic 6).
- Laser power at the sample not given for the bulk scans; damage not tested (Topic 7).
- Controls: the isotropic modes at 532 nm are a useful internal control; no SM-free control (Topic 8).
- Supplementary items S1–S4 and data not available (Topic 9).

## 8. What would settle the open questions

1. **(Resolves the Critical finding, with 2.)** The same multi-wavelength polarized Raman protocol on a Bi-2212 crystal with suppressed or altered SM (for example Pb-substituted), compared with the pristine crystal (F-06).
2. **(Resolves the Critical finding, with 1.)** a- and b-polarized reflectivity or ellipsometry of the crystal at 458, 532 and 660 nm, used to correct the xx/yy ratios for optical anisotropy (F-01, F-03, F-07).
3. All excitation wavelengths on one setup, or both setups cross-calibrated on an isotropic reference, with four or more energies, a low-wavenumber filter at every wavelength and repeated scans for uncertainties (E-01, E-03, E-04, F-04).
4. An independent check (STEM, micro-diffraction, or the 27 cm−1 mode) of the a/b assignment on several flakes, and the flake angle data (Fig. S4) with its r value (D-01, D-02, G-02).
5. Before/after spectra or Tc at the powers used, with the powers stated (G-01, G-02).
6. The supplementary material S1–S3 and the raw spectra (B-04, C-01–C-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01 (H-1): polarized resonant Raman reveals a and b, optically and non-destructively | established in part |
| C-05 (H-2): b axis at the ~27 cm−1 maximum, in counter-phase with the ~118 cm−1 mode along a | established |
| C-03: STEM independently confirms 45° = b | established |
| E-04 (H-3): contrast peaks at 532 nm and nearly vanishes at 660 nm | established in part |
| F-05 (H-4, first part): anisotropy originates from an electronic resonance | established in part |
| F-06 (H-4, second part): resonance induced by the supermodulation | not established |
| D-02 (H-5): axes of exfoliated flakes determined; symmetry channels accessed | established in part |
| G-02 (H-6): robust, non-destructive, purely optical methodology for flakes | established in part |
| G-03 (H-7): rapid orientation tool for cuprate van der Waals heterostructures | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Laue pattern diffuse, not indexable | 1 | Supported | none | Medium |
| A-02 | Arbitrary 0° reference marked on holder | 1 | Supported | none | High |
| A-03 | a = 5.401, b = 5.397 Å [54] | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | (b − a)/a ≈ 0.3% [19] | 1 | Supported | none | Medium |
| A-05 | Flake ~100 nm thick | 1 | Unsupported | Minor | Medium |
| B-01 | 27 cm−1 mode is the SM fundamental | 1 | Cannot Evaluate | Minor | Low |
| B-02 | 27/52 cm−1 visible where 118 is weak [34, 38] | 1 | Cannot Evaluate | Minor | Low |
| B-03 | 52 cm−1 is second-order SM mode | 2 | Unsupported | Minor | Medium |
| B-04 | Extrema at 45° ± 4.7° / ± 1.1° | 2 | Partially Supported | Minor | Medium |
| B-05 | 27 and 118 cm−1 in counter-phase | 2 | Supported | none | Medium |
| B-06 | Raa > Rbb for 118 cm−1 | 1 | Supported | none | High |
| B-07 | 45° suggested to be b (Raman) | 2 | Supported | none | Medium |
| C-01 | SM visible in 45° lamella | 2 | Supported | none | Medium |
| C-02 | No modulation in 135° lamella | 2 | Supported | none | Medium |
| C-03 | STEM confirms 45° = b | 2 | Supported | none | Medium |
| C-04 | 118 cm−1 anisotropy from Bi spacing along a | 2 | Unsupported | Minor | Medium |
| C-05 | b at 27 cm−1 max, counter-phase with 118 (H-2) | 2 | Supported | none | Medium |
| D-01 | Flake extrema at 14° and 104° | 2 | Cannot Evaluate | Major | Low |
| D-02 | Flake axes determined, channels accessed (H-5) | 2 | Partially Supported | Major | Medium |
| D-03 | xy = B1g, antinodal | 1 | Supported | none | High |
| D-04 | 285–290 cm−1 clearly resolved in xy | 1 | Partially Supported | Minor | Medium |
| D-05 | Weaker x′y′ confirms anisotropy | 2 | Unsupported | Minor | Medium |
| D-06 | 532 nm most reliable, including flakes | 2 | Partially Supported | Minor | Medium |
| E-01 | Anisotropies at 458 nm | 2 | Partially Supported | Major | Medium |
| E-02 | Anisotropies at 532 nm | 2 | Supported | none | Medium |
| E-03 | Anisotropy suppressed at 660 nm | 2 | Partially Supported | Major | Medium |
| E-04 | Contrast peaks at 532, vanishes at 660 (H-3) | 2 | Partially Supported | Major | Medium |
| E-05 | Factors ~5 and ~40 | 1 | Supported | none | High |
| E-06 | Tensor ratios 1.5, 2.2, 1.1 | 1 | Supported | none | High |
| E-07 | 52 cm−1 shoulder on isotropic 61 cm−1 | 1 | Supported | none | Medium |
| F-01 | Structural anisotropy would be wavelength independent | 2 | Partially Supported | Major | Medium |
| F-02 | 0.3% cannot explain factor ~5 | 2 | Partially Supported | Minor | Medium |
| F-03 | Anisotropy must be electronic and resonant | 2 | Unsupported | Major | Medium |
| F-04 | Non-monotonic ratio is characteristic of resonance | 2 | Partially Supported | Major | Medium |
| F-05 | Anisotropy from electronic resonance (H-4a) | 2 | Partially Supported | Major | Medium |
| F-06 | Resonance induced by the SM (H-4b) | 2 | Unsupported | Critical | Medium |
| F-07 | Transitions accessible only for b-polarized light | 2 | Unsupported | Major | Medium |
| F-08 | 118 cm−1 couples with opposite weighting | 2 | Unsupported | Minor | Medium |
| F-09 | 458 nm accesses SrO/apical-O states | 2 | Unsupported | Minor | Medium |
| F-10 | 118 cm−1 active, anisotropy collapses at 660 | 2 | Partially Supported | Minor | Medium |
| F-11 | Fig. 4 caption on frequency dependence | 2 | Contradicted | Minor | High |
| G-01 | Raman reveals a and b non-destructively (H-1) | 2 | Partially Supported | Major | Medium |
| G-02 | Robust, rapid, purely optical method (H-6) | 2 | Partially Supported | Major | Medium |
| G-03 | Rapid tool for vdW heterostructures (H-7) | 1 | Partially Supported | Major | Medium |
| G-04 | No polarization-resolved study reported | 1 | Partially Supported | Minor | Low |
| G-05 | Laue/XRD lack volume for flakes | 1 | Cannot Evaluate | Minor | Low |
| G-06 | a, b along d-wave nodes | 1 | Supported | none | Medium |
| G-07 | Laue, Raman, STEM on the same crystal | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Devereaux and Hackl, Rev. Mod. Phys. 79, 175 (2007) | full_text | confirmed |
| C-002 | Poccia et al., Phys. Rev. B 84, 100504(R) (2011), read as arXiv:1108.2140v3 | full_text | confirmed |
| C-003 | Gao et al., Phys. Rev. B 101, 014513 (2020), read as arXiv:1911.02994v1 | full_text | confirmed |
| C-004 | Subramanian et al., Science 239, 1015 (1988) | abstract | confirmed |
| C-005 | Konstantinova et al., Sci. Adv. 4, eaap7427 (2018) | abstract | unverified |
| C-006 | Loa et al., Proc. SPIE 2696 (1996) | metadata | unverified |
| C-007 | Boekholt and Güntherodt, Physica C 181, 179 (1991) | metadata | unverified |
| C-008 | Lo Sardo et al., Adv. Phys. Res. 4, e00108 (2025) | abstract | confirmed |
| C-009 | Pimenta et al., Phys. Chem. Chem. Phys. 23, 27103 (2021) | metadata | unverified |
| C-010 | Yelpo et al., J. Phys.: Condens. Matter 33, 185705 (2021) | abstract | unverified |

## Appendix C: Limits of this review

- Supplementary material S1 (raw angle data), S2–S3 (STEM crystallography, simulated diffraction, Fourier transforms) and S4 (flake angle scan) were not available: not in the PDF and no ancillary files on arXiv. D-01 is Cannot Evaluate for this reason, and B-04, C-01–C-03 and D-02 were judged without them.
- References [34] and [42], the main outside supports for the SM-mode assignment and the resonance profiles, could not be read beyond their records; [54] and [52] only as abstracts; [19] only as abstract. The full texts of [54] and [52] are open access but were not reachable from this session's network.
- The benchmark for ad hoc checklist items P-34 and P-35 (Pimenta et al. 2021) could not be opened; those items stand as unverified judgement.
- Statements about figures (for example the relative heights in Fig. 3b) are read from rendered page images, not from data.
- No literature search was made for later work testing the claims; the review relies on the paper and the sources listed.
- The run was automated and the whole method was run in a single agent; no sub-agents were used.
