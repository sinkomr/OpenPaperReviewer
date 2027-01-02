# Review of "Anisotropic magnetism at the surface of a non-magnetic bulk insulator"

| | |
|---|---|
| Paper | arXiv:2602.16557v2 |
| Notices on the paper | none found. A published version exists (Phys. Rev. Research 8, 043278, doi:10.1103/ygyf-fx6n) and was not compared |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grinds FeSb2 into successively finer powders, finds a low-temperature Curie-like moment that appears with grinding and shows irreversibility, and compares the anisotropy of one crystal's susceptibility with its magnetoresistance and Hall response. The grinding-induced moment and the ZFC/FC splitting are shown. The further steps are weaker. The moment is not shown to be proportional to surface area. The Weiss temperatures have the wrong sign: the paper's own inset gives about −12 K and −4 K, not +12 K and +4 K, so "ferromagnetic correlations" is contradicted. With the sign corrected, the fitted surface susceptibility is no longer larger along a at the 2 K where the magnetoresistance was measured, although a keeps the larger Curie constant. The claimed quantitative agreement with transport rests on a b-axis fit parameter that the data do not constrain. The single most important point is the θ sign and what follows from it.

**In plain language.** Grinding this non-magnetic insulator produces a weak magnetism, probably at or near the new surfaces. The paper has not shown that it grows in step with surface area, or that it belongs to an undamaged surface. A sign error reverses the stated type of magnetic interaction.

## 2. What the paper establishes

- A Curie-like moment, absent in the coarse powder, appears on grinding and follows C ≈ 0.013 emu K/mol-Fe in the finest powder (B-03); fine and coarse powders agree at 300 K (B-05).
- The fine powder shows ZFC/FC irreversibility suppressed by about 1.5 T (D-01, D-02), consistent with freezing or ordering of some kind, as hedged (D-06).
- The grain-geometry estimate for the finest step reproduces (A-01), as does the Curie-constant arithmetic (C-01).
- One (001) plate has a Curie-Weiss tail with a larger Curie constant for B along a (E-01, E-02); its magnetoresistance at 2 K depends on in-plane field direction and is well described by the chosen model (E-06, E-07).
- Below about 3.5 K the surface dominates conduction (F-01); activated bulk carriers do not explain the Hall curvature (F-04); a saturating anomalous term is consistent with it (F-05).

## 3. Main problems

### 3.1 Critical

No finding is rated Critical: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The Weiss temperatures have the opposite sign, and the easy axis at 2 K is not established (E-03, E-05, E-04)

The paper writes χ = χ0 + C/(T − θ). Both fit lines in the Fig. 3a inset cross T = 0 at positive 1/χ, giving θ ≈ −12 K (a) and −5 K (b), reading error about ±1.5 K. The magnitudes match Table II; the sign does not. Negative θ indicates antiferromagnetic interactions [C-001]. It follows that at 2 K the fitted surface term is about 6×10⁻⁵ (a) and 6.5–7.5×10⁻⁵ emu/mol (b), and the lines cross between about 3 and 7 K. The total measured χ stays slightly larger along a, so this ordering rests on the fitted background terms, which are not reported. Resolution: correct θ, and measure M(B) at 2 K along both axes.

![Inset of Figure 3a](figures/fig3a_inset.png)

*Both dashed fits reach T = 0 (left frame) above zero, and cross at low T. From Fig. 3a of Horn et al., arXiv:2602.16557v2; cropped and enlarged.*

#### I-2: The moment is not shown to scale with surface area, so its size per surface site is not determined (A-02, B-04, C-02, C-06)

At 2 K and 5 T, M×⟨d⟩, which would be constant for an area term, is about 16, 97, 53 and 15 (10⁻³ µB/Fe·µm) for the 160, 43, 12 and 2.5 µm powders. At low field the 2.5 µm powder has less magnetization than the 12 and 43 µm powders. The 60 µB/nm² and the "1–3 µB per surface Fe" use only the finest step and a roughness factor from silicate minerals. This assumes area goes as 1/⟨d⟩; unimaged fines or a measured area could change the ratios. Grinding-created defects or a modified layer remain live explanations. Resolution: BET area per step, per-step analysis, anneal control.

#### I-3: The agreement between magnetization and transport anisotropy is not quantitative (E-08, E-09)

A refit of the digitized Fig. 3b constrains the B∥a field scale to about 2.7–3.7 T⁻¹ but allows about 0.8–6 T⁻¹ for B∥b, where negative magnetoresistance is barely present. The 1.19 ratio therefore cannot be tested against 1.30. Together with I-1, what remains is that both properties depend on in-plane direction. Also, Li et al. [C-004] report the cleaved (001) face to be free of surface states, which the paper does not discuss for its (001) measurements (a polished surface may differ).

#### I-4: The crystal measurement does not show that the anisotropic tail is surface magnetism (E-10, E-11, G-03)

The crystal is measured at one thickness. By my estimate, scaling the fine powder by V/S (assumed 25–50 µm for the plate) predicts 1.5–5 times less Curie constant than measured, unless the plate is much thinner than its stated upper limit of 0.1 mm or the surface much rougher. Bulk FeSb2 crystals carry a small impurity tail [C-006], and bulk defect moments in an orthorhombic lattice would also be anisotropic. So the argument against an oxide or disordered layer, and the inference of a nearby magnetic instability, do not yet follow. Resolution: thickness series on one crystal; XPS.

#### I-5: Only a bulk second carrier is excluded (F-06)

Free two-carrier fits reproduce the Hall curvature, and the saturating model fits equally well (App. D). The constraint that fails is an activated bulk minority channel. A second surface or crack channel need not be activated and is not tested.

## 4. Minor and cosmetic points

- A-03: the "systematic" trend does not include 325→160 µm; Fig. 1c shows 6.9 and Fig. 1a 5.9×10⁻³ µB/Fe for 2.5 µm.
- B-01 (cosmetic): the bulk magnetization is activated, not "proportional to T".
- B-06: FeSb2O4 orders at 45 K [C-010], so "such oxides order far above room temperature" does not hold for Fe–Sb oxides.
- C-03: "upper bounds" holds only with respect to area for the finest step.
- C-04: r = 4–11 gives 0.6–1.8 µB (magnetization) or 3.4–5.7 µB (Curie), not 1–3.5.
- C-05: the 4–11 range could not be checked.
- D-03: the bifurcation persists to at least 20 K, not closing near 15 K.
- D-04, D-05: closure below 2 T at 1.8 K is not seen; the wasp-waist cannot be judged.
- D-07, D-08: χ′ in Fig. 7a falls monotonically with frequency (7.5–400 Hz spread about 0.041 µemu/Oe at 2 K, 0.012 at 11 K), which an unexplained constant "offset" cannot account for, so the AC argument against glassy dynamics fails and long-range order is not shown. The main text and summary do not rest on either.
- F-02, F-03: the Hall amplitude in Fig. 9c grows from 3.5 to 2.5 K and falls at 1.8 K.
- G-01: a November 2026 ARPES preprint on surface magnetism in FeSb2 should be cited [C-020].
- G-02: Ref. [15] supports the spin-state excitation, not "fully gapped surface states" (main text read [C-004]).
- Units and labels: Fig. 2a axis about 100 times too large; Table II amplitudes are percent-based relative to Eq. 2; current along a (text) or c (Fig. 3 caption); Fig. 4b "Ω cm" against Ω; "Langevin" against tanh.
- Ref. [36], "Sphericities of non-spherical objects", appears misplaced as a citation for thermally activated moments (record only read).

## 6. References

Refs. [6], [9] and [37] support their use, though [37]'s sign convention contradicts the reading of θ. [16] supports the current-independence argument in part (Corbino tests on other faces). [15] supports its citation only in part (G-02); [38] could not be read far enough to judge the statement it carries. Relevant work not cited: bulk anisotropic susceptibility [C-006] and surface ARPES [C-020], which reports a surface-state splitting on (010) that its authors read as possible altermagnetic order.

## 7. Methods

Sound: stepwise grinding with a reused holder, field-dependent ZFC/FC, comparison of two Hall models, and hedged anomalous-Hall wording. Gaps: no measured area or chemical analysis, unexplained AC offsets, one sample per measurement, no uncertainties, unidentifiable MR parameter, no data statement.

## 8. What would settle the open questions

1. Correct the θ sign, report all fit parameters, and measure M(B) at 2 K along a and b (smallest set for I-1; no finding is Critical).
2. Thickness or roughness series on one crystal.
3. BET area per powder step, anneal and inert-atmosphere controls, XPS.
4. MR fit uncertainties and temperature dependence on both axes.
5. AC susceptibility without offsets (a minor point).
6. Hall measurements that separate surface channels.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: powder series represents scaling with surface area | established in part |
| B-04: area dependence separates surface from bulk susceptibility | established in part |
| C-06: moment belongs to the surface, 1–3 µB per Fe | established in part |
| D-06: moments freeze or order collectively | established |
| E-09: magnetization and transport anisotropy agree | established in part |
| E-10: surface magnetism retains bulk anisotropy | established in part |
| E-11: hard to reconcile with a disordered oxide layer | established in part |
| F-05: consistent with anomalous Hall | established |
| F-06: hard to reconcile with two carriers | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Grain geometry | 1 | Supported | none | Medium |
| A-02 | Moment scaling with area | 2 | Partially Supported | Major | High |
| A-03 | Monotonic trend | 1 | Partially Supported | Minor | High |
| B-01 | Bulk magnetization and T | 1 | Contradicted | Cosmetic | High |
| B-02 | Activated bulk moment | 1 | Supported | none | Medium |
| B-03 | Curie law of the fine powder | 1 | Supported | none | High |
| B-04 | Separation by area dependence | 2 | Partially Supported | Major | High |
| B-05 | Equal moment at 300 K | 1 | Supported | none | Medium |
| B-06 | Oxide ordering temperature | 2 | Contradicted | Minor | Medium |
| C-01 | Curie constant per area | 1 | Supported | none | High |
| C-02 | Magnetization per area | 2 | Partially Supported | Major | Medium |
| C-03 | Upper bounds | 2 | Partially Supported | Minor | Medium |
| C-04 | Roughness-corrected range | 1 | Contradicted | Minor | High |
| C-05 | Roughness factor from literature | 2 | Cannot Evaluate | Minor | Low |
| C-06 | Moments assigned to the surface | 2 | Partially Supported | Major | Medium |
| C-07 | FeSi comparison | 1 | Supported | none | Medium |
| D-01 | ZFC/FC bifurcation | 1 | Supported | none | High |
| D-02 | Field suppression | 1 | Supported | none | High |
| D-03 | Closing temperature | 1 | Contradicted | Minor | High |
| D-04 | Loop closure field | 1 | Contradicted | Minor | Medium |
| D-05 | Wasp-waisted loop | 1 | Cannot Evaluate | Minor | Low |
| D-06 | Collective freezing or order | 2 | Supported | none | Medium |
| D-07 | AC frequency dependence | 2 | Contradicted | Minor | High |
| D-08 | Long-range order | 3 | Unsupported | Minor | Medium |
| E-01 | Crystal Curie-Weiss behaviour | 1 | Supported | none | High |
| E-02 | Moment anisotropy | 2 | Supported | none | Medium |
| E-03 | Weiss temperatures | 2 | Contradicted | Major | High |
| E-04 | Easy axis | 2 | Partially Supported | Major | Medium |
| E-05 | Ferromagnetic correlations | 2 | Contradicted | Major | High |
| E-06 | Current direction | 2 | Supported | none | Medium |
| E-07 | MR fit quality | 1 | Supported | none | High |
| E-08 | Ratio agreement | 2 | Unsupported | Major | Medium |
| E-09 | Anisotropy agreement | 2 | Partially Supported | Major | Medium |
| E-10 | Surface retains bulk anisotropy | 3 | Partially Supported | Major | Medium |
| E-11 | Oxide-layer argument | 2 | Partially Supported | Major | Medium |
| F-01 | Surface-dominated below 3.5 K | 1 | Supported | none | Medium |
| F-02 | Curvature against temperature | 1 | Partially Supported | Minor | Medium |
| F-03 | Amplitude on cooling | 1 | Partially Supported | Minor | High |
| F-04 | Bulk minority channel | 2 | Supported | none | Medium |
| F-05 | Anomalous Hall consistency | 2 | Supported | none | Medium |
| F-06 | Two-carrier description | 2 | Partially Supported | Major | Medium |
| G-01 | Novelty | 1 | Partially Supported | Minor | Medium |
| G-02 | Cited spectroscopy | 2 | Partially Supported | Minor | Medium |
| G-03 | Magnetic instability | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Mugiraneza et al.: doi:10.1038/s42005-022-00853-y | full_text | confirmed |
| C-002 | C. Petrovic et al.: doi:10.1103/PhysRevB.72.045103 | full_text | confirmed |
| C-003 | Y. S. Eo et al.: doi:10.1063/5.0148249 | full_text | confirmed |
| C-004 | H. Li et al.: doi:10.1073/pnas.2321193121 | full_text | confirmed |
| C-005 | J. A. Horn et al.: doi:10.1103/5jfb-8p78 | full_text | confirmed |
| C-006 | C. Petrovic et al.: arXiv:cond-mat/0206190 | full_text | confirmed |
| C-007 | H. Takahashi et al.: doi:10.1103/PhysRevB.84.205215 | full_text | confirmed |
| C-008 | K. E. Avers et al.: doi:10.1103/PhysRevB.110.134416 | full_text | confirmed |
| C-009 | S. L. Brantley et al.: doi:10.2138/am-2000-11-1220 | abstract | confirmed |
| C-010 | M. J. Whitaker et al.: doi:10.1039/c1jm12645h | abstract | confirmed |
| C-011 | J. M. D. Coey et al.: doi:10.1088/0953-8984/28/48/485001 | full_text | confirmed |
| C-012 | A. Sundaresan et al.: doi:10.1103/PhysRevB.74.161306 | full_text | confirmed |
| C-014 | I. I. Mazin et al.: doi:10.1073/pnas.2108924118 | abstract | confirmed |
| C-015 | T. Li et al.: doi:10.1016/j.partic.2011.07.005 | metadata | unverified |
| C-016 | K. Binder et al.: doi:10.1103/RevModPhys.58.801 | abstract | confirmed |
| C-017 | Y. Ohtsuka et al.: doi:10.1126/sciadv.abj0498 | abstract | confirmed |
| C-019 | R. Hu et al.: doi:10.1103/PhysRevB.79.064510 | abstract | confirmed |
| C-020 | K.-J. Xu et al.: arXiv:2611.19804 | full_text | confirmed |

## Appendix C: Limits of this review

- The published journal version was not opened; findings refer to arXiv v2.
- [38] abstract only; [15] main text but not its SI; [36] record only; several background references not checked.
- Plot values were read or digitized from the PDF; the MR refit and grain re-analysis use overlapping markers and are approximate.
- No raw data are available. The search for uncited work was limited.
