# Review of "Stacking-Induced Tuning of a Flat-Band Surface State in NbIrTe4"

| | |
|---|---|
| Paper | arXiv:2610.27096v1 |
| Notices on the paper | none found on the arXiv abstract page; one version |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

Citation verification: all (every outside source relied on was opened; four, including ref. 50, only as abstracts). Figures S1 and S2 were not available.

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The experiment contains a solid and interesting observation: in some surface regions of cleaved NbIrTe4 the narrow near-EF tunneling peak is absent, and a dI/dV map shows the contrast across a sharp boundary. ARPES shows two features that hardly disperse along Γ-Y, and a slab calculation with a half-cell-shifted top layer gives a much wider band along that direction. The weak point is the step that joins these: the abstract says that DFT and quasiparticle interference show the band becoming dispersive in shifted regions. The interference panel for the shifted region (Fig. 4h) resolves no dispersing branch, so the change of dispersion is so far a calculation, not a measurement. Two further steps are also open: "quasi-1D" relies on a Γ-X dispersion that is not shown, and the region used for Fig. 4e-h is not shown to have the shifted registry.

**In plain language.** The crystal's surface carries a sharp electronic signal close to the energy that matters most for conduction, and that signal disappears in some patches of the surface. The paper explains this by the top atomic sheet having slid sideways. The calculation supports that this could change the electrons' behaviour, but the measurement offered to confirm the change does not show it.

## 2. What the paper establishes

- A narrow tunnelling peak lies just below the Fermi level on the ordinary (Td) surface, and a broader feature lies near -50 meV (B-02, B-03; the exact position of the peak varies between panels, B-01).
- ARPES shows two features that hardly disperse along Γ-Y (B-07), and a surface origin of the main peak is well founded with the cited literature (B-10, B-11).
- A boundary with a lateral registry offset is visible, with clear dI/dV contrast across it (C-01, C-03), and the sharp peak is absent from both shifted spectra shown (C-04).
- The slab calculation gives a more dispersive highlighted band when the top layer is shifted, with weight on the top two layers (D-02, D-04).
- The Td QPI cut shows a clear flat streak near the Fermi level (E-01).
- The paper does not claim a topological change from the gap-like feature (E-06).
- The same kind of surface is examined by STM/STS, ARPES and calculation.

## 3. Main problems

### 3.1 Critical

#### I-1: No measured dispersion in the shifted region (E-03, E-04)

Confidence Medium. The calculated shifted-slab band runs from about -85 meV at ky = 0 to about -10 meV at ky = 0.2 1/Å. In the QPI cut, the only feature running across q near EF is a faint streak at about -22 meV whose energy does not change for |qy| up to 0.25 1/Å. The figure below overlays the calculation with q = 2k; q = k does not fit either. The shifted cut does lack the strong streak at EF seen in the Td cut, and the calculation itself stands; what is missing is a measured dispersion. A faint branch below the noise cannot be excluded, and the reading comes from the rendered PDF, so the verdict is Unsupported and not Contradicted. Needed: traced QPI peaks with the q(k) relation and set-point treatment stated, or the claim reworded to "calculations predict".

![Fig. 4h QPI cut with the calculated band overlaid](figures/fig4h_qpi_overlay.png)

*Fig. 4h of Yu et al., arXiv:2610.27096v1 (left: calculation; right: QPI cut), cropped and enlarged. Added by this review: red dashed line on the right panel, the highlighted band of the left panel, digitized and fitted, drawn at qy = ±2ky for ky up to 0.19 1/Å.*

### 3.2 Major

#### I-2: Identification of the shifted regions (C-02, C-08)

Fig. 4f is a uniform area at a separate location, with no boundary or reference lattice, so its registry cannot be read from it. Even at the boundary of Fig. 3, topography does not separate a shifted top layer from a polarity-reversed or twin domain; NbIrTe4 has two inequivalent (001) surfaces with different surface states. Needed: the boundary that connects the Fig. 4f area to a Td area, and atomic-resolution images compared with simulations of both models.

#### I-3: The two shifted spectra differ (C-05, C-07)

Fig. 3d has a dip at EF between maxima near -25 and +80 mV. Fig. 4e is a step with no dip. The text says the gap-like suppression is robust across areas and tips. Both lack the sharp Td peak and have reduced weight at EF, which is the part that stands. Needed: spectra from several identified domains with one stabilization condition, and the explanation of the gap (E-07) tied to them.

![Shifted-region spectra of Fig. 3d and Fig. 4e](figures/fig3d_vs_fig4e.png)

*Left: Fig. 3d (orange Td, green shifted). Right: Fig. 4e (shifted). Both from Yu et al., arXiv:2610.27096v1, cropped, rescaled and placed side by side; axes unchanged, with different ranges and units.*

#### I-4: Quasi-1D is not shown (B-08, B-12)

The text states that the -8 and -50 meV bands disperse along Γ-X; no cut, map or calculation along Γ-X appears. A horizontal QPI streak at all q also arises from any narrow DOS peak. Wang et al. assign the same resonance to a van Hove saddle point and see dispersing branches perpendicular to the chains; the paper should say how its "flat band" relates to that. Needed: the Γ-X cut.

#### I-5: From bands to spectra (D-03, D-05, D-06, E-05)

No calculated DOS or LDOS is shown for either slab, so "broadens and shifts the peak" is an assertion, as is the band-edge origin of the gap (E-07, Minor). The shifted band still flattens near ky = 0.2-0.25 1/Å just below EF. The b-c-plane isosurfaces cannot show dimensionality, and they are signed although captioned as charge densities. Needed: surface-layer LDOS, bands along kx, and the interlayer hoppings of the existing Wannier model.

#### I-6: Tunability is not demonstrated (F-01)

No structure was manipulated. "Naturally occurring domains differ" is what is shown.

## 4. Minor and cosmetic points

- The peak is quoted at -8 meV; panels read -11 mV (Fig. 2a), -5 mV (Figs. 3d, 4a) and -13 meV (ARPES EDC). Give the spread, STS temperature, modulation and set point (B-01, B-09).
- Persistence to 40 K does not exclude a Kondo resonance of this width: a Fermi-liquid estimate gives T_K near 40 K and a width near 24 meV at 40 K, still visible. Other arguments against Kondo are stronger (B-06); the persistence itself is shown only in the unavailable Fig. S1 (B-05).
- The -50 meV band is called weakly dispersing and also consistent with "the more dispersing surface state" (B-04).
- Refs. 35 and 4 do not report lateral stacking displacements (A-03, A-04).
- The XRD 00l scan fixes the layer spacing, not the full structure; "(010)" should read (0 0 10) (A-05).
- Wording: "Fig. 4(a-d) and (g-h)" should be (e-h); the sixth abstract sentence is garbled; "postions", "distirbution".
- No data or code availability statement; no count of crystals, cleaves or domains.
- The band-edge explanation of the gap is offered without a calculated spectrum and should be worded as a possibility (E-07).
- The agreement of the Td QPI streak and ARPES with the spectra is rough rather than quantified (B-09, E-02).
- The relaxation result lacks its comparison values (D-01), and "multiple" shifted regions are not counted (C-06).

## 6. References

Refs. 24 and 30 support the monolayer prediction, ref. 37 the precedent it is cited for, and ref. 49 the van Hove attribution. Ref. 35 supports decoupling of graphene layers only in part and does not report a lateral stacking shift; ref. 4 reports charge-order domains, not stacking displacements (A-03, A-04). Ref. 50 was read as an abstract only, which does not settle the -50 meV assignment (B-04). Refs. 52 and 53 were read as abstracts.

## 7. Methods

STS temperature, modulation and set point are not stated. The QPI processing and q(k) relation are not described, and set-point effects are not excluded. ARPES uses one photon energy and one momentum cut. Domain identification rests on topography at one boundary. The slab calculation shows no LDOS or surface weight, and the signed isosurfaces are captioned as charge densities. The loss of the sharp peak, seen in two separate data sets with a spatial dI/dV map, is the soundest part.

## 8. What would settle the open questions

Items 1 and 2 are the smallest set that would resolve the Critical findings.

1. A traced dispersion in the shifted-region QPI, with q(k) relation, normalization and set-point treatment.
2. The Fig. 4f area shown joined to a Td area, with atomic-resolution images compared with shifted-layer and opposite-termination models.
3. ARPES or QPI along Γ-X for the two bands.
4. Calculated surface-layer LDOS for both slabs over both momentum directions.
5. Shifted-region spectra from several domains under one stabilization condition.

Questions for the authors:

1. Where is the Γ-X dispersion?
2. Can a dispersing branch be traced in the shifted-region QPI, and with which q(k) and normalization?
3. How was the Fig. 4f area identified, and why does its spectrum differ from Fig. 3d?
4. Is a polarity-reversed or opposite-termination domain excluded?
5. Does the calculated surface LDOS of the shifted slab reproduce the loss of the peak?

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: two weakly dispersing ARPES bands | established |
| B-08: dispersion along Γ-X, quasi-1D | established in part |
| B-11: surface origin | established |
| B-12: quasi-1D flat band confirmed by three methods | established in part |
| C-02: regions are a shifted top layer | established in part |
| C-04: sharp peak vanishes there | established |
| C-05: gap-like feature | established in part |
| D-02: calculated band more dispersive | established |
| D-05: 2D bridging character | established in part |
| E-03: QPI shows pronounced dispersion | not established |
| E-04: momentum-space verification | not established |
| E-05: dimensionality explains the quenching | established in part |
| F-01: tunable platform | established in part |

Verdict counts over 40 claims: 15 Supported, 16 Partially Supported, 7 Unsupported, 0 Contradicted, 2 Cannot Evaluate.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Established background, also shown for this family by an opened source. | 1 | Supported | — | Medium |
| A-02 | Both cited calculations report it. | 1 | Supported | — | High |
| A-03 | The opened source shows decoupled layers, not that an altered Bernal registry caused it. | 1 | Partially Supported | Minor | Medium |
| A-04 | Two of the four examples opened do not report lateral stacking displacements. | 1 | Partially Supported | Minor | Medium |
| A-05 | A 00l scan confirms layer spacing and orientation only. | 1 | Partially Supported | Minor | High |
| A-06 | The topograph shows the expected chains. | 1 | Supported | — | High |
| B-01 | The narrow peak is shown; "-8 meV" is one value within an unstated spread. | 1 | Partially Supported | Minor | Medium |
| B-02 | The cited work says this. | 1 | Supported | — | High |
| B-03 | Visible in the spectra. | 1 | Supported | — | High |
| B-04 | The source's full text was not reached. | 1 | Cannot Evaluate | Minor | Low |
| B-05 | The evidence is in missing supplementary material. | 1 | Cannot Evaluate | Minor | High |
| B-06 | Persistence to 40 K does not discriminate for a 10 meV resonance. | 2 | Unsupported | Minor | Medium |
| B-07 | The intensity map shows two nearly flat features along Γ-Y. | 2 | Supported | — | Medium |
| B-08 | The Γ-X dispersion that defines quasi-1D is stated but never shown. | 2 | Partially Supported | Major | High |
| B-09 | Qualitative match; "excellent" overstates an offset of up to 8 meV. | 1 | Partially Supported | Minor | Medium |
| B-10 | The plotted bulk DOS has no distinct peak. | 1 | Supported | — | Medium |
| B-11 | Weak internal test, but independent opened work supports a surface origin for the main peak. | 2 | Supported | — | Medium |
| B-12 | Flatness along Γ-Y is supported; "quasi-1D" and confirmation by QPI are not. | 2 | Partially Supported | Major | Medium |
| C-01 | The offset is visible, though not quantified. | 2 | Supported | — | Medium |
| C-02 | Topography does not distinguish a shifted top layer from other domain types. | 2 | Partially Supported | Major | Medium |
| C-03 | Map and spectra agree. | 1 | Supported | — | High |
| C-04 | Both shown shifted spectra lack the sharp peak. | 2 | Supported | — | High |
| C-05 | A gap-like dip appears in Fig. 3d but not in Fig. 4e. | 2 | Partially Supported | Major | High |
| C-06 | "Multiple" regions are asserted without data or count. | 2 | Unsupported | Minor | Medium |
| C-07 | Loss of the peak recurs; the gap-like shape does not appear in Fig. 4e, and no tip comparison is shown. | 2 | Partially Supported | Major | Medium |
| C-08 | Nothing shown identifies the Fig. 4f area as a shifted-stacking domain. | 2 | Unsupported | Major | Medium |
| D-01 | The number is stated but its comparison basis is not shown. | 2 | Partially Supported | Minor | Medium |
| D-02 | The plotted calculation shows about twice the Γ-Y variation. | 2 | Supported | — | Medium |
| D-03 | The effect on the peak is asserted; no DOS was calculated or shown. | 2 | Unsupported | Major | High |
| D-04 | The isosurfaces show this qualitatively. | 1 | Supported | — | Medium |
| D-05 | The figures show a difference, not a demonstrated 2D, bridging character. | 2 | Partially Supported | Major | Medium |
| D-06 | Coupling strength and character are inferred, not computed. | 2 | Partially Supported | Major | Medium |
| E-01 | The streak is clearly visible; what it implies is judged in B-12. | 2 | Supported | — | Medium |
| E-02 | Rough energy agreement only; no quantitative comparison. | 2 | Partially Supported | Minor | Medium |
| E-03 | The panel shows no resolvable dispersing branch matching the calculation. | 2 | Unsupported | Critical | Medium |
| E-04 | There is no measured dispersion to verify the origin with. | 2 | Unsupported | Critical | Medium |
| E-05 | A plausible calculated mechanism, not a demonstrated explanation. | 2 | Partially Supported | Major | Medium |
| E-06 | A cautious negative statement consistent with the data. | 1 | Supported | — | Medium |
| E-07 | The explanation is asserted without any supporting analysis. | 2 | Unsupported | Minor | High |
| F-01 | No manipulation is shown and the measured dispersion change is not established. | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Z. Wang, C.-Y. Huang, C.-H. Hsu et al., Observation of a van Hove singularity of a surface Fermi arc with prominent coupling to phonons in a Weyl semimetal, Phys. Rev. B 105, 075110 (2022) | full_text | confirmed |
| C-002 | S. A. Ekahana, Y. W. Li, Y. Sun et al., Topological Lifshitz transition of the intersurface Fermi-arc loop in NbIrTe4, Phys. Rev. B 102, 085126 (2020) | abstract | confirmed |
| C-003 | J. Liu, H. Wang, C. Fang, L. Fu and X. Qian, van der Waals stacking-induced topological phase transition in layered ternary transition metal chalcogenides, Nano Lett. 17, 467 (2017) | full_text | confirmed |
| C-004 | V. Jelic, S. Adams, D. Maldonado-Lopez et al., Terahertz field control of surface topology probed with subatomic resolution, Nat. Photonics 19, 1048 (2025) | full_text | confirmed |
| C-005 | G. Li, A. Luican and E. Y. Andrei, Scanning tunneling spectroscopy of graphene on graphite, Phys. Rev. Lett. 102, 176804 (2009) | full_text | confirmed |
| C-006 | X. Liu, J. Lai, J. Zhan et al., Prediction of the dual quantum spin Hall insulator in the NbIrTe4 monolayer, Chin. Phys. Lett. 42, 037302 (2025) | full_text | confirmed |
| C-007 | A. Soumyanarayanan, M. M. Yee, Y. He et al., Quantum phase transition from triangular to stripe charge order in NbSe2, Proc. Natl. Acad. Sci. 110, 1623 (2013) | full_text | confirmed |
| C-008 | K. Nagaoka, T. Jamneala, M. Grobis and M. F. Crommie, Temperature dependence of a single Kondo impurity, Phys. Rev. Lett. 88, 077205 (2002) | abstract | confirmed |
| C-009 | D. Jacob, Temperature evolution of the Kondo peak beyond Fermi liquid theory, arXiv:2306.13136 (2023) | full_text | corrected |
| C-010 | A. J. Macdonald, Y.-S. Tremblay-Johnston, S. Grothe et al., Dispersing artifacts in FT-STS: a comparison of set point effects across acquisition modes, arXiv:1606.07402 (2016) | full_text | confirmed |
| C-011 | J.-E. Lee, A. Wang, S. Chen et al., Spin-orbit-splitting-driven nonlinear Hall effect in NbIrTe4, Nat. Commun. 15, 3971 (2024) | full_text | confirmed |
| C-012 | Z. Pedramrazi, C. Herbig, A. Pulkin et al., Manipulating topological domain boundaries in the single-layer quantum spin Hall insulator 1T'-WSe2, Nano Lett. 19, 5634 (2019) | abstract | confirmed |
| C-013 | G.-Y. Wang, W. Xie, D. Xu et al., Formation mechanism of twin domain boundary in 2D materials: the case for WTe2, Nano Res. 12, 569 (2019) | abstract | confirmed |

## Appendix C: Limits of this review

Figs. S1 and S2 were unavailable. Plot values were read from the PDF rendering and embedded rasters, not from data. Ref. 50 and refs. 52, 53 were read as abstracts; refs. 25, 27, 34, 36, 47, 48 and background references were checked for their records only. Preprint versions were read for the other deep-dive sources.
