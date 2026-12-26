# Review of "Electron-like high-temperature superconductivity induced by compressive strain in La2PrNi2O7 thin films"

| | |
|---|---|
| Paper | arXiv:2608.01295v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium (phases 0-6), 1.5 (phase 7) |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports 3-unit-cell La2PrNi2O7 films grown under identical conditions on four substrates. On NdAlO3 (-2.14% strain) it reports superconductivity with an onset near 60 K, a negative Hall coefficient and strong anisotropy, and argues that strain-tuned electronic correlations, not Fermi-surface topology, drive the superconductivity. The growth of coherently strained films, zero resistance, diamagnetic screening and the measured Hall signs stand. The mechanism does not: no quantity that measures correlation strength, Fermi surface or spin-density-wave order was measured (E-07, Critical). Oxygen content, which other work shows can change the Hall sign and Tc, is not measured or matched, so "strain alone" and "intrinsically electron-like" are not isolated. The in-plane critical field of 144 T rests on a shift of about 0.2 K in 9 T. Two statements attributed to reference 45 do not match that reference.

**In plain language.** The authors squeezed very thin nickel-oxide films by growing them on a crystal with slightly smaller atomic spacing, and they became superconducting at fairly high temperature. That observation is supported. The explanation offered for why it happens is not tested by the measurements. Some numbers and some statements about earlier work need correction.

## 2. What the paper establishes

- Coherently strained, layer-by-layer films on NdAlO3 with an elongated c axis (A-04, A-06, A-07, A-11 to A-13). Real-time RHEED monitoring and reciprocal space mapping make the strain statement solid.
- Superconductivity on NdAlO3: zero resistance, diamagnetic screening near 17-20 K and Tc,onset near 60 K by the stated criterion (B-01 to B-03).
- A super-linear normal-state resistivity (B-07, B-08).
- Negative Hall coefficient of the NdAlO3 films from 50 to 200 K, positive on the LaAlO3 and LSAT films, with linear field dependence (one film shown per substrate) (D-01 to D-03, D-05 to D-07).
- Strong anisotropy of the field response, as expected for quasi-two-dimensional behaviour near Tc (C-06).
- The c-axis comparison between strained films and pressurised bulk (E-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The proposed driver of superconductivity is not measured (E-07)

The abstract and discussion state that both tuning strategies act on a "correlation landscape" that is the true driver, beyond Fermi-surface topology (p. 1, 9). The paper measures no mass renormalisation, spectrum, Fermi surface or correlation strength. A Hall sign and a resistivity exponent cannot establish the pairing driver. To resolve: a measurement of correlation strength across the substrate series, with Tc, at matched oxygen content, or restating this as a hypothesis.

### 3.2 Major

#### I-2: Oxygen content is uncontrolled, so strain is not isolated (A-02, B-05, D-04, D-10)

As-grown superconductivity shows post-annealing was not needed, not that stoichiometry is ideal (p. 3). Other work finds that the Hall sign spans negative to positive as oxygen content is tuned (reference 55). The same study (reference 55) finds negative RH at its optimum oxygen content, so a negative sign in an optimal film agrees with other work; what is not shown is that strain produces it. Superconducting ozone-annealed La2PrNi2O7/LaAlO3 films in reference 17 have negative RH, whereas the LaAlO3 film here is non-superconducting with positive RH. The absence of Sr doping on NdAlO3 is real; "strain alone", "intrinsically electron-like" and a strain-driven Hall sign change are not shown. To resolve: RH and Tc against controlled oxygen content on each substrate.

#### I-3: Critical fields and layer thickness rest on a shift too small to test the fitted form (C-01, C-02, C-04)

For H∥ab the transitions move about 0.2-0.4 K in 9 T (Fig. 3b,c). Calculation: with the square-root law, a shift of 0.1, 0.18 or 0.3 K gives 193, 144 or 111 T. The functional form is assumed, not tested. 144 T is about 1.7 times the weak-coupling Pauli value and no uncertainty or comment is given. Measurements to 53 T on La2PrNi2O7/SrLaAlO4 give a fitted 106 T, itself above the weak-coupling value, and note that taking the normal-state resistance above Tc (e.g. 50 K), as earlier studies did, overestimates Hc2 (reference 37; different substrate). The derived d = 4 nm therefore does not exclude interfacial superconductivity. The angular data still indicate strong anisotropy near Tc. To resolve: high-field transport.

#### I-4: Attributions to theory do not match the cited work (E-04, E-05)

Page 9 says reference 45 finds that Fermi-surface topology alone is insufficient and that correlations are needed; the reference explains the thin-film Hall signs by Fermi-surface changes. Page 9 also says compressive strain suppresses Jahn-Teller distortion; reference 45 reports that it strongly enhances the Jahn-Teller splitting. Reference 52 supports only the change in bond angles. To resolve: correct both statements or quote the passages meant.

#### I-5: Comparisons with pressurised bulk and the origin of the trend are asserted (E-03, E-06, E-08, E-10)

The opposite c-axis change in films and pressurised bulk is offered as the origin of the Hall difference without a test (E-03). SDW suppression is taken from the literature; no SDW is measured (E-06). The claim that Fermi-surface topology is transcended is not testable with these data (E-08). NdAlO3 is not shown to give higher Tc than SrLaAlO4 (56 K here, about 63 K in reference 19) (E-10). To resolve: vary c at fixed in-plane constant and oxygen content; measure SDW order; give Tc statistics per substrate.

## 4. Minor and cosmetic points

- The square-root temperature dependence does not by itself demonstrate 2D superconductivity; the near-Tc conclusion rests on the angular data. (C-03)
- (004) reflection described as intense and sharp with oscillations; it is weak and broad (A-05, Contradicted).
- Reference 8 shows this for bulk samples; vacancy suppression is not measured in these films. (A-01)
- Six bilayers and no visible impurity phase, but 3 UC XRD and one STEM region cannot certify phase purity. (A-03)
- Three unit cells alone are 6.26 nm; with the buffer the expected total is near 7 nm, about 2σ from 6.31 ± 0.33 nm. (A-08)
- No fault is visible in the imaged 50 nm region; that cannot rule them out in the film, and the top is damaged. (A-09)
- Maps show no gross mixing; without line profiles, and with Pr signal also in the NdAlO3 region, small interdiffusion is not excluded. (A-10)
- The 0 T–9 T difference crosses zero near 60 K, but its baseline drifts by about 0.3 µΩ·cm, so the coincidence is not precise. (B-04)
- Screening is normalised, unsaturated and uncalibrated; no volume fraction supports 'bulk' or 'Meissner'. (B-06)
- Tinkham fits well, but a strongly anisotropic 3D GL form fits nearly as well; the plotted 3D curve is not a best fit. (C-05)
- The order of magnitude agrees; reported values span 1.7–2.8 nm and this one rests on a long extrapolation. (C-07)
- Reference 42 says this; reference 37 reports 2D behaviour near Tc and no 3D crossover. (C-08)
- The fitted exponent changes across substrates; attribution to strain and to a mechanism is not isolated. (D-08)
- Reference 5 predates the films; other work attributes Hall-sign differences to oxidation state. (D-09)
- Points just inside ap < 3.79 Å include Tc from 0 to about 30 K, so the bound is not a regime of robust high Tc. (E-02)
- The 50% and 90% labels in Fig. 3c appear exchanged (methods topic 5).
- The 3D Ginzburg-Landau formula as printed is dimensionally inconsistent (methods topic 5).
- The ED Fig. 3b caption refers to Fig. 2c where Fig. 1c appears meant (methods topic 2).
- The bulk-data legend reads (La,Pr)3Ni2O7 while the sources are La3Ni2O7 (methods topic 8).
- No data or code availability statement (methods topic 8).

## 6. References

- Does not match its use: reference 45, for the correlation statement (p. 9) and the Jahn-Teller statement (p. 9). Its use for negative RH on SrLaAlO4 is supported.
- Supports in part: reference 52 (bond angles only), 8 (bulk only), 37 (does not support a 3D crossover), 12 (hedged association), 54 (interlayer coupling through oxygen).
- Supports the use made: references 42, 19, 55, 18, 17, 20, 46, 51, 50.
- Notable: reference 17 also reports negative RH on LaAlO3, and reference 55 an oxygen dependence of the Hall sign; neither result is discussed for this comparison.
- Could not be read: references 41 and 47 (paywalled; no open copy found in OpenAlex or an arXiv title search). Unverified as a result: the comparison of /RH/ with reference 41 (D-03; values taken from the paper's Fig. 3e), the comparison of the coherence length with that group of films (C-07 was judged against references 18 and 37 only), and the bulk ambient-pressure RH curve from reference 47 in Fig. 4c with the paper's reading of it (p. 7-8). No verdict of Contradicted and no Critical or Major finding rests on either.
- All 64 reference records resolve and match, one differing only in year. Reference 18 has an author correction that reverses its Hall sign; the paper plots the corrected sign.

## 7. Methods

Coherent strain and c-axis determination, zero resistance, the two-coil screening onset and the Hall measurements are carried out soundly, with criteria stated. The gaps are: oxygen state neither measured nor matched; phase and interface claims from one local image; no Tc statistics or selection rule; unnormalised screening called bulk; critical fields extrapolated from at most 9 T; fit ranges and uncertainties missing; no data availability statement. See `05_methods.md`.

## 8. What would settle the open questions

1. **(Resolves the Critical finding.)** A measurement of correlation strength (mass renormalisation or spectroscopy) across the substrate series, with Tc, at matched oxygen content.
2. Hall coefficient and Tc against controlled oxygen content on NdAlO3 and LaAlO3.
3. In-plane and out-of-plane critical fields in pulsed or high static field.
4. Measurement of spin-density-wave order on these films.
5. Tc by one criterion over all samples on NdAlO3 and SrLaAlO4.
6. Calibrated penetration depth or screening fraction.
7. Corrected statements about references 45 and 52, and deposited source data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: superconductivity on NdAlO3 | established |
| B-02: Tc,onset near 60 K, zero resistance | established |
| B-03: diamagnetic screening | established |
| B-05: strain alone is sufficient | established in part |
| C-06: quasi-two-dimensional nature | established |
| D-04: intrinsically electron-like | established in part |
| D-05: contrast with hole-like bulk and tensile films | established |
| E-01: opposite c-axis change from pressure | established |
| E-06: superconductivity emerges from SDW suppression in both | established in part |
| E-07: correlations are the true driver | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pr substitution and oxygen vacancies | 1 | Partially Supported | Minor | Medium |
| A-02 | Ideal oxygen stoichiometry | 2 | Unsupported | Major | High |
| A-03 | Phase-pure 3 UC films | 1 | Partially Supported | Minor | Medium |
| A-04 | RHEED layer-by-layer growth | 1 | Supported | — | High |
| A-05 | (004) peak and Laue oscillations | 1 | Contradicted | Minor | High |
| A-06 | Coherent strain | 1 | Supported | — | Medium |
| A-07 | c-axis lattice constant | 1 | Supported | — | High |
| A-08 | XRR thickness | 1 | Partially Supported | Minor | Medium |
| A-09 | No stacking faults | 1 | Partially Supported | Minor | High |
| A-10 | No interdiffusion | 1 | Partially Supported | Minor | Medium |
| A-11 | NdAlO3 removes Sr doping | 1 | Supported | — | High |
| A-12 | Most compressive substrate so far | 2 | Supported | — | Low |
| A-13 | Strain series | 1 | Supported | — | High |
| B-01 | Superconductivity on NdAlO3 | 2 | Supported | — | High |
| B-02 | Tc,onset 60 K and Tc,zero 33 K | 2 | Supported | — | Medium |
| B-03 | Diamagnetic response at 20 K | 2 | Supported | — | High |
| B-04 | Onset coincides with 9 T response | 1 | Partially Supported | Minor | Medium |
| B-05 | Strain alone induces it | 2 | Partially Supported | Major | High |
| B-06 | Bulk superconductivity | 2 | Unsupported | Minor | High |
| B-07 | Power law 60–80 K | 1 | Supported | — | Medium |
| B-08 | No T-linear resistivity | 1 | Supported | — | High |
| C-01 | Linear and square-root Hc2(T) | 2 | Unsupported | Major | High |
| C-02 | Zero-temperature Hc2 | 2 | Unsupported | Major | High |
| C-03 | 2D from temperature dependence | 2 | Unsupported | Minor | High |
| C-04 | Thickness excludes interfacial superconductivity | 2 | Unsupported | Major | High |
| C-05 | 2D Tinkham versus 3D GL | 2 | Partially Supported | Minor | Medium |
| C-06 | Quasi-2D superconductivity | 2 | Supported | — | Medium |
| C-07 | Coherence length | 1 | Partially Supported | Minor | Medium |
| C-08 | 3D behaviour at low temperature in earlier films | 1 | Partially Supported | Minor | High |
| D-01 | Linear Hall resistivity | 1 | Supported | — | High |
| D-02 | RH negative on NdAlO3 | 2 | Supported | — | High |
| D-03 | Largest /RH/ | 1 | Supported | — | Medium |
| D-04 | Intrinsically electron-like | 3 | Partially Supported | Major | High |
| D-05 | Sign contrast with bulk and tensile films | 2 | Supported | — | High |
| D-06 | Positive RH on LAO and LSAT | 2 | Supported | — | High |
| D-07 | Exponent decreases with strain | 1 | Supported | — | High |
| D-08 | Strain-driven scattering mechanism | 2 | Partially Supported | Minor | Medium |
| D-09 | Earlier explanation of sign divergence | 1 | Unsupported | Minor | Medium |
| D-10 | Hall evolution with strain | 2 | Partially Supported | Major | High |
| E-01 | Shared ap window, different c | 2 | Supported | — | Medium |
| E-02 | Universal ap regime | 2 | Partially Supported | Minor | High |
| E-03 | Structural origin of opposite Hall signs | 2 | Unsupported | Major | High |
| E-04 | What the DFT reference says | 2 | Contradicted | Major | High |
| E-05 | Jahn–Teller distortion under strain | 2 | Contradicted | Major | High |
| E-06 | Both emerge from SDW suppression | 2 | Partially Supported | Major | Medium |
| E-07 | Correlation landscape as the true driver | 3 | Unsupported | Critical | High |
| E-08 | Modulates Fermi surface and correlations | 2 | Unsupported | Major | High |
| E-09 | Interlayer coupling despite c expansion | 1 | Supported | — | Medium |
| E-10 | Optimal regime from extreme strain | 3 | Unsupported | Major | High |
| E-11 | Strange metal not required | 2 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang, Y., Wang, Z., Zhang, F.C. & Jiang, K. Jahn-Teller distortion on strained La3Ni2O7 thin films. arXiv (2026) https://arxiv.org/abs/2604.02191v2 | full_text | confirmed |
| C-002 | Hsu, Y.-T. et al. Fermi-liquid transport beyond the upper critical field in superconducting La2PrNi2O7 thin films. Nat. Commun. 17, 3760 (2026) https://arxiv.org/abs/2505.19011v2 | full_text | corrected |
| C-003 | Wang, K. et al. Pauli-limited upper critical field and anisotropic depairing effect of La2.82Sr0.18Ni2O7 superconducting thin film. Materials Today 95, 103269 (2026) https://arxiv.org/abs/2603.10717v1 | full_text | confirmed |
| C-004 | Zhou, G. et al. Superconductivity onset above 60 K in ambient-pressure nickelate films. Natl Sci. Rev. 13, nwag151 (2026) https://arxiv.org/abs/2512.04708v2 | full_text | confirmed |
| C-005 | Liu, Y. et al. A superconducting half-dome in bilayer nickelates. arXiv (2026) https://arxiv.org/abs/2603.12196v2 | full_text | confirmed |
| C-006 | Liu, Y. et al. Superconductivity and normal-state transport in compressively strained La2PrNi2O7 thin films. Nat. Mater. 24, 1221-1227 (2025) https://arxiv.org/abs/2501.08022v2 | full_text | confirmed |
| C-009 | Tarn, Y. et al. Reducing the strain required for ambient-pressure superconductivity in Ruddlesden-Popper bilayer nickelates. Adv. Mater. 38, e20724 (2026) https://arxiv.org/abs/2510.27613v1 | full_text | confirmed |
| C-010 | Wang, N. et al. Bulk high-temperature superconductivity in pressurized tetragonal La2PrNi2O7. Nature 634, 579-584 (2024) https://arxiv.org/abs/2407.05681v1 | full_text | confirmed |
| C-011 | Zhao, Y.F. & Botana, A. S. Electronic structure of Ruddlesden-Popper nickelates: strain to mimic the effects of pressure. Phys. Rev. B 111, 115154 (2025) https://arxiv.org/abs/2412.04391v4 | full_text | confirmed |
| C-012 | Zhang, Y. et al. High-temperature superconductivity with zero resistance and strange-metal behaviour in La3Ni2O7-δ. Nat. Phys. 20, 1269-1273 (2024) https://arxiv.org/abs/2307.14819v2 | full_text | confirmed |
| C-013 | Zhou, Y. et al. Investigations of key issues on the reproducibility of high-Tc superconductivity emerging from compressed La3Ni2O7. Matter and Radiation at Extremes 10, 027801 (2025) https://arxiv.org/abs/2311.12361v4 | full_text | confirmed |
| C-014 | Shi, M. et al. Spin density wave rather than tetragonal structure is prerequisite for superconductivity in La3Ni2O7-δ. Nat. Commun. 16, 9141 (2025) https://arxiv.org/abs/2501.14202v1 | full_text | confirmed |
| C-015 | Chen, X. et al. 3dz2 orbital delocalization and magnetic collapse in superconducting (La,Pr)3Ni2O7-δ films. arXiv (2026) https://arxiv.org/abs/2604.21899v2 | full_text | confirmed |
| C-016 | Li, J. et al. Interlayer five-spin polaron in superconducting bilayer nickelates. arXiv (2026) https://arxiv.org/abs/2605.02891v2 | full_text | confirmed |
| C-017 | Zhong, H. et al. Spin correlations in La3Ni2O7 thin films. arXiv (2025) https://arxiv.org/abs/2502.03178v5 | full_text | confirmed |
| C-018 | Zhang, M. & Yan, X. Experimental Progress in Ambient-Pressure Superconducting Bilayer Nickelate Films. arXiv (2026) https://arxiv.org/abs/2605.11584v1 | full_text | corrected |
| C-019 | Sun, H. et al. Signatures of superconductivity near 80 K in a nickelate under high pressure. Nature 621, 493-498 (2023) https://arxiv.org/abs/2305.09586v1 | full_text | confirmed |
| C-020 | Shi, Y. et al. Critical thickness and long-term ambient stability in superconducting LaPr2Ni2O7 Films. Adv. Mater. 38, e10394 (2026) https://doi.org/10.1002/adma.202510394 | metadata | unverified |
| C-021 | Taniguchi, S. et al. Transport, magnetic and thermal properties of La3Ni2O7-δ. J. Phys. Soc. Jpn. 64, 1644-1650 (1995) https://doi.org/10.1143/jpsj.64.1644 | metadata | unverified |

## Appendix C: Limits of this review

- Values from plots were digitised from the PDF figures; the refits use those digitised points.
- References 41 and 47 could not be read (see section 6). Most cited sources were read as arXiv versions, not the published ones; this matters for references 37, 42, 19 and 17.
- The novelty statement rests on two web searches.
- No raw data are available.
- The checklist items on mutual inductance rest on unverified judgement.
