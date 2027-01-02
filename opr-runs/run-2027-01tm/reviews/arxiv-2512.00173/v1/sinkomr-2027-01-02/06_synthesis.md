# Review of "Exploring the apparent violation of the Mott relation in a noncentrosymmetric kagome ferromagnet"

| | |
|---|---|
| Paper | arXiv:2512.00173, v1, with its ancillary supplement supp_v7.pdf |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports anomalous Hall (sigma_xy) and anomalous Nernst (alpha_xy) data for UCo1-xRuxAl, finds that both are largest at x = 20 %, and argues that a correlated flat band pins Weyl points to the Fermi level, so the Mott relation only appears to be violated. The composition trends in the data stand. The mechanism does not: in the paper's own model the Fermi level is not pinned, the density of states at it is small, and the "flat" band is flat in one momentum direction only. The dashed Mott curve used to show the discrepancy is 3 times too large, and the sample description differs between the main text and the supplement.

**In plain language.** The authors measured two related electrical effects in a series of uranium alloys and found that they do not track each other the way a textbook rule would suggest. The measurements show interesting trends. The explanation offered, that the electrons' energy level is locked to special points in the band structure, is not what the authors' own calculation shows. So the puzzle is reported but not yet solved.

## 2. What the paper establishes

- Among the compositions measured, sigma_xy and alpha_xy at 3 K are both largest at x = 20 % (B-02, B-06), to the resolution of 10 % steps and one sample each. alpha_xy changes sign by 62 %, and the temperature of its maximum rises up to 30 % (B-04). At 10 K the 20 % value is about 2.4 A/(K m) (B-08).
- A rigid-band derivative of sigma_xy(x) does not reproduce alpha_xy(x), even after correcting the curve (C-01, C-05), although this is not a test of the Mott relation itself.
- In a mean-field toy model where bands and Fermi level both move with filling, the filling derivative of sigma_xy need not have the sign of alpha_xy (E-08, E-16). The model's Weyl points appear and move as magnetization changes (E-05, E-10).
- One setup measures all four transport signals and heating linearity was monitored (A-03). The supplement prints the DOS values and the formula behind the Mott curve, and the Hamiltonian and parameters of the model, which is what made the checks below possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The Fermi level is not pinned to the Weyl points in the paper's own model (D-03, D-04, D-05, E-06, E-07, G-04)

The central mechanism is that a large flat-band density of states (DOS) holds E_F at the Weyl energy, so that both move together with doping. The figures show otherwise.

- Fig. 4a: between n = 3.00 and 3.03, where the Weyl points exist, E_F rises from 0.43 to 0.59 eV and E_Weyl from 0.53 to 0.61 eV. Their separation changes from 0.10 to 0.02 eV, and is 0.33 eV at n = 2.99 (read at 600 dpi, about ±0.01 eV). E_F changes about twice as fast as E_Weyl, not "in tandem".
- From n = 3.10 to 3.00, where E_F is said to be pinned, it falls from 0.69 to 0.43 eV. It is nearly constant only at higher filling, where there are no Weyl points.
- Fig. 5 at n = 3.0: E_F sits near a minimum of the DOS (about 0.1 states/eV). The large peak is about 1.3 eV higher.
- Eq. (1) with gamma = 2t: the branch called flat has no k_z dependence but disperses as -2t(cos kx + cos ky), a 2.4 eV width.

![Fig. 4a of the paper: Fermi energy, Weyl energy and magnetization against filling](figures/fig4a.png)

*What to look at: the blue E_F curve rises steeply up to n = 3.0, and its distance to the green Weyl energy keeps changing above it. Fig. 4a (p.7) of Kostroun et al., arXiv:2512.00173v1; cropped to panel (a), otherwise unchanged.*

A calculation for UCo1-xRuxAl showing E_Weyl - E_F roughly constant over a range of x, with a DOS peak at E_F, would reverse this finding.

### 3.2 Major

#### I-2: The Mott estimate from the data is 3 times too large and uses a different sign from the model (C-02, C-01)

The seven dashed points of Fig. 2c equal L0·T·(Δsigma_xy/Δx)·g(E) at T = 3 K, with g from the supplement's table (for example 1.08 A/(K m) at x = 7.5 %). g is for the 9-atom cell, which holds three formula units, so the electron count changes by 3Δx per cell, not Δx: the curve should be 3 times smaller. Ru also removes electrons, as the supplement's own Fig. S6 shows. The plotted sign is then right if alpha is proportional to minus dsigma/dE, but the model panels (Fig. 4c-e) draw alpha with the same sign as the derivative. Both signs of the relation appear in the literature, and the paper states no Nernst sign convention.

A mismatch with the data survives either sign, so "appear to violate" stands in a weaker form. The comparison is across different samples with different magnetization and scattering, so it shows that a rigid-band reading fails, not why. Resolving it needs a replotted curve with one convention, sigma_xx per sample and an extrinsic/intrinsic separation.

#### I-3: The model is not shown to describe this material (E-01, E-02, E-03, E-11, E-15)

- The stated match to 0.2-0.3 eV U-5f bands does not hold: those numbers are the hoppings, and the bands are 2.4-4.8 eV wide.
- The energy (+26 meV) and Weyl separation (0.06 1/Å) of the density-functional (DFT) calculation can coincide only at the onset of the Weyl points. At n = 3.0 the separation in Fig. 5 is about 0.94 1/Å.
- The model magnetization rises monotonically as filling falls; the measured magnetization (Fig. 2d) is a dome. The plotted model window may be only part of it, but no mapping from n to x is given.
- sigma_xy does not fall to zero and alpha_xy does not turn negative on the high-doping side.

So the conclusion that such a model "can correctly reproduce" doping-dependent transport is not demonstrated. An overlay of model M, sigma_xy and alpha_xy on the data, with a stated n(x), would settle it.

#### I-4: The explanatory arguments do not give what they are said to give (D-07, D-08, E-16, E-09)

- The qualitative argument: with sigma_xy Gaussian in u = ε(n) - ε_p, alpha_xy proportional to u times that Gaussian, and u = a(n-n0)², alpha_xy is zero at n0. A joint peak needs an offset u = Δ + a(n-n0)² with Δ above a threshold, which is not written.
- The shapes against filling are not set by tandem motion alone: the sigma_xy(E) curve itself changes with magnetization, and the paper attributes one feature to other Berry curvature.
- The energy-resolved "Mott check" agrees in sign and position only roughly: the alpha_xy peak is about 0.06 eV wide and the derivative about 0.01 eV. Thermal broadening at 10 K is a few meV and cannot account for this. This points to a numerical issue to be tested by convolving sigma_xy(E) with the 10 K kernel.

The abstract's "explains ... while the Mott relation is in fact satisfied" therefore stands only as an illustration in a toy model.

#### I-5: Which samples were measured (A-01; related: B-09)

The Methods describe arc-melted polycrystals; the supplement describes Czochralski single crystals, with 60 % where the figures show 62 %. The introduction quotes alpha_xy = 15 A/(K m) for UCo0.8Ru0.2Al, while Fig. 2a reaches about 8; the earlier single-crystal study shows about 15 and sigma_xy = 980 against about 1165 here. No magnetic field, orientation or extraction procedure is given. A sample table, the measurement protocol and a side-by-side comparison would resolve this.

## 4. Minor and cosmetic points

- The two Co3Sn2S2 peaks under Ni and Fe doping exist, but the cited studies attribute them to disorder broadening (Ni) and extrinsic scattering (Fe), not to Weyl points crossing E_F (G-03). Minor because the paper says disorder must also be considered (p.10) and no other conclusion rests on the illustration.
- A mismatch with a rigid-band estimate survives the correction in I-2, but scattering and sample effects are not separated from non-rigid bands (C-05).
- The literature value of 15 A/(K m) quoted for the 20 % compound is about twice what Fig. 2a reaches; the paper does not mention the gap (B-09).
- In Fig. 4b sigma_xy peaks at n = 3.000 and alpha_xy at 3.013; "around 3.01" holds, but not "the middle" of the gray region (E-08).
- Fig. 2c plots zeros at 70 % with no temperature trace, while magnetization there is about 0.12 µB/f.u. (B-05, B-07).
- The argument that DOS errors "would only scale the plot along the vertical axis" is too strong (C-04). The description of where derivative and data disagree depends on the sign convention (C-03).
- The closed forms for E_Weyl and k_Weyl give no real solution for the stated parameters (E-04).
- Ref. [20] (Co2MnGa) does not report the uranium moment ratio; Ref. [19] does not address the critical composition in its abstract (B-03, F-05). Ref. [6] gives no Gaussian form, and the exponent written is not dimensionless (D-06).
- That "a single set of critically tilted Weyls" explains the ANC is stronger than Ref. [8] (F-03).
- Supplement: spin and orbital labels appear swapped and the ratio is nearer 2.5-3 (F-07).
- For n above about 3.033 Fig. 4b shows finite alpha_xy with zero sigma_xy, without comment.
- Cosmetic: "which which"; "FIG. 3." with empty caption before "FIG. 4."; Fig. 5 caption swaps left and right; Ref. [18] URL placeholder; Refs. [30] and [37] duplicate.

## 5. Concerns raised at intake

None; standard review.

## 6. References

Ref. [43] supports its use. Refs. [8], [22], [6], [28], [29] support part of what they are cited for; the differences matter for B-09, F-03, D-06 and G-03. Ref. [20] does not support its use. Ref. [19] was read as an abstract only and Ref. [10], source of Fig. 2d, could not be read. All arXiv-read sources were preprint versions.

## 7. Methods

Sound: a single combined transport setup with monitored heating; printed DOS values, formula, Hamiltonian and parameters. Gaps: no field protocol or anomalous-part extraction; contradictory sample description; no uncertainties; DOS normalization in the Mott estimate; no convergence test or n-to-x mapping for the model; data and code only on request.

## 8. What would settle the open questions

The first two resolve the Critical finding.

1. Spin-polarized calculations across x giving E_Weyl - E_F and DOS(E_F).
2. The same two quantities from the toy model against n, with the Weyl separation, for any parameter set claimed to show pinning.
3. The Mott curve replotted with 3Δx electrons per cell and one sign convention.
4. A sample table and measurement protocol, with sigma_xx, sigma_xy, S_xx, S_xy per composition and error bars.
5. The 10 K convolution check of Fig. 4c-e, and a model-data overlay.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: AHC and ANC peak at the same doping | established |
| C-01: the data appear to violate the Mott relation | established in part |
| D-03: the flat band pins the Weyl points to E_F | contradicted |
| E-01: the model captures magnetism and Weyl points with doping | established in part |
| D-08: shapes are set only by tandem motion | established in part |
| E-08: the model coefficients peak together | established |
| E-09: alpha_xy agrees with the energy derivative | established in part |
| E-11: the model qualitatively matches experiment | established in part |
| E-16: the behaviour is explained, with Mott satisfied | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample form and growth | 1 | Contradicted | Major | High |
| A-02 | Phase confirmation | 1 | Unsupported | Minor | Medium |
| A-03 | Single combined setup | 1 | Supported | none | High |
| B-01 | Temperature dependence of alpha_xy | 1 | Partially Supported | Minor | High |
| B-02 | Doping dependence of the alpha_xy maximum | 1 | Supported | none | High |
| B-03 | 62 % lies near the critical point | 1 | Partially Supported | Minor | Medium |
| B-04 | Temperature of the maximum | 1 | Supported | none | High |
| B-05 | Doping dependence of sigma_xy | 1 | Partially Supported | Minor | High |
| B-06 | Both coefficients peak at 20 % | 2 | Supported | none | Medium |
| B-07 | Fig. 2c as a 3 K composition dependence | 1 | Partially Supported | Minor | High |
| B-08 | Experimental alpha_xy at 10 K | 1 | Supported | none | High |
| B-09 | Record size quoted for UCo0.8Ru0.2Al | 1 | Partially Supported | Minor | High |
| C-01 | The data appear to violate the Mott relation | 2 | Partially Supported | Major | High |
| C-02 | The dashed Mott prediction | 1 | Contradicted | Major | High |
| C-03 | Where the derivative and the data disagree | 2 | Partially Supported | Minor | Medium |
| C-04 | DOS error cannot remove the discrepancy | 1 | Partially Supported | Minor | High |
| C-05 | Rigid band approximation fails | 2 | Partially Supported | Minor | Medium |
| D-01 | Untilted nodes keep their energy | 1 | Partially Supported | Minor | Medium |
| D-02 | Critical tilt ties the node energy to a flat band | 1 | Supported | none | High |
| D-03 | Flat band pins the Weyl points to E_F | 2 | Contradicted | Critical | High |
| D-04 | Flat-band DOS pins E_F | 1 | Contradicted | Major | High |
| D-05 | Tandem motion | 2 | Contradicted | Major | High |
| D-06 | Gaussian form for the AHC | 1 | Unsupported | Minor | High |
| D-07 | Joint peak from the qualitative argument | 2 | Contradicted | Major | High |
| D-08 | Shapes are set only by tandem motion | 2 | Partially Supported | Major | High |
| E-01 | Model captures magnetism and Weyl points with doping | 2 | Partially Supported | Major | High |
| E-02 | Bands matched to 0.2-0.3 eV U-5f bands | 1 | Contradicted | Major | High |
| E-03 | Weyl energy and separation reproduced | 2 | Partially Supported | Major | Medium |
| E-04 | Closed forms for the Weyl energy and position | 1 | Contradicted | Minor | High |
| E-05 | Weyl onset and motion | 1 | Supported | none | Medium |
| E-06 | E_F pinned between n = 3.1 and 3.0 | 1 | Contradicted | Major | High |
| E-07 | DOS peak holds E_F | 1 | Contradicted | Major | High |
| E-08 | Model coefficients peak together | 2 | Supported | none | Medium |
| E-09 | alpha_xy agrees with the energy derivative | 1 | Partially Supported | Major | High |
| E-10 | Magnetization rises and sigma_xy grows | 1 | Supported | none | Medium |
| E-11 | Qualitative match with experiment | 2 | Partially Supported | Major | High |
| E-12 | Quantitative agreement of the AHE peak | 1 | Partially Supported | Minor | Medium |
| E-13 | Origin of the negative lobe | 1 | Unsupported | Minor | Medium |
| E-14 | Cause of the doping-scale mismatch | 1 | Partially Supported | Minor | Medium |
| E-15 | Such a model reproduces transport under doping | 2 | Unsupported | Major | High |
| E-16 | Explains the behaviour with Mott satisfied | 2 | Partially Supported | Major | High |
| F-01 | Structure | 1 | Supported | none | High |
| F-02 | Ferromagnetism between paramagnets | 1 | Supported | none | High |
| F-03 | One Weyl set explains the ANC | 2 | Partially Supported | Minor | High |
| F-04 | Many Weyl points | 1 | Supported | none | High |
| F-05 | Moment ratio agreement | 1 | Partially Supported | Minor | Medium |
| F-06 | Magnetization reproduced from Ref. [10] | 1 | Cannot Evaluate | Minor | Low |
| F-07 | Computed moment ratio | 1 | Partially Supported | Minor | Medium |
| G-01 | Prior use of doping sweeps to locate Weyl points | 1 | Supported | none | Medium |
| G-02 | Doping response of Co3Sn2S2 | 1 | Supported | none | High |
| G-03 | The Fermi-shift argument explains Co3Sn2S2 | 2 | Contradicted | Minor | High |
| G-04 | Design of doping-resistant large AHE and ANE | 2 | Unsupported | Major | High |
| G-05 | Radiation creates hole doping | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Asaba et al. 2021 | full_text | confirmed |
| C-002 | Xiao et al. 2006 | full_text | confirmed |
| C-003 | He et al. 2021 | full_text | confirmed |
| C-004 | Noky et al. 2018 | full_text | confirmed |
| C-005 | Pospíšil et al. 2016 | full_text | confirmed |
| C-006 | Shen et al. 2020 (PRL) | full_text | confirmed |
| C-007 | Shen et al. 2020 (AFM) | full_text | confirmed |
| C-008 | Xu et al. 2020 | full_text | confirmed |
| C-009 | Takeda et al. 2018 | abstract | confirmed |
| C-010 | Andreev et al. 1996 | none | unverified |
| C-011 | Caglieris et al. 2018 | full_text | confirmed |
| C-012 | Ding et al. 2019 | full_text | confirmed |

## Appendix C: Limits of this review

- Sources read on arXiv were preprint versions; published versions were not opened.
- Ref. [10] was not read (no open copy found), so the Fig. 2d points were not checked against it. Ref. [19] was read as an abstract only.
- Raw data and model code are not available; the model was not re-run. Values from figures were read from rendered pages.
- The overall sign of the Mott estimate could not be fixed, because the Nernst sign convention is not stated.
- Only the references that claims lean on were read; the rest had at most a record check.
