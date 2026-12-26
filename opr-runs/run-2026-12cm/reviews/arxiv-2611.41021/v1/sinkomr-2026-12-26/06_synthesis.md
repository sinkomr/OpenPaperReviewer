# Review of "Layer-Selective Interlayer Exciton-Polarons in a 2H-MoS2 bilayer"

| | |
|---|---|
| Paper | arXiv:2611.41021v1 |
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

The paper reports gate- and field-dependent reflectance of a 2H-MoS2 bilayer and finds that the two orientations of the interlayer exciton respond very differently to electrons in one layer: with the electrons on the exciton's electron side the attractive polaron takes over, and with them on its hole side the repulsive polaron keeps most of the weight. That qualitative result is well supported by the data. The quantitative and mechanistic statements built on it are weaker: the normalisation ignores that the exciton's brightness depends on its energy, the calculation needs a fitted density scale and does not reproduce the measured energies, and the 12 meV doublet and its exchange origin rest on very faint features with no spectrum or fit shown. No finding is rated Critical.

**In plain language.** In a crystal two molecular layers thick, a light-created electron-hole pair can point up or down. The experiment shows that which way it points strongly changes how it interacts with extra electrons, and this holds up. The claimed fine splitting and its explanation need clearer data.

## 2. What the paper establishes

- The interlayer exciton is visible in reflectance with its excited states, and its field dependence identifies it (A-01, A-02).
- Under electron doping it splits into attractive and repulsive branches (B-01), with a small binding energy of about 6 meV for the electron-side configuration (B-02).
- The layers fill one after the other under field, shown internally by the intralayer exciton (C-01).
- At the same density and field, IX↓ becomes attractive-dominated and IX↑ stays mainly repulsive (C-03, C-04, C-07). Comparing both in the same spectra cancels calibration errors, and the reviewer's admixture estimate shrinks the contrast (0.68 vs 0.30 to about 0.57 vs 0.26) without removing it; the ratio of the two changes little.
- A weak attractive branch of IX↑ appears on doping (D-01).
- That a stronger attraction can give a weaker attractive branch at fixed E_F is correct polaron physics (E-05, E-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The calculation's account of the contrast is incomplete (E-06)

The interlayer exciton borrows its absorption from the B exciton, with a coupling of 35.8 meV measured in the same material [C-003]. As RP↑ blueshifts toward the B exciton it brightens, and AP↑, far from it, dims. A two-level estimate (hypothesis: B exciton unchanged by doping) puts the RP↑ weight at 0.89e12 cm⁻² near 0.55-0.58 rather than 0.68, so the fraction lost is about 0.42-0.45, not "small" (C-06, Minor: IX↑ still keeps most of its weight, and the RP↓-RP↑ difference only falls from 0.38 to about 0.31). The calculation that attributes the contrast to binding energy against Fermi energy has no such coupling, and its own Fig. 4b, c show the two repulsive weights nearly equal (0.19 and 0.22) at 4.7e12 cm⁻². In Fig. 4c the two AP↑ branches together exceed RP↑ from about 1.8e12 cm⁻² (figure's axis), against the statement on pp. 10-11 that IX↑ keeps a dominant repulsive response throughout the accessible densities. The binding-energy argument is a valid reason for the direction of the effect at low density; it is not shown to account for all of it. Resolution: calibrate brightness against energy from Fig. 3a, measure the AP↑ weight, include the coupling in the model, and state the density range of the dominant-RP statement.

#### I-2: The quantitative agreement with theory is narrower than stated (E-01)

Only AP↓ and RP↑ weights are overlaid, after multiplying the density by 1.23. A degeneracy ambiguity would change E_F by a factor of two, so 1.23 is in effect a fitted number (E-02). Peak energies are not compared, and they differ: calculated AP↓ moves about 10 meV to the red over the measured density range, while the measured branch stays at 1.980-1.982 eV (Fig. 2c, 1-2 meV errors).

#### I-3: The 12 meV doublet and its exchange origin are weakly evidenced (D-02, D-04)

The yellow arrow in Fig. 3b, c marks one faint feature. Contrast enhancement does show two parallel traces about 11-13 meV apart, and line cuts show two minima of the same sign, so a doublet is plausible. But no spectrum, fit, uncertainty or second device is shown, and second-derivative lineshapes in the same map have structure on a 6-18 meV scale. The exchange explanation is a qualitative spin-valley argument; the comparison value is a neutral monolayer exciton's exchange of about 9 meV [C-004], and no measurement distinguishes exchange from other splittings. The concurrent study reports a single attractive branch for this configuration, at another density [C-005]. Resolution: raw spectra with one- and two-peak fits; then helicity-resolved magneto-reflectance.

## 4. Minor and cosmetic points

- C-06: "only a small fraction" of the IX↑ strength transferred is about a third as plotted and about 0.4 after the admixture estimate.
- A-04: the gate-voltage offset for zero density and calibration uncertainties are not stated.
- B-04, F-01: the hole-doping behaviour rests on unavailable Fig. S1; Figs. 1d and 2a show no IX feature below the hole onset despite the IX^RP+ label.
- C-05: spectral weight is not defined; RP↓ errors are about ± 0.4 at low density and AP↓ + RP↓ reaches 1.39.
- D-03: ref. 44 gives about 9 meV, for a different state, using calculated inputs.
- E-02: the density scale factor is empirical.
- E-03: 58 and 70 meV are not derived or given uncertainties; the difference from the 115.5 meV of the concurrent study (different definition and density) is not discussed.
- E-04: E_F ≪ E_T,h holds near 1e12 cm⁻², not up to 1e13 cm⁻².
- F-04: no data repository.
- B-03 (cosmetic): refs. 35-37 concern moiré interlayer trions, not the intralayer XA trion.
- Wording: "hole-side doping" means electrons in the hole layer and is easily read as hole doping.

## 6. References

Refs. 40 and 41 support the origin of the IX brightness; 41 also supplies the basis of I-1. Ref. 3 supports the polaron framework in part. Refs. 42 and 43 support delocalised Γ valence states in related systems. Ref. 44 supports only an order-of-magnitude comparison. Ref. 45 is an independent study whose binding energy and branch pattern differ from this paper's; the paper cites it without comparing. Ref. 35 does not support the use made of it. Ref. 12 supports ε_hBN ≈ 3. Ref. 47 could not be read and carries a published correction whose content was not checked.

## 7. Methods

Branch positions from dispersive-Lorentzian fits are smooth and precise, and field, density slope and intralayer-exciton filling are mutually consistent. Gaps: only second-derivative maps are shown; weight is undefined and not corrected for hybridisation; calibration uncertainties are absent; the model is described only in an unavailable supplement; one device carries the electron-side results.

## 8. What would settle the open questions

1. Raw spectra with fits and weight definition, with each branch normalised to neutral IX brightness at its energy, including AP↑. (Resolves I-1.)
2. One- and two-peak fits of the AP↑ feature, then helicity- and field-resolved data. (Resolves I-3.)
3. Model with IX-B coupling, overlaid on energies and all weights with and without scaling. (Resolves I-1, I-2.)
4. AFM thickness and independent density calibration.
5. Hole-doping spectra and a second-device electron-side data set.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: IX AP and RP branches under electron doping | established |
| C-03: Electron-layer doping: AP becomes dominant | established |
| C-04: Hole-layer doping: response predominantly repulsive | established |
| C-07: Layer configuration governs the response | established |
| D-02: Doublet with 12 meV separation | established in part |
| D-04: Exchange as origin of the splitting | established in part |
| E-01: Scaled calculation agrees with experiment | established in part |
| E-06: Calculation attributes the contrast to E_T against E_F | established in part |
| E-07: Stronger attraction need not mean stronger AP | established |
| F-03: Layer as control parameter | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | IX oscillator strength from the B exciton | 1 | Supported | none | High |
| A-02 | Neutral exciton and Rydberg assignments | 1 | Supported | none | High |
| A-03 | Intralayer trion energies | 1 | Supported | none | Medium |
| A-04 | Carrier density calibration | 1 | Partially Supported | Minor | High |
| B-01 | IX AP and RP branches under electron doping | 2 | Supported | none | High |
| B-02 | IX-electron binding energy of 6 meV | 2 | Supported | none | Medium |
| B-03 | Citations for the intralayer trion comparison | 1 | Partially Supported | Cosmetic | High |
| B-04 | Only the RP survives under hole doping | 2 | Cannot Evaluate | Minor | High |
| C-01 | Sequential filling of the two layers | 2 | Supported | none | High |
| C-02 | No sequential filling under hole doping | 1 | Supported | none | Medium |
| C-03 | Electron-layer doping: AP becomes dominant | 2 | Supported | none | High |
| C-04 | Hole-layer doping: response predominantly repulsive | 2 | Supported | none | High |
| C-05 | Values of the normalised spectral weights | 2 | Partially Supported | Minor | High |
| C-06 | Only a small fraction transferred from IX↑ | 2 | Partially Supported | Minor | Medium |
| C-07 | Layer configuration governs the response | 2 | Supported | none | Medium |
| D-01 | A weak dipolar AP of IX↑ appears on doping | 2 | Supported | none | Medium |
| D-02 | Doublet with 12 meV separation | 2 | Partially Supported | Major | Medium |
| D-03 | Splitting comparable to MoS2 exchange energy | 2 | Partially Supported | Minor | High |
| D-04 | Exchange as origin of the splitting | 3 | Partially Supported | Major | Medium |
| D-05 | No splitting in the RP is consistent with two channels | 1 | Supported | none | High |
| E-01 | Scaled calculation agrees with experiment | 2 | Partially Supported | Major | Medium |
| E-02 | Origin of the density scale factor | 1 | Partially Supported | Minor | High |
| E-03 | Hole-side binding energies of 58 and 70 meV | 2 | Partially Supported | Minor | Medium |
| E-04 | E_F stays far below E_T,h over the accessible range | 1 | Partially Supported | Minor | High |
| E-05 | Low-density attractive weight scales as E_F/E_T | 1 | Supported | none | High |
| E-06 | Calculation attributes the contrast to E_T against E_F | 2 | Partially Supported | Major | Medium |
| E-07 | Stronger attraction need not mean stronger AP | 2 | Supported | none | High |
| F-01 | Delocalised holes explain the RP under hole doping | 2 | Cannot Evaluate | Minor | High |
| F-02 | Independent study of the same system | 1 | Supported | none | High |
| F-03 | Layer as control parameter | 2 | Supported | none | Medium |
| F-04 | Data available online | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Efimkin et al. 2021 | full_text | confirmed |
| C-002 | Leisgang et al. 2020 | full_text | confirmed |
| C-003 | Sponfeldner et al. 2022 | full_text | confirmed |
| C-004 | Robert et al. 2020 | full_text | confirmed |
| C-005 | Duan et al. 2026 | full_text | confirmed |
| C-006 | Deb et al. 2022 | full_text | confirmed |
| C-007 | Sung et al. 2020 | full_text | confirmed |
| C-008 | Baek et al. 2021 | full_text | confirmed |
| C-009 | Tang et al. 2020 | full_text | confirmed |
| C-010 | Laturia et al. 2018 | metadata | unverified |

## Appendix C: Limits of this review

- The Supplementary Information (Fig. S1, Sections S2-S6) was not supplied and is not among arXiv ancillary files. Hole-doping claims and model details could not be checked.
- No raw data: readings are from the rendered and embedded figures, and the line cuts used colour-to-value inversion of a compressed image.
- Published sources were read as arXiv versions; in them the relevant passages were located by search and read, not every page.
- Ref. 47 was not read. Refs. without a DOI in the paper's list and of low priority were not record-checked.
- The admixture estimate and the simplified T-matrix are the reviewer's calculations, with the assumptions given in the methods section.
