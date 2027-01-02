# Review of "High and Magnetic-field-dependent Surface Carriers Mobility in 3D Topological Insulators without Bulk States"

| | |
|---|---|
| Paper | arXiv:2511.07992v1 |
| Notices on the paper | none found on the arXiv listing; a journal version is listed (Appl. Phys. Lett. 127, 193103) and was not opened |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetotransport of Sn-doped Bi1.1Sb0.9Te2S crystals and a 200 nm flake and argues for a record surface mobility near 20,000 cm2/Vs that falls with magnetic field because of a Zeeman effect. The measurements of nonlinear magnetoresistance and Hall effect in bulk-insulating samples stand, as does the finding that a two-carrier model with constant parameters cannot follow them from 0 to 5 T. The record, the need for a field-dependent mobility, its Zeeman origin and the role of absent bulk carriers are not established. The most important reason is that the step from "two carriers fail" to "mobility depends on field" skips the ordinary alternative: refits of the paper's own 60 K curves with three constant-mobility carriers describe them better overall than the proposed model, though not exactly.

**In plain language.** The researchers measured how the electrical resistance of a special material changes in a magnetic field. Their simplest model did not fit, and they concluded that electrons move unusually easily and that the magnetic field itself slows them. A slightly richer ordinary model explains the same curves without that new effect. The measurements are useful, but the headline conclusions go further than they allow.

## 2. What the paper establishes

- A change from activated bulk conduction to metallic behaviour on cooling, earlier in the thinner sample (A-01), with the stated Hall signs (A-04).
- Two constant-mobility carriers fit only limited field windows (B-02); in the 0-1 T window at 60 K one component has a fitted mobility near 20,000 cm2/Vs (B-04).
- The low-mobility density rises above 100 K (B-07), and the five-parameter model reduces the temperature variation of n1 (D-08).
- Done well: both field signs with symmetrization; samples spanning 200 nm to 70 um; fit windows shown openly with their misfit; the text states that two-carrier values are rough and that the n1(T) dependence is unexplained.

## 3. Main problems

### 3.1 Critical

#### I-1: A field-dependent mobility is not required by the data (D-01, C-06, D-02)

The argument is that a two-carrier model fails (B-02) and that no three-carrier fit works (C-06). No three-carrier fit is shown. Fitting Eq. (1) to curves digitized from Fig. 2d,f gives these rms residuals (rho_xx in Ohm; rho_xy/B in Ohm/T):

| Model at 60 K | 0-4.9 T | 0.4-4.9 T |
|---|---|---|
| Paper, 4-parameter (red curve) | 108; 54 | 110; 51 |
| Paper, 5-parameter field-dependent (Fig. 4) | 64; 35 | 69; 13 |
| 3 constant carriers, fitted over 0-4.9 T | 31; 22 | 19; 21 |
| 3 constant carriers, fitted over 0.4-4.9 T | 41; 57 | 14; 18 |

The full-range set is (1.3e10 cm^-2, 29,250 cm2/Vs), (2.1e11, 5050), (8.0e12, 294). The reading error is about 7 Ohm and 5 Ohm/T, and every model keeps systematic residuals above it. Three carriers are not better everywhere: below 0.4 T the five-parameter curve follows rho_xx more closely. The five-parameter rho_xx saturates near 2.19 kOhm while the data rise to 2.35 kOhm at 5 T, so its advantage is over the four-parameter fit, not over other multi-carrier descriptions. This would be overturned if fits to the raw data showed three constant carriers doing clearly worse than the five-parameter model.

![60 K data with the paper's fits and a three-carrier fit](figures/refit_60K.png)

*What to look at: in rho_xx the red curve leaves the data above 3 T and the blue curve does not; at low field the red curve is closer. Data digitized from Fig. 2d,f of Pugachev et al., arXiv:2511.07992v1 (CC0); curves computed by this review.*

#### I-2: The record mobility is not established (E-01, C-04)

About 20,000 is the 0-1 T two-carrier value at 60 K for the flake (17,800 at 50 K for the 3.2 um crystal). The paper says this model gives only rough estimates, and its preferred model gives about 6500, after which "high mobility values are no longer required". Three-carrier fits of the same data put the fastest component between 11,000 and 29,000. It is a minority fit component not shown to be Dirac surface states. The benchmark is also understated: ref. 7 reports more than 16,000 [C-002], not "slightly over 10,000" (E-05), and ref. 41 reports 45,000 from a crude estimate [C-010]. Gate or oscillation measurements fixing the density and mobility of a surface channel would settle it.

#### I-3: The Zeeman origin needs implausible g-factors (D-03, D-04)

alpha = g muB / E_F. The fitted 0.58 per tesla at 60 K needs g near 200 even for E_F = 20 meV, and near 1200 for the 120 meV reported for this material [C-001]. Measured surface values in related compounds are 18, -6 and about 2 [C-004, C-005]; values up to 76 have been inferred [C-005]. The statement that high g-factors make this possible has no number or reference. Putting the field dependence on the other carrier fits as well with alpha ten times smaller. The conclusion words this cautiously ("One could explain..."), but no test specific to a Zeeman origin is offered. An independently measured g near the required value, or an alpha that follows the perpendicular field and Fermi level as predicted, would change this.

#### I-4: No evidence isolates the absence of bulk carriers as the cause (E-02)

All samples are bulk-insulating; there is no bulk-conducting control. Temperature is the only handle, and on cooling below 60 K, where bulk carriers are further frozen out, the fitted flake mobility falls from 19,500 to about 5700. The paper words this as a suggestion; it remains an untested one. The source cited for bulk screening raising surface mobility [C-008] is about bulk resistivity.

### 3.2 Major

#### I-5: Numbers in the text disagree with the figures (B-05, B-06)

"Exceeding 20,000 cm2/Vs below 50 K" is not in Fig. 3b or Fig. S6b. "5-8 times lower" at high field is 3.5 in Fig. 3b, and below 25 K the high-field window gives the higher mobility. The Fig. 3 high-field parameters at 60 K give rho_xx(0) = 1.57 kOhm, while the corresponding curve in Fig. 2d starts at 2.00; that curve needs mu1 near 2800, not 5500. One of the two figures is wrong.

#### I-6: Bulk and flake agreement, and the carrier assignment, are overstated (B-08, B-09, C-01, C-04)

The peak high mobility agrees between the 3.2 um crystal and the flake, but at 2 K their densities and mobilities differ by factors of about 2 to 7. The 70 um crystal has differently shaped Hall curves and no fit. At least two conduction channels are shown; that both are surface-related is not. The four-parameter n2 of about 8e12 cm^-2 would put Dirac states above the conduction-band edge; the five-parameter 3.5e12 split over two faces would not (estimate in C-01).

#### I-7: The oscillation comparison does not corroborate (E-04)

Oscillations in the cited material start near 5 T, not 10 T [C-001, C-006], and an onset field measures quantum mobility, not transport mobility.

#### I-8: The call to revise surface mobilities is too strong (E-08)

What is supported is narrower: fitted mobilities in these samples depend on the field window and model, and that should be tested.

## 4. Minor and cosmetic points

- A-02: "only surface conductivity" and the phonon origin are untested.
- A-03: the Dirac point is not central in the gap (about 330-350 meV).
- B-01: rho_xy/B at 1 T is about 340, not 400 Ohm/T.
- B-03: Eq. (2) is a product as printed and lacks B_r.
- B-10: the 70 um Hall coefficient does not peak at zero field; its rho_xx differs between Fig. 1c and Fig. S5d.
- C-02, C-03: equivalence of faces and the quantum-well assignment are asserted.
- C-05: a small zero-field cusp remains at 60 and 100 K.
- D-05, D-07: alpha spans about 1600-5800; Fig. 4d and Fig. S7b give different five-parameter values.
- D-06: no uncertainties are given for the five-parameter values that are called more physical.
- D-09, D-10: no quantized Hall effect is observed, and its link to n1(T) is speculation.
- E-03, E-05: surface-bulk scattering is inferred without a comparison; ref. 7 reports more than 16,000, not about 10,000.
- E-06, E-07, E-09, E-10, E-11: several cited statements are not what the sources show; ref. 47 did use a two-band analysis.
- Wording and labels (methods Topics 3 and 4): fit colours named the wrong way round on p.3; appendix figures numbered S5-S8 but cited as S1-S4; "Fig. 1c" for Fig. 3c; sigma_z in the kinetic term of the Hamiltonian; sign and dimension slips in App. C. At 250 K the sign change in the 3.2 um crystal needs carriers of both signs, which the fits do not state.

## 6. References

Refs. 25, 49, 28, 44 and 41 support their use wholly or in part. Ref. 7 contradicts the figure it is cited for; ref. 47's abstract contradicts the statement about its analysis; ref. 18 does not support the screening statement; refs. 39 and 40 do not support the inference of a mobility drop. Ref. 8 could not be judged from its abstract.

## 7. Methods

Sound: symmetrized Hall-bar measurements, low current density, a wide thickness range, windowed fits shown with their failures, and formulas that match their theoretical source. Gaps: no uncertainties or weights; no shown model comparison; one device per thickness; no gate, tilt or oscillation data; no raw data or code; figures that disagree with each other.

## 8. What would settle the open questions

1. **(Smallest set for the Critical findings.)** Release raw rho_xx(B), rho_xy(B); fit two, three and five parameters and a mobility spectrum with the same weights, showing residuals and covariances.
2. **(Same set.)** Tilted-field and gate-dependent measurements: a Zeeman term and an extra carrier predict different dependences; also a g-factor measured independently.
3. Quantum oscillations on the same devices to count surface carriers.
4. A series with and without bulk carriers at the Fermi level, analysed identically.
5. Regenerate Figs. 3, 4 and S7 from one analysis and reconcile them with the text.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: record-high surface mobility | not established |
| A-01: bulk-to-surface transition | established |
| E-02: absent bulk carriers as key ingredient | not established |
| C-01: at least two surface-related species | established in part |
| D-01: mobility must drop with field | contradicted |
| D-02: Zeeman plus anomalous Hall model fits much better | established in part |
| D-03: the field dependence is a Zeeman effect | not established |
| E-08: data call for revising surface mobility | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Transition to surface-dominated transport | 1 | Supported |  | Medium |
| A-02 | Low-temperature conduction mechanism | 1 | Partially Supported | Minor | Medium |
| A-03 | Band gap and Dirac point position | 1 | Partially Supported | Minor | Medium |
| A-04 | Sign of the Hall effect | 1 | Supported |  | High |
| B-01 | Low-field Hall coefficient drop | 1 | Partially Supported | Minor | High |
| B-02 | Two-carrier fit fails over the full range | 1 | Supported |  | Medium |
| B-03 | Fit functional | 1 | Partially Supported | Minor | High |
| B-04 | Low-field mobility near 20000 | 2 | Supported |  | Medium |
| B-05 | High-field mobility 5 to 8 times lower | 2 | Partially Supported | Major | High |
| B-06 | Mobility rises on cooling above 20000 | 2 | Contradicted | Major | High |
| B-07 | Low-mobility density grows above 100 K | 1 | Supported |  | High |
| B-08 | Bulk crystal gives quantitatively similar results | 2 | Contradicted | Major | High |
| B-09 | Similarity identifies surface nature | 2 | Partially Supported | Major | Medium |
| B-10 | Bulk Hall coefficient resembles flake | 1 | Contradicted | Minor | High |
| C-01 | Two surface-related carrier species | 2 | Partially Supported | Major | Medium |
| C-02 | Top and bottom surfaces ruled out | 2 | Unsupported | Minor | Medium |
| C-03 | Quantum-well states | 2 | Unsupported | Minor | Medium |
| C-04 | High-mobility carriers are topological surface states | 2 | Unsupported | Major | Medium |
| C-05 | Weak antilocalization ruled out | 1 | Partially Supported | Minor | Medium |
| C-06 | Three carriers cannot describe the data | 2 | Contradicted | Major | Medium |
| D-01 | Mobility must drop with field | 3 | Contradicted | Critical | Medium |
| D-02 | Zeeman and anomalous Hall model fits much better | 2 | Partially Supported | Major | Medium |
| D-03 | Field dependence attributed to the Zeeman term | 3 | Unsupported | Critical | Medium |
| D-04 | High g-factors make it possible | 2 | Unsupported | Major | Medium |
| D-05 | Range of alpha | 1 | Contradicted | Minor | High |
| D-06 | Five-parameter values are more physical | 2 | Partially Supported | Minor | Medium |
| D-07 | Peak mobility in the five-parameter model | 2 | Partially Supported | Minor | High |
| D-08 | Weaker density variation | 1 | Supported |  | High |
| D-09 | Quantum anomalous Hall effect | 3 | Unsupported | Minor | Medium |
| D-10 | QAHE explains the density anomaly | 3 | Unsupported | Minor | Medium |
| E-01 | Record-high surface mobility | 3 | Unsupported | Critical | Medium |
| E-02 | Absence of bulk carriers enables high mobility | 2 | Unsupported | Critical | Medium |
| E-03 | Surface-bulk scattering is important | 2 | Unsupported | Minor | Medium |
| E-04 | SdH onset supports low high-field mobility | 2 | Unsupported | Major | High |
| E-05 | Previous surface-mobility record | 2 | Contradicted | Minor | High |
| E-06 | Bulk screening raises surface mobility | 1 | Unsupported | Minor | Medium |
| E-07 | Linear magnetoresistance implies mobility drop | 2 | Unsupported | Minor | Medium |
| E-08 | Data call for revising surface mobility | 2 | Partially Supported | Major | Medium |
| E-09 | Similar effects in other materials | 2 | Partially Supported | Minor | Medium |
| E-10 | Earlier steep magnetoresistance in this material | 1 | Partially Supported | Minor | Medium |
| E-11 | Earlier Hall nonlinearity without multi-carrier analysis | 1 | Contradicted | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kushwaha et al., Sn-doped Bi1.1Sb0.9Te2S bulk crystal topological insulator with excellent properties, Nature Communications 7, 11456 (2016) | full_text | confirmed |
| C-002 | Koirala et al., Record surface state mobility and quantum Hall effect in topological insulator thin films via interface engineering, Nano Letters 15, 8245 (2015) | full_text | confirmed |
| C-003 | Chiba, Takahashi, Bauer, Magnetic-proximity-induced magnetoresistance on topological insulators, Phys. Rev. B 95, 094428 (2017) | full_text | confirmed |
| C-004 | Fu et al., Observation of Zeeman effect in topological surface state with distinct material dependence, Nature Communications 7, 10829 (2016) | full_text | confirmed |
| C-005 | Xiong et al., High-field Shubnikov-de Haas oscillations in the topological insulator Bi2Te2Se, Phys. Rev. B 86, 045314 (2012) | full_text | confirmed |
| C-006 | Wu et al., Oscillating planar Hall response in bulk crystal of topological insulator Sn doped Bi1.1Sb0.9Te2S, Appl. Phys. Lett. 113 (2018), 10.1063/1.5031906 | full_text | confirmed |
| C-007 | Misawa et al., Dual-gate control of the surface carriers of the highly-bulk-resistive topological insulator Sn0.02Bi1.08Sb0.9Te2S, J. Phys.: Condens. Matter 32, 405704 (2020) | abstract | confirmed |
| C-008 | Skinner, Chen, Shklovskii, Why is the bulk resistivity of topological insulators so small?, Phys. Rev. Lett. 109, 176801 (2012) | full_text | confirmed |
| C-009 | Stepina et al., Indication for an anomalous magnetoresistance mechanism in (Bi,Sb)2(Te,Se)3 three-dimensional topological insulator thin films, Phys. Rev. B 108, 115401 (2023) | full_text | confirmed |
| C-010 | Shrestha et al., Extremely large nonsaturating magnetoresistance and ultrahigh mobility due to topological surface states in the metallic Bi2Te3 topological insulator, Phys. Rev. B 95, 195113 (2017) | full_text | confirmed |
| C-011 | Taylor et al., Magnetotransport properties of ternary tetradymite films with high mobility, Materials Today Physics 46, 101486 (2024) | abstract | confirmed |
| C-012 | Assaf et al., Linear magnetoresistance in topological insulator thin films: quantum phase coherence effects at high temperatures, Appl. Phys. Lett. 102, 012102 (2013) | full_text | confirmed |
| C-013 | Wang et al., Linear magnetoresistance versus weak antilocalization effects in Bi2Te3, Nano Research 8, 2963 (2015) | full_text | confirmed |
| C-014 | Butch et al., Strong surface scattering in ultrahigh-mobility Bi2Se3 topological insulator crystals, Phys. Rev. B 81, 241301 (2010) | full_text | confirmed |
| C-015 | Chen et al., Tunable surface conductivity in Bi2Se3 revealed in diffusive electron transport, Phys. Rev. B 83, 241304 (2011) | full_text | confirmed |
| C-016 | Gudac et al., Unconventional temperature evolution of quantum oscillations in Sn-doped Bi1.1Sb0.9Te2S topological insulator, Appl. Phys. Lett. 126, 203102 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- The refits use curves digitized from plotted figures at one temperature and one device, 0 to 4.9 T, with this review's own weights. Raw data were not available, and readings below 0.4 T are the least certain.
- Plot readings carry about ±3% (axis) and, on logarithmic axes, ±10% uncertainty.
- The journal version was not opened; it may differ from arXiv v1.
- Refs. 8, 33 and 47 were read as abstracts only. Refs. 42, 50 and most background references were checked for their record at most. Records of refs. 5, 32 and 37 were not checked.
- Published versions of several sources were not opened; preprints were read.
- The g-factor comparison uses related compounds; no value for Sn-BSTS was found, and the search was not exhaustive.
- The arXiv abstract page was read through a fetching sub-agent that paraphrased the abstract.
