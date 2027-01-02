# Review of "Spin-Split Weyl States, Multiband Anisotropic Magnetotransport, and Intrinsic Spin Hall Effect in Polar Antiferromagnetic GdGaSi"

| | |
|---|---|
| Paper | arXiv:2612.06024v1 |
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

The paper reports GdGaSi single crystals, magnetization and magnetotransport, and DFT calculations, and concludes that GdGaSi is an antiferromagnetic Weyl altermagnet with a large spin Hall response. The measurements show a metallic antiferromagnet with anomalies near 16.1 and 15.4 K, nearly isotropic susceptibility, nonlinear Hall resistivity that changes sign on warming, and angle-dependent magnetoresistance. The altermagnetic and topological statements are predictions for an assumed collinear order that no measurement here tests. Several quantitative results do not check out: the quoted two-band parameters predict a Hall curve of the wrong sign and about 28 times too large, and the plotted spin-resolved Fermi surfaces and densities of states do not obey the relation that defines an altermagnet.

**In plain language.** The authors grew crystals of a magnetic metal, measured how it conducts electricity, and calculated its electronic structure. The basic measurements look sound. The more striking statements come from calculations that the experiments do not test, and some numbers and figures disagree with each other. Those need to be fixed before the conclusions can be relied on.

## 2. What the paper establishes

- Crystals with (00l) orientation and near-stoichiometric composition (A-01).
- AFM1 as the lowest of the magnetic configurations considered, as a calculation (A-08).
- Magnetic anomalies near 16.1 and 15.4 K, nearly isotropic susceptibility, negative Curie-Weiss temperatures with Gd3+-like moments (A-04, A-05, A-06).
- Metallic ρ(T) with a kink at TN and linear behaviour above it (B-01, B-03, B-04).
- MR of about 3 % and 8 % for I ∥ ab, below 0.14 % for I ∥ c, and no negative longitudinal MR (B-05, B-06, B-07).
- Nonlinear Hall resistivity at low temperature and a sign change of the slope near 50 K (C-01, C-02).
- Two-fold AMR for I ∥ ab with out-of-plane rotation, growing on cooling; four corners in the in-plane scan near 12-14 K; a measured two-fold term for I ∥ c (D-01, D-03, D-04, D-06).
- For AFM1 order without spin-orbit coupling, the symmetry argument for a splitting that alternates in sign, borne out on the plotted band paths, with a maximum of order 0.15 eV (E-02, E-03).
- A calculated spin Hall conductivity of a few hundred (ħ/e) S/cm, consistent between text, figure and table, and comparable to IrMn3 (F-05, F-07).
- The GdAlSi background is reported in the literature (G-04), and the platform statement is worded as promise (G-05).

Showing raw antisymmetrized Hall curves, many AMR temperatures and a U = 0 check are useful features of the paper.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The headline identification is a prediction for an untested magnetic order (G-01)
No measurement probes spin splitting, Weyl nodes or spin currents, and none determines the order. AFM1 is the lowest of a few collinear states computed in the earlier study [C-001]; spiral states were not compared. Resonant x-ray scattering finds an incommensurate cycloid in the sister compound GdAlSi [C-008], which the paper does not cite. Resolve with neutron or resonant x-ray diffraction, then spectroscopy.

#### I-2: The quoted two-band parameters do not produce the Hall data (C-03, C-04, C-05)
With ne = 7.64e19, nh = 7.66e19 cm^-3, µe = 13.85, µh = 1.90 cm²/Vs, Eq. 3 gives RH = (nh µh² - ne µe²)/[e(nh µh + ne µe)²] = -6.2e-8 m³/C and ρxy(9 T) = -56 µΩ cm, linear because µB = 0.012. Fig. 4a shows about +2 µΩ cm with a maximum near 6 T. The same values give MR of 0.002 % at 9 T. The mobility ratio and the temperature trends in Fig. 4c,d rest on this fit. Resolve by refitting absolute ρxx and ρxy together and checking that the parameters regenerate the curves.

#### I-3: Spin-resolved outputs do not obey the altermagnetic symmetry (E-04, E-05, E-06)
A compensated altermagnet has spin-up and spin-down surfaces related by a crystal rotation and equally populated [C-009]. In Fig. 2c a red arc surrounds the left and right pockets; Fig. 2d has no corresponding arc at top and bottom. Fig. 8a shows different up and down densities of states. SI 4.1 gives pocket velocities that differ between spins by about 25-30 %, and the main text and SI disagree on velocities and dimensionality. The sign reversal on the band paths (E-03) still holds. Robustness to spin-orbit coupling is shown only for band dispersions, not for spin polarization; with the moments along [010] used there, the fourfold screw that relates the two sets of sheets is broken. Resolve by reporting total and sublattice moments, overlaying rotated channels, and giving spin-projected bands with spin-orbit coupling.

#### I-4: Weyl points, surface states and the spin Hall mechanism are only partly shown (F-02, F-04, F-06)
Nodes are listed without energies or coordinate convention, and under two readings of the coordinates the 80 points are not mapped onto each other by the symmetries expected for [010] moments (reviewer's test). Surface features are not linked to node projections. The spin Hall curvature plots are not tied to Weyl nodes or spin splitting, and no paramagnetic comparison is made.

#### I-5: The angle-dependent data do not carry the reconstruction conclusion (D-05, D-08, G-02)
The change from two-fold to four-fold happens in one geometry at low temperature and in one near TN only; the others stay or return mainly two-fold, as the body text says. No transport calculation links AMR to Fermi pockets, and the paramagnetic and ordered surfaces look alike. For I ∥ c with in-plane rotation a two-fold term persists at 20 K, which tetragonal symmetry forbids (D-06), so setup terms need a control. What stands is that the AMR changes with magnetic order.

## 4. Minor and cosmetic points

- The magnetic space group I4'1m'd describes moments along c, while the spin-orbit calculations use [010] (p. 11); the non-relativistic spin-space analysis is unaffected (E-01).
- With θ measured from c as drawn, the field sweeps (Fig. 3c,d) and the two angle scans (Fig. 6b,e) cannot all hold: H∥I should exceed the in-plane H⊥I value by 11 % at 3 K, 9 T, but the in-plane scan spans 4 %. θ = 0 in the ab plane reconciles them (D-02).
- The high-temperature Hall sign agrees with the earlier polycrystal study, but that study, read as a preprint, found a linear electron-type response at low temperature too, n near 1e21 cm^-3 [C-001]; the difference is not mentioned (C-06).
- Table S1 gives c = 12.279 Å; text and XRD give about 14.2 Å (A-03).
- RRR for I ∥ c is about 1.3, not 2 (B-02).
- No refinement statistics for the polar space group (A-02).
- "Spin reorientations" are inferred from dM/dH peaks only (A-07).
- The thermal-melting reading of the I ∥ c AMR lacks a background subtraction (D-07).
- Paramagnetic degeneracy is attributed to PT symmetry; the crystal has no inversion (E-07).
- The order of the Fermi sheets differs between Fig. 4e and Fig. S8, so the larger pockets cannot be identified as hole-type (E-08).
- The Berry-phase result and the mirror protection of the nodal ring are not shown; diagonal mirrors exchange spins (F-01).
- The tables list forty Weyl pairs, the text says twenty pairs, the conclusions twenty points (F-03).
- The carrier-density benchmark rests on the failed fit (C-07); the CeGaSi and PrGaSi comparison was not checked (C-08).
- Conclusions give "146 eV" for 146 meV (G-03).
- Reference [8] is listed as Pogrebna et al.; the record gives Parfenov et al. [C-004]. [6]/[7], [10]/[28] and [17]/[22] are duplicates; one citation is empty, "[]" (p. 2).
- Several supplementary figure numbers cited in the text do not match their content (pp. 9-10).
- TN = 16.1 K is not compared with 19 K reported earlier.
- No data or code statement.

## 6. References

Read in full (preprints except [39], which is itself a preprint): [24] supports the consistency statement only for the high-temperature sign; [23] and [25] support their uses in part; [8] supports its content but has the wrong author; [39] supports in part; [34], [42] and [18] support their uses. Nakano et al. (not cited) bears on the assumed order. [37], [38] and most background references were not opened.

## 7. Methods

Growth, composition analysis and susceptibility are sound. Transport lacks absolute values and geometry. The Hall fit fails a direct evaluation. AMR covers four geometries but has a doubtful angle zero and no symmetry control. The calculations check U = 0 but give no moments, convergence or Wannier validation. No data or code are deposited.

## 8. What would settle the open questions

Most decisive first.
1. Refit the Hall and MR data and publish absolute values (resolves I-2).
2. Report moments, up/down density of states and overlaid rotated Fermi surfaces from one converged model (I-3).
3. Determine the magnetic structure by diffraction (I-1).
4. Remount for the I ∥ c in-plane scan and decompose each scan into harmonics (I-5).
5. Give Weyl-node energies from a symmetrized model and connect them to surface arcs (I-4).
6. Spin-resolved ARPES, as the paper itself proposes.

Items 1-4 are the smallest set that would address the most consequential findings; there are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: successive transitions, 16.1 and 15.4 K | established |
| A-05: nearly isotropic susceptibility | established |
| B-01: metallic conduction | established |
| C-01: nonlinear, multiband Hall transport | established |
| D-05: two-fold to four-fold across TN | established in part |
| D-08: Fermi-surface reconstruction or anisotropy across TN | established in part |
| E-02: splitting of 146 meV | established |
| E-03: sign reversal of splitting | established |
| E-04: 90°-rotated spin-split sheets | established in part |
| E-06: robust against spin-orbit coupling | established in part |
| F-02: multiple Weyl points near EF | established in part |
| F-04: topological surface states | established in part |
| F-05: spin Hall values | established |
| F-06: origin in Weyl and spin-split states | established in part |
| G-01: GdGaSi as AFM Weyl altermagnet with large spin Hall response | established in part |

For E-02, E-03 and F-05, "established" means established as results of the stated calculation for an assumed magnetic order.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | crystals and composition | 1 | Supported | none | High |
| A-02 | space group | 2 | Partially Supported | Minor | Medium |
| A-03 | lattice parameters | 1 | Contradicted | Minor | High |
| A-04 | two magnetic transitions | 1 | Supported | none | Medium |
| A-05 | near-isotropic susceptibility | 1 | Supported | none | High |
| A-06 | Curie-Weiss parameters | 1 | Supported | none | High |
| A-07 | field-induced reorientations | 2 | Partially Supported | Minor | Medium |
| A-08 | AFM1 ground state | 2 | Supported | none | Medium |
| B-01 | metallic resistivity | 1 | Supported | none | High |
| B-02 | residual resistivity ratio | 1 | Contradicted | Minor | High |
| B-03 | anomaly at TN | 1 | Supported | none | High |
| B-04 | electron-phonon scattering | 1 | Supported | none | Medium |
| B-05 | MR magnitudes, I along ab | 1 | Supported | none | High |
| B-06 | small MR along c | 1 | Supported | none | Medium |
| B-07 | no negative LMR | 1 | Supported | none | High |
| C-01 | nonlinear Hall | 1 | Supported | none | Medium |
| C-02 | Hall sign reversal | 2 | Supported | none | High |
| C-03 | two-band parameters | 2 | Contradicted | Major | High |
| C-04 | electron mobility ratio | 2 | Unsupported | Major | High |
| C-05 | T dependence of fit parameters | 2 | Unsupported | Major | High |
| C-06 | consistency with earlier study | 2 | Partially Supported | Minor | High |
| C-07 | comparison of densities | 2 | Cannot Evaluate | Minor | Medium |
| C-08 | no sign change in relatives | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | I along ab, out-of-plane scan | 1 | Supported | none | High |
| D-02 | angle and field convention | 1 | Contradicted | Minor | Medium |
| D-03 | AMR amplitude grows on cooling | 1 | Supported | none | High |
| D-04 | in-plane scan, I along ab | 2 | Supported | none | Medium |
| D-05 | two-fold to four-fold across TN | 2 | Partially Supported | Major | High |
| D-06 | in-plane scan, I along c | 2 | Supported | none | Medium |
| D-07 | thermal melting of anisotropy | 2 | Unsupported | Minor | Medium |
| D-08 | reconstruction of the Fermi surface | 3 | Partially Supported | Major | High |
| E-01 | magnetic space group | 2 | Contradicted | Minor | High |
| E-02 | splitting of 146 meV | 2 | Supported | none | Medium |
| E-03 | sign reversal of splitting | 2 | Supported | none | High |
| E-04 | rotated Fermi sheets | 2 | Partially Supported | Major | High |
| E-05 | velocities and DOS by spin | 2 | Contradicted | Major | High |
| E-06 | robust against SOC | 2 | Partially Supported | Major | Medium |
| E-07 | paramagnetic degeneracy | 1 | Contradicted | Minor | High |
| E-08 | Fermi-surface pockets and Hall | 2 | Unsupported | Minor | Medium |
| F-01 | nodal ring | 2 | Partially Supported | Minor | Low |
| F-02 | multiple Weyl points | 2 | Partially Supported | Major | Medium |
| F-03 | number of Weyl pairs | 1 | Contradicted | Minor | High |
| F-04 | topological surface states | 2 | Partially Supported | Major | Medium |
| F-05 | spin Hall values | 2 | Supported | none | Medium |
| F-06 | origin in Weyl and spin-split states | 2 | Partially Supported | Major | Medium |
| F-07 | comparison with antiferromagnets | 1 | Supported | none | Medium |
| G-01 | overall establishment | 3 | Partially Supported | Major | High |
| G-02 | DFT supports the reconstruction | 2 | Unsupported | Major | Medium |
| G-03 | units of splitting in conclusions | 1 | Contradicted | Cosmetic | High |
| G-04 | GdAlSi literature | 1 | Supported | none | High |
| G-05 | tunability and platform | 2 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Panda et al., PRM 10, 014205 (2026) | full_text (preprint) | confirmed |
| C-002 | Laha et al., PRB 109, 035120 (2024) | full_text (preprint) | confirmed |
| C-003 | Nag et al., PRB 110, 224436 (2024) | full_text (preprint) | confirmed |
| C-004 | Parfenov et al., JACS 147, 5911 (2025) | full_text (preprint) | confirmed |
| C-005 | Yang et al., arXiv:2610.15726 | full_text | confirmed |
| C-006 | Lyu et al., PRB 102, 085143 (2020) | full_text (preprint) | confirmed |
| C-007 | Zhang et al., Sci. Adv. 2, e1600759 (2016) | full_text (preprint) | confirmed |
| C-008 | Nakano et al., arXiv:2503.14768 | full_text | confirmed |
| C-009 | Šmejkal et al., PRX 12, 031042 (2022) | full_text (preprint) | confirmed |
| C-010 | Gong et al., PRB 109, 024434 (2024) | metadata | unverified |
| C-011 | Swami et al., JMMM 624, 173022 (2025) | metadata | unverified |

## Appendix C: Limits of this review

- Published versions of the sources were not opened; preprints were read.
- [37], [38] and most background references were not opened; their uses are not verified.
- No raw data or calculation inputs were available; the calculations were not rerun.
- Values read from figures carry the stated reading uncertainty; the Fermi-surface comparison in I-3 is a visual comparison of the published panels.
- The Weyl-set symmetry test assumes Cartesian or primitive reciprocal coordinates; the paper does not state which.
- The supplementary information was part of the PDF; no ancillary files were listed.
