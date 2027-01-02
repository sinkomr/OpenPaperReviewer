# Review of "Tunable chiral anomaly in electron magnetotransport in the Weyl semimetallic Pb1-xSnxTe:Cr alloy"

| | |
|---|---|
| Paper | arXiv:2608.11148v1 |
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

The paper reports Bridgman-grown Pb1-xSnxTe:Cr crystals and argues that Cr doping holds the Fermi level near Weyl nodes for 0.25<x<0.45, producing a chiral anomaly, a Berry-curvature Hall effect and quantum oscillations with a Weyl phase. The measurements show a deep carrier-density minimum near x≈0.38, large transverse magnetoresistance, negative longitudinal contributions in several samples and Shubnikov-de Haas oscillations from a small three-dimensional pocket. They do not show the Weyl phase or the chiral anomaly. The most important reason: the oscillation frequency implies a Fermi wavevector (about 0.013 Å^-1) several times the computed node separation (0.0015-0.004 Å^-1), so one Fermi surface encloses both nodes, while ordinary causes, current jetting above all, are not excluded. Separately, the Berry-curvature values cannot be reproduced from the plotted data (factors of about 200 to 1000).

**In plain language.** The authors say a familiar semiconductor alloy becomes a "Weyl semimetal", whose electrons show an unusual effect in parallel electric and magnetic fields. The crystals do behave unusually, but other, ordinary causes could give the same signals and were not ruled out. Some numbers in the paper disagree with each other and need correcting.

## 2. What the paper establishes

- Crystals cover the full composition range (A-01) and carrier density falls to about 1e16 cm^-3 near x=0.38 (A-04). The series is broad and measured to 14.5 T in two field geometries.
- Large, non-saturating transverse magnetoresistance (D-01); negative longitudinal contributions in several samples (D-02), which vanish by about 40° misalignment in the sample studied (D-05).
- Single-frequency oscillations (E-01) that are not from a 2D sheet (E-05); the rotation study is a sound test. The computed cross-section ratio agrees with the measured one within errors (E-11).
- Computed node separations are too small for ARPES (B-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The Weyl phase and its window are not shown (B-02, B-03)

Nothing measured separates a Weyl phase from a compensated narrow-gap or Dirac-like alloy. The x=0.24 sample, below the window, shows the same longitudinal magnetoresistance shape (Fig. 3B) and a non-zero F_z (Fig. S1A); no x>0.45 sample is shown in B∥E. A carrier minimum follows from Cr pinning and the n-to-p change [C-007] and carries no valley information, so sequential band inversion is not tested. The computed node pairs come from selected supercells. Resolution: identical measurements through both window edges and a valley-resolved probe.

#### I-2: Chiral anomaly not established, including at room temperature (D-03, D-12)

Calculation: x=0.26 has μ≈9 m²/Vs and MR⊥ up to 7500 %, the regime of current jetting, which mimics negative longitudinal magnetoresistance and depends on alignment [C-006]. Anomaly magnetoresistance requires Fermi surfaces with net Berry flux [C-005]; with k_F=(2eF/ħ)^1/2≈0.013 Å^-1 (F=5.3 T) against node separations of Table I this is not met on the paper's own numbers (x=0.26 measured, x=0.281 computed; the comparison assumes they are alike). Fig. S4 shows the 285 K dip for B∥J and not for B⊥J, which argues against an isotropic cause but does not test alignment width or probe position. At 300 K, k_BT=26 meV, far above the 0.1-0.6 meV structure between nodes in Fig. 11. Sample III, cut from sample II, behaves differently from it. A squeeze test [C-008] on samples I-III would decide the jetting question.

#### I-3: The Berry phase is assumed, not measured (E-06)

Page 21 obtains δ "assuming the Berry phase exactly equals π", and the conclusions then cite the π phase as extracted. The orbit also encloses both nodes (I-2). A Berry phase determined independently of δ, with E_F below the inter-node barrier, is needed.

### 3.2 Major

#### I-4: Hall-derived Berry curvature is not reproducible or specific (C-01, C-02, C-03, C-04, C-05)

From Eqs. S4-S5 and the plotted ρyx, ρxx and n: x=0.40 at 4 K gives F_z=2.2e-19 m², plotted 2.2e-16; x=0.38 at 100 K gives 1.1e-18, plotted 1.0e-15; x=0.29 at 50 K gives about 1e-17, plotted 2.4e-15. The low-field ρyx slopes of the nonlinear samples also imply n 1000 times Figs. 1C and 5D or more. Reading errors are tens of percent. Rescaling ρyx by 1000 repairs x=0.40 but not x=0.38 or x=0.29 with Eq. S4. F_z is not zero outside the window (x=0.24), the anomalous term is taken without a shown multi-band alternative, and zero Hall signal at zero field is expected for any non-magnetic mechanism. Publishing the inputs with units would resolve it.

#### I-5: Pinning at the nodes and the route to tunable Weyl alloys (A-05, G-01)

Low density near x≈0.38 is shown; E_F is never located against a node energy, and n varies a hundredfold across the window. For x=0.26, E_F is of order 20-40 meV.

#### I-6: The calculations show selected examples (B-01)

Weyl points appear for chosen 64-atom configurations at three compositions; the Methods say most give a gap. Configuration statistics are needed.

#### I-7: Headline numbers and temperature windows (D-04, D-10, D-13)

75 % appears in no figure (largest about 66 %, Fig. 3F). The re-entrant dip is about 2e-4, with no repeat run reported, attributed to sample II in the caption and to x=0.4 in the text. The 93-150 K feature is a 1-2 % minimum at 93 and 110 K and is not visible at 150 K.

#### I-8: Supporting tests of the anomaly (D-06, D-07, D-14)

The angular dependence is shared with current jetting; the one contact test is on another crystal at an unstated temperature and its curve does not resemble the x=0.4 data; the wide temperature range rests on the attribution in I-2.

#### I-9: Fan-plot phases (E-04)

For B⊥E, extrema are indexed down to 1 T, where the Dingle factor for TD=27 K (found for B∥E) is about 1e-5; that signal is not shown and the index convention is not stated.

#### I-10: Thermal-conductivity confirmation (E-10)

One temperature, one dip above noise, compared with a curve using resistivity-derived parameters.

#### I-11: Surface conduction and second-harmonic evidence for a TCI phase (F-02, F-03)

No thickness or surface test; no frequency, contact or current-reversal controls for the 2ω voltage.

## 4. Minor and cosmetic points

- Cr content: Methods "up to 0.5 at.%", Supplement 1-2 % (A-02). Inclusions are called nanoinclusions but the earlier preprint gives 10-50 µm [C-007] (A-03).
- Fig. 4 caption: 20 ppm should be about 190 ppm (D-11).
- ΔE from the stated relation is 30 meV, not 7 (E-03). m*, μq and Fig. 9 parameters disagree (E-02).
- Loop area from Fig. S7 slopes is about 1300-1400 nm², not 100 nm² (D-16).
- nH/nSdH counting is inconsistent, so the ferroelectric-distortion inference does not follow (E-09). The sign of δ does not identify maximum and minimum over field angle (E-07).
- The accord with Lusakowski et al. is with a different interval (A-06); inclusions (A-03), DC/AC (D-08), temperature disappearance (D-09), WAL fit (D-15), anisotropy (E-08), Arrhenius gap (F-01), 2ω range (F-04) need caveats.
- Reference numbers 3, 4, 5, 6, 8 are each used twice; Fig. S1 text says 0.26≤x≤0.42 while panels run 0.24-0.40; Fig. 2C "29 %" repeats the points of the Fig. S1 "x=0.3" panel; Table I gives k in Å; Fig. S4's "R_xx" scale appears incompatible with Fig. 4B unless an offset was subtracted.
- The PDF abstract has three sentences that the arXiv listing abstract lacks.

## 6. References

Liang et al. 2017 supports the idea of a field-induced anomalous Hall term but fits it with an ordinary term, which the paper does not do. Lusakowski et al. (2018, 2021) support disorder broadening with intervals 0.3-0.6 and 0.3-0.5. The authors' earlier preprint supports pinning to the Cr level, not to Weyl nodes, and reports micrometre inclusions. Son and Spivak support the anomaly mechanism only for Fermi surfaces with Berry flux. The current-jetting studies support the need for a test. All were read as arXiv versions.

## 7. Methods

Sound: broad composition series, 14.5 T data in two geometries, AC/DC cross-check, angle-dependent oscillations. Gaps: no probe test on the key samples, no multi-band Hall fit, unstated oscillation-index convention, no sample table or uncertainties, selected DFT configurations, no data statement.

## 8. What would settle the open questions

Smallest set for the Critical findings (1-3):

1. Squeeze test and angle sweeps on samples I, II, III and an x<0.25 and x>0.45 control.
2. E_F and node energy scale on the same sample: show whether the Fermi surface splits into two pockets.
3. A Berry phase obtained without assuming it, with a trivial control analysed identically.
4. Publish ρyx, ρxx, n and F_z tables with units and the two-carrier fits.
5. Thickness series for the surface-conduction claim; controls for the 2ω signal.
6. DFT statistics over configurations and cell sizes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: Cr pins E_F near nodes across the window | established in part |
| B-01: DFT finds Weyl points 0.28-0.44 | established in part |
| B-02: Weyl phase for 0.25<x<0.45 | not established |
| B-03: Sequential valley inversion verified | not established |
| C-05: Berry curvature relates to transport | established in part |
| D-03: Negative MR is the chiral anomaly | not established |
| D-04: Negative MR up to 75 % | established in part |
| D-10: Re-entrant dip 275-310 K | established in part |
| D-12: Room-temperature chiral anomaly | not established |
| D-13: Feature at 93-150 K | established in part |
| E-06: Oscillation phase confirms 3D WSM | not established |
| E-10: Thermal conductivity confirms quantum transport | established in part |
| G-01: Route to tunable IV-VI Weyl semimetals | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystals span 0<=x<=1 | 1 | Supported |  | High |
| A-02 | Cr content of studied samples | 1 | Contradicted | Minor | High |
| A-03 | Cr-Te inclusions do not affect transport | 2 | Partially Supported | Minor | Medium |
| A-04 | Carrier minimum n = 1e16 cm-3 | 2 | Supported |  | High |
| A-05 | Cr pins E_F near the nodes | 2 | Partially Supported | Major | Medium |
| A-06 | Window agrees with Lusakowski et al. | 2 | Partially Supported | Minor | High |
| B-01 | DFT finds Weyl points for 0.28<=x<=0.44 | 2 | Partially Supported | Major | Medium |
| B-02 | Weyl phase emerges for 0.25<x<0.45 | 3 | Unsupported | Critical | Medium |
| B-03 | Sequential valley inversion verified | 3 | Unsupported | Critical | High |
| B-04 | Node separation too small for ARPES | 1 | Supported |  | Medium |
| C-01 | Zero Hall signal at B=0 shows intrinsic origin | 2 | Unsupported | Major | High |
| C-02 | IAHE in three WSM samples | 2 | Partially Supported | Major | Medium |
| C-03 | F_z zero outside the window | 3 | Contradicted | Major | High |
| C-04 | Values of F_z | 3 | Contradicted | Major | High |
| C-05 | Berry curvature relates to transport | 3 | Partially Supported | Major | Medium |
| D-01 | Large positive transverse MR | 1 | Supported |  | High |
| D-02 | Negative contribution when B∥E | 1 | Supported |  | High |
| D-03 | Negative MR is due to the chiral anomaly | 3 | Unsupported | Critical | Medium |
| D-04 | Negative MR up to 75% | 2 | Partially Supported | Major | High |
| D-05 | Negative MR vanishes near 40 degrees | 1 | Supported |  | Medium |
| D-06 | Angular dependence confirms chiral anomaly | 3 | Unsupported | Major | High |
| D-07 | Current jetting excluded | 2 | Partially Supported | Major | Medium |
| D-08 | DC and AC agreement | 2 | Partially Supported | Minor | High |
| D-09 | MR disappears at phase crossover | 2 | Partially Supported | Minor | Medium |
| D-10 | Re-entrant dip at 275-310 K | 3 | Partially Supported | Major | Medium |
| D-11 | Depth at 310 K is 20 ppm | 1 | Contradicted | Minor | High |
| D-12 | Room-temperature chiral anomaly | 3 | Unsupported | Critical | Medium |
| D-13 | Anomaly at 93-150 K | 2 | Partially Supported | Major | High |
| D-14 | Anomaly spans almost all T | 2 | Partially Supported | Major | Medium |
| D-15 | WAL plus B^2 fit describes data | 1 | Partially Supported | Minor | High |
| D-16 | AB/AAS loop area 100 nm2 | 2 | Contradicted | Minor | High |
| E-01 | Single-frequency SdH oscillations | 1 | Supported |  | Medium |
| E-02 | Cyclotron mass 0.029 m0 | 1 | Partially Supported | Minor | High |
| E-03 | Landau-level width 7 meV | 1 | Contradicted | Minor | High |
| E-04 | Maslov indices from fan plots | 2 | Partially Supported | Major | Medium |
| E-05 | Oscillations are not two-dimensional | 1 | Supported |  | High |
| E-06 | SdH phase confirms Weyl semimetal | 3 | Unsupported | Critical | High |
| E-07 | Sign of delta identifies max or min cross-section | 2 | Contradicted | Minor | Medium |
| E-08 | Anisotropy 1.3 versus 2.4-3.2 in parents | 2 | Partially Supported | Minor | Medium |
| E-09 | nH/nSdH ≈ 6 and ferroelectric distortion | 2 | Unsupported | Minor | High |
| E-10 | Thermal conductivity confirms quantum transport | 1 | Partially Supported | Major | Medium |
| E-11 | Calculated cross-section ratio agrees | 1 | Supported |  | Medium |
| F-01 | 3 meV gap from Arrhenius | 2 | Unsupported | Minor | High |
| F-02 | Low-T TCI surface-state conduction | 3 | Unsupported | Major | Medium |
| F-03 | QNHE is evidence for TCI | 3 | Unsupported | Major | Medium |
| F-04 | Quadratic 2ω voltage 4-300 K | 1 | Partially Supported | Minor | Medium |
| G-01 | Route to tunable IV-VI Weyl semimetals | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liang et al. 2017 (arXiv:1610.07565v2) | full_text | confirmed |
| C-002 | Lusakowski et al. 2018 (arXiv:1807.06314v1) | full_text | confirmed |
| C-003 | Lusakowski et al. 2021 (arXiv:2010.00874v1) | full_text | confirmed |
| C-004 | Wang, Lu, Shen 2016 (arXiv:1604.01681v2) | full_text | confirmed |
| C-005 | Son and Spivak 2013 (arXiv:1206.1627v1) | full_text | confirmed |
| C-006 | dos Reis et al. 2016 (arXiv:1606.03389v1) | full_text | confirmed |
| C-007 | Królicka et al. preprint (arXiv:2508.07911v1) | full_text | confirmed |
| C-008 | Liang et al. 2018 (arXiv:1802.01544v2) | full_text | confirmed |
| C-009 | Lu and Shen 2015 | metadata | unverified |
| C-010 | Xiong et al. 2015 | metadata | unverified |
| C-011 | Sodemann and Fu 2015 | metadata | unverified |
| C-012 | Abrikosov 1998 | metadata | unverified |
| C-013 | Burke et al. 1970 | metadata | unverified |
| C-014 | Kim et al. 2013 | metadata | unverified |
| C-015 | Haldane 2014 | metadata | unverified |
| C-016 | Wang et al. 2019 | metadata | unverified |
| C-017 | Hu et al. 2016 (arXiv:1507.08346v1) | full_text | removed |
| C-018 | Nishijima et al. 2023 | none | unverified |
| C-019 | Argyres and Adams 1956 | none | unverified |

## Appendix C: Limits of this review

- Sources were read as arXiv versions; published versions were not opened. The published form of ref [42] was not confirmed.
- Xiong et al. 2015, Lu and Shen 2015, Sodemann and Fu, Nishijima et al., Burke et al., Argyres and Adams, Abrikosov and the other background works listed as unverified in citations.json were not checked against their text; statements that rest on them (including the fit form in D-15) are unverified. Hu et al. 2016 was opened and is not used.
- General-knowledge statements (ARPES resolution, IV-VI temperature dependence, nonlinear Hall symmetry requirements, the max/min origin of the ±1/8 sign) are from the reviewer's knowledge or derivation and marked as such.
- Values read from plots carry the stated reading uncertainties; no raw data are available.
- The comparison of Fermi-surface size with node separation uses computed nodes at x=0.281, 0.375, 0.438 and oscillation data at x=0.26-0.27.
