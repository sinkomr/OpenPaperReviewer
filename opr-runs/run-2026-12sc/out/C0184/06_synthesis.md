# Review of "Unique Charge-density-wave Order and Fluctuation-induced Phonon Softening in the Optimally-doped Trilayer Cuprate Bi2Sr2Ca2Cu3O10+δ"

| | |
|---|---|
| Paper | arXiv:2610.21305v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Cu L3 and O K resonant inelastic x-ray scattering (RIXS) on optimally doped Bi2223. It finds a quasi-elastic charge-order peak near (0.25, 0), low-energy weight around it, and softening of an optical phonon. The peak and the roughly 7 meV softening at Cu L3 are supported by the paper's figures. The central step beyond that, that a coherent order is formed across the three CuO2 layers, is not shown: nothing measured is sensitive to the relation between layers. The fluctuations named in the title are seen by eye in intensity maps but are not part of the fit model, so their shapes and their link to the phonon are not established. An earlier preprint reporting charge order at 0.33 r.l.u. in the same compound [C-001] is not discussed.

**In plain language.** The experiment sees a weak, short-ranged ripple of electric charge in a high-temperature superconductor, repeating about every four lattice spacings. The material has three stacked copper-oxygen sheets, and the paper says the ripple is locked together across all three; the measurements cannot tell. The paper also links a change in one lattice vibration to fluctuations of the ripple, which is plausible from other materials but not demonstrated here.

## 2. What the paper establishes

- The crystal superconducts sharply at 110 K (A-01).
- A broad quasi-elastic peak near |H| = 0.25 appears at Cu L3 (B-01) and O K (B-03), so the charge modulation shows on both Cu and O (B-06). It coexists with superconductivity (E-05), and one maximum is resolved at each edge (C-01).
- At Cu L3 the fitted phonon at H = -0.29 lies about 7 meV lower at 30 K than at 300 K (D-01), much less than reported for Bi2212 (D-02) [C-002], with its 30 K minimum at 0.29 rather than 0.25 (D-05).
- The cited layer dopings and Bi2212 doping trend are reported accurately (C-06, C-07), and the persistence of 0.25 is a fair difficulty for pure nesting (C-08).

Energy-resolved detection at two resonances is a strength: it separates quasi-elastic weight from the phonon, and the two edges support each other on the existence of the peak.

## 3. Main problems

### 3.1 Critical

#### I-1: Coherence across the trilayer is not measured (C-03, C-04)

The data are in-plane scans at fixed scattering angle. They have no layer selectivity and no dependence on the out-of-plane momentum. One in-plane peak with a length of about four lattice spacings does not show that the layers order together. The paper itself notes that in Bi2212 the wavevector settles at 0.25 at optimal doping and above [C-003]; the outer planes of Bi2223 are overdoped [C-009, C-010], so order in those planes alone would give the same result. The paper argues that an inner-plane order alone would have a longer correlation length; by analogy with the Bi2212 doping trend [C-003] this counts somewhat against an inner-plane-only origin (C-05), but the short length fits outer planes alone as well as locked layers. The authors could reply that an independently ordered inner plane should appear at its own, larger wavevector; no detection limit is given for such a peak, and an inner plane with no order would leave one wavevector without any coherence. The plasmon gap cited shows interlayer hopping [C-011], not a locking of charge order.

This would be resolved by a layer-selective or L-resolved measurement. Without one, the supportable statement is: a single in-plane peak is resolved.

### 3.2 Major

#### I-2: "Unique, not layer-dependent" goes beyond a non-detection (C-02)

The observed peak has a half width of about 0.045 r.l.u. A second component within about 0.07 r.l.u. would not be resolved, and no limit is given for a weaker one elsewhere. A preprint reports resonant scattering on Bi2223 with a broad peak at 0.33 ± 0.02, assigned to the inner plane [C-001]. The present energy-resolved profile shows no bump there, which counts in the paper's favour, but the difference needs to be stated and quantified.

#### I-3: The fluctuations are not extracted (D-03, D-04, D-11, D-06)

Neither spectral fit has a component for the fluctuations; the Cu L3 fit has only a smooth background for a weak continuum (Supplement II, III). No energy, velocity, width or weight of the fluctuations is given. "Steep linear" at Cu L3 and "almost vertical" at O K are readings of colour maps taken with different resolution, momentum range and phonon coupling. Without a dispersion, the crossing with the phonon at 0.29 cannot be located. Low-energy weight near the peak is visible, so the narrower statement is that excess weight consistent with fluctuations is present.

This would be resolved by momentum distribution curves or a fit with a continuum at both edges.

#### I-4: The origin of the softening is not isolated (D-07)

The difference between 300 K and 30 K is largest (7 meV) at 0.29 but is 5-6 meV elsewhere from 0.23 to 0.31, within errors of about ±2.5 meV, so it does not single out one crossing, and the 300 K dispersion already dips near 0.3 (Fig. 2e). The coupling picture is established in Bi2212 and Bi2201 [C-002, C-004], but a study of La2-xSrxCuO4 describes a similar Cu L3 pattern as charge-order softening with little or no direct fluctuation excitation [C-007]. At O K the fitted energy is lowest at 0.25-0.26, but the energies all fall on a 2 meV grid, in peaks about 37 meV wide, with one peak standing for all phonon branches.

This would be resolved by a coupled phonon-continuum fit compared with a plain softening, with errors and a second low-energy mode.

#### I-5: Phonon intensity contrast between the edges (D-08, D-10)

The Cu L3 phonon intensity is never plotted against momentum, so no enhancement beyond the normal growth of the coupling with momentum is shown, and there is nothing to set against the O K curve. The O K curve peaks at 0.27, within a 30-70 meV window that includes other weight.

#### I-6: Edge dependence is not shown to be universal (E-03)

Two material families, one of them with the unquantified contrast above, do not make a universal feature. In Bi2201 the O K anomaly near the charge-order wavevector belongs largely to a different phonon branch [C-004].

## 4. Minor and cosmetic points

- A-02: fitted elastic lines are 34-38 meV wide at O K (stated resolution 22 meV) and about 43 meV at Cu L3 (32 meV). No elastic reference is shown.
- B-02: ξ = 13.7 Å has no uncertainty; refits give 13.6-17 Å, with 30-50% error on the width.
- B-04: the O K width, and so the 0.1 Å agreement, is set by the background choice; the data do not fix it.
- B-05: "static" means within the width of the quasi-elastic line, roughly ±20 meV.
- B-07: the 300 K elastic profile is not shown; the 300 K phonon still dips by about 6 meV.
- E-01: the paper calls the detailed nature of the charge order in this compound unexplored. Smit, Bluschke et al. posted a preprint in June 2025 reporting short-range charge order in Bi2223 near 0.33 r.l.u. from Cu L3 resonant scattering and tr-ARPES [C-001]. An energy-resolved study is still new, but the earlier value needs to be cited and reconciled.
- C-05: the expectation of a longer length for an inner-plane order rests on analogy with Bi2212 [C-003].
- D-09: the O K minimum rests on a single-peak fit with energies on an unexplained 2 meV grid.
- E-02: the ranking "highest Tc with identified charge order" has no survey behind it, and could not be evaluated.
- E-04: the distance from a quantum critical point is a conjecture from one doping.
- Fig. 2(e): 30 K energies of 72-95 meV below |H| = 0.18 look like fit failures and should be flagged.
- No data or code statement; Ref. [23] keeps a URL placeholder.

## 6. References

The deep-dives found the cited values and trends largely as reported: the 22 meV softening in Bi2212 [C-002], saturation of the wavevector at 0.25 [C-003], layer dopings [C-009, C-010], and LSCO behaviour [C-007, C-012]. Three support the use only in part: the underdoped Bi2212 study grouped with near-optimal doping [C-005], the LSCO intensity statement, true for the stretching mode [C-006], and the plasmon study for interlayer locking [C-011]. All were read as preprints, not in the published versions.

## 7. Methods

Sample characterization and energy-resolved detection are sound. The gaps are: no uncertainties or background details for the momentum profiles; a fit model with no component for the excitations under discussion; line widths above the stated resolution; no layer or L sensitivity; and no data statement.

## 8. What would settle the open questions

1. A layer-selective or L-resolved measurement (resolves I-1, the only Critical finding).
2. Spectral fits including a fluctuation continuum and a second low-energy phonon, at both edges, with tables and errors.
3. A higher-statistics quasi-elastic profile over |H| = 0.2-0.4, with a stated limit at 0.33, and the 300 K profile.
4. Cu L3 phonon intensity against momentum with the expected sin²(πH) trend.
5. An elastic reference spectrum at each edge.
6. Discussion of the 0.33 r.l.u. report.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Cu L3 charge-order peak at 0.25 | established |
| B-03: O K charge-order peak at 0.25 | established |
| C-01: only one wavevector observed | established |
| C-02: order unique, not layer-dependent | established in part |
| C-03: coherent order across the trilayers | not established |
| D-03: fluctuations resolved | established in part |
| D-11: profiles differ between edges | established in part |
| D-07: phonon anomaly driven by the fluctuations | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample Tc | 1 | Supported | none | High |
| A-02 | Stated energy resolution | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Cu L3 CDW peak | 2 | Supported | none | High |
| B-02 | Cu L3 correlation length | 2 | Partially Supported | Minor | High |
| B-03 | O K CDW peak | 2 | Supported | none | Medium |
| B-04 | Agreement of correlation lengths | 2 | Unsupported | Minor | High |
| B-05 | Static order down to 24 K | 2 | Partially Supported | Minor | High |
| B-06 | Cu and O orbitals | 1 | Supported | none | High |
| B-07 | 300 K behaviour | 2 | Partially Supported | Minor | Medium |
| C-01 | Single observed wavevector | 2 | Supported | none | Medium |
| C-02 | Order not layer-dependent | 3 | Partially Supported | Major | Medium |
| C-03 | Coherence across the trilayer | 3 | Unsupported | Critical | High |
| C-04 | Interlayer locking mechanism | 3 | Unsupported | Major | Medium |
| C-05 | Argument from correlation length | 2 | Partially Supported | Minor | Medium |
| C-06 | Layer doping | 1 | Supported | none | High |
| C-07 | Saturation of q in Bi2212 | 1 | Supported | none | High |
| C-08 | Challenge to nesting | 2 | Supported | none | Medium |
| D-01 | Size of the softening | 2 | Supported | none | High |
| D-02 | Comparison with Bi2212 | 1 | Supported | none | High |
| D-03 | Fluctuations resolved | 2 | Partially Supported | Major | Medium |
| D-04 | Different shapes at the two edges | 2 | Unsupported | Major | Medium |
| D-05 | Cu L3 minimum position | 2 | Supported | none | Medium |
| D-06 | Minimum at the intersection | 2 | Unsupported | Major | High |
| D-07 | Anomaly driven by fluctuations | 2 | Partially Supported | Major | Medium |
| D-08 | Cu L3 intensity enhancement | 2 | Unsupported | Major | High |
| D-09 | O K minimum near qCDW | 2 | Partially Supported | Minor | Medium |
| D-10 | O K phonon intensity | 2 | Partially Supported | Major | Medium |
| D-11 | Profiles differ between edges | 2 | Partially Supported | Major | Medium |
| E-01 | Bi2223 charge order unexplored | 2 | Partially Supported | Minor | Medium |
| E-02 | Highest Tc with identified CDW | 2 | Cannot Evaluate | Minor | Low |
| E-03 | Edge dependence universal | 3 | Unsupported | Major | Medium |
| E-04 | Distance from a QCP | 3 | Unsupported | Minor | Medium |
| E-05 | Coexistence in a trilayer | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Smit et al., arXiv:2506.01448 | full_text | confirmed |
| C-002 | W. S. Lee et al., doi:10.1038/s41567-020-0993-7 | full_text | confirmed |
| C-003 | H. Lu et al., doi:10.1103/PhysRevB.106.155109 | full_text | confirmed |
| C-004 | J. Li et al., doi:10.1073/pnas.2001755117 | full_text | confirmed |
| C-005 | L. Chaix et al., doi:10.1038/nphys4157 | full_text | confirmed |
| C-006 | C. C. Tam et al., arXiv:2508.08885 | full_text | confirmed |
| C-007 | J. Q. Lin et al., doi:10.1103/PhysRevLett.124.207005 | full_text | confirmed |
| C-008 | H. Y. Huang et al., arXiv:2602.11011 | full_text | confirmed |
| C-009 | S. Ideta et al., doi:10.1103/PhysRevLett.104.227001 | full_text | confirmed |
| C-010 | S.-i. Ideta et al., doi:10.1038/s41467-025-64492-x | full_text | confirmed |
| C-011 | S. Nakata et al., doi:10.1103/PhysRevB.111.165141 | full_text | confirmed |
| C-012 | H. Y. Huang et al., doi:10.1103/PhysRevX.11.041038 | full_text | confirmed |

## Appendix C: Limits of this review

- Raw data are not available; refits use points digitized from the figures and are unweighted. They test sensitivity and are not a reanalysis of the spectra.
- All outside sources were read as arXiv versions, in the parts relevant here; published versions were not opened.
- The text of the Author Correction to Lee et al. could not be retrieved.
- References [12] and [31] were not record-checked; [22], [23] and [34]-[37] were not looked up.
- The claim about the highest Tc with identified charge order (E-02) was not settled.
- No search can show that no other earlier work on Bi2223 charge order exists.
