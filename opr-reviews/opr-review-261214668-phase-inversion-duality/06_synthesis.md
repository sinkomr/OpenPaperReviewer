# Review of "Phase-inversion Duality in the Percolating Metal-Insulator Transition of a Correlated Oxide"

| | |
|---|---|
| Paper | arXiv:2612.14668, v1 (submitted 7 Dec 2026) |
| Notices on the paper | none found (arXiv abstract page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures resistance and 521 nm reflectivity together on a ~40 nm VO2 film during temperature sweeps at seven rates, converts reflectivity to a metallic fraction p, and plots normalized conductivity against p. The resulting heating and cooling curves form a loop that widens with sweep rate and obeys, to plot accuracy, sigma~heat(p) sigma~cool(1 - p) ~ h (Eq. 2). These observations are clearly shown and hold (B-01, B-02, D-01, D-04). The paper then reads Eq. 2 as proof that heating and cooling pass through statistically phase-interchanged microstructures (D-02, established only as the empirical relation), reads the threshold sum pc1 + pc2 ~ 1 as independent evidence for Sykes-Essam matching lattices (D-05), and reads a scaling collapse as evidence of critical, not first-order, percolation (E-03, E-04). The last three readings are not established and are the review's Critical findings, together with the conclusions that the 40 nm film is effectively 2D (G-01) and that the work connects spinodal nucleation to correlated percolation (G-02). The single most important reason is that the three lines of evidence are not independent: given Eq. 2 and the threshold definition sigma~(pc) = sqrt(h), pc1 + pc2 = 1 follows algebraically; the GEM fits impose pc2 = 1 - pc1, which makes them exactly dual; and the collapse, built at one value of h with every curve forced through (0, 1), is also obeyed by GEM curves with a non-percolation exponent. Moreover, a near self-dual curve whose heating and cooling branches are displaced symmetrically (as a rate-proportional lag between the optical and electrical probes would do) satisfies Eq. 2 exactly, and the paper does not exclude this.

**In plain language.** The authors watched a thin film of vanadium dioxide switch between insulator and metal and found that the "heating" and "cooling" versions of a key curve are mirror images of each other, in a precise mathematical sense known from the theory of two-dimensional conductors. That mirror symmetry is real in their data. What is not shown is the deeper meaning they give it, that the patterns of metal and insulator on heating are the inverse of those on cooling, or that the switching is a "critical" percolation process. Simpler explanations, including a small timing lag between the two measurements, would produce the same symmetry and have not been ruled out.

## 2. What the paper establishes

- **A clean simultaneous measurement.** Resistance over about three decades and reflectivity, measured together with lock-ins during controlled ramps (A-02, A-05; Fig. 1). The growth recipe is fully reported (A-01).
- **Phase coexistence and rate-dependent sigma~(p) hysteresis.** The metallic fraction (as tracked by reflectivity) rises continuously through the transition (B-01), and the sigma~(p) loop widens with sweep rate and narrows toward 1 K/min (B-02, B-04, D-03).
- **An empirical duality-type symmetry.** For every rate, the product of the heating curve at p and the cooling curve at 1 - p stays close to h across the range (D-01), and the sqrt(h)-crossing thresholds sum to ~1 (D-04). The empirical GEM describes each curve over 0 ≤ p ≤ 1 (C-01, C-05).
- **Clear negative result for uncorrelated percolation.** An uncorrelated square bond network, validated against Kirkpatrick's results (F-07), misses the data badly except at p = 0.5 (F-01). A simple correlated-patch network reproduces hysteresis and the phase-inversion symmetry qualitatively (F-05), and simulated cluster counts have the non-monotonic shape found by imaging in V2O3 (F-04, F-08; Lin et al. [C-010], read in full).
- **The 2D scaling relation used** (s = t, u = 1/2, so sigma~(pc) ~ sqrt(h)) is correctly attributed (E-01; Straley [C-005]).
- A thicker (~100 nm) film behaves differently (D-06), and the scaling plot itself shows the curves collapsing as described (E-02).

## 3. Main problems

### 3.1 Critical

These are headline claims that do not stand as written and have no narrower form that does; their basis is the paper's own definitions, figures and equations.

**K1. The matching-lattice result is not independent of Eq. 2 (D-05; C-04).** See M2 below for the argument: with pc defined by sigma~(pc) = sqrt(h), Eq. 2 forces pc1 = 1 - pc2, and the GEM thresholds sum to one by an imposed constraint. Fig. 2(b) therefore restates Eq. 2 and cannot be "an independent motivation" for transitions on phase-interchanged dual lattices.

**K2. The scaling collapse does not test critical percolation, so it cannot rule out first-order percolation (E-03, E-04).** See M3 below: one h, curves forced through (0, 1), fixed exponents, a 0.05-wide window, and GEM curves with a non-percolation exponent collapse equally well.

**K3. The 2D/mesoscale conclusion (G-01)** rests on the microstructural reading of the duality (D-02, established only in part) and on one confounded thick-film comparison (M7).

**K4. The link to spinodal nucleation (G-02)** has no measurement behind it; it rests on the nucleation-pathway reading of the rate dependence (B-03, established only in part; M4) and on F-02.

The detailed evidence for K1 and K2 is given under M2 and M3, and what would resolve each is in Section 8.

### 3.2 Major

**M1. The duality is shown as an empirical symmetry, not as phase-interchanged microstructures (D-02; also G-01).** The Keller-Dykhne-Mendelson theorem says that a 2D isotropic medium and its exact phase-inverse have conductivities whose product is sigma_I sigma_M (Mendelson [C-002]). The paper uses the converse: a product near h implies phase-inverted microstructures. The theorem does not give this, and no microstructure is measured. A self-dual curve s(p) with branches shifted to s(p - D) and s(p + D) satisfies Eq. 2 and pc1 + pc2 = 1 exactly for any D; the data (loops closing toward a near self-dual curve at low rate) have this form. The preconditions of the theorem (strictly 2D, isotropic, phase conductivities independent of temperature, a phase-fraction scale treating p and 1 - p alike) are assumed (A-01, A-03, A-04). Lin et al. [C-010] imaged V2O3 and found warming and cooling domain statistics that are not phase-inverses. Resolve by imaging the contacted region at p on heating and 1 - p on cooling and comparing their statistics.

**M2. Evidence for K1: the matching-lattice result is not independent of Eq. 2 (D-05, graded Critical; C-04).** With pc defined by sigma~(pc) = sqrt(h) (p. 3), Eq. 2 gives sigma~cool(1 - pc2) = h/sqrt(h) = sqrt(h), so pc1 = 1 - pc2 algebraically. The GEM thresholds in Fig. 2(b) sum to one because pc2 = 1 - pc1 was imposed (Fig. 2 caption), and the reviewer verified that a GEM pair so constrained is exactly dual. Fig. 2(b) therefore restates Eq. 2 and is not "an independent motivation" for matching lattices. Resolve with thresholds from a quantity not tied to Eq. 2 (e.g. geometric connectivity from imaging).

**M3. Evidence for K2: the scaling collapse does not test critical percolation (E-03, E-04, graded Critical).** All curves share one h, so the h-dependence of the Efros-Shklovskii-Straley form [C-004] is never probed; pc is defined so that every curve passes through (0, 1); t = s = 1.3 are fixed, not fitted; and the window |x| ≤ 1 is |p - pc| ≲ 0.05. Under the same procedure, GEM curves with t = 2.25 and pc from 0.38 to 0.62 collapse within ~4% (reviewer calculation from Eq. 1). The collapse therefore cannot "indicate a critical percolative transition" or "rule out first-order percolation". Resolve with samples or conditions of substantially different h and fitted exponents with uncertainties.

**M4. The rate-dependent loop is not shown to belong to the sample (B-03; underlies K4, G-02).** The analysis eliminates temperature between an optical and an electrical channel recorded during ramps. A temperature difference between the optical spot, the contacted region and the thermometer, or different lock-in time constants, would displace the two branches oppositely by an amount proportional to rate, which is what Figs. 2(a)-(b) show. Spot size and position, excitation, and time constants are not reported (Topic 1); Rozen et al. [C-012] reported an offset between optical and electrical switching temperatures in VO2 films. The reading as a change of "nucleation pathway", and the link to spinodal nucleation (G-02), rest on this. Resolve with step-and-hold measurements on both branches compared with the swept data.

**M5. The reflectivity-to-fraction scale is assumed (A-03).** p is reflectivity scaled linearly between the loop ends "where p is presumed to be 0 and 1". Linearity for a 40 nm film on sapphire with possibly sub-wavelength domains, and correspondence of the optical spot with the current path, are not checked. Resolve by calibrating against imaging of the same area.

**M6. Simulations match by construction (F-03; F-02).** The correlated networks of Fig. 4(b) and S6 are selected configuration by configuration to stay within 3-5% of the measured curves; the systematic model does not match quantitatively (p. 4). "Reproduced" is true only in this sense. The step from "not Bernoulli" to "correlated clusters" is plausible (Fig. EM2) but other causes of broadening (A-03, A-04, continuum geometry) are not tested. Resolve with a few-parameter correlated model fitted at one rate and predicting the others.

**M7. One film carries every headline; the thickness control is confounded (D-06; underlies K3, G-01).** The 2D interpretation rests on one ~40 nm film and one ~100 nm film at one rate; thicknesses are not shown to be measured, and the thicker film also has ~15 times lower contrast. Resolve with a thickness series under the same growth conditions.

## 4. Minor and cosmetic points

- A-01 (Minor): "epitaxial" and "about 40 nm" are not demonstrated (symmetric XRD scan only; no thickness method).
- C-03 (Minor): the 2D Bruggeman formula given in SM II (Eq. S2, d = 2) is exactly self-dual; what it lacks is a free threshold. "Do not fit" is asserted without a fit shown.
- C-04 (Minor): GEM and sqrt(h) thresholds differ systematically; the GEM parameter pc is not the sqrt(h) crossing.
- F-06 (Minor): finite-size check only for uncorrelated networks.
- F-09 (Minor): Mendelson [97] studied correlated site percolation from smoothed noise, not "the corresponding bond percolation problem" [C-008].
- F-10 (Minor): the explanation of hysteresis in McLachlan's printed-media experiments is suggested, not shown.
- G-03 (Minor): the neuromorphic-device statement is too vague to test.
- Cosmetic: reference [59] gives the title of J. Phys. C 21, 1521 (1988) with the volume and page of a different 1987 paper [C-011]; [37] and [39] are the same reference; "Eq. S4" is ambiguous because SM equation numbers restart by section; the PDF is dated 10 December 2026, after the arXiv submission date of 7 December 2026.
- No uncertainties are reported for h, pc, t, or the deviation of the Eq. 2 product from h.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- Support their use: Mendelson 1975 [50] (duality relation, abstract) [C-002]; Efros & Shklovskii [73] [C-004] and Straley 1977 [72] [C-005] (scaling, s = t, u = 1/2; abstracts); McLachlan 1990 [57] (GEM, abstract) [C-009]; Lin et al. [20] (cluster counts, full text) [C-010]; Burgy et al. [31] (first-order percolation speculation, abstract) [C-013].
- Support in part: Keller [49] (abstract does not show the relation) [C-001]; Mendelson 1997 [97] (site, not bond, percolation) [C-008]; McLachlan [59] as correctly identified (duality and GEM; hysteresis not visible) [C-011]; Rozen et al. [18] (optical coverage via EMA, with an optical-electrical offset) [C-012].
- Could not access: Dykhne [48] (host unreachable) [C-003]; Clerc et al. [77] (value t = s ~ 1.3 not in abstract) [C-006]; Sykes & Essam [84] (metadata only) [C-007].
- No cited reference contradicts its use. Record checks: 74 of 76 identifiable records match; [59] is misattributed; [93] matches under a corrected DOI; Zenodo data DOI [98] resolves but its content was not reached [C-014].

## 7. Methods

Sound: growth reporting; the lock-in measurement chain and data quality; the network solver and its validation; data deposited with a DOI. Gaps: no spot/contact geometry, excitation or filter settings, and no test that the two probes see the same temperature during ramps (Topic 1); an assumed linear reflectivity scale (Topic 2); an analysis chain whose three "independent" results all reduce to Eq. 2, with no uncertainties (Topic 3); ordinary alternatives to the microstructural reading untested (Topic 4); a single film and a confounded thickness control (Topic 5); inverse simulations that match by construction and no code statement (Topics 6-7).

## 8. What would settle the open questions

1. **Step-and-hold measurements** of resistance and reflectivity at fixed temperatures on both branches, overlaid on the swept sigma~(p) curves, with lock-in time constants and optical spot geometry stated (M4; also bears on M1, M2).
2. **Spatially resolved imaging** of the contacted region at p on heating and 1 - p on cooling, with statistical comparison of the inverted images (M1, M2, M5).
3. **Scaling across contrast:** films or conditions with substantially different h, with t, s and pc fitted and uncertainties shown (M3).
4. **A thickness series and a second ~40 nm film**, with measured thickness and domain size (M7).
5. **Calibration of reflectivity against area fraction** on the same region (M5).
6. **A few-parameter correlated network** fitted to one rate and predicting the others; release of the simulation code (M6).

Items 1, 2 and 3 are the smallest set that would resolve the Critical findings: item 2 supplies thresholds and microstructure independent of Eq. 2 (K1, K3), item 3 tests the scaling (K2), and item 1 decides whether the rate-dependent loop belongs to the sample (K4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: phases coexist, metallic fraction rises continuously | established |
| B-02: sigma~(p) loop widens with sweep rate | established |
| B-03: the rate dependence reflects the nucleation pathway | established in part |
| C-01: GEM describes the data over 0 ≤ p ≤ 1 | established |
| D-01: heating-cooling product ~ h (Eq. 2) | established |
| D-02: heating and cooling pass through phase-interchanged microstructures (KDM duality) | established in part |
| D-05: thresholds independently indicate Sykes-Essam matching lattices | not established |
| E-03: scaling collapse indicates critical percolation | not established |
| E-04: collapse rules out first-order percolation | not established |
| F-02: random network cannot explain results; growth proceeds via correlated clusters | established in part |
| F-03: experiments reproduced by correlated-network simulations | established in part |
| G-01: percolation only at the mesoscale; 40 nm film is effectively 2D | not established |
| G-02: connects spinodal nucleation to correlated percolation | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Epitaxial ~40 nm VO2, phase by XRD | 1 | Partially Supported | Minor | High |
| A-02 | Clean measurement over large dynamic range | 1 | Supported | none | Medium |
| A-03 | Reflectivity directly measures p | 2 | Partially Supported | Major | Medium |
| A-04 | h ~ 4.7e-4, assumed T-independent | 1 | Supported | none | Medium |
| A-05 | dc transport regime at 15 K/min | 1 | Supported | none | High |
| B-01 | Phase coexistence, p rises continuously | 1 | Supported | none | High |
| B-02 | Loop gap increases with sweep rate | 2 | Supported | none | High |
| B-03 | Rate dependence = nucleation pathway | 2 | Partially Supported | Major | Medium |
| B-04 | Loop closes toward quasistatic limit | 2 | Supported | none | Medium |
| C-01 | GEM fits full range | 2 | Supported | none | Medium |
| C-02 | One global t, one pc per pair, pc2 = 1 - pc1 | 1 | Supported | none | High |
| C-03 | MG/Bruggeman do not fit, lack symmetry | 2 | Partially Supported | Minor | High |
| C-04 | Thresholds consistent with GEM fits | 2 | Partially Supported | Minor | High |
| C-05 | Thick film GEM fit t = 0.78, pc = 0.8875 | 1 | Supported | none | Medium |
| D-01 | Product heat(p)·cool(1-p) ~ h | 2 | Supported | none | Medium |
| D-02 | Phase-interchanged microstructures (duality) | 3 | Partially Supported | Major | Medium |
| D-03 | Approach to self-duality | 2 | Supported | none | Medium |
| D-04 | pc_cool + pc_heat ~ 1 | 2 | Supported | none | High |
| D-05 | Independent evidence for matching lattices | 3 | Unsupported | Critical | High |
| D-06 | Thicker film behaves differently | 2 | Supported | none | High |
| E-01 | sigma~(pc) ~ sqrt(h) in 2D | 1 | Supported | none | High |
| E-02 | Scaling collapse observed | 2 | Supported | none | High |
| E-03 | Collapse indicates critical percolation | 3 | Unsupported | Critical | Medium |
| E-04 | Collapse rules out first-order percolation | 3 | Unsupported | Critical | Medium |
| F-01 | Uncorrelated network mismatches | 1 | Supported | none | High |
| F-02 | Hence correlated clusters | 2 | Partially Supported | Major | Medium |
| F-03 | Experiments reproduced by correlated network | 2 | Partially Supported | Major | High |
| F-04 | Cluster-count symmetry | 2 | Supported | none | Medium |
| F-05 | Systematic model reproduces hysteresis, symmetry | 2 | Supported | none | High |
| F-06 | Lattice size 40 adequate | 1 | Partially Supported | Minor | Medium |
| F-07 | Code matches Kirkpatrick | 1 | Supported | none | Medium |
| F-08 | Similar to V2O3 cluster counts | 1 | Supported | none | High |
| F-09 | Mendelson: correlated bonds give matching lattices | 1 | Partially Supported | Minor | Medium |
| F-10 | Explains McLachlan's hysteresis | 2 | Unsupported | Minor | Medium |
| G-01 | Mesoscale percolation; 40 nm film is 2D | 2 | Unsupported | Critical | Medium |
| G-02 | Spinodal nucleation linked to correlated percolation | 2 | Unsupported | Critical | Medium |
| G-03 | Step toward neuromorphic devices | 1 | Unsupported | Minor | Medium |
| G-04 | Literature speculation of first-order percolation | 1 | Supported | none | Medium |

Counts: 21 Supported, 10 Partially Supported, 7 Unsupported, 0 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Keller, J. Math. Phys. 5, 548 (1964) [49] | abstract | confirmed |
| C-002 | Mendelson, J. Appl. Phys. 46, 4740 (1975) [50] | abstract | confirmed |
| C-003 | Dykhne, Sov. Phys. JETP 32, 63 (1971) [48] | none | unverified |
| C-004 | Efros & Shklovskii, Phys. Stat. Sol. (b) 76, 475 (1976) [73] | abstract | confirmed |
| C-005 | Straley, Phys. Rev. B 15, 5733 (1977) [72] | abstract | confirmed |
| C-006 | Clerc et al., Adv. Phys. 39, 191 (1990) [77] | abstract | unverified |
| C-007 | Sykes & Essam, Phys. Rev. Lett. 10, 3 (1963) [84] | metadata | unverified |
| C-008 | Mendelson, Phys. Rev. E 56, 6586 (1997) [97] | abstract | confirmed |
| C-009 | McLachlan et al., J. Am. Ceram. Soc. 73, 2187 (1990) [57] | abstract | confirmed |
| C-010 | Lin et al., Sci. China Phys. Mech. Astron. 65, 297411 (2022) [20] | full_text | confirmed |
| C-011 | McLachlan, J. Phys. C 21, 1521 (1988) (the work cited as [59]) | abstract | confirmed |
| C-012 | Rozen et al., Appl. Phys. Lett. 88, 081902 (2006) [18] | abstract | confirmed |
| C-013 | Burgy, Dagotto & Mayr, Phys. Rev. B 67, 014410 (2003) [31] | abstract | confirmed |
| C-014 | Parvez et al., Zenodo data set, doi:10.5281/zenodo.24921672 [98] | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material was missing: End Matter and SM are in the PDF.
- Full text was reached for one outside source only (Lin et al., arXiv version). Publisher sites for APS, AIP, Wiley and Taylor & Francis returned 403 or were not reachable; the deep-dives on [49], [50], [57], [72], [73], [97], [18], [31] and the correct [59] rest on abstracts. Dykhne [48] (JETP archive host not reachable), Sykes & Essam [84] (metadata only) and the exponent value in Clerc et al. [77] were not verified.
- The Zenodo data set was not inspected (zenodo.org not reachable); the review works from the plotted data, read from figures rendered at 100-250 dpi. Values read from plots (pc values, h of the thick film, product range) are approximate.
- Reviewer calculations (GEM and Bruggeman duality, collapse of GEM curves, symmetric-shift derivation) were done with a short script on the paper's own equations; they are reproducible from Eq. 1 and SM II Eq. S2.
- Background references were checked at record level only. Approximately 20 references (books, notes, JETP) have no DOI and were not checked.
- The run had no sub-agent tool; all phases were done by one agent.
