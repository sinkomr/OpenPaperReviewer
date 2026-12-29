# Review of "From coherent to partially relaxed BaTiO3 on La0.7Sr0.3MnO3 electrodes: a thickness guide to tetragonality"

| | |
|---|---|
| Paper | arXiv:2612.01726v1 |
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

The paper follows strain relaxation in 5, 8 and 17 nm BaTiO3 films on LSMO/SrTiO3 with RHEED and XRD. The basic structural result holds: the 5 nm film is coherent and the film-averaged c/a falls from 1.060 to 1.039 as the films thicken. The finer picture is weaker: the "continuum of strain states along the elastic line", the relaxed-part c/a of 1.026 and the saturation of the coherent part at 9 nm are established only in part, and the local 90% relaxation is not established. The most important reason is that the diffuse (103) analysis does not separate lattice-parameter spread from mosaic tilt and finite size, which by the review's estimate from the paper's own rocking-curve widths could produce a comparable shape.

**In plain language.** Thin crystal layers were grown at three thicknesses. The thinnest matches the crystal underneath and the thicker ones partly spring back toward their natural shape; that is well shown. How differently various parts of the thick layer have sprung back is much less certain. The advice on which thickness to choose rests on three samples.

## 2. What the paper establishes

- The LSMO electrode and the 5 nm film are coherent within XRD sensitivity (B-01, B-02, D-07), in agreement with RHEED (A-02).
- Film-averaged c/a of 1.060, 1.054, 1.039 (B-03) and mean relaxation rising with thickness, first detectable between 5 and 8 nm (A-01, E-01).
- A 5 nm coherent film lies above the equilibrium critical-thickness estimate (D-07, D-08), even after the arithmetic correction below.
- Rocking curves cleanly show a narrow and a broad component whose balance shifts strongly with thickness (C-01, C-03, E-03).
- In the 17 nm film at least two strain states coexist (a shifted centroid, and a coherent part taken from fits shown only in the supplement; Table II), and film-averaged c follows film-averaged a with a slope of about −1.4.
- Combining in-situ and ex-situ probes on the same films is done, and the paper states that it cannot tell lateral coexistence from relaxation on cooling.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The diffuse (103) analysis does not isolate a distribution of strain (B-04, B-05, B-06)

Table I gives a broad-component rocking width of 0.749° for the 17 nm film. At (103) this corresponds to a Qx width of 0.040 to 0.060 Å^-1 (lateral size to pure tilt), equivalent to 0.10 to 0.15 Å in a, compared with 0.090 Å between coherent and bulk. Because tilt rotates Q, slice centres of a single broadened lattice also move with Qz: with the measured tilt and a finite-thickness width for L = 8 nm the review obtains dc/da ≈ −1.5, inside the paper's −1.2 to −1.5. This is an estimate with Gaussian, independent broadening terms; for L from 5 to 17 nm the Qx-Qz slope ranges from −0.10 to −0.83 against −0.26 observed, and it assumes the whole rocking width is tilt. It does not show the paper's picture is wrong, only that the data as analysed do not decide. The mean shift of the peak is unaffected: non-uniform relaxation and an elastic-like trend of the film averages hold; continuity along the line and the local relation do not follow. The 17 nm coherent point also lies about 0.05 Å below the "elastic line". Resolution: forward-model the maps with tilt, size and strain terms, run the slice analysis on the coherent 5 nm map, or map strain locally.

#### I-2: The relaxed-part tetragonality is model dependent (B-07)

The value 1.026 comes from a two-Gaussian split with no uncertainty. For the 17 nm film the mean position and the paper's coherent thickness give a compatible 1.022–1.030. The same weighting fails for the 8 nm film (it would need a ≈ 4.05 Å, not 3.923 Å), and the thickness fits are in the unavailable supplement. A relaxed part below the 1.039 average is supported; the specific value is not yet tested. Resolution: uncertainties and a sensitivity analysis on the split.

#### I-3: Saturation at 9 nm rests on one thick film (D-02)

Coherent thicknesses are 7.4 (5.3–8.4) and 8.6 (7.5–10.1) nm; the ranges overlap and only one film is above 8 nm. The narrow-component intensity is equal at 8 and 17 nm, which supports little net growth, but it falls 28% from 5 to 8 nm while the fitted coherent thickness rises 37%. A coherent part of about 9 nm at 17 nm is supported; a plateau is not. Resolution: more thicknesses and a stated intensity normalisation.

#### I-4: The thickness guide goes beyond the three films (E-02)

"Up to 5 nm" holds (thinner films are expected to stay coherent). "Beyond about 10 nm for relaxed BTO" rests on a 17 nm film that is 38% relaxed on average and on growth-front RHEED points at 11.8 and 14.8 nm; no film between 8 and 17 nm was analysed by XRD. "Partially relaxed", as in Sec. V, is what is shown. Resolution: films at 10–12 nm, repeats, measured thicknesses.

## 4. Minor and cosmetic points

- D-06 (Contradicted, Minor): Eq. (1) with the stated b, f and ν gives 3.31 nm, not 3.5 nm, and 2.87–3.03 nm, not 3.1–3.2 nm. The conclusion that 5 nm exceeds the estimate stands.
- B-08 (Unsupported, Minor): the "about 90%" local relaxation is one tail slice centre of a broadened peak; no conclusion rests on it.
- C-04 (Partially Supported, Minor): equal narrow intensity shows little net growth of coherent signal, not which material is coherent.
- B-10 (Cosmetic): bulk BTO is quoted as (3.988, 4.041 Å) in Sec. III and (3.995, 4.039 Å) in Sec. I.
- A-04: the logistic centre and width rest on the assumed shape; no RHEED points between 8 and 11.8 nm.
- C-02, D-01, E-06: cannot be evaluated (supplement absent; no literature search for novelty).
- The coherent-part c at 17 nm (4.103 Å against 4.135 Å) is not discussed.

## 6. References

Deep-dives: [12], [16] and [17] support their use; [26] supports it (different substrate); [20] supports the line-shape statement in part (abstract only). Reference [22] carries a published correction, not read; the paper's use of it is general. [10], [19] and the elastic-constant sources [6], [21] were not opened (records only); no Critical or Major finding depends on them.

## 7. Methods

Centroid lattice parameters and rocking-curve fits are sound. Gaps: no broadening model or coherent-film control for the diffuse analysis, no described intensity normalisation, SI not available, one film per thickness, no composition measurement. See 05_methods.md.

## 8. What would settle the open questions

1. Forward model of the (103) maps (tilt, size, strain), plus the slice analysis on the 5 nm map. This decides I-1 and most of I-2.
2. Films between 8 and 17 nm and above, and repeats (I-3, I-4).
3. The supplement (including the relaxed-part decomposition with uncertainties): XRR thicknesses, kinematic fits, critical-thickness calculation.
4. TEM strain and dislocation mapping; composition analysis.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Plastic relaxation sets in between 5 and 8 nm | established |
| B-03: The film-averaged c/a decreases from 1.060 to 1.054 and 1.039 for the 5, 8 and 17 nm films | established |
| B-05: the added material spans a continuum of strain states along the elastic line of BTO. | established in part |
| B-07: the relaxed part of the 17 nm film reaches 1.026. | established in part |
| D-02: the coherent part saturating at about 9 nm. | established in part |
| D-07: BTO films grown by MBE on LSMO/Nb:STO(001) remain coherent up to about 5 nm, beyond the equilibrium critical thickness of about 3.5 nm, with c/a = 1.060. | established |
| E-01: They then relax gradually and inhomogeneously | established |
| E-02: These results provide a guide for choosing the BTO thickness: up to 5 nm for strained, highly tetragonal BTO, or beyond about 10 nm for relaxed BTO with a reduced tetragonality. | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Plastic relaxation sets in between 5 and 8 nm… | 1 | Supported | none | Medium |
| A-02 | The in-plane lattice parameter a extracted from the RHEED… | 1 | Supported | none | Medium |
| A-03 | At the end of growth, it reaches 3.917 Å… | 1 | Supported | none | High |
| A-04 | A logistic fit, used as a phenomenological description, places… | 2 | Partially Supported | Minor | High |
| B-01 | The (103) RSMs [Figs. 2(a)–2(c)] show a pseudomorphic LSMO… | 1 | Supported | none | High |
| B-02 | The BTO peak of the 5 nm film lies… | 1 | Supported | none | High |
| B-03 | The film-averaged c/a decreases from 1.060 to 1.054 and… | 2 | Supported | none | High |
| B-04 | In the 17 nm film, the intensity extends continuously… | 2 | Partially Supported | Major | Medium |
| B-05 | the added material spans a continuum of strain states… | 2 | Partially Supported | Major | Medium |
| B-06 | This trend indicates that the out-of-plane lattice parameter follows… | 2 | Partially Supported | Major | Medium |
| B-07 | the relaxed part of the 17 nm film reaches… | 2 | Partially Supported | Major | Medium |
| B-08 | The local relaxation degree reaches about 90% in the… | 2 | Unsupported | Minor | Medium |
| B-09 | No reflection associated with a-oriented domains was detected.… | 1 | Supported | none | Medium |
| B-10 | toward the bulk BTO position (a = 3.988 Å,… | 1 | Contradicted | Cosmetic | High |
| C-01 | This line shape is characteristic of layers containing misfit… | 1 | Supported | none | Medium |
| C-02 | In the 5 nm film, the broad component is… | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | The integrated intensity of the broad component increases by… | 1 | Supported | none | High |
| C-04 | The BTO added beyond about 8 nm therefore does… | 2 | Partially Supported | Minor | Medium |
| D-01 | The coherent thickness, extracted from the specular (002) rod… | 2 | Cannot Evaluate | Minor | Medium |
| D-02 | the coherent part saturating at about 9 nm.… | 2 | Partially Supported | Major | Medium |
| D-03 | In the 8 nm film, the coherent thickness therefore… | 2 | Supported | none | Medium |
| D-04 | a coherent part, most likely adjacent to the electrode… | 2 | Supported | none | Medium |
| D-05 | Between about 5 and 9 nm, the average tetragonality… | 1 | Supported | none | High |
| D-06 | Eq. (1) gives hc = 3.5 nm for ν… | 1 | Contradicted | Minor | High |
| D-07 | BTO films grown by MBE on LSMO/Nb:STO(001) remain coherent… | 2 | Supported | none | Medium |
| D-08 | The 5 nm film thus remains coherent beyond the… | 1 | Supported | none | Medium |
| E-01 | They then relax gradually and inhomogeneously… | 2 | Supported | none | Medium |
| E-02 | These results provide a guide for choosing the BTO… | 2 | Partially Supported | Major | Medium |
| E-03 | but diffuse scattering indicates that dislocation-related distortions become substantial.… | 1 | Supported | none | Medium |
| E-04 | The reduced tetragonality decreases the structural distinction between out-of-plane… | 2 | Supported | none | Medium |
| E-05 | Misfit dislocations were detected above 2–4 nm in BTO… | 1 | Supported | none | High |
| E-06 | the relationship between in situ growth-front relaxation and the… | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sun et al. 2004 | abstract | confirmed |
| C-002 | Barbier et al. 2012 | full_text | confirmed |
| C-003 | Petraru et al. 2007 | abstract | confirmed |
| C-004 | Kaganer et al. 1997 | abstract | confirmed |
| C-005 | Herklotz et al. 2025 | full_text | confirmed |
| C-006 | Dodson and Tsao 1987 | abstract | confirmed |
| C-007 | Pertsev et al. 1998 | metadata | unverified |
| C-008 | Berlincourt and Jaffe 1958 | metadata | unverified |
| C-009 | Matthews and Blakeslee 1974 | metadata | unverified |
| C-010 | Maurice et al. 2003 | metadata | unverified |
| C-012 | Moram and Vickers 2009 | abstract | confirmed |

## Appendix C: Limits of this review

The supplementary material (SI-01 to SI-04) was not available. Raw data were not available, so the broadening argument is an estimate from tabulated widths, not a refit. Elastic constants in the paper's refs [6], [21] and the Matthews-Blakeslee source [10] were not opened in full. Publisher and some repository hosts were refused by the network policy. The sources named in the checklist cards were not used for any finding.
