# Review of "Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2IrO4"

| | |
|---|---|
| Paper | arXiv:2611.28395v2 |
| Notices on the paper | not checked for a journal correction or retraction (arXiv preprint; no notice found on the arXiv abstract page) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089, unmodified) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines resonant X-ray diffraction (RXD) at the Ir L3 edge, Rietveld analysis of powder diffraction, and X-ray photon correlation spectroscopy (XPCS) on Sr2IrO4. It claims that the octahedral rotation and the c-axis strain scale quadratically with the antiferromagnetic order parameter and inherit its "2D XY-like" criticality, that XPCS shows two coexisting compressed-exponential relaxation channels tied to 3D and 2D correlations with critical slowing down near T3D, and that local octahedral distortions are locked to the pseudospin canting, "dynamically imprinting critical magnetic fluctuations onto the lattice framework". 57 claims were checked: 19 are Supported, 27 Partially Supported, 11 Unsupported, none Contradicted. The static observations stand (two RXD peaks with different temperature dependences, a smooth lattice with a rotation that grows below about 245 K, slow XPCS decays with exponents above one). The interpretations do not reach the strength claimed. The most important reason is that no lattice dynamics were measured, so the claim that critical magnetic fluctuations are dynamically imprinted on the lattice (G-05) is not shown in any form, and the title's "driving" and the conclusion's "demonstrate" go beyond the data. Close behind come exponents that cannot tell 2D from 3D XY once their stated errors, pinned transition temperatures and background choices are considered, and an XPCS normalisation that assumes a unit baseline for the 100 K curves although the plateaus measured in the same experiment lie up to 8.5% above 1.

**In plain language.** Sr2IrO4 is a magnetic oxide whose magnetic order sets in near 240 K. The authors scatter X-rays from it, follow how a rotation of the oxygen cages changes with temperature, and watch the slow flickering of the magnetic pattern with coherent X-rays. They conclude that the lattice and the magnetism are locked together and that the flickering is driven by this coupling. The data do show the lattice and magnetism changing together and show slow, non-simple relaxations. They do not show that the lattice itself flickers, and several of the numbers used to name the type of magnetic transition are too uncertain to do so.

## 2. What the paper establishes

- The (3 2 -4) magnetic reflection vanishes at about 225-227 K in raw rocking curves, in line with earlier work on the loss of 3D order (B-01). The (1 2 0) rocking curve has two components with different temperature dependences, one lasting to about 240 K (B-02, B-11, B-14; their identification is B-03).
- The powder pattern refines in I41/acd, and the lattice parameters change smoothly with temperature without a jump (A-03, C-01). The refined in-plane bond angle and Ir-O1 distance change in the sense of a growing rotation below about 250 K (C-03, C-04). The Landau minimisation in the supplement is standard and consistent (A-04), as is the linear-response result at first order in the coupling (F-01).
- The rotation-angle exponent of 0.186 +/- 0.022 is, as stated, in the published 2D XY-h4 window (D-01, D-02), and the fit exponent lies about 7 sigma below the 3D XY value.
- XPCS curves at 100 K show two decay components (E-02), the (3 2 -4) curves are flat to the window at 170-190 K and decorrelate on warming (E-09), and the quoted exponent range and mean (1.3-2.4; 1.8) match Fig. 4(j) (E-06, F-05).
- Methods done well: the raw rocking curves are shown in the supplement (SM Fig. 4), flat XPCS curves at 170-190 K serve as a partial stability check, the intensity-to-order-parameter relation is the standard one (A-05), the paper says in so many words that the assignment of the XPCS channels is "highly suggestive rather than definitive", and the supplement carries the full Landau and linear-response derivations.

## 3. Main problems

### 3.1 Critical

**No lattice dynamics were measured (G-05).** The conclusions state that local octahedral distortions are "dynamically imprinting critical magnetic fluctuations onto the lattice framework", and the title says the criticality is "Driving" the dynamics. The only dynamical data are XPCS speckle from the (1 2 0) and (3 2 -4) magnetic Bragg peaks at the Ir L3 resonance (Fig. 4); the structural data are static Rietveld results. The cited source [38] is a static total-scattering study of local distortions and reports no dynamics [C-012]. The claim does not stand in any form. It would be settled by XPCS or time-resolved diffraction at a structural reflection of the same crystal, compared with the magnetic decay times.

### 3.2 Major

**The 2D/3D and XY assignments of the exponents (B-03, B-04, B-05, B-07, D-05).** The two-peak interpretation of the (1 2 0) rocking curve is not tested against two grains or defect-pinned order; the cited work calls a similar narrow component extrinsic [C-001]. The fit of Eq. 3 has seven free parameters for about 21 points, a TN of 244 K (240 K in the text) that sits next to the 243 K point subtracted as background, uncertainties of 0.03 K on transition temperatures given in 2-5 K steps, and 225 versus 227 K from two reflections (about 50 sigma by those errors). beta1 = 0.25 +/- 0.06 is within 1.65 sigma of the 3D XY value (0.3485) and does not separate 2D from 3D [C-008, C-009]; no second exponent is given. The cited experimental paper describes predominantly isotropic correlations, while the other describes XY anisotropy [C-002, C-001], and neither is a source for the value 0.26 that the paper quotes. The measured order-parameter exponents in other crystals are 0.18-0.195 with TN near 225 K [C-001, C-007]. Settling it needs the fit with free background and transition temperatures, a second exponent, and a second crystal.

**The quadratic coupling and the transfer of criticality to the lattice (D-03, D-04).** No distortion is plotted against the magnetic intensity. Separate free-exponent fits give an angle exponent of 0.372 +/- 0.044 against 0.50 +/- 0.12 (one sigma) and 0.668 +/- 0.014 (6.4 sigma) for the two magnetic reflections. The rotation angle is derived from Rietveld oxygen positions without error bars and is 2.5-3.5 deg below the neutron value [C-007]. The c-axis "strain" in Fig. 3(c) is a derivative with a baseline of 1.0 on an axis in A/K, with a straight-line baseline starting 100 K above TN and exponent 0.258 +/- 0.11 (D-03). A direct plot of rotation against intensity, with esd, would settle it.

**XPCS normalisation and the compressed exponents (E-01, E-05, E-07).** For curves without a plateau, which are the 100 K (1 2 0) curves, the baseline is "taken to be unity". Those curves still sit at about 1.001-1.003 at the longest lags (SM Fig. 7), and the plateaus measured in the same experiment for (3 2 -4) are 1.0847, 1.0728, 1.0039 and 1.0021 at 200-220 K (SM Fig. 9), against a speckle contrast of 0.003-0.012; the 200-220 K ISFs were built with those measured plateaus, so they do not share the problem. The slow time at 100 K (1000-3000 s) is beyond the 1800 s window. There are no repeat runs and no q-dependence of tau, which is the test used in the cited gel work [C-005]. Compressed decays with a stability test are established for a Cr spin-density wave [C-004], so the form is plausible, but its values here are not secured. Fits of the 100 K curves with a free baseline, repeated runs and a tau(q) test would settle it.

**Channel assignment and critical slowing down (E-04, E-11).** The mapping of detector regions to 3D, mixed and 2D correlations is not quantified (E-03, Minor, since the paper itself calls the assignment "highly suggestive rather than definitive"), the slow time is unbounded, "2D XY-like critical behavior" is attributed to a channel measured at 100 K (about 0.4 TN), and the one supporting source is a picosecond photoexcitation experiment [C-003]. Critical slowing down rests on four temperatures (200-220 K), with no divergence fit and no data between 220 and 227 K; tau is longer than the window at 190 K, so tau falls on warming from 190 to 200 K before it rises. Five or six temperatures from 215 to 227 K with a divergence fit would settle it.

**Theory and mechanism (F-03, G-01, G-02).** The linear-response model gives a spin-distortion cross-spectrum, not the spin-spin XPCS decay, and gives no decay shape, so "mathematically restricting the decay profile to the classical Brownian/Debye limit" is not derived (F-03; the companion wording "rigorous theoretical foundation" is F-02, rated Minor because no conclusion rests on it); compressed decays arise in single-medium stress relaxation without coupling [C-005, C-006]. "Local" octahedral distortions are inferred from average-structure Rietveld results; total scattering of this material finds that PDF is needed to see local distortions [C-012]. The role of spin-orbit coupling is not tested (G-02).

## 4. Minor and cosmetic points

- A-01: "total scattering measurements on single crystals" in the abstract; the data are powder and only Rietveld results are shown.
- B-02: Pk2 "disappears above 225 K" while its width is plotted to about 237 K.
- B-06, B-09: the 2D XY exponent is quoted as 0.26; the opened sources give 0.23. beta2 = 0.36 +/- 0.08 fits many classes.
- B-08: beta2 = 0.334 +/- 0.007 is 2 sigma from 3D XY and 1 sigma from 3D Ising.
- B-10, C-05, C-06: the 210 K crossover has no stated criterion; the dip in the Ir-O1 derivative is one of several of similar size.
- E-03: the detector-region mapping is not quantified (pixel-to-Q conversion, component fractions per region).
- F-02: "rigorous theoretical foundation" for Eq. 4 overstates a cross-spectrum result that does not connect to the measured spin-spin decay.
- B-12, B-13: nu = 0.691 comes from seven points without an uncertainty, range or Tc; the width increase is steplike.
- B-15, G-03, D-06: hedged mechanisms with no data behind them. D-06 is in tension with the paper's own bond angle and length.
- C-02: the c-axis anomaly has no error bars or smooth baseline.
- E-08, E-10, E-12, E-13, F-04, F-06: imported interpretations. Ballistic motion of domain boundaries originates in gels; 1.5 is regime-dependent in theory [C-006]; the picosecond comparison covers thirteen orders of magnitude in time; the (1 2 0) is called "3D-like" and "in-plane" in consecutive sentences.
- Reference records: [62] (PRE 66, 011405) is a paper by Gotze and Sperl, and [63] (PRL 121, 177601) is a paper by Kukreja et al. that the paper already cites as [49] [C-015, C-014]; [13] and [40] are the same paper. SM Table I has GOF of 62-66, a negative Uiso, identical O1 and O2 Uiso at four temperatures and a typo ("0.0.547509"); SM Fig. 9 has a broken cross-reference; the Fig. 3 caption labels the 210 K dip "T3D".

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Eleven references have a Phase 4 deep-dive file; nine were read in full text. [25] (Vale) and [24] (Fujiyama) were read in full and support their use in part: the first reports an XY-h4 exponent of 0.195 with TN = 226.8 K and treats a sharp component as extrinsic; the second reports predominantly isotropic paramagnetic correlations and no 0.26 exponent. [50] (Dean) supports the ordering of 2D before 3D recovery, in a picosecond photoexcited regime. [48] (Shpyrko), [51] (Bandyopadhyay) and [61] (Bouchaud and Pitard) support compressed exponents of about 1.5 in a Cr spin-density wave, an aging gel and a gel theory, respectively, but not "mathematically force[d]" to about 1.5 in a magnet. [27] (Chikara) and [37] (Abeykoon) were read in full, and support the background statements only in part. [38] (Zafar) supports the c-axis anomaly and reports no dynamics. [39] (Crawford) and [47] (Chen) could not be read beyond an abstract or a record. Two reference records ([62], [63]) do not match the cited papers.

## 7. Methods

Eight topics were examined (05_methods.md). Sound: raw rocking curves in the supplement, standard intensity relation, a flat-curve stability indication in XPCS, derivations given in the supplement. Gaps: the background subtraction coincides with the fitted transition temperatures and the uncertainties are implausibly small (Topic 1); Rietveld-derived rotation angle and bond length lack error bars and differ from neutron values (Topic 2); the c-axis baseline starts 100 K above TN and the plotted quantity differs from the fitted one (Topic 3); no direct comparison of structure with magnetism (Topic 4); XPCS baseline, contrast and stability (Topic 5); an unquantified detector-region mapping (Topic 6); a theory that does not predict the measured decay (Topic 7); and no sample characterisation, replication or data statement (Topic 8). The checklist close-out answers all 32 items; no verdict changed in Phase 5.

## 8. What would settle the open questions

The smallest set that would resolve the Critical finding: (1) XPCS or time-resolved diffraction at a structural Bragg reflection of the same crystal, with its decay times set against the magnetic ones (G-05). In order of decisiveness for the rest:

1. Rotation angle (with esd, from PDF or neutron data) plotted against the magnetic intensity on one temperature grid, with the slope (D-04, D-05, G-01).
2. Refits of Eq. 3 with free background and transition temperatures, a varied window, covariance-based uncertainties, and a second exponent from critical diffuse scattering (B-04, B-05, B-07).
3. XPCS refits of the 100 K curves with a free baseline, repeated runs, a drift control and tau against q (E-01, E-05, E-07).
4. Five or six temperatures from 215 to 227 K with a divergence fit of tau (E-11).
5. A second crystal with magnetisation, and the structural-reflection mosaic scan, to separate grains or defect-pinned order from 2D correlations (B-03, E-03, E-04).
6. A derivation of the spin-spin decay for the coupled model (F-02, F-03).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: two rocking-curve components from distinct 2D and 3D correlations | established in part |
| B-05: persisting (1 2 0) component with beta1 about 0.25 | established in part |
| B-07: effective dimensionality two with XY pseudospins | established in part |
| D-04: distortions scale quadratically with the order parameter | established in part |
| D-05: the lattice distortion inherits 2D XY-like criticality | established in part |
| E-04: slow channel with 3D, fast channel with 2D XY-like correlations | established in part |
| E-05: multiscale compressed-exponential magnetic dynamics | established in part |
| E-07: gamma above one signals correlated collective dynamics | established in part |
| E-11: critical slowing down near the 3D transition | established in part |
| G-01: octahedral distortions locked to pseudospin canting | established in part |
| G-02: spin-orbit coupling and local distortions as the mechanism | established in part |
| G-05: critical magnetic fluctuations dynamically imprinted on the lattice | not established |

## Citation verification

Status: partial. Phase 7 was done by a separate agent from the one that wrote Phases 0 to 6 (see 07_verification.md). Twelve outside sources were opened and are confirmed (C-001 to C-012; each supports the statement the review attaches to it, in the narrower sense recorded in its deep-dive file). Eight remain unverified: [39] Crawford (C-013, abstract only, which does not settle the c-axis statement), [47] Chen (C-016, record only), four benchmark sources named in the checklist and not opened (C-017 to C-020), and two reference records (C-014, C-015) whose mismatch with the paper's [63] and [62] was checked at record level only. The statements that rest on them: the c-axis anomaly (C-02), which also rests on [38] (C-012, confirmed); the reading of [47] in E-07 and E-08, which the confirmed sources [48] and [51] carry; the XPCS and Rietveld practice benchmarks in P-25 to P-31, which are judgements; and F-04. No verdict of Contradicted exists, and the single Critical finding (G-05) rests on the paper's own text and on [38] (C-012, confirmed).

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Complementary RXD and total scattering on single crystals | 1 | Partially Supported | Minor | High |
| A-02 | Powder from the same batch | 1 | Supported | none | Medium |
| A-03 | Powder pattern confirms I41/acd | 1 | Supported | none | Medium |
| A-04 | Landau minimisation gives strain and order parameter | 1 | Supported | none | Medium |
| A-05 | Magnetic intensity proportional to M squared | 1 | Supported | none | High |
| A-06 | Reflection sensitivity (1 2 0) in-plane, (3 2 -4) three-dimensional | 2 | Supported | none | Low |
| B-01 | The (3 2 -4) reflection vanishes above T3D | 1 | Supported | none | High |
| B-02 | Pk2 disappears above 225 K, Pk1 survives to 240 K | 1 | Partially Supported | Minor | Medium |
| B-03 | Two rocking-curve components from distinct magnetic correlations | 2 | Partially Supported | Major | Medium |
| B-04 | Eq. 3 fit decouples quasi-2D and 3D correlations, TN about 240 K, T3D about 225 K | 2 | Partially Supported | Major | Medium |
| B-05 | The persisting (1 2 0) component has an exponent of about 0.25 | 2 | Partially Supported | Major | Medium |
| B-06 | The value is close to 2D XY, beta about 0.26 | 2 | Partially Supported | Minor | Medium |
| B-07 | The effective dimensionality is two, with XY pseudospins | 2 | Partially Supported | Major | Medium |
| B-08 | The (3 2 -4) exponent is consistent with 3D XY | 2 | Partially Supported | Minor | Medium |
| B-09 | beta2 within 3D XY and 3D Heisenberg limits | 2 | Partially Supported | Minor | Medium |
| B-10 | A crossover temperature of about 210 K | 2 | Partially Supported | Minor | Medium |
| B-11 | Pk1 has a sharp, temperature-independent width | 1 | Supported | none | Medium |
| B-12 | nu about 0.69 between 3D XY and 3D Heisenberg | 2 | Unsupported | Minor | Medium |
| B-13 | Power-law broadening signifies scale-invariant critical disorder | 2 | Unsupported | Minor | Medium |
| B-14 | Pk2 correlation length drops above 180 K with the FWHM broadening | 1 | Supported | none | Medium |
| B-15 | Speculation on local strain, distortions or interstitial defects | 2 | Unsupported | Minor | Medium |
| C-01 | a and c evolve continuously from 375 to 15 K | 1 | Supported | none | High |
| C-02 | A distinct c-axis anomaly at 200-240 K coinciding with TN | 1 | Partially Supported | Minor | Medium |
| C-03 | In-plane Ir-O1-Ir angle drops until 150 K | 1 | Supported | none | Medium |
| C-04 | Basal Ir-O1 bond length rises below 250 K, then plateaus below 200 K | 1 | Supported | none | Medium |
| C-05 | The Ir-O1 thermal expansion coefficient has an absolute minimum at TN | 2 | Partially Supported | Minor | Medium |
| C-06 | Structural levelling matches the crossover to 3D order | 2 | Unsupported | Minor | Medium |
| D-01 | Rotation-angle change scales as (TN - T)^(2 beta), beta = 0.186 | 2 | Supported | none | Medium |
| D-02 | Consistent with the 2D XY-h4 class | 2 | Supported | none | Medium |
| D-03 | Delta c_mag scales as (TN - T)^(2 beta) with beta = 0.258 | 2 | Unsupported | Major | Medium |
| D-04 | Spontaneous structural distortions scale quadratically with the magnetic order parameter | 2 | Partially Supported | Major | Medium |
| D-05 | The lattice distortion inherits 2D XY-like critical behaviour | 2 | Partially Supported | Major | Medium |
| D-06 | In-plane contraction optimises the Ir-O1-Ir geometry and enhances overlap | 2 | Unsupported | Minor | Medium |
| E-01 | The asymptotic baseline is taken as unity | 1 | Unsupported | Major | Medium |
| E-02 | Two distinct timescales at 100 K | 2 | Supported | none | Medium |
| E-03 | The three Q-regions sample 3D, mixed and 2D correlations | 2 | Partially Supported | Minor | Medium |
| E-04 | Slow channel with 3D correlations, fast channel with 2D XY-like critical behaviour | 2 | Partially Supported | Major | Medium |
| E-05 | Multiscale, temperature- and wave-vector-dependent dynamics with compressed-exponential relaxation | 2 | Partially Supported | Major | Medium |
| E-06 | gamma between 1.3 and 2.4 at 100 K | 1 | Supported | none | Medium |
| E-07 | gamma > 1 signals correlated collective dynamics | 2 | Partially Supported | Major | Medium |
| E-08 | Jamming read as ballistic-like motion of domain boundaries under elastic stress | 2 | Partially Supported | Minor | Medium |
| E-09 | Static curves at 170-190 K, then decorrelation on warming | 1 | Supported | none | High |
| E-10 | gamma about 1.7-2.1 signals strongly jammed correlated dynamics | 2 | Partially Supported | Minor | Medium |
| E-11 | Critical slowing down near the three-dimensional transition | 3 | Partially Supported | Major | Medium |
| E-12 | Relaxation times and exponents for (3 2 -4) comparable to the (1 2 0) 3D-like ones | 2 | Partially Supported | Minor | Medium |
| E-13 | Consistent with time-resolved RIXS, in-plane correlations recover faster | 2 | Partially Supported | Minor | High |
| F-01 | A coupled-subsystem model gives correlated fluctuations set by the response functions | 1 | Supported | none | Medium |
| F-02 | The formalism is a rigorous foundation for interpreting steady-state XPCS | 2 | Unsupported | Minor | High |
| F-03 | With no coupling the decay must be exponential, with parallel pathways stretched | 2 | Unsupported | Major | Medium |
| F-04 | Ballistic stress relaxation forces gamma to about 1.5 | 2 | Partially Supported | Minor | Medium |
| F-05 | Mean gamma about 1.8 | 1 | Supported | none | High |
| F-06 | The dynamics align with time-resolved and ultrafast measurements | 2 | Partially Supported | Minor | Medium |
| G-01 | Local octahedral distortions are structurally locked to the canting of pseudospins | 3 | Partially Supported | Major | Medium |
| G-02 | Spin-orbit coupling and local distortions as the possible mechanism of the dynamics | 3 | Partially Supported | Major | Medium |
| G-03 | Slow-jammed fluctuations possibly from discrete domain-wall rearrangements | 2 | Unsupported | Minor | Medium |
| G-04 | The topic remains unexplored | 1 | Supported | none | Low |
| G-05 | Dynamically imprinting critical magnetic fluctuations onto the lattice | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vale et al. 2015, arXiv:1506.07720 (paper's [25]) | full text | confirmed (supports in part; ref_25) |
| C-002 | Fujiyama et al. 2012, arXiv:1203.1983 (paper's [24]) | full text | confirmed (supports in part; ref_24) |
| C-003 | Dean et al. 2016, arXiv:1604.02439 (paper's [50]) | full text | confirmed (supports in part; ref_50) |
| C-004 | Shpyrko et al. 2007, arXiv:cond-mat/0702265 (paper's [48]) | full text | confirmed (supports in part; ref_48) |
| C-005 | Bandyopadhyay et al. 2004, arXiv:cond-mat/0410376 (paper's [51]) | full text | confirmed (supports in part; ref_51) |
| C-006 | Bouchaud and Pitard 2001, arXiv:cond-mat/0107465 (paper's [61]) | full text | confirmed (supports in part; ref_61) |
| C-007 | Ye et al. 2013, arXiv:1302.2890, neutron study of Sr2IrO4 (the paper's [18]) | full text | confirmed; benchmark for rotation angle and beta |
| C-008 | Taroni, Bramwell and Holdsworth 2008, arXiv:0802.0480 | full text | confirmed; benchmark for 2D XY exponents |
| C-009 | Pelissetto and Vicari 2002, arXiv:cond-mat/0012164 | full text | confirmed; benchmark for 3D XY exponents |
| C-010 | Chikara et al. 2010, arXiv:0908.0773 (paper's [27]) | full text (arXiv version) | confirmed (supports in part; ref_27) |
| C-011 | Abeykoon et al. 2013, arXiv:1305.7503 (paper's [37]) | full text (arXiv version) | confirmed (supports in part; ref_37) |
| C-012 | Zafar et al. 2026, Phys. Rev. Research 8, L032024 (paper's [38]) | full text (open-access PDF) | confirmed (supports in part; ref_38) |
| C-013 | Crawford et al. 1994, Phys. Rev. B 49, 9198 (paper's [39]) | abstract | unverified (abstract only; ref_39) |
| C-014 | Crossref record for Phys. Rev. Lett. 121, 177601 (paper's [63]) | metadata only | unverified (record only; the record is a Kukreja et al. paper, not El Shawish et al.) |
| C-015 | Crossref record for Phys. Rev. E 66, 011405 (paper's [62]) | metadata only | unverified (record only; the record is a Gotze and Sperl paper, not Falcao et al.) |
| C-016 | Chen et al. 2013, Phys. Rev. Lett. 110, 217201 (paper's [47]) | metadata only | unverified (record only; ref_47) |
| C-017 | McCusker et al. 1999, doi:10.1107/S0021889898009856 (Rietveld guidelines; benchmark for P-25) | metadata | unverified (not opened) |
| C-018 | Shpyrko 2014, doi:10.1107/S1600577514018232 (XPCS; benchmark for P-27, P-28) | metadata | unverified (not opened) |
| C-019 | Madsen et al. 2010, doi:10.1088/1367-2630/12/5/055001 (XPCS; benchmark for P-28, P-29) | metadata | unverified (not opened) |
| C-020 | Hohenberg and Halperin 1977, doi:10.1103/RevModPhys.49.435 (benchmark for P-31) | metadata | unverified (not opened) |

## Appendix C: Limits of this review

- Not read beyond a record or abstract: [47] Chen (repository and publisher copies not reachable), [39] Crawford (abstract only, which does not settle the c-axis statement), and the AIP version of [27] (the arXiv version was read).
- [38] Zafar was read in full text but its density-functional section only skimmed.
- The paper's other references were checked only for their bibliographic record. Of the 59 references given DOIs by a Crossref search by volume and page, 57 matched and 2 did not ([62], [63]); [7] was not found; the books [28], [30], [57] were not checked. Publisher corrections on [43] and [36] were noticed, and their reasons were not read.
- The benchmark sources for XPCS practice (Shpyrko 2014, Madsen et al. 2010), for dynamic critical scaling (Hohenberg and Halperin), for Rietveld practice (McCusker et al.) and for the cited Landau references [41], [42] were not opened; P-26 is an unverified judgement.
- The novelty statement (G-04) rests on three arXiv searches only.
- The supplement was read in full (ancillary file); no raw data, code or fit files exist, so quantities were read from the figures with a reading uncertainty and recomputed where possible. Figure panels were compared by eye, with no pixel-level comparison.
- Several sites refused access from the session (publisher and repository hosts), which is why some sources fall back to arXiv copies or abstracts.
- Phase 7 was done by a separate agent; its log is 07_verification.md. It re-read the figures cited for the numbers it re-checked, but it did not repeat the Crossref check of the paper's other 57 references, and it opened the checklist benchmarks C-017 to C-020 only at record level.
