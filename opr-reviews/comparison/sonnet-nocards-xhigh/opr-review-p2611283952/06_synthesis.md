# Review of "Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2IrO4"

| | |
|---|---|
| Paper | arXiv:2611.28395, version 2 (26 Nov 2026); supplementary material read as the arXiv ancillary file |
| Notices on the paper | none found (arXiv listing of v2 shows no correction or withdrawal) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (modified: no technique or claim cards installed, as an ablation) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: xhigh |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It is a draft for a qualified person to check; no person has checked it. The whole method was run by one agent in one context, with no sub-agent.

## 1. Summary

The paper combines resonant X-ray diffraction (RXD) at the Ir L3 edge, high-energy powder diffraction with Rietveld refinement, and X-ray photon correlation spectroscopy (XPCS) on Sr2IrO4. It claims that (i) a two-component (1 2 0) rocking curve separates 2D XY-like and 3D XY-like magnetic correlations; (ii) octahedral rotation and c-axis strain scale quadratically with the magnetic order parameter and inherit its 2D XY-like critical behaviour; (iii) XPCS shows two timescales, compressed-exponential decays and critical slowing down; and (iv) spin-orbit coupling and local distortions are the possible mechanism of those dynamics. The review registered 51 claims: 10 Supported, 28 Partially Supported, 13 Unsupported, none Contradicted. The sample facts, the existence of a two-component (1 2 0) rocking curve, a smooth structural change below about 245 K, and slow compressed-exponential speckle decorrelation are established in narrower form. The assignment of the components to 2D and 3D, the quadratic-coupling and 2D XY inheritance claims, critical slowing down, and above all the mechanism are not. The single most important reason is that the lattice and the magnetic dynamics were never measured together: structure comes from static powder patterns and dynamics from magnetic speckle on a crystal, with no control for drift, so "dynamically imprinting critical magnetic fluctuations onto the lattice" (F-03) and the mechanism of the abstract (F-02) are hypotheses, not findings.

**In plain language.** The authors cool an iridium oxide magnet and watch two things: how its crystal structure changes slightly as the magnetism sets in, and how slowly the magnetic domains rearrange over minutes to an hour. They suggest the crystal lattice and the magnetism are tied together and that the lattice shapes the slow rearrangements. The data do show a small, smooth structural change near the magnetic transition and very slow, non-simple relaxation. They do not show that the lattice drives the slow motion, and several numbers that carry the argument (critical exponents, relaxation times) depend on fitting choices that are not tested.

## 2. What the paper establishes

- The material and set-up statements stand: powder from the same batch as the crystals (A-01), the acquisition scheme (A-04), the I41/acd structure (A-05) and the staggered canting of about 13 degrees, which matches neutron work (A-06).
- The lattice parameters a(T) and c(T) are smooth through the transitions (C-01).
- A (1 2 0) rocking curve with two components of different width exists (Fig. 1(g), Fig. 2(b); B-03 narrower form), and the (1 2 0) signal persists above the temperature where (3 2 -4) is last seen (B-01 narrower form).
- A small increase of the octahedral rotation (about 0.9 degrees) and of the basal Ir-O1 bond (about 0.002 A) below about 245 K is visible, with an effective exponent for the rotation of 0.372 +/- 0.044 above an assumed baseline (C-03, C-07 narrower forms). The effective exponent is what quadratic coupling to published order-parameter exponents of 0.18-0.195 [C-003, C-001] would give, and it is equally what linear coupling to an exponent near 0.35 would give (C-08).
- At 100 K the (1 2 0) speckle autocorrelation shows a fast step near 10 s and a slow decay of order 10^3 s, with fitted compressed exponents of about 1.3 to 2.4 (D-01 narrower form, D-02), mean 1.81 (D-08); (3 2 -4) relaxation times rise from about 220 to 660 s between 200 and 220 K (D-05 narrower form).
- The Landau minimisation (E-01) and the first-order linear-response expression (E-03) are correct as algebra; the SM derivations check.
- Methods done well, as what the paper shows: Q-resolved ROIs for XPCS; acquisition parameters stated; the SM presents raw g2 curves for several ROIs and temperatures, including flat ones; Tables I and II give parameter uncertainties; the paper states that the 2D and 3D assignment is "highly suggestive rather than definitive".

## 3. Main problems

### 3.1 Critical

**3.1.1 Dynamic coupling of lattice and magnetic fluctuations is not measured (F-03).** The conclusion says the paper demonstrates, "through static and time-resolved measurements", that octahedral distortions dynamically imprint critical magnetic fluctuations on the lattice. Methods (Sec. II) list RXD, XPCS at the magnetic Bragg peak, and static powder diffraction; no time-resolved or fluctuation-sensitive structural measurement is described anywhere. The rotation is already 8.3 degrees above TN (Fig. 3(a)), so the locking of canting to rotation is a static property known from earlier work [C-009, C-010, C-003]. What is shown is a static change (C-03, C-07, C-08, C-09, each only Partially Supported) next to magnetic speckle dynamics (D-01 to D-05). Would resolve: XPCS or time-resolved diffraction at a structural Bragg peak on the same crystal.

**3.1.2 The mechanism of the dynamics (F-02, with F-04 and F-05).** The abstract suggests that spin-orbit coupling and local distortions orchestrate the dynamics. The structure was measured on powder and statically, the dynamics on a crystal, at different temperatures (100 K and 200-220 K against a structural series up to 375 K). No test varies a lattice or spin-orbit parameter and shows the dynamics responding. The theory offered (Eq. 4) does not connect to the speckle autocorrelation (E-04), the step from g = 0 to gamma = 1 is not derived (E-05), the elastic-dipole network is asserted (E-06), and alternatives found in the cited literature (domain-wall jamming without spin-lattice coupling [C-013, C-005], pinning by defects [C-001]) and instrumental drift are not excluded. The hedged wording ("suggest", "possible") lowers the claim but does not supply evidence. Would resolve: a lattice-sensitive dynamic measurement, or dynamics compared across crystals or strain states.

### 3.2 Major

**3.2.1 The 2D versus 3D assignment rests on the reflection assignment and on a flexible fit (A-03, B-02, B-03, B-07).** No structure factors, polarisation analysis or azimuthal scan support the claim that (1 2 0) is in-plane-only and (3 2 -4) three-dimensional; for (1 2 0) the SM energy scan changes by only about 1.4-1.5 times across 20 eV, and the edge energy is given as 11.215, 11.218 and 11.229 keV. Eq. 3 has seven parameters for about 19 points, fits one integrated intensity, and subtracts the highest-temperature intensity from every point (the reference temperature is not stated); fitted TN = 244 K and T3D = 227 K coincide with the last plotted points. beta1 = 0.25 +/- 0.06 is within about 2 sigma of 2D Ising (0.125), 2D XY (0.23-0.26) and 3D XY (0.345). Two crystal populations or a defect-related narrow component, as in [C-001], give the same shape. Would resolve: polarisation analysis, separate Pk1 and Pk2 areas, fits over several windows with a fixed TN.

**3.2.2 Exponents conflict with published values and the quadratic relation is built into the fit (B-05, C-07, C-08, C-09).** The (3 2 -4) exponent 0.334 +/- 0.007 comes from a fit up to a reduced temperature of 0.56, with visible scatter of 0.15-0.2 against error bars of 0.02, and is far from the order-parameter exponents 0.195(4) [C-001] and 0.18(1) [C-003] for the same compound, which are not discussed. The fit function for the rotation and for the c-axis strain is (TN - T)^(2 beta), so the quadratic relation is assumed. My recomputation: against Table I, the rotation exponent 0.372 +/- 0.044 is 1.0 sigma from 2 x beta1 (quadratic) and 1.6 sigma from beta1 (linear); against the paper's own (3 2 -4) exponent, quadratic predicts 0.668 +/- 0.014, 6.4 sigma above the measurement, while linear is 0.9 sigma away. The label "2D XY h4" spans beta from 0.231 to 0.125, and the plain 2D XY value 0.26 lies 3.4 sigma from 0.186. The c-axis result (C-10, Unsupported) fits a dimensionless ratio of about 1.0-1.3 labelled in angstrom per kelvin with an exponent of 0.258 +/- 0.11 and a baseline extrapolated about 140 K. Would resolve: distortion plotted against measured I(T) for the same crystal, and fits with a fixed TN and varied baselines.

**3.2.3 The structural changes are small, lack error bars and are offset from neutron values (C-03, C-02, C-04, C-05, C-12).** The rotation changes by about 0.9 degrees and the basal bond by 0.002 A, with scatter of 0.05-0.1 degrees and 0.0003 A and no error bars; the Rietveld model constrains the O1 and O2 displacement parameters to be equal and has a negative Sr value at 15 K (SM Table I). The absolute values differ from neutron results [C-003] (rotation 9.2 degrees at 150 K against 11.8 degrees at 4 K; apical bond about 2.09-2.11 A against 2.055 A) by more than the changes claimed, without comment. The 210 K dip of alpha(Ir-O1) is a single point in a derivative that swings by comparable amounts elsewhere. Would resolve: Rietveld uncertainties at every temperature and comparison with oxygen-sensitive data.

**3.2.4 The XPCS time scales and exponents lack controls and sensitivity tests (D-01, D-03, D-04, D-07).** The slow times (1-3 x 10^3 s) are as long as or longer than the 30 min series; no static reference, drift test, flux or heating test, or two-time analysis is shown, in contrast to the control in [C-005]; g_inf is set to unity by convention while SM Fig. 9 shows fitted offsets about 9.5 and 6.2 times the contrast at 200 and 210 K; the fast channel is measured only at 100 K, 125 K below TN, so a "critical" character is not tested (D-03). Gamma above 1 is compatible with collective stress relaxation of the kind seen in [C-013, C-006, C-027], but the diagnostics used there (q dependence, ageing, two-time maps) are not applied (D-07). Would resolve: a static-reference series, fits with free and fixed baselines and several windows, and two-time maps.

**3.2.5 Critical slowing down rests on four points (D-05).** The (3 2 -4) times rise from about 217 to 658 s between 200 and 220 K, but the dynamics are slower than 10^3 s at 170-190 K, no divergence is fitted, and my estimate from the figure axes (about 10 % uncertainty) puts the largest plotted lag at about 0.48, 0.80, 0.92 and 1.45 x 10^3 s, so tau divided by the window is about 0.43 to 0.45 at every temperature: the fitted time is a near-constant fraction of the plotted window, which a window chosen from the decay would produce (the curves do shift to longer lags with temperature). This is an estimate from figure axes and should be tested on the raw data. Would resolve: a fixed window, a divergence fit with an independently fixed T3D, and points on both sides of T3D.

## 4. Minor and cosmetic points

- Transition temperatures appear as about 240, 244, 243.3 and 240.4 K for TN and 225, 226 and 227 K for T3D; the quoted +/-0.03 K on T3D (225 against 227 K) is about 47 combined sigma apart, so it cannot be a statistical error (B-04). The Fig. 3 caption calls 210 K "T3D".
- Pk2 is said to disappear above 225 K, yet its widths are plotted to 237 K; the exponent nu of about 0.69 comes from a rising width with no stated function or uncertainty, and the paper itself reads the rise as disorder (B-08).
- The T2D-3D of 210 K is not a fitted parameter and no cited source reports it (B-06); the Vale et al. defect-origin component is described somewhat differently in [C-001] (B-09); the XY-anisotropy statement is supported by [C-001, C-009] but opposed by [C-002] (B-10).
- Fig. 3(c) is labelled Delta(dc/dT) in A/K but is dimensionless (C-10); the c-axis anomaly is of the size of its error bars (C-02).
- The overlap mechanism (C-11) is not supported by [C-007] and not calculated; (3 2 -4) and (1 2 0) dynamics are compared at different temperatures (D-06).
- The tr-RIXS and other time-resolved results [C-004, C-017] are non-equilibrium and roughly 9 to 14 orders of magnitude faster (D-09, F-06). "Total scattering on single crystals" in the abstract was powder with Rietveld (A-02); the opening claims of the abstract are general (F-07). E-02 rests on an abstract and a book. The novelty statement F-01 could not be tested beyond a limited search and is recorded with Low confidence.
- Reference list: [13] and [40] are the same article; [62] and [63] do not resolve (E-07); [10] is about magnetic helices, not Sr2IrO4; SM Fig. 9 carries "Fig. ??" and the main text cites "SM Fig. S6" for 100 K weights while SM Fig. 6 shows 200-205 K data; Table II reuses the label beta1.
- An open question, not a finding: the 0.004 inverse-angstrom scale bar of Fig. 4(d) spans about 4.8 pixels by my reading, whereas the stated geometry gives about 14 pixels; this should be checked with the authors.

## 5. Concerns raised at intake

None: this was a standard review and no concerns were given.

## 6. References

Opened in full text: [25] (Supports in part), [24] (Supports in part; opposes strong XY anisotropy), [14] (Supports in part), [18] (Supports), [13] and [40] (the same article; Supports), [48] (Supports in part), [50] (Supports in part), [61] (Supports in part), [45] (Does not support the overlap sentence), [20] (Supports). Abstract only: [41] (Supports in part), [43] (Supports in part), [47] (Supports in part), [23] (Supports in part), [32] (Supports in part); [33], [37], [38], [42] and [49] could not be judged from the abstracts (Could not access). [62] and [63] do not resolve as cited and were not read. Not opened: [64], [39], [44], [51], and the books [28], [30], [57]. The citation records of 59 of 61 references with a DOI or locator match; two correction notices ([36], [43]) do not bear on the paper's use. A directly relevant uncited work is Robinson et al. 2026 [C-022].

## 7. Methods

Sample identity rests on one crystal and one powder batch with consistent transition temperatures but no bulk characterisation (Topic 1). The RXD reflection assignment is asserted (Topic 2). The critical-scaling fits subtract the highest-temperature intensity, use a wide window and give uncertainties that cannot be statistical (Topic 3). Rietveld-derived oxygen quantities are small, uncertainty-free and offset from neutron values (Topic 4). The magnetoelastic fits assume the quadratic form and vary neither baseline nor range (Topic 5). XPCS has no static control and the series length limits the slow times (Topic 6); processing fixes the baseline by convention and shows no sensitivity to window (Topic 7). The Landau and linear-response derivations are sound but do not reach the dynamics (Topic 8). Transition temperatures and cross-references are inconsistent and no data statement exists; the SM is detailed (Topic 9). Checklist close-out: of 28 items, 24 depart, 2 comply, 2 could not be judged (05_methods.md).

## 8. What would settle the open questions

1. (Smallest set for the Critical findings) XPCS or time-resolved diffraction at a structural Bragg peak on the same crystal, with a static-reference series of equal length, repeated at one temperature.
2. Polarisation analysis and fine energy scans of (1 2 0) and (3 2 -4), separate Pk1 and Pk2 areas, and a second crystal.
3. Fits of the intensities and structural quantities over several windows, baselines and fixed transition temperatures, with the distortion plotted against the measured intensity, and with comparison against the published exponents.
4. Rietveld standard uncertainties at every temperature and a comparison with neutron or other oxygen-sensitive data.
5. XPCS refits with free and fixed baselines and several maximum lags, two-time maps, divergence fits of tau(T) with a fixed T3D, and temperature points on both sides of T3D.
6. A calculation that links the coupling g to an ISF or timescale, with an estimate of g from the measured magnetostriction.
7. A single table of transition temperatures with realistic uncertainties, corrected cross-references and references, and a data statement.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: persistent (1 2 0) component with beta1 of about 0.25 | established in part (an effective exponent of 0.25 +/- 0.06; the class is not identified) |
| B-03: Eq. 3 decouples 2D-like and 3D-like correlations | established in part (a two-component fit; the decomposition is not unique) |
| C-08: distortions scale quadratically with the magnetic order parameter | established in part (compatible with, but not a test of, quadratic coupling) |
| C-09: the lattice distortion inherits 2D XY-like critical behaviour | established in part (exponent compatible with published order-parameter values; the class and the separate 2D transition are not shown) |
| D-01: two distinct timescales at 100 K | established in part (two-step decay visible; no controls; slow time extrapolated) |
| D-03: slow channel 3D, fast channel 2D XY-like critical | established in part (qualitative trend with Q; critical character untested) |
| D-04: gamma above 1 for all cases | established in part (central values above 1 under a conventional baseline) |
| D-05: critical slowing down | established in part (a threefold rise over four points; window dependence) |
| F-02: spin-orbit coupling and local distortions as the mechanism | not established |
| F-03: dynamic imprinting of critical fluctuations on the lattice | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Powder sample is from the same batch as the single crystals | 1 | Supported | none | Medium |
| A-02 | Techniques and sample form named in the abstract | 1 | Partially Supported | Minor | High |
| A-03 | What the (1 2 0) and (3 2 -4) reflections are sensitive to | 2 | Partially Supported | Major | Medium |
| A-04 | XPCS acquisition and equilibration | 1 | Supported | none | Medium |
| A-05 | Room-temperature structure is I41/acd | 1 | Supported | none | Medium |
| A-06 | Staggered 13 degree canting of the pseudospins | 1 | Supported | none | High |
| B-01 | 3D reflection vanishes above T3D; a (1 2 0) component persists to ~240 K | 2 | Partially Supported | Minor | Medium |
| B-02 | Exponent of the persistent (1 2 0) component, beta1 about 0.25 (headline) | 2 | Partially Supported | Major | Medium |
| B-03 | Eq. 3 decouples 2D-like and 3D-like correlations (headline) | 2 | Partially Supported | Major | Medium |
| B-04 | Transition temperatures TN and T3D | 1 | Partially Supported | Minor | High |
| B-05 | (3 2 -4) exponent consistent with 3D XY | 2 | Partially Supported | Major | Medium |
| B-06 | Crossover temperature T2D-3D of about 210 K | 2 | Partially Supported | Minor | Medium |
| B-07 | Effective dimensionality d = 2 and easy-plane (XY) anisotropy | 2 | Partially Supported | Major | Medium |
| B-08 | Exponent nu about 0.69 from the Pk2 width | 2 | Unsupported | Minor | Medium |
| B-09 | Vale et al. reported a narrow, temperature-independent component attributed to defects | 1 | Partially Supported | Minor | High |
| B-10 | Quasi-2D fluctuations above TN driven by strong XY anisotropy | 1 | Partially Supported | Minor | High |
| C-01 | Lattice parameters evolve continuously | 1 | Supported | none | High |
| C-02 | Distinct anomaly of the c axis between 200 and 240 K | 2 | Partially Supported | Minor | Medium |
| C-03 | Rotation, Ir-O-Ir angle and Ir-O1 bond change below ~250 K | 2 | Partially Supported | Major | Medium |
| C-04 | Ir-O1 expansion coefficient has a minimum precisely at TN | 2 | Partially Supported | Minor | Medium |
| C-05 | Dip at 210 K matches the 3D crossover, with Ehrenfest correlation to Cmag and dchi/dT | 2 | Unsupported | Minor | Medium |
| C-06 | Octahedral rotation as a direct indicator of the magnetic configuration | 2 | Partially Supported | Minor | Medium |
| C-07 | Fit of the rotation change gives TN = 243 K and beta = 0.186 | 2 | Partially Supported | Major | Medium |
| C-08 | structural distortions scale quadratically with the magnetic order parameter (headline) | 2 | Partially Supported | Major | Medium |
| C-09 | the lattice distortion inherits the 2D XY-like critical behavior (headline) | 2 | Partially Supported | Major | Medium |
| C-10 | c-axis strain follows (TN-T)^(2 beta) with beta = 0.258 and is quadratic in M | 2 | Unsupported | Major | Medium |
| C-11 | In-plane contraction enhances 5d-2p overlap | 2 | Unsupported | Minor | Medium |
| C-12 | System lies near the ab-canted / c-collinear phase boundary | 2 | Partially Supported | Minor | Medium |
| D-01 | Two distinct timescales in the (1 2 0) XPCS at 100 K (headline) | 2 | Partially Supported | Major | Medium |
| D-02 | Compressed exponents of 1.3 to 2.4 at 100 K | 1 | Supported | none | Medium |
| D-03 | Slow channel is 3D, fast channel is 2D XY-like critical (headline) | 2 | Partially Supported | Major | Medium |
| D-04 | Exponent gamma > 1 in all cases (headline) | 2 | Partially Supported | Major | Medium |
| D-05 | Critical slowing down of the (3 2 -4) dynamics towards T3D (headline) | 2 | Partially Supported | Major | Medium |
| D-06 | (3 2 -4) and (1 2 0) dynamics are comparable | 2 | Partially Supported | Minor | Medium |
| D-07 | gamma > 1 signifies collective, jamming relaxation | 2 | Partially Supported | Major | Medium |
| D-08 | Average exponent is about 1.8 | 1 | Supported | none | Medium |
| D-09 | 2D recovers faster than 3D, as in tr-RIXS | 1 | Partially Supported | Minor | High |
| E-01 | Landau minimisation gives strain proportional to M squared | 1 | Supported | none | High |
| E-02 | Magnetostriction is highly anisotropic in Sr2IrO4 | 1 | Unsupported | Minor | Low |
| E-03 | Eq. 4: linear response gives the cross-correlation | 1 | Supported | none | Medium |
| E-04 | Eq. 4 is a rigorous foundation for interpreting the XPCS dynamics | 2 | Unsupported | Major | High |
| E-05 | g = 0 forces gamma = 1; independent channels give gamma < 1 | 2 | Unsupported | Major | Medium |
| E-06 | g > 0 creates elastic dipoles and a jammed collective network | 2 | Unsupported | Major | Medium |
| E-07 | Cipelletti-Bouchaud model forces gamma about 1.5 | 1 | Partially Supported | Minor | Medium |
| F-01 | Equilibrium magneto-structural dynamics in Sr2IrO4 remain unexplored | 1 | Supported | none | Low |
| F-02 | Spin-orbit coupling and local distortions as the mechanism of the dynamics (headline) | 3 | Unsupported | Critical | Medium |
| F-03 | Octahedral distortions imprint critical magnetic fluctuations on the lattice (headline) | 3 | Unsupported | Critical | High |
| F-04 | Corner-sharing IrO6 network mediates a collective, coupled response | 2 | Unsupported | Major | Medium |
| F-05 | Slow-jammed fluctuations from discrete domain-wall rearrangements | 2 | Unsupported | Major | Medium |
| F-06 | Dynamics align with time-resolved REXS, magneto-optical and reflectivity results | 1 | Unsupported | Minor | Medium |
| F-07 | Approach gives insight into correlated fluctuations across scales | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

All sources are those the review opened or recorded. Reference-list entries are cited in the text by their paper numbers [n]; the citation ids below are the review's own.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. G. Vale et al., Importance of XY anisotropy in Sr2IrO4 revealed by magnetic critical scattering experiments, Phys. Rev. B 92, 020406(R) (2015) (arXiv:1506.07720) | full_text | confirmed |
| C-002 | S. Fujiyama et al., Two-Dimensional Heisenberg Behavior of Jeff=1/2 Isospins in the Paramagnetic State of the Spin-Orbital Mott Insulator Sr2IrO4, Phys. Rev. Lett. 108, 247212 (2012) (arXiv:1203.1983) | full_text | confirmed |
| C-003 | F. Ye et al., Magnetic and crystal structures of Sr2IrO4: A neutron diffraction study, Phys. Rev. B 87, 140406(R) (2013) (arXiv:1302.2890) | full_text | confirmed |
| C-004 | M. P. M. Dean et al., Ultrafast energy- and momentum-resolved dynamics of magnetic correlations in the photo-doped Mott insulator Sr2IrO4, Nat. Mater. 15, 601 (2016) (arXiv:1604.02439) | full_text | confirmed |
| C-005 | O. G. Shpyrko et al., Direct measurement of antiferromagnetic domain fluctuations, Nature 447, 68 (2007) (arXiv:cond-mat/0702265) | full_text | confirmed |
| C-006 | J.-P. Bouchaud and E. Pitard, Anomalous dynamical light scattering in soft glassy gels, Eur. Phys. J. E 6, 231 (2001) (arXiv:cond-mat/0107465) | full_text | confirmed |
| C-007 | H. Liu and G. Khaliullin, Pseudo-Jahn-Teller Effect and Magnetoelastic Coupling in Spin-Orbit Mott Insulators, Phys. Rev. Lett. 122, 057203 (2019) (arXiv:1808.06919) | full_text | confirmed |
| C-008 | J. Porras et al., Pseudospin-lattice coupling in the spin-orbit Mott insulator Sr2IrO4, Phys. Rev. B 99, 085125 (2019) (arXiv:1808.06920) | full_text | confirmed |
| C-009 | G. Jackeli and G. Khaliullin, Mott Insulators in the Strong Spin-Orbit Coupling Limit: From Heisenberg to a Quantum Compass and Kitaev Models, Phys. Rev. Lett. 102, 017205 (2009) (arXiv:0809.4658) | full_text | confirmed |
| C-010 | P. Liu et al., Anisotropic magnetic couplings and structure-driven canted to collinear transitions in spin-orbit coupled Sr2IrO4 (listed as refs. [13] and [40]), Phys. Rev. B 92, 054428 (2015) (arXiv:1503.06753) | full_text | confirmed |
| C-011 | J. M. Kosterlitz, The critical properties of the two-dimensional xy model, J. Phys. C 7, 1046 (1974) (doi:10.1088/0022-3719/7/6/005) | abstract | confirmed |
| C-012 | S. D. Wilson et al., Neutron diffraction study of the magnetic and structural phase transitions in BaFe2As2, Phys. Rev. B 79, 184519 (2009) (doi:10.1103/PhysRevB.79.184519) | abstract | confirmed |
| C-013 | S.-W. Chen et al., Jamming Behavior of Domains in a Spiral Antiferromagnetic System, Phys. Rev. Lett. 110, 217201 (2013) (doi:10.1103/PhysRevLett.110.217201) | abstract | confirmed |
| C-014 | R. Kukreja et al., Orbital Domain Dynamics in Magnetite below the Verwey Transition, Phys. Rev. Lett. 121, 177601 (2018) (doi:10.1103/physrevlett.121.177601) | abstract | confirmed |
| C-015 | J. Vale et al., Critical fluctuations in the spin-orbit Mott insulator Sr3Ir2O7, J. Phys.: Condens. Matter 31, 185803 (2019) (doi:10.1088/1361-648x/ab0471) | abstract | confirmed |
| C-016 | A. Zafar et al., When spin-orbit coupling meets local lattice distortions in Mott-like insulator iridates (title truncated in the record), Phys. Rev. Res. 8, L032024 (2026) (doi:10.1103/g3cv-g5zj) | abstract | confirmed |
| C-017 | J. Li et al., Recovery of photoexcited magnetic ordering in Sr2IrO4, J. Phys.: Condens. Matter 31, 255801 (2019) (doi:10.1088/1361-648x/ab123d) | abstract | confirmed |
| C-018 | P. Sharma et al., Synthesis and structural link to the electronic and magneto-transport properties of spin-orbit Mott insulator Sr2IrO4, J. Phys.: Condens. Matter 34, 435402 (2022) (doi:10.1088/1361-648x/ac8961) | abstract | confirmed |
| C-019 | A. Madsen, R. L. Leheny, H. Guo, M. Sprung and O. Czakkel, Beyond simple exponential correlation functions and equilibrium dynamics in x-ray photon correlation spectroscopy, New J. Phys. 12, 055001 (2010) (doi:10.1088/1367-2630/12/5/055001) | abstract | confirmed |
| C-020 | B. H. Toby, R factors in Rietveld analysis: How good is good enough?, Powder Diffr. 21, 67 (2006) (doi:10.1154/1.2179804) | abstract | confirmed |
| C-021 | L. B. McCusker, R. B. Von Dreele, D. E. Cox, D. Louer and P. Scardi, Rietveld refinement guidelines, J. Appl. Cryst. 32, 36 (1999) (doi:10.1107/s0021889898009856) | abstract | confirmed |
| C-022 | I. K. Robinson, D. Yang, R. Harder and D. Sheyfer, Spatiotemporal migration of antiferromagnetic domain walls in Sr2IrO4, Phys. Rev. B (2026) (doi:10.1103/f939-clb5) | abstract | confirmed |
| C-023 | E. M. Parschke, W.-C. Chen, R. Ray and C.-C. Chen, Evolution of electronic and magnetic properties of Sr2IrO4 under strain, npj Quantum Mater. 7, 90 (2022) (doi:10.1038/s41535-022-00496-w) | abstract | confirmed |
| C-024 | A. Singh et al., Scaling of domain cascades in stripe and skyrmion phases, Nat. Commun. 10, 1988 (2019) (doi:10.1038/s41467-019-09934-z) | abstract | confirmed |
| C-025 | Z. Tumbleson et al., Thermodynamic phase transitions of nematic order in magnetic helices, Sci. Adv. 11, eadt5680 (2025) (doi:10.1126/sciadv.adt5680) | abstract | confirmed |
| C-026 | M. Frey et al., Liquid-like versus stress-driven dynamics in a metallic glass former observed by temperature scanning XPCS (title truncated in the record), Nat. Commun. 16, 4429 (2025) (doi:10.1038/s41467-025-59767-2) | abstract | confirmed |
| C-027 | L. Cipelletti, S. Manley, R. C. Ball and D. A. Weitz, Universal Aging Features in the Restructuring of Fractal Colloidal Gels, Phys. Rev. Lett. 84, 2275 (2000) (doi:10.1103/physrevlett.84.2275) | abstract | confirmed |
| C-028 | D. Afanasiev et al., Ultrafast Spin Dynamics in Photodoped Spin-Orbit Mott Insulator Sr2IrO4, Phys. Rev. X 9, 021020 (2019) (doi:10.1103/PhysRevX.9.021020) | metadata | unverified |
| C-029 | A. M. M. Abeykoon et al., Evidence for Short-Range-Ordered Charge Stripes Far above the Charge-Ordering Transition in La1.67Sr0.33NiO4, Phys. Rev. Lett. 111, 096404 (2013) (doi:10.1103/PhysRevLett.111.096404) | abstract | confirmed |
| C-030 | S. Chikara et al., Giant magnetoelectric effect in the Jeff=1/2 Mott insulator Sr2IrO4, J. Appl. Phys. 107, 09D910 (2010) (doi:10.1063/1.3362912) | abstract | confirmed |
| C-031 | S. Zhou et al., Correlation Effects and Hidden Spin-Orbit Entangled Electronic Order in Parent and Electron-Doped Iridates Sr2IrO4, Phys. Rev. X 7, 041018 (2017) (doi:10.1103/PhysRevX.7.041018) | abstract | confirmed |
| C-032 | W. Gotze and M. Sperl, Logarithmic relaxation in glass-forming systems, Phys. Rev. E 66, 011405 (2002) (doi:10.1103/PhysRevE.66.011405) | metadata | unverified |
| C-033 | M. K. Crawford et al., Structural and magnetic studies of Sr2IrO4, Phys. Rev. B 49, 9198 (1994) (doi:10.1103/PhysRevB.49.9198) | metadata | unverified |
| C-034 | G. Cao and P. Schlottmann, The challenge of spin-orbit-tuned ground states in iridates: a key issues review, Rep. Prog. Phys. 81, 042502 (2018) (doi:10.1088/1361-6633/aaa979) | metadata | unverified |
| C-035 | S. Sharma et al., Magnetostriction of AlFe2B2, Phys. Rev. Mater. 5, 064409 (2021) (doi:10.1103/PhysRevMaterials.5.064409) | abstract | confirmed |

Citation verification: partial. Four sources (C-028, C-032, C-033, C-034) were confirmed at the level of the bibliographic record only and are marked unverified; none carries a negative verdict on its own.

## Appendix C: Limits of this review

- One agent ran all phases in one context; there is no sub-agent, so Phase 7 was not done in a fresh context.
- Supplementary material was read as the arXiv ancillary file; no raw data, code or diffraction patterns were available. All values read from figures (error bars, pixel scale, lag windows, scatter) are estimates from page renderings, with about 10 % uncertainty, and are marked as such.
- Full text was opened for ten sources; the rest were read at abstract or record level. The full text of Madsen et al. (2010) could not be opened (access block), so the benchmark P-25 is partly an unverified judgement; Rietveld benchmarks were read at abstract level. [64], [39], [44], [51] and the books [28], [30], [57] were not opened.
- A literature search for prior equilibrium XPCS on Sr2IrO4 was limited, so F-01 carries Low confidence.
- Earlier in the run, the output of one command ended with agent-proxy connection-failure lines for www.dora.lib4ri.ch and linkinghub.elsevier.com that this review did not initiate and cannot explain; they did not change any result. The publisher page for Madsen et al. (2010) returned an access block. The run was interrupted once by a usage limit and resumed (see 07_verification.md).
- No person has checked this draft.
