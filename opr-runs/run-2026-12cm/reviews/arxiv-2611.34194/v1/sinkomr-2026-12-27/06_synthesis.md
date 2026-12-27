# Review of "Length-scales and fractal scaling in dairy gels: comparisons of the insights from ultra-small angle neutron scattering and rheology"

| | |
|---|---|
| Paper | arXiv:2611.34194v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows rennet and acid gelation of reconstituted skim milk with in-situ USANS and oscillatory rheology, fits a mass-fractal model to the final scattering curves, and derives fractal dimensions from concentration scaling of the moduli. The data show that a power-law structure grows at low q in both gels, that the acid gels are stiffer and yield at smaller strain, and that the moduli rise steeply with concentration. The main quantitative conclusions are less secure. The claim that structural equilibration is faster than gelation is contradicted by the paper's own time series. The USANS dimension near 2.5 depends on an unreported size width (and the two plotted fits do not follow from the shared parameters stated), the rheological dimension rests on moduli that are still changing, and the inference of a second, larger fractal level does not follow from comparing two differently defined lengths.

**In plain language.** The study watched milk turn into gel with neutrons and with a machine that measures stiffness. Both show a gel network forming. The paper says the internal structure settles before the gel sets, but its own measurements show the structure still changing hours later. The numbers describing the structure are less certain than quoted.

## 2. What the paper establishes

- A wide USANS window (A-01) and a reconstituted milk without visible aggregation (A-02).
- Growth of a fractal-like network at low q in both gels (B-02), measured in situ on absolute scale with the smearing applied to the model; a sol baseline is measured and R is taken from it.
- A mass-fractal (Teixeira) form follows the low-q scattering of the latest curves of both gels (C-01).
- Similar, approximate dimensions from scattering and rheology (F-03), though not agreement closer than about 0.3.
- A rennet-gel critical point near 65 min by the three-frequency criterion (D-01).
- Weak power-law frequency dependence well described by a modified weak-gel model (E-01).
- Higher moduli and earlier yield for acid gels, with a strain overshoot seen only for the rennet gel (E-03, E-04).
- A longer low-q reach than the earlier USAXS study cited (F-07).

## 3. Main problems

### 3.1 Critical

#### I-1: USANS equilibration is not shown to precede gelation; the data indicate the reverse (B-04)

The abstract states that structural equilibration seen by USANS is faster than the rheological gel time for both gels. The only gel time reported is 65 min (10 % rennet gel). The first rennet USANS window is 1-2 h, later than that, and the low-q intensity is still rising afterwards: at 1e-4 Å^-1 about 4500 (1-2 h), 6500 (3-4 h) and 9300 cm^-1 (> 7 h). The acid curve at > 22 h lies well above the one at 17-19 h. No acid gel time is given in the material supplied. The text itself puts stabilisation at about 4 h (Sec. 3.2.2.2) and full establishment of the USANS value at 240 min (Sec. 3.2.1). Resolution: scattering with time windows shorter than the gel time, continued to a stationary curve, and the acid gel time.

![Rennet-gel USANS curves at successive times; the > 7 h curve lies above the 3-4 h curve at low q](figures/fig3B_rennet_usans.png)

*Look at the low-q end: the magenta > 7 h points sit above all earlier windows. From Fig. 3B of Ramya et al., arXiv:2611.34194v1; cropped.*

### 3.2 Major

#### I-2: The USANS fractal dimension and its uncertainty depend on unreported fit assumptions (A-04, C-02)

D_F = 2.503 ± 0.011 and 2.480 ± 0.009 come from fits whose size-distribution width is not reported; Table 3 says R and the width are those of the sol fit. With shared parameters, the two model curves would coincide to within 1 % at q ≥ 1e-3 Å^-1, but the plotted acid and rennet fits differ there by factors of 1.65 (1e-3), 1.15 (4e-3) and 1.24 (1e-2). Reproducing them needs different widths (σ of ln r about 0.42 and 0.34, R as median) and scale factors in a ratio of about 1.5; the sol-fit inset shows about 0.53. Refits of the digitized points over q < 2e-3 Å^-1 with σ from 0.38 to 0.53 give D_F from 2.53 to 2.40 (acid) and 2.40 to 2.24 (rennet); over the full range the spread is larger and the fits worse. The paper's slope rule does not settle it: depending on the window, the I_slit slopes give 2.2 to 2.5. The rennet fit also misses the high-q data by up to a factor of about 2.4. This is the reviewer's reconstruction of the model, unweighted. Resolution: full parameter tables including scale and background, residuals and a sensitivity analysis.

#### I-3: RLCA assignment and constancy of D_F are not shown (C-03, C-04)

D_F = 2.5 is well above the usual reaction-limited value near 2.05-2.1 [C-007], and D_F is reported only for the final curves, so neither RLCA kinetics nor the absence of restructuring follows.

#### I-4: The multi-stage dimension argument uses an invalid point and misreports the comparison study (D-04, D-05, D-09)

d_f = 2 at the single-frequency crossover follows from tan δ = 1 by construction; Eq. 6 needs a critical gel. The gel does keep evolving after the gel point (Fig. 5B), but the sequence of dimensions does not show distinct structural stages. The statement that fractal scaling stays the same across gel and post-gel states is contradicted by the cited study, which reports d_f rising from 2.0 to 2.2 before rearrangement stops [C-001].

#### I-5: Gels are compared at one clock time, so the scaling exponents mix concentration with kinetics (F-01, F-05)

Moduli are compared at 3 h although gel times change strongly with concentration: from the Fig. 6B inset, the reduced time (t - ts)/τ at 3 h runs from about 5 (7.5 %) to about 180 (30 %). G' is still rising (Fig. 5B), and acid-gel pH was not measured. The frequency-sweep, amplitude-sweep and G0 moduli give the same exponents, but all were taken at the same clock time. The Wu-Morbidelli algebra reproduces for rennet gels, but the d_f it gives, and the floc-level reading of it, inherit this problem. Resolution: moduli at matched state.

#### I-6: The second length scale is weaker than stated (F-04)

The floc lengths from Eq. 10 (about 4.6 µm rennet, 2.4 µm acid at φ = 0.109) are compared with Teixeira's cutoff ξ (0.8-1.0 µm), but for that correlation function the radius of gyration is about 2.1 ξ, and Eq. 10 has an unfixed prefactor. The paper's Sec. 6 concedes that other choices of unit give ξ_floc close to ξ_USANS; the abstract and Sec. 5.2 do not carry that condition. The inference that elastic units differ from the density fluctuations does not follow; a two-level hierarchy remains a hypothesis (F-09).

#### I-7: Statements in the conclusions that the results do not carry (G-01, G-03)

No USANS curve exists at 30 min and no USANS fit gives D_F = 2.3. The mechanical contrast (rennet weak and ductile, acid strong and brittle) is measured; its link to the separation of correlation lengths is not.

## 4. Minor and cosmetic points

- A-03: The evidence is in supplementary material that was not supplied.
- B-01: Gel curves superpose with one another, but sit below the sol curve between about 2e-3 and 7e-3 Å^-1.
- B-03: The first time windows differ (1-2 h enzyme, 2-4 h acid), so the onset cannot be compared directly.
- C-05: The quoted errors make the difference about 4 standard errors, not within them; the errors omit model uncertainty.
- C-06: A 19 % difference in one fitted cutoff length, from one gel each, does not measure pore size.
- D-02: The arithmetic is right, but the value is model-dependent and does not by itself indicate RLCA.
- D-03: Both panels put the 6.28 rad/s crossover near 17-20 min.
- D-06: Curves from 7.5 to 30 % collapse; the 3.4 % data do not.
- D-10: Moduli at the same frequency and strain differ by factors of about 1.4 to 4 between the frequency and amplitude sweeps at most concentrations (Fig. 9A, 9B), so the gels were not stationary; the exponents still agree.
- D-07: For enzyme gels the plotted ts runs from about -50 to 1100 s.
- D-08: A power law fits φ ≥ 0.082; the two lowest points have very large errors and do not follow it.
- E-02: Bauland et al. report about 2.2, against 2.38 here.
- E-05: The acid trends and the enzyme stress follow broadly; the enzyme critical strain is not monotonic.
- E-06: No pH was measured; the explanation is plausible but not shown.
- F-02: The two values differ by about 1.2 combined standard errors.
- F-06: The analysis is only in the missing supplementary material.
- F-08: No test of this explanation is offered; the systems and gelation histories also differ.
- F-09: The two-level hierarchy is a hypothesis; keep it worded as one.
- G-02: The structural half of the kinetic contrast rests on unequal time windows and one gel of each type.
- Cosmetic: two tables numbered 3 and two equations numbered 7; Figs. 10 and 11 cited as 9 and 10; reference 55 cited where Bauland et al. (58) is meant; SLD units printed as Å^2; Eq. 4 prints qR^D for (qR)^D; rheology is cited as Sec. 2.2 (it is 2.3); φ = 0.101 on p. 41 against 0.109 in the table; the USANS range is given as 60 nm-15 µm, 10 nm-10 µm and up to 3 µm.
- Q-11: the stated rennet dose (600 µl of 200 U/ml per 40 g) looks high for a 65 min gel time (reviewer's recollection of cheesemaking practice, unverified); please confirm it.

## 6. References

Bauland et al. [58] supports the two-step ageing picture but not the statement that the fractal scaling is unchanged after gelation, and its mature d_f is 2.2. Shih et al., Wu and Morbidelli, Mellema et al. and van Heijkamp et al. support their use as far as their abstracts show. Callaghan-Patrachar et al. (abstract only) could not be judged on RLCA. Bouthier and Gibaud model data measured elsewhere, which the text words as that paper's own gel study. Muthukumar and Yang et al. could not be read.

## 7. Methods

Sound: in-situ absolute-scale USANS, model smearing, a sol baseline, strain-sweep confirmation of linearity, a wide concentration range and three modulus definitions. Gaps: unreported fit parameters, no replicates or data statement, supplementary material absent from the preprint, gels compared at different ages, ageing during sweeps and unmeasured pH.

## 8. What would settle the open questions

1. Smallest set for the Critical finding: time-resolved scattering with windows shorter than the gel time, run to a stationary curve, with gel times for both coagulants.
2. All USANS fit parameters, residuals and the sensitivity of D_F to the size width.
3. Moduli at matched reduced time or plateau, with pH logged, then refit of the exponents.
4. A common size definition for ξ, or lower-q scattering or imaging, to test for a second length.
5. Replicates, the supplementary material and the curve data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: Structural equilibration shorter than gel time | contradicted |
| C-01: Fractal model describes the low-q scattering of the latest curves | established |
| C-02: Fitted fractal dimensions near 2.5 | established in part |
| F-03: Similar fractal dimensions from both techniques | established |
| F-04: Rheology flocs larger than USANS correlation length | established in part |
| F-05: Rheology relates floc elasticity to bulk moduli | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | USANS length-scale window | 1 | Supported | none | High |
| A-02 | No aggregation in the reconstituted milk | 1 | Supported | none | High |
| A-03 | Hard-sphere structure factor is the appropriate one | 1 | Cannot Evaluate | Minor | High |
| A-04 | Sol-state size parameters carried into gel fits | 1 | Partially Supported | Major | Medium |
| B-01 | High-q superposition at all times | 1 | Partially Supported | Minor | High |
| B-02 | Growth of a fractal-like structure at low q | 1 | Supported | none | High |
| B-03 | Enzymatic coagulation evolves faster | 1 | Partially Supported | Minor | Medium |
| B-04 | Structural equilibration shorter than gel time | 2 | Contradicted | Critical | High |
| C-01 | Fractal model describes the low-q scattering | 1 | Supported | none | Medium |
| C-02 | Fitted fractal dimensions near 2.5 | 2 | Partially Supported | Major | Medium |
| C-03 | RLCA-like kinetics from D_F > 2 | 2 | Unsupported | Major | Medium |
| C-04 | D_F constant from early to late times | 2 | Unsupported | Major | High |
| C-05 | ξ about 1 µm, acid slightly larger | 1 | Partially Supported | Minor | Medium |
| C-06 | Acid gel has bigger clusters and pores | 2 | Unsupported | Minor | Medium |
| D-01 | Critical gel point at about 65 min | 1 | Supported | none | Medium |
| D-02 | d_f = 2.35 at the gel point | 2 | Partially Supported | Minor | Medium |
| D-03 | Crossover at about 30 min | 1 | Contradicted | Minor | High |
| D-04 | d_f = 2 at the crossover | 2 | Unsupported | Major | High |
| D-05 | Multi-stage gelation from the sequence of d_f | 2 | Partially Supported | Major | Medium |
| D-06 | Master curve in reduced time | 2 | Partially Supported | Minor | High |
| D-07 | Shift time independent of concentration | 2 | Contradicted | Minor | High |
| D-08 | Power law for the characteristic time | 2 | Partially Supported | Minor | Medium |
| D-09 | Scaling unchanged after gelation, citing Bauland | 2 | Contradicted | Major | High |
| D-10 | Sweeps not perturbed by ageing | 1 | Contradicted | Minor | High |
| E-01 | Weak-gel model describes the frequency dependence | 1 | Supported | none | High |
| E-02 | Muthukumar d_f of mature gels matches Bauland | 1 | Partially Supported | Minor | High |
| E-03 | Acid gels stiffer and yield earlier | 1 | Supported | none | Medium |
| E-04 | Strain overshoot only in enzyme gels | 1 | Supported | none | Medium |
| E-05 | Power laws in volume fraction | 1 | Partially Supported | Minor | High |
| E-06 | 15 % acid decrease due to low acid | 1 | Unsupported | Minor | Low |
| F-01 | Wu-Morbidelli floc dimensions | 2 | Partially Supported | Major | Medium |
| F-02 | Enzyme gels closer to weak-link | 2 | Unsupported | Minor | Medium |
| F-03 | Similar fractal dimensions from both techniques | 2 | Supported | none | Medium |
| F-04 | Rheology flocs larger than USANS correlation length | 2 | Partially Supported | Major | Medium |
| F-05 | Rheology relates floc elasticity to bulk moduli | 2 | Partially Supported | Major | Medium |
| F-06 | Mellema category IV structure | 2 | Cannot Evaluate | Minor | High |
| F-07 | Range a decade beyond the earlier SAXS work | 1 | Supported | none | Medium |
| F-08 | One correlation length because micelles are large | 2 | Unsupported | Minor | Low |
| F-09 | Two-level fractal hierarchy | 2 | Unsupported | Minor | Medium |
| G-01 | USANS dimension 2.3 from 30 min | 2 | Contradicted | Major | High |
| G-02 | Kinetics: enzyme fast structurally, slow in ageing | 2 | Partially Supported | Minor | Medium |
| G-03 | Ductile versus brittle linked to correlation lengths | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Bauland, G. Manna, T. Divoux, T. Gibaud, Two-step aging dynamics in enzymatic milk gels, Phys. Rev. Materials 8, L072601 (2024) | full_text | confirmed |
| C-002 | W. H. Shih et al., Scaling behavior of the elastic properties of colloidal gels, Phys. Rev. A 42, 4772 (1990) | abstract | confirmed |
| C-003 | H. Wu, M. Morbidelli, A Model Relating Structure of Colloidal Gels to Their Elastic Properties, Langmuir 17, 1030 (2001) | abstract | confirmed |
| C-004 | M. Mellema, J. H. J. van Opheusden, T. van Vliet, Categorization of rheological scaling models for particle gels applied to casein gels, J. Rheol. 46, 11 (2002) | abstract | confirmed |
| C-005 | L. F. van Heijkamp et al., Milk Gelation Studied with Small Angle Neutron Scattering Techniques and Monte Carlo Simulations, J. Phys. Chem. A 114, 2412 (2010) | abstract | confirmed |
| C-006 | N. Callaghan-Patrachar et al., USANS and SANS investigations on the coagulation of commercial bovine milk, Food Hydrocolloids 116, 106622 (2021) | abstract | confirmed |
| C-007 | M. Ghafari, M. Ranjbar, S. Rouhani, Observation of a crossover in kinetic aggregation of Palladium colloids, arXiv:1412.8052 (2014) | full_text | confirmed |
| C-008 | L.-V. Bouthier, T. Gibaud, Three length-scales colloidal gels, J. Rheol. 67, 621 (2023) | full_text | confirmed |
| C-009 | Z. Yang et al., Food Hydrocolloids 137, 108381 (2023) | metadata | unverified |
| C-010 | M. Muthukumar, Macromolecules 22, 4656 (1989) | metadata | unverified |
| C-013 | J. Trewhella et al., 2017 publication guidelines for structural modelling of small-angle scattering data from biomolecules in solution: an update, Acta Cryst. D73, 710 (2017) | abstract | confirmed |
| C-014 | H. H. Winter, F. Chambon, Analysis of Linear Viscoelasticity of a Crosslinking Polymer at the Gel Point, J. Rheol. 30, 367 (1986) | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary material (Figs. S1-S4, Sections 1, 4, 5) was not available; A-03, F-06 and the acid-rheology parts of D-07, D-08 and G-02 could not be checked.
- Muthukumar (1989) and Yang et al. (2023) were not read; several other sources only as abstracts; Bauland et al. and Bouthier and Gibaud as preprints.
- Values were read or digitized from the preprint's figures. The USANS refit reconstructs the model from the paper's description, uses unweighted points, and may differ from the SasView implementation used; it has no incoherent background in the refits.
- No raw data were available.
