# Review of "Unveiling Three-Dimensional Skyrmion Transitions Through Vortices and Monopoles"

| | |
|---|---|
| Paper | arXiv:2609.36261v1 (supplement included in the PDF) |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.356 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports neutron-scattering tomography of a Co8Zn8Mn4 crystal and presents, in the reconstructed volumes, skyrmionium-like (net charge zero) textures, composite objects, and merging of skyrmion tubes near emergent monopoles, which it reads as a meron–monopole transition mechanism. The reconstructed volumes do contain such textures, and vortices and antivortices appear in all four states. The claims that these are directly observed objects, that they are metastable, and that merons and vortices drive the transitions are not established as written. The main reason is that the volumes are regularized model solutions: the cited method paper says they are not unique and not images of any part of the sample, and the angular range used gives little depth information at the scale of the features shown. The present paper does not say this and reports no test of which features the data require.

**In plain language.** The authors used neutrons to build three-dimensional pictures of tiny magnetic whirls inside a crystal. The pictures are computer models fitted to the neutron data, and many different models could fit. So the interesting shapes may be real, but the paper has not shown that the data demand them, or that anything moves or changes over time.

## 2. What the paper establishes

- Measurements at 310 K in four field and history states with sample and field rotated together (A-01, A-03); the grid size is consistent with its inputs (A-06).
- The reconstruction of the disordered 0.025 T state contains a ring-like texture whose plotted slice has Q ≈ 0 and is about twice the lattice spacing wide (B-03, B-04). These hold as properties of the reconstructed volume.
- Vortex and antivortex regions occur in every reconstructed state (E-01); this is also required by winding balance of the in-plane field.
- The earlier work [21] does report what the introduction attributes to it, as read in its arXiv version (G-05).

## 3. Main problems

### 3.1 Critical

None. Every headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Features of a model reconstruction are presented as observed structures (B-01, C-01, F-01, G-01)

The reconstruction combines a fit to the SANS data with a free-energy term; the method paper states that no portion of the sample looks exactly like the output and that many volumes can minimise the objective [C-001]. With ±10°/±5° rotation this review estimates that variation along the field finer than a few hundred nanometres is weakly constrained (05_methods.md, Topic 1; this assumes the first-order ring carries the signal), while the skyrmionium is shown over 72 nm. No phantom test for this geometry, no alternative seeds or weights, no residuals and no object counts are given. What would resolve it: show which features recur across independent reconstructions and are recovered from phantoms under the same sampling. Metastability also needs a direct stability test.

#### I-2: Merons, bimerons and monopole pairs are identified without charges (C-02, C-03, C-05)

No topological charge is reported for any region called a meron or bimeron, although the paper defines a meron by |Q| = 1/2. Fig. 3a does show adjacent opposite-coloured emergent-charge groups, but no charges are integrated, no pairing rule or slice depths are given, and one group has no visible partner. Supp. Fig. 2 gives no charge for the claimed opposite-Q merons. Resolution: integrated charge for each object and defect.

#### I-3: Static snapshots do not show a mechanism or dynamics (C-04, E-04, G-06)

Merging along depth near antivortex-like regions is co-location in static volumes. Antivortices are expected between cores anyway. No field or time sequence follows a transition, and no transport or control is measured, so "mediate", "dynamics" and the device outlook should be worded as hypotheses. [21] had already reported monopole-mediated branching and segmentation in this compound, and mentions bimerons in its slices.

#### I-4: The vortex-charge trend rests on a few chosen regions (E-02, E-03)

Mean |Q| is 0.195 (0.015 T disordered), 0.136 (0.025 T disordered), 0.033 (0.025 T ordered) and 0.14 (0.035 T ordered, including 0.32 and 0.38). Regions are hand-selected without a rule or uncertainties. The claimed inverse relation with total charge cannot be tested because no total charge is reported.

#### I-5: The simulations do not yet support the interpretation (D-01, D-02)

The listed parameters give a helical period near 32 nm against 121 nm measured, and Ms about 6.6 times the measured value, with no reduced-unit mapping. No fractional charges are reported for Fig. 4. The simulated in-plane ordering that "eliminate[s] the structures" is not shown anywhere.

#### I-6: Metastability is inferred from unreported absence (F-02)

That the objects occur only in the disordered 0.025 T state is stated without counts or the search applied to other states.

## 4. Minor and cosmetic points

- Wavelength is 8 Å on p. 3 and 10 Å on Supp. p. 2 (A-02).
- No rocking curves are shown (A-04); h and ⟨mz⟩ per state are not given (A-05).
- 140 nm equals the lattice spacing 4π/(√3 q0); no contour separation is measured (B-02).
- Fig. 2c is not symmetric as described, and energy minima cannot be compared with polarity without mz (B-05, B-06).
- The statement that these structures were not "simulated for bulk systems" conflicts with the paper's own Discussion (p. 5–6) and with the bulk simulations of Q = 0 targets and meron pairs in [30] (C-06, Contradicted).
- [58] is not the first proposal of meron-based confinement and does not claim to be (C-07).
- The vortex-barrier argument and the nucleation/disorder origin are untested hypotheses (E-05, F-03).
- "First three-dimensional visualizations" should be limited to bulk systems; lack of bulk probes overstates, given [21] (G-02, G-03).
- p. 1 places the defect monopoles in momentum space; they are real-space emergent-field monopoles (G-04).
- Fig. 4 caption refers to panels b–g; only b–e exist. Scale bars and slice depths are missing in Figs. 2 and 3.

## 6. References

[21] supports the technique and earlier monopole pathways, but not treating individual reconstructed features as images (supports in part). [58] does not support "first proposed". [27] separates momentum-space band-crossing monopoles from real-space spin-texture fields. [23] gives the bimeron definition used here. [38] and [30] were used for prior work. [51] could not be opened. The other references were checked only as bibliographic records or not at all.

## 7. Methods

Depth resolution and model dependence of the reconstruction are the two gaps that affect most claims (Topics 1–2). Topological identification is shown only for one slice (Topic 3). Selection and statistics are unreported (Topic 4). The Monte Carlo parameters do not match the sample (Topic 5). There is no data or code statement (Topic 6). Sound: co-rotation of sample and field, four measured states, self-consistent grid arithmetic.

## 8. What would settle the open questions

1. Phantom tests at ±10°/±5° with and without nested and merging textures (smallest set, with item 2, to resolve I-1).
2. Ensembles of reconstructions over seed, h and regularization weight, with residuals, reporting which features recur.
3. Integrated topological and emergent charges for every object named.
4. Automatic vortex census and total Q per state.
5. Matched Monte Carlo or micromagnetic runs with charge tracking, including the ordering protocol.
6. A field-step or time series before using "dynamics" or "mediate".
7. Release of SANS images, code and reconstructed volumes.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: first visualization of Q = 0 structures by neutron tomography | established in part |
| F-01: metastable skyrmioniums and new composite objects | established in part |
| B-01: skyrmioniums seen in 3D | established in part |
| C-01: formation by merging of four skyrmions | established in part |
| C-02: antivortices become bimerons | established in part |
| C-03: bimerons coincide with monopole pairs | established in part |
| C-05: bound merons of opposite charge | established in part |
| C-04: meron–monopole transition pathways | established in part |
| E-02: trivial vs fractional vortices | established in part |
| E-04: vortices drive topological dynamics | established in part |
| G-06: paves the way for spintronics | established in part |

"In part" here often means a much narrower statement: what appears in a model reconstruction, not what is shown to exist or happen in the sample.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | measurement temperature and phase | 1 | Supported |  | Medium |
| A-02 | neutron wavelength | 1 | Contradicted | Minor | High |
| A-03 | static configuration during rotation | 1 | Supported |  | Medium |
| A-04 | angular ranges capture the rocking curve | 1 | Unsupported | Minor | High |
| A-05 | Zeeman weight matched to magnetization | 1 | Unsupported | Minor | Medium |
| A-06 | reconstruction volume | 1 | Supported |  | High |
| B-01 | skyrmioniums seen in three dimensions | 3 | Partially Supported | Major | High |
| B-02 | separation of inner and outer skyrmions | 1 | Partially Supported | Minor | Medium |
| B-03 | zero net charge | 2 | Supported |  | Medium |
| B-04 | width of the skyrmionium | 1 | Supported |  | Medium |
| B-05 | symmetric double peaks | 1 | Partially Supported | Minor | Medium |
| B-06 | locations of energy minima | 2 | Partially Supported | Minor | Medium |
| C-01 | merging of four skyrmions | 3 | Partially Supported | Major | Medium |
| C-02 | antivortices become merons and bimerons | 3 | Partially Supported | Major | High |
| C-03 | bimerons coincide with coupled monopole pairs | 3 | Partially Supported | Major | Medium |
| C-04 | meron–monopole transition pathways | 3 | Partially Supported | Major | High |
| C-05 | bound merons of opposite charge | 3 | Partially Supported | Major | High |
| C-06 | not observed or simulated before | 2 | Contradicted | Minor | Medium |
| C-07 | origin of meron–monopole coupling | 1 | Unsupported | Cosmetic | High |
| D-01 | Monte Carlo reproduces the transitions | 2 | Partially Supported | Major | High |
| D-02 | in-plane ordering removes the structures | 2 | Unsupported | Major | High |
| E-01 | vortices and antivortices in all reconstructions | 1 | Supported |  | High |
| E-02 | trivial versus fractional vortices | 2 | Partially Supported | Major | High |
| E-03 | inverse relationship with total charge | 2 | Unsupported | Major | High |
| E-04 | vortices drive the topological dynamics | 3 | Partially Supported | Major | High |
| E-05 | vortex cores lower nucleation barriers | 2 | Unsupported | Minor | High |
| F-01 | metastable skyrmioniums and new composite objects | 3 | Partially Supported | Major | High |
| F-02 | uniqueness in the disordered state shows metastability | 2 | Unsupported | Major | High |
| F-03 | suggested origin | 1 | Unsupported | Minor | Medium |
| G-01 | first experimental visualization by neutron tomography | 3 | Partially Supported | Major | High |
| G-02 | first 3D visualizations of Q = 0 structures | 3 | Partially Supported | Minor | Medium |
| G-03 | lack of bulk probes | 1 | Partially Supported | Minor | High |
| G-04 | monopoles in momentum space | 1 | Contradicted | Minor | Medium |
| G-05 | earlier application of the technique | 1 | Supported |  | Medium |
| G-06 | paves the way for spintronics | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Henderson et al., tomography of a bulk skyrmion lattice (arXiv:2208.00023) | full_text | confirmed |
| C-002 | Montero and Negele (arXiv:hep-lat/0202023) | full_text | confirmed |
| C-003 | Nagaosa, Yu, Tokura (2012) | abstract | confirmed |
| C-004 | Gobel et al. (arXiv:1811.07068) | full_text | confirmed |
| C-005 | Kent et al. (arXiv:2010.08674) | full_text | confirmed |
| C-006 | Leonov et al. (arXiv:2103.12950) | full_text | confirmed |

## Appendix C: Limits of this review

- The published version of [21] was not opened; its arXiv version was. The paper's ref. [51] could not be opened (publisher host blocked); no finding rests on it.
- No raw data, code or reconstructed volumes are available; no reconstruction was rerun.
- The depth-resolution estimate is an order-of-magnitude argument, not a simulation of the authors' algorithm.
- "Citation verification: all" covers the sources in Appendix B, on which this review relies, not the paper's whole reference list.
- Most of the paper's references were checked only as records; two records ([3], [17]) were not checked because of rate limits.
- "Full text" means the file was opened and the relevant passages read, not every page.
