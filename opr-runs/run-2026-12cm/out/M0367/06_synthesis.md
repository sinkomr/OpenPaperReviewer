# Review of "Micellar Segment Number Density Underlies Stress-Optical Response of Wormlike Micellar Solutions"

| | |
|---|---|
| Paper | arXiv:2611.40335v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reanalyses dripping-filament birefringence data for 17 CTAB/NaSal solutions, adds linear rheology, and concludes that the stress-optical coefficient |C| is proportional to micellar volume fraction, hence tied to segment number density. The tabulated arithmetic (volume-fraction fit, normalized spreads, anisotropies) reproduces, and |C| is nearly flat across molar ratios at 0.030 M. The main limit is that birefringence is not proportional to stress in the plotted data for most solutions: delta n/sigma drifts by up to about a third within a run. The tabulated C is therefore a ratio averaged over each run's stress window, not yet a stress-independent stress-optical coefficient. The concentration trend itself holds when read at a common stress from Fig. 6. Several micellar lengths in Table III also do not follow from the paper's own Eq. 22.

**In plain language.** The authors measure how strongly soap-like solutions split polarized light when stretched. They report that this sensitivity is set by how much surfactant there is. The measurements show light splitting growing with concentration, also when samples are compared at the same pull. But the sensitivity number changes with how hard the liquid is being pulled, so the simple rule offered for predicting it is not yet established. Some derived micelle lengths cannot be reproduced.

## 2. What the paper establishes

- The two-series design separates molar ratio from concentration (A-01), and the refractive-index shortcut is harmless (A-02).
- The optical axis lies along the stretching direction (B-01), and birefringence rises monotonically with stress and with concentration (B-02, B-04, in the narrowed forms below).
- Read from Fig. 6(a) at a common stress of 200 Pa, delta n/sigma for c_V = 0.005 to 0.030 M is about proportional to c_V (C-01, E-02).
- At 0.030 M, neither birefringence nor |C| shows a clear dependence on molar ratio from 1 to 12, and |C| therefore shows none on length (B-05, C-02, D-04).
- The spreads of |C|, |C|/c_V and |C|/Phi_m reproduce from Table II (E-01); A-04 and C-04 are consistent with the earlier preprint.
- The small central measurement area and the full-field images are a sound way to limit filament lensing.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Birefringence is not proportional to stress, so no single C is established (B-02, B-04, C-01, E-02, E-04)

In Fig. 6 (digitized from the figure's embedded image, about 5% uncertainty), delta n/sigma falls from 4.0e-7 to 3.1e-7 Pa^-1 for Solution VI (137 to 386 Pa) and from 3.6e-7 to 2.5e-7 for V; the log-log slopes of II to VI are about 0.45 to 0.73, against 1 for the drawn lines. The tabulated C matches the mean of the point-by-point ratios, not the slope of the data: a free-intercept fit gives 2.5e-7 for VI against 3.67e-7. The rule requires the ratio not to depend on stress. The proposed estimate of C from composition (E-04) therefore holds only for stresses like those of these runs, and its within-run drift is as large as the quoted spread of |C|/Phi_m.

What this does not undo: at a common stress of 200 Pa, which every one of Solutions I to VI covers, delta n/sigma is still about proportional to c_V. The concentration trend is not produced by unequal stress windows. B-04, C-01 and E-02 are headline claims that stand in this narrower form (a ratio at these stresses, not a coefficient, and measured rather than intrinsic birefringence), which the rubric rates Major.

Published work makes the point pressing. The same group's earlier preprint (arXiv:2404.17643, not cited) reports that Shikata et al. found C independent of CTAB concentration from 0.01 to 0.1 M under shear at constant free salicylate, unlike the extensional data, and names the applied stress as one possible reason (C-002; the 1994 original was not opened). Ref. [40] writes C as proportional to c_V/sigma_E; it also reports C constant against extension rate and argues that the rule holds (C-001). Rothstein (2003) reports failure of the stress-optical rule for CTAB/NaSal in uniaxial extension (C-004, abstract). The implied mean stress here, delta n0/C, is 153 to 257 Pa for all solutions although G0 spans 0.10 to 4.6 Pa (Tables II, III). Ref. [40] also puts Solution I, the lowest point of the fit, below the camera's roughly 5 nm retardation limit (C-001).

#### I-2: The orientation factor f = 1 is not supported, so the segment anisotropy and number-density reading are not isolated (B-03, C-03, E-03)

f is computed from the angle of the optical axis (Eq. 11). In uniaxial flow that axis lies along the flow however weak the alignment, so the angle cannot measure the degree of order. delta n0, defined as the value at perfect alignment, changes about twofold within one run (Fig. 6). The paper notes that f = 1 need not mean perfect alignment and assumes comparable orientation among samples (Secs. III A, III C), but the abstract states constant segment anisotropy without that condition. Ref. [40] says the degree of alignment could not be quantified (C-001). Delta alpha0 is then anisotropy times an unknown order parameter; what is shown is that window-mean delta n per concentration has no clear trend (7.9 to 12.7 A^3 after conversion). Segment number density was not varied apart from concentration.

#### I-3: Micellar lengths do not follow from the stated equation (D-01)

With the tabulated moduli, Eq. 22 gives Table III's lengths for II and III only at stresses near 2800 and 1700 Pa, outside Fig. 6; with delta n0/C as stress, L is 4.6 and 4.5 micrometres instead of 26.5 and 18.8, and several other rows differ by factors of 0.5 to 1.5. The stress used per row is not stated. Eq. 22 also makes an equilibrium length scale with the two-thirds power of a capillary-window stress. The flatness of C at 0.030 M does not depend on these lengths.

## 4. Minor and cosmetic points

- A-03: the viscosity maximum is at c_S/c_D = 1, which the text omits.
- D-02: L > 11 micrometres converts through Eqs. 20 and 21 to 43, not 59, micrometres, and 15.2 converts to 59, not 114.9. The corrected values still satisfy the bound, but a one-sided bound does not test the modified law.
- B-06: axis factor in Figs. 7, 10a, 11a should be 10^4, not 10^5.
- C-05: comparing with CO2 or aromatics cannot show that Delta alpha0 is constant.
- C-06: spherical-micelle data are not shown (Cannot Evaluate).
- D-03: the 300% strain length recomputes to 8.3, not 9.8, micrometres.
- D-05: b_K is entirely, not partly, fixed by c_V over the mean stress.
- Surface tension, the meaning of the plus-minus values and the number of runs are not stated.

## 6. References

[40] supports the data and prior result but states limits the paper drops, and writes C as proportional to c_V/sigma_E. [14] supports its use. [45] is fine as background but its finding on the rule is not raised. [63]/[64]: the exponent 0.82 is confirmed from the abstract, the prefactor not. [30], [8], [59], [31] could not be judged.

## 7. Methods

Stress comes from Gamma/R with Gamma unstated. Birefringence measurement at the filament centre is sound; the conversion to C and to intrinsic quantities is the weak step. Maxwell fits are sound; the length calculation is not reproducible. The composition design is good but lacks replicate concentrations away from 0.030 M and shown control data.

## 8. What would settle the open questions

1. Plot delta n/sigma_E against sigma_E for every solution, state C at a common stress, and measure it in shear on the same solutions. (Smallest set for I-1.)
2. Show saturation of delta n or measure an order parameter independently (I-2).
3. Tabulate Gamma, sigma_E, l_p and l_e used for each length, and the validation arithmetic (I-3, D-02).
4. State the camera noise floor and replicate Solution I.
5. Deposit the raw retardation and radius data; show the spherical-micelle data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: nearly linear, consistent with SOR | established in part |
| B-04: birefringence rises with concentration | established in part |
| C-01: C rises with concentration | established in part |
| C-02: no dependence of C on molar ratio | established |
| C-03: segment anisotropy constant | established in part |
| D-04: no clear length dependence at fixed concentration | established |
| E-02: C proportional to volume fraction | established in part |
| E-03: segment number density underlies the response | established in part |
| E-04: C can be estimated from composition | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sample design | 1 | Supported | none | High |
| A-02 | refractive index effect | 1 | Supported | none | High |
| A-03 | shear viscosity trend | 1 | Partially Supported | Minor | High |
| A-04 | citation of prior result | 1 | Supported | none | High |
| B-01 | orientation angle | 1 | Supported | none | High |
| B-02 | proportionality and the SOR | 2 | Partially Supported | Major | High |
| B-03 | f taken as unity | 2 | Contradicted | Major | High |
| B-04 | birefringence rises with concentration | 2 | Partially Supported | Major | High |
| B-05 | no ratio dependence of birefringence | 1 | Supported | none | Medium |
| B-06 | axis factor in figures | 1 | Contradicted | Cosmetic | High |
| C-01 | C rises with concentration | 3 | Partially Supported | Major | Medium |
| C-02 | no ratio dependence of C | 2 | Supported | none | High |
| C-03 | constant segment anisotropy | 2 | Partially Supported | Major | High |
| C-04 | agreement with literature value | 1 | Supported | none | Medium |
| C-05 | variation small against other molecules | 1 | Unsupported | Minor | High |
| C-06 | spherical-micelle control | 2 | Cannot Evaluate | Minor | High |
| D-01 | micellar lengths | 2 | Contradicted | Major | High |
| D-02 | validation against Granek and Cates | 2 | Partially Supported | Minor | High |
| D-03 | strain amplitude sensitivity | 1 | Partially Supported | Minor | Medium |
| D-04 | no length dependence at fixed concentration | 2 | Supported | none | Medium |
| D-05 | Kuhn length correlation | 1 | Partially Supported | Minor | High |
| E-01 | reduction by normalizing with concentration | 1 | Supported | none | High |
| E-02 | proportionality to volume fraction | 3 | Partially Supported | Major | Medium |
| E-03 | segment number density as the control | 3 | Partially Supported | Major | Medium |
| E-04 | composition-based estimate of C | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Muto et al. 2025, read as arXiv:2507.15562 | full_text | confirmed |
| C-002 | Muto et al., arXiv:2404.17643 | full_text | confirmed |
| C-003 | Shikata et al. 1994 | none | unverified |
| C-004 | Rothstein 2003 | abstract | confirmed |
| C-005 | Tan et al. 2021 | abstract | confirmed |
| C-006 | Inoue et al. 2005 | abstract | confirmed |
| C-007 | Granek and Cates 1992 | abstract | confirmed |
| C-008 | Tan and Larson 2022 | metadata | unverified |
| C-009 | Okada et al. 2016 | metadata | unverified |
| C-010 | Decruppe and Ponton 2003 | metadata | unverified |

## Appendix C: Limits of this review

Shikata et al. 1994, Tan and Larson 2022, Okada et al. 2016 and Decruppe and Ponton 2003 were not read (no open copy found through OpenAlex or arXiv). The statement about concentration independence in shear is second-hand. The ref. [40] comparison used the arXiv version. Fig. 6 values were read by hand from the figure's embedded images, mainly for Solutions I to VI; the raw data are not available. Spherical-micelle data are not shown. Benchmark sources of the core checklist cards were not reopened; no verdict rests on them.
