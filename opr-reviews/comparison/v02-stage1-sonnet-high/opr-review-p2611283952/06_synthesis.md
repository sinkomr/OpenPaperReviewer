# Review of "Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2IrO4"

| | |
|---|---|
| Paper | arXiv:2611.28395, version v2 (Singh, Kwon, Abeykoon; 11 pages, 4 figures; supplementary material cited but not supplied) |
| Notices on the paper | none found (arXiv listing page for v2 checked on 2026-12-16; no correction, withdrawal or retraction notice shown) |
| Review | standard; 2026-12-16 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 4498b87, unmodified) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial: eight outside sources were opened and confirmed (C-001 to C-008, one at abstract level only), and five were checked by record only or not found (C-009 to C-013). Statements resting on those five are marked unverified in Section 6.

## 1. Summary

The paper combines resonant X-ray diffraction (RXD) at the Ir L3 edge, powder X-ray diffraction with Rietveld refinement, and X-ray photon correlation spectroscopy (XPCS) on Sr2IrO4 to argue that a two-dimensional (2D) XY-like and a three-dimensional (3D) magnetic component coexist near T_N of about 240 K, that octahedral distortions scale quadratically with the magnetic order parameter and inherit its 2D XY-like criticality, and that compressed-exponential XPCS decays with critical slowing down show "collective" pseudospin dynamics driven by coupling to local lattice distortions. The measurements themselves are mostly plainly shown: a (3 2 -4) intensity that vanishes near 226 K with a (1 2 0) tail to about 240 K, smooth lattice parameters with a change of slope near T_N, a power-law change of the refined rotation, and two-step, compressed-exponential speckle decays. The interpretations do not follow from them at the stated level: the exponents carry uncertainties too small to be credible and cannot choose between universality classes, the quadratic coupling is assumed in the fit, the XPCS data lack stability and dose controls and have incomplete slow decays, and no structural dynamics were measured, so the two mechanism claims are unsupported. The single most important reason is that the title's "driving" and the conclusion's "dynamically imprinting ... onto the lattice" have no measurement behind them.

**In plain language.** The authors measured how the magnetic order and the crystal structure of an iridium oxide change together near the temperature where the magnetism sets in, and how slowly the magnetic pattern rearranges. The measurements show that both the magnetic and the structural properties change near that temperature and that the magnetic pattern fluctuates on timescales of seconds to thousands of seconds. They do not show that the lattice drives or follows these fluctuations, because the lattice was only measured as a time average, and the numbers used to say which kind of magnetic ordering is present are not precise enough to decide.

## 2. What the paper establishes

- The magnetic intensity of the two reflections behaves differently with temperature (A-05, Supported): the (3 2 -4) reflection vanishes near 226 K, while a (1 2 0) tail extends to about 240 K. The narrow (Pk1) component of the (1 2 0) rocking curve has a flat width (A-12). The relation I proportional to M squared is standard (A-02).
- The lattice parameters a and c evolve continuously from 15 to 375 K (B-01), and the thermal-expansion coefficient has a minimum near T_N (B-04).
- Coupling of a magnetic and a structural order parameter through a Landau term is a sound starting point (C-01), the locking of spin canting to the octahedral rotation is established in the literature (C-02, C-005), and the refined rotation follows a power law with exponent beta of 0.186 +/- 0.022 and onset near 243 K, in the range of published order-parameter exponents (C-03, C-001, C-005). This is evidence that the refined rotation tracks the magnetic order; it does not show the quadratic law (see Section 3.2).
- The XPCS series show a two-step decay at 100 K (D-03), a fast weight that increases from Q1 to Q3 (D-04), exponents gamma between 1.3 and 2.4 (D-06), and a (3 2 -4) response that is static at 170 to 180 K and decays fully at 200 to 220 K (D-07). If the decorrelation is intrinsic, gamma above 1 excludes independent diffusion (D-09, in part).
- Methods that were done well: a dense temperature series (5 K steps) for the powder diffraction over 15 to 375 K; two reflections measured in one RXD setup; an instrumental correction applied to the widths (stated); an ISF model taken from an established precedent (C-003); a Landau argument that predicts a testable relation.

## 3. Main problems

### 3.1 Critical

**E-01 and E-02: the mechanism claims have no measurement behind them.** The abstract states that the findings "suggest" spin-orbit coupling and local distortions as the mechanism for the dynamics, and the conclusion says the paper demonstrates, "through static and time-resolved measurements", that local octahedral distortions are "dynamically imprinting critical magnetic fluctuations onto the lattice framework".

- *What is wrong.* The structural results are Rietveld averages of ground powder (Sec. IV B), not local distortions, and no pair-distribution function analysis is shown. The only time-resolved data are XPCS of the magnetic Bragg peaks (Fig. 4, Sec. IV C), which carry no information on the lattice. No quantity measured on the lattice is related to the speckle dynamics. Spin-orbit coupling is not varied. Locking of the canting to the rotation (C-005) is a static fact. The only external work on local distortions in this compound (C-007, abstract) reports them in the paramagnetic phase at room temperature, which, taken at face value, suggests a structural effect that is not tied to the magnetic order.
- *What would resolve it.* A time-resolved structural measurement on the same crystal, for example XPCS at a structural or oxygen-sensitive reflection, or a temperature-dependent local-structure analysis correlated with the magnetic speckle dynamics. Without this, the statements can only be worded as hypotheses. E-01 carries medium confidence (hedged wording; the abstract of C-007 only); E-02 carries high confidence (the claim says "time-resolved measurements" of the lattice, and there are none).

### 3.2 Major

**Quadratic scaling and the inherited 2D XY criticality (C-04, C-05, C-08, C-09).** The exponent of the rotation change (0.372 +/- 0.044, i.e. 2 beta) is compared with published order-parameter exponents (C-001, C-005), but the fit defines beta through the assumed quadratic relation, so obtaining a value does not test it. The paper's own magnetic intensity exponents are 0.50 +/- 0.12 and 0.72 +/- 0.16 for the (1 2 0) terms and 0.668 +/- 0.014 for (3 2 -4): the first is 1.0 sigma from 0.372, the second 2.1 sigma, the third 6.4 sigma, and the third is the better-determined one. The structural quantity is never plotted against the measured magnetic intensity. The c-axis fit (Fig. 3c, C-05) has an axis labelled "Delta(dc/dT) (Angstrom per K)" with values 0.83 to 1.33, which cannot be slopes of a lattice parameter; the deviation starts about 100 K above T_N; the exponent is 0.258 +/- 0.11 and discriminates nothing. Absolute rotation (8.3 to 9.2 degrees) and Ir-O1 (1.963 Angstrom) differ from the neutron values of C-005 (11.8 degrees, 1.981 Angstrom) without comment. The 2D XY reference quoted (0.26) differs from the value 0.231 in C-001. What stands: the rotation follows a power law near T_N with an exponent within the published range. What would resolve it: the structural quantity against the measured intensity of the same sample, fits with T_N fixed from RXD, and a corrected Fig. 3c.

**The 2D/3D decomposition and its exponents (A-03, A-06, A-07, A-09, A-10, A-15).** Eq. 3 has seven free parameters fitted to about 17 points (Fig. 2a). The quoted uncertainties cannot be right: T3D of 225 and 227 K, each +/- 0.03 K, differ by about 47 sigma; beta2 of the (3 2 -4) reflection is given as 0.334 +/- 0.007 from about ten points. beta1 = 0.25 +/- 0.06 is compatible with 2D XY (0.231) but equally with the 3D values, so it cannot select a class (A-10); the 3D comparison in A-08 is similarly indeterminate. The assignment of the (1 2 0) reflection to in-plane and (3 2 -4) to 3D order is cited, not argued (A-03; C-005 gives the structure but the parts read do not state it). The two components may reflect two crystal regions or an extrinsic sharp component (C-001 describes a sharp component in the critical scattering just above T_N as presumably extrinsic); the paper notes this but does not test it (A-15). The 210 K crossover is a drawn line in a data gap between 200 and 210 K, where the Pk2 width jumps from 0.35 to 0.68 degrees (A-11, A-14). C-002 reports isotropic 2D Heisenberg behaviour for the paramagnetic fluctuations, not XY (A-04). What would resolve it: fit-range scans with the full covariance, a second crystal, and an independent measurement of T_N.

**XPCS premises and controls (D-01, D-02, D-08).** The decay of the speckle pattern is attributed to equilibrium thermal fluctuations, but the paper shows no static reference, no drift or beam-heating test, no dose test and one dataset per condition. The slow time at Q1 (about 3000 s) is longer than the 1800 s record, so the decay does not complete and the fixed baseline of 1 sets the result (D-02); gamma and tau for the slow channels depend on that choice (D-08). Only the four (3 2 -4) curves show a compression that does not rest on the baseline assumption. What would resolve it: a static or low-temperature reference series, dose and beam-position tests, fits with the baseline and the contrast free, and a record long enough to include the slow decays.

**Channel assignment and critical slowing down (D-05, D-09, D-10).** The identification of the slow channel with 3D and the fast channel with 2D XY correlations rests on the Q dependence of the weights and on an unconfirmed assignment (Topic 1); the same Q-resolved data could arise from different regions or domains (A-15). C-004 shows 2D recovering before 3D in a different regime: picoseconds after photo-excitation against seconds to thousands of seconds here, about 13 orders of magnitude apart, so only the ordering carries over (D-12). The critical slowing down claim rests on four (3 2 -4) temperatures (tau of about 220, 350, 400 and 650 s at 200, 210, 215 and 220 K) and no scaling against the distance from the transition; the 3/2 value of gamma in the Cipelletti-Bouchaud argument appears in C-006 only in an early-time regime for gels (E-06). The gamma-above-1 reading of collective dynamics rests on references [47, 49, 59-63], of which only [48] (C-003) and [61] (C-006) were read; [49] was checked by record only (C-010), and [62] and [63] could not be matched to a record (C-011, C-012). What would resolve it: tau(T) over a wider temperature range with an independent T_c, repeats on a second crystal and wave-vector dependence of tau.

## 4. Minor and cosmetic points

- A-01 (Cosmetic): the abstract says "on single crystals", but the structural data are Rietveld refinements of ground powder and no pair-distribution analysis is shown; the text calls the data "total scattering".
- A-13, A-14: the width power law with nu of about 0.69 rests on about five points between 210 and 237 K and no uncertainty is given; "scale-invariant critical disorder" is not tested.
- A-16, C-07, E-03 to E-05, E-07, E-08 (Minor): hedged interpretations (strain, defects, orbital overlap, a coupling constant g, domain-wall rearrangements) with no measurement or calculation of the line shape; E-03 describes Eq. 4, a linear-response statement from SM Sec. III (not supplied), as "rigorous" without comparing it with any measured quantity.
- B-02, B-03, B-05: a small c(T) shoulder near 190 to 230 K, a bond-length step and a second dip at 210 K matching the "crossover" are visible but not tested against uncertainties; the dip (about -3e-5 per K) is similar to the scatter (about -2.3e-5 to +2e-5 per K). The c-axis anomaly is attributed to [38, 39]; the abstract of [38] reports local distortions already above T_N and does not mention the c axis.
- C-06: needs SM Fig. 5 (not supplied), so it is Cannot Evaluate.
- F-01 (Minor), F-02 (Cosmetic): the statements that the interplay "remains unexplored" and that the approach "enables" investigation across scales are general; a limited search did find no earlier XPCS on Sr2IrO4.
- Reference list problems: [13] and [40] are duplicates; [49] and [63] share one journal locator; [63] (El Shawish et al.) could not be found; the DOI for [62] resolves to a different paper; the locator for [21] is a different paper by the same first author from the one the text describes (C-009, C-013); the 2D Heisenberg result of [24] is cited for XY anisotropy.
- Ten headline claims are flagged in the registry. The extraction lists eight headline themes; the registry splits them because some themes contain two separately testable statements (theme 3 as A-06 and A-10; theme 5 as D-08 and D-09).

## 5. Concerns raised at intake

Not applicable: this is a standard review and no concerns were given.

## 6. References

Eight sources were opened and read in the sections the review needed (not every page): [25] (C-001), [24] (C-002), [48] (C-003), [50] (C-004), [18] (C-005), [61] (C-006), [37] (C-008), and the abstract of [38] (C-007).

- [25] supports XY anisotropy and an order-parameter exponent of 0.195(4) within the 2D XY h4 window, quotes 0.231 as the 2D XY value (the paper quotes 0.26), and does not decompose the order parameter into 2D and 3D terms.
- [24] reports isotropic 2D Heisenberg behaviour, and shows BKT (XY) and Ising divergences to be inconsistent with the correlation length; it does not support "driven by strong XY anisotropy".
- [48] supports the ISF model and the observation of compressed exponents in an antiferromagnet (Cr); its data have a small fast fraction and a strong temperature dependence, unlike the data here.
- [50] supports only the ordering of fast 2D and slow 3D recovery; the regime and timescales differ by about 13 orders of magnitude.
- [61] gives 3/2 in an early-time regime for gels; it does not show that gamma of about 1.5 is forced in an antiferromagnetic domain network.
- [18] supports the magnetic structure and the locking of canting to the rotation; its absolute rotation and bond length differ from the paper's values.
- [37] supports the baseline-extrapolation method as a precedent, not as a result for this compound.
- [38] (abstract only): reports local distortions in Sr2IrO4 from total scattering in the paramagnetic phase; whether its full text states a c-axis anomaly at T_N was not checked.

Unverified: [49] (C-010, record only), [63] (C-011, not found), [62] (C-012, the DOI resolves to a different paper), [21] (C-009, record only, with a likelier target at C-013). [59], [47], [51], [31], [14], [20] and [39] were not opened. The statements in the review that depend on them (D-09, E-06, A-11) are marked as resting on unverified sources, and no Critical or Contradicted verdict depends on any of them.

## 7. Methods

- RXD and Eq. 3 (Topic 1): the data are shown and informative; the decomposition is unsupported by fit-range checks or independent evidence, and the uncertainties are implausible.
- Powder diffraction (Topic 2): a dense series and smooth lattice parameters; no refinement quality factors or uncertainties; absolute values differ from neutron results; an average structure cannot test local distortions.
- Critical scaling of the structure (Topic 3): the rotation fit is sound as a power law; the coupling is assumed; Fig. 3c is mislabelled.
- XPCS (Topic 4): clear two-step decays; no stability, dose or drift controls; slow decays incomplete; baseline fixed.
- Interpretation of compressed exponents and slowing down (Topic 5): gamma above 1 is informative if the dynamics are intrinsic; the cited models apply only in part; four points do not establish slowing down.
- Consistency between techniques (Topic 6): temperatures from three environments are compared without cross-calibration.
- Statistics, replication and availability (Topic 7): one sample series, no data statement, SM not supplied.

## 8. What would settle the open questions

1. A time-resolved structural measurement on the same crystal, for example XPCS at a structural or oxygen-sensitive reflection correlated with the magnetic speckle dynamics (E-01, E-02; the smallest set that would resolve the Critical findings).
2. XPCS controls: a static reference series, beam-heating and dose tests, a second spot or crystal, and fits with the contrast and baseline free on records long enough to include the slow decays (D-01, D-02, D-08, D-10).
3. The structural quantity plotted against the measured magnetic intensity on the same sample, with T_N fixed from RXD and a fit-range scan; a corrected Fig. 3c (C-04, C-05, C-08, C-09).
4. A 2D/3D decomposition with full parameter covariance, an independent T_N and a second reflection family or crystal, plus a mosaic and resolution reference (A-03, A-06, A-07, A-09, A-10, A-15).
5. tau(T) over a wider range with scaling against the reduced temperature, and wave-vector dependence of tau (D-05, D-10).
6. Refinement quality factors, uncertainties and the model for the Rietveld results, and the data and the SM (B-02, B-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: Eq. 3 separates 2D-like and 3D-like correlations | established in part |
| A-10: beta1 is close to 2D XY | established in part |
| C-08: distortions scale quadratically with the order parameter | established in part |
| C-09: the distortion inherits the 2D XY-like criticality | established in part |
| D-05: the slow channel is 3D and the fast channel is 2D XY-like | established in part |
| D-08: all curves are compressed-exponential | established in part |
| D-09: gamma above 1 signals correlated collective dynamics | established in part |
| D-10: critical slowing down near the transition | established in part |
| E-01: spin-orbit coupling and local distortions as the mechanism | not established |
| E-02: dynamic imprinting of magnetic fluctuations on the lattice | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample and technique description | 1 | Partially Supported | Cosmetic | High |
| A-02 | Intensity proportional to M squared | 1 | Supported | none | High |
| A-03 | Sensitivity of (1 2 0) and (3 2 -4) | 2 | Partially Supported | Major | Low |
| A-04 | Quasi-2D critical fluctuations driven by XY anisotropy | 1 | Partially Supported | Minor | High |
| A-05 | Persistence of the (1 2 0) component and loss of (3 2 -4) | 1 | Supported | none | Medium |
| A-06 | Eq. 3 decouples 2D-like and 3D-like correlations (headline) | 2 | Partially Supported | Major | Medium |
| A-07 | Table I values and uncertainties | 2 | Partially Supported | Major | Medium |
| A-08 | beta2 of (1 2 0) and "3D criticality" | 2 | Partially Supported | Minor | High |
| A-09 | (3 2 -4) exponent and 3D XY | 2 | Partially Supported | Major | Medium |
| A-10 | beta1 close to 2D XY (headline) | 2 | Partially Supported | Major | Medium |
| A-11 | Crossover temperature near 210 K | 2 | Partially Supported | Minor | Medium |
| A-12 | Temperature-independent narrow Pk1 | 1 | Supported | none | Medium |
| A-13 | Power-law width as scale-invariant critical disorder | 2 | Unsupported | Minor | Medium |
| A-14 | nu approximately 0.69 | 2 | Partially Supported | Minor | Medium |
| A-15 | Two rocking-curve components from distinct correlations | 2 | Partially Supported | Major | Medium |
| A-16 | Speculation on strain, distortions or defects | 2 | Unsupported | Minor | High |
| B-01 | Continuous evolution of a and c | 1 | Supported | none | High |
| B-02 | c-axis anomaly at 200 to 240 K | 2 | Partially Supported | Minor | Medium |
| B-03 | Bond angle and bond length changes | 2 | Partially Supported | Minor | Medium |
| B-04 | Minimum of the thermal-expansion coefficient at T_N | 2 | Supported | none | Medium |
| B-05 | Second dip at 210 K matching the 3D crossover | 2 | Unsupported | Minor | Medium |
| C-01 | Landau relations for strain and order parameter | 1 | Supported | none | Medium |
| C-02 | Locking of canting and octahedral rotation | 1 | Supported | none | High |
| C-03 | Rotation fit, T_N = 243 K and beta = 0.186 | 2 | Supported | none | Medium |
| C-04 | Evidence for quadratic coupling | 2 | Partially Supported | Major | Medium |
| C-05 | Fit of Delta c_mag | 2 | Unsupported | Major | Medium |
| C-06 | Position near the ab-canted and c-collinear boundary | 2 | Cannot Evaluate | Minor | Low |
| C-07 | Mechanism of in-plane contraction and orbital overlap | 2 | Unsupported | Minor | Medium |
| C-08 | Distortions scale quadratically with the order parameter (headline) | 2 | Partially Supported | Major | Medium |
| C-09 | Distortion inherits 2D XY-like criticality (headline) | 3 | Partially Supported | Major | Medium |
| D-01 | Equilibrium thermal fluctuations drive the decorrelation | 2 | Unsupported | Major | Medium |
| D-02 | Baseline g-infinity taken as unity | 1 | Partially Supported | Major | Medium |
| D-03 | Two timescales at 100 K | 2 | Supported | none | Medium |
| D-04 | Fast weight grows from Q1 to Q3 | 2 | Supported | none | Medium |
| D-05 | Slow channel is 3D, fast channel 2D XY-like (headline) | 3 | Partially Supported | Major | Medium |
| D-06 | Gamma between 1.3 and 2.4 at 100 K | 1 | Supported | none | Medium |
| D-07 | (3 2 -4) static at 170 to 190 K, then decorrelating | 1 | Supported | none | Medium |
| D-08 | All curves compressed-exponential (headline) | 2 | Partially Supported | Major | Medium |
| D-09 | gamma above 1 signals correlated collective dynamics (headline) | 3 | Partially Supported | Major | Medium |
| D-10 | Critical slowing down near the transition (headline) | 2 | Partially Supported | Major | Medium |
| D-11 | (3 2 -4) comparable to the 3D-like (1 2 0) channel | 1 | Partially Supported | Minor | High |
| D-12 | Consistency with time-resolved RIXS | 2 | Partially Supported | Minor | High |
| E-01 | Spin-orbit coupling and local distortions as the mechanism (headline) | 3 | Unsupported | Critical | Medium |
| E-02 | Dynamic imprinting of magnetic fluctuations on the lattice (headline) | 3 | Unsupported | Critical | High |
| E-03 | Rigorous theoretical foundation from Eq. 4 | 2 | Unsupported | Minor | Medium |
| E-04 | Uncoupled limit gives gamma of 1, parallel pathways gamma below 1 | 2 | Unsupported | Minor | Medium |
| E-05 | Coupling g as microscopic mechanism for gamma above 1 | 2 | Unsupported | Minor | Medium |
| E-06 | Cipelletti-Bouchaud model forces gamma of about 1.5 | 2 | Partially Supported | Minor | Medium |
| E-07 | Spatial variation of interlayer coupling produces distinct dynamics | 2 | Unsupported | Minor | Medium |
| E-08 | Discrete domain-wall rearrangements | 2 | Unsupported | Minor | Medium |
| F-01 | Interplay "remains unexplored" | 2 | Partially Supported | Minor | Low |
| F-02 | Approach enables investigation across scales | 1 | Unsupported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vale et al., The importance of XY anisotropy in Sr2IrO4 revealed by magnetic critical scattering experiments (reference [25] of the paper), Phys. Rev. B 92, 020406(R) (2015) | full_text | confirmed |
| C-002 | Fujiyama et al., Two-dimensional Heisenberg behavior of Jeff = 1/2 isospins in the paramagnetic state of Sr2IrO4 (reference [24] of the paper), Phys. Rev. Lett. 108, 247212 (2012) | full_text | confirmed |
| C-003 | Shpyrko et al., Direct measurement of antiferromagnetic domain fluctuations (reference [48] of the paper), Nature 447, 68 (2007) | full_text | confirmed |
| C-004 | Dean et al., Ultrafast energy and momentum resolved dynamics of magnetic correlations in photo-doped Mott insulator Sr2IrO4 (reference [50] of the paper), Nature Materials 15, 601 (2016) | full_text | confirmed |
| C-005 | Ye et al., Magnetic and crystal structures of Sr2IrO4: A neutron diffraction study (reference [18] of the paper), Phys. Rev. B 87, 140406(R) (2013) | full_text | confirmed |
| C-006 | Bouchaud and Pitard, Anomalous dynamical light scattering in soft glassy gels (reference [61] of the paper), Eur. Phys. J. E 6, 231 (2001) | full_text | confirmed |
| C-007 | Zafar et al., When spin-orbit coupling meets local lattice distortions in Mott-like insulator iridates: The case of Sr2IrO4 (reference [38] of the paper), Phys. Rev. Research 8, L032024 (2026) | abstract | confirmed |
| C-008 | Abeykoon et al., Evidence for fluctuating charge stripes far above the charge-ordering transition in La1.67Sr0.33NiO4 (reference [37] of the paper), Phys. Rev. Lett. 111, 096404 (2013) | full_text | confirmed |
| C-009 | Boseggia et al., Robustness of basal-plane antiferromagnetic order and the Jeff = 1/2 state in single-layer iridate spin-orbit Mott insulators (reference [21] of the paper), Phys. Rev. Lett. 110, 117207 (2013) | metadata | unverified |
| C-010 | Kukreja et al., Orbital domain dynamics in magnetite below the Verwey transition (reference [49] of the paper), Phys. Rev. Lett. 121, 177601 (2018) | metadata | unverified |
| C-011 | El Shawish et al., reference [63] of the paper, listed as Phys. Rev. Lett. 121, 177601 (2018) | none | unverified |
| C-012 | Falcao et al., reference [62] of the paper, listed as Phys. Rev. E 66, 011405 (2002) | metadata | unverified |
| C-013 | Boseggia et al., Locking of iridium magnetic moments to the correlated rotation of oxygen octahedra in Sr2IrO4 revealed by x-ray resonant scattering, J. Phys.: Condens. Matter 25, 422202 (2013) | metadata | unverified |

## Appendix C: Limits of this review

- The supplementary material (SM Secs. II and III, SM Figs. 4, 5, 6) is cited but was not supplied, and arXiv lists no ancillary files. Claims that rest on it (C-06, E-03, parts of C-01) are Cannot Evaluate or are assessed from the main text only.
- Figure values were read off page renders and carry the reading uncertainty of the axes; no underlying data were available.
- Of the sources cited here, [38] was read at abstract level only, and [49], [21] were checked by record only; [63] and [62] could not be matched to a record. The references [59], [47], [51], [31], [14], [20] and [39] were not opened. Only the sections of each source needed for the statement they support were read.
- The literature search for earlier work was limited (arXiv, Crossref and OpenAlex lookups); the statement in F-01 on priority is made with Low confidence.
- This was a single agent run: the tool provided no sub-agent, so the verification in Phase 7 was done by the same agent that wrote the review, in the same context.
- A process-listing command run in the sandbox during Phase 1 displayed command lines belonging to other runs; nothing from it was read further or used.
