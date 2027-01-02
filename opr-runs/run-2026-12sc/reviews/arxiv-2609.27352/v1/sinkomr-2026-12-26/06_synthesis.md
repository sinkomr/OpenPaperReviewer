# Review of "Anisotropic upper critical field in the van der Waals superconducting quasicrystal (Ta0.7Nb0.3)1.6Te"

| | |
|---|---|
| Paper | arXiv:2609.27352v1 |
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

The paper reports resistive critical fields of a Nb-substituted Ta-Te quasicrystal grain as a function of angle, temperature and current. The measurements largely hold: a sharp transition at 1.35 K, a 10 % field that follows anisotropic Ginzburg-Landau, cusp-like 65 % and 90 % fields, an in-plane field about 2.5 times the Pauli limit, and an upward departure from WHH at low temperature. The weaker part is the interpretation. Surface superconductivity on the ab faces is a plausible candidate but is not identified: the fit used for it works no better than the Tinkham form, side faces are not considered, and no surface or geometry control was made. The observed in-plane field ratio lies below the range of the theory the paper cites, although low resistive ratios have been reported elsewhere. The diffusivity-distribution model reproduces H_c2(T), which supports it as a possibility, not as a tested mechanism.

**In plain language.** The material stays superconducting in strong magnetic fields, much stronger when the field lies along its layers. That measurement looks sound. The explanations offered for the finer details (a superconducting skin on the flat faces, and patchiness in how electrons move) are possible but not yet shown.

## 2. What the paper establishes

- A sharp resistive transition at 1.35 K (A-03), above the other quasicrystal values found (A-04).
- The angle dependence: 3D Ginzburg-Landau at 10 % (B-01), cusp-like Tinkham form at 65 % and 90 % (B-02), maximum in-plane (B-03). This review's refit of the digitized figure confirms the model preference (rms 0.06 T against 0.22 T at 10 %; the reverse at 65 % and 90 %).
- A current-dependent high-resistance tail for in-plane field (C-03).
- Anisotropy of about 3 and an in-plane field about 2.5 times the weak-coupling Pauli limit (D-03), with coherence lengths recomputed and matching (D-02).
- A robust upward departure from orbital-limited WHH (D-05), which spin-orbit scattering alone cannot produce (D-06).
- The distributed-diffusivity curves do reproduce the data (E-02), which supports the paper's hedged statement that diffusivity variations may contribute (E-03).
- Done well: raw R(H) curves at many angles and temperatures are shown, three criteria are compared, the extrapolation used for the surface fit is disclosed, and the text states that a trace impurity phase and the spin-orbit mechanism cannot be settled (C-13, F-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The measured specimen is not itself characterized (A-01)

The powder pattern is of "the synthesized sample" (wall grains or pellet is not stated). No diffraction of the transport grain is shown, and EDS on a representative grain gives 26 % Nb against the formula's 30 %. The anisotropy shows that the layers are aligned; it does not show one quasicrystalline grain of the stated composition. Single-grain diffraction and EDS on the measured crystal would resolve this.

#### I-2: Surface superconductivity on the ab faces is not identified (C-02, C-07, C-06)

- The surface-model points near out-of-plane are not the measured 90 % fields but extrapolations of the lower step; the measured value at 0° is 3.11 T against about 2.25 T for the curve (C-02). The text and conclusions say so; the abstract does not.
- On the paper's own selected points the Tinkham form fits at least as well as Eq. 3 (rms 0.22 against 0.28 T with endpoints as drawn; this review's digitization of Fig. 3b) (C-02).
- For perpendicular field, resistance also stays below normal well above the lower step (to about 1.53 times the 10 % field, against 1.33 in-plane at 90 % R_N).
- Side faces are not considered. Lateral-surface superconductivity for perpendicular field is reported in NbSe2 up to 1.6-1.7 B_c2 [C-009, abstract] and side planes are invoked for MgB2 [C-006], both sources the paper cites (C-06). That the second step here is a side-face sheath is this review's hypothesis; coating or removing the side faces would test it.
- The current dependence fits a sheath, but also self-heating, which the paper does not address at 10 and 50 µA (claim C-03 itself stands as an observation).

What survives: a fragile, current-sensitive superconducting component above the resistive H_c2, of which a surface sheath is one candidate (C-07). A surface or geometry control, and I-V curves, would decide it.

## 4. Minor and cosmetic points

- C-09: the in-plane ratio (1.33-1.38, about 1.4 even using the field where the resistance reaches normal) is below the 1.55-2.34 window of [25] [C-005], so [25] does not account for it. The paper's other argument, that resistive fields need not be thermodynamic ones, stands, and [19] reports about 1.4 for H∥ab in MgB2 [C-006]. The ratio neither rules out nor supports a sheath.
- C-04: weaker current dependence out of plane does not by itself show a different origin; the paper leaves that origin open.
- E-03 (supported as a possibility only): the in-plane w = 0.99 is at the model's limit (D/D0 from 0.01 to 1.99; the largest enhancement the form allows, 1.21, is about what the data need), and no two-band or other model is compared.
- E-01: Eq. 5 prints π²/2 where 2/π² is needed; the plotted curves evidently use the correct form.
- E-04: the modified-GLAG model has no paramagnetic term, so it cannot show that orbital breaking dominates; the in-plane Pauli excess carries that point.
- D-04: α = 0 is forced by data above the orbital curve; the slopes imply Maki α of about 2.9 and 1.0, and λ_SO is not reported.
- C-12: a sharp zero-field transition does not exclude regions of equal T_c and different diffusivity.
- A-07: the Nb-content trend cited from [12] could not be checked (Cannot Evaluate; abstract only).
- No uncertainties on H_c2(0), γ, ξ or w; no data statement. H⊥(0) = 2.0 T is slightly below the measured 2.05 T.
- The single grain saturates below 0.1 K, whereas the polycrystal of [10] rose linearly to 0.04 K [C-002]; the paper does not discuss the difference.
- Reference [13] is a placeholder; [22] prints "P. G. Gennes".

## 6. References

Supporting their use: [2], [9], [10], [11], [19], [20], [21], [24], [26] (abstract level for [24]). Supporting in part: [25] (the ratio does vary, but not down to the observed value), [27]/[28] (together cover NbSe2 and TaS2, [28] without an explicit Pauli comparison). Could not be judged: [12] (abstract only), [18] (not obtained; the model's source). [22], [23] were confirmed only as records.

## 7. Methods

Transport measurements are dense and shown raw, with criteria stated. Gaps: no characterization of the measured grain; no surface or geometry control; heating at higher currents not addressed; fit procedures and uncertainties not given; one sample. The powder-XRD calculation is documented in detail.

## 8. What would settle the open questions

1. Coat, roughen or reshape ab faces and side faces separately and re-measure the tails (I-2, C-09).
2. I-V curves and thermometry at 5-50 µA (I-2).
3. Single-grain diffraction and EDS on the transport crystal (I-1).
4. A thermodynamic probe (specific heat or torque) of bulk H_c2 (I-2, C-09).
5. Comparison with two-band and other H_c2(T) models, with stated slopes and uncertainties (E-03).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Single quasicrystal grain | established in part |
| A-03: Sharp transition at 1.35 K | established |
| A-04: Highest Tc among quasicrystals | established |
| B-01: 10 % field follows anisotropic GL | established |
| B-02: 65 % and 90 % fields Tinkham-like | established |
| C-02: Extrapolated fields fit surface model | established in part |
| C-03: Current dependence near ab | established |
| C-07: Surface superconductivity on ab faces | established in part |
| D-03: Anisotropy and Pauli excess | established |
| D-05: Upward deviation from WHH | established |
| E-02: Improved fit | established |
| E-03: Diffusivity variation may contribute | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single quasicrystal grain | 2 | Partially Supported | Major | Medium |
| A-02 | Single-phase powder pattern | 1 | Supported | none | Medium |
| A-03 | Sharp transition at 1.35 K | 2 | Supported | none | High |
| A-04 | Highest Tc among quasicrystals | 2 | Supported | none | Medium |
| A-05 | Ta-Te QC background | 1 | Supported | none | High |
| A-06 | Polycrystal H_c2 anomaly | 1 | Supported | none | High |
| A-07 | Nb raises Tc | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | 10 % field follows anisotropic GL | 2 | Supported | none | High |
| B-02 | 65 % and 90 % fields Tinkham-like | 2 | Supported | none | High |
| B-03 | Maximum at in-plane field | 1 | Supported | none | High |
| B-04 | Temperature spread negligible | 1 | Supported | none | High |
| B-05 | 10 % criterion reflects bulk | 2 | Supported | none | Medium |
| C-01 | Broad in-plane, two-step out-of-plane | 1 | Supported | none | High |
| C-02 | Extrapolated fields fit surface model | 2 | Partially Supported | Major | High |
| C-03 | Current dependence near ab | 2 | Supported | none | High |
| C-04 | Different origins | 2 | Unsupported | Minor | Medium |
| C-05 | Broad transition only in-plane | 2 | Supported | none | Medium |
| C-06 | Sheath on ab faces preferred | 2 | Unsupported | Major | Medium |
| C-07 | Surface superconductivity on ab faces | 2 | Partially Supported | Major | Medium |
| C-08 | Hc3/Hc2 varies in theory | 2 | Supported | none | High |
| C-09 | Ratio 1.38 not contradictory | 2 | Partially Supported | Minor | Medium |
| C-10 | Similar behaviour elsewhere | 1 | Supported | none | High |
| C-11 | Prediction and observations | 1 | Supported | none | Medium |
| C-12 | Inhomogeneity unlikely for two-step | 2 | Partially Supported | Minor | Medium |
| C-13 | Secondary phase | 1 | Supported | none | Medium |
| D-01 | Zero-temperature fields | 2 | Supported | none | High |
| D-02 | Coherence lengths and anisotropy | 1 | Supported | none | High |
| D-03 | Anisotropy and Pauli excess | 2 | Supported | none | Medium |
| D-04 | WHH best with alpha = 0 | 2 | Partially Supported | Minor | Medium |
| D-05 | Upward deviation from WHH | 2 | Supported | none | High |
| D-06 | Spin-orbit scattering insufficient | 1 | Supported | none | High |
| E-01 | Printed model equation | 1 | Contradicted | Minor | High |
| E-02 | Improved fit | 2 | Supported | none | High |
| E-03 | Diffusivity variation may contribute | 2 | Supported | none | Medium |
| E-04 | Orbital pair breaking dominates | 2 | Unsupported | Minor | High |
| F-01 | NMR consistency | 2 | Supported | none | Medium |
| F-02 | Ising TMD comparison | 1 | Supported | none | Medium |
| F-03 | Penrose SOC theory | 1 | Supported | none | High |
| F-04 | Mechanism not identified | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tokumoto et al. | full_text | confirmed |
| C-002 | Terashima et al. | full_text | confirmed |
| C-003 | Tada | full_text | confirmed |
| C-004 | Tokumoto et al. | abstract | confirmed |
| C-005 | Kogan and Prozorov | full_text | confirmed |
| C-006 | Lyard et al. | full_text | confirmed |
| C-007 | Zeinali and Krasnov | full_text | confirmed |
| C-008 | H.-S. Lee et al. | full_text | corrected |
| C-009 | D'Anna et al. | abstract | confirmed |
| C-010 | Matsudaira et al. | full_text | confirmed |
| C-011 | Wan et al. | full_text | confirmed |
| C-012 | Simon et al. | full_text | confirmed |
| C-013 | Kamiya et al. | full_text | confirmed |
| C-014 | Uri et al. | full_text | confirmed |
| C-015 | Werthamer | abstract | confirmed |
| C-016 | Carter | metadata | unverified |

## Appendix C: Limits of this review

- [12] read as abstract only (J-STAGE blocked); [18] not read; [24] and WHH as abstracts; [22], [23] records only; [14], [15], [16] not checked.
- [10], [19], [21], [25] and others were read as preprints (see Appendix B).
- Values from Figs. 3b and 4 are digitized or read by eye (about ±0.05 T); fit residuals depend on this.
- The Maki relation used in D-04 is a textbook value recalled, not opened.
- No raw data are available. The search for higher quasicrystal T_c values was not exhaustive.
- No person has checked this review.
