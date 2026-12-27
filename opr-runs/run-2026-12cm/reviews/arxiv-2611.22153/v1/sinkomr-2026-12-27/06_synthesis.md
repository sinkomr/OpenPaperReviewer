# Review of "Swift Heavy Ion Tracks in Polymorphs of Titanium Dioxide: The Effects of Electron Beam and Crystal Structures"

| | |
|---|---|
| Paper | arXiv:2611.22153v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper irradiates rutile and anatase TiO2 with swift heavy ions, images the tracks by TEM under controlled electron exposure, and simulates them by molecular dynamics. It establishes that the electron beam changes what is seen: tracks and a hillock order, and granular contrast grows, at stated dose rates. It also shows amorphous tracks in both polymorphs and uneven rutile tracks. Two stronger conclusions need narrowing: that void contrast in rutile is not intrinsic, and that crystal structure through recrystallization explains the difference between the polymorphs. The most important reasons are that no image is shown to be free of beam dose, and that the explanation rests on an experiment at unequal ion energies and on a potential that makes the two polymorphs far more unlike than measured.

**In plain language.** Fast heavy ions leave thin damaged lines in crystals. This study shows that the microscope used to look at those lines can itself repair and alter them. It also finds that the lines look different in two crystal forms of the same compound. The explanation offered for that difference is plausible but not yet demonstrated.

## 2. What the paper establishes

- Exposure to the electron beam produces granular contrast in rutile tracks that is weak or absent in the first low-magnification images, without a visible change of outline at 400 e/Å²/s (A-01, A-02, A-03).
- Rutile tracks and a surface hillock gain lattice order under exposure (A-06, B-03). Re-examining earlier TEM reports is a fair recommendation (F-02).
- Tracks have disordered interiors in both polymorphs (D-01), and longer rutile tracks are narrow in the middle (D-03), as an earlier study also reports.
- Anatase tracks of about 80–250 nm look uniform in width (D-04), in one oblique image at one ion energy and without width profiles.
- Hillocks of about 10 nm are seen by AFM before any electron exposure and by TEM, and contain Ti and O (B-01, B-05, B-06).
- Beam heating is negligible and Ti knock-on is not expected (C-01, C-02); O knock-on is unlikely to drive the early, fast change (C-03, in part).
- Within the model, simulated long rutile tracks narrow mid-film and rutile forms hillocks; sizes agree roughly with experiment (E-01, E-02, E-04, E-06). F-03 is established background.

Done well: before-and-after imaging of the same tracks, a carbon cover over the hillocks, AFM as an independent height check, oblique irradiation to expose whole paths, and growth rates and free energies computed for both polymorphs.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: What the images look like without beam damage is not established (A-04)

The conclusion that Fresnel contrast is not intrinsic rests mainly on low-magnification images (Fig. 1) and a dose-rate sequence on the same tracks (Fig. 2). Fig. 4a, labelled as taken before exposure, already shows a thin bright line along the track core, and the rutile track in Fig. 7a has a bright arc. Those two images were also recorded under dose, so they do not show that the contrast is intrinsic either; no image is shown to be dose-free. An earlier study of rutile read the same contrast as voids from material ejected during track formation [C-001].

![Bright line along a track core before the exposure series](figures/fig4a_crop.png)

*The thin light line running down from the surface. From Fig. 4a of Jia et al., arXiv:2611.22153v1; cropped and enlarged.*

A consideration from mass conservation (speculation; assumes hillock material comes from the track and the matrix does not absorb the loss): two 10 nm hillocks correspond to about 14 % of the volume of a 100 nm track of 9.9 nm width, and 27 % at 50 nm. The beam may gather an existing deficit into visible voids without creating it. A measured density profile before and after exposure would decide this.

#### I-2: The polymorph explanation is not isolated and depends on the potential (E-05, E-08, F-01)

In experiment, the shapes are compared at 561 MeV (anatase) and 1128 MeV (rutile) (Fig. 8). The simulations use one ion for both, so they carry the explanation. Reading Fig. 10c at 2600 K (±0.005 eV/atom), anatase lies about 0.07 eV/atom above rutile in this potential. Calorimetry gives 2.61 ± 0.41 kJ/mol, about 0.009 eV/atom [C-002]. The simulated crossing temperatures are about 2990 and 2340 K; values tabulated in a cited study are 2130 and 1949 K [C-003]. A larger driving force speeds rutile regrowth relative to anatase. A rough rescaling (speculation: fitted barriers held fixed, only Δμ changed) lowers the rate ratio at 2200 K from about 9 to about 2.4; a refit could give a different number. A cited simulation study also finds that large differences in radiation tolerance between TiO2 polymorphs disappear once density is accounted for [C-005]. Density is part of the structural difference, but which property acts is not shown. A potential that reproduces the measured stability gap, runs that vary density at fixed structure, and oblique images at one ion energy would settle it.

## 4. Minor and cosmetic points

- A-08: no dose, camera or defocus is given for Figs. 6–8. The unchanged outlines in Fig. 1 and amorphous interiors in Fig. 7 suggest the size and shape comparisons stand.
- C-03: the knock-on argument compares cross sections and omits dose. With the paper's σ = 1.93×10⁻²⁷ m², displacements per O atom are 0.0016 (first 2 s of Fig. 4), 0.017 (Fig. 1), 0.09 (Fig. 3) and 0.41 (Fig. 4, 500 s), assuming the unchecked 18 eV threshold. The early onset is unlikely to be knock-on; "extremely low" does not hold for the longest exposure.
- A-05: the one-second recrystallization has no time stamp, FFT or fresh tracks.
- A-07: the anatase beam series is only in the missing Fig. S2.
- B-02, B-04: the hillock's starting structure is not visible, so the doubt cast on earlier crystalline hillocks is not yet supported.
- C-04: ionization as the mechanism is a hypothesis reached by exclusion.
- D-02: ±0.7 nm is apparently a distribution width; the 0.6 nm difference in means is then about 6 standard errors.
- E-03: a pressure ratio "of an order of magnitude" is set by a smooth curve crossing zero.
- E-07: interface ordering is not analysed.
- Eq. 1 gives about twice the uniform-disk estimate of the temperature rise; the conclusion is unaffected.
- The dashed curves of Fig. 10a need a different prefactor from the stated k0, which is not given.
- Indexed spacing d(101) = 0.335 nm for anatase is about 5 % below the 0.352 nm expected from handbook lattice constants (recalled, not checked); confirm the calibration.

## 6. References

Supporting their use: [12] (read as preprint), [17] (full text), [22] and [25] (abstracts). In part: [10] is about fluorapatite and mentions zircon only as a contrast; [23] supplies the thermal conductivity, and its tabulated melting points differ by 181 K. Could not be judged: [11], [13], [24], [32], [47]. No notice was found on these; [41], a method reference, has a published correction.

## 7. Methods

Dose series are well designed, but imaging conditions are missing for the comparison figures. Shape claims lack width profiles. Hillock characterization is sound for height and composition. The beam estimates recompute, but the knock-on argument omits the fluence. The simulations lack validation against polymorph energetics and basic set-up details. None of the supplementary material is available.

## 8. What would settle the open questions

1. Dose, defocus and camera for every image, and density profiles of the same track before and after exposure (I-1).
2. Two-phase and spike runs with a potential that matches the measured rutile–anatase enthalpy difference (I-2).
3. Anatase and rutile tracks at one ion energy and dE/dx, imaged at stated low dose, with width profiles (I-2).
4. The dose series at 80 kV (C-03, C-04).
5. The supplementary material.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Fresnel contrast is beam-induced, not intrinsic | established in part |
| A-06: exposure recrystallizes amorphous tracks | established |
| B-03: exposure crystallizes the hillock | established |
| D-01: tracks amorphous in both polymorphs | established |
| D-03: rutile tracks vary in diameter | established |
| D-04: anatase tracks cylindrical at any length | established |
| E-08: recrystallization causes the difference | established in part |
| F-01: crystal structure governs morphology | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No obvious Fresnel contrast before exposure | 2 | Supported | none | Medium |
| A-02 | Fresnel contrast appears after 216 s | 2 | Supported | none | High |
| A-03 | Track outline unchanged by exposure | 1 | Supported | none | Medium |
| A-04 | Fresnel contrast is not intrinsic | 3 | Partially Supported | Major | Medium |
| A-05 | Near-complete recrystallization in about 1 s | 2 | Partially Supported | Minor | Medium |
| A-06 | Exposure recrystallizes amorphous tracks | 2 | Supported | none | Medium |
| A-07 | Anatase tracks recrystallize from the boundary | 2 | Cannot Evaluate | Minor | High |
| A-08 | Beam interference was excluded | 2 | Unsupported | Minor | High |
| B-01 | Conical near-surface track of about 90 nm | 1 | Supported | none | Medium |
| B-02 | Hillock starts amorphous | 2 | Unsupported | Minor | Medium |
| B-03 | Exposure crystallizes the hillock | 2 | Supported | none | Medium |
| B-04 | Earlier crystalline hillocks may reflect the beam | 2 | Unsupported | Minor | Medium |
| B-05 | AFM height agrees with TEM | 1 | Supported | none | Medium |
| B-06 | Hillock is TiO2 | 1 | Supported | none | High |
| C-01 | Beam heating is negligible | 1 | Supported | none | High |
| C-02 | Ti atoms are not knocked on | 1 | Supported | none | Medium |
| C-03 | O knock-on too rare to matter | 2 | Partially Supported | Minor | Medium |
| C-04 | Ionization is the likelier mechanism | 2 | Partially Supported | Minor | Medium |
| D-01 | Tracks amorphous in both polymorphs | 1 | Supported | none | Medium |
| D-02 | Diameters comparable within uncertainty | 2 | Partially Supported | Minor | Medium |
| D-03 | Rutile tracks vary with length | 2 | Supported | none | Medium |
| D-04 | Anatase tracks cylindrical at any length | 2 | Supported | none | Medium |
| E-01 | MD tracks agree with experiment in size | 1 | Supported | none | Medium |
| E-02 | Hillocks in simulated rutile only | 2 | Supported | none | Medium |
| E-03 | Pressure differs by nearly a factor of ten | 2 | Partially Supported | Minor | Medium |
| E-04 | Simulated long rutile tracks are hourglass-like | 2 | Supported | none | Medium |
| E-05 | Rutile crystallizes about ten times faster | 2 | Partially Supported | Major | Medium |
| E-06 | Fitted activation energies | 1 | Supported | none | Medium |
| E-07 | Interface ordering explains the kinetic difference | 2 | Unsupported | Minor | Medium |
| E-08 | MD shows recrystallization causes the difference | 2 | Partially Supported | Major | Medium |
| F-01 | Morphology is governed by crystal structure | 2 | Partially Supported | Major | Medium |
| F-02 | Earlier TEM observations should be re-examined | 1 | Supported | none | High |
| F-03 | Amorphous cylindrical tracks in three materials | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. Zhai, S. Nan, L. Xu, W. Li, Z. Li, P. Hu, J. Zeng, S. Zhang, Y. Sun, J. Liu, Fine structure of swift heavy ion track in rutile TiO2, Nucl. Instrum. Methods Phys. Res. B 457, 72 (2019); arXiv preprint 2018, arXiv:1806.09756 | full_text | confirmed |
| C-002 | M. R. Ranade, A. Navrotsky, H. Z. Zhang, J. F. Banfield, S. H. Elder, A. Zaban, P. H. Borse, S. K. Kulkarni, G. S. Doran, H. J. Whitfield, Energetics of nanocrystalline TiO2, PNAS 99, 6476 (2002), doi:10.1073/pnas.251534898 | full_text | confirmed |
| C-003 | H. Rath, B. N. Dash, A. Benyagoub, N. C. Mishra, Sensitivity of Anatase and Rutile Phases of TiO2 to ion irradiation: Examination of the applicability of Coulomb Explosion and Thermal Spike Models, Sci. Rep. 8, 11774 (2018), doi:10.1038/s41598-018-30281-4 | full_text | confirmed |
| C-004 | R. A. Rymzhanov, N. Medvedev, J. H. O'Connell, A. Janse van Vuuren, V. A. Skuratov, A. E. Volkov, Recrystallization as the governing mechanism of ion track formation, Sci. Rep. 9, 3837 (2019), doi:10.1038/s41598-019-40239-9 | full_text | confirmed |
| C-005 | M. J. Qin et al., Density and structural effects in the radiation tolerance of TiO2 polymorphs, J. Phys.: Condens. Matter 25, 355402 (2013), doi:10.1088/0953-8984/25/35/355402 | abstract | confirmed |
| C-006 | W. Li, L. Wang, K. Sun, M. Lang, C. Trautmann, R. C. Ewing, Porous fission fragment tracks in fluorapatite, Phys. Rev. B 82, 144109 (2010), doi:10.1103/PhysRevB.82.144109 | abstract | confirmed |
| C-007 | J. H. O'Connell, V. A. Skuratov, A. Janse van Vuuren, M. Saifulin, A. Akilbekov, Near surface latent track morphology of SHI irradiated TiO2, Phys. Status Solidi B 253, 2144 (2016), doi:10.1002/pssb.201600473 | abstract | confirmed |
| C-008 | A. K. Gupta et al., Nanoscale core-shell structure and recrystallization of swift heavy ion tracks in SrTiO3, Nanoscale 16, 14366 (2024), doi:10.1039/D4NR01974A | abstract | confirmed |
| C-009 | A. Reinhardt, Phase behaviour of empirical potentials of titanium dioxide, J. Chem. Phys. 151, 064505 (2019), arXiv:1908.03497 | abstract | confirmed |
| C-010 | J. G. Lee, C. J. Pickard, B. Cheng, High-pressure phase behaviors of titanium dioxide revealed by a Δ-learning potential, arXiv:2111.12968 (2021), arXiv:2111.12968 | abstract | confirmed |
| C-011 | J. Lan, P. Zhai, S. Nan, L. Xu, et al., Phase stability of pre-irradiated CeO2 with swift heavy ions under high pressure up to 45 GPa, J. Am. Ceram. Soc. 105, 2889 (2022; online 2021), doi:10.1111/jace.18273 | abstract | confirmed |
| C-012 | M. Robinson, N. A. Marks, G. R. Lumpkin, Structural dependence of threshold displacement energies in rutile, anatase and brookite TiO2, Mater. Chem. Phys. 147, 311 (2014), doi:10.1016/j.matchemphys.2014.05.006 | metadata | unverified |
| C-013 | N. Ishikawa, T. Taguchi, H. Ogawa, Comprehensive Understanding of Hillocks and Ion Tracks in Ceramics Irradiated with Swift Heavy Ions, Quantum Beam Sci. 4, 43 (2020), doi:10.3390/qubs4040043 | metadata | unverified |
| C-014 | M. Matsui, M. Akaogi, Molecular dynamics simulation of the structural and physical properties of the four polymorphs of TiO2, Mol. Simul. 6, 239 (1991), doi:10.1080/08927029108022432 | metadata | unverified |
| C-015 | R. F. Egerton, P. Li, M. Malac, Radiation damage in the TEM and SEM, Micron 35, 399 (2004), doi:10.1016/j.micron.2004.02.003 | metadata | unverified |
| C-016 | M. D. Wilkinson et al., The FAIR Guiding Principles for scientific data management and stewardship, Sci. Data 3, 160018 (2016), doi:10.1038/sdata.2016.18 | metadata | unverified |
| C-017 | N. A. Medvedev, R. A. Rymzhanov, A. E. Volkov, Corrigendum (to paper reference [41]), J. Phys. D: Appl. Phys. 49, 369501 (2016), doi:10.1088/0022-3727/49/36/369501 | metadata | unverified |

## Appendix C: Limits of this review

- Figs. S1–S4, Table S1 and the TREKIS data were not available.
- [10], [11], [13], [22], [25] were read as abstracts; [12] as a preprint; [24], [32], [47] were not read.
- Some hosts were refused by the session's network settings, so their open copies were not opened.
- Sizes, lengths and Fig. 9 and 10 values were read from the embedded images; uncertainties are stated where used.
- No raw data or simulation inputs were available.
- The checklist benchmarks C-015 and C-016, the correction notice C-017 and the card sources were not opened.
