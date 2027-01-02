# Review of "Visualizing flat-band spatial renormalization in rhombohedral graphene superlattices"

| | |
|---|---|
| Paper | arXiv:2608.24684v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM/STS on four- and five-layer rhombohedral graphene on aligned hBN. The clearest result holds: in a device with a 14.2 nm moiré period the flat-band peak shifts periodically by about 12 mV, and in a device with an 8.8 nm period it does not. The wider claims are narrower in what the data show. Sequential "filling" of sites is inferred and not measured; the threshold near 10 nm is shown for four layers only, with no five-layer device below 12 nm; and no fractional anomalous Hall threshold at 10 nm is established by the cited transport work. The proposed mechanism is not established: the calculated potential varies by a few meV against measured shifts of about 12–21 mV, its pattern differs from the data, the plotted corrugations at 1.3 degrees are not smaller than at 0.3 degrees, although the text says they are negligible, and the plotted 0.3-degree cell is about three times larger than a graphene/hBN moiré cell. The supplement was not available.

**In plain language.** Two thin crystals stacked almost in line make a large repeating pattern. The authors see that the energy of some electrons rises and falls with that pattern when it is large, and not when it is small. Why this happens, and whether it explains an unusual electrical effect seen in similar samples, has not been shown.

## 2. What the paper establishes

- Moiré superlattices and the expected flat and remote bands are seen on both kinds of sample (A-01, A-02, A-05).
- In a large-period five-layer device the flat band shifts periodically, and the remote bands move with it (B-01, B-05, B-07).
- A clear null at 8.8 nm, with scatter of about 0.5 mV, shows the modulation is absent there (C-01). The splitting at that period is uniform within its scatter (D-02).
- A splitting that varies on the moiré scale is seen at 13.6 nm, in line cut and map (D-03).
- Maps show moiré contrast at long period and very little at 8.3 nm (E-01, E-04).
- The literature summary on the fractional effect and its side preference is consistent with the cited reports (C-03, C-04), and the strain pseudo-field statements are standard (F-05, F-06).

## 3. Main problems

### 3.1 Critical

#### I-1: The proposed mechanism is not supported by the calculation shown (F-09, F-01, F-02, F-03, F-07)

- **Cell.** The axes of Fig. 5A–C show one moiré cell about 46 nm on a side. With the paper's 1.7 % mismatch the period at 0.3 degrees is about 14 nm, and the paper gives about 15 nm as the maximum (p. 3). The plotted sizes (46 nm, and 10.5 nm at 1.3 degrees) match the period without lattice mismatch (47 and 10.8 nm). Either the axes are wrong or the wrong lattice was calculated; the authors need to say which.
- **Size.** Fig. 5C varies by a few meV; the measured offsets at periods near 14 nm are about 12–21 mV (Fig. 2D, O).
- **Pattern.** Fig. 5C shows stripes, not the C_BN/C_N versus C_B contrast of Figs. 2 and 4. No charge density is calculated, although the abstract speaks of charge redistribution.
- **Angle dependence.** The text says corrugations are pronounced below 1 degree and that relaxation is negligible above it. Fig. 5E, F show corrugations at 1.3 degrees at least as large as at 0.3 degrees (Fig. 5A, B). Because the 1.3-degree cell is smaller, equal displacements mean more strain (about 1.6 times for the physical periods, about 4 times for the plotted cells). Fig. 5G is nevertheless blank.
- **Alternative.** The hBN electrostatic potential is ruled out because it exists at all angles. Existing at all angles is not being independent of angle: without screening, a potential of the moiré wavevector reaches the top layer with about 0.5–0.6 of its strength at 14.4 nm and 0.33–0.44 at 8.8 nm (estimate exp(−G d), d = 1.0–1.34 nm).
- **Citation.** Ref. 54 is cited for renormalization by the deformation potential and pseudo-magnetic field. That work (arXiv:2605.16218) takes the deformation potential to be zero because of screening [C-009].

![Calculated corrugations at 0.3 and 1.3 degrees](figures/fig5_corrugation.png)

*Compare the left column (0.3 degrees) with the right (1.3 degrees) on the shared colour scales. From Fig. 5A, B, E, F of Pan et al., arXiv:2608.24684v1; CC BY 4.0; cropped and resized.*

What would resolve it: the calculation cell and lattice constants, the expression and screening used for V, corrected or confirmed corrugation panels, a substrate-electrostatics calculation, and calculated top-layer LDOS overlaid on the data at both angles.

### 3.2 Major

#### I-2: Hierarchical filling is inferred, not measured (B-06, B-08, D-05, E-05)

Band offsets are measured on a fully filled or empty band, where every site has the same flat-band occupation. No site-resolved gate sweep or local filling appears. The splitting is measured on a different device (B4) from the shift (B1). A static potential landscape, possibly with some tip gating, explains the shifts and the maps without showing any order of filling, and other moiré modulations could vary a correlation gap. Resolve with site- and gate-resolved spectra on one device.

#### I-3: The link to the fractional anomalous Hall effect is a loose coincidence of periods (C-05, G-01, G-02)

Refs. 29, 33 and 34 report the effect at periods of about 11.5 nm and above [C-001, C-002, C-003]; none finds where it disappears. Later transport reports fractional states in four-layer devices at twist angles up to 0.66 degrees (periods of about 12 nm and above), and in a five-layer device at 9.9 nm an anomalous Hall signal that is not quantized [C-004]; in six layers the ν = 1 Chern state persists below 1.1 degrees and fractional states need smaller angles [C-005]. No topological quantity is measured here, so "resolving a key link" and "prerequisite" go beyond the data.

#### I-4: The 10 nm threshold mixes layer number with period (C-02)

All points below 12 nm in Fig. 2O are four-layer; no five-layer device lies below 12.0 nm. The step rests on two four-layer devices at 9.95 and 10.5 nm. Points near equal period differ widely (4.3 mV at 12.0 nm, 15.7 mV at 12.1 nm), error bars are not defined and hBN orientation is not given. The data show a four-layer series with no offset up to 10 nm and an offset at 10.5 and 13.6 nm.

#### I-5: The zero-field splitting is not shown to come from the moiré (A-03, A-04)

The text says the flat bands of pristine rhombohedral graphene are degenerate at D = 0 and that the moiré lifts this. Moiré-free four-layer graphene has a correlated gap at neutrality of about 15 meV in transport [C-006] and 17 meV in STS [C-007]; the paper reports about 18 meV. The premise is contradicted and the attribution is not established. A reference region without aligned hBN, or temperature and field dependence, would decide.

#### I-6: The topological calculations lack controls (F-08, G-03)

There is no corrugation-off calculation, no Chern analysis at 1.3 degrees and only one sign of D, and the methods are in the unavailable supplement. "Only on this surface" is therefore not tested.

## 4. Minor and cosmetic points

- The B1 flat-band peak is near −25 to −37 mV in Fig. 2D and near −60 mV in Fig. 4B, with the same listed settings. This should be explained (B-01, E-02).
- The empty-band line cut (Fig. 2I) is a single step over one repeat, at 77 K, so it does not by itself show a periodic shift; the maps of an empty-band device (Fig. 4D–F) and the site-dependent remote band (Fig. 2J) carry that point (B-02).
- "Approximately 15 meV": the two named samples give about 12 and 16–20 mV (B-03). The comparison potential is a contact-layer value (B-04).
- "Excellent agreement" is a visual comparison, and at D = 0 it sets four-layer data beside a five-layer calculation (A-06).
- D ≈ 0.7 V/nm is below the 0.8–1.03 V/nm and 0.9–1.0 V/nm ranges read in the cited transport work (D-06).
- Fig. 3B splittings (about 5.5, 8, 9 mV) exceed the Fig. 3D values at two sites by up to 1.5 mV (D-03).
- The correlated origin of the splitting, and replication in further samples, rest on figures not supplied (D-01, D-04, E-03), as does the interlayer-hopping approximation (F-04).
- The map contrast reversal restates the peak shift; set-point effects are not addressed (E-02).
- Relaxation as the cause of a sharp threshold is a reasonable suggestion that the two calculated angles do not show (G-04).
- Earlier STM on trilayer RG/hBN (ref. 53) reported site-dependent spectra and deserves credit for that (G-05).
- Ref. 54's identifier is printed as arXiv:12605.16218; it should be arXiv:2605.16218.

## 6. References

Refs. 12 and 16 support their use. Refs. 29, 33, 34, 44, 47, 48 and 53 support part of what they are cited for: positive fractional-effect observations but no threshold; contact-layer moiré potentials; relaxation in a monolayer. Ref. 54 supports the pseudo-field statement and not the deformation-potential one. Refs. 16 and 11 carry published corrections, which were not opened. All were read as arXiv versions.

## 7. Methods

Sound: a sensitive small-period control, consistent twist-angle calibration, and agreement between line cuts and maps in device B1. Gaps: peak extraction, tip gating and set-point effects are not addressed; devices and regions are not tabulated; hBN orientation is not given; D and filling have no uncertainties; calculation methods and the supplement are missing; no data or code deposit.

## 8. What would settle the open questions

1. **Smallest set for the Critical finding:** the calculation of V with screening stated, checked corrugation and strain at both angles, substrate electrostatics, and computed top-layer LDOS against the data (I-1), together with the calculation cell.
2. Site- and gate-resolved spectra through flat-band filling on one large-period device (I-2).
3. Five-layer devices below 10 nm and more four-layer devices at 9.5–11 nm, with orientation identified (I-4).
4. D = 0 spectra with a moiré-free reference (I-5).
5. A multi-period line cut or peak-energy map on an empty band (B-02).
6. The supplement, and deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: moiré-modulated renormalization is visualized | established |
| B-08: hierarchical filling as periodic shifts | established in part |
| C-02: vanishes below about 10 nm | established in part |
| C-05: same threshold as the FQAHE | established in part |
| D-05: reshapes correlated states | established in part |
| F-09: corrugation-induced charge redistribution | not established |
| G-01: resolves a link to topological order | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | moiré topography | 1 | Supported | none | High |
| A-02 | flat and remote bands | 1 | Supported | none | High |
| A-03 | premise: degenerate flat bands in pristine RG at D = 0 | 1 | Contradicted | Major | High |
| A-04 | moiré lifts the degeneracy | 2 | Unsupported | Major | High |
| A-05 | layer polarization by D | 1 | Supported | none | Medium |
| A-06 | agreement with calculation | 1 | Partially Supported | Minor | High |
| B-01 | periodic shift at full filling (device B1) | 2 | Supported | none | High |
| B-02 | same behaviour when the band is empty (device B2) | 2 | Partially Supported | Minor | High |
| B-03 | about 15 meV | 2 | Partially Supported | Minor | High |
| B-04 | comparable to the calculated moiré potential | 1 | Partially Supported | Minor | Medium |
| B-05 | remote bands follow | 2 | Supported | none | Medium |
| B-06 | shift read as local doping | 2 | Partially Supported | Major | Medium |
| B-07 | moiré-modulated renormalization visualized | 2 | Supported | none | Medium |
| B-08 | hierarchical filling observed | 2 | Partially Supported | Major | High |
| C-01 | null at 8.8 nm | 2 | Supported | none | High |
| C-02 | modulation vanishes below ~10 nm | 2 | Partially Supported | Major | High |
| C-03 | FQAHE only in aligned devices above ~10 nm | 1 | Supported | none | Medium |
| C-04 | FQAHE on the moiré-distant side | 1 | Supported | none | High |
| C-05 | same threshold as the FQAHE | 3 | Partially Supported | Major | Medium |
| D-01 | correlation-induced splitting | 1 | Cannot Evaluate | Minor | Medium |
| D-02 | uniform ~15 meV gap at 8.8 nm | 2 | Supported | none | Medium |
| D-03 | periodic splitting at 13.6 nm | 2 | Supported | none | Medium |
| D-04 | replication in other samples | 2 | Cannot Evaluate | Minor | High |
| D-05 | filling hierarchy leads to reshaping of correlated states | 2 | Partially Supported | Major | High |
| D-06 | D matches transport | 1 | Partially Supported | Minor | Medium |
| E-01 | moiré-scale modulation in maps | 2 | Supported | none | Medium |
| E-02 | migration of LDOS between sites | 2 | Partially Supported | Minor | Medium |
| E-03 | replication of the migration | 2 | Cannot Evaluate | Minor | High |
| E-04 | absent below 10 nm in maps | 2 | Supported | none | Medium |
| E-05 | maps visualize hierarchical filling | 2 | Partially Supported | Major | High |
| F-01 | corrugation large at small angle only | 2 | Contradicted | Major | High |
| F-02 | several-meV potential, absent at large angle | 2 | Unsupported | Major | Medium |
| F-03 | hBN electrostatic potential ruled out | 2 | Unsupported | Major | High |
| F-04 | interlayer hopping ignored | 1 | Cannot Evaluate | Minor | Medium |
| F-05 | pseudo-field shifts Dirac points | 1 | Supported | none | Medium |
| F-06 | ref. 54: pseudo-field renormalizes bands and Berry curvature | 2 | Supported | none | High |
| F-07 | ref. 54: deformation potential renormalizes bands | 2 | Contradicted | Major | High |
| F-08 | isolated |C| = 1 band at small angle only | 2 | Cannot Evaluate | Major | Medium |
| F-09 | mechanism: corrugation-induced charge redistribution | 2 | Unsupported | Critical | Medium |
| G-01 | resolves a link to topological order | 3 | Partially Supported | Major | High |
| G-02 | modulation is a prerequisite for topological order | 3 | Unsupported | Major | Medium |
| G-03 | calculations confirm the moiré-distant preference | 2 | Unsupported | Major | High |
| G-04 | relaxation could explain the threshold | 1 | Partially Supported | Minor | Medium |
| G-05 | real-space investigation was missing | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Z. Lu et al., Fractional quantum anomalous Hall effect in multilayer graphene, Nature 626, 759 (2024) | full_text | confirmed |
| C-002 | Z. Lu et al., Extended quantum anomalous Hall states in graphene/hBN moiré superlattices, Nature 637, 1090 (2025) | full_text | confirmed |
| C-003 | J. Xie et al., Tunable fractional Chern insulators in rhombohedral graphene superlattices, Nat. Mater. 24, 1042 (2025) | full_text | confirmed |
| C-004 | C. Li et al., Stacking-orientation and twist-angle control on integer and fractional Chern insulators in moiré rhombohedral graphene, arXiv:2505.01767 | full_text | confirmed |
| C-005 | Z. Huo et al., Does moiré matter? Critical moiré dependence in graphene based integer and fractional Chern insulators, arXiv:2510.15309 | full_text | confirmed |
| C-006 | K. Liu et al., Spontaneous broken-symmetry insulator and metals in tetralayer rhombohedral graphene, Nat. Nanotechnol. 19, 188 (2024) | full_text | confirmed |
| C-007 | Y. Liu et al., Real-space study of zero-field correlation in tetralayer rhombohedral graphene, arXiv:2412.06476 (2024) | full_text | confirmed |
| C-008 | A. Kerelsky et al., Moiréless correlations in ABCA graphene, Proc. Natl. Acad. Sci. U.S.A. 118, e2017366118 (2021) | full_text | confirmed |
| C-009 | L. Nashabeh and H. Ochoa, Lattice relaxation flattens Chern bands in rhombohedral graphene stacks, arXiv:2605.16218 (2026) | full_text | confirmed |
| C-010 | C. R. Woods et al., Commensurate-incommensurate transition in graphene on hexagonal boron nitride, Nat. Phys. 10, 451 (2014) | full_text | confirmed |
| C-011 | J. Jung et al., Ab initio theory of moiré superlattice bands in layered two-dimensional materials, Phys. Rev. B 89, 205414 (2014) | full_text | confirmed |
| C-012 | J. Jung et al., Origin of band gaps in graphene on hexagonal boron nitride, Nat. Commun. 6, 6308 (2015) | full_text | confirmed |
| C-013 | E. Seewald et al., Mapping the moiré potential in multi-layer rhombohedral graphene, arXiv:2510.09548 (2025) | full_text | confirmed |
| C-014 | M. Uzan et al., hBN alignment orientation controls moiré strength in rhombohedral graphene, arXiv:2507.20647 | full_text | confirmed |
| C-015 | A. J. Macdonald et al., Dispersing artifacts in FT-STS: a comparison of set point effects across acquisition modes, arXiv:1606.07402 | full_text | confirmed |
| C-016 | Y. Zhang et al., Layer-dependent evolution of electronic structures and correlations in rhombohedral multilayer graphene, Nat. Nanotechnol. 20, 222 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplement (Materials and Methods, figs. S1–S15, refs. 55–64) was not available; the arXiv listing has no ancillary files and no published version was found by this review.
- Sources were read as arXiv versions, in the passages located by text search. Published versions and the two published corrections were not opened.
- The paper's background references, including refs. 39–43, were not read, and the review does not rely on them. "All" in the citation-verification line refers to the sources the review relies on.
- Values read from plots carry about 1–2 mV uncertainty; Fig. 5 values are read from colour scales.
- No raw data or calculation inputs were available.
