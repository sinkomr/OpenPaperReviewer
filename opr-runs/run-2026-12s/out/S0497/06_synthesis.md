# Review of "Elucidating the topological nature of molecular beam epitaxy grown high Curie temperature (Mn1+ySb2-yTe4)x(Sb2−yMnyTe3)1-x using angle resolved photoelectron spectroscopy"

| | |
|---|---|
| Paper | arXiv:2611.00548v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES on two MBE films, x = 0.65 and x = 0.92, and concludes that they are likely magnetic topological insulators with no Weyl-semimetal Fermi arcs. The measurements themselves are a useful first look: dispersive bands are resolved through a broad photon-energy range after removing a Te cap, and no arc-like contour appears at EF. The topological conclusion does not follow from them. No Dirac point is observed (it is drawn above EF, where there is no signal), no gap, spin texture or calculation is shown, and weak photon-energy dependence alone does not identify a topological surface state. The temperature-dependence and Fermi-level statements are also weaker than written, and several references do not say what they are cited for. The Curie temperature above 100 K rests on earlier work on slower-grown films, not on the two films measured here.

**In plain language.** The authors looked at how electrons move in two thin magnetic films. They see the electron bands, but not the special feature that would show the material is "topological". That feature is sketched into a figure rather than measured. The films may still be topological; these data cannot tell.

## 2. What the paper establishes

- Streaked RHEED after growth for x = 0.65 (A-01) and resolved bands after decapping (E-07).
- A six-lobed Fermi contour for x = 0.65 (B-01) with no open arc-like segment at EF (B-02).
- Ferromagnetic hysteresis at 2 K for x = 0.65 (D-01), still visible near 60–70 K (D-02).
- Within narrower limits: features near EF with little visible photon-energy dependence (B-06, B-12), deeper features that change strongly with it (B-07), a lower reported carrier density at higher x (C-04), and a temperature-dependent shift of some tens of meV in one broad EDC maximum (D-03).
- The imported observations that MnBi2Te4 bands merge above its ordering temperature (E-06) and that slow-grown films of this family reach TC above 100 K (E-02, and the abstract statement E-01; preprint of ref. 28) are correctly reported. The films studied by ARPES do not reach that temperature.

The photon-energy series is shown in full in Figs. S1 and S2, and the raw EDCs are plotted, which made several of the checks here possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The data do not identify a topological state (E-10, E-09, B-08)

The case rests on features that do not move visibly with photon energy, the absence of arcs and a temperature shift. Weak kz dependence also occurs for quasi-two-dimensional bulk bands, surface resonances and trivial surface states. The bands marked as protected turn over below EF in x = 0.65; no crossing, magnetic gap, spin polarization or slab calculation is given (Figs. 3, 7). The benchmark the paper relies on used a resolved linear cone, kz mapping over a full zone, spin-resolved ARPES and STS (ref. 16, C-001), and another study reports no surface states in MnSb2Te4 crystals (ref. 21, C-007, abstract). What survives is that surface-like and bulk-like features are seen. Spin-resolved or unoccupied-state ARPES and a calculation for this composition would settle it.

#### I-2: No Dirac point is observed, and the Fermi-level shift is drawn (C-07, C-06)

In Fig. 7b two hand-drawn dotted lines meet about 75 meV above EF, where occupied-state ARPES records nothing; no resolved linear branches or fit lie under them. In Fig. 7a,b the x = 0.65 panel is offset by about 50 meV with no common band feature or core level used to set the offset, and the two spectra differ in shape, so the shift is not measured; on each panel's own axis the features of x = 0.92 do not appear deeper, as a rigid upward shift would require. The lower Hall density is the only support for the direction. Unfitted extrapolation of any two hole-like bands gives a crossing. Fitted momentum-distribution peaks, core-level shifts, and time-resolved ARPES or surface electron doping would settle both.

### 3.2 Major

#### I-3: The Weyl-semimetal state is not ruled out (B-03)

No arc is seen, but in the type-I Weyl scenario of ref. 18 (C-003) both nodes lie on the Γ–Z axis and the arc is on the (11̄0) side surface; on the measured (0001) surface they project onto the same point. The films are also heavily hole doped. That calculation is for ideal MnSb2Te4, so other node arrangements in disordered films are not covered. The statement should be that no arc-like contour is seen at EF.

#### I-4: The link between band changes and magnetic transitions is not shown (D-04, D-05, D-07)

The abstract speaks of "possible band splitting", but no splitting appears anywhere. The 25 K step of Fig. 9h (24 meV) comes out as 3–5 meV when the maxima of Fig. 9g are refitted, and about 10 meV from the raw highest points; the extraction method is not stated. Nothing is sampled between 50 and 75 K. There are no error bars or EF reference series. Ref. 29 (C-002) reports a single TC for x < 0.7, so two "expected" values for x = 0.65 are not supplied by the cited work. What survives is a net shift in one film.

## 4. Minor and cosmetic points

- XPS: peaks labelled Sb 4p are where Sb 4d is expected, the broad "Sb 4d" matches Mn 3p, the Te 4d spin-orbit labels are swapped, and the elemental-Te test is not diagnostic (A-04, A-05).
- The "amorphous" Te cap shows rings and sharp reflections (A-02); x has no uncertainty and its XRD peak neighbours a Te peak (A-03); carrier densities lack Hall data for x = 0.92 and errors (C-03).
- x = 0.65 falls about twofold below the earlier carrier-density trend (C-04); Fig. 6 cites the wrong reference for those films.
- The depth-sensitivity ordering with photon energy is wrong below the mean-free-path minimum (B-05); "lack of dispersion" is defined as no change with binding energy (B-11).
- The x = 0.92 map does not show a six-fold contour (C-01); "electron pocket" contradicts the caption's "hole pocket" (C-02).
- The Fig. 9 caption gives the shift the wrong sign (D-06).
- "Confirms" a spin-fluctuation regime is too strong (D-08); the comparison with ref. 16 and the hole-pocket analogy are not shown (B-09, B-10).
- References: the 120 meV shift is from ref. 19, not ref. 13 (C-05); ref. 23 argues against the trivial state it is cited for (E-03); refs. 21 and 13 are misassigned (E-04); no cited work observes Fermi arcs (E-05); refs. 33 and 34 are not DFT (B-04).
- The abstract should say that "above 100 K" refers to slower-grown films of other compositions, not those measured (E-01).
- The claim that ARPES gives topological and magnetic information here holds only for measurability of bands (E-08).

## 6. References

Refs. 28 and 38 support their use. Refs. 16, 18, 31, 33 and 34 support it in part (ref. 31 supports the "trivial" attribution but not its use for the authors' own films in Fig. 6). Refs. 13, 19, 27, 29 (for two TC values at x = 0.65) and 40 do not support the use made of them, ref. 21 does not support the WSM attribution, and ref. 23 contradicts its use. Refs. 13, 21, 23 and 40 were read as abstracts only; ref. 28 as its arXiv preprint. Records of the reference list matched with no retraction or correction notices reported; ref. 41 lacks a journal.

## 7. Methods

- Samples and surface: decapping yields usable surfaces; composition and core-level analysis need uncertainties and corrections.
- ARPES: the photon-energy coverage is good; resolutions, polarization, inner potential and peak extraction are not stated.
- Composition and Fermi level: one film per composition, no fitted shift or crossing.
- Temperature dependence: raw EDCs shown; no errors, EF procedure or repeat.
- Consistency and availability: several caption and text mismatches; no data availability statement.

## 8. What would settle the open questions

1. **(Resolves the Critical findings)** Locate the Dirac point by time-resolved or pump-probe ARPES, or alkali dosing, with fitted branches.
2. **(Resolves the Critical findings)** Spin-resolved or circular-dichroism ARPES plus a slab calculation for these heterostructures.
3. Extract band positions against kz over a full zone, with inner potential.
4. Measure the Fermi-level shift from core levels and fitted common bands.
5. Repeat the temperature series with a gold EF reference, on warming and cooling, with fits and error bars, against magnetization of the same film.
6. Correct the XPS labels, captions and reference assignments.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-01: material has TC above 100 K | established |
| E-09: surface and bulk features supporting non-trivial nature | established in part |
| B-02: no Fermi arcs seen | established |
| C-06: Fermi level shifts between the films | established in part |
| C-07: onset of a Dirac point observed | not established |
| D-07: possible band splitting at magnetic transitions | established in part |
| E-10: likely magnetic topological insulator | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | streaky RHEED | 1 | Supported | none | High |
| A-02 | amorphous Te cap | 1 | Partially Supported | Minor | Medium |
| A-03 | x = 0.65 from XRD | 2 | Partially Supported | Minor | Medium |
| A-04 | no elemental Te by XPS | 2 | Unsupported | Minor | Medium |
| A-05 | Te peaks of Sb-Te bonds | 1 | Partially Supported | Minor | Medium |
| B-01 | six-fold Fermi map | 1 | Supported | none | High |
| B-02 | no Fermi arcs seen | 2 | Supported | none | Medium |
| B-03 | WSM ruled out | 2 | Unsupported | Major | Medium |
| B-04 | disorder dissolves arcs | 1 | Partially Supported | Minor | High |
| B-05 | depth sensitivity vs photon energy | 1 | Contradicted | Minor | Medium |
| B-06 | 2D character | 2 | Partially Supported | Minor | Medium |
| B-07 | bulk bands disperse | 2 | Partially Supported | Minor | Medium |
| B-08 | protected surface bands | 3 | Unsupported | Major | Medium |
| B-09 | matches ref. 16 | 2 | Unsupported | Minor | Medium |
| B-10 | hole pocket as in ref. 16 | 2 | Unsupported | Minor | High |
| B-11 | no dispersion with binding energy | 2 | Contradicted | Minor | High |
| B-12 | no kz dependence | 2 | Partially Supported | Minor | Medium |
| C-01 | six-fold map, x = 0.92 | 2 | Unsupported | Minor | High |
| C-02 | electron pocket at 83 eV | 1 | Contradicted | Minor | High |
| C-03 | carrier densities | 2 | Cannot Evaluate | Minor | Medium |
| C-04 | same trend as earlier films | 2 | Partially Supported | Minor | High |
| C-05 | Bi shifts EF by 120 meV | 1 | Partially Supported | Minor | High |
| C-06 | Fermi-level shift | 2 | Partially Supported | Major | Medium |
| C-07 | onset of Dirac point | 3 | Unsupported | Critical | Medium |
| D-01 | ferromagnetism at 2 K | 1 | Supported | none | High |
| D-02 | TC up to 70 K | 2 | Supported | none | Medium |
| D-03 | EDC shift with temperature | 2 | Partially Supported | Minor | Medium |
| D-04 | steps at 25 K and 60–70 K | 2 | Unsupported | Major | Medium |
| D-05 | steps match TC1, TC2 | 2 | Unsupported | Major | Medium |
| D-06 | caption: sign of shift | 1 | Contradicted | Minor | High |
| D-07 | possible band splitting | 2 | Partially Supported | Major | High |
| D-08 | spin-fluctuation regime | 3 | Unsupported | Minor | Medium |
| E-01 | TC above 100 K | 2 | Supported | none | Medium |
| E-02 | earlier TC above 100 K | 2 | Supported | none | Medium |
| E-03 | early reports: trivial | 1 | Partially Supported | Minor | Medium |
| E-04 | conflicting literature | 1 | Partially Supported | Minor | High |
| E-05 | arcs predicted and observed | 1 | Unsupported | Minor | High |
| E-06 | MnBi2Te4 band merging | 1 | Supported | none | High |
| E-07 | Te cap method works | 1 | Supported | none | High |
| E-08 | ARPES informs topology | 2 | Partially Supported | Minor | Medium |
| E-09 | surface and bulk features, non-trivial | 3 | Partially Supported | Major | Medium |
| E-10 | likely magnetic TI | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wimmer et al., Mn-Rich MnSb2Te4: A Topological Insulator with Magnetic Gap Closing at High | full_text | confirmed |
| C-002 | Levy et al., High Curie temperature ferromagnetic structures of (Sb2Te3)1−x(MnSb2Te4)x wit | full_text | confirmed |
| C-003 | Zhou et al., Topological phase transition in the layered magnetic compound MnSb2Te4: Spin- | full_text | confirmed |
| C-004 | Wilson et al., Do the surface Fermi arcs in Weyl semimetals survive disorder?, Phys. Rev.  | full_text | confirmed |
| C-005 | Slager, Juričić, Roy, Dissolution of topological Fermi arcs in a dirty Weyl semimetal, Phy | full_text | confirmed |
| C-006 | Seah and Dench, Quantitative electron spectroscopy of surfaces: A standard data base for e | abstract | confirmed |
| C-007 | Xi et al., Relationship between Antisite Defects, Magnetism, and Band Topology in MnSb2Te4 | abstract | confirmed |
| C-008 | Huan et al., Magnetism-induced ideal Weyl state in bulk van der Waals crystal MnSb2Te4, Ap | abstract | confirmed |
| C-009 | Chen et al., Intrinsic magnetic topological insulator phases in the Sb doped MnBi2Te4 bulk | full_text | confirmed |
| C-010 | Huan et al., Multiple Magnetic Topological Phases in Bulk van der Waals Crystal MnSb4Te7,  | full_text | confirmed |
| C-011 | Chen et al., Topological Electronic Structure and Its Temperature Evolution in Antiferroma | full_text | confirmed |
| C-012 | XrayDB, tabulated electron binding energies (xraydb Python package; values after Elam, Rav | full_text | confirmed |
| C-013 | Sahoo et al., Impact of Mn-Pn intermixing on magnetic properties of an intrinsic magnetic  | abstract | confirmed |
| C-014 | Forrester et al., Structural and magnetic properties of molecular beam epitaxy (MnSb2Te4)x | full_text | confirmed |
| C-015 | Eremeev et al., Topological Magnetic Materials of the (MnSb2Te4)·(Sb2Te3)n van der Waals C | abstract | confirmed |
| C-016 | Tamanna et al., Transport chirality generated by a tunable tilt of Weyl nodes in a van der | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. 13, 21, 23, 40 and the mean-free-path compilation were read as abstracts only; refs. 15 and 22 were not opened.
- Ref. 28 was read as its arXiv preprint (2311.10891); the body of the published version was not reached, and its abstract says "as high as 100 K".
- The XrayDB values are a secondary tabulation.
- EDC maxima were digitised from the rendered figure; no raw spectra are available.
- Background references were checked for record only.
- Film-thickness, growth-temperature and acquisition details are not given in the paper.
