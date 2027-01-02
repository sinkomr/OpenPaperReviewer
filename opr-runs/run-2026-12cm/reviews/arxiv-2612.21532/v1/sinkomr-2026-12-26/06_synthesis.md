# Review of "Local electronic states of ordered and disordered Kondo insulator YbB12(001) surfaces"

| | |
|---|---|
| Paper | arXiv:2612.21532v1 (journal reference on the listing: Phys. Rev. Materials 10, 054202; not opened) |
| Notices on the paper | none found on the arXiv page or Crossref record |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM/STS of annealed YbB12(001): an ordered c(2×2) surface after 1200 °C, a disordered one after a 1400 °C flash, and near-Fermi-level spectra decomposed into a co-tunneling (Fano) term and a central peak attributed to in-gap surface states. The structural results and the raw spectra, including their systematic change with setpoint current, stand. The interpretation is weaker than worded: the distance dependence does not by itself show the f-d hybridized character of the surface states; the decomposition is shown for one surface only and uses two Gaussians closer together than the energy resolution; and the cited photoemission does not show Yb removal for the 1200 °C preparation. The main reason is that the spectroscopic conclusions rest on an under-constrained fit of one site, with no test that separates the proposed origin from others.

**In plain language.** The pictures of the crystal surface are convincing. The measured electronic signal near zero energy is real and changes as the probe tip moves closer. What that signal is has not been shown by these measurements: the explanation offered is possible, and other work gives some reason to expect it, but the data do not single it out.

## 2. What the paper establishes

- A well-ordered c(2×2) surface is obtained by 1200 °C annealing, shown in real space and by LEED, with 0.76 nm spacing and 0.38 nm steps (A-01, A-04).
- The flash-annealed surface is atomically disordered, with recognisable local motifs, one with 1×1 geometry, and a bias-dependent centre protrusion (A-06, A-07, A-08).
- Spectra near the Fermi level have shoulder structure that differs between sites (B-02), and a peak near -0.5 V on the ordered surface (B-08).
- The topological classification attributed to Ref. [5] is reported there (E-04) [C-003]; no earlier STM/STS study was found in one search (E-01).
- A 15 nA spectrum repeats within the distance series (B-05). Raw spectra are shown beside the fits, and the appendix documents stability with maps and before/after topographs.

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every narrower form.

### 3.2 Major

#### I-1: The distance dependence does not show the f-d hybridized nature of the surface states (D-04)

The only fit parameter linked by theory to the ratio of f and d tunneling is q, and it belongs to the co-tunneling term, not to the central peak. The central peak's change is described as weight moving between two unidentified Gaussians. Section III.2 itself says the governing parameters have not been quantified and that this makes the origin of the dependence difficult to analyse; theory also allows the tip to broaden the line and change the hybridization [C-007]. What stands is narrower: the change is compatible with f-d hybridized surface states. Such hybridization is reported by ARPES for flash-annealed YbB12(001) [C-001], not for the 1200 °C surface, and is expected from band theory [C-003]. A distance series compared with a quantitative model, with a control, would be needed for the paper's data to add to that.

#### I-2: The decomposition is under-constrained and shown for one surface only (C-01, C-03, D-05)

Only five spectra at one Surface#1 position are fitted; no Surface#2 fit exists, so "commonly decomposed" and the site dependence of a surface-state energy are not shown (C-01, D-05). The two Gaussian centres used for the central peak are about 1.6 mV apart, below the 2.3 mV (or more) resolution at 5 K, so they do not show two states (C-04, Minor). In the raw data of Fig. 8(b) the apparent shoulder moves from about 0 to -2.5 mV between 10 and 30 nA, and the steps flanking it move toward each other (digitised here, about ±0.5 mV). The change with distance is real, but how much of it is a change of the central peak's shape, a shift, or a change of the co-tunneling background depends on the fit model (C-03). Parameters, residuals, a free-position model and fits of α, β, γ would resolve this.

#### I-3: The Kondo-lattice origin is consistent with the data but not tested (D-01)

The evidence is the Fano-like fit at 5 K, a dip at 80 K and ARPES bands. No fitted width is given for either temperature and no temperature series is measured on one surface, so the usual signature of a Kondo lineshape is not examined. Temperature-dependent spectra with fitted widths would resolve this.

#### I-4: Removal of surface Yb on the ordered surface (A-02)

Ref. [35] [C-002] shows surface Yb2+ components still present after a 1400 K (1127 °C) anneal and gone after 1650 K (1377 °C). That supports a Yb-free surface for the flash preparation, not the stated 1000 °C threshold, and does not measure the 1200 °C, 1 h surface. Removal there is plausible given the much longer anneal (speculation), but unmeasured. Photoemission on Surface#1 would settle it.

#### I-5: Assignment of the central peak to in-gap surface states (D-03)

The assignment rests on analogy with SmB6. Independent ARPES and planar tunneling make surface states on YbB12(001) near the Fermi level plausible [C-001, C-010], but no measurement here tests surface character against a Kondo-lattice double peak, crystal-field levels, inelastic features or tip states. The established statement is "compatible with a surface state".

## 4. Minor and cosmetic points

- The protrusion species inherits the unmeasured composition (A-03); the causes given for disorder and the necessity of the long anneal are not tested (A-09, A-10).
- The 80 K curve's conditions cannot be checked (B-04): its minimum looks sharper than 80 K and 20 mV broadening suggest, but the curve's vertical offset is not stated (Methods, Topic 2). State offset, temperature and modulation per curve.
- No width or fit supports the comparison of the 80 K dip with the 200 K Kondo temperature (D-02); thermal broadening alone is as large as that scale.
- The two Gaussians are a parametrisation, not two demonstrated states (C-04).
- a = 0.757 nm disagrees with the 5.28 Å in-plane period of Ref. [34], which implies 0.747 nm (A-05).
- The abstract calls all three local motifs c(2×2), while Sec. III.1 says α is 1×1 (noted under A-07; a wording point).
- The Fig. 8(d) topograph scale bar labelled 10 nm is inconsistent with the lattice period by about 3.4× (B-01).
- The Fig. 5 momentum axis should evidently read Å^-1, not nm^-1; the ARPES sample was annealed at 1100 °C; Ref. [34] assigns the steep band to a surface state (B-07).
- Site-dependent widths are judged by eye (B-03); the subtracted data are not shown (C-02); q has no uncertainty and Γ is not reported (C-05).
- Δz = 0.08 nm is not documented and implies a barrier near 1.8 eV (B-06).
- The surface Kondo scale is carried over from SmB6 theory (D-06); surface Yb2+ weight is an alternative for the -0.5 V peak (D-07).
- The QPI null is not shown (E-02); the "new method" suggestion is not demonstrated (E-03).

## 6. References

[5], [43], [41], [36], [13], [18] support their use (most read as abstracts of preprints). [35] supports its use only in part (I-4). [34] supports the ARPES bands, with a surface-state assignment for the dispersive one, and reports c-f hybridization of that surface state on the flash-annealed surface (I-1). [47], [48] and [42] support narrower statements. [40] could not be judged from its abstract. [18] carries a publisher correction, not opened. References given no identifier and used as background were not checked.

## 7. Methods

Sound: real-space plus LEED structure determination; raw spectra displayed; a repeat spectrum, dI/dV maps and before/after images around the distance series. Gaps: no composition measurement on the measured surface; offset of the 80 K curve unstated, so its conditions cannot be checked; fit parameters, residuals and alternatives absent; no counts of sites, tips or preparations; no uncertainties or data statement; two figure-label errors.

## 8. What would settle the open questions

There is no Critical finding; items 1 and 2 bear most on the Major ones.

1. Distance series on several sites and tips, with z(I), fitted with a model that allows positions and widths to move.
2. A quantitative tunneling model, or a control feature, that predicts how an f-d hybridized surface state should evolve with distance.
3. Spectra at lower temperature and smaller modulation to test for two components, and a temperature series through the proposed surface Kondo scale.
4. The 80 K raw data with its true zero, acquisition settings and a broadening-aware fit.
5. Photoemission or XPS on the 1200 °C surface.
6. Fits for α, β and γ with several cells of each.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Ordered c(2×2) surface | established |
| A-02: Preferential Yb removal | established in part |
| A-06: Three local structures | established |
| C-01: Two-part decomposition | established in part |
| C-03: Distance dependence | established in part |
| D-01: Kondo-lattice origin | established in part |
| D-03: Peak is a surface state | established in part |
| D-04: f-d hybridized nature | established in part |
| D-05: Energy depends on structure | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Ordered c(2×2) surface | 1 | Supported | none | High |
| A-02 | Preferential Yb removal | 2 | Partially Supported | Major | High |
| A-03 | Protrusions are B12 | 2 | Partially Supported | Minor | Medium |
| A-04 | Spacing and step height | 1 | Supported | none | High |
| A-05 | Lattice constant | 1 | Contradicted | Minor | Medium |
| A-06 | Three local structures | 2 | Supported | none | Medium |
| A-07 | α cell is 1×1 | 1 | Supported | none | Medium |
| A-08 | Bias-dependent centre protrusion | 1 | Supported | none | High |
| A-09 | Cause of disorder | 2 | Unsupported | Minor | Medium |
| A-10 | Anneal essential for order | 2 | Unsupported | Minor | Medium |
| B-01 | Spectral homogeneity | 2 | Partially Supported | Minor | Medium |
| B-02 | Site-dependent shoulders | 2 | Supported | none | Medium |
| B-03 | Widths by site | 2 | Partially Supported | Minor | Medium |
| B-04 | 80 K acquisition conditions | 1 | Cannot Evaluate | Minor | Medium |
| B-05 | Reproducibility | 1 | Supported | none | High |
| B-06 | Height change | 1 | Unsupported | Minor | Medium |
| B-07 | ARPES bands | 2 | Partially Supported | Minor | Medium |
| B-08 | Peak at -0.5 V | 1 | Supported | none | High |
| C-01 | Two-part decomposition | 2 | Partially Supported | Major | High |
| C-02 | Subtracted central peak | 1 | Partially Supported | Minor | Medium |
| C-03 | Distance dependence | 2 | Partially Supported | Major | Medium |
| C-04 | Two Gaussians | 2 | Partially Supported | Minor | Medium |
| C-05 | Fano q | 2 | Partially Supported | Minor | Medium |
| D-01 | Kondo-lattice origin | 2 | Partially Supported | Major | Medium |
| D-02 | Width matches T_K | 2 | Unsupported | Minor | High |
| D-03 | Peak is a surface state | 2 | Partially Supported | Major | Medium |
| D-04 | f-d hybridized nature | 2 | Partially Supported | Major | Medium |
| D-05 | Energy depends on structure | 2 | Partially Supported | Major | High |
| D-06 | Surface Kondo state | 2 | Partially Supported | Minor | Medium |
| D-07 | -0.5 V surface state | 2 | Unsupported | Minor | Medium |
| E-01 | No earlier STM/STS | 1 | Supported | none | Low |
| E-02 | QPI null | 2 | Unsupported | Minor | Medium |
| E-03 | New method | 2 | Unsupported | Minor | Medium |
| E-04 | Topological classification | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Hagiwara et al. (2016) | full_text | confirmed |
| C-002 | K. Hagiwara et al. (2017) | full_text | confirmed |
| C-003 | H. Weng et al. (2014) | full_text | confirmed |
| C-004 | V. Alexandrov et al. (2015) | full_text | confirmed |
| C-005 | R. Peters et al. (2016) | abstract | confirmed |
| C-006 | J. Figgins and D. K. Morr (2010) | abstract | confirmed |
| C-007 | P. Wölfle et al. (2010) | abstract | corrected |
| C-008 | M. Maltseva et al. (2009) | abstract | confirmed |
| C-009 | J. Yamaguchi et al. (2009) | abstract | confirmed |
| C-010 | A. Gupta et al. (2023) | abstract | confirmed |
| C-011 | L. Jiao et al. (2016) | abstract | confirmed |
| C-012 | H. Pirie et al. (2020) | abstract | confirmed |

## Appendix C: Limits of this review

- The published journal version was not opened (HTTP 403); findings apply to arXiv v1.
- Most sources were read as preprints, several as abstracts only. [40] was not available beyond its abstract.
- Plot values were read from the PDF's vector coordinates or digitised from rendered figures; no raw data were available.
- "all" under citation verification means every listed source was opened at the level shown, several only as abstracts.
- The resolution estimate depends on whether the stated modulation is a peak or rms amplitude.
- References used only as background were not checked.
- No human has checked this draft.
