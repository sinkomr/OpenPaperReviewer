# Review of "Mode-Selective Raman Polarization Switching in the Layered Mott Insulator VOCl"

| | |
|---|---|
| Paper | arXiv:2612.28527, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that in VOCl the polarization direction giving the strongest Raman signal turns by about 90° when the laser photon energy is changed, for two of three Ag phonons and at different energies for each. The raw polar data support this well, with the third mode as a built-in reference, and the 300 K data show that long-range magnetic order is not needed. The weaker part is the explanation. The absorption spectrum offered for "anisotropic electronic resonances" has no stated polarizer and is flat at its maximum above 2.38 eV, and optical anisotropy was not measured, so the Raman data indicate mode-dependent coupling but do not locate or characterize the resonances. Smaller problems can be checked directly: the tabulated 3.06 eV tensor parameters do not reproduce two plotted fits, the flake spectrum does not show all three modes at all energies, one citation is to a different compound, and the data link is a placeholder.

**In plain language.** When light scatters off this crystal, the direction of light polarization that works best flips by a right angle if you change the laser color, and different vibrations flip at different colors. That observation looks solid. Why it happens is not yet pinned down. Some numbers and statements in the supporting material need correcting.

## 2. What the paper establishes

- Mode-selective switching: A1g rotates between 1.96 and 2.21 eV, A3g between 2.21 and 2.41 eV, A2g does not (C-01 to C-04). The data are shown as full polar plots, and the pattern repeats at 300 K.
- Long-range antiferromagnetic order is not required (D-01). The 5 K local temperature was not checked, but the 300 K data carry this conclusion alone.
- The effective tensor ratios recompute from Table S2 and agree with the plots at 1.96–2.41 eV (C-06). The paper states that they are effective values and that optics are not separated (B-06).
- The transition, mode count and phonon assignments (A-02 to A-05), the absorption features (B-03), the repeat of the intensity profile at 300 K and in a flake (B-07, D-05), and the CrSBr precedent (D-04, E-02).
- The outlook statements (E-03, E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Anisotropic resonances are inferred without anisotropic optics (C-09)

The abstract says absorption and tensor analysis indicate that the switching intervals are consistent with coupling to anisotropic electronic resonances. The Methods describe no polarizer for the absorption measurement, so it carries no directional information, and the curve is flat at its maximum from 2.38 eV upward, which for a 300 µm crystal is what a transmission ceiling looks like. The tensor fit is another form of the same Raman data.

In-plane anisotropy of VOCl is not in doubt: the paper cites [18] for it (abstract: polarized Raman shapes) [C-011], and an uncited study reports polarization-dependent absorption (abstract only) [C-010]. Neither abstract gives its size at the four laser energies, and anisotropic optics could itself change |R_aa/R_bb|.

The Raman data do show that the modes differ: dividing each mode's ratio by that of A2g at the same energy, which removes an optical factor common to all modes, gives A1g 6.3, 1.5, 0.91, 1.08 and A3g 18.5, 5.3, 1.4, 1.5 at 1.96, 2.21, 2.41, 3.06 eV. Mode selectivity survives. These quotients do not give the intrinsic ratios, since A2g's own is unknown, so the energy at which an intrinsic ratio crosses one is not fixed: the reported intervals are properties of the measured signal. This assumes the up to 23 meV difference in scattered photon energy between modes changes the optics little. The paper itself says that resonances are not identified and optics not separated (p. 5); it does not say that the absorption measurement lacks a polarizer or saturates. Resolution: polarized optical constants along both in-plane axes.

## 4. Minor and cosmetic points

- Table S2 does not describe Fig. S6 at 3.06 eV (C-07): predicted XY maxima 1.05 (A1g) and 27.7 (A2g); plotted curves about 7 and 53; the largest values any phase allows are 5.2 ± 0.5 and 50 ± 2, so A1g is excluded outright and A2g is at the edge.
- Marked XX maxima range from 25° to 40° modulo 90°, which a single θ0 and a diagonal tensor do not allow (C-08).
- Intensities from four lasers are compared with no response correction described (B-01, B-02, B-05, B-08). A1g at 2.21 and 2.41 eV is a tie within reading error.
- "Strong evidence" for an electronic-band origin from persistence at 300 K and in a flake does not exclude causes common to the apparatus (B-08).
- Each switching bracket overlaps an absorption feature, but the laser spacing is too coarse to associate them (C-10).
- One flake is shown, not "flakes", with no A3g polar data at 2.21 eV (D-02). Fig. S5 shows no A3g peak at 2.21 eV, against the statement that all modes are seen at all energies (D-03).
- [49] concerns CrCl3, not CrI3, and attributes the enhancement mainly to interference (B-09).
- S3 attributes the tilt-activated modes to Z-point phonons; photon momentum is about 1.5 % of the way to Z, and the Bg selection rule explains them (A-07). The work cited there as a CrSBr example, [48], is by its abstract a study of magnetic zone folding in CrOCl.
- Table S1 lists measured B1g and B2g frequencies with no spectrum (A-06).
- "Indirect" 2 eV gap is not shown by the sources opened (A-01); the ligand-p assignment could not be checked (B-04).
- [9] concerns nominally isotropic HfS2 (E-01).
- The data link reads "XXX" (E-04).
- Cosmetic, outside the claim list: [9] and [31] are the same work; S8 cites "Table S1" for the fit table (it is S2) and writes "2.27 eV" for a ratio; a sentence on p. 2 about CrSBr and CrOCl is broken; an affiliation ends "FranceT".

## 5. Concerns raised at intake

None (standard review; the intake question was not asked because the run was automated).

## 6. References

[12] and [22] support their use; [23] does on its abstract. [27], [15], [17] and [9] support part of it. [49] does not support it. [16], read as an abstract, calls VOCl a charge-transfer Mott insulator but gives there no gap or transition energies. [18], read as an abstract, reports polarized Raman anisotropy of VOCl. A study of in-plane optical anisotropy in VOCl (T. Zhang et al., Nano Research 16, 7481, 2023) is not cited; its abstract reports anisotropic absorption, and no verdict rests on it alone.

## 7. Methods

The polarization measurement is well designed for its main purpose: three modes recorded together, two channels, several energies, two temperatures and a second sample form. Fits at three of four energies are self-consistent. The gaps are independent crystal-axis orientation, response correction of intensities, polarized absorption within range, laser heating, sample counts and data availability.

## 8. What would settle the open questions

1. Polarized reflectance or ellipsometry for both in-plane axes, used to correct the tensor elements (settles I-1; the one item needed for the Major finding).
2. More excitation energies between 1.96 and 2.41 eV, with a reference crystal at each.
3. Release of spectra, fit code, θ0 and intensity scales; corrected 3.06 eV rows or plots.
4. Crystal-axis orientation by an independent method.
5. A power series at 5 K; A3g flake data at 2.21 eV; a second flake.
6. Corrections to [49], the Z-point statement, Table S1 and the data link.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: mode-selective switching demonstrated | established |
| C-02: A1g rotates between 1.96 and 2.21 eV | established |
| C-03: A3g rotates between 2.21 and 2.41 eV | established |
| C-04: A2g does not rotate | established |
| C-09: coupling to anisotropic resonances | established in part |
| D-01: magnetic order not essential | established |
| E-03: route to tailoring the response | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Indirect gap of about 2 eV | 1 | Partially Supported | Minor | Medium |
| A-02 | Magnetic and structural transition | 1 | Supported | none | High |
| A-03 | Mode count | 1 | Supported | none | High |
| A-04 | Three Ag modes | 1 | Supported | none | High |
| A-05 | Displacement patterns | 1 | Supported | none | Medium |
| A-06 | Measured B1g and B2g | 1 | Unsupported | Minor | High |
| A-07 | Z-point activation on tilting | 2 | Contradicted | Minor | High |
| B-01 | Nonmonotonic intensity profile | 2 | Partially Supported | Minor | Medium |
| B-02 | Which laser gives the maximum | 2 | Partially Supported | Minor | Medium |
| B-03 | Absorption features | 1 | Supported | none | Medium |
| B-04 | Assignment from the literature | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | Enhancement consistent with resonance | 2 | Partially Supported | Minor | Medium |
| B-06 | Stated limitation on optics | 1 | Supported | none | High |
| B-07 | Same profile at 300 K and in the flake | 1 | Supported | none | Medium |
| B-08 | Persistence as evidence of electronic origin | 2 | Unsupported | Minor | High |
| B-09 | What [49] reports | 1 | Contradicted | Minor | High |
| C-01 | Mode-selective switching exists | 2 | Supported | none | High |
| C-02 | A1g rotation | 2 | Supported | none | High |
| C-03 | A3g rotation | 2 | Supported | none | High |
| C-04 | A2g does not rotate | 1 | Supported | none | High |
| C-05 | XY cannot show switching | 1 | Supported | none | High |
| C-06 | Fitted tensor ratios | 2 | Supported | none | High |
| C-07 | One parameter set for XX and XY at 3.06 eV | 2 | Contradicted | Minor | High |
| C-08 | Common angular offset | 1 | Partially Supported | Minor | Medium |
| C-09 | Mechanism: anisotropic resonances | 2 | Partially Supported | Major | Medium |
| C-10 | Switching intervals against absorption features | 2 | Partially Supported | Minor | Medium |
| D-01 | Magnetic order not essential | 2 | Supported | none | Medium |
| D-02 | Switching in flakes | 1 | Partially Supported | Minor | High |
| D-03 | All modes in the flake at all energies | 1 | Contradicted | Minor | High |
| D-04 | CrSBr thickness range | 1 | Supported | none | High |
| D-05 | 300 K maxima | 1 | Supported | none | Medium |
| E-01 | Background citations | 1 | Partially Supported | Cosmetic | Medium |
| E-02 | CrSBr precedent | 1 | Supported | none | High |
| E-03 | Route to tailoring | 1 | Supported | none | Medium |
| E-04 | Data availability | 1 | Unsupported | Minor | High |
| E-05 | Opening statement | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Mondal et al., Raman polarization switching in CrSBr, npj 2D Materials and Applications 9, 22 (2025) | full_text | confirmed |
| C-002 | N. A. Bogdanov, J. van den Brink, L. Hozoi, Ab initio computation of d-d excitation energies in low-dimensional Ti and V oxychlorides, Physical Review B 84, 235146 (2011) | full_text | confirmed |
| C-003 | L. Kipczak et al., Strong spin-lattice interaction in layered antiferromagnetic CrCl3, Communications Physics (2026) | full_text | confirmed |
| C-004 | S. Glawion et al., Electronic structure of the two-dimensional Heisenberg antiferromagnet VOCl: A multiorbital Mott insulator, Physical Review B 80, 155119 (2009) | full_text | confirmed |
| C-005 | M. Amirabbasi and M. Ekholm, Lattice distortions and magnetic interactions in single-layer VOCl, Physical Review Materials 7, 074003 (2023) | full_text | confirmed |
| C-006 | I. Antoniazzi et al., The effect of temperature and excitation energy on Raman scattering in bulk HfS2, Journal of Physics: Condensed Matter 35, 305401 (2023) | full_text | confirmed |
| C-007 | A. C. Komarek et al., Strong magnetoelastic coupling in VOCl: Neutron and synchrotron powder x-ray diffraction study, Physical Review B 79, 104425 (2009) | full_text | confirmed |
| C-008 | W.-J. Wang et al., Spin-phonon coupling in van der Waals antiferromagnet VOCl, Chinese Physics B 30, 107502 (2021) | abstract | confirmed |
| C-009 | R. Duan et al., Colossal infrared nonlinear optical anisotropy in a 2D charge-transfer Mott insulator, Light: Science & Applications 15, 59 (2026) | abstract | confirmed |
| C-010 | T. Zhang et al., Strong in-plane optical anisotropy in 2D van der Waals antiferromagnet VOCl, Nano Research 16, 7481 (2023) | abstract | confirmed |
| C-011 | R. Wang et al., In-plane optical anisotropy of two-dimensional VOCl single crystal with weak interlayer interaction, Chinese Physics B 31, 096802 (2022) | abstract | confirmed |
| C-012 | M. A. Pimenta et al., Physical Chemistry Chemical Physics 23, 27103 (2021) | metadata | unverified |
| C-013 | X. Ling et al., Nano Letters 16, 2260 (2016) | metadata | unverified |
| C-014 | N. Mao et al., Journal of the American Chemical Society 141, 18994 (2019) | metadata | unverified |
| C-015 | N. Zawadzka et al., Nanomaterials 11, 3109 (2021) | metadata | unverified |
| C-016 | A. Pawbake et al., Magnetic Phases and Zone-Folded Phonons in a Frustrated van der Waals Magnet, ACS Nano 19, 23693 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- [16], [18], [23] and the uncited VOCl anisotropy study (C-008 to C-011) were read as abstracts only.
- [48] was read as an abstract only (C-016). [2] and [6]–[8] were checked as records only (C-012 to C-015); no Contradicted verdict and no Major finding rests on them.
- Other sources opened were read as arXiv preprints, in the sections relevant to the use made of them; published versions were not opened.
- Many background references were checked as records only, and several were not checked because the paper prints no identifiers.
- No raw data are available. Plot values were read from rendered figures, with the uncertainties quoted.
- The arXiv listing abstract was retrieved only in paraphrase.
- The heating estimate uses an assumed thermal conductivity and is an order-of-magnitude bound only.
