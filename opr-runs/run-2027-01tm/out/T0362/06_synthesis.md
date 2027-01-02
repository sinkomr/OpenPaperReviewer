# Review of "Probing Topological Surface States and Conduction via Extended Defects in (Bi$_{1-x}$Sb$_x$)$_2$Te$_3$ Films"

| | |
|---|---|
| Paper | arXiv:2512.12520v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows four (Bi,Sb)2Te3 films, images them by STM and STEM, measures tunneling spectra and magnetotransport, computes a density of states for twin boundaries, and argues that 60 degree twin boundaries add conduction paths. The structural observations and the weak-antilocalization (WAL) curves hold up. The central transport conclusion does not: the analysis only caps the twin-boundary conductance from above, and zero satisfies it. The assignment of the transport to surface states is also not shown, since in the one film with Hall data shown, the sheet density is far larger than surface states would hold at the Dirac-point position the paper's own spectroscopy reports.

**In plain language.** The films contain line-like crystal defects that might carry electric current. Computer calculations suggest they could. The electrical measurements do not show that they do; they only say how much current they could carry at most, under assumptions.

## 2. What the paper establishes

- Layered quintuple-layer films with terraces, an ordered Sb-rich interface layer, and basal and 60 degree twins (A-01, A-03, D-01, D-04; the interface-layer statistics are partial, D-02).
- Tunneling spectra with a low-conductance region and a Fermi level that differs between films (B-02; B-01 in part).
- Perpendicular-field WAL that the Hikami-Larkin-Nagaoka (HLN) formula fits well, with similar phase-coherence lengths above 1 K (C-07; C-04 in part). Recomputing the formula with the quoted alpha and length reproduces the 0.4 K curve.
- The handling of irregular contacts by symmetrization and finite-element geometry factors is described and sound in principle.
- A density-functional (DFT) model in which the 60 degree twin cell has states at the Fermi level while bulk and basal-twin cells do not (E-01).
- Background and channel-counting citations that check out (A-05, C-08).

## 3. Main problems

### 3.1 Critical

#### I-1: Twin-boundary conduction is not demonstrated (F-05, F-02, F-03, F-04, F-06)

The paper says it demonstrates the role of 60 degree twins in providing additional conduction (p. 1). The evidence is a model, Eqs. (9) and (10), applied to one film. It excludes large values of a field-independent parallel sheet conductance; it does not require any. No film without twins, no series with different twin density, and no local measurement on a boundary is reported.

The abstract is more cautious than that sentence ("we consider", "upper bound"). The model has one carrier; with a constant mobility the extracted value would not depend on field, but in Fig. 8 it does for every sigma_twin, including zero. The paper treats it as an effective, field-dependent mobility without modelling why.

![Fig. 8: extracted mobility versus field for several sigma_twin](figures/fig8.png)

*What to look at. No curve is flat, as a single constant-mobility carrier would give; the lowest curves are still monotonic, so small or zero sigma_twin is allowed. From Fig. 8 of Liu et al., arXiv:2512.12520v2; cropped from the page, otherwise unchanged.*

The rising-slope criterion can be rescued for several carriers of one sign, which gives a ceiling of about 7.3e-5 S on sigma_twin x h/a. The per-boundary value scales as a/h: Fig. 6e shows a twin crossing a film about 21 nm thick, which would give 3.5e-4 S; twins crossing the 34 nm transport film would give 2.1e-4 S. Shallower twins would raise the ceiling, so it is no firmer than the assumed h. The "mobility as high as 142 cm2/Vs" is that ceiling divided by a DFT density, so it is not a measured mobility. Earlier work that did vary twin length in Bi2Te3 found more electrons and lower mobility [C-004].

What would resolve it: transport on films of matched composition and thickness with measured, different twin densities, analysed with a multi-carrier fit.

### 3.2 Major

#### I-2: The transport is not shown to be surface-state transport (C-03, C-02, C-04, B-06)

For pn thick, the Hall data give n = B/(e R_H) = 1.5e13 cm^-2. A Dirac surface holds n = (dE/(hbar v_F))^2/(4 pi). With v_F = 4e5 m/s [C-001] and the Dirac point about 0.05 eV from the Fermi level (Fig. 1d), two surfaces hold about 6e11 cm^-2, some 25 times less. Also, the spectroscopy puts pn thick's surface Dirac point above the Fermi level (holes) while Hall gives electrons. The estimate assumes the room-temperature, top-surface spectra apply at low temperature; if band bending differs there, the numbers move. Even with the Dirac point a whole measured gap (0.215 eV) below the Fermi level, two surfaces hold about 1.1e13 cm^-2; only a gap near its upper error (0.32 eV) would remove the shortfall in that extreme case. In the authors' favour, the work cited for agreement reports comparable densities and a rough ceiling of about 1e13 per surface [C-002], which 1.5e13 over two surfaces does not exceed, and Ref. 26 found an electron Hall sign with spectroscopy near the valence edge [C-003]. WAL with alpha of order one is consistent with surface states but also with other strongly spin-orbit-coupled channels [C-005], [C-006]; this paper shows only perpendicular-field data. Ref. 26's parallel-field test on a similar 6 nm film supports two-dimensional transport [C-003], not surface states specifically.

What would resolve it: gate or thickness dependence, tilted-field magnetoresistance, or quantum oscillations.

#### I-3: "Electron-dominated" across the series is shown in this paper for one film (C-01)

Only one Hall trace appears; Table II gives densities without signs. The pp row comes from an earlier 6 nm film whose Hall coefficient was negative [C-003]; nothing is shown for pn thin or nn. Signed Hall traces for all films would resolve it.

#### I-4: Inputs from DFT and defect statistics are not reproducible (E-02, D-05)

The 3.22e13 cm^-2 density has no stated integration window or area. The 1e10 cm^-2 twin density has no counting method, yet it fixes the 100 nm spacing used in the abstract and in the conductivity ceiling. An integration formula and plan-view boundary-length mapping would resolve them.

#### I-5: The gapless-state transition is a toy-model limit (E-04)

At lambda = 0 the lattice is cut into two disconnected halves, so surface states appear as expected for any strong topological insulator. The intermediate cases are gapped, and nothing shows where a real 60 degree twin sits. A coupling derived from the DFT cell, or spectroscopy on a boundary, would resolve it.

## 4. Minor and cosmetic points

- B-05: "from electrons to holes" is reversed relative to Fig. 1c.
- B-04: the nn Dirac-point arrow is at about -20 meV, the text says near -50 meV; text and caption cite Fig. 1(c), (d) for panels (d), (e).
- Fig. 2's caption says nn; the text and alpha = 0.83 indicate pn thick.
- The text cites Fig. 2(b) for the negative Hall coefficient; the Hall data are in Fig. 2(a).
- Eq. (6) lacks a factor w; as written it does not have units of resistance. The w to 0 limit is unaffected.
- D-03: with a as the Sb-Sb neighbour distance, the stated formulas give a of about 4.76 A; a bond is about 2.89 A [C-009]. The spacings equal sqrt3 a and a for an in-plane distance a = 2.38 A, so the formulas appear wrong rather than the measurements.
- The pp sample is listed as 5 nm, but its transport numbers match the 6 nm film of Ref. 26 [C-003].
- A-02, A-04, B-01, B-03, B-07, C-05, C-06, D-02, E-03, E-05, F-01: caveats on confounded series, unmeasured defect explanations, fit ranges and generality, as listed in Appendix A.
- A 4 QL film is thin enough that coupling of its two surfaces should be considered; the paper does not discuss it (reviewer's note, no source opened).

## 6. References

Steinberg et al. (Ref. 31) support their use [C-006]. Zhang et al. (Ref. 4) support the tunable Dirac point; this review's earlier statement that they give a band-gap scale was removed [C-001]. Weyrich et al. (23), Liu et al. (26), Kim et al. (16) and Liao et al. (27) support narrower statements [C-002] to [C-005]. Cha et al. (29) and Shao et al. (34) were read as abstracts only [C-007], [C-008]. Ref. 30 and the field-mobility references (35, 36) were not read.

## 7. Methods

Sound: quintuple-layer imaging and elemental mapping; contact-geometry correction; HLN fitting. Gaps: films differ in three variables at once; room-temperature spectroscopy with broad uncertainty; one-film Hall data and single-carrier reading; no statistics for defect densities; DFT relaxation and density extraction not described; no raw data files.

## 8. What would settle the open questions

The smallest set for the Critical finding is items 1 and 2.

1. Transport on matched films with different, measured twin boundary length per area.
2. Simultaneous multi-carrier fits of sigma_xx(B) and sigma_xy(B), with and without a shunt term, with uncertainties.
3. Signed Hall data for all films, and gating or tilted-field measurements.
4. Low-temperature spectroscopy on and away from a twin boundary.
5. The DFT relaxation and density-integration details, and a material-based coupling estimate.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: electron-dominated conduction in the series | established in part |
| C-03: transport probes surface, not bulk | established in part (surfaces may contribute; exclusivity not shown) |
| C-04: WAL from surface states | established in part |
| E-01: DFT enhanced DOS at 60 degree twin | established (as a model result) |
| E-02: computed density above 3e13 cm^-2 | established in part (states exist; the number is not reproducible) |
| E-04: transition to gapless surface states | established in part (toy model only) |
| F-03: twin conductivity at most 7.3e-4 S | established in part (assumption-dependent ceiling) |
| F-04: mobility as high as 142 cm2/Vs | established in part (ceiling, not a measurement) |
| F-05: twins provide additional conduction paths | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | growth and thicknesses | 1 | Supported |  | Medium |
| A-02 | composition tuning spans n to p | 1 | Partially Supported | Minor | Medium |
| A-03 | layer-by-layer terraces | 1 | Supported |  | Medium |
| A-04 | origin of Te deficiency | 2 | Unsupported | Minor | Medium |
| A-05 | background: tunable Dirac point | 1 | Supported |  | High |
| B-01 | effective band gaps | 1 | Partially Supported | Minor | Medium |
| B-02 | Fermi level positions | 2 | Supported |  | Medium |
| B-03 | midgap shift of pn thick | 2 | Unsupported | Minor | Medium |
| B-04 | Dirac point energies | 2 | Partially Supported | Minor | Medium |
| B-05 | direction of carrier change | 1 | Contradicted | Minor | High |
| B-06 | bulk insulating, accessible surface states | 2 | Unsupported | Major | Medium |
| B-07 | n-to-p trend with Sb | 2 | Partially Supported | Minor | Medium |
| C-01 | electron-dominated conduction across the series | 1 | Partially Supported | Major | High |
| C-02 | surface-state carrier concentrations | 2 | Partially Supported | Major | Medium |
| C-03 | transport probes surface states only | 2 | Partially Supported | Major | Medium |
| C-04 | WAL from topological surface states | 2 | Partially Supported | Major | Medium |
| C-05 | dephasing exponent and charge puddles | 2 | Partially Supported | Minor | Medium |
| C-06 | alpha variation and extra sources | 2 | Partially Supported | Minor | Medium |
| C-07 | similar l_phi(T) | 1 | Supported |  | High |
| C-08 | alpha = 0.5 per channel | 1 | Supported |  | High |
| D-01 | quintuple-layer structure | 1 | Supported |  | High |
| D-02 | antimonene interface layer | 2 | Partially Supported | Minor | Medium |
| D-03 | multiple antimonene domains | 2 | Partially Supported | Minor | Medium |
| D-04 | basal and 60 degree twins observed | 2 | Supported |  | Medium |
| D-05 | twin densities and spacing | 2 | Unsupported | Major | High |
| E-01 | DFT: enhanced DOS at 60 degree twin | 2 | Supported |  | Medium |
| E-02 | computed 2D carrier density | 2 | Partially Supported | Major | Medium |
| E-03 | agreement with Bi2Te3 reports | 2 | Partially Supported | Minor | High |
| E-04 | transition to gapless surface states | 3 | Partially Supported | Major | Medium |
| E-05 | generality of the model result | 2 | Unsupported | Minor | Medium |
| F-01 | similar length scales | 2 | Partially Supported | Minor | Medium |
| F-02 | Drude-plus-twin model | 2 | Partially Supported | Major | Medium |
| F-03 | upper bound on twin conductivity | 2 | Partially Supported | Major | Medium |
| F-04 | twin mobility | 2 | Partially Supported | Major | High |
| F-05 | demonstration of twin conduction | 3 | Unsupported | Critical | High |
| F-06 | new understanding of twin contributions | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al. 2011, Nat. Commun. | full_text | corrected |
| C-002 | Weyrich et al. 2016, J. Phys. Condens. Matter | full_text | confirmed |
| C-003 | Liu et al. 2016, Appl. Phys. Lett. | full_text | confirmed |
| C-004 | Kim et al. 2016, Nat. Commun. | full_text | confirmed |
| C-005 | Liao et al. 2017, Nat. Commun. | full_text | confirmed |
| C-006 | Steinberg et al. 2011, Phys. Rev. B | full_text | confirmed |
| C-007 | Cha et al. 2012, Nano Lett. | abstract | unverified |
| C-008 | Shao et al. 2018, Nano Lett. | abstract | confirmed |
| C-009 | Zhao 2015, arXiv:1504.03759 | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data exist to re-analyse; values were read from figures.
- The bound in Fig. 8 was not refitted; the review checked it approximately from Fig. 2 values.
- Sources read as preprints: C-001, C-002, C-005, C-006; C-007 and C-008 as abstracts. Refs. 30, 35, 36 and most background references were not read.
- Ad hoc checklist items on multi-carrier analysis, STS and DFT rest on the reviewer's judgement, without a benchmark source.
- The statements on bulk-boundary correspondence and thin-film surface hybridization are general physics not checked against an opened source.
- The 21 nm film thickness for Fig. 6e is read from its scale bar; the paper does not name the film.
- No person has checked this review.
