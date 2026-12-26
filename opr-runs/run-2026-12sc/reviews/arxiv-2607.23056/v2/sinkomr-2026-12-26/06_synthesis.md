# Review of "Evolution of the electronic and superconducting properties of Re-based quinary high-entropy alloys under chemical and physical pressure"

| | |
|---|---|
| Paper | arXiv:2607.23056v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures three alloys [Nb0.67−xRex][TiZrHf]0.33 (x = 0.10, 0.20, 0.56) at ambient and up to 8 GPa. The pressure observations largely stand: superconductivity persists, Tc rises for x = 0.10 and 0.20 and falls slightly for x = 0.56. Several headline statements built around them do not stand as written. The x = 0.56 phase called hcp has the cell of a C14 Laves phase. Its dTc/dP does not follow from the plotted points as quoted (−0.029, or −0.012 K/GPa without the ambient point, against −0.033). The x = 0.10 cocktail ratio falls below one with the measured Tc of niobium. The standing of x = 0.20 as having the largest critical field holds for the onset and midpoint of its very broad resistive transition, reverses at near-zero resistance and is not shown for the bulk. The most important reason for caution is that the structural interpretation rests on one hexagonal sample that was not re-characterized and whose Tc is 0.5 K below the value of the work its structure is taken from.

**In plain language.** The team squeezed three related metal alloys and watched the temperature at which they become superconducting. Two got slightly warmer and one slightly colder. That result looks real, but the explanation (crystal structure decides it) is not yet shown. Some other numbers in the paper do not agree with each other or with published values.

## 2. What the paper establishes

- All three alloys superconduct and stay metallic to about 8 GPa (D-01, A-03).
- Tc(P) rises for x = 0.10 and 0.20 and falls for x = 0.56 (D-03), with bcc slopes reproducing from the plotted points (D-04).
- All three are type II with κ far above 0.71 (C-02); the critical-field ordering HP > GL > WHH holds (B-02).
- ρ0 rises with Re (A-07), falls with pressure (D-06), and RRR changes little (D-07).
- The bcc assignments (A-01), broad x = 0.20 transition (A-05), VEC trend (C-06), rising Tc/average ratio (C-05) and the 44 GPa motivation (E-06) stand.

The cubic-anvil measurements show coherent shifts of whole transitions, and the x = 0.10 λ and Hc1 are close to independent published values.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The hexagonal sample: structure label and identity (A-02, A-04)

Ref. 31, from which the structure is taken, refines a 12-atom P63/mmc cell (a = 5.26 Å, c = 8.59 Å; 2a, 6h, 4f sites) [C-001]. This is a C14 Laves-type structure, also named as such in later work [C-006], not hcp. The paper's x = 0.56 Tc (3.9 K) also differs from ref. 31 (4.4 K), although the text reports good agreement. No diffraction or composition data are given for the measured piece. XRD and composition of that piece would settle both.

#### I-2: The x = 0.56 pressure slope (D-05)

The plotted Fig. 7(e) points give −0.029 K/GPa with the ambient point and −0.012 K/GPa from 2 to 8 GPa. Most of the fall is between ambient and 2 GPa, and the ambient values equal those of the separate ambient figure. The negative sign survives; the magnitude does not. An in-cell low-pressure point and the fit are needed.

#### I-3: Structure as the organizing variable (E-01)

Structure changes together with Re content, VEC, disorder and possibly phase fraction, with one hexagonal composition. The abstract of a published study of hexagonal Re0.6(HfZrNbTi)0.4 reports Tc rising at low pressure [C-004], the opposite sign. That sample differs in composition, so it does not refute the present data, but it does argue against a structural rule.

#### I-4: x = 0.20 critical field and Maki parameter (B-01, B-03)

Using the paper's GL form on points read from Fig. 2: onset 8.6 T, midpoint 6.5 T, near-zero resistance about 3.5 T for x = 0.20, against 6.2, 5.7, 5.3 T for x = 0.10. The ranking survives the midpoint criterion and reverses only near zero resistance. The Maki value is 0.96 at onset, 0.86 at midpoint and 0.58 near zero resistance. Magnetization shows bulk shielding only below about 2.5 K, so neither statement is shown for the bulk of the sample.

#### I-5: x = 0.20 GL parameter (C-01)

At 2 K flux enters x = 0.20 at a much lower field than x = 0.10, so a larger apparent κ is seen, but the value 121 is extrapolated through temperatures where bulk shielding is weak.

#### I-6: Cocktail effect (C-04)

Table 1's averages imply Tc(Nb) ≈ 8.8 K; pure Nb has 9.25 K [C-003]. With that value the ratios are 0.97, 1.13 (1.00 with midpoint Tc) and 1.87. "All three positive" does not hold; enhancement for x = 0.56 does.

## 4. Minor and cosmetic points

- A-06: the resistivity ratio is 4.4, not five.
- A-08: a 1% difference in A is not a resolved variation; the Fig. 1(d) axis is non-uniform.
- B-04: Fig. 3(d) ξ values are 0.5 nm above those from the paper's Hc2.
- B-05: the x = 0.20 magnetic onset (4.46 K) lies within its broad resistive transition but 1 K below the tabulated 5.42 K.
- B-06: features assigned to stronger pinning coincide with the onset of bulk shielding.
- B-07: Fig. 4 shows about −1.0 emu/g at a stated 2 mT, but the Fig. 5 initial slopes give −0.2 emu/g at 2 mT, about what full shielding predicts. The field, normalisation or units of Fig. 4 need checking; Hc1 is taken from Fig. 5.
- C-03: thermodynamic fields inherit the x = 0.20 Hc1 problem.
- C-06: VEC for x = 0.20 is 5.07, not 5.10.
- C-07: the 5d-hybridization explanation is untested.
- D-02: the resistivity decrease is up to 17%, not marginal.
- D-08: no comparison data support the "similar pressure dependence".
- E-02: no quantity bearing on the phonon or density-of-states reading is measured.
- E-03: x = 0.20 has the broadest transition and lowest RRR, but ρ0 is four times larger for x = 0.56.
- E-04: the "first report" is preceded, for this version, by a published study [C-004].
- E-05: refs. 37 and 38 concern cuprates and SrTiO3 [C-007] [C-008].

## 6. References

Ref. 31 supports the bcc assignments but its own refinement does not support "hcp" [C-001]. Ref. 30 agrees with x = 0.10 [C-002]. Ref. 29 supports the 44 GPa transition (abstract) [C-005]. Refs. 37 and 38 do not support their use [C-007] [C-008]. Ref. 19 gives the quoted record values as of its date [C-009]. Ref. 48 supports the method [C-010].

## 7. Methods

Sound: cubic-anvil hydrostatic transport, four-probe measurement, standard GL and WHH formulas whose arithmetic reproduces. Gaps: no characterization of measured pieces, ambient point of unstated origin, onset-only Hc2, no demagnetization or shielding fraction, unlisted elemental Tc values, no uncertainties, no data statement.

## 8. What would settle the open questions

1. XRD and composition of the three measured pieces (I-1, I-3, I-5).
2. In-cell low-pressure and release data for x = 0.56, with fit and uncertainties (I-2).
3. Specific heat of x = 0.20 (I-4, I-5).
4. Corrected magnetization with field, mass and demagnetization factor (B-07).
5. Listed elemental Tc values (I-6).
6. Re0.56 and Re0.60 measured in one cell, and more compositions on both sides of the boundary (I-3).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: x = 0.56 is hcp | established in part |
| A-03: Tc falls from 5.4 to 3.9 K | established |
| B-01: x = 0.20 largest Hc2 | established in part |
| B-03: Maki parameter near one | established in part |
| C-01: x = 0.20 largest GL parameter | established in part |
| C-02: all strongly type II | established |
| C-04: positive cocktail effect in all | established in part |
| D-01: metallic and superconducting to 8 GPa | established |
| D-03: opposite directions of Tc(P) | established |
| D-04: bcc slopes | established |
| D-05: slope −0.033 K/GPa | established in part |
| E-01: structure as organizing variable | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | bcc structure of x = 0.10 and 0.20 | 1 | Supported | none | Medium |
| A-02 | x = 0.56 called hcp | 2 | Partially Supported | Major | High |
| A-03 | Tc falls with Re | 1 | Supported | none | High |
| A-04 | Agreement with previous reports | 1 | Contradicted | Major | High |
| A-05 | Broad transition of x = 0.20 | 1 | Supported | none | High |
| A-06 | Resistivity of x = 0.56 | 1 | Partially Supported | Cosmetic | High |
| A-07 | Residual resistivity rises with Re | 1 | Supported | none | Medium |
| A-08 | Variation of the T² coefficient | 2 | Unsupported | Minor | High |
| B-01 | x = 0.20 has the largest Hc2 | 2 | Partially Supported | Major | Medium |
| B-02 | Ordering of the critical fields | 1 | Supported | none | High |
| B-03 | Maki parameter near one | 2 | Partially Supported | Major | Medium |
| B-04 | Shortest coherence length | 1 | Partially Supported | Minor | High |
| B-05 | Magnetic and resistive Tc agree | 1 | Partially Supported | Minor | High |
| B-06 | Vortex pinning in x = 0.20 | 1 | Unsupported | Minor | Medium |
| B-07 | Magnetization scale at 2 mT | 1 | Contradicted | Minor | High |
| C-01 | x = 0.20 has the largest GL parameter | 2 | Partially Supported | Major | Medium |
| C-02 | All three strongly type II | 1 | Supported | none | High |
| C-03 | Thermodynamic critical fields | 2 | Unsupported | Minor | Medium |
| C-04 | Positive cocktail effect in all three | 2 | Partially Supported | Major | High |
| C-05 | Ratio rises with Re | 1 | Supported | none | High |
| C-06 | Valence electron counts | 1 | Supported | none | High |
| C-07 | Cause of the deviation at x = 0.56 | 2 | Unsupported | Minor | High |
| D-01 | Superconductivity persists to 8 GPa | 1 | Supported | none | High |
| D-02 | Marginal resistivity change | 1 | Partially Supported | Minor | High |
| D-03 | Opposite directions of Tc(P) | 2 | Supported | none | Medium |
| D-04 | Slopes of the bcc samples | 2 | Supported | none | Medium |
| D-05 | Slope of x = 0.56 | 2 | Partially Supported | Major | High |
| D-06 | Residual resistivity under pressure | 1 | Supported | none | High |
| D-07 | RRR changes little | 1 | Supported | none | High |
| D-08 | Same trend as other VEC ≈ 4.85 alloys | 2 | Unsupported | Minor | High |
| E-01 | Structure as organizing variable | 3 | Partially Supported | Major | Medium |
| E-02 | Phonon and density-of-states reading | 2 | Unsupported | Minor | Medium |
| E-03 | x = 0.20 most affected by disorder | 2 | Partially Supported | Minor | Medium |
| E-04 | First hcp HEA under pressure | 2 | Contradicted | Minor | Medium |
| E-05 | Electronic-structural origin and cited support | 1 | Unsupported | Minor | High |
| E-06 | Motivation for higher pressure | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Marik et al., doi:10.1103/PhysRevMaterials.3.060602 | full_text | confirmed |
| C-002 | K. Motla et al., doi:10.1103/PhysRevB.105.144501 | full_text | confirmed |
| C-003 | D. K. Finnemore et al., doi:10.1103/PhysRev.149.231 | abstract | confirmed |
| C-004 | G. C. Jose et al., doi:10.1103/cb8n-t28m | abstract | confirmed |
| C-005 | R. Sereika et al., doi:10.1103/zsmk-3vnt | abstract | confirmed |
| C-006 | R. Sereika et al., doi:10.1103/8smt-nygp | full_text | confirmed |
| C-007 | T. Adachi et al., doi:10.3390/condmat2030023 | full_text | confirmed |
| C-008 | C. Collignon et al., doi:10.1103/PhysRevB.96.224506 | full_text | confirmed |
| C-009 | J. Wu et al., doi:10.1007/s40843-019-1237-5 | full_text | confirmed |
| C-010 | B. Liu et al., doi:10.1103/PhysRevMaterials.8.114802 | full_text | confirmed |

## Appendix C: Limits of this review

- Abstract only: C-003, C-004, C-005. The C-004 finding (opposite sign in a sister alloy) rests on its abstract.
- arXiv versions read for C-001, C-002, C-006 to C-010; published versions not opened.
- Most of the paper's 61 references were not checked (no identifiers given; background use).
- Plot values were read by pixel colour from the embedded figures; onset, midpoint and zero-resistance points carry about ±0.03 K.
- The densities used for the shielding estimate (9.1 g/cm³) are review assumptions; the factor-5 finding does not depend on them.
- No raw data are available. No supplementary material exists.
