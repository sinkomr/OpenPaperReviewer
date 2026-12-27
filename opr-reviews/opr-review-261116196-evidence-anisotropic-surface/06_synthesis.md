# Review of "Evidence of anisotropic surface state residual loss in UTe2 amid isotropic low-energy excitations"

| | |
|---|---|
| Paper | arXiv:2611.16196, version v1 (12 Nov 2026) |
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

The paper measures the microwave surface impedance of four UTe2 crystals (two CVT-grown, two flux-grown) in 130 cavity modes, estimates for each mode how its screening currents divide among the crystal axes, and reports that the low-temperature exponents of the penetration depth and surface resistance sit near 2 without a visible dependence on current direction, while the zero-temperature residual loss is large in one region ("arc") of current directions. It argues that this rules out a single pair of point nodes under weak scattering and fits a topological Weyl superconductor with surface-to-bulk absorption. The measurements and the broad survey are a real contribution, and the near-2 surface-resistance exponents and the clustering of high-loss modes are shown. The interpretive steps go further than the evidence. The most important reason is that nothing in the paper separates surface-state loss from ordinary surface or mounting loss, although the title asserts surface-state residual loss (E-01, Critical). In addition, the expected signature of point nodes in composite modes is not derived (D-02): under the paper's own linear-weight model, most mixed-direction modes would show exponents near 2 even for a single pair of point nodes.

**In plain language.** The authors put small crystals of a candidate exotic superconductor inside a microwave cavity and measured how the crystals absorb and screen microwaves at many frequencies, each of which drives currents in a different mix of crystal directions. They found that the way absorption and screening change with temperature looks about the same for every mix, but that some mixes leave much more leftover absorption near absolute zero. They suggest this points to special surface states of a topological superconductor. The measurements support "same-looking temperature behaviour" and "some modes with much more leftover loss". They do not yet show that surface states cause the loss, or that the simpler explanations are ruled out.

## 2. What the paper establishes

- **A large, consistent survey.** 130 modes across four crystals, with estimated current weights spread over most of the weight triangle (A-01, A-02), all analysed with one procedure. The power-selection protocol for linear response is described in detail with an empty-resonator control (A-06, Topic 7), and the geometry factor is taken from each mode's own normal-state data rather than assumed (Topic 1).
- **Surface-resistance exponents near 2.** alpha_R averages 1.73-2.05 for both CVT crystals and all three runs of sample 28 (B-03 in part; Table I), with no visible trend against estimated current direction (B-01 in part).
- **High residual loss clusters in weight space and is a superconducting-state effect.** The largest R0/omega^2 values sit in one region of weight space and include modes from at least two crystals (B40 and sample 28) (C-01 in part); the normal-state loss shows no such region (C-05); the same region holds the modes whose sigma1 rises toward T = 0 (C-06), though that coincidence is partly built in because Rs and sigma1 are related.
- **Supporting details.** Quadratic low-T resistivity of the MSF bars (A-04); reactance peaks indicating relatively clean crystals near Tc (A-07, A-08); the TLS loss of the resonator dielectrics is unlikely to explain the sample's residual loss (C-09 in part); the comparison with Ref. [11] is fair (E-06).

## 3. Main problems

### 3.1 Critical

**The title's attribution of the residual loss to surface states is not shown (E-01; related E-02, E-03, E-04).** No measurement in the paper separates topological surface-state loss from ordinary extrinsic surface loss (polishing in air, scraping in acetone, oxide, N-grease; App. A.1) or from mounting differences. The paper's own Discussion and Conclusions say only that the arc "could possibly indicate" Weyl nodes, that the mechanism is "not necessarily unique", and that a surface-to-bulk mechanism is "conceivable". Ref. [54] [C-002], read in full, supports the Weyl picture only in part. Its bulk penetration depth is anisotropic (T^2 vs T^4) like simple point nodes, and isotropic T^2 needs the surface term to dominate. Its absorption is computed mainly near the gap, not at 4-12 GHz. For type-II materials it needs "a relatively clean sample", which is weaker than the paper's "robust to disorder". The direction dependence itself is judged separately (C-01, established in part). What would resolve it: residual loss on the same crystal at fixed weights after changing the surface (re-preparation, controlled oxidation, coating removed), and quantitative model predictions for each mode.

### 3.2 Major

**(a) The argument against a single pair of point nodes does not follow from composite modes (D-02, D-03, D-06, E-05).** Sec. III expects "a few modes consistent with the parallel-to-nodes results and many more modes consistent with the perpendicular-to-nodes results". The paper's method assumes, from Ref. [31] [C-001], that lambda decomposes linearly over the current weights at low temperature. Under that assumption the T^2 term from any current component along the nodes dominates the T^4 term. With the standard axial-state coefficients [C-007], a mode with 20% of its current along the nodes would have a fitted exponent only a little above 2 within T < Tc/3 (D-02). Most composite modes should therefore look near-quadratic whatever the node direction. Only modes with almost no current along a candidate node axis discriminate. The data do contain such modes on the edges of the weight triangle, but they are not analysed separately. The CVT modes along the w_b = 0 line, with alpha about 1.7, do argue against nodes along b if their weights are accurate (D-03). The general conclusion agrees with independent axis-resolved work [C-005], but these composite data do not establish it on their own. What would resolve it: predicted exponents for every mode from its w_i under each candidate state, compared with the measured alpha.

**(b) "Isotropic" and "quadratic" are stronger than Table I (B-01, B-02, B-03).** The three runs of sample 28, one crystal remounted, give mean alpha of 1.36, 2.00 and 2.16. Run 28a holds about 85-89% of the sample-28 modes, as reconstructed from the aggregate. Its mean differs from the others by more than mode-to-mode scatter allows once standard errors rather than standard deviations are used. Because each run samples a different region of weight space, this is either a direction dependence or a run dependence. The sample-28 aggregate alpha is 1.44 and the CVT values about 1.7, so "near or less than 2" (Sec. II text) fits better than "quadratic". No quantitative test of dependence on w_i is given, no fit window or residuals are shown, and lambda0 is free in a three-parameter fit over about a factor of four in temperature (Topic 3). What would resolve it: mode counts, standard errors, a regression of alpha on w_i, and the sensitivity of alpha to the fit window.

**(c) The arc of residual loss is suggestive, not established as a function of current direction (C-01, C-02, F-01, F-02).** The arc rests on roughly five to ten high-loss modes. The interior of the arc is mostly CVT sample B40 and the upper endpoint is sample 28. The arrow is hand-drawn over interpolated contours, and weight uncertainties of +/-0.1-0.2 are comparable to the arc's width. R0 carries no uncertainty, and some fits give 0.00. Run-to-run offsets in residual loss are visible within one crystal (minimum R0/omega^2 of 2.85 for 28c vs 0.15 for 28b). The lower end of the drawn arrow is not on the w_b = 0 line as the text says. Anisotropic residual loss had already been reported for the CVT crystals in Ref. [31] [C-001]. What would resolve it: R0 with uncertainties, and a remounting or surface re-preparation that places modes at the same weights and reproduces the arc values.

**(d) The arguments against line nodes and against unitary scattering are indirect (D-04, D-05, A-03).** The line-node benchmark lacks a factor 1/pi relative to the expression given by the same theory group [C-003] (C-04). The corrected value is about 0.68 rather than 2.1 Ohm ps^2, so fewer modes fall below it, though several with R0/omega^2 of 0.00-0.15 still do, provided those fits are reliable. The unitary-scattering argument uses RRRs of bars cut from other crystals (145, 53, 14), well below the RRRs of the MSF bars of Ref. [56] [C-010], and gives no estimate of the crossover temperature against the fit window. The current weights behind every map rest on a resistivity tensor whose c-axis bar is from another batch, with a c/a anisotropy about five times smaller than in Ref. [56]; their sensitivity to this is not tested (A-03).

## 4. Minor and cosmetic points

- C-03: the frequency independence of R0/omega^2 is asserted without a plot, although every Fig. 3 comparison relies on it.
- C-04: the benchmark formula's prefactor (factor 1/pi), see 3.2(d).
- C-09: TLS or dielectric loss in the sample's own surface layer or grease coating is not tested; the resonator-TLS argument is sound.
- C-10: the attribution of the power effect to the output amplifier is untested (the effect is correctly shown not to come from the sample).
- A-05: the MSF rho_a/rho_b "flip" relative to CVT holds above about 9 K; near Tc rho_b is slightly larger than rho_a for MSF too (Table II).
- Fig. 3 caption: left triangles denote both sample 23B and run 28a.
- Data availability: "openly available" with no repository or identifier (Topic 8).
- Mode counts per sample and run, the base temperature and the fit windows are not stated in this paper (Q-1, Q-2).
- Reference list: [29] gives volume 7; the record is Nature Communications 15, 223 (2024). [14] omits article number 2966. [2] omits the J. Vis. Exp. article number. [24]'s cited title differs from the current arXiv record ("Thermodynamic demonstration of tetracriticality and multicomponent superconductivity in UTe2").
- The PDF date line reads February 2025, while the paper cites 2026 work.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- Ref. [31] [C-001], full text: supports its use for the method and CVT data. It also already reports anisotropic residual loss and writes sigma00 without the factor 1/pi.
- Ref. [54] [C-002], full text: supports in part (see 3.1).
- Ref. [14] [C-005], full text: supports Table I and gives independent axis-resolved evidence of near-2 exponents and multiple point nodes.
- Ref. [48] [C-004]: could not be opened (publisher blocked); the follow-up by the same authors [C-003], read in full, gives sigma00 = ne^2/(m pi Delta0).
- Ref. [47] [C-006]: could not be opened; the exponents it is cited for agree with the review of Prozorov and Giannetta [C-007].
- Ref. [11] [C-009]: abstract only; supports the paper's paraphrase.
- Ref. [56] [C-010], full text: c/b anisotropy of about 50 and RRR about 1000 (a) and 350 (b) for MSF bars.
- Records of all 55 references with identifiers matched. No notices were found.

## 7. Methods

Sound: the multi-mode design; geometry factor from each mode's own data; detailed linear-response power protocol with an empty-resonator control; two growth methods and three mountings of one crystal; comparison with other laboratories in Table I. Gaps: the current weights rest on a resistivity tensor from other crystals, with no sensitivity test (Topic 2). Power-law fits have no stated window, residuals or correlation analysis, and R0 has no uncertainty (Topic 3). The residual-loss benchmark has a prefactor error and the omega^2 scaling is unshown (Topic 4). The measured crystals' RRR and surface condition are not characterised, and run-to-run differences are not discussed (Topic 5). Dependences are judged visually with standard deviations instead of standard errors (Topic 6). Data are said to be available, but no location is given (Topic 8).

## 8. What would settle the open questions

1. For each candidate nodal state, the exponent predicted for every mode from its w_i, compared with measured alpha, with emphasis on edge modes (resolves 3.2(a); D-02, D-03).
2. Mode counts, standard errors and a quantitative test of alpha, alpha_R and R0 against w_i, plus the sensitivity of alpha to the fit window (3.2(b), 3.2(c)).
3. R0 with uncertainties for every mode, and a remounting or surface re-preparation of the same crystal placing modes at the same weights (3.1; 3.2(c)). This is the smallest set for the Critical finding.
4. Current weights recomputed with alternative resistivity tensors, and checked against the known orientations of runs 28a-c (A-03).
5. The line-node benchmark restated with the 1/pi prefactor and each mode's lambda0, and an estimate of the unitary crossover temperature against the fit window (3.2(d); D-04, D-05).
6. A plot of R0/omega^2 against frequency (C-03), and a repository identifier for the per-mode data.

Item 3 (together with a surface-sensitive control) is the smallest set that would resolve the Critical finding; items 1 and 3 would settle most Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: modes densely sample most of weight space | established |
| B-01: no systematic dependence of alpha, alpha_R on current direction | established in part |
| B-02: similar power laws for lambda and Rs | established in part |
| B-03: exponents quadratic in aggregate | established in part |
| C-01: systematic anisotropy (arc) of residual loss | established in part |
| D-03: inconsistent with a single pair of point nodes under weak scattering | established in part |
| D-04: line nodes unlikely from residual loss | established in part |
| D-05: unitary scattering argued against | established in part |
| E-01: title, "surface state residual loss" | not established |
| E-02: more consistent with topological Weyl superconductivity | established in part |
| F-01: comprehensive picture of directional dependence | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 130 modes in total | 1 | Supported | none | Medium |
| A-02 | Modes densely sample weight space | 2 | Supported | none | Medium |
| A-03 | Weights from normal-state resistivity tensor | 2 | Partially Supported | Major | Medium |
| A-04 | Quadratic low-T MSF resistivity | 1 | Supported | none | High |
| A-05 | Resistivity hierarchy vs Ref. [56] and CVT | 1 | Partially Supported | Minor | Medium |
| A-06 | Power chosen per mode for linearity | 1 | Supported | none | Medium |
| A-07 | Reactance peak in all data | 1 | Supported | none | Medium |
| A-08 | Peaks indicate long mean free paths | 2 | Supported | none | Medium |
| B-01 | No systematic dependence of alpha, alpha_R on w_i | 2 | Partially Supported | Major | Medium |
| B-02 | Similar power laws for lambda and Rs | 2 | Partially Supported | Major | Medium |
| B-03 | Quadratic in aggregate | 2 | Partially Supported | Major | High |
| B-04 | alpha and alpha_R equivalent within uncertainties | 1 | Supported | none | Medium |
| B-05 | Table I values for sample 28 | 1 | Supported | none | Medium |
| B-06 | Common phenomenon behind both exponents | 2 | Supported | none | Medium |
| B-07 | Rs power law useful as a tool | 2 | Supported | none | Medium |
| C-01 | Systematic arc of residual loss | 2 | Partially Supported | Major | Medium |
| C-02 | Arc endpoints and largest loss | 1 | Partially Supported | Minor | Medium |
| C-03 | No frequency dependence of R0/omega^2 | 1 | Unsupported | Minor | High |
| C-04 | Line-nodal benchmark 2.1 Ohm ps^2 | 1 | Contradicted | Minor | Medium |
| C-05 | Arc is a superconducting-state phenomenon | 2 | Supported | none | Medium |
| C-06 | Arc coincides with exceptional sigma1 modes | 2 | Supported | none | Medium |
| C-07 | Arc not correlated with extreme alpha | 1 | Supported | none | Medium |
| C-08 | R0 relies almost directly on raw data | 1 | Supported | none | Medium |
| C-09 | TLS loss unlikely | 1 | Partially Supported | Minor | Medium |
| C-10 | Power effect from output amplifier | 1 | Partially Supported | Minor | Medium |
| D-01 | Point-node exponents 2 and 4 | 1 | Supported | none | Medium |
| D-02 | Expected few-parallel, many-perpendicular pattern | 2 | Unsupported | Major | Medium |
| D-03 | Inconsistent with single pair of point nodes | 2 | Partially Supported | Major | Medium |
| D-04 | Line nodes unlikely from residual loss | 2 | Partially Supported | Major | Medium |
| D-05 | Unitary scattering argued against | 2 | Partially Supported | Major | Medium |
| D-06 | Excitations as near point nodes in all directions | 2 | Partially Supported | Minor | Medium |
| E-01 | Title: surface-state residual loss | 3 | Unsupported | Critical | High |
| E-02 | More consistent with Weyl superconductivity | 3 | Partially Supported | Major | Medium |
| E-03 | Weyl SC predicted isotropic alpha = 2 [54] | 1 | Partially Supported | Major | High |
| E-04 | Weyl loss anisotropic, residual, robust [54] | 1 | Partially Supported | Major | High |
| E-05 | Isotropy hard to explain with nodes | 2 | Partially Supported | Minor | Medium |
| E-06 | Ref. [11] zero-energy Andreev peak, TRS-preserving | 1 | Supported | none | Medium |
| F-01 | Comprehensive picture of directional dependence | 2 | Partially Supported | Major | Medium |
| F-02 | Previously unknown features, substantial confidence | 2 | Partially Supported | Minor | Medium |
| F-03 | Inductive and resistive channels comparable | 1 | Supported | none | High |

Totals: 17 Supported, 19 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Carlton-Jones et al., PRB 112, 014519 (2025) [paper's Ref. 31] | full_text | confirmed |
| C-002 | Wu, Pal, Foster, PRB 103, 104517 (2021) [Ref. 54] | full_text | confirmed |
| C-003 | Hirschfeld, Putikka, Scalapino, PRB 50, 10250 (1994) | full_text | confirmed |
| C-004 | Hirschfeld, Putikka, Scalapino, PRL 71, 3705 (1993) [Ref. 48] | metadata | unverified |
| C-005 | Ishihara et al., Nat. Commun. 14, 2966 (2023) [Ref. 14] | full_text | confirmed |
| C-006 | Klemm et al., Z. Phys. B 72, 139 (1988) [Ref. 47] | metadata | unverified |
| C-007 | Prozorov and Giannetta, Supercond. Sci. Technol. 19, R41 (2006) | full_text | confirmed |
| C-008 | Hirschfeld and Goldenfeld, PRB 48, 4219 (1993) | metadata | unverified |
| C-009 | Gu et al., Science 388, 938 (2025) [Ref. 11] | abstract | confirmed |
| C-010 | Zhang et al., Nat. Commun. 16, 10308 (2025) [Ref. 56] | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. [47] and [48] could not be opened (publisher hosts blocked or paywalled); statements resting on them use C-007 and C-003 instead, and no negative verdict rests on [47] or [48] themselves. Hirschfeld and Goldenfeld (C-008) was not opened; it is cited only as background to AH-2 and D-05.
- Refs. [40]-[45] (reactance-peak literature), [13], [52], [53], [9], [10] were not opened; claims citing them were judged on the paper's evidence and on Ref. [31].
- No supplementary material is referred to by the paper; the arXiv page lists no ancillary files. Per-mode data were not available (no repository given), so mode counts were reconstructed from Table I and values were read from figures.
- Figures were read from 100-400 dpi renderings; values read from the 3D plots of Fig. 2 are approximate.
- This run had no tool for spawning sub-agents, so all phases, including Phase 7, were done in a single context (see 07_verification.md).
