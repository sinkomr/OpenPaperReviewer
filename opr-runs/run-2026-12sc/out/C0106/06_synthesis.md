# Review of "Non-ergodic Area Scaling of Andreev Transport in Al/AlOx/Al Tunnel Junctions"

| | |
|---|---|
| Paper | arXiv:2611.17511v1 (the PDF title reads "Josephson Junctions") |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports dc subgap measurements on 134 Al/AlOx/Al junctions. It finds that the ratio of the current below the gap edge to the current above it, tau_e = I2/I1, rises with area for high-aspect-ratio and small square junctions, falls for large squares, and is barely visible in the normal-state conductance. That area dependence is measured in several batches and stands. The explanation does not: the paper attributes it to non-self-averaging sampling of rare thin channels, but that mechanism predicts junction-to-junction scatter of an order of magnitude or more, which the paper itself notes is not observed and while replicate junctions mostly agree to within about 30 %. The reading of I2 as purely two-particle junction current, the "both dimensions" threshold rule and the comparison with qubit harmonics also need narrowing or evidence.

**In plain language.** Small superconducting junctions used in quantum computers were found to carry a small extra current that does not grow simply in proportion to their size. The measurement of that size effect looks real. The proposed cause, a few very thin spots picked up by chance, would make identical junctions behave very differently, and they do not. The link to qubit performance is not yet tested.

## 2. What the paper establishes

- Normal-state conductance is proportional to area while the subgap ratio changes by up to an order of magnitude (A-06, B-14).
- tau_e rises with area in the three high-aspect-ratio sets up to about 0.4 um2 (B-01), and rises then falls in square junctions in two batches (B-03), at batch-dependent positions (B-06).
- Replicate junctions mostly agree closely, and Ne is nearly constant for small squares (B-10).
- The I_n ~ tau^n scaling is standard theory (A-04). Within the fitted model, about ten channels carry over 90 % of I2, which I reproduced (D-07). The upper bound on the second roughness parameter follows within the model (D-04). A growing edge-only source is excluded for large squares (D-09).
- The model is written out well enough to re-implement, and several batches and exposures were measured.

## 3. Main problems

### 3.1 Critical

#### I-1: The proposed mechanism predicts scatter that the data do not show (D-06, D-05)

The paper attributes the scaling to non-self-averaging statistics. It states that Monte Carlo sampling of its own thickness distribution gives randomness "1-2 orders of magnitude larger than experimentally observed" (p33, Fig. S8) and fits with order statistics, the typical junction, instead. I sampled independent channels with the Table 1 values (600 junctions per case): the 16th-to-84th percentile ratio of tau_e is 16 to 24 for square junctions and 6 to 9 for HAR A. Replicates in Fig. 3b,e mostly agree to within about 30 %. A mechanism defined by sample-to-sample fluctuation cannot be rescued by removing the fluctuation. The order-statistics fit (D-05) therefore shows that a curve of this form can follow the trends, not that sampling produces them; the sampled median is also 1.3 to 2 times the value fitted. What would resolve it: the measured distribution of I2 over many identical junctions against sampled predictions, or a model with a reproducible size-dependent barrier structure. The paper notes that its Monte Carlo omits spatial correlation, which it says exaggerates the tail (Fig. S5 and S8 captions). With the same thickness distribution, correlating neighbouring channels in blocks did not narrow the spread in my sampling; it left it unchanged or widened it.

### 3.2 Major

#### I-2: The second current step is not shown to be the junction's two-particle current (A-03, C-02)

In Fig. 2b the current above Delta/e has no sharp onset like the one at 2Delta/e: it rises over 80 to 100 uV, and in the largest trace peaks near 270 uV then flattens. Tunnel-limit theory [C-001] gives a step at Delta and a monotonic rise. Greibe et al. [C-002], not cited, found that a subgap step of similar size in Al/AlOx/Al junctions dropped by up to two orders when one electrode was driven normal, and that pinholes did not explain it. No field, temperature or normal-electrode control is reported. So the inference of channel transparencies far above 1e-6 holds only if all of this current is multiple Andreev reflection. The read-off voltage is also unstated, which leaves tau_e and Ne uncertain by about a factor of two. Resolve with dI/dV and a lineshape fit, plus a control.

#### I-3: The "both dimensions" rule and the qubit trade-offs go beyond the comparison made (B-05, E-06)

Only square junctions invert, where area and both sides change together. The high-aspect-ratio junctions with a side below lth are other batches, another exposure and smaller maximum area, and they also stop rising above about 0.4 um2. The batch-to-batch shift of the peak (0.15 against about 0.45 um2) shows how much a batch difference can do. The size dependence of the dc ratio is real; that aspect ratio rather than area or batch controls it, and that it carries to qubit harmonics, is not shown. Resolve with a same-wafer matrix.

#### I-4: The two-region thickness model goes beyond, and in one respect against, the data (B-08, D-01)

- I2 is said to go to a constant value, but Fig. S4a shows it falling by 14 to 46 % from 0.35 to 1.71 um2 in all four exposures. Adding parallel channels cannot lower a current.
- "Improved oxide thickness uniformity" in large junctions is stated as a property of the devices; no thickness was measured.

#### I-5: The abstract's channel number and "added channels" reading are too firm (C-01, C-03)

For qubit-sized junctions Ne is 47 (Square A) and 274 (HAR A, B), and 349 +/- 27 in Square B. The bound of about 300 holds only if all of I2 is junction Andreev current (I-2), since any other contribution would make the true Ne larger, and only to the factor of about two that the unstated read-off leaves. Ne is a moment ratio: in the paper's model about three channels set I2, which is worth saying. That added area carries more second-order current per unit area is measured; that this is new, more transparent channels sampled by chance is I-1's open mechanism.

#### I-6: The alternative reading of the qubit harmonics does not match the cited data (E-01)

Kim et al. [C-004] find EJ2/EJ1 linear in EJ1 with a series inductance of 10 pH that agrees with an independent simulation, and bound the junction part below 0.1 %. At 231 GHz the inductive term is about 0.35 %. In HAR A and B, the sets closest to their geometry, tau_e/16 is at most about 0.05 % and flat above 0.4 um2, where their trend is linear (HAR C, which varies both sides, reaches about 0.16 %). A junction term may add to theirs; it cannot replace it.

## 4. Minor and cosmetic points

- tb, needed for every area, is not stated (about 37 nm by my inference) (A-02).
- No bias window for I1, I2 (A-05). Fig. S3 is cited for Gn but plots other quantities (A-07).
- "Order of magnitude in all HAR datasets" is 6.4, 7.5 and 3.7 times (B-02); HAR C is not one line (B-04).
- The thinnest fitted channel is said to lie well above one monolayer; from Table 1 it is 0.19 to 0.40 nm, one to two atomic steps of Al (0.20 to 0.23 nm, p11). No fitted parameter depends on the cutoffs, but the barrier formula is being used near its limit (D-03).
- lth independence of exposure is imposed by the fit (B-07). The sidewall argument does not isolate the edge (B-09).
- HAR Ne rises 3.5 times, so not "effectively constant" (B-11). Power-law fit selection unstated (B-12); square-junction collapse loose (B-13).
- Normal beats log-normal but matches at most 5 of 16 junctions (D-02).
- Disorder inherited from the metal is a hypothesis (D-08); the exposure-exponent agreement is circular (D-10).
- "Similar magnitude" holds against Ref. [21], not Ref. [16] (E-02). The dc screen is unvalidated (E-03); exclusivity of the uniform-oxide remedy unshown (E-04); the processor-scale warning depends on I-1 (E-05).
- Error bars are undefined and fit parameters carry no uncertainty; data are on request only.

## 6. References

Cuevas [27] supports the theory use. Willsch [16] supports high-transparency channels but reports harmonics 10 to 100 times larger than here, and used a Gaussian-thickness model before. Kim [21] does not support the alternative reading made of it. Aref [43] and Zeng [36] support broad thickness distributions, not this model's size dependence. Refael and Fisher [22] illustrate the concept in a spin chain (abstract read). Greibe et al. is relevant and uncited. Other references were checked for record only; [16] carries a publisher correction whose content was not read.

## 7. Methods

The wiring, filtering and breadth of samples are sound. Gaps: unstated read-off window and noise floor; no subgap control; square and HAR junctions not on a common footing; a model judged on typical rather than sampled junctions; no parameter uncertainties, code or deposited data.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) and (2).

1. I2 statistics over tens of nominally identical junctions at two or three sizes, compared with sampled model predictions.
2. A barrier model with reproducible size dependence, or microscopy of thickness against junction width.
3. dI/dV with a multiple-Andreev-reflection fit, and field, temperature or SIN controls.
4. A same-wafer area and aspect-ratio matrix, with tb stated.
5. Harmonic spectroscopy on junctions from the same wafers as the transport data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: tau_e rises with area in HAR sets | established |
| B-03: square junctions rise then fall | established |
| B-05: inversion set by both dimensions | established in part |
| B-14: invisible to Gn | established |
| C-01: <~300 effective channels | established in part |
| C-02: transparencies far above ideal | established in part |
| C-03: added area adds more transparent channels | established in part |
| D-05: reproduced by simulations | established in part |
| D-06: due to non-self-averaging statistics | contradicted |
| E-06: size and geometry trade-offs for qubits | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample set | 1 | Supported |  | High |
| A-02 | Area formula | 1 | Partially Supported | Minor | High |
| A-03 | Origin of I1 and I2 | 2 | Partially Supported | Major | Medium |
| A-04 | Step height scales as tau^n | 1 | Supported |  | High |
| A-05 | tau_e and Ne formulas | 2 | Partially Supported | Minor | High |
| A-06 | Gn scales with area | 1 | Supported |  | High |
| A-07 | Gn power law in exposure | 1 | Partially Supported | Cosmetic | High |
| B-01 | tau_e rises in HAR sets | 2 | Supported |  | Medium |
| B-02 | Order-of-magnitude rise in all HAR sets | 1 | Contradicted | Minor | High |
| B-03 | Square junctions non-monotonic | 2 | Supported |  | High |
| B-04 | HAR C collinear | 1 | Partially Supported | Minor | High |
| B-05 | Inversion set by both dimensions | 3 | Partially Supported | Major | Medium |
| B-06 | lth depends on process | 2 | Supported |  | Medium |
| B-07 | lth independent of exposure | 2 | Partially Supported | Minor | High |
| B-08 | I2 saturates | 2 | Contradicted | Major | High |
| B-09 | Sidewall overlap irrelevant | 1 | Unsupported | Minor | Medium |
| B-10 | Ne below threshold | 2 | Supported |  | High |
| B-11 | Effectively constant Ne | 2 | Partially Supported | Minor | High |
| B-12 | Ne power law | 2 | Partially Supported | Minor | Medium |
| B-13 | Small-junction collapse | 2 | Partially Supported | Minor | High |
| B-14 | Invisible to Gn | 1 | Supported |  | High |
| C-01 | Few hundred effective channels | 2 | Partially Supported | Major | Medium |
| C-02 | Transparencies far above ideal | 2 | Partially Supported | Major | Medium |
| C-03 | Added area adds more transparent channels | 2 | Partially Supported | Major | Medium |
| D-01 | Large junctions have more uniform oxide | 3 | Unsupported | Major | High |
| D-02 | Normal thickness distribution | 2 | Partially Supported | Minor | Medium |
| D-03 | Thinnest channels physical | 1 | Contradicted | Minor | Medium |
| D-04 | sigma_II bound | 2 | Supported |  | Medium |
| D-05 | Scaling reproduced by simulations | 2 | Partially Supported | Major | High |
| D-06 | Attributed to non-self-averaging statistics | 3 | Contradicted | Critical | Medium |
| D-07 | Ten channels carry I2 | 2 | Supported |  | High |
| D-08 | Disorder inherited from the metal | 2 | Unsupported | Minor | Medium |
| D-09 | Not a pure perimeter effect | 2 | Supported |  | Medium |
| D-10 | Power-law exponent as consistency check | 1 | Unsupported | Minor | High |
| E-01 | Alternative reading of qubit harmonics | 3 | Contradicted | Major | High |
| E-02 | Magnitude similar to earlier work | 2 | Partially Supported | Minor | High |
| E-03 | Subgap screen for harmonics | 2 | Partially Supported | Minor | Medium |
| E-04 | Only remedy is uniform oxide | 2 | Unsupported | Minor | Medium |
| E-05 | Rare junctions in large processors | 2 | Partially Supported | Minor | Medium |
| E-06 | Geometric and size trade-offs | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cuevas et al., PRB 54, 7366 (1996) | full_text | confirmed |
| C-002 | Greibe et al., PRL 106, 097001 (2011) | full_text | confirmed |
| C-003 | Willsch et al., Nat. Phys. 20, 815 (2024) | full_text | corrected |
| C-004 | Kim et al., arXiv:2507.08171 | full_text | confirmed |
| C-005 | Aref et al., J. Appl. Phys. 116, 073702 (2014) | full_text | confirmed |
| C-006 | Zeng et al., J. Phys. D 48, 395308 (2015) | full_text | confirmed |
| C-007 | Refael and Fisher, PRB 70, 064409 (2004) | abstract | confirmed |

## Appendix C: Limits of this review

- No raw I-V data; plot values carry about 10 to 15 % reading error.
- C-001, C-002, C-003, C-005, C-006, C-007 were read as arXiv preprints, not published versions.
- Most background references were checked for record only or not at all; the Willsch correction was not read.
- The numerical checks are mine: an ideal single-channel MAR calculation and an independent-channel version of the paper's model. Neither includes electromagnetic environment or spatial correlation.
