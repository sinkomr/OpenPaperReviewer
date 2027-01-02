# Review of "Isotropic Dirac fermion and anomalous oscillator strength of zeroth Landau level transition"

| | |
|---|---|
| Paper | arXiv:2512.14282v1 |
| Notices on the paper | none found (arXiv listing; publisher page of Commun. Phys. 8, 376, doi:10.1038/s42005-025-02288-7) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magneto-infrared reflectivity of LaAlSi with the field along four directions and concludes that a three-dimensional, isotropic, massive Dirac fermion is present, and that its lowest Landau-level line is anomalously strong because of partial Pauli blocking and coupling to a plasma edge. The measured peak energies agree across the four directions to about 1%, which is the most solid result. The massive-Dirac description holds approximately: the curves drawn in Fig. 2c are Eq. (4) with three different velocities, not the one quoted. The explanation of the strong lowest line is plausible but not demonstrated: no oscillator strength is extracted from the data, the size of either mechanism in this crystal is not fixed, and the zero-field reflectivity is not shown. No finding is rated Critical. The supplementary material was not available.

**In plain language.** The authors shine infrared light on a crystal in a strong magnetic field and see absorption-like features that move with the field. The features look the same whichever way the field points, and that part holds up. The simple one-formula description fits less well than the figure suggests. The reasons given for one very strong feature could work, but the paper does not show how much they do.

## 2. What the paper establishes

- Three field-dispersing series of lines, extrapolating to a finite energy (A-03), which is not a gapless Weyl ladder (B-05).
- The peak energies evolve alike in Faraday and Voigt geometry (A-04); isotropy of the effective velocity at the percent level (C-01), unaffected by the differing backgrounds (E-02).
- With the indices of the quantum fit, the semiclassical data collapse for a zero index shift (B-09).
- A [110] field is a useful extra test (C-07), and a pocket this isotropic is a closer low-energy analogue of a free-space Dirac particle than anisotropic ones (E-03).
- A resonance near a plasma edge gives a larger reflectivity feature, as Fig. 5b shows (D-06).

Using four field directions on one family of crystals is a strong design: it excludes a two-dimensional origin and tests anisotropy directly.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The explanation of the strong lowest line is not demonstrated (D-03, D-04, D-05, D-07)

- **Partial excitation (D-03, calculation).** Unblocking −0 → +1 can raise the T0 peak weight towards, not above, its filled value, by at most about a factor of two. With dispersion along the field the total T0 weight changes far less (it keeps 87–94% for a Fermi level 5–15 meV below the −0 edge). E_F and Γ are not given. Fig. 5a(v) also raises T1/T2 from 1.5 to 2.1, which this mechanism does not affect.
- **Plasma energy (D-05).** The paper quotes about 100 meV from ref. 13. The arXiv version of ref. 13 reports, at room temperature, an edge near 900 cm^-1 (112 meV) for the family, highest for LaAlSi; for LaAlSi about 1045 cm^-1 (130 meV) in a figure and 1500 cm^-1 (186 meV) in the text (C-002).
- **Not shown (D-04, D-07).** The zero-field reflectivity R_0, which would show the edge, is not plotted in the main text; the parameters of Fig. 5c are in the supplement, which was not available.

Both effects can act in the stated direction; that together they explain the T0 feature is not shown. An R_0 spectrum at 5 K and a model using it that reproduces T0/T1 would settle this.

#### I-2: The drawn fit is not the quoted massive Dirac fit (B-01, B-02, B-03)

![Fig. 2c with Eq. (4) overlaid](figures/fig2c_eq4_overlay.png)

*What to look at: the black dashed curves against the coloured ones, mainly for T0. From Fig. 2c of Shi et al., arXiv:2512.14282v1; cropped; dashed Eq. (4) with Δ = 27.3 meV and v = 4.743×10^5 m/s added by this review.*

**Calculation.** The three coloured curves are reproduced to 0.06 meV rms by Eq. (4) with Δ = 27.25 meV and v = 5.177, 4.654 and 4.858 ×10^5 m/s for T0, T1, T2. With the one quoted velocity the B∥[001] points lie on average 5.0 meV above the curve for T0, 2.9 meV below it for T1 and 3.8 meV above it for T2. The quoted v and Δ carry no uncertainty. What survives is a gapped, approximately Dirac-like, three-dimensional band pair. A joint fit with residuals would settle how good the single-cone description is.

#### I-3: "Oscillator strength" is not measured (D-01, D-02)

The T0 feature in R_B/R_0 is several times larger than T1, but reflectivity contrast depends on the dielectric background and linewidth. No σ1 or fitted weight from data is given. Theory already predicts T0 > T1: Fig. 5a(v) shows about 1.5 to 2.0, and this review's calculation for Eq. (1), integrated along the field, gives 1.33 at 8 T and 1.45 at 17.5 T. The cited graphene study also finds weights that fall with index (C-004). Integrated weights from a Kramers-Kronig or Drude-Lorentz analysis would settle it.

#### I-4: Transitions expected for light polarized along B are not addressed (B-07)

**Calculation.** Eq. (1) gives Δn = 0 transitions for E∥B, each about half as strong as the E⊥B T0 line, at 2·sqrt(Δ² + 2neħv²B) (154 meV for n = 1 at 17.5 T). In Voigt geometry at normal incidence part of the light may have E∥B, and Fig. 1d shows no resolved line there, with a minimum near 138 meV. Massive-Dirac selection rules of this kind are reported in theory (C-005). The paper's Supplementary I, not available, may answer this, for example through the polarization. Polarized Voigt spectra would decide.

#### I-5: Nothing tests the "topological nature" (C-03)

Velocity and gap are isotropic within the data's precision, but a gapped Dirac dispersion with zero index shift does not distinguish an inverted from a trivial gap (C-007). No calculation locates the band. A band calculation identifying the gap and its invariant is needed.

## 4. Minor and cosmetic points

- (00l) XRD and Raman show orientation more than "quality" (A-01).
- The 40-node photoemission citation is for LaAlGe only (A-02).
- The common intercept is imposed by the model (B-04).
- "Much higher fields" overstates the case for one reported pocket (B-06): ref. 14 has a nearly angle-independent 7.96 T pocket (C-001), about twice the field where T0 appears, while its 47.8 T pocket is far higher. **Speculation:** the 7.96 T pocket's mass matches the Dirac band, but the T0 onset at 4 T argues against identifying them; oscillations on the measured crystal would decide.
- The semiclassical collapse is not independent of the quantum fit (B-08).
- Table 1 masses come from a fixed Δ (C-02); v_x and v_y differ by 1.5% despite tetragonal symmetry (C-04); the third digit of I = 0.997 is not resolved (C-05).
- The Fig. 4 survey omits a magneto-optical report of about 0.9 for a Kane-type cone in Cd3As2 (C-06; C-003).
- The Hall data for the Fermi-level placement were not available, and ref. 14 reports electron-type Hall response (D-08).
- Reasons for the unseen Weyl fermions are listed but untested (E-01).
- Cosmetic: "Figs. 1b and c" on p. 8 should be Figs. 1c and d; "Theorical" in the Fig. 5 title; "On the basics of"; ref. 15 is dated 2024 but was published in 2020 (C-011).

## 6. References

Ref. 50 and ref. 47 support their use. Ref. 13 supports the 100 meV value only roughly (preprint version; its own text and figure disagree for LaAlSi). Ref. 14 supports the "much higher fields" statement for one of its two pockets. Ref. 11 covers LaAlGe only; ref. 12 (abstract) covers the RAlX family. Refs. 67 and 68 support in part: 2D systems, and weights that fall with index. Other references were not opened.

## 7. Methods

Four field directions and two instruments make a good isotropy test, and the raw peak energies agree. The weaknesses are shared: peaks are read from a reflectivity ratio without stated uncertainties, the drawn fit departs from the quoted parameters, polarization and R_0 are not given, intensities are not extracted as spectral weights, and data are available only on request.

## 8. What would settle the open questions

1. R_0 at 5 K with its Drude-Lorentz fit, and σ1 spectra at field with integrated T0, T1, T2 weights.
2. The magneto-optical model with E_F, Γ, kz integration and that R_0 background, overlaid on line cuts.
3. A joint fit of all geometries with one (Δ, v), residuals and uncertainties.
4. Polarized Voigt spectra.
5. Quantum oscillations on the measured crystal.
6. A band calculation locating the gap.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: three-dimensional massive Dirac fermions across E_F | established in part |
| C-01: isotropic Fermi velocity | established |
| C-03: isotropy of topology, velocity and mass | established in part |
| D-01: unusually large T0 oscillator strength | established in part |
| D-04: attribution to partial excitation and plasma coupling | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal characterization | 1 | Partially Supported | Minor | High |
| A-02 | Weyl nodes confirmed | 1 | Partially Supported | Minor | Medium |
| A-03 | Landau-level features | 1 | Supported | none | High |
| A-04 | Faraday and Voigt evolve alike | 1 | Supported | none | High |
| B-01 | Massive Dirac fermions across E_F | 2 | Partially Supported | Major | High |
| B-02 | Fit of Eq. (4) | 2 | Partially Supported | Major | High |
| B-03 | Quoted v and Δ | 2 | Partially Supported | Major | High |
| B-04 | Common intercept | 1 | Partially Supported | Minor | Medium |
| B-05 | Gapless Weyl excluded | 1 | Supported | none | Medium |
| B-06 | Not the known Weyl pockets | 2 | Partially Supported | Minor | Medium |
| B-07 | Selection rules in Voigt geometry | 1 | Partially Supported | Major | Medium |
| B-08 | Semiclassical collapse as verification | 1 | Partially Supported | Minor | High |
| B-09 | Index shift γ = 0 | 1 | Supported | none | Medium |
| C-01 | Isotropy of the velocity | 2 | Supported | none | High |
| C-02 | Table 1 masses | 1 | Partially Supported | Minor | High |
| C-03 | Isotropy of topology, velocity and mass | 2 | Partially Supported | Major | High |
| C-04 | Velocity along each axis | 1 | Partially Supported | Minor | High |
| C-05 | Isotropy factor 0.997 | 2 | Partially Supported | Minor | High |
| C-06 | Other materials below 0.7 | 2 | Partially Supported | Minor | Medium |
| C-07 | [110] direction | 1 | Supported | none | Medium |
| D-01 | Unusually large T0 oscillator strength | 2 | Partially Supported | Major | High |
| D-02 | Beyond Kubo expectation | 2 | Unsupported | Major | Medium |
| D-03 | Broadening raises T0 weight | 2 | Partially Supported | Major | Medium |
| D-04 | Attribution of the anomaly | 2 | Partially Supported | Major | Medium |
| D-05 | Plasma energy from ref. 13 | 2 | Partially Supported | Major | Medium |
| D-06 | Dielectric coupling mechanism | 1 | Supported | none | High |
| D-07 | Calculated map reproduces data | 2 | Cannot Evaluate | Major | Medium |
| D-08 | Fermi level placed in valence band | 1 | Cannot Evaluate | Minor | Medium |
| E-01 | Why Weyl fermions are unseen | 1 | Unsupported | Minor | Medium |
| E-02 | Backgrounds do not affect isotropy | 1 | Supported | none | Medium |
| E-03 | Closer to free-space Dirac fermions | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Su et al., ref. 14 (arXiv:2102.05558v1) | full_text | confirmed |
| C-002 | Kunze et al., ref. 13 (arXiv:2404.16002v1) | full_text | confirmed |
| C-003 | Akrap et al., PRL 117, 136401 (arXiv:1604.00038v2) | full_text | confirmed |
| C-004 | Nedoliuk et al., ref. 68 (arXiv:1905.07159v1) | full_text | confirmed |
| C-005 | You et al., ZrTe5 selection-rule theory (arXiv:2112.11815v1) | full_text | confirmed |
| C-006 | Xu et al., ref. 11 (arXiv:1603.07318v3) | full_text | confirmed |
| C-007 | Fuchs et al. (arXiv:1006.5632v2) | full_text | confirmed |
| C-008 | Lu et al., ref. 50 (arXiv:2111.06182v1) | full_text | confirmed |
| C-009 | Li and Carbotte, ref. 67 (arXiv:1306.1199v2) | full_text | confirmed |
| C-010 | Jiang et al., ref. 47 (arXiv:2003.13500v2) | full_text | confirmed |
| C-011 | Hu et al., ref. 15 (doi:10.1063/5.0035445) | abstract | confirmed |
| C-012 | Chang et al., ref. 12 (arXiv:1604.02124v4) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Sections I–VI were not read: arXiv has no ancillary files, the publisher's supplementary host was refused by this session's network policy, and Europe PMC had no record. B-07, D-03, D-07, D-08 in particular could change.
- The published version was not reviewed. Sources were read as arXiv versions; ref. 13 carries a Major finding.
- Peak positions were taken from the vector graphics of Figs. 2c and 3b, not from raw data, which are not deposited.
- The calculations here use the isotropic Eq. (1), Lorentzian-free integrated weights and no other bands.
- Refs. 12 and 15 were read as abstracts only. Most references, including the Fig. 4 values, were not checked.
