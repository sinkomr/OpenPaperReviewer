# Review of "Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2IrO4"

| | |
|---|---|
| Paper | arXiv:2611.28395, version v2 (revised 26 Nov 2026); main text (11 pages) and the ancillary supplement (13 pages) |
| Notices on the paper | none found (the arXiv landing page of v2 was opened: no correction, withdrawal or expression of concern) |
| Review | standard; 2026-12-15 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 (commit e9d91da), modified for an ablation test: all technique and claim checklist cards were removed and only the seven core cards were used; see `prompt.md` |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: max |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

Citation verification: partial (22 of 50 outside sources were opened and verified, 4 of them after correcting an earlier description; 28 remain unverified and are listed in Appendix B).

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. It was run in a single agent with no sub-agents, so the verification phase was not done in a fresh context (see Appendix C and `07_verification.md`).

## 1. Summary

The paper combines resonant X-ray diffraction (RXD) near the Ir L3 edge, powder X-ray diffraction and X-ray photon correlation spectroscopy (XPCS) on Sr2IrO4. It claims that a weak narrow component of the (1 2 0) magnetic reflection that persists to about 243 K shows 2D XY-like criticality (C-09); that the octahedral rotation and the c-axis anomaly "scale quadratically with the magnetic order parameter" and that the lattice distortion "inherits" that criticality (E-03, E-04); that XPCS shows a slow (3D-like) and a fast (2D XY-like) relaxation channel with compressed-exponential decays and critical slowing down (F-04, F-07, F-09, G-01); and that spin-orbit coupling and local distortions are the mechanism, with distortions "dynamically imprinting" critical magnetic fluctuations onto the lattice (G-08, G-09), which the title condenses to "Criticality Driving ... Dynamics" (H-02). What holds is a descriptive layer: a weak narrow (1 2 0) component to about 243 K beside a broad one that vanishes near 226 K together with the (3 2 -4) reflection (C-01, C-11), smooth lattice parameters with a rotation and c-axis response that sets in near 240-245 K (D-01 and, in narrower form, D-02 to D-06), and speckle decays with two times at 100 K and a time that grows between 200 and 220 K (F-02, F-03, F-05, F-06). What does not hold is the causal chain built on it: the quadratic coupling is assumed in the fit and disagrees with the paper's own exponents (E-03), the XPCS decays have no static reference or drift control (F-01), and no measurement links the dynamics to the lattice or to spin-orbit coupling or shows lattice fluctuations (G-08, G-09), so the title's "driving" is not shown (H-02). The single most important reason is that the central link, between a static lattice response and the magnetic dynamics, is argued but never measured or tested against ordinary alternatives.

**In plain language.** Sr2IrO4 is a layered magnet in which the magnetic moments and the crystal lattice are known to be tied together. The authors measured how the magnetic order and the crystal structure change with temperature, and used a coherent X-ray beam to watch magnetic domains rearrange slowly. The measurements are a useful description: a weak, narrow magnetic signal survives above the temperature at which full three-dimensional order sets in, the oxygen octahedra start to rotate more near the same temperature, and the magnetic speckle pattern changes on time scales of seconds to hours. But the paper says more than its data show. It does not test whether the lattice change follows the magnetic order in the claimed way, does not check that the slow speckle changes are not instrument or temperature drift, and does not measure the lattice's own motion, so the statement that lattice distortions drive the magnetic dynamics remains a hypothesis.

## 2. What the paper establishes

Counts: 8 Supported, 35 Partially Supported, 16 Unsupported, 0 Contradicted, 1 Cannot Evaluate (60 claims). Severities of the findings: Critical 5, Major 27, Minor 18, Cosmetic 2. The verdicts are not summed into a score.

**Claims that stand as written (8).**
- A-01: the canted antiferromagnetic ground state, with a staggered canting of about 13 degrees; this is carried by the cited neutron and theory papers (C-003, C-016, C-017), not by new data.
- B-02: the magnetic Bragg intensity is proportional to the square of the staggered moment, a standard approximation used consistently in Eq. 3.
- C-01: the (3 2 -4) intensity falls to near zero at about 226 K, in line with published ordering temperatures of 224-228.5 K (C-001, C-002, C-003); the data stop at 227 K.
- C-11: the width of the narrow (1 2 0) component is nearly temperature independent up to 240 K (a description of Fig. 2(b)).
- D-01: the lattice parameters a and c evolve continuously between 375 and 15 K.
- F-03: at 100 K the fast-decay weight rises and the slow plateau falls from region Q1 to Q3 of the (1 2 0) profile.
- F-05: the (3 2 -4) intensity correlations are nearly static at 170-190 K and decorrelate on warming.
- F-06: the fitted exponents for (3 2 -4) lie between 1.7 and 2.1 (with the processing caveats of F-04).

**Claims that stand in a narrower form (35).** The narrower statements the evidence supports are these.
- Magnetic order (RXD): a weak narrow (1 2 0) component with intensity exponent 2 beta1 = 0.50 +/- 0.12 is present to 240-243 K while the broad component and the (3 2 -4) reflection vanish near 226 K (C-02, C-03, C-07). The exponent is compatible with 2D XY with fourfold anisotropy and with neighbouring classes (C-08, C-09). A two-term power law describes the (1 2 0) intensity (C-04) and the broad-component width changes character between 205 and 210 K (C-10). The (3 2 -4) exponent 0.334 +/- 0.007 is within 2.1 standard errors of 3D XY but far from published values for the same order parameter, and beta2 = 0.36 +/- 0.08 fits the 3D classes among others (C-05, C-06).
- Structure: a weak anomaly in c(T) between 200 and 300 K (D-02), small changes of the refined rotation angle and basal bond length below about 245 K whose size is not secured (D-03, D-06), a minimum of the derivative of the bond length near 240 K (D-04).
- Link between the two: the onset of the rotation and c-axis anomalies near 243 and 240 K matches the narrow component's TN of 244 +/- 0.8 K, which is the best evidence in the paper for a connection to the in-plane order; canting and rotation are locked statically in the ordered state (E-01, E-04, E-05, E-07); the Landau form is the standard result but the fitted exponents are not its prediction (E-02).
- Dynamics: g-infinity = 1 is the right limit for fully decorrelating data (B-05); two decay steps are visible at 100 K, with a slow time of the order of the record (F-02), compressed fit values between 1.27 and 2.45 (F-04), a time that rises from 217 to 658 s between 200 and 220 K (F-07), and similar exponents for the two reflections (F-08); the ISFs differ between regions and temperatures (F-09), and the slow-to-3D, fast-to-2D assignment is a hypothesis whose ordering agrees with a photoexcitation study (G-01, G-02); compressed decays are one accepted reading of collective relaxation (G-03, G-07, G-10).
- Background, methods and framing: quasi-2D fluctuations above TN and XY anisotropy are documented for the compound (A-02); pseudospin-lattice coupling is documented beyond the static state through the spin gap and phonons (A-03); Vale et al. did attribute a sharp component to defects (A-04); resonant diffraction and XPCS used one single crystal (B-01); the (3 2 -4) reflection plausibly tracks 3D order (B-03); the two probes together span wide length and time scales (H-04).

**Methods done well** (Topics 1, 2, 5 and 8 in Section 7). Two reflections with different out-of-plane sensitivity are followed through many temperatures with the transition temperature as a free parameter and uncertainties on the exponents; raw rocking curves and raw g2 are shown in the supplement for part of the data; the supplement describes the XPCS workflow (percentile-based regions of interest, multi-tau correlation) and gives the Landau and linear-response derivations in full; the (3 2 -4) curves at 170-190 K stay near unity, which shows that the setup was stable at those temperatures; and panels shown in two places (Fig. 4(h) and SM Fig. 11; Fig. 4(e-g) and SM Fig. 7) show the same measurement at different processing stages and are not offered as independent evidence.

## 3. Main problems

### 3.1 Critical

**3.1.1 The quadratic coupling is assumed, not tested (E-03; also E-06 and E-08; blocks H-02).** The abstract, Introduction and Sec. IV.B.2 state that structural distortions "scale quadratically with the magnetic order parameter". Table II fits the rotation change as (TN - T) to the power 2 beta with beta = 0.186 +/- 0.022, so the quadratic form is built into the fit. If the rotation scales as M to the power n, the paper's exponents give n = 1.49 +/- 0.40 against the narrow component (compatible with 1 and with 2) and 1.1 +/- 0.13 against the bulk exponent of 0.334; the rotation's 0.372 +/- 0.044 is 6.4 standard errors away from the 0.668 +/- 0.014 that quadratic scaling with the (3 2 -4) order parameter would give, and the paper's own SM derivation implies a strain exponent of 1, 14 standard errors from 0.372 (my recomputation under stated assumptions). The Landau source cited for the expectation (Wilson et al., C-020) tests it by plotting one distortion against the other and found the opposite of the expected form in its own material. No plot of rotation against measured intensity is given, and the c-axis fit is made to a normalised slope ratio, not to a strain (E-08). Evidence: Sec. IV.B.2, Tables I and II, Fig. 3(a, c), SM Sec. II (Eq. 13), Topic 4. What would resolve it: rotation and c-axis strain plotted against the measured magnetic intensity from the same crystal over the same temperatures, with a straight-line test through zero and TN fixed.

**3.1.2 The XPCS decays are assumed to be equilibrium thermal evolution of domain walls (F-01; affects F-04, F-07, F-09, G-01, G-03).** The statement "In thermodynamic equilibrium, thermal fluctuations drive the temporal evolution of these domain wall boundaries" is supported only by a stationary mean intensity (SM Sec. I) and one hour of equilibration. No static reference, attenuation series, repeat run or two-time map is reported. The two XPCS studies the paper cites for the method both used static controls: lattice Bragg speckle that stayed static for 5 h (Shpyrko et al., C-005) and a specular reflection used as the static reference, with the charge-density-wave domains found static for 2.75 h (Chen et al., C-006). Beam heating, temperature drift near the transition (where the (3 2 -4) intensity changes strongly with temperature), mechanical drift and ageing are not excluded; the static curves at 170-190 K argue against a global instrument drift but not against thermal drift at 200-220 K. The processing adds to the concern: a background image is subtracted and intensities are shifted by their minimum (SM Sec. I), contrasts are 0.3-1.2 percent, and a stationary mean intensity does not show a stationary speckle pattern. What would resolve it: a static reference in the same runs, an attenuation series and repeat runs (Topic 5).

**3.1.3 The proposed mechanism was not tested (G-08, headline; with G-04, G-05, G-06).** "These findings suggest the role of spin-orbit coupling and local structural distortions as the possible mechanism" combines static lattice data (Fig. 3), magnetic speckle only (Fig. 4) and an interaction model (Eq. 4) that does not produce the measured quantity (G-06). No measurement varies or isolates the putative cause: no lattice dynamics, no strain, field or pressure dependence, no comparison material with weak spin-orbit coupling. Compressed, thermally activated domain dynamics were reported in chromium, an itinerant antiferromagnet with weak spin-orbit coupling (C-005), so the shape of the decay does not need spin-orbit coupling. What would resolve it: XPCS at a structural reflection, a strain or pressure dependence of tau, or a weak-spin-orbit isostructural comparison.

**3.1.4 "Dynamically imprinting" critical fluctuations onto the lattice has no data behind it (G-09, headline).** The Conclusions state that "static and time-resolved measurements" show distortions "structurally locked to the canting of pseudospins, dynamically imprinting critical magnetic fluctuations onto the lattice framework". The measurements are static powder diffraction (Fig. 3) and steady-state XPCS of magnetic reflections (Fig. 4); no canting angle and no structural quantity was measured as a function of time. The static locking is taken from the literature (C-016, C-017). What would resolve it: XPCS or time-resolved diffraction at a structural Bragg peak showing lattice fluctuations that follow the magnetic ones.

**3.1.5 The title's causal claim (H-02, headline; blocked by E-03, G-08 and G-09).** "Criticality Driving ... Dynamics" asserts that (a) intertwined magnetic and structural criticality exists, (b) heterogeneous pseudospin dynamics exist and (c) (a) drives (b). Parts of (a) and (b) are shown in narrower form (Section 2), but nothing in the paper varies the putative cause (c). The paper's own wording elsewhere is cautious ("suggest", "possible mechanism", "highly suggestive rather than definitive"), which is weaker than the title. What would resolve it: the tests under 3.1.1, 3.1.3 and 3.1.4.

### 3.2 Major

#### 3.2.1 The two-component (1 2 0) description and its exponents (B-03, B-04, C-03, C-04, C-05, C-07, C-09; Topics 1 and 2)

The (1 2 0) profile is split into a narrow and a broad component, and the narrow one is read as intrinsic, in-plane, long-range order with 2D XY-like criticality. No L scan separates rod-like from point-like scattering (B-03). The background subtraction cannot be reproduced (reference temperature not given; direction reversed in the text; a free constant also fitted) and the narrow-component result rests on points at 3-11 percent of the low-temperature value above T3D (B-04). Eq. 3 has seven free parameters for about 19 points, and the two quoted T3D values (225 and 227 K, each +/- 0.03 K) are 47 quoted standard errors apart (C-04). The narrow component is not shown to be intrinsic against the defect reading of the closest prior study (Vale et al., C-001), and its constant width does not look like critical scattering (C-03, C-09). beta1 = 0.25 +/- 0.06 lies 0.3 standard errors from 2D XY (0.231) but 1.3 from 3D Ising, 1.6 from 3D XY and 2.0 from 3D Heisenberg, so it does not select a class (C-07, C-09). The (3 2 -4) exponent of 0.334 +/- 0.007, from about 11 points out to T/T3D = 0.44, is 17, 12.6 and about 7 combined standard errors above the published 0.195(4), 0.18(1) and 0.18(2) for the same order parameter (C-001, C-003, C-004), a difference the paper does not mention (C-05). What would resolve it: L scans, a second crystal and thermal cycling, separate areas for the two components, refits with other references, windows and TN fixed, and corrections to scaling (C-015).

#### 3.2.2 The structural quantities and their link to the order parameter (D-03, D-06, D-07, E-01, E-02, E-04, E-05, E-06, E-08; Topics 3 and 4)

The rotation angle, bond length and bond angle come from a Rietveld refinement with no stated protocol or uncertainties, a goodness of fit of 61.8-66.4, a negative Sr displacement parameter at 15 K and one shared displacement value for the two oxygen sites from 100 K (SM Table I). Angles and distances recomputed from SM Table I differ from Fig. 3 by about 3 degrees in the bond angle, 1.1-1.6 degrees in the rotation and 0.01 Angstrom in the bond length, and the rise of the rotation between 300 and 200 K differs by a factor of about 1.8 (D-03, D-06; my recomputation under stated assumptions). The c-axis strain is defined against a straight baseline fitted above 340 K that leaves the data about 100 K above TN, and the plotted quantity is a normalised slope ratio (D-07, E-08). Canting-rotation locking is static (E-01); the Landau minimisation gives beta = 1/2, not the fitted free exponent (E-02, E-06); and the class assignments (E-04, E-05) presuppose the quadratic coupling of 3.1.1, since 0.186 lies in the XY-h4 window 0.125-0.23 but with linear coupling the same data give 0.372, which matches 3D XY. What would resolve it: the refinement protocol and uncertainties, a neutron or single-crystal check of the rotation, a physical baseline for c(T), and the plot of 3.1.1.

#### 3.2.3 XPCS processing, fits and reading of the decays (B-05, F-02, F-04, F-07, F-09, G-01, G-03; Topics 5 and 6)

The baseline g-infinity is set to 1 for curves without a plateau, although the paper's own SM Fig. 9 baselines lie 9.6, 6.2, 1.5 and 0.4 contrasts above 1 at 200-220 K (B-05). At 100 K the slow times (950, 1500 and 3000 s) are 0.5, 0.8 and 1.7 times the 1800 s record and about 40 percent of the contrast remains at the longest delay (F-02). The fitted exponents come from background-subtracted, offset-shifted intensities; the supplementary fits at 200-205 K return values such as 1.88 +/- 1.88 and 3.0 +/- 14.5 with times pinned at round numbers, and an exponent near 2 is also the signature of steady drift (F-04). The rise of tau from 217 to 658 s rests on four points, tau is static at 170-190 K and shortest near 200 K, and a power law and an Arrhenius form fit equally well (F-07). "Multiscale" rests on two fit times, one at the length of the record, and no q dependence of tau is shown (F-09). The slow-to-3D and fast-to-2D assignment is made at 100 K, where nothing is critical, and could not be tested at 200-205 K, where the 2D component should dominate (G-01); stress-driven collective relaxation is one reading of gamma > 1, but drift and a velocity distribution give the same shape and none is excluded (G-03). What would resolve it: the controls of 3.1.2, fits with a free baseline, tau against q, and more temperatures on both sides of T3D.

#### 3.2.4 Theory and the statements built on it (G-04, G-05, G-06, G-07; Topic 7)

Eq. 4 is a first-order frequency-domain spin-lattice cross-correlator; it contains no relaxation function, tau or gamma, and XPCS measures a spin-spin intensity correlation (G-06). That uncoupled subsystems must give gamma = 1 (G-04) and that spin reorientations form "a jammed, collective network" of elastic dipoles (G-05) are asserted by analogy with soft matter. The Bouchaud-Pitard model (C-007) gives an exponent of 3/2 only in an early-time regime, 5/4 in an intermediate regime and a pure exponential asymptotically, and a related experiment finds a relaxation time proportional to 1/q (C-008); the paper's gamma averages 1.8, more than ten quoted standard errors above 1.5 for (3 2 -4) (G-07). What would resolve it: a derivation of a relaxation function from the model, constrained by the static data, and a comparison of its predictions with gamma, tau and their dependence on Q and temperature.

## 4. Minor and cosmetic points

Minor:
- A-02: quasi-2D fluctuations above TN are reported by both cited papers and XY anisotropy is documented for the compound (C-018), but "driven by strong XY anisotropy" rests on one paper (C-001); the other reads its data as isotropic 2D Heisenberg (C-002).
- A-03: the cited reviews document pseudospin-lattice coupling beyond the static state (spin gap, phonons; C-018) but not fluctuations that "dictate" the dynamics; the Introduction later calls this unexplored (H-03).
- A-04: Vale et al. (C-001) attribute a sharp extra component just above TN to defects; they do not report a temperature-independent narrow width below TN as described.
- B-01: "total scattering measurements on single crystals" is inexact: the powder was ground from the same batch, only Rietveld results are shown, and no pair distribution function appears.
- C-02: "robust" overstates a component at 3-11 percent of its low-temperature intensity; [14] is theory and [24] reports diffuse scattering.
- C-06: beta2 = 0.36 +/- 0.08 is compatible with 3D XY and 3D Heisenberg but also with other classes and cannot confirm three-dimensional criticality.
- C-08: beta1 is close to the 2D XY value as it is to neighbouring classes; [24] gives no exponent.
- C-10: T2D-3D of about 210 K is where two fitted forms of the broad-component width meet, with no uncertainty; the Fig. 3 caption calls the same temperature "T3D".
- C-12: nu of about 0.69 is a power law drawn through about eight widths with no function, range or uncertainty, and the related source [19] (C-010) concerns the distribution of fluctuations in a 2D XY system, not rocking-curve widths.
- C-13: the meaning given to an intermediate nu (an evolving anisotropy) is asserted.
- D-02: c(T) has a weak shoulder and a reduced slope across 200-300 K; it is not tied to TN.
- D-04: the minimum of the bond-length derivative at 240 K is resolved only to the 5 K grid; "precisely" overstates it.
- D-05: the "second dip" at 210 K is a single point, about twice the scatter of the series.
- E-07: the relevance of the XY-h4 model is asserted; cited work indicates the in-plane anisotropy is not simply fourfold (C-011, C-018).
- F-08: the exponents of the two reflections are similar, but the times differ by a factor of 1.4-14 at temperatures 100 K apart.
- G-02: the ordering of fast 2D and slow 3D recovery agrees with the photoexcitation study (C-009), but the process and the time scales (picoseconds against 10^1 to 10^3 s) differ.
- G-10: compressed relaxation is documented in several systems but is not universal, and one of the six sources cited (C-006) reports static domains.
- H-03 (Cannot Evaluate): novelty cannot be judged from the paper; four of my own keyword searches on arXiv found no earlier XPCS study of Sr2IrO4, which is weak evidence of absence.

Cosmetic:
- H-01: the motivational opening of the abstract has no citation; no conclusion depends on it.
- H-04: the combination of probes spans wide length and time scales; insight into correlated materials in general is asserted.

Presentation and record points (no claim): the main text cites "SM Fig. S6" for a 100 K profile that SM Fig. 6 does not show and an SM caption reads "Fig. ??"; the Fig. 3(c) ordinate is labelled as a derivative in Angstrom per K but runs from 0.84 to 1.33; points at 230-237 K in Fig. 2(b) are labelled Pk2 although the text says Pk2 disappears above 225 K; SM Table I has a typo ("0.0.547509") and no uncertainties; references [13] and [40] are the same paper; [62] and [63] do not resolve to the papers cited (Section 6).

## 5. Concerns raised at intake

None. This was a standard review and no concerns were given.

## 6. References

Details are in `04_references/`; the index there lists every reference file with its citation verdict.

- **Support in part (narrower statement or other system).** Vale et al. [25] (C-001), Fujiyama et al. [24] (C-002), Ye et al. [18] (C-003), Dhital et al. [17] (C-004), Shpyrko et al. [48] (C-005), Bouchaud and Pitard [61] (C-007), Ramos and Cipelletti [60] (C-008), Dean et al. [50] (C-009), Porras et al. [20] (C-011), Jackeli and Khaliullin [14] (C-016), Liu et al. [13]/[40] (C-017), Bertinshaw et al. [3] (C-018), Wilson et al. [41] (C-020), Fluerasu et al. [52] (C-022). The deep-dive files state for each what the source reports and what the paper takes from it; the main points are that [25] describes a sharp extra component only just above TN and attributes it to defects (A-04, C-03, C-09), that [24] reads its paramagnetic data as isotropic 2D Heisenberg and gives no exponent (A-02, C-08), that [14] is theory (C-02), and that [50] is a photoexcitation experiment (G-02).
- **Do not support the statement they are cited for.** Bramwell et al. [19] (C-010) concerns the distribution of order-parameter fluctuations in a 2D XY system, not widths of rocking curves (C-12). Witczak-Krempa et al. [1] (C-019): a full-text read and keyword search found no statement on spin-lattice fluctuations dictating dynamics (A-03). Zhou et al. [31] (C-041) is a theory of electronic order and says nothing on what (1 2 0) probes (B-03).
- **Contradicts.** Chen et al. [53] (C-006) report that the charge-density-wave domains of La1.875Ba0.125CuO4 are strikingly static for up to 2.75 hours, a null result, yet it is cited among sources for "a universal signature of such collective relaxation" (G-10).
- **Could not be read.** Only the bibliographic record was reached for Zafar et al. [38] (C-023, which shares an author with the reviewed paper and is cited for D-02, G-08 and G-09), Kosterlitz [33] (C-025), Chen et al. 2013 [47] (C-026), Kukreja et al. [49] (C-027), Cipelletti et al. [59] (C-028), Li et al. [23] (C-031) and Afanasiev et al. [64] (C-032); the books [30] (C-024), [28] (C-048) and [57] (C-049) have no reachable text; the published article [42] was not reached (the preprint C-021 has no Landau analysis and its relation to [42] is unconfirmed). Sixteen references named in the review were not opened, among them the books [28] and [57] (`04_references/ref_unopened_others.md`). No negative verdict rests on an unopened source.
- **Record problems.** [62] (Falcao et al., Phys. Rev. E 66, 011405) resolves to a different paper and [63] (El Shawish et al., Phys. Rev. Lett. 121, 177601) carries the location of [49]; neither could be matched to a paper by the named authors (C-029, C-030). [13] and [40] are the same paper. Crossref lists Publisher Corrections for [36] and [43]; their texts were not opened and no claim here depends on them.
- **Outside benchmarks (not in the paper's list), all opened.** Campostrini et al. 2006 and 2002 (C-012, C-013) for the 3D XY and Heisenberg exponents, Taroni et al. (C-014) for the 2D XY and XY-h4 values, and Pelissetto and Vicari (C-015) for corrections to scaling; all support their use here.

## 7. Methods

Eight topics were reviewed (`05_methods.md`); each is sound in part and has a gap.
1. **RXD, background subtraction and the two-component profile.** Two reflections, raw curves in the supplement and the 226 K collapse are sound; no L scan, an unreproducible subtraction, a seven-parameter fit to about 19 points and no test of the defect reading are gaps (A-04, B-03, B-04, C-03, C-04, C-07, C-09).
2. **Critical-scaling analysis.** Free TN and quoted uncertainties are sound; no window or correction test, little discriminating power for beta1, a (3 2 -4) value far from published ones and an nu without fit details are gaps (C-05 to C-10, C-12, E-04, E-05).
3. **Powder diffraction and Rietveld refinement.** Smooth a(T) and c(T) are sound; the missing protocol and uncertainties, an unphysical Table I, a mismatch with Fig. 3 and measurement on different specimens and cryostats are gaps (D-02 to D-07, E-01).
4. **Magnetoelastic argument.** The Landau derivation is standard and the onset temperatures match; the coupling order is assumed and untested (E-03, E-06, E-08).
5. **XPCS acquisition and processing.** Standard multi-tau processing and a stable setup at 170-190 K are sound; no static reference, attenuation series or repeat, g-infinity = 1, background subtraction and a small contrast are gaps (B-05, F-01 to F-09).
6. **ISF fits and time scales.** Complete decays at 200-220 K with tight printed fits are sound; slow times of the order of the record length, pinned parameters, a four-point tau(T) and no q dependence are gaps (F-02, F-04, F-07, G-07).
7. **Theory section.** Eq. 4 is consistent as a first-order result but is not connected to the measured quantity (G-04 to G-07).
8. **Consistency, uncertainties and availability.** The supplement allows recomputation and gives raw curves for some conditions; transition temperatures and labels are inconsistent, uncertainties are missing for several quantities and there is no data or code availability statement.

All 34 checklist items were answered (`05_methods.md`): 32 depart from the benchmark, one is met (P-17, separate panels show different data) and one cannot be told from the paper (P-27, refinement uncertainties). No verdict changed in Phase 5.

## 8. What would settle the open questions

Most decisive first. The smallest set that would resolve the Critical findings is items 1, 2 and 3.
1. **Rotation and c-axis strain against the measured magnetic intensity on one crystal over the same temperatures, with TN fixed.** Settles E-03 and the class statements E-04, E-05, E-06 and E-08.
2. **XPCS controls in the same runs: a static reference (structural Bragg peak or specular reflection), a beam-attenuation series, repeat runs, correlations from the full intensity and fits with free baseline and contrast.** Settles F-01 and bears on B-05, F-02, F-04, F-07, F-09, G-01 and G-03.
3. **XPCS or time-resolved diffraction at a structural Bragg peak, with a strain or pressure dependence of tau or a weak-spin-orbit isostructural comparison.** Settles G-09 and G-08 and with them H-02.
4. **L scans through (1 2 L) above and below 226 K, a second crystal, thermal cycling, separate areas for the two components, refits with other references, windows and TN fixed, and corrections to scaling.** Settles B-03, B-04, C-03, C-04, C-05, C-07, C-09 and A-04.
5. **The Rietveld protocol with uncertainties and fits, and a neutron or single-crystal check of the rotation; a physical baseline for c(T).** Settles D-03, D-06, D-07 and E-01.
6. **tau against q and more temperatures on both sides of T3D with repeats.** Settles F-07 and G-07.
7. **A relaxation function derived from the model and compared with gamma, tau and their Q and temperature dependence.** Settles G-04, G-05 and G-06.
8. **Disclosure.** A data availability statement with the integrated intensities, g2 stacks and refinement files, a consistent table of transition temperatures with their origins, corrected labels and the missing uncertainties (Topic 8).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-09: 2D XY-like behaviour near TN: d = 2 with easy-plane anisotropy | established in part. The weak narrow (1 2 0) component has exponent beta1 = 0.25 +/- 0.06 and persists to about 243 K; this fits 2D XY with fourfold anisotropy but also 2D Ising (2.1 standard errors), 3D Ising, 3D XY and 3D Heisenberg (1.3 to 2.0), and its identity as intrinsic critical order and not a defect-related fraction is not shown. |
| E-03: structural distortions scale quadratically with the order parameter | not established. The quadratic form is built into the fit (exponent written as 2 beta); the paper's own exponents disagree with quadratic scaling against the bulk order parameter by 6.4 standard errors, and no plot of rotation against measured intensity is given. |
| E-04: the lattice distortion inherits 2D XY-like critical behaviour | established in part. The rotation and c-axis anomalies set in near 243 and 240 K, matching the narrow component's TN, with exponents compatible with it; "inherits" says more than a matching exponent, and other couplings give the same numbers. |
| F-04: exponent gamma greater than 1 in all cases (compressed exponential) | established in part. Fit outputs exceed 1 (1.27 to 2.45); the compressed shape is a result of this processing (background subtraction, g-infinity = 1 for some curves, no static reference) and is not shown to belong to the sample. |
| F-07: tau increases toward T3D: critical slowing down | established in part. tau rises from 217 to 658 s between 200 and 220 K, but it is static at 170-190 K, non-monotonic, and four points cannot separate critical slowing from activation or drift. |
| F-09: XPCS reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics | established in part. The ISFs differ between three regions of one profile and between temperatures; "multiscale" rests on two fit times, the slower of the order of the record length, with no static reference, repeat or q scaling. |
| G-01: slow channel is 3D, fast channel is 2D XY-like | established in part. The fast weight rises and the slow plateau falls from Q1 to Q3 as described; assigning the slow channel to 3D and the fast to 2D XY-like correlations is a hypothesis, untested above 200 K where it should be easiest. |
| G-08: spin-orbit coupling and local distortions as the mechanism of the dynamics | not established. No measurement links the dynamics to the lattice or to spin-orbit coupling: Fig. 3 is static, Fig. 4 is magnetic only, Eq. 4 is not connected to the data, and compressed decays occur in a weak-spin-orbit antiferromagnet (Cr). |
| G-09: octahedral distortions locked to canting, imprinting critical fluctuations on the lattice | not established. The locking of canting to rotation is static and comes from the literature; no structural fluctuation or canting angle was measured, and the XPCS is a steady-state measurement. |
| H-02: title: intertwined magneto-structural criticality driving heterogeneous dynamics | not established. "Driving" is causal; the title needs E-03, G-08 and G-09, none of which is established, although static magnetostructural coupling and heterogeneous speckle dynamics are each partly shown. |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | canted antiferromagnetic ground state below TN | 1 | Supported | none | High |
| A-02 | persistent quasi-2D critical fluctuations above TN, driven by XY anisotropy | 2 | Partially Supported | Minor | Medium |
| A-03 | spin-lattice cross-coupling dictates the dynamical response (imported) | 2 | Partially Supported | Minor | Medium |
| A-04 | Vale et al. attributed a narrow component to extrinsic defects | 1 | Partially Supported | Minor | High |
| B-01 | single crystals and total scattering | 1 | Partially Supported | Minor | High |
| B-02 | magnetic Bragg intensity proportional to M squared | 1 | Supported | none | High |
| B-03 | (1 2 0) probes in-plane order, (3 2 -4) probes three-dimensional order | 2 | Partially Supported | Major | Medium |
| B-04 | subtraction of the highest-temperature intensity as reference background | 2 | Unsupported | Major | Medium |
| B-05 | asymptotic baseline g-infinity taken as unity | 2 | Partially Supported | Major | Medium |
| C-01 | three-dimensional order collapses above T3D = 226 K | 1 | Supported | none | Medium |
| C-02 | (1 2 0) component persists to about 240 K | 2 | Partially Supported | Minor | Medium |
| C-03 | long-range in-plane order below TN, then 3D order below T3D | 2 | Partially Supported | Major | Medium |
| C-04 | Eq. 3 decouples 2D-like and 3D-like correlations | 2 | Partially Supported | Major | Medium |
| C-05 | (3 2 -4) exponent consistent with the 3D XY class | 2 | Partially Supported | Major | Medium |
| C-06 | beta2 within the 3D XY and 3D Heisenberg limits, confirming 3D criticality | 2 | Partially Supported | Minor | High |
| C-07 | the narrow (1 2 0) component has beta1 of about 0.25 | 2 | Partially Supported | Major | Medium |
| C-08 | beta1 is close to the 2D XY value (0.26) | 2 | Partially Supported | Minor | High |
| C-09 | 2D XY-like behaviour near TN: d = 2 with easy-plane anisotropy | 2 | Partially Supported | Major | Medium |
| C-10 | crossover temperature T2D-3D of about 210 K | 2 | Partially Supported | Minor | Medium |
| C-11 | narrow component width nearly temperature independent | 1 | Supported | none | Medium |
| C-12 | nu of about 0.69 lies between 3D XY and 3D Heisenberg | 2 | Unsupported | Minor | Medium |
| C-13 | meaning given to the intermediate nu | 1 | Unsupported | Minor | Medium |
| D-01 | a and c evolve continuously from 375 to 15 K | 1 | Supported | none | High |
| D-02 | c-axis anomaly at 200-240 K coincides with TN | 2 | Partially Supported | Minor | Medium |
| D-03 | bond angle and basal bond length change below about 250 K | 2 | Partially Supported | Major | Medium |
| D-04 | alpha(Ir-O1) minimum precisely at TN = 240 K | 2 | Partially Supported | Minor | Medium |
| D-05 | structural leveling matches the crossover to 3D order | 2 | Unsupported | Minor | Medium |
| D-06 | rotation angle constant, then abrupt expansion below about 245 K | 2 | Partially Supported | Major | Medium |
| D-07 | out-of-plane strain from an extrapolated linear baseline | 2 | Unsupported | Major | Medium |
| E-01 | canting-rotation locking makes theta_oct a direct indicator of the magnetic configuration | 2 | Partially Supported | Major | Medium |
| E-02 | Landau relations: strain proportional to M squared | 1 | Partially Supported | Major | Medium |
| E-03 | structural distortions scale quadratically with the order parameter | 2 | Unsupported | Critical | Medium |
| E-04 | the lattice distortion inherits 2D XY-like critical behaviour | 2 | Partially Supported | Major | Medium |
| E-05 | TN = 243 K and beta = 0.186 consistent with the 2D XY h4 class | 2 | Partially Supported | Major | Medium |
| E-06 | rotation scaling supports quadratic coupling, as expected in Ginzburg-Landau theory | 2 | Unsupported | Major | Medium |
| E-07 | the 2D XY h4 model is relevant because of pseudospin-lattice fourfold anisotropy | 2 | Partially Supported | Minor | Medium |
| E-08 | c-axis strain exponent 0.258 consistent with quadratic dependence | 2 | Unsupported | Major | Medium |
| F-01 | thermal fluctuations drive the temporal evolution of domain walls | 2 | Unsupported | Critical | Medium |
| F-02 | two timescales for (1 2 0) at 100 K | 2 | Partially Supported | Major | Medium |
| F-03 | fast and slow weights shift between Q1 and Q3 | 2 | Supported | none | Medium |
| F-04 | exponent gamma greater than 1 in all cases (compressed exponential) | 2 | Partially Supported | Major | Medium |
| F-05 | (3 2 -4) nearly static at 170-190 K, then decorrelation on warming | 2 | Supported | none | Medium |
| F-06 | gamma of 1.7-2.1 for (3 2 -4) | 2 | Supported | none | Medium |
| F-07 | tau increases toward T3D: critical slowing down | 2 | Partially Supported | Major | Medium |
| F-08 | (3 2 -4) timescales and exponents comparable to the 3D-like (1 2 0) channel | 2 | Partially Supported | Minor | Medium |
| F-09 | XPCS reveals multiscale, temperature- and wave-vector-dependent magnetic dynamics | 2 | Partially Supported | Major | Medium |
| G-01 | slow channel is 3D, fast channel is 2D XY-like | 2 | Partially Supported | Major | Medium |
| G-02 | consistent with time-resolved RIXS on Sr2IrO4 | 2 | Partially Supported | Minor | High |
| G-03 | gamma > 1 means collective relaxation or pinning-induced jamming | 2 | Partially Supported | Major | Medium |
| G-04 | the uncoupled limit g = 0 gives gamma = 1 | 2 | Unsupported | Major | Medium |
| G-05 | g > 0 gives elastic dipoles and a jammed collective network | 2 | Unsupported | Major | Medium |
| G-06 | Eq. 4 as a rigorous theoretical foundation for the XPCS dynamics | 2 | Unsupported | Major | High |
| G-07 | Cipelletti-Bouchaud model forces compressed relaxation with gamma of about 1.5 | 2 | Partially Supported | Major | Medium |
| G-08 | spin-orbit coupling and local distortions as the mechanism of the dynamics | 2 | Unsupported | Critical | Medium |
| G-09 | octahedral distortions locked to canting, imprinting critical fluctuations on the lattice | 2 | Unsupported | Critical | High |
| G-10 | compressed relaxation as a widely documented universal signature | 1 | Partially Supported | Minor | Medium |
| H-01 | motivation in the first two abstract sentences | 1 | Unsupported | Cosmetic | Medium |
| H-02 | title: intertwined magneto-structural criticality driving heterogeneous dynamics | 2 | Unsupported | Critical | Medium |
| H-03 | coupled structural-magnetic criticality and domain dynamics remain unexplored | 2 | Cannot Evaluate | Minor | Low |
| H-04 | broader significance of the complementary approach | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

Citation verification: partial. 22 of the 50 entries were opened and verified (4 of them corrected after an error in an earlier draft, see `07_verification.md`); 28 are unverified (only the record, or nothing, was reached, or the relation to the cited work is unconfirmed). No entry was removed.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vale et al., Phys. Rev. B 92, 020406(R) (2015) [25 in the reviewed paper]; arxiv:1506.07720 | full_text | confirmed |
| C-002 | Fujiyama et al., Phys. Rev. Lett. 108, 247212 (2012) [24 in the reviewed paper]; arxiv:1203.1983 | full_text | corrected |
| C-003 | Ye et al., Phys. Rev. B 87, 140406(R) (2013) [18 in the reviewed paper]; arxiv:1302.2890 | full_text | confirmed |
| C-004 | Dhital et al., Phys. Rev. B 87, 144405 (2013) [17 in the reviewed paper]; arxiv:1212.1489 | full_text | corrected |
| C-005 | Shpyrko et al., Nature 447, 68 (2007) [48 in the reviewed paper]; arxiv:cond-mat/0702265 | full_text | confirmed |
| C-006 | Chen et al., Phys. Rev. Lett. 117, 167001 (2016) [53 in the reviewed paper]; arxiv:1606.04168 | full_text | corrected |
| C-007 | Bouchaud and Pitard, Eur. Phys. J. E 6, 231 (2001) [61 in the reviewed paper]; arxiv:cond-mat/0107465 | full_text | confirmed |
| C-008 | Ramos and Cipelletti, Phys. Rev. Lett. 87, 245503 (2001) [60 in the reviewed paper]; arxiv:cond-mat/0109105 | full_text | confirmed |
| C-009 | Dean et al., Nature Materials 15, 601 (2016) [50 in the reviewed paper]; arxiv:1604.02439 | full_text | confirmed |
| C-010 | Bramwell et al., Phys. Rev. Lett. 84, 3744 (2000) [19 in the reviewed paper]; arxiv:cond-mat/9912255 | full_text | confirmed |
| C-011 | Porras et al., Phys. Rev. B 99, 085125 (2019) [20 in the reviewed paper]; arxiv:1808.06920 | full_text | confirmed |
| C-012 | Campostrini et al., Phys. Rev. B 74, 144506 (2006) (outside benchmark); arxiv:cond-mat/0605083 | full_text | confirmed |
| C-013 | Campostrini et al., Phys. Rev. B 65, 144520 (2002) (outside benchmark); arxiv:cond-mat/0110336 | full_text | confirmed |
| C-014 | Taroni, Bramwell and Holdsworth, J. Phys.: Condens. Matter 20, 275233 (2008) (outside benchmark); arxiv:0802.0480 | full_text | confirmed |
| C-015 | Pelissetto and Vicari, Phys. Rep. 368, 549 (2002) (outside benchmark); arxiv:cond-mat/0012164 | full_text | confirmed |
| C-016 | Jackeli and Khaliullin, Phys. Rev. Lett. 102, 017205 (2009) [14 in the reviewed paper]; arxiv:0809.4658 | full_text | confirmed |
| C-017 | Liu et al., Phys. Rev. B 92, 054428 (2015) [13 and 40 in the reviewed paper]; arxiv:1503.06753 | full_text | confirmed |
| C-018 | Bertinshaw et al., Annu. Rev. Condens. Matter Phys. 10, 315 (2019) [3 in the reviewed paper]; arxiv:1902.04185 | full_text | confirmed |
| C-019 | Witczak-Krempa et al., Annu. Rev. Condens. Matter Phys. 5, 57 (2014) [1 in the reviewed paper]; arxiv:1305.2193 | full_text | confirmed |
| C-020 | Wilson et al., Phys. Rev. B 79, 184519 (2009) [41 in the reviewed paper]; arxiv:0903.2430 | full_text | confirmed |
| C-021 | Sharma et al., preprint arXiv:2112.15017 (possibly an earlier version of [42], J. Phys.: Condens. Matter 34, 435402 (2022); relation unconfirmed); arxiv:2112.15017 | full_text | unverified |
| C-022 | Fluerasu et al., New J. Phys. 12, 035023 (2010) [52 in the reviewed paper]; arxiv:1001.1536 | full_text | confirmed |
| C-023 | Zafar et al., Phys. Rev. Research 8, L032024 (2026) [38 in the reviewed paper]; doi:10.1103/g3cv-g5zj | metadata | unverified |
| C-024 | Goldenfeld, Lectures on Phase Transitions and the Renormalization Group (book) [30 in the reviewed paper]; no identifier | none | unverified |
| C-025 | Kosterlitz, J. Phys. C 7, 1046 (1974) [33 in the reviewed paper]; doi:10.1088/0022-3719/7/6/005 | metadata | unverified |
| C-026 | Chen et al., Phys. Rev. Lett. 110, 217201 (2013) [47 in the reviewed paper]; doi:10.1103/physrevlett.110.217201 | metadata | unverified |
| C-027 | Kukreja et al., Phys. Rev. Lett. 121, 177601 (2018) [49 in the reviewed paper]; doi:10.1103/physrevlett.121.177601 | metadata | unverified |
| C-028 | Cipelletti et al., Phys. Rev. Lett. 84, 2275 (2000) [59 in the reviewed paper]; doi:10.1103/physrevlett.84.2275 | metadata | unverified |
| C-029 | Falcao, Biscarini, Degiorgio and Piazza, Phys. Rev. E 66, 011405 (2002), as cited in the reviewed paper [62]; the cited location holds a different paper; no identifier | none | unverified |
| C-030 | El Shawish et al., Phys. Rev. Lett. 121, 177601 (2018), as cited in the reviewed paper [63]; the cited location holds Kukreja et al. [49]; no identifier | none | unverified |
| C-031 | Li et al., J. Phys.: Condens. Matter 31, 255801 (2019) [23 in the reviewed paper]; doi:10.1088/1361-648x/ab123d | metadata | unverified |
| C-032 | Afanasiev et al., Phys. Rev. X 9, 021020 (2019) [64 in the reviewed paper]; doi:10.1103/physrevx.9.021020 | metadata | unverified |
| C-033 | Kim et al., Science 323, 1329 (2009) [11 in the reviewed paper]; doi:10.1126/science.1167106 | metadata | unverified |
| C-034 | Takayama et al., Phys. Rev. B 94, 224420 (2016) [26 in the reviewed paper]; doi:10.1103/physrevb.94.224420 | metadata | unverified |
| C-035 | Chikara et al., J. Appl. Phys. 107, 09D910 (2010) [27 in the reviewed paper]; doi:10.1063/1.3362912 | metadata | unverified |
| C-036 | Bandyopadhyay et al., Phys. Rev. Lett. 93, 228302 (2004) [51 in the reviewed paper]; doi:10.1103/physrevlett.93.228302 | metadata | unverified |
| C-037 | Frey et al., Nat. Commun. 16, 4429 (2025) [54 in the reviewed paper]; doi:10.1038/s41467-025-59767-2 | metadata | unverified |
| C-038 | Kubo, Rep. Prog. Phys. 29, 255 (1966) [56 in the reviewed paper]; doi:10.1088/0034-4885/29/1/306 | metadata | unverified |
| C-039 | Palmer et al., Phys. Rev. Lett. 53, 958 (1984) [58 in the reviewed paper]; doi:10.1103/physrevlett.53.958 | metadata | unverified |
| C-040 | Song et al., Phys. Rev. Lett. 122, 107802 (2019) [55 in the reviewed paper]; doi:10.1103/physrevlett.122.107802 | metadata | unverified |
| C-041 | Zhou et al., Phys. Rev. X 7, 041018 (2017) [31 in the reviewed paper]; arxiv:1702.07070 | full_text | corrected |
| C-042 | Bhatti et al., J. Phys.: Condens. Matter 27, 016005 (2015) [16 in the reviewed paper]; doi:10.1088/0953-8984/27/1/016005 | metadata | unverified |
| C-043 | Sharma et al., Phys. Rev. Mater. 5, 064409 (2021) [29 in the reviewed paper]; doi:10.1103/physrevmaterials.5.064409 | metadata | unverified |
| C-044 | Vale et al., J. Phys.: Condens. Matter 31, 185803 (2019) [32 in the reviewed paper]; doi:10.1088/1361-648x/ab0471 | metadata | unverified |
| C-045 | Stanley, Rev. Mod. Phys. 71, S358 (1999) [34 in the reviewed paper]; doi:10.1103/revmodphys.71.s358 | metadata | unverified |
| C-046 | Abeykoon et al., Phys. Rev. Lett. 111, 096404 (2013) [37 in the reviewed paper]; doi:10.1103/physrevlett.111.096404 | metadata | unverified |
| C-047 | Crawford et al., Phys. Rev. B 49, 9198 (1994) [39 in the reviewed paper]; doi:10.1103/physrevb.49.9198 | metadata | unverified |
| C-048 | Landau and Lifshitz, Statistical Physics, Part 1 (book) [28 in the reviewed paper]; no identifier | none | unverified |
| C-049 | Coleman, Introduction to Many-Body Physics (2015) (book) [57 in the reviewed paper]; no identifier | none | unverified |
| C-050 | McCusker et al., Rietveld refinement guidelines, J. Appl. Cryst. 32, 36-50 (1999); doi:10.1107/S0021889898009856 | metadata | unverified |

## Appendix C: Limits of this review

- **Single agent.** No sub-agent tool was available, so the whole method, including the verification phase, ran in one agent and one context; Phase 7 was not done in a fresh context (`07_verification.md`). The run was interrupted once by a usage limit and resumed after it reset; the output and work folders were re-read before continuing.
- **Figures read as images.** Values taken from figures (for example the Fig. 2(b) widths, the Fig. 3 insets, the Fig. 4 amplitudes) are my readings of rendered pages and carry reading uncertainty; they are labelled as such where used. Recomputations from printed values are labelled "my recomputation under stated assumptions".
- **Sources not opened.** The sources in Section 6 that were not opened were judged from their records only and no negative verdict rests on them; for the sources that were opened, the arXiv versions were read, not always the published versions.
- **Supplement.** The ancillary supplement (13 pages) was read in full; its figures were read as images. Its cross-references are partly mislabelled (Section 4). No raw data, g2 stacks, rocking-curve files or refinement files were available.
- **Literature on novelty.** H-03 rests on four keyword searches of arXiv and could not be settled.
- **Notices.** The paper's arXiv landing page and the Crossref records of the references were checked; the publisher corrections of [36] and [43] were not opened.
- **Checklist cards.** Only the seven core cards were used (ablation); no technique or claim cards were installed, so technique-specific checks (resonant diffraction, Rietveld refinement, XPCS, critical scaling) are my own `ad hoc` items, some with unopened benchmarks (C-050).
