# Review of "Engineering magnetic anisotropy and ferromagnetism in topological Kagome metal GdV6Sn6 via Nd substitution"

| | |
|---|---|
| Paper | arXiv:2606.06734v1 |
| Notices on the paper | none found on the arXiv listing; the listed journal version (Phys. Rev. B 113, 224417) was not read |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It reviews arXiv v1; the published article may differ.

## 1. Summary

The paper reports single crystals of NdxGd1-xV6Sn6 (x = 0, 0.05, 0.5, 0.75, 1) with XRD, magnetization, magnetoresistance (MR), Hall and angle-dependent MR data. The central trend holds: Nd substitution lowers the magnetic transition from about 5 K to about 2 K and makes the c axis the easy direction, low-field MR is negative in all samples, and a four-fold angular term grows at high field. Several further statements do not hold as written. A ferromagnetic ground state and long-range order at high Nd content are not demonstrated; the GdV6Sn6 moment in Fig. 2c is about 4 µB against an established 7; the high-field MR is not nearly quadratic; the single-band values above 100 K are not usable as carrier densities; and the two-fold AMR of GdV6Sn6 grows with field inside the positive MR, not with magnetism. The most important single point is that the mechanisms offered for the transport data are not separated from ordinary orbital, geometric and multiband effects.

**In plain language.** The authors grew a family of layered magnetic metals in which one rare-earth element is gradually replaced by another. The data show that the replacement changes which direction the material magnetizes most easily. Several explanations of the electrical measurements, and the exact kind of magnetic order, are not yet established by what is shown. Some numbers and table entries need correction.

## 2. What the paper establishes

- Average P6/mmm structure with split rare-earth and Sn sites at high Nd content (A-02, A-03); no earlier report of NdV6Sn6 crystals was found in a limited search (A-05).
- GdV6Sn6 orders near 5 K (B-01); its two field directions overlap at high field (B-04); Nd-rich crystals are c-easy, against the direction demagnetization would act (B-05); Gd3+ single-ion isotropy is standard (B-08).
- A resistivity kink at 5 K in Gd-rich crystals that is not seen at high Nd (C-01, C-02); negative MR at 2 K in all samples (C-03), tied to magnetization and strongest near the transition (C-04, C-06, C-07).
- Nonlinear Hall resistivity below 100 K and linear positive slope at 200-300 K (D-01, D-02).
- Overlapping low-field curves for x = 0, a broadening low-field peak for NdV6Sn6 (E-01, E-02); a four-fold AMR term growing with field, with a two-fold phase that differs by 90° between the end compounds (E-04, E-05, E-09).

Done well: both field directions for every composition, MR and Hall over 2-300 K, restriction of the two-band fit to a temperature where MR is positive, and raw angular data plotted with the fits.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Ferromagnetic ground state and long-range order not shown (B-11, B-12)

The evidence is a c-axis response, a susceptibility cusp and ZFC/FC splitting. The paper itself says the Arrott plots suggest no well-defined spontaneous magnetization. Crystals with split sites can show the same features from glassy or short-range freezing. The parent compound has incommensurate order, not ferromagnetism [C-002]. Heat capacity, AC susceptibility or diffraction would decide.

#### I-2: Origin of the positive MR (C-08, C-11)

Fig. 4a at 2 K reads -0.072, -0.011 and +0.060 at 3, 6 and 9 T, an effective exponent of about 1.3 (1.1-1.5), not 2 (the 50 K curve, positive throughout, gives the same; 100 K about 1.6). Earlier work on GdV6Sn6 reports linear [C-001] or H^0.75 [C-004] behaviour. Orbital MR remains possible, but the quadratic form offered for it is not in the data and no mobility at low temperature is given. A log-log fit and a Kohler plot would decide.

#### I-3: Two-fold AMR assigned to negative MR and magnetism (E-08)

The paper states that below 1 T the GdV6Sn6 curves collapse, "indicating isotropic negative MR" (p. 10). In Fig. 6a the low-field minima hardly depend on angle, while the rise above them is about 0.13 at 0° and 0.08 at 90°. The two-fold amplitude grows about five-fold from 1 to 9 T with M saturated. Lorentz-force geometry or Fermi-surface anisotropy would do this. For NdV6Sn6 the low-field two-fold term does follow the magnetic easy axis. A non-magnetic reference and a stated rotation geometry would separate the terms.

## 4. Minor and cosmetic points

- Table 1 gives "Nd0.25Gd0.75V6.9Sn6.3" for nominal Nd0.75Gd0.25V6Sn6, probably a transposed entry; the x = 0.75 susceptibilities fit the series (A-01). Correct it or give the EDS spectrum.
- The minority rare-earth site sits at z = 0.34 or 0.66 against 0.50, about 1.5 Å, which is not the "tiny translation" of p. 5 (A-04). The space group is not affected.
- GdV6Sn6 (x = 0) saturates near 4.2 µB/f.u. in Figs. 2c and 4f against about 7 in three earlier studies [C-001, C-003, C-004]; x = 0.05 reads about 6. A mass or normalization error is the likely cause. The anisotropy result does not depend on the scale, but the magnitudes should be remeasured or corrected (B-06).
- Above 100 K, 1/(e RH) gives 2.6×10^22 to 2×10^23 cm^-3, about 6 to 48 holes per formula unit, far above the 100 K two-band values. A single-band fit has precedent for YV6Sn6 [C-001], but these are effective Hall numbers, not densities (D-06).
- "Density and mobility do not show very strong variation" is contradicted by plotted factors of 7 to 8 at 200 K. The 100 K two-band densities vary only about two-fold, so the hedged inference keeps some support (D-07).
- The missing anomalous Hall signal is expected at ρ(2 K) of about 2 µΩ cm: σAH up to 10^3 Ω^-1 cm^-1 gives below 0.004 µΩ cm, against 0.8 µΩ cm at 9 T. The paper offers cancellation only as a possibility (D-09).
- χab > χc in GdV6Sn6 is of the size a plate-like shape alone gives; no demagnetization correction (B-03).
- "Soft ferromagnetism" conflicts with diffraction results (B-02); x = 0.05 breaks the stated susceptibility trend (B-07).
- Negative MR "above 20 K" is not shown: 20 K negative, 50 K positive; ref. [48] reports positive MR at 20 K (C-05).
- "Nearly 15 %" holds for x = 0 only; x = 0.05 gives about 11 % (C-09). Mobility rise at low T is argued, not measured (C-10).
- Fit-dependent quantities lack uncertainties and the fits are not available (D-03, D-04, D-05); no anomalous-Hall bound (D-08).
- Guide lines in Fig. 6g,h run below the lowest measured field; four-fold terms stay smaller than two-fold (E-03). Equal δ4 carries only a sign (E-07).
- Text writes C2/C4 where the figure plots C4/C2 (E-06, cosmetic). The caption of Fig. 6b names Nd0.05Gd0.95V6Sn6 while the panel says NdV6Sn6 (E-02). The text calls the black dotted lines white (E-03).
- Ref. [57] concerns weak-field Hall conductivity (F-01); "previously unexplored" is too broad given ZrV6Sn6 work (F-02); the spintronic outlook names nothing testable (F-03).
- Arrott-plot claims cannot be evaluated without the supplement (B-09, B-10).

## 6. References

Refs. [42], [31], [44], [45], [50], [51], [52], [59], [60] support their use. [48], [49] and [43] support it in part: they agree on the transition but report a 7 µB moment, and [48] and [49] report non-quadratic high-field MR. [53] supports the functional form only (abstract read). [57] could not be judged from its abstract. Details are in `04_references/`.

## 7. Methods

Structure: refined for all compositions, but without statistics or uncertainties. Magnetometry: both directions measured, but no masses, shapes or demagnetization treatment. Transport: wide temperature range; multiband treatment incomplete. AMR: raw data shown; geometry and non-magnetic reference missing. No error bars, crystal counts or data statement.

## 8. What would settle the open questions

Smallest set for the main points: (1) heat capacity and AC susceptibility for x ≥ 0.5; (2) log-log and Kohler analysis of the high-field MR; (3) AMR of YV6Sn6 in the same geometry and an H ⊥ I rotation. Then: EDS spectra, crystal masses with a remeasured M(H) of GdV6Sn6, two-band fits with uncertainties, refinement files, demagnetization correction, the supplement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: P6/mmm retained through NdV6Sn6 | established |
| B-05: isotropic magnetization becomes c-easy | established |
| B-11: ferromagnetic-like ground state | established in part |
| C-03: low-field negative MR in all samples | established |
| C-11: crossover from magnetic scattering and orbital MR | established in part |
| E-04: four-fold term emerges at high field | established |
| E-08: two-fold from negative MR, four-fold from positive | established in part |
| E-09: Nd switches the two-fold phase, not the four-fold | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | EDS compositions close to nominal | 1 | Contradicted | Minor | High |
| A-02 | P6/mmm retained | 2 | Supported | none | Medium |
| A-03 | Split sites at high Nd | 2 | Supported | none | Medium |
| A-04 | "Tiny translation" of the rare-earth site | 2 | Contradicted | Minor | High |
| A-05 | NdV6Sn6 as a new member | 2 | Supported | none | Low |
| B-01 | 5 K transition in GdV6Sn6 | 1 | Supported | none | High |
| B-02 | Soft ferromagnetism from irreversibility | 2 | Partially Supported | Minor | Medium |
| B-03 | ab easy plane in GdV6Sn6 | 2 | Partially Supported | Minor | Medium |
| B-04 | High-field overlap for x = 0 | 1 | Supported | none | High |
| B-05 | Isotropic becomes c-axis anisotropic | 2 | Supported | none | High |
| B-06 | Plotted moments of the M(H) curves | 1 | Contradicted | Minor | High |
| B-07 | Reduced Tc and susceptibility, pronounced irreversibility | 1 | Partially Supported | Minor | High |
| B-08 | Gd3+ isotropy | 1 | Supported | none | High |
| B-09 | Curved Arrott plots | 2 | Cannot Evaluate | Minor | High |
| B-10 | Field-stabilized ferromagnetic-like state | 2 | Cannot Evaluate | Minor | High |
| B-11 | Ferromagnetic-like ground state | 2 | Partially Supported | Major | Medium |
| B-12 | Long-range order persists at high Nd | 2 | Unsupported | Major | Medium |
| C-01 | Resistivity kink | 1 | Supported | none | High |
| C-02 | Kink suppressed at high Nd | 2 | Supported | none | Medium |
| C-03 | Low-field negative MR in all samples | 1 | Supported | none | High |
| C-04 | MR drop and polarization | 2 | Supported | none | High |
| C-05 | Negative MR persists above 20 K | 1 | Unsupported | Minor | High |
| C-06 | Strongest near the transition | 1 | Supported | none | High |
| C-07 | Spin-scattering suppression | 1 | Supported | none | Medium |
| C-08 | Nearly quadratic high-field MR, orbital origin | 2 | Contradicted | Major | Medium |
| C-09 | Positive component nearly 15 % | 2 | Partially Supported | Minor | High |
| C-10 | Mobility rise explains low-temperature positive MR | 2 | Unsupported | Minor | Medium |
| C-11 | Crossover assigned to magnetic scattering and orbital MR | 2 | Partially Supported | Major | Medium |
| D-01 | Nonlinear Hall means multiband | 1 | Supported | none | High |
| D-02 | Positive slope above 100 K | 1 | Supported | none | Medium |
| D-03 | Two-band fit quality | 2 | Cannot Evaluate | Minor | High |
| D-04 | Carrier densities at 100 K | 2 | Cannot Evaluate | Minor | Medium |
| D-05 | Mobilities at 100 K | 2 | Partially Supported | Minor | Medium |
| D-06 | Single-band analysis above 100 K | 2 | Unsupported | Minor | Medium |
| D-07 | Density and mobility insensitive to Nd | 2 | Contradicted | Minor | High |
| D-08 | No visible magnetic Hall contribution | 2 | Partially Supported | Minor | Medium |
| D-09 | Berry-curvature cancellation | 2 | Unsupported | Minor | Medium |
| E-01 | Collapsed low-field curves for x = 0 | 1 | Supported | none | High |
| E-02 | Peak shape for NdV6Sn6 | 2 | Supported | none | Medium |
| E-03 | Two-fold to four-fold crossover | 2 | Partially Supported | Minor | High |
| E-04 | Four-fold component emerges at high field | 2 | Supported | none | High |
| E-05 | Fit quality | 2 | Supported | none | Medium |
| E-06 | Ratio written inverted | 1 | Contradicted | Cosmetic | High |
| E-07 | Equal δ4 means common mechanism | 2 | Unsupported | Minor | High |
| E-08 | Two-fold from negative MR, four-fold from positive MR | 2 | Partially Supported | Major | Medium |
| E-09 | Nd switches the two-fold phase only | 2 | Supported | none | Medium |
| F-01 | Negative-curvature Fermi surface and higher harmonics | 1 | Partially Supported | Minor | Medium |
| F-02 | "Previously unexplored" anisotropic transport | 2 | Partially Supported | Minor | Medium |
| F-03 | Spintronic and topological implications | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | G. Pokharel et al., Electronic properties of the topological kagome metals YV6Sn6 and GdV6Sn6, Phys. Rev. B 104, 235139 (2021) | full_text | confirmed |
| C-002 | Z. Porter et al., Incommensurate magnetic order in the Z2 kagome metal GdV6Sn6, Phys. Rev. B 108, 035134 (2023) | full_text | confirmed |
| C-003 | C. Dhital et al., Fermi surface of the magnetic kagome compound GdV6Sn6 investigated using de Haas-van Alphen oscillations, Phys. Rev. B 109, 235145 (2024) | full_text | confirmed |
| C-004 | H. Ishikawa et al., GdV6Sn6: A Multi-carrier Metal with Non-magnetic 3d-electron Kagome Bands and 4f-electron Magnetism, J. Phys. Soc. Jpn. 90, 124704 (2021) | full_text | confirmed |
| C-005 | X. Huang et al., Anisotropic magnetism and electronic properties of the kagome metal SmV6Sn6, Phys. Rev. Materials 7, 054403 (2023) | full_text | confirmed |
| C-006 | W. Ma et al., Anomalous Hall effect in the distorted kagome magnets (Nd,Sm)Mn6Sn6, Phys. Rev. B 103, 235109 (2021) | full_text | confirmed |
| C-007 | G. Acharya et al., Insulator-to-Metal Transition and Isotropic Gigantic Magnetoresistance in Layered Magnetic Semiconductors, Advanced Materials 36, 2410655 (2024) | full_text | confirmed |
| C-008 | K. Manna et al., From Colossal to Zero: Controlling the Anomalous Hall Effect in Magnetic Heusler Compounds via Berry Curvature Design, Phys. Rev. X 8, 041045 (2018) | full_text | confirmed |
| C-009 | S. Karki Chhetri et al., Large negative magnetoresistance in antiferromagnetic Gd2Se3, Phys. Rev. B 111, 014431 (2025) | full_text | confirmed |
| C-010 | J. Hu, S.-Y. Xu, N. Ni, Z. Mao, Transport of Topological Semimetals, Annual Review of Materials Research 49, 207 (2019) | full_text | confirmed |
| C-011 | P. Li et al., Origin of the twofold and fourfold symmetric anisotropic magnetoresistance in epitaxial Fe3O4 films, Journal of Applied Physics 108, 093921 (2010) | abstract | confirmed |
| C-012 | N. P. Ong, Geometric interpretation of the weak-field Hall conductivity in two-dimensional metals with arbitrary Fermi surface, Phys. Rev. B 43, 193 (1991) | abstract | confirmed |
| C-013 | S. Zhang, Q. Wu, Y. Liu, O. V. Yazyev, Magnetoresistance from Fermi surface topology, Phys. Rev. B 99, 035142 (2019) | full_text | confirmed |
| C-014 | S. Lv et al., Field-Induced Butterfly-Like Anisotropic Magnetoresistance in a Kagome Semimetal Co3In2S2, Advanced Functional Materials 35, 2412876 (2025) | abstract | confirmed |
| C-015 | J. Lee and E. Mun, Anisotropic magnetic property of single crystals RV6Sn6 (R = Y, Gd - Tm, Lu), arXiv:2206.02924 (2022) | full_text | confirmed |
| C-016 | Y. Deng et al., Anisotropy of linear magnetoresistance in Kagome metal ZrV6Sn6, arXiv:2511.05023 (2025) | full_text | confirmed |
| C-017 | N. Nagaosa, J. Sinova, S. Onoda, A. H. MacDonald, N. P. Ong, Anomalous Hall effect, Rev. Mod. Phys. 82, 1539 (2010) | full_text | confirmed |
| C-018 | A. Aharoni, Demagnetizing factors for rectangular ferromagnetic prisms, Journal of Applied Physics 83, 3432 (1998) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material (Figs. S1-S3) was not available: none on arXiv; the publisher page answered 403.
- The published journal version was not read.
- Most sources were read as arXiv preprints; [53], [57], [60] and the demagnetization reference only as abstracts.
- Values read from plots carry the stated reading uncertainties; no raw data were available.
- The prior-work searches for NdV6Sn6 and angle-dependent MR were limited web searches.
