# Review of "Crystal Growth and anisotropic magneto-transport properties of semimetallic LaNiSb3"

| | |
|---|---|
| Paper | arXiv:2603.20709, v1 |
| Notices on the paper | none found on the arXiv listing or the published version's Crossref record |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

A journal version exists (J. Appl. Phys. 139, 225103 (2026), doi:10.1063/5.0331991 [C-016]). It was not opened, so points below may already be corrected there.

## 1. Summary

The paper reports flux-grown LaNiSb3 crystals, their structure, resistivity, magnetoresistance (MR), angular MR and Hall effect, and suggests a multiband, possibly topological semimetal. The measurements of metallic resistivity, anisotropic positive MR of a few percent, twofold angular MR and a nonlinear Hall response stand. The quantitative two-band analysis does not: four parameters cannot be fixed by the Hall curve alone, and the plotted values fail to reproduce the paper's own fit curves (above 3 K) and resistivity. The topological and semimetallic readings have no independent support. Several numbers are wrong as printed, including the MR-maximum direction in the abstract (b instead of a) and the residual resistivity ratio (5 instead of about 3.3).

**In plain language.** The authors grew crystals of a lanthanum-nickel-antimony compound and measured how its electrical resistance changes with temperature and magnetic field. The basic trends are real. The numbers they extract for how many charge carriers there are, and how fast they move, do not agree with their own graphs. Nothing measured here shows that the material has unusual "topological" electrons.

## 2. What the paper establishes

- Single crystals of the Pbcm phase were grown (A-01, A-02). The La environments and square Sb net follow from the coordinates (A-05, A-07).
- ρ(T) is metallic from 3 to 300 K, close to linear above 40 K (B-01, B-03).
- At 3 K and 9 T the MR is 7.6, 2.8 and 1.5% for field along a, c and b (C-01, C-03); the single power-law exponents recompute (C-05).
- Twofold angular MR in the ab and ac rotations, with amplitudes that agree with the separate field sweeps, which is a good internal check (C-10, C-13, C-17).
- ρxy is negative and linear at high temperature and bends on cooling, indicating more than one carrier type (D-01, D-02, D-03, E-01). Within a two-band model the direction of the bend means holes outnumber electrons at 3 K, by an undetermined factor (D-06).

## 3. Main problems

### 3.1 Critical

None. No headline claim fails in every form.

### 3.2 Major

#### I-1: The two-band parameters are not established and do not match the paper's own data (D-04, D-05, D-07)

Eq. (4) is standard, and its shape follows the Hall curves. But ρxy(B) has the form B(α + βB²)/(γ + δB²), which fixes at most three combinations of the four unknowns, and here essentially only the slope and cubic term. Parameter sets with (ne, nh) = (2.21, 2.40)e20 or (0.80, 44)e20 cm⁻³ (mobilities refitted) give the same 3 K curve, within 0.006 µΩ cm, and zero-field resistivity as the quoted set. So the densities are not determined. The inequality nh > ne does follow from the upward bend of ρxy within a two-band model (D-06), but not its size.

The plotted parameters also do not regenerate the data. Inserted in Eq. (4) they match the plotted 3 K fit curve, but give -0.38 µΩ cm at 10 K and 8.9 T where the curve shows +0.02, and -6 µΩ cm at 300 K and 5 T where it shows -0.2. The zero-field resistivity they imply is 60 µΩ cm at 50 K (measured 25 to 28). They predict MR ∝ H² of 4.9% at 3 K, against H^1.19 and 7.6% measured. The stated rise of ne and fall of nh with temperature is therefore not established: the parameters that show it are not a fit to the paper's own Figs. 2 and 5(a,b). Quoted rounded values (3.8e2, 1.5e2 cm²/V s) do not reproduce even the 3 K curve.

![Eq. (4) with the Fig. 5(c) parameters against the plotted fit at 10 K, and the implied zero-field resistivity against the measured one](figures/two_band_check.png)

*What to look at. Left: the blue curve should lie on the red one. Right: orange points should lie on the black or blue curves. Redrawn by this review from the plotted points of Figs. 2(a,c), 5(b) and 5(c) of H. Singh et al., arXiv:2603.20709v1.*

Resolution: simultaneous ρxx and ρxy fits on one crystal, with parameters and uncertainties that regenerate Fig. 5(a,b).

#### I-2: The quadratic-to-linear crossover is shown only in part (C-04)

For H ∥ a the local exponent falls from about 1.5 below 3 T to about 0.9 above, so the curve does straighten. A quadratic low-field law is not seen, and H ∥ b and c show no crossover. The paper fits one power law over the whole range, which does not test a crossover.

#### I-3: The Kohler violation is narrower than stated and does not single out multiband transport (C-08, C-09)

A clear departure appears only for H ∥ a at 100 K, with a smaller one at 30 to 50 K. For H ∥ b and c the curves overlap within scatter. The paper itself calls the deviation slight, so the location point is minor (C-08); the major point is the inference to multiple bands (C-09). The 100 K data conflict with Fig. 2(b), which gives 0.4% MR where Fig. 3(b) gives 2.6%. Temperature-dependent density or scattering anisotropy also breaks Kohler scaling.

#### I-4: No independent support for a topological or semimetallic state (E-02, E-03)

The case rests on quasi-linear MR of 8% in one field direction (with µB at most 0.34, using the quoted mobilities) and on carrier densities that are not determined. Disorder (the residual resistivity ratio is 3.3) and multiple or anisotropic carriers are ordinary alternatives; strong disorder alone can give quasi-linear MR, as modelled for inhomogeneous semiconductors [C-015]. No band calculation, quantum oscillation or spectroscopy is presented. What stands: the nonsymmorphic structure with an Sb square net makes the compound worth examining, and the data show a multiband conductor.

## 4. Minor and cosmetic points

- The abstract says the 8% MR maximum is for H ∥ b; Fig. 3(a) and the Conclusions give H ∥ a, and b is the smallest (C-02). The arXiv listing abstract has the same slip.
- The abstract quotes lattice parameters attributed to ref. 10, not those of Table I (A-03); agreement with ref. 10 could not be checked (A-04).
- La-La distance of 8.32 Å not reproduced from Table II (A-06).
- Table II and refinement description: isotropic model implied, z = 0.0001 on a fixed site, uncertainty "(0)", θ labelled 2θ (A-08).
- "High-quality" not supported; Sn not analysed (A-10, A-09).
- RRR is 3.3 to 3.4, not 5 (B-02). The two zero-field curves differ by 8 to 12%.
- Exponent 2.22 should read 2.18 (B-04); electron-electron scattering not identified (B-05).
- Bloch-Grüneisen prefactor is about 129 µΩ cm, not 0.01225 (B-06); ΘR carries model uncertainty (B-07).
- 5 T ρ(T) falls below zero field above about 70 K (B-08).
- Exponent-to-Fermi-surface link untested (C-06); LaSbTe does not show quasi-linear MR (C-07).
- ac-plane data stop at 40 K (C-11); θ/φ swapped in the text and current drawn along c in Fig. 4(a) (C-12).
- AMR amplitude falls 26% from 3 to 50 K (C-14); Zeeman statement unsupported (C-15); cos 2θ fit incomplete and θ mis-defined (C-16).
- The Kohler departure is seen mainly for H ∥ a at 100 K (C-08; see I-3).
- Electron mobility is not monotonic (D-08); low density does not imply nodal lines (D-09); ref. 30 not shown to report nodal lines (D-10).
- Square-net generalisation rests on one resemblance (E-04); magnetization not shown (E-05).
- Cosmetic: "Fig. ??" three times; Kohler axes labelled T/µΩ cm but computed with resistance in Ω; "maximimum"; "conventional solid-state synthesis" for a flux growth.

## 6. References

All 28 references with a DOI match their records and carry no notice. Refs. 13, 22, 25 and 27 support their use. Refs. 19, 20, 21 and 29 support it in part, being other compounds. Ref. 24 does not support "quasi-linear MR" (it reports an exponent of 1.6). Refs. 10, 14, 23, 28 and 30 could not be judged from what was reached.

## 7. Methods

Sound: phase identification, a consistent structure solution, low-noise angular data that agree with the field sweeps, and vector figures that allow the plotted data to be checked. Gaps: no crystal count or figure-to-crystal assignment, no geometric factor or symmetrisation described, fits reported in mixed units, a two-band fit without stated constraints or uncertainties, no Sn analysis, no data statement.

## 8. What would settle the open questions

1. Simultaneous ρxx(H) and ρxy(H) two-band fits on one crystal and contact set, with uncertainties, reproducing ρ(T,0). (Smallest set for I-1 and I-3.)
2. Quantum oscillations, ARPES or a band calculation for LaNiSb3 (I-4).
3. dMR/dH for all three field directions with symmetrised, lower-noise data (I-2).
4. Repeat 75 to 100 K isotherms and temperature sweeps to remove the Fig. 2(b)/3(b) conflict.
5. EPMA including Sn, CIF deposition, and correction of the numbers in section 4.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Flux growth | established |
| A-02: Space group Pbcm | established |
| B-01: Metallic resistivity | established |
| C-01: Positive anisotropic MR | established |
| C-03: MR ordering | established |
| C-04: Quadratic-to-linear crossover | established in part |
| C-09: Kohler violation and multiband character | established in part |
| C-10: Twofold angular MR | established |
| D-01: Electron-type at high temperature | established |
| D-02: Growing hole contribution | established |
| D-04: Two-band description | established in part |
| D-05: Densities and mobilities at 3 K | established in part |
| E-01: Anisotropic multiband transport | established |
| E-02: Topological character from transport | established in part |
| E-03: Semimetallic character | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Flux growth | 1 | Supported | none | High |
| A-02 | Space group Pbcm | 1 | Supported | none | Medium |
| A-03 | Abstract lattice parameters | 1 | Contradicted | Minor | High |
| A-04 | Agreement with published structure | 1 | Cannot Evaluate | Minor | Low |
| A-05 | La environments and nets | 1 | Supported | none | Medium |
| A-06 | La-La distance along a | 1 | Unsupported | Minor | Medium |
| A-07 | In-plane La-La distance | 1 | Supported | none | High |
| A-08 | Displacement parameters and refinement tables | 1 | Partially Supported | Minor | High |
| A-09 | Origin of C and Cl lines | 1 | Supported | none | Medium |
| A-10 | Crystal quality | 1 | Unsupported | Minor | Medium |
| B-01 | Metallic resistivity | 1 | Supported | none | High |
| B-02 | Residual resistivity ratio | 1 | Contradicted | Minor | High |
| B-03 | High-temperature linear regime | 1 | Supported | none | Medium |
| B-04 | Power-law exponent | 1 | Contradicted | Minor | High |
| B-05 | Electron-electron scattering | 2 | Unsupported | Minor | Medium |
| B-06 | Bloch-Grüneisen prefactor | 1 | Contradicted | Minor | High |
| B-07 | Debye temperature from the fit | 1 | Partially Supported | Minor | Medium |
| B-08 | Field enhancement of ρ(T) | 1 | Contradicted | Minor | High |
| C-01 | Positive anisotropic MR | 1 | Supported | none | High |
| C-02 | MR maximum direction | 1 | Contradicted | Minor | High |
| C-03 | MR ordering | 1 | Supported | none | High |
| C-04 | Quadratic-to-linear crossover | 2 | Partially Supported | Major | Medium |
| C-05 | Power-law exponents | 1 | Supported | none | High |
| C-06 | Exponents and Fermi surface | 2 | Unsupported | Minor | Medium |
| C-07 | Similar behaviour elsewhere | 1 | Partially Supported | Minor | Medium |
| C-08 | Where Kohler scaling fails | 2 | Partially Supported | Minor | High |
| C-09 | Kohler violation and multiband character | 2 | Partially Supported | Major | Medium |
| C-10 | Twofold angular MR | 1 | Supported | none | High |
| C-11 | Range of the angular data | 1 | Unsupported | Minor | High |
| C-12 | Which angle is which plane | 1 | Contradicted | Minor | High |
| C-13 | Anisotropy larger in ab | 1 | Supported | none | High |
| C-14 | Temperature independence of AMR | 1 | Partially Supported | Minor | High |
| C-15 | Zeeman effect | 2 | Unsupported | Minor | Medium |
| C-16 | Cosine fit | 1 | Partially Supported | Minor | High |
| C-17 | AMR ratio against temperature | 1 | Supported | none | High |
| D-01 | Electron-type at high temperature | 1 | Supported | none | Medium |
| D-02 | Growing hole contribution | 2 | Supported | none | Medium |
| D-03 | Onset of nonlinearity | 1 | Supported | none | Medium |
| D-04 | Two-band description | 2 | Partially Supported | Major | High |
| D-05 | Densities and mobilities at 3 K | 2 | Partially Supported | Major | High |
| D-06 | Uncompensated system | 2 | Supported | none | Medium |
| D-07 | Temperature dependence of densities | 2 | Unsupported | Major | High |
| D-08 | Monotonic mobilities | 1 | Contradicted | Minor | High |
| D-09 | Low densities and nodal lines | 3 | Unsupported | Minor | Medium |
| D-10 | Comparison densities | 1 | Partially Supported | Minor | Medium |
| E-01 | Anisotropic multiband transport | 2 | Supported | none | Medium |
| E-02 | Topological character from transport | 3 | Partially Supported | Major | High |
| E-03 | Semimetallic character | 2 | Partially Supported | Major | Medium |
| E-04 | Intrinsic to square nets | 2 | Unsupported | Minor | Medium |
| E-05 | No strong magnetic order | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | E. L. Thomas et al., doi:10.1021/ic0615832 | abstract | confirmed |
| C-002 | R. Singha et al., doi:10.1103/PhysRevB.96.245138 | full_text | confirmed |
| C-003 | K. Wang and C. Petrovic et al., doi:10.1103/PhysRevB.86.155213 | full_text | confirmed |
| C-004 | X. Xu et al., doi:10.1088/0953-8984/27/33/335701 | full_text | confirmed |
| C-005 | S. Malick et al., doi:10.1103/PhysRevB.111.045144 | full_text | confirmed |
| C-006 | Z. Xu et al., doi:10.1038/s41535-025-00758-3 | full_text | confirmed |
| C-007 | A. Flessa Savvidou et al., doi:10.1038/s41535-023-00601-7 | full_text | confirmed |
| C-008 | K. Akiba et al., doi:10.1103/PhysRevB.105.035108 | full_text | confirmed |
| C-009 | K. Pandey et al., doi:10.3390/cryst12111663 | full_text | confirmed |
| C-010 | T. Yang et al., doi:10.1103/PhysRevB.107.115150 | abstract | confirmed |
| C-011 | N. Kumar et al., doi:10.1002/qute.202100023 | full_text | confirmed |
| C-012 | A. Paul et al., doi:10.1103/vqb7-vz11 | metadata | unverified |
| C-013 | A. Gautam et al., doi:10.1016/j.jssc.2025.125740 | metadata | unverified |
| C-014 | F. Tang et al., doi:10.1103/llq5-zddh | abstract | confirmed |
| C-015 | M. M. Parish and P. B. Littlewood et al., doi:10.1038/nature02073 | full_text | confirmed |
| C-016 | H. Singh et al., doi:10.1063/5.0331991 | metadata | unverified |

## Appendix C: Limits of this review

- The published journal version was not opened.
- Refs. 10, 30 and 28 were read as abstracts only; refs. 14 and 23 only as records. The repository copy of ref. 10 is on a host this session could not reach. Ref. 26 and background refs. 1 to 9, 11, 12 and 18 were not opened.
- Most sources that were read in full were preprints; the C-07 finding on ref. 24 rests on the arXiv version.
- No CIF, raw data or fit files. Values were recovered from the vector graphics of the PDF, with uncertainty of about half a marker.
- The Sn Lα energy is recalled, not checked.
