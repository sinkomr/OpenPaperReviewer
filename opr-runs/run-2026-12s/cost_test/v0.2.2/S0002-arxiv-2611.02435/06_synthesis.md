# Review of "Experimental realization of loss-induced quadrupole topology from a gapped trivial insulator in RLC circuits"

| | |
|---|---|
| Paper | arXiv:2611.02435, v1 (2 Nov 2026) |
| Notices on the paper | none found on the arXiv abstract page (opened 2026-12-18); no ancillary files; no published version sought |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.2 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high (Phases 0-6). Phase 7 in a fresh sub-agent: claude-sonnet-5-5; effort: none exposed |
| Tool | Claude Code 2.1.352 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplemental Material (Ref. [76]) was not supplied, and the Code Ocean repository named for data and code could not be opened from this run; claims whose evidence is only there are marked accordingly. Of the outside sources, [57], [61], [66], [30] and [75] were opened in full; the abstracts of [59] (the paper's theoretical source), [58] and [55] were read; [56], the JCGM benchmark and the FAIR principles were not opened, so statements leaning on them stay marked unverified.

## 1. Summary

The paper builds a 4 x 4-cell square-octagon RLC board and measures node-to-ground impedance spectra and maps. At lambda = C2/C1 = 10, where the Hermitian circuit is predicted to be a trivial insulator and shows no corner concentration (Fig. 4b), connecting grounding resistors to four of the eight sublattices produces a corner-dominated impedance response at the design frequency, clearer at R = 6.61 mohm than at 100 mohm (corner-to-ungrounded-node ratios 3.87 and 1.45). That observation is well supported, and the same-board before-and-after design is sound. What is not shown is that this is a loss-driven topological transition: both lossy samples are nominally 8 and 120 times above the predicted threshold, there is no sub-threshold lossy sample or sweep, the bulk topology is calculated and not measured, no control shows that the response differs from simply grounding those nodes, and the paper's own corner ratios imply grounded-node impedances several times to 60 times above the physical upper bound R, so the real loss strength is not established. Several statements in the abstract and conclusion therefore outrun the measurements.

**In plain language.** The authors built a circuit board that, without any resistors, is predicted to have no special "corner" behaviour, and showed that adding small resistors to some nodes makes the electrical response pile up at the four corners, more so for the smaller resistor. That is a real, clearly measured effect. But they did not show the resistors are acting through the topological mechanism the theory describes, rather than in a simpler way, and they did not measure the strength of the "loss" directly.

## 2. What the paper establishes

- A model, supported by an earlier paper on the same lattice ([61], opened), in which on-site loss on four sublattices takes a trivial Hermitian insulator into a quadrupole phase above gamma_bar_c = 2 sqrt(lambda^2 - 2) (A-01, A-02), and a correct mapping of that loss onto grounding resistors, gamma_bar = 1/(omega_c R C1) (A-03). These are theory; the SM-level numerics were not seen.
- A Hermitian reference board (lambda = 0.1) with a corner-dominated impedance response, unequal among corners and at a frequency ~8% above the theoretical resonance (B-02), and a trivial Hermitian circuit (lambda = 10) with no corner concentration (D-05, D-06).
- The same lambda = 10 board with resistors on b, c, f, g shows a bulk to edge to corner progression with frequency (D-02) and corner-dominated maps at R = 6.61 mohm, a weaker one at 100 mohm (D-03).
- Greater corner contrast at the smaller R, by both ratio definitions (E-01).
- Methods done well: the same board is measured before and after adding the resistors, so the reactive network is unchanged (C-01, D-05); the paper gives the ratio against ungrounded nodes as well as against all nodes; it states its own limits (single disorder realization, qualitative explanation, windows not equal to a gap); the quoted frequencies and loss values recompute (f_c = 1.0273 MHz, gamma_bar = 2.34e3 and 1.55e2).
- The novelty relative to the earlier loss-induced experiment [57], which started from a gapless Hermitian system, is accurately drawn (G-02); [58], an earlier circuit experiment, was read in abstract only.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A corner impedance response is shown, but a loss-driven topological transition, the topology and the alternative of strong grounding are not (D-01, G-03)

The experiment measures corner-dominated impedance. The quadrupole index and the gap closing are calculated in the SM (not supplied). Both lossy boards sit far above the predicted threshold of 19.8 (nominally gamma_bar ~ 1.5e2 and 2.3e3), so no measurement shows the circuit going through, or sitting near, the transition, and there is no lossy sample predicted to be trivial. The earlier experiment the paper cites as precedent ([57], opened) included a loss configuration that opens a trivial gap with no in-gap mode, and measured the bulk gap and gapped edge states. At 1/R ~ 151 S against omega_c C1 ~ 0.065 S the grounded sublattices are effectively shorted, so the remaining lattice is a reconfigured one; the paper itself describes induced damping proportional to lambda^2/gamma_bar in the retained subspace; no Hermitian circuit with those nodes grounded is shown. Corner amplitudes are unequal (52 vs 30 ohm in Fig. 4d; 6-fold in Fig. 2f), and the weaker R = 100 mohm board does not separate corners from edge nodes. Supported narrower statement: adding patterned grounding to a trivial Hermitian lambda = 10 circuit produces, and increasingly with smaller R, a corner-dominated impedance response, consistent with the predicted phase. What would resolve it: a sweep of R through gamma_bar_c on the same board with a node-shorted Hermitian control, and a bulk or edge measurement.

#### I-2: The effective loss strength is not established and the paper's own ratios exceed a physical bound (C-02)

The nominal gamma_bar recomputes correctly (2.34e3; 155 at R = 100 mohm). But the quoted ratios 2.677, 7.671 (all noncorner nodes) and 1.452, 3.870 (ungrounded noncorner nodes), with 64 of 124 noncorner nodes grounded, imply a mean |Z| on the grounded nodes of about 0.6 ohm (c) and 0.4 ohm (d) when the corner means are read from the maps, against an upper bound |Z| <= R of 0.10 and 0.0066 ohm for a passive network. Either there is an uncorrected measurement offset of about half an ohm, or the effective grounding resistance is of that size, which would put gamma_bar at about 25-38, near the threshold of 19.8 and its simulated corner threshold (~30). This rests on my reading of the maps and on the stated node counts and ratio definitions; for R = 100 mohm the grounded nodes can also be read directly from the map (about 0.5 ohm against a bound of 0.10), while for R = 6.61 mohm the colour scale cannot resolve them and the figure rests on the ratios, which are sensitive (a 4% change in the quoted all-noncorner ratio removes the excess). The uncertainty in the corner readings cannot close a factor of 6 to 60. What would resolve it: the instrument offset (a node tied to ground), the actual resistance, and an R sweep.

## 4. Minor and cosmetic points

- D-04: the normalized concentration P-tilde (Fig. 3e) is ~0.86-0.89 of its peak at the bulk and edge map frequencies and the experimental baseline is ~0.5 against ~0.05-0.09 in simulation; the corner identification rests on the map, not on P.
- E-04: the corner metric against all noncorner nodes has a null value of about 124/60 = 2.07 in grounded circuits, so the simulated 1.1 threshold in Fig. 1b is not informative for them; the ungrounded-node ratio the paper also gives is the meaningful one.
- E-02, E-03, G-04: the modal explanation is qualitative; the trend with loss rests on two values of R.
- F-01, F-02: the disorder results come from SM figures that were not supplied and from a single realization per W; the 12.007 value uses R = 10 mohm, not the experimental 6.61 mohm. Cannot Evaluate.
- No uncertainty is attached to any plotted |Z_i|, ratio or the measured R; one board per configuration; the data and code repository was not reachable from this run.
- Fig. 1b simulated threshold is given only for lambda >= 4; it lies below the analytic boundary at lambda = 4-6 and above it from lambda of about 7 (~30 against 19.8 at lambda = 10).

## 5. Concerns raised at intake

Not applicable: standard review.

## 6. References

[57] (opened) supports its use and supplies the benchmark for trivial-loss controls and bulk/edge measurements; [61] (opened) supports its use and the same-model transition; [66] (opened) supports the Hermitian form of the impedance formula; [75] (opened) gives the biorthogonal response form, for a mechanical system; [30] (opened) is the circuit corner-mode precedent. [59], the theoretical source, matches its record and its abstract (read) states the loss-induced route, but its full text was not opened. [58] and [55] were read in abstract only and [56] not at all, so the clause that their Hermitian limits are gapless is checked for [57] alone; the novelty over earlier loss-induced experiments is drawn accurately for [57], and [58] is an earlier circuit experiment of resistance-induced second-order topology that a reader should compare with the present system. The background references were not opened.

## 7. Methods

Impedance measurement and calibration: gap (no uncertainty, offset not stated). Loss estimation: gap. Controls: same-board design sound; no sub-threshold or node-shorted control. Corner metric: gap (null baseline). Replication: gap, one board each. Topology evidence: calculated, not measured. Internal consistency: sound. Availability: stated, not checked; SM missing.

## 8. What would settle the open questions

1. An R sweep on the same board through gamma_bar_c (including values below it), with a Hermitian control with b, c, f, g tied to ground. Smallest set that resolves I-1.
2. The instrument offset and a direct determination of the effective on-site resistance, with uncertainties (resolves I-2).
3. A measured bulk or edge signature across the sweep.
4. Repeat measurements and a second board, with uncertainties on the ratios.
5. The SM and the repository contents, for the disorder claims and the metric details.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: experimentally realize loss-induced quadrupole topology | established in part |
| D-03: corner-localized responses consistent with the predicted quadrupole phase | established |
| E-01: enhanced corner contrast at stronger patterned loss | established |
| G-03: connects dissipation-driven topology to observable boundary responses | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Loss-driven transition with real-line-gap closing (model) | 2 | Supported | none | Medium |
| A-02 | Threshold 19.8 at lambda = 10 | 1 | Supported | none | High |
| A-03 | R and C tune loss and hopping independently | 1 | Supported | none | Medium |
| A-04 | Impedance from inverse admittance and modal weights | 1 | Supported | none | Medium |
| B-01 | lambda = 0.1 in quadrupole phase | 1 | Supported | none | Medium |
| B-02 | Corner-dominated map in Hermitian reference | 1 | Supported | none | Medium |
| B-03 | Edge- and bulk-dominated maps | 1 | Supported | none | Medium |
| C-01 | Couplings fixed when resistors added | 1 | Supported | none | Medium |
| C-02 | Nominal f_c and gamma_bar well above threshold | 2 | Partially Supported | Major | Medium |
| D-01 | Realization of loss-induced quadrupole topology | 2 | Partially Supported | Major | Medium |
| D-02 | Bulk, edge, corner progression (Fig. 3a-c) | 1 | Supported | none | Medium |
| D-03 | Corner-localized responses consistent with predicted phase | 2 | Supported | none | Medium |
| D-04 | P peak and Fig. 3c identify corner response | 1 | Partially Supported | Minor | Medium |
| D-05 | lambda = 10 without resistors: no corner concentration | 1 | Supported | none | Medium |
| D-06 | Consistent with Hermitian quadrupole and trivial phases | 1 | Supported | none | Medium |
| D-07 | Spectra agree qualitatively with theory | 1 | Supported | none | Medium |
| E-01 | Enhanced corner contrast at stronger loss | 2 | Supported | none | Medium |
| E-02 | Contrast difference consistent with Eq. (3) | 1 | Partially Supported | Minor | Medium |
| E-03 | Trend with loss and role of bulk index | 2 | Partially Supported | Minor | Medium |
| E-04 | Corner metric and 1.1 threshold | 1 | Partially Supported | Minor | Medium |
| F-01 | Ratio 12.007 at W = 10% (simulation) | 1 | Cannot Evaluate | Minor | Medium |
| F-02 | Corner enhancement survives disorder (tested realizations) | 1 | Cannot Evaluate | Minor | Medium |
| F-03 | Earlier theory on finite-disorder corner localization | 1 | Supported | none | High |
| G-01 | Route from gapped trivial insulator by loss [59] | 1 | Supported | none | Medium |
| G-02 | Prior experiments with gapless Hermitian limit | 1 | Supported | none | Medium |
| G-03 | Connects dissipation-driven topology to boundary responses | 2 | Partially Supported | Major | Medium |
| G-04 | Loss-controlled responses; modal contributions | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Tian, Z. Tan, W. Zhang, X. Han, C. Cho, Analogous quadrupole topology induced by non-Hermiticity, Phys. Rev. B 107, 094107 (2023) | abstract | confirmed |
| C-002 | C. Wang, W. He, H. Ren, X. R. Wang, Berezinskii-Kosterlitz-Thouless-like localization-localization transitions in disordered two-dimensional quantized quadrupole insulators, Phys. Rev. B 109, L020202 (2024); read as preprint arXiv:2306.08813 | full_text | confirmed |
| C-003 | H. Gao, H. Xue, Z. Gu, T. Liu, J. Zhu, B. Zhang, Non-Hermitian route to higher-order topology in an acoustic crystal, Nat. Commun. 12, 1888 (2021); read as preprint arXiv:2007.01041 | full_text | confirmed |
| C-004 | C. H. Lee, S. Imhof, C. Berger, F. Bayer, J. Brehm, L. W. Molenkamp, T. Kiessling, R. Thomale, Topolectrical Circuits, Commun. Phys. 1, 39 (2018); read as preprint arXiv:1705.01077 | full_text | confirmed |
| C-005 | Joint Committee for Guides in Metrology, Evaluation of measurement data: Guide to the expression of uncertainty in measurement, JCGM 100:2008 (2008) | metadata | unverified |
| C-006 | S. Imhof, C. Berger, F. Bayer, J. Brehm, L. W. Molenkamp, T. Kiessling, F. Schindler, C. H. Lee, M. Greiter, T. Neupert, R. Thomale, Topolectrical-circuit realization of topological corner modes, Nat. Phys. 14, 925 (2018); read as preprint arXiv:1708.03647 | full_text | confirmed |
| C-007 | H. Schomerus, Nonreciprocal response theory of non-Hermitian mechanical metamaterials: Response phase transition from the skin effect of zero modes, Phys. Rev. Research 2, 013058 (2020); read as preprint arXiv:1908.06312 | full_text | confirmed |
| C-008 | J. Wu, X. Huang, Y. Yang, W. Deng, J. Lu, W. Deng, Z. Liu, Non-Hermitian second-order topology induced by resistances in electric circuits, Phys. Rev. B 105, 195127 (2022) | abstract | confirmed |
| C-009 | H. Wetter, M. Fleischhauer, S. Linden, J. Schmitt, Observation of a Topological Edge State Stabilized by Dissipation, Phys. Rev. Lett. 131, 083801 (2023) | abstract | confirmed |
| C-010 | A. Hashemi, E. L. Pereira, H. Li, J. L. Lado, A. Blanco-Redondo, Observation of non-Hermitian topology from optical loss modulation, Nat. Mater. 24, 1393 (2025) | metadata | unverified |
| C-011 | M. D. Wilkinson et al., The FAIR Guiding Principles for scientific data management and stewardship, Sci. Data 3, 160018 (2016) | metadata | unverified |
| C-012 | W. A. Benalcazar, B. A. Bernevig, T. L. Hughes, Electric multipole moments, topological multipole moment pumping, and chiral hinge states in crystalline insulators, Phys. Rev. B 96, 245115 (2017) | metadata | unverified |

## Appendix C: Limits of this review

- Supplemental Material (S1-S7, Figs. S3-S5) not supplied; seven claims depend on it in part (A-01, A-03, E-02, E-04 definitions, F-01, F-02, D-04).
- Code Ocean repository (doi:10.24433/CO.6211221.v1) not reachable from this session; raw data and code unchecked.
- [59] read in abstract only; [58] and [55] in abstract only; [56] and the background references not opened. JCGM 100:2008 and the FAIR principles not opened.
- Values read from figures carry reading uncertainties of roughly +/-10% of the colour scale; the grounded-node estimate in C-02 depends on these readings and on the stated node counts and ratio definitions.
- The paper was reviewed as arXiv v1 only.
