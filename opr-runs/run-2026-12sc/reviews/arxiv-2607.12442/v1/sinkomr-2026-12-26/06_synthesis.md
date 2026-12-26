# Review of "Magnetothermopower and particle-hole symmetry in a cuprate strange metal"

| | |
|---|---|
| Paper | arXiv:2607.12442v1 |
| Notices on the paper | none found on the arXiv listing (opened 2026-12-26); no ancillary files |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code (cloud session) 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the Seebeck coefficient of four overdoped Bi2201 crystals in fields up to 35 T. The central observation stands: |S/T| rises with field near 40 K and falls with field at low temperature (C-02). The interpretation goes further than the evidence. A comparison with Boltzmann theory and a vortex-thermopower reconstruction support a superconducting contribution only in part. The two-liquid model, in which a nearly compensated Dirac liquid of Bogoliubov quasiparticles governs the anomalous magnetothermopower, is a proposal: no thermopower is derived from it, and its printed equations contain neither a thermal drive nor the imbalance that a longitudinal Seebeck response needs (F-05). That is the most important finding. No finding is rated Critical. Separately, the OD6K data appear on three different amplitude scales, differing by up to 18 %, in different figures (C-04).

**In plain language.** The measurements show that a magnetic field changes a cuprate's thermoelectric voltage in an unusual way, and that the change reverses on cooling. Leftover superconductivity is a reasonable suspect at temperatures not far above the transition. The paper's larger picture of two intermingled electron liquids is a sketch, and it does not yet calculate this voltage. Some figures also disagree about how large the voltage is.

## 2. What the paper establishes

- Four crystals span Tc from 23 K to below 2 K with resistivity and zero-field thermopower shown (A-01, A-03), all on the far overdoped side (A-04).
- The field slope of |S/T| changes from positive to negative on cooling in all four samples (C-02), with the transition into the mixed state visible below Tc (C-01).
- Field-polarity averaging, shown with raw traces, is a sound way to remove the Nernst admixture (C-09).
- For OD6K, zero-field S(T) is matched closely by a Boltzmann calculation with a chosen scattering anisotropy (B-04, C-03).
- Background statements on quadrature magnetoresistance (A-05), particle-hole symmetry (F-02, F-07) and theory of pairing above Tc (F-11) are supported.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The magnetothermopower is not derived from the model (F-05, F-03, F-06, F-10)

The paper says the compensated Dirac liquid (CDL) has a small zero-field Seebeck coefficient but that its "field-dependent longitudinal component can become large". Eqs. (5) as printed contain no ∇T and no imbalance between electron-like and hole-like carriers, and no S(H) is computed. With a thermal drive added and no charge current, they give an electric field perpendicular to the driven flow: a Nernst signal, not a Seebeck one. That is what symmetry requires, since at exact particle-hole symmetry the longitudinal response vanishes at every field [C-002].

The paper says the compensation is only approximate, and then the statement is possible: in this review's two-carrier check, a 5 % density imbalance raised S_xx about 10-fold at μB = 3 over its zero-field value, with a growing Hall angle. The paper does not include the imbalance, estimate μB or check the Hall angle that would follow.

So the model stands as a qualitative proposal with a route to linear magnetoresistance (F-04). That it reconciles the anomalous magnetothermopower (F-03), that the CDL governs it (F-06), or that it may account for all transport data (F-10), is not shown.

What would resolve it: a derivation of S_xx(B) with thermal transport and the imbalance, compared with the data.

#### I-2: The data do not imply two sectors of distinct particle-hole symmetry (F-01, C-07)

The inference rests on earlier Hall and magnetoresistance work, which motivates two charge sectors [C-014], plus the new S(H). No calculation shows that S(H) requires a nearly symmetric sector (I-1). The high-temperature step, that a fit to |S/T| = S0 + AH²/(1+BH²) shows "two distinct terms", does not follow: no parameters are given or tested, and a single band can produce a similar saturating form. A two-sector picture remains a hypothesis.

#### I-3: The assumed topology is the reverse of a cited local probe (F-09)

The model puts disconnected Fermi-liquid islands in a paired background. Ref. [38], which the paper cites for persistent pairing and inhomogeneity, reports in overdoped (Pb,Bi)2201 "nanoscale superconducting islands in a metallic matrix" [C-005], with gaps persisting beyond the dome. That was measured at 4.2 K; it does not rule out the paper's arrangement at higher T, but the difference needs to be stated and explained.

#### I-4: The Boltzmann comparison is narrower than the abstract says (B-01, D-01)

At zero field, agreement is quantitative only for OD6K. The other dopings use different anisotropy forms (cosine, isotropic, sine) and agree qualitatively, as the text says and the abstract does not.

In field, Eq. (9) computes S = αxx/σxx. The term σxy αxy (in resistivity form ρxy αyx) enters at the same order, H². In this review's generic tight-binding check at p = 0.26 it ranged from a few per cent to about 1.8 times the retained term and could reverse the sign. The measured rise is about 18 % against 1.4 % simulated at the top temperature, so a discrepancy probably survives, but the calculation shown does not demonstrate it. The related statements about an order-of-magnitude longer mean free path and no possible sign change are not shown (D-02, D-03; minor).

#### I-5: The superconducting-fluctuation reading is supported only in part (E-01, E-03, E-05, E-06, E-07)

What holds: below a few times Tc there is a field-suppressed part of the OD6K signal resembling vortex thermoelectricity, and a flux-flow expression with one fitted factor mimics the OD23K mixed-state curves. Overdoped Bi2201 does show a vortex-like Nernst signal to about 2 Tc [C-007].

Limits: the reconstruction (Fig. 5) uses one sample, mostly below Tc, Nernst and resistivity from two other crystals, and a factor of 8–10. The text's "must signify" holds only if the normal-state term is monotonic, which is assumed. Excluding the pseudogap does not exclude other normal-state causes. Above about 26 K the OD6K excess over Boltzmann rises with field and is called normal-state by the paper. The stated window of "between 2 and 40 times the zero-field Tc value" is shown only in part: the OD6K excess is resolved to about 3 Tc and is gone by 26 K, and nothing isolates an excess near 40 Tc in the most overdoped crystal.

## 4. Minor and cosmetic points

**One data set, three scales (C-04).**

Traces read from the PDF vector paths have identical shape and noise but constant ratios: Fig. 3C is 1.056 times Fig. 4C at matched temperature labels; Fig. 7B at 5.1 K is 1.11 times Fig. 3C; Fig. 4D differences are 1.12 times those from Fig. 3C. Fig. 4A plots 35 T points on the Fig. 3C scale over zero-field points nearer the other, which widens the gap at 33 K from about 18 % to 29 % (C-05). Absolute values, including the closeness of the zero-field agreement with simulation, are uncertain by up to about 18 %. The field-slope signs and the order-of-magnitude gap to the simulation do not change, so this is rated minor; the figures should still be corrected.

![OD6K traces from different figures](figures/od6k_scales.png)

*Same temperature, same noise, different amplitude. Redrawn by this review from the vector data of Figs. 3C, 4C and 7B of Hsu et al., arXiv:2607.12442v1; Fig. 7B values divided by 5.1 K.*

- Eq. (1) lacks a factor kB; Eqs. (1) and (9) have the opposite of the standard Mott sign [C-001]; the accompanying argument (σ′ < 0, hence S < 0) is reversed (B-02, B-03). A generic check gives σ′ > 0, so the plotted simulations may be right.
- The printed two-carrier formula omits the zero-field value (C-06).
- The sine scattering form peaks at the nodes; the Nd-LSCO form it is likened to peaks at the antinodes [C-006] (B-05).
- Consistency with photoemission could not be checked (B-06); the α ≈ 30 precedent could not be checked (E-04).
- Doping evolution is reproduced only with per-sample anisotropy forms (B-07).
- Tc* joining the Nernst onset is an extrapolation across a doping gap (A-02).
- Fig. 4D's shift to zero at 35 T builds in part of the "rapid suppression" (C-08).
- Thermopower as a fluctuation diagnostic is shown only for the mixed state (E-08).
- The linear-MR window requires μB ≫ 1, not examined (F-04); "resonant scattering" giving τ ∝ 1/|ε| is not shown [C-003] (F-08).
- Text cites "Fig. 4C" for the simulated S(H), which is Fig. 4B. Fig. 3C shows 11 traces with 10 legend entries.
- Ref. [58] carries the volume and page of Ref. [57]; the record gives Nature 458, 743 [C-018, record only].

## 6. References

Ref. [45] supports the zero-field use of the band structure [C-009, abstract]. Refs. [43], [61], [30] and [40] support the uses made of them. Ref. [71] supports the linear-MR mechanism at charge neutrality, not its regime here. Ref. [38] supports persistent pairing and inhomogeneity, not the assumed topology. Ref. [51] supports the exponent, not the angular dependence. Refs. [53] and [60] could not be read beyond the abstract, and the abstracts do not settle their use. Ref. [44] supports the p* placement (abstract).

## 7. Methods

Symmetrisation is shown and sound, and using measured band structure as input is a good choice. Gaps: no thermometer field calibration, ΔT or uncertainty on S; inconsistent scale between figures; field calculation without the full tensor and without listed parameters; vortex reconstruction with borrowed inputs; a transport model with no thermal drive; no crystal count and no data or code statement.

## 8. What would settle the open questions

Smallest set for the most important issue: item 1.

1. Derive S_xx(B) for the proposed composite, including heat flow and the electron-hole imbalance, and compare it with Fig. 3; or withdraw the claim that the CDL governs the magnetothermopower.
2. Release one OD6K data file with calibration and replot Figs. 3C, 4 and 7 from it.
3. Recompute Boltzmann S(H) with the full σ and α tensors and listed parameters.
4. Measure Nernst, resistivity, Hall angle and thermopower on one crystal and predict S(H) above Tc with no free factor.
5. Include a control without superconducting fluctuations.
6. Reconcile the topology with local-probe data above Tc.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: zero-field S(T) captured by Boltzmann theory | established in part |
| D-01: S(H) cannot be captured | established in part |
| E-01: additional contribution consistent with SC order well above Tc | established in part |
| F-01: two sectors of distinct particle-hole symmetry | established in part |
| F-03: model reconciles zero-field transport with anomalous MTEP and MR | established in part |
| F-06: CDL governs anomalous MR and MTEP | established in part |

For F-01, what stands is only that two sectors are a possible reading of the earlier Hall and magnetoresistance data. For F-03 and F-06, what stands is a qualitative proposal with a route to linear magnetoresistance; neither is shown for the magnetothermopower.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Superconducting transitions | 1 | Supported | none | High |
| A-02 | Tc* joins the Nernst onset | 2 | Partially Supported | Minor | Medium |
| A-03 | Sign of S opposite to Hall | 1 | Supported | none | Medium |
| A-04 | All samples beyond p* | 2 | Supported | none | Medium |
| A-05 | Quadrature magnetoresistance | 1 | Supported | none | High |
| B-01 | Zero-field S(T) captured | 2 | Partially Supported | Major | High |
| B-02 | Sign explanation from Mott formula | 2 | Contradicted | Minor | Medium |
| B-03 | Mott formula and Eq. (9) as printed | 1 | Contradicted | Minor | High |
| B-04 | Best anisotropy form for OD6K | 1 | Supported | none | Medium |
| B-05 | Likeness to Nd-LSCO scattering | 1 | Partially Supported | Minor | High |
| B-06 | Consistency with photoemission | 2 | Cannot Evaluate | Minor | Low |
| B-07 | Doping evolution captured qualitatively | 2 | Partially Supported | Minor | Medium |
| C-01 | Transition to mixed state | 1 | Supported | none | High |
| C-02 | Sign change of the field slope | 2 | Supported | none | High |
| C-03 | Zero field tracks simulation | 2 | Supported | none | Medium |
| C-04 | Absolute magnitude of /S/T/ | 2 | Contradicted | Minor | High |
| C-05 | Field versus zero field in Fig. 4A | 2 | Partially Supported | Minor | High |
| C-06 | Two-carrier functional form | 2 | Partially Supported | Minor | High |
| C-07 | Two distinct terms inferred | 2 | Unsupported | Major | Medium |
| C-08 | Residual MTEP and Nernst resemblance | 2 | Partially Supported | Minor | Medium |
| C-09 | Symmetrisation of the data | 1 | Supported | none | Medium |
| D-01 | Boltzmann cannot capture S(H) | 2 | Partially Supported | Major | Medium |
| D-02 | Order-of-magnitude longer mean free path needed | 2 | Unsupported | Minor | Medium |
| D-03 | No T-dependent sign change possible | 2 | Unsupported | Minor | Medium |
| E-01 | Large contribution consistent with SC order above Tc | 2 | Partially Supported | Major | Medium |
| E-02 | Vortex formula reproduces 10 K data with factor 8–10 | 2 | Partially Supported | Minor | High |
| E-03 | Mixed-state response reproduces the data | 2 | Partially Supported | Major | Medium |
| E-04 | Precedent for the scaling factor | 2 | Cannot Evaluate | Minor | Low |
| E-05 | Negative slope requires short-lived pairs | 2 | Partially Supported | Major | High |
| E-06 | Attribution across the doping series | 2 | Partially Supported | Major | Medium |
| E-07 | Window of 2 to 40 times Tc | 2 | Partially Supported | Major | Medium |
| E-08 | Thermopower as a diagnostic | 2 | Partially Supported | Minor | Medium |
| F-01 | Two sectors with distinct particle-hole symmetry | 3 | Partially Supported | Major | Medium |
| F-02 | Symmetry requirement for S(0) and Hall | 1 | Supported | none | High |
| F-03 | Model reconciles S(0) with anomalous MTEP | 3 | Partially Supported | Major | Medium |
| F-04 | Linear MR from the CDL | 2 | Partially Supported | Minor | Medium |
| F-05 | Field-dependent thermopower from a compensated sector | 3 | Unsupported | Major | Medium |
| F-06 | CDL governs anomalous MR and MTEP | 3 | Partially Supported | Major | Medium |
| F-07 | Nodal quasiparticles are particle-hole symmetric | 1 | Supported | none | Medium |
| F-08 | Resonant scattering gives τ ∝ 1//ε/ | 2 | Unsupported | Minor | Medium |
| F-09 | FL islands in a paired background | 3 | Unsupported | Major | Medium |
| F-10 | Model may account for all transport data | 3 | Unsupported | Major | High |
| F-11 | Pairing survives far above Tc in Hubbard calculations | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Georges, doi:10.1103/PhysRevResearch.3.043132 | full_text | confirmed |
| C-002 | Müller, doi:10.1103/PhysRevB.78.115406 | full_text | confirmed |
| C-003 | Castro Neto et al., doi:10.1103/RevModPhys.81.109 | full_text | confirmed |
| C-004 | Alekseev et al., doi:10.1103/PhysRevLett.114.156601 | full_text | confirmed |
| C-005 | Tromp et al., doi:10.1038/s41563-023-01497-1 | full_text | confirmed |
| C-006 | Grissonnanche et al., doi:10.1038/s41586-021-03697-8 | full_text | confirmed |
| C-007 | Wang, doi:10.1103/PhysRevB.73.024510 | full_text | confirmed |
| C-008 | Berben et al., arXiv:2203.04867 | full_text | confirmed |
| C-009 | Kondo et al., doi:10.1103/PhysRevB.72.024533 | abstract | confirmed |
| C-010 | Kondo et al., doi:10.1103/PhysRevB.74.224511 | abstract | confirmed |
| C-011 | Ri et al., doi:10.1103/PhysRevB.47.12312 | abstract | confirmed |
| C-012 | Berben et al., doi:10.1103/PhysRevMaterials.6.044804 | abstract | confirmed |
| C-014 | Ayres et al., doi:10.1038/s41586-021-03622-z | full_text | confirmed |
| C-015 | Putzke et al., doi:10.1038/s41567-021-01197-0 | full_text | confirmed |
| C-016 | Danilov et al., doi:10.1038/s41535-022-00454-6 | full_text | confirmed |
| C-017 | Arsenijević et al., doi:10.1103/PhysRevLett.116.087202 | full_text | confirmed |
| C-018 | Cyr-Choinière et al., doi:10.1038/nature07931 | metadata | unverified |

## Appendix C: Limits of this review

- Refs. [45], [53], [60], [44] were read only as abstracts; publisher pages refused access and no open copy was reachable. Refs. [36], [37], [46], [52] and [63] were downloaded or looked up but not used for a verdict. Refs. [41], [55], [59], [72] were not read.
- Sources marked as read on arXiv were not compared with their published versions.
- No raw data are available; values come from the figures' vector paths.
- The tight-binding check uses generic parameters, not those of Ref. [45].
- The symmetry argument holds for an exactly particle-hole-symmetric sector with an in-plane mirror or isotropy. With imperfect compensation the response is not zero and can grow strongly with field; its size for the CDL is unknown. The two-carrier check is this review's own illustration, not the paper's model.
