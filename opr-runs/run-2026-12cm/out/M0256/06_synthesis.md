# Review of "Three-Dimensional Imaging Reveals Heterogeneous Topological String Networks in Dysprosium Indate"

| | |
|---|---|
| Paper | arXiv:2612.13122v1, with the supplement from its arXiv source bundle |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images four DyInO3 microparticles by Bragg coherent diffractive imaging (BCDI) at one reflection, traces phase vortices through the reconstructed volumes, identifies them as the vortex strings of the ferroelectric domain network, and reports their statistics and depth distribution. The 3D reconstructions and their agreement with the diffraction envelopes stand. The identification of the vortices does not. The measured reflection, (112), has h − k = 0, so the three trimerisation antiphase domains scatter with identical structure factors. The six domain states then give essentially no phase contrast and cannot produce the 2π windings. Dislocations and reconstruction artefacts, which can, are not excluded. Separately, the reported alignity values (all ≤ 0.05) do not fit the mostly open, short pieces shown in Fig. 4.

**In plain language.** The authors used X-rays to make 3D pictures of tiny crystals and found many swirl-like lines inside. They say these lines are where six kinds of electric domain meet. The X-ray setting they used should barely be able to tell those six kinds apart, so the lines are probably something else, such as crystal defects or errors in turning the X-ray data into a picture. Which of these it is has not been tested.

## 2. What the paper establishes

- Four particle morphologies and complex 3D phase fields were reconstructed (A-02, B-01), with PRTF resolutions of 17–31 nm that follow from the plotted curves (A-03).
- The reconstructions reproduce the main envelope and streaks of the measured diffraction (A-04).
- The phase fields contain line-like windings, clearly visible at some places, for example around Vortex 1 in Crystal A (B-05, in part).
- The manual tracing procedure and the choice of crystals are described openly, including that only four of ten catalogued crystals could be reconstructed.

## 3. Main problems

### 3.1 Critical

#### I-1: The measured reflection cannot show the ferroelectric vortex strings (B-02, B-03, B-04)

For (112), a translation by (1/3, 2/3, 0) or (2/3, 1/3, 0) of the trimerised cell changes the scattering phase by a multiple of 2π. So the α, β and γ domains are identical to this measurement; only the two polarities can differ. A structure-factor calculation for this review, using the DyInO3 positions of Xu et al. (C-001), gives two phases 0.009 rad apart for the six states at (112), and six distinct phases at (212) (table in Appendix D). The cited YMnO3 study saw domain contrast in (212) and none in (111) or (110) (C-002), as this rule predicts.

The BCDI phase Q·u is not the trimerisation phase Φ of Fig. 1b. A 2π change of Q·u at (112) means 2.8 Å of displacement along Q. Two ordinary sources do give such windings: dislocations (a parent-lattice Burgers vector gives an integer number of turns; C-004), for which grinding in a mortar is a plausible origin, and stagnation artefacts of phase retrieval (C-005 describes stagnation modes; that they produce these particular windings is a hypothesis). Which of these is present is not known. Every later statement about "topological strings" rests on this identification.

What would resolve it: BCDI at a superlattice reflection of the same particle, two or more reflections to assign Burgers vectors, and reproducibility of each line across independent reconstructions.

### 3.2 Major

#### I-2: Alignity values do not describe the traced lines (C-03)

Fig. 4 shows many short, open, nearly straight pieces, for which end-to-end distance over length is close to 1. No value above 0.05 is reported. The paper's own counts (387 cores on 31 lines in A, slice step at most 14.5 nm) suggest, as a rough estimate, mean lengths of order 180 nm, so a mean of 0.012 would put the two ends about 2 nm apart. A summation of path length over unordered picked points would explain it; this is a guess. The metric should be tested on a straight synthetic line.

#### I-3: Network, density and winding statements need narrowing (B-08, C-01, C-02)

Winding sense is shown at a few cores, and reconnection rests mainly on one drawn loop (Fig. 3y) and brief mentions of others. The densities are arithmetically right but count traced pieces after short ones are removed, so they depend on segmentation and are not line densities. The distance-distribution curves differ between particles; they do not identify networks of strings.

#### I-4: Depth distribution (D-01)

Traced features tend to lie near the faces in Fig. 4, but no length-per-volume against depth is given. Fig. 6 counts each line by its deepest point, and the per-layer counts of S.16 are not divided by layer volume, so neither shows a shell excess. A surface excess of singularities is also what low-amplitude noise would give.

#### I-5: Validation of the phase features (A-05)

A small global residual does not validate individual phase features. The PRTF over 10 starts and the Fourier comparison are real checks, but they are global or shell-averaged; no vortex core is shown to recur between independent reconstructions.

#### I-6: Uniform winding sense is not shown (E-02)

No table or figure gives the sense of each line, so the conclusion that unconnected vortices share a preferred sense is unsupported.

## 4. Minor and cosmetic points

- A-01: the SEM panels of Fig. 1c,d do not resolve the meeting points marked.
- A-06: Q for (112) lies 63° from the c axis, so the phase does not isolate the c-axis displacement of Dy (the paper does call it a single component).
- A-07: "no sample was heated above the transition" holds for the substrate treatment; the powder was synthesised at 1450 °C.
- B-05: opposite sense of two cores is not backed by circulation or repeat reconstructions.
- B-06: 1.47 nm is picking scatter, not positional accuracy.
- B-07: the core coordinates are not supplied.
- B-09: the loop's two branches are joined by a drawn rod.
- C-04: A's alignity distribution is not tight (σ 0.008 against 0.010 for D).
- C-05: the DyMnO3 mean alignity (0.014) is lower than that of Crystals B, C and D, so by the paper's metric those are straighter, not more tangled.
- C-06: the cited manganite samples were single crystals, not ceramics (cosmetic).
- C-07: pieces per µm³ cannot be compared with vortices per µm².
- C-08: PthDF peaks are modes, not mean separations (cosmetic).
- D-02: the decay curves are alike only qualitatively.
- D-03: some traced features reach the interior; similar curves do not show that they are robust.
- D-04: the counts vanish between 0.54 and 0.72, not 0.6 and 0.8.
- D-05: the ±4% threshold test is not shown.
- D-06: S.16 does not show a wider distribution in the heated crystal.
- E-01: a "central bulk" cluster in A is not demonstrated.
- E-03: the link to fragmentation during grinding is untested speculation; grinding could as well create the near-surface defects.
- E-04, E-05, E-06: the significance statements need narrowing; nothing about control of topological states was studied.
- Eq. 1 does not say clearly whether D and R are intensities or amplitudes.

## 6. References

Xu et al. [8] supports the structural data used (full text). Mokhtar et al. [39] supports BCDI domain contrast in a manganite, at a reflection of a different class (full text). Meier et al. [43] supports the areal density range, for single crystals (arXiv version). Najeeb et al. [41] and Tohei et al. [15] could not be read. Other references with identifiers were checked for their records only: one year differs ([12]) and one Zenodo record ([55]) was not found by the script; 17 references without an identifier were not checked.

## 7. Methods

Sound: PRTF and reciprocal-space comparisons are provided; the reconstruction and tracing steps are described. Gaps: one reflection, insensitive to antiphase domains; no core-by-core reproducibility test; dislocations not considered; alignity code unvalidated; piece counts in place of length densities; depth analysis without a null; one heated particle; no data or code statement.

## 8. What would settle the open questions

1. BCDI of the same particles at a superlattice reflection such as (212). (Smallest set for I-1, with item 2.)
2. Recurrence of each vortex line in independent reconstructions.
3. Two or three reflections to solve for u and assign Burgers vectors; unground reference particles.
4. A forward simulation of a six-domain vortex and of a dislocation at (112), passed through the same pipeline.
5. Tracing and alignity tested on synthetic lines; coordinates and code deposited.
6. Length density per depth shell against a uniform null.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: BCDI reconstructs the 3D internal phase | established |
| B-02: direct visualisation of topologically protected strings | contradicted |
| B-03: the winding is the six-state trimerisation cycle | contradicted |
| B-08: winding and reconnection in four crystals | established in part |
| C-01: PthDF and alignity reveal string networks | established in part |
| C-02: densities 22.6–305.8 µm⁻³ | established in part |
| D-01: strings primarily in shells | established in part |

The "established in part" entries refer to phase features as traced, not to ferroelectric strings.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | SEM surface domains | 1 | Partially Supported | Minor | Medium |
| A-02 | Four reconstructions | 1 | Supported | — | High |
| A-03 | Resolution | 1 | Supported | — | Medium |
| A-04 | Diffraction agreement | 1 | Supported | — | Medium |
| A-05 | chi-squared as validation of strings | 2 | Unsupported | Major | High |
| A-06 | c-axis displacement | 1 | Partially Supported | Minor | High |
| A-07 | Below transition temperature | 1 | Partially Supported | Minor | Medium |
| B-01 | 3D phase reconstruction | 2 | Supported | — | Medium |
| B-02 | Visualisation of topological strings | 3 | Contradicted | Critical | High |
| B-03 | Winding as six-state cycling | 3 | Contradicted | Critical | High |
| B-04 | All windings are strings | 3 | Unsupported | Critical | High |
| B-05 | Two vortices of opposite sense | 2 | Partially Supported | Minor | Medium |
| B-06 | Core localisation precision | 2 | Unsupported | Minor | Medium |
| B-07 | Core counts | 2 | Cannot Evaluate | Minor | Medium |
| B-08 | Winding and reconnection in four crystals | 3 | Partially Supported | Major | High |
| B-09 | Loop and counter-winding | 2 | Partially Supported | Minor | Medium |
| C-01 | Networks from PthDF and alignity | 2 | Partially Supported | Major | High |
| C-02 | String densities | 2 | Partially Supported | Major | High |
| C-03 | Alignity implies coils or closed loops | 2 | Contradicted | Major | High |
| C-04 | Alignity contrast A vs D | 2 | Unsupported | Minor | High |
| C-05 | DyMnO3 comparison | 2 | Contradicted | Minor | High |
| C-06 | Areal densities from the literature | 1 | Partially Supported | Cosmetic | High |
| C-07 | 3D density versus 2D | 2 | Unsupported | Minor | High |
| C-08 | PthDF peaks as mean separations | 1 | Partially Supported | Cosmetic | High |
| D-01 | Strings primarily in shells | 2 | Partially Supported | Major | Medium |
| D-02 | Consistent decay profile | 2 | Partially Supported | Minor | High |
| D-03 | Strings navigate the bulk | 2 | Partially Supported | Minor | Medium |
| D-04 | String-free centre | 2 | Partially Supported | Minor | High |
| D-05 | Threshold sensitivity | 2 | Cannot Evaluate | Minor | High |
| D-06 | Heat-treated crystal differs | 2 | Contradicted | Minor | High |
| E-01 | Clusters in B saddle and A centre | 2 | Partially Supported | Minor | Medium |
| E-02 | Preferential winding when unconnected | 3 | Unsupported | Major | Medium |
| E-03 | Strings govern fragmentation | 3 | Unsupported | Minor | High |
| E-04 | BCDI established for DyInO3 | 2 | Partially Supported | Minor | Medium |
| E-05 | Insights into control | 3 | Unsupported | Minor | High |
| E-06 | 3D trajectories elusive | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xu et al., Crystals 13, 971 (2023) | full_text | confirmed |
| C-002 | Mokhtar et al., Nat. Commun. 15, 3587 (2024) | full_text | confirmed |
| C-003 | Meier et al., Phys. Rev. X 7, 041014 (2017) | full_text | confirmed |
| C-004 | Ulvestad, Menickelly, Wild, arXiv:1711.06082 (2017) | full_text | confirmed |
| C-005 | Fienup and Wackerman, J. Opt. Soc. Am. A 3, 1897 (1986) | abstract | confirmed |
| C-006 | Najeeb et al., Commun. Mater. 6, 14 (2025) | none | unverified |
| C-007 | Tohei et al., Phys. Rev. B 79, 144125 (2009) | none | unverified |

## Appendix C: Limits of this review

- Najeeb et al. [41] and Tohei et al. [15] were not read; several hosts were blocked or returned errors. No verdict rests on them.
- No raw diffraction data, reconstructions or traced coordinates were available, so nothing was re-reconstructed. The supplementary video was not viewed.
- The structure-factor calculation is rigid and static: it omits wall and core relaxation, anomalous scattering and thermal factors. The translation result does not depend on these.
- It assumes (112) is indexed on the P63cm cell; this is consistent with the paper's |Q| and 2θ.
- Meier et al. was read as its arXiv version; Ulvestad et al. is an arXiv preprint; only the abstract of Fienup and Wackerman was read.

## Appendix D: Structure-factor phases by domain state (calculation for this review)

| Domain states | (112) phase (rad) | (212) phase (rad) |
|---|---|---|
| +P, three translations | 0.937, 0.937, 0.937 | 2.684, −1.505, 0.589 |
| −P, three translations | 0.946, 0.946, 0.946 | −0.801, 1.294, −2.895 |

Inputs and approximations are in Topic 1 of `05_methods.md`.
