# Review of "Anisotropy of upper critical field and conductivity in basal plane of twinned FeSe single crystals"

| | |
|---|---|
| Paper | arXiv:2612.11979v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a four-fold in-plane pattern of the resistive upper critical field of twinned FeSe at 8.85 K and a four-direction difference in microbridge resistivity, and explains them by twin-domain effects. The four-fold pattern with narrow lobes is clearly seen. It is not shown to be Hc2 rather than vortex pinning on twin planes, which has been reported for this measurement in FeSe [C-006]. The explanation offered, confinement in domains comparable to the penetration depth, is not supported: enhancement of a parallel critical field needs superconducting slabs no wider than a few coherence lengths, about 100–200 nm or less here. The resistivity anisotropy rests on one structure, and its finite-size explanation is not calculated for the measured strips.

**In plain language.** The crystal behaves differently depending on the direction of the magnetic field, with a neat four-leaf pattern. That observation looks real for the quantity measured. The paper's reason for it does not work as stated, and a simpler known effect, magnetic vortices sticking to internal crystal boundaries, was not ruled out.

## 2. What the paper establishes

- A crystal with uniform c-axis spacing and small mosaic spread (A-01), measured with a common-temperature microbridge structure (A-03) and field-symmetrised c-axis resistance (A-04).
- A clear four-fold in-plane pattern of the field needed to reach 0.1ρn and 0.5ρn at 8.85 K, with lobes about 10° in half width (C-01 in its narrower form, C-02). The ratio of about 1.3 at 0.5ρn is correct (C-03).
- A single orthorhombic domain or any uniform conductivity tensor cannot give four-fold symmetry (B-02, E-08), and an infinite uniform mesh is isotropic far from the source (B-05).
- Maxima of two combined ellipses are rounded and cannot reproduce the narrow lobes (D-06); a Tinkham-type |sin φ| term does produce a cusp (E-01).
- The literature values quoted for the detwinned-crystal resistivity anisotropy and the effective-medium isotropy agree with the sources (B-03, B-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The domain-wall explanation of the Hc2 pattern is not shown (E-03; see also E-02, E-06)

Section IV.4 postpones a quantitative description of the enhancement along twin boundaries, then applies the Tinkham thin-film form with a free ratio γ. No fit or overlay is shown. When γ is chosen to reproduce the measured max/min, the model lobes are 13–15° in half width against about 10° measured: much closer than ellipses (24–26°) but not a quantitative description (E-02). Twin-boundary vortex pinning, observed in FeSe as dips of interlayer resistance for fields along the twin planes [C-006], is not considered; it would also account for the anisotropy being larger at the lower criterion. No domain property is extracted (E-06).

![Measured lobe shape against the two model families](figures/lobe_shape.png)

*What to look at. Redrawn from Fig. 3c,d of Grigoriev et al., arXiv:2612.11979v1: points digitised from the embedded polar plots, averaged over the lobes and both sides, and rescaled to 0–1. Curves are this review's evaluation of the paper's Eqs. (1), (3) and (18) at the γ that reproduces a max/min of 1.33.*

#### I-2: The stated domain width is set by the wrong length (E-04, E-05)

The condition used, d < √5 λ(T), is the one for a film's parallel-field transition to be second order [C-009]. Exceeding bulk Hc2 is a matter of ξ: for a thin slab H∥/Hc2 = √12 ξ/d [C-005][C-012], with the thin-film form quoted for d < 1.84 ξ(T) [C-012]. The measured 0.25–0.7 T, with an out-of-plane coherence-length anisotropy of about 4 [C-006], give an in-plane ξ of roughly 45–70 nm, so a ratio of 1.3–1.6 needs widths of about 100–200 nm or less (half that if the anisotropy is ignored). At 450 nm there is no enhancement. Twin spacings of about 300 nm are quoted in [C-006]. STM shows that twin boundaries suppress superconductivity [C-003]; it does not show slabs narrow enough for this model. The estimate is order-of-magnitude, but 450 nm is at least twice the largest width it allows.

#### I-3: The finite-size explanation of the resistivity anisotropy is not calculated (B-06)

The only calculation is an infinite uniform mesh, which gives no anisotropy. The samples are separate strips roughly 0.1 mm wide (Fig. 2c,d), about a hundred or more domain periods of 0.4–1.3 µm [C-002], where an averaged conductivity should apply. A corner-to-corner argument about a square grid does not describe them. What would resolve it: the four-strip network computed with real dimensions and domain size.

### 3.2 Major

#### I-4: The resistive-criterion field is not established as Hc2 (C-01)

Max/min grows from about 1.3 at 0.5ρn to about 1.6 at 0.1ρn, and pinning dips at twin planes are reported for the same geometry [C-006]. The pattern should be called a resistive critical-field anisotropy until temperature, current or thermodynamic tests separate the two. The polar plots' radial axes begin near 0.66 and 0.22 T, not zero, which the caption does not say.

#### I-5: The intrinsic four-fold resistivity rests on one structure (B-01)

At 12.5 K the four strips read 0.306, 0.359, 0.301 and 0.385 µΩ·m. The two diagonals, which four-fold symmetry makes equal, differ by 7 %, and ratios change little with temperature, as a geometric factor would. Twin walls contribute about 10 % of resistance at low temperature in FeSe [C-004]. Measuring the ratios above the structural transition would separate geometry from physics.

#### I-6: Orthorhombic axes and twin planes are put in the same direction (D-02)

Twin boundaries in FeSe run at about 45° to the Fe–Fe (orthorhombic) axes [C-003][C-001]. The paper's models place the principal axes of the per-domain anisotropy and the long axes of the slabs along the same x and y. With correct geometry, an orthorhombic anisotropy combined by Eq. (1) peaks at 45° to the twin planes. This affects Figs. 5 and 6 and the discussion in Sec. V; it would, if the lobes lie along the twin planes, argue against mechanisms (i) and (ii).

#### I-7: The amplitude argument against bulk anisotropy does not hold (D-04, D-05, D-07)

The bound β < 0.025 comes from dc resistivity, which sums all pockets and reflects anisotropic scattering [C-001], while the paper assumes one band sets Hc2 and FeSe is reported to need two [C-007]. The argument that a strong gap anisotropy would be destroyed by disorder runs against reported extremely anisotropic gaps [C-008]. The shape argument (D-06) and the axis argument (I-6) survive.

## 4. Minor and cosmetic points

- A-02: a and b are quoted to 10⁻⁵ Å from data showing only 00l reflections (Minor).
- C-04: the 0.1ρn ratio is printed as 1.2; Fig. 3c gives about 1.5–1.6, which is what γ ≈ 2.0 requires (Minor).
- C-05: Tc of the measured crystal is not given (Minor).
- D-01: the maximum rule's justification covers 0.5ρn better than 0.1ρn (Minor).
- B-07: the random-walk argument is asserted only (Minor).
- E-02: the Tinkham form is much closer to the lobes than ellipses, as claimed, but is still broader than the data, and no overlay or fit is shown (Minor).
- E-06: no domain property is extracted, so the method could give such information rather than does (Minor).
- E-07: a comparison with CsV3Sb5 and a doped bismuth selenide is announced in the introduction and is not in the paper (Minor).
- D-03: Eq. (4) should read Hc2(0)·max(1, γ) (Cosmetic).
- Not tied to a claim: Fig. 3a has no inset showing contact geometries although the text refers to one; Eq. (18) lacks an absolute value on sin φ; the Fig. 6 caption quotes best-fit γ ≈ 1.3–1.7 with no fit shown, against 1.54 and 2.0 in the text; λ is given as about 300 nm in one place and 450 nm in another; the two lobe axes in Fig. 3 are 94–95° apart.

## 6. References

Terashima et al. [C-006], not cited, is the most relevant missing work. [13] supports the resistivity numbers but not their use to bound band anisotropy. [25] supports suppression and vortex accumulation at twin boundaries, which lie at 45° to the Fe–Fe axes. [32] supports the isotropy statement. [43] and [52] could be read only as abstracts, which do not settle what they are cited for.

## 7. Methods

Sound: c-axis current (constant Lorentz force), 2° sampling, two criteria, field symmetrisation, common-temperature bridge structure, and the tensor, mesh and elliptic-dispersion calculations. Gaps: one temperature and one data set; no Tc or orientation of the measured crystal; no bridge dimensions; no fit of any model; data only on request.

## 8. What would settle the open questions

The first two are the smallest set that would resolve the Critical findings.

1. Angular scans at several temperatures, fields and currents, to test the pinning scaling (lobe width against T^1/2 B^-3/4) against an Hc2 form.
2. Twin spacing and direction imaged on the measured crystal, compared with ξ(T), and a fit of Eqs. (1) and (18) with that input.
3. A thermodynamic Hc2 probe against in-plane angle.
4. Microbridge ratios above Ts, several structures, stated dimensions, and a network calculation for the real geometry.
5. X-ray orientation of the disk, with tetragonal and orthorhombic axes marked on the figures.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: four-fold resistivity anisotropy | established in part |
| B-06: finite size and boundaries cause it | not established |
| C-01: four-fold in-plane Hc2 | established in part |
| D-07: bulk anisotropies cannot explain Hc2 | established in part |
| E-03: domain inhomogeneity explains it | not established |
| E-04: domain width comparable to λ suffices | contradicted |
| E-05: agrees with STM | established in part |
| E-08: not explained by uniform nematic order | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal quality and c-axis uniformity | 1 | Supported | none | High |
| A-02 | a and b lattice parameters | 1 | Unsupported | Minor | High |
| A-03 | Bridges share conditions | 1 | Supported | none | Medium |
| A-04 | Field symmetrisation | 1 | Supported | none | Medium |
| B-01 | Four-fold resistivity anisotropy | 2 | Partially Supported | Major | High |
| B-02 | Uniform tensor cannot be four-fold | 1 | Supported | none | High |
| B-03 | Literature anisotropy of detwinned FeSe | 1 | Supported | none | Medium |
| B-04 | Effective-medium isotropy | 1 | Supported | none | Medium |
| B-05 | Infinite mesh is isotropic | 1 | Supported | none | High |
| B-06 | Finite-size explanation | 2 | Unsupported | Critical | High |
| B-07 | Random-walk argument | 1 | Unsupported | Minor | Medium |
| C-01 | Four-fold Hc2 | 2 | Partially Supported | Major | High |
| C-02 | Sharp maxima | 1 | Supported | none | High |
| C-03 | Ratio and γ at 0.5ρn | 2 | Supported | none | High |
| C-04 | Ratio and γ at 0.1ρn | 2 | Contradicted | Minor | High |
| C-05 | Temperature choice | 1 | Partially Supported | Minor | Medium |
| D-01 | Maximum rule | 2 | Partially Supported | Minor | Medium |
| D-02 | Domain anisotropy axes and twin planes coincide | 1 | Contradicted | Major | High |
| D-03 | Axis and diagonal formulas | 1 | Contradicted | Cosmetic | High |
| D-04 | Dispersion anisotropy too small | 2 | Partially Supported | Major | Medium |
| D-05 | Gap anisotropy unlikely to be large enough | 2 | Unsupported | Major | High |
| D-06 | Both bulk mechanisms give rounded maxima | 1 | Supported | none | High |
| D-07 | Bulk anisotropies do not explain the data | 2 | Partially Supported | Major | High |
| E-01 | Tinkham form gives cusps | 1 | Supported | none | High |
| E-02 | Domain-wall form matches much better | 2 | Partially Supported | Minor | High |
| E-03 | Data explained by domain inhomogeneity | 2 | Unsupported | Critical | High |
| E-04 | Required width comparable to penetration depth | 2 | Contradicted | Critical | High |
| E-05 | Agreement with STM | 1 | Partially Supported | Major | Medium |
| E-06 | Source of information on domain structure | 2 | Unsupported | Minor | Medium |
| E-07 | Agreement for other materials | 2 | Unsupported | Minor | High |
| E-08 | Not explained by uniform nematic order | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. A. Tanatar et al., Origin of the Resistivity Anisotropy in the Nematic Phase of FeSe, Phys. Rev. Lett. 117, 127001 (2016) | full_text | confirmed |
| C-002 | Y. Kageyama et al., Coherence Length of Electronic Nematicity in Iron-Based Superconductors, J. Phys. Soc. Jpn. 93, 103702 (2024) | full_text | confirmed |
| C-003 | C.-L. Song et al., Suppression of Superconductivity by Twin Boundaries in FeSe, Phys. Rev. Lett. 109, 137004 (2012) | full_text | confirmed |
| C-004 | J. M. Bartlett et al., Relationship between Transport Anisotropy and Nematicity in FeSe, Phys. Rev. X 11, 021038 (2021) | full_text | confirmed |
| C-005 | A. Gurevich, Limits of the upper critical field in dirty two-gap superconductors, Physica C 456, 160 (2007) | full_text | confirmed |
| C-006 | T. Terashima et al., Transport evidence for twin-boundary pinning of superconducting vortices in FeSe (2023) | full_text | confirmed |
| C-007 | M. Bristow et al., Multiband description of the upper critical field of bulk FeSe, Phys. Rev. B 108, 184507 (2023) | full_text | confirmed |
| C-008 | P. O. Sprau et al., Discovery of orbital-selective Cooper pairing in FeSe, Science 357, 75 (2017) | full_text | confirmed |
| C-009 | D. Lenk et al., Influence of the FFLO-like State on the Upper Critical Field of a S/F Bilayer (2016) | full_text | confirmed |
| C-010 | P. D. Grigoriev et al., Inhomogeneous Superconductivity Onset in FeSe Studied by Transport Properties, Materials 16, 1840 (2023) | full_text | confirmed |
| C-011 | R. Bairamkulov and E. G. Friedman, Effective resistance of finite two-dimensional grids based on infinity mirror technique, IEEE TCAS-I 67, 3224 (2020) | abstract | confirmed |
| C-012 | P. R. Broussard, Parallel Critical Field in Thin Niobium Films: Comparison to Theory (2017) | full_text | confirmed |
| C-013 | S. Takahashi and M. Tachiki, Theory of the upper critical field of superconducting superlattices, Phys. Rev. B 33, 4620 (1986) | abstract | confirmed |

## Appendix C: Limits of this review

- [43] and [52] were read only as abstracts, and the book and Russian-journal references were not opened.
- Sources [C-001] to [C-009] and [C-012] were read as preprints, some possibly differing from the published versions.
- Field values and ratios from Fig. 3 are digitised from the embedded images, with about ±5 % on ratios and ±2° on widths.
- The coherence-length estimate uses the measured resistive fields and a literature anisotropy ξ_ab/ξ_c of about 4; Hc2 along c was not measured in the paper. It is order-of-magnitude.
- No raw data were available. Crystal orientation in Figs. 2 and 3 is not stated by the paper.
