# Review of "Microscopic magnetic phase evolution in the Weyl semimetal Mn3Sn revealed by μ+SR"

| | |
|---|---|
| Paper | arXiv:2608.01892, v2 |
| Notices on the paper | none found on the arXiv abstract page (listing says accepted in Phys. Rev. B) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper combines magnetometry with zero-field (ZF) and transverse-field (TF) μSR on a Mn2.99Sn powder. It establishes the Néel temperature, bulk anomalies near 275 K and 21 K, growing ferromagnetic response at low temperature, and a large transfer of fitted oscillation amplitude between about 175 and 275 K. Three of its further statements do not follow from what is shown. The "slowing of spin fluctuations" at 21 K, and with it the decoupling of ferromagnetism from glassiness, rests on one relaxation-rate point that is within about one standard error of its neighbours (I-1). The muon-site redistribution above 325 K appears in Fig. 5(a) but not in the paper's own Table S1 fits (I-2). The fits also tie the long-time "tail" amplitude to exactly one third of the sample signal, without saying so, which matters for how the missing asymmetry can be explained (I-4). The main reason the low-temperature conclusions fail is that no measurement here can separate static from fluctuating fields.

**In plain language.** The authors use muons as tiny compasses inside a magnetic material. The data show clearly that its magnetism changes gradually over a wide temperature range. They do not show that the fluctuations slow down at very low temperature, or rule out a "frozen glass" state. One high-temperature effect disappears under the paper's own alternative fit.

## 2. What the paper establishes

- Characteristic temperatures: TN near 418 K from TF-μSR (B-01), and bulk features near 21, 200 and 275 K (A-02), with the rise above 275 K expected for the weak moment of the triangular phase (A-11).
- A ferromagnetic-like response, coercivity included, that grows below 50 K (A-05, A-06).
- Impurity amplitudes in TF-μSR are small (B-03), far smaller than the ZF changes, so those belong to the main phase (B-04).
- Three precession frequencies at 5 K, with an F-test reported (D-01), and loss of the second component at 275 K (E-01).
- A redistribution of amplitude from AF2 to AF1 between 150 and 250 K, much larger than its errors (D-08). This is the most solid μSR result.
- A fitted asymmetry deficit of roughly 15-25% above the 275 K transition (E-02).
- Paramagnetic behaviour with full recovery of the measured asymmetry at 450 K (E-05) and rising rates below TN (E-06).

Methods done well: composition is measured, α is set in the paramagnetic state, the background is taken from TF data, higher-statistics runs are identified, and an F-test with χ² values is tabulated, which made several of the checks here possible.

## 3. Main problems

### 3.1 Critical

#### I-1: Slowing of fluctuations and decoupling are not shown (C-06, C-07, C-02, F-02)

The evidence is a peak in λAF1 at 20 K. Read from the vector graphics of Fig. 5(a): 45.5 ± 10.5 μs⁻¹ at 5 K, 70.6 ± 35.8 at 20 K, 24.2 ± 15 at 50 K. The 20 K point exceeds its neighbours by 0.7 and 1.2 combined standard errors. It belongs to a component with amplitude 0.018 ± 0.008. In a powder the parameter that responds to fluctuations is the long-time tail rate λtail [C-012], and it falls smoothly through Tf (0.50, 0.38, 0.28 μs⁻¹ at 50, 20, 5 K; Fig. 5(b)). A transverse rate cannot tell static broadening from slowing, as the paper says in Sec. IV B 1; Sec. V nevertheless concludes slowing "rather than static" freezing. Without a demonstrated slowing and an excluded glass (I-3), the decoupling of the ferromagnetic response from glassiness has no support, and neither does the statement that this sheds new light on that regime. The ferromagnetic growth itself stands.

Resolution: longitudinal-field μSR at 5-40 K and dense, high-statistics ZF points through Tf.

#### I-2: The site redistribution above 325 K depends on which fit is used (E-08)

![Fig. 5(a) asymmetries above the Table S1 fit results](figures/af3_fig5a_vs_tableS1.png)

*Compare the green AF3 points at 350-375 K (about 0.002 and 0.001) with the last two rows of the table (0.039 and 0.034). From Fig. 5(a) and Table S1 of Miniotaite et al., arXiv:2608.01892v2; cropped and stacked.*

Fig. 5(a) shows AF3 falling from 0.028 (300 K) to 0.0019 ± 0.0011 (350 K) while AF1 rises. Table S1 gives, for the unconstrained two-frequency fits at the same temperatures, AAF3 = 0.039(12) at 350 K and 0.034(22) at 375 K, no lower than at 275-300 K. With those values AF3 does not fall, so a shift of weight from AF3 to AF1, and with it a shift of site population, is not established (Table S1 does not list AF1). Table S1 is a test with the added amplitude left free, but the paper states no constraint that would make Fig. 5(a) differ from it. The paper offers thermal expansion tentatively (E-09); the effect itself is the problem.

Resolution: one consistent fit set for 300-400 K, both solutions with χ² and correlations, and a repeat with high statistics.

### 3.2 Major

#### I-3: A static glassy fraction is not excluded (C-04, C-05, A-08)

The ZF spectra show no separate Kubo-Toyabe-like signal. Muons in an ordered lattice see fields of 1.2-2.1 T (from 170-280 MHz), so freezing of clusters or spin components would change damping and small amplitudes, not produce such a form; these are the poorly determined quantities. The statement that an excess-Mn glass "should result in a resolvable static component" comes without a calculation. The AC peak positions show no trend, but with about 1.2 K point spacing only a Mydosh parameter above about 0.05 is excluded, while canonical spin glasses are quoted at 0.005-0.06 [C-013]. Feng et al. report frequency dependence together with ferromagnet-like signs in Mn3.1Sn0.9 [C-005]. The narrower statement, no Kubo-Toyabe volume and no large AC shift, stands.

#### I-4: The missing asymmetry and what it means (E-03, D-03)

Between 5 and 400 K the tail amplitude is 0.333 ± 0.001 of the sample signal (AF1+AF2+AF3+F+tail) at every temperature, although the individual terms change severalfold. This constraint is not stated (C-01). The resolved sample signal is 0.16-0.175 above Tt against 0.205 expected (0.238 measured above TN minus 0.033 background), and about 0.12-0.14 below 175 K. Static local fields, however broad or large, leave one third of a muon's polarization in a powder [C-012], so muons lost to such fields should still appear in the tail. In the fits they do not. Either the missing muons lose longitudinal polarization as well (fluctuations, muonium-like or other loss), or A0, α, the background or the powder average are off. The TF spectrum at 5 K starts near 0.068, consistent with a small tail. The broad-field account of the helical phase (D-03) and the ultrafast-depolarization reading above Tt (E-03) are therefore open. The paper's domain-wall idea is stated as tentative (E-04).

Resolution: fits with a free tail, longitudinal-field runs, an A0 reference on the same mount.

#### I-5: The helical-phase lineshape and its reading (D-04, D-05)

No χ² or figure is given for the Bessel or shifted-Overhauser fits that the damped cosine is said to beat. The fitted phase is +20.3°, while J0, the incommensurate form cited, tends to a −45° phase in the same convention; 20° is also what a time offset of 0.2-0.3 ns would give. Amplitude-modulated order is reported by scattering [C-004, C-009], but this fit does not test it. That damped cosines describe the spectra (χ²/ndf about 1) stands.

#### I-6: "Homogeneous" and "highly dynamic" (D-09, F-01)

The amplitude transfer is gradual. Nothing measures homogeneity, and Sec. V reads the same data as coexisting local environments. The phase is scaled with the AF2 amplitude, which builds the two-environment picture into the fit. No dynamic measurement supports "highly dynamic".

#### I-7: The easy-axis statement is reversed against its sources (D-10, D-11)

The paper says earlier work has the easy axis rotating "from the helical [112̄0] direction to the IT-AFM [0001] direction". Duan et al. give [112̄0] as the lowest-energy direction of the **triangular** state, with [0001] in one of two helical states [C-002]. Sung et al. assign both to spiral states [C-003], and neutron polarimetry finds in-plane moments in the triangular phase [C-004]. The suggestion that these rotations are a consequence of the crossover seen here should be withdrawn.

## 4. Minor and cosmetic points

- A-03: the 275 K feature reads about 40 K wide (10-90%), not 20 K.
- A-04: ZFC and FC are split far above Tf.
- A-07: hosting of the FM signal by the main phase is not tested (worded "might").
- A-09: "about 1%" rests on a reference moment (25 emu/g) below the cited work's 30 kOe values (28-49 emu/g) and a 0.1 T step.
- A-10: only the abstract of [36] was read; it covers Mn-deficient Mn5Sn3 (x = 0) but gives no temperatures to compare with Mn2Sn.
- A-12, D-12: statements cited to [16], [27] could not be checked.
- D-02: "three stopping sites predicted by DFT" overstates [32], which finds three candidate site types, drops one as improbable and concludes there are two [C-001, preprint]. No conclusion rests on the count.
- Reference [15]: the author list printed (Zhao, Hou, Deng, Wang) does not match the publisher record, which lists nine authors with J. J. Deng first [C-011].
- B-02, C-01: background absent at 420 and 450 K; the tail constraint is undisclosed.
- C-03: AF is not constant (0.026 to 0.015).
- D-06, D-07: parameters are not flat to 150 K; no power law is shown for the 225 K "kink".
- E-04, E-09: tentative explanations without a test.
- E-07: the significant 375 K component of Table S1 is not the one plotted.
- p.6 repeats the sentence on φ = 0°; Sec. IV B has "do not need not".

## 6. References

Supports use: [23], [24], [17] (domains), [32] (fit form). Supports in part: [35], [34]. Contradicts use: [41] and [42] (easy axis), [32] (three sites). Could not access beyond an abstract that does not settle the point: [16], [36], [15]. [27] was checked as a record only.

## 7. Methods

Sample composition, TF calibration and background, and F-test tabulation are sound. Gaps: the undisclosed one-third constraint; disagreement between tested and plotted fits; no longitudinal field; coarse AC temperature steps; no fit window, χ² for alternative models, raw data or fit files.

## 8. What would settle the open questions

The smallest set for the Critical findings is items 1 and 2.

1. Refit 300-400 K consistently and publish both solutions (I-2).
2. Longitudinal-field μSR and dense ZF points through 5-40 K (I-1, I-3).
3. Fits with the tail amplitude free, and an A0 reference (I-4).
4. χ² table for the lineshapes, with φ free per component (I-5).
5. Finer AC susceptibility with χ″, on this batch and an excess-Mn control (I-3).
6. Site and local-field calculation for the neutron structures (I-5, D-02).
7. Deposit raw histograms and musrfit files.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Three transitions | established |
| A-06: Growing FM response | established |
| B-01: Néel temperature | established |
| C-04: No static spin glass | established in part |
| C-06: Slowing of spin fluctuations | not established |
| C-07: FM and glassiness decoupled | not established |
| D-04: Best-fit lineshape | established in part |
| D-05: Consistency with scattering | established in part |
| D-09: Homogeneous crossover | established in part |
| E-02: Missing fraction of about 20% | established |
| E-03: Ultrafast depolarization | established in part |
| E-08: Site-population shift above 325 K | not established |
| F-01: Dynamic, coexisting, continuous | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition | 1 | Supported | none | High |
| A-02 | Three transitions | 1 | Supported | none | High |
| A-03 | Width of the 275 K transition | 1 | Partially Supported | Minor | Medium |
| A-04 | Bifurcation below Tf | 1 | Partially Supported | Minor | High |
| A-05 | Coercivity growth | 1 | Supported | none | High |
| A-06 | Growing FM response | 1 | Supported | none | High |
| A-07 | FM intrinsic to main phase | 2 | Unsupported | Minor | Medium |
| A-08 | No AC frequency shift | 2 | Partially Supported | Major | Medium |
| A-09 | Impurity fraction | 1 | Partially Supported | Minor | Medium |
| A-10 | Mn2Sn transition shifts | 1 | Cannot Evaluate | Minor | Low |
| A-11 | Weak FM of IT-AFM | 1 | Supported | none | High |
| A-12 | Neutrons see no change at Tf | 1 | Cannot Evaluate | Minor | Low |
| B-01 | Néel temperature | 1 | Supported | none | High |
| B-02 | TF background fixes ZF background | 1 | Partially Supported | Minor | High |
| B-03 | Two small TF recoveries | 1 | Supported | none | High |
| B-04 | Signal from main phase | 1 | Supported | none | High |
| C-01 | ZF non-oscillatory terms | 1 | Partially Supported | Minor | High |
| C-02 | Relaxation peak at Tf | 2 | Unsupported | Major | High |
| C-03 | Fall of the fast rate | 1 | Partially Supported | Minor | High |
| C-04 | No static spin glass | 2 | Partially Supported | Major | Medium |
| C-05 | Excess-Mn glass would be seen | 2 | Unsupported | Major | Medium |
| C-06 | Slowing of spin fluctuations | 2 | Unsupported | Critical | High |
| C-07 | FM and glassiness decoupled | 2 | Unsupported | Critical | High |
| D-01 | Three frequencies at 5 K | 1 | Supported | none | High |
| D-02 | Three predicted sites | 1 | Contradicted | Minor | Medium |
| D-03 | Low asymmetry from broadening | 2 | Unsupported | Major | Medium |
| D-04 | Best-fit lineshape | 2 | Partially Supported | Major | Medium |
| D-05 | Consistency with scattering | 2 | Partially Supported | Major | Medium |
| D-06 | Parameters flat to 150 K | 1 | Partially Supported | Minor | High |
| D-07 | Kink at 225 K | 1 | Unsupported | Minor | Medium |
| D-08 | Spectral weight redistribution | 2 | Supported | none | High |
| D-09 | Homogeneous crossover | 2 | Partially Supported | Major | Medium |
| D-10 | Easy-axis history | 1 | Contradicted | Major | High |
| D-11 | Easy-axis explanation | 2 | Contradicted | Major | Medium |
| D-12 | Neutron window of 60 K | 1 | Cannot Evaluate | Minor | Low |
| E-01 | AF2 unresolved at 275 K | 1 | Supported | none | High |
| E-02 | Missing fraction of about 20% | 2 | Supported | none | Medium |
| E-03 | Ultrafast depolarization | 2 | Partially Supported | Major | Medium |
| E-04 | Domain-wall origin | 2 | Unsupported | Minor | Medium |
| E-05 | Paramagnetic recovery | 1 | Supported | none | High |
| E-06 | Rates rise below TN | 1 | Supported | none | High |
| E-07 | AF3 significant at 375 K | 1 | Partially Supported | Minor | High |
| E-08 | Site-population shift above 325 K | 2 | Unsupported | Critical | Medium |
| E-09 | Thermal-expansion cause | 2 | Unsupported | Minor | Medium |
| F-01 | Dynamic, coexisting, continuous | 2 | Partially Supported | Major | Medium |
| F-02 | New light on the glass regime | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Bhattacharya et al., doi:10.1103/PhysRevB.110.094432 | full_text | confirmed |
| C-002 | T. F. Duan et al., doi:10.1063/1.4929447 | abstract | confirmed |
| C-003 | N. H. Sung et al., doi:10.1063/1.5021133 | full_text | confirmed |
| C-004 | J. J. Cederholm et al., doi:10.1103/dh99-3xkn | full_text | confirmed |
| C-005 | W. J. Feng et al., doi:10.1103/PhysRevB.73.205105 | abstract | confirmed |
| C-006 | R. Fuglsby et al., doi:10.1063/1.4913821 | full_text | confirmed |
| C-007 | J. H. Xu et al., doi:10.1063/1.4798308 | abstract | confirmed |
| C-008 | R. Yano et al., doi:10.1063/5.0195211 | abstract | confirmed |
| C-009 | Y. Chen et al., doi:10.1103/PhysRevResearch.6.L032016 | full_text | confirmed |
| C-010 | Y. Song et al., doi:10.1103/PhysRevB.101.144422 | abstract | confirmed |
| C-011 | J. J. Deng et al., doi:10.1088/1361-6463/ac5da7 | abstract | corrected |
| C-012 | S. J. Blundell et al., arXiv:cond-mat/0207699 | full_text | confirmed |
| C-013 | J. J. B. Levinsky et al., arXiv:2202.04983 | full_text | confirmed |

## Appendix C: Limits of this review

- Raw μSR data and fit files were not available; no spectrum was refitted. Parameter values were read from the vector graphics of the figures.
- The conclusion that the tail is constrained is inferred from the plotted values, not from a statement in the paper.
- Read as preprints only: [32], [42], [17], [23], [35]. The [32] finding (D-02) rests on the preprint version.
- Abstract only: [41] (which settles I-7), [24], [16], [36], [34], [15]. [27], [31], [39], [40] were not read.
- The journal version of the paper under review (DOI listed on arXiv) was not opened.
