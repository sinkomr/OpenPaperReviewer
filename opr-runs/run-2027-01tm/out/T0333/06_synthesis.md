# Review of "In-plane ferromagnetism-driven topological nodal-point superconductivity with tilted Weyl cones"

| | |
|---|---|
| Paper | arXiv:2601.03929v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Co monolayer islands on Nb(110), their structure, tunneling spectra at 300 mK, and models, and concludes that the system is a nodal-point topological superconductor with tilted Weyl cones. The structure, the filled superconducting gap on the islands, the stronger low-energy signal at edges and defects, and the model's symmetry argument hold. The identification holds only in a weaker form: the data are consistent with such a phase but do not single it out. The most important reason is that the paper's own simulation produces the same double peak with spin–orbit coupling switched off, where there are no Weyl cones or tilt (E-01, E-02). In addition, the magnetization direction is calculated rather than measured (A-06), and the feature near zero energy is at the limit set by the stated lock-in modulation and appears only after a deconvolution whose substrate control is imperfect (B-01, B-02, B-05). The statement that type-I nodes are predicted for this system is contradicted by the reviewer's calculation with the paper's fitted parameters (C-07).

**In plain language.** The authors put a one-atom layer of cobalt on a superconductor and saw electronic states inside the superconductor's energy gap, with a small dip in the middle. They argue this signals an exotic "topological" state. The pictures and spectra are informative, but more ordinary explanations are not ruled out, and the dip is close to the smallest detail the stated settings can resolve.

## 2. What the paper establishes

- A (3×1) reconstructed Co monolayer on Nb(110), seen by STM and LEED, with a relaxed DFT geometry consistent with it (A-01, A-03, A-04).
- A calculated in-plane ferromagnetic ground state (A-05) and magnetic pair breaking on the islands (A-07, B-04).
- Enhanced low-bias conductance at edges and interior defects, and interior-weighted intensity at higher bias (B-06, B-07, B-10).
- Within the models: effective time reversal protects point nodes for in-plane moments with a twofold axis, out-of-plane components gap them, nodes pair with opposite charge, spin–orbit coupling tilts them, and type I or II depends on parameters (C-01 to C-04, C-06, D-02, D-04, E-05).
- Raw spectra are shown beside processed ones, and the paper states that its tight-binding parameters are tuned to the data.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The measured double peak does not single out tilted Weyl cones (E-02)

The tuned tight-binding model gives two maxima and a minimum at the Fermi level without spin–orbit coupling (Fig. D3c), where the model has a nodal line and no Weyl cones (Fig. D2d). With the main-text spin–orbit values the edges are enhanced over the whole ±0.08 meV window (Fig. D3a), which the paper gives as the best agreement (App. D); that is a modest difference in a fitted model, and another spin–orbit choice gives a zero-energy peak on one edge orientation (Fig. D3e). The fitted model's nodes lie only a few µeV from the Fermi level (reviewer's calculation), so no measured quantity probes the tilt. The narrower statement that stands is that a tuned model with tilted cones is consistent with the spectra. Resolving it needs momentum-resolved or orientation-dependent evidence that differs between these cases.

#### I-2: The nodal topological phase is compatible with the data but not singled out (E-01, E-03)

No edge mode, interference-pattern evidence of nodes, measured magnetization or control such as a gapped reference system is reported. Gap-filling trivial Shiba bands are not excluded: reconstructed ferromagnetic Fe monolayer islands on the same substrate show dense disordered bands and no topological gap or edge modes [C-005], and edge-localized Yu–Shiba–Rusinov states on CrCl3/NbSe2 were judged non-topological [C-003]. Nodal-phase identifications in related systems used edge modes [C-007, C-008]. The symmetry argument is sound: in-plane moments and a twofold axis give nodes if a Shiba band crosses zero energy. Its first premise is calculated only, and the second condition is assumed. The narrower statement that stands is that the spectra are consistent with this predicted phase.

#### I-3: In-plane ferromagnetism is calculated, not observed (A-06)

The abstract and Sec. 2.3 state it as a property of the sample. The support is DFT plus a spin model, which favours in-plane over out-of-plane order by 0.304 meV/atom; no magnetic measurement is reported. Any out-of-plane component would gap the nodes. Spin-resolved STS or XMCD would settle it.

#### I-4: The feature near zero energy is not secured against the measurement and processing (B-01, B-02, B-05)

The Methods give an 80 µV r.m.s. lock-in modulation. By the reviewer's calculation this averages dI/dV over a semicircular window of 113 µV half-width (about 0.2 meV full width at half maximum), so the stated resolution "smaller than 100 µeV" does not follow (B-01). The deconvolution has no modulation term and no stated regularization, and its output for bare Nb is slightly negative in the gap with a bump of about 0.03 arb. u. at zero, against a dip of about 0.04–0.08 arb. u. on the islands (B-02). The dip recurs on all five islands and along a line cut, so it is probably not random noise; but positions of the flanking maxima scatter over about 0.1–0.3 meV and the raw spectra do not resolve a splitting (B-05). A misprinted modulation value would remove the first point only.

![Deconvolved average spectra with the bare-Nb curve](figures/fig4d_substrate.png)

*Look at the brown bare-Nb curve at E = 0: inside a hard gap it should be flat, but it has a bump about as wide as the feature claimed on the islands (black, grey). From Fig. 4d of Bazarnik et al., arXiv:2601.03929v1; cropped, reproduced for comment.*

#### I-5: The answer to the non-topological alternative is not shown by the model (E-04)

The Discussion says imperfections create additional topologically non-trivial edges that generate the observed intensity. The simulated island includes holes and shows brighter boundaries (Fig. 6b), but edge enhancement at zero energy occurs without Weyl nodes (Fig. D3c), the slab spectra show no visible edge states for the main parameters (Fig. D2b,c), and no analysis shows that the defect boundaries are topological.

#### I-6: The type-I prediction is contradicted by the fitted model (C-07)

The Introduction says type-I nodes are predicted for this system. Diagonalizing Eq. (9) with the fitted parameters of Fig. 6 (reviewer's calculation) reproduces the ten nodes of Fig. D2a. Only the two on the qx = 0 line are type I; the other eight are type II, with tilt ratios above 7 where type II begins at 1. Fig. 3 uses illustrative parameters and does not establish the type for Co/Nb(110). The authors could settle this by listing the tilt at each node.

## 4. Minor and cosmetic points

- A-02: "energetically most favorable" rests on one relaxed cell.
- A-08: "very strong exchange coupling" has no number.
- B-03: the plotted bare-Nb curve is not a hard gap, although the raw data are.
- B-08, B-09: maps and waterfall do not by themselves show edge enhancement of a double peak.
- B-11: the triple maximum is not discernible.
- C-05: in Eq. (C5), vx,y should be 3Jsy l/4 in magnitude (printed 5/4) and vy,0 has the opposite sign; the type criterion is unaffected.
- D-01: model peaks are near ±0.07 meV, not ±0.1 meV.
- D-03: edge enhancement at zero energy exists without spin–orbit coupling.
- D-05: model modulations at 0.13–0.19 meV are compared with data at 0.78–1.18 meV.
- E-06: ref. [28] does not give weak exchange coupling as the reason for its null result.
- Cosmetic, not registered as claims: Fig. D3 caption panel letters; Fig. 2 caption names Fig. 1e where the text names Fig. 1c; "Appendix's".

## 6. References

Refs. [1], [12], [13], [14], [24], [29], [41] and [42] support their use (preprint versions read). Ref. [28] supports the null result but not the cause given. Ref. [39] gives "about 100 µeV" for the instrument (abstract only). Goedecke et al. on Fe/Nb(110) is relevant and not cited [C-005].

## 7. Methods

Structure determination is sound. Magnetism rests on calculation. Spectroscopy has raw data, a substrate reference and five islands, but the modulation is large for the feature and the deconvolution is unvalidated. The analytic model is sound apart from two appendix coefficients; the tuned model does not discriminate between interpretations, and most of its nodes are type II. One preparation is reported for the low-temperature data, and no data or code statement was found.

## 8. What would settle the open questions

No finding is Critical. The smallest set for the main Major findings on the headline claims is 1 and 2:

1. Spectra and maps with modulation of a few µV (or with the modulation included in a regularized, substrate-validated deconvolution).
2. An observable that separates tilted point nodes from a nodal line or trivial band: quasiparticle interference on an ordered, larger island, or orientation-dependent edge spectra, with model predictions for each case.
3. Spin-resolved STS or XMCD for the magnetization direction.
4. Simulations with the observed defects and parameters tied to first principles.
5. A second preparation and tip; deposited raw spectra and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: evidence of a nodal-point topological superconducting phase | established in part |
| E-02: the double peak is a nodal phase with tilted Weyl cones | established in part |
| E-03: in-plane FM plus superconductivity established as a design route | established in part |
| A-06: in-plane ferromagnet | established in part |
| B-05: double-peak feature at about ±100 µeV | established in part |
| C-01: effective time reversal protects nodes (model) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | (3×1) reconstruction | 1 | Supported | none | High |
| A-02 | DFT lowest-energy structure | 1 | Partially Supported | Minor | High |
| A-03 | Simulated STM image | 1 | Supported | none | Medium |
| A-04 | Twofold symmetry preserved | 1 | Supported | none | Medium |
| A-05 | Calculated magnetic ground state | 2 | Supported | none | Medium |
| A-06 | Island magnetization as fact | 2 | Partially Supported | Major | High |
| A-07 | Magnetic moments from in-gap states | 1 | Supported | none | Medium |
| A-08 | Very strong exchange coupling | 2 | Unsupported | Minor | Medium |
| B-01 | Stated energy resolution | 1 | Contradicted | Major | Medium |
| B-02 | Deconvolution retrieves the LDOS | 2 | Partially Supported | Major | Medium |
| B-03 | Hard gap on bare Nb | 1 | Partially Supported | Minor | High |
| B-04 | In-gap states at all energies | 1 | Supported | none | High |
| B-05 | Double peak at ±100 µeV | 2 | Partially Supported | Major | Medium |
| B-06 | Feature strongest at edges | 2 | Supported | none | Medium |
| B-07 | Edge enhancement in maps | 1 | Supported | none | High |
| B-08 | Maps confirm the double peak | 2 | Partially Supported | Minor | Medium |
| B-09 | Waterfall shows edge enhancement | 2 | Partially Supported | Minor | Medium |
| B-10 | Bulk states at higher bias | 1 | Supported | none | High |
| B-11 | Confinement interference pattern | 1 | Partially Supported | Minor | Medium |
| B-12 | Co adatoms show no YSR states | 1 | Supported | none | High |
| C-01 | Effective time reversal and nodes | 2 | Supported | none | High |
| C-02 | Out-of-plane component gaps | 1 | Supported | none | High |
| C-03 | Weyl nodes with opposite charge | 2 | Supported | none | High |
| C-04 | Spin–orbit needed for nodes and tilt | 1 | Supported | none | High |
| C-05 | Linearized cone parameters | 1 | Contradicted | Minor | High |
| C-06 | Type I or II by parameters | 2 | Supported | none | High |
| C-07 | Type I for Co/Nb(110) | 2 | Contradicted | Major | Medium |
| D-01 | Double peak reproduced | 2 | Partially Supported | Minor | High |
| D-02 | No induced gap in model | 1 | Supported | none | High |
| D-03 | Edge enhancement needs spin–orbit | 2 | Partially Supported | Minor | High |
| D-04 | No visible edge states | 1 | Supported | none | High |
| D-05 | Higher-energy modulations agree | 2 | Unsupported | Minor | Medium |
| E-01 | Evidence of nodal topological phase | 3 | Partially Supported | Major | Medium |
| E-02 | Feature identified with tilted cones | 3 | Partially Supported | Major | Medium |
| E-03 | Design route established | 2 | Partially Supported | Major | Medium |
| E-04 | Imperfections create topological edges | 3 | Unsupported | Major | Medium |
| E-05 | Type I/II platform | 2 | Supported | none | Medium |
| E-06 | CrCl3/NbSe2 null and weak coupling | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Głodzik and Ojanen 2020 | full_text | confirmed |
| C-002 | Küster et al. 2021 | full_text | confirmed |
| C-003 | Cuperus et al. 2025 | full_text | confirmed |
| C-004 | Wiebe et al. 2004 | abstract | confirmed |
| C-005 | Goedecke et al. 2022 | full_text | confirmed |
| C-006 | Soluyanov et al. 2015 | full_text | confirmed |
| C-007 | Bazarnik et al. 2023 | full_text | confirmed |
| C-008 | Brüning et al. 2025 | full_text | confirmed |
| C-009 | Li et al. 2016 | full_text | confirmed |
| C-010 | Schneider et al. 2021 | full_text | confirmed |
| C-011 | Soldini et al. 2023 | full_text | confirmed |

## Appendix C: Limits of this review

- Raw data and simulation code were not available; values were read from figures with the stated reading uncertainties.
- The lock-in broadening figures assume the stated 80 µV r.m.s. applies to Figs. 4 and 5.
- The deconvolution was not repeated.
- The node types (C-07) and node energies come from the reviewer's own diagonalization of Eq. (9) with the printed parameters; the authors' code was not available.
- Most sources were read as arXiv preprints; ref. [39] only as an abstract.
- Background references were not deep-dived; those without an identifier were not looked up.
- The island simulations were not rerun; Eq. (C5) was recomputed from Eq. (C4).
