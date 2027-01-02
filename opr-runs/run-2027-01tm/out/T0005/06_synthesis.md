# Review of "Strain-induced non-trivial band topology and large magnetoresistance in epitaxial SrTaO3 thin films"

| | |
|---|---|
| Paper | arXiv:2611.30681v1 |
| Notices on the paper | none found (arXiv abstract page, 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a 19 nm SrTaO3 film on SrTiO3 with large magnetoresistance (MR), high mobility and a nonlinear Hall effect, and uses DFT to argue that epitaxial strain makes SrTaO3 a topological nodal-line semimetal. The measurements on the sample and most DFT energies and bands are sound as reported. The central inference is not established. The film was grown at 1e-7 mbar on SrTiO3, conditions under which the substrate itself can become a high-mobility conductor, and no control excludes this. The paper's own reference [57] found that the large residual-resistivity ratio of SrTaO3 on SrTiO3 disappears on an insulating substrate. Three further problems are internal: the plotted two-band parameters predict 1.3 to 2.5 times the measured MR between 2 and 10 K; the reported Berry curvature is forbidden by the symmetry of the proposed crystal; and the paper's own calculation gives the same tilt pattern for bulk SrTaO3, against the claim that the phase is absent in bulk.

**In plain language.** The authors see unusual electrical behaviour in a very thin oxide layer and say it comes from an exotic electronic state in that layer. The material underneath the layer can produce the same behaviour, and this was not ruled out. Some of the supporting numbers and calculations also do not agree with each other or with basic symmetry rules.

## 2. What the paper establishes

- An epitaxial, c-oriented perovskite film consistent with coherent strain and c near 4.02 A (A-02, A-03, A-04).
- The sample as a whole is metallic from 300 K to 2 K (B-01), reaches about 2000% MR at 7 T with the stated maximum near 6 K (C-02), and violates conventional Kohler scaling at high field (C-04). It also shows a field-induced upturn and re-entrance in rho(T) (B-05, measurement), carriers of mobility near 1e4 cm2/Vs (C-06) and a nonlinear Hall response (C-03).
- Within the stated DFT, a0a0c+ is the lowest-energy tilt under 2.6% compression (D-01), the computed bands are degenerate along X-M (D-02), and electron and hole surfaces cross the Fermi level (D-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The transport is not shown to come from the SrTaO3 film (E-03, C-01, C-03, C-06, B-02, B-05)

SrTiO3 under reducing growth conditions can conduct with mobility above 1e4 cm2/Vs through hundreds of micrometres (Herranz et al., 750 C and 1e-6 mbar [C-003]; extending this to 620 C and 1e-7 mbar is an inference, consistent with the vacuum-annealing estimate in [57] [C-001]). The 2 K sheet resistance here, 0.105 Ohm per square, would need only about 1.2e17 cm^-3 carriers in an assumed 0.5 mm substrate at that mobility (calculation). Reference [57] reports for SrTaO3 on SrTiO3 a residual-resistivity ratio near 10,000, but on insulating GdScO3 a nearly temperature-independent resistivity near 1e-4 Ohm cm, and concludes that film, interface and SrTiO3 conduct in parallel [C-001]. SrTaO3 on insulating LSAT has mobility below 1 cm2/Vs and MR of a few per cent [C-002]; a later preprint also needs the interface and substrate channels [C-009]. Those studies differ from this one in growth pressure, temperature or substrate, so they are not a control of this sample; they show that the film-only reading cannot be assumed. The authors can point to the small Hall angle (0.019 at 7 T), which one electron channel in reduced SrTiO3 would not give; that does not place the current in the film, since [57] and [C-009] reach compensation with a hole-like interface gas. The paper measured no strain series either, so no strain effect on transport is shown. **What would resolve it:** the same growth on LSAT or GdScO3, and a bare SrTiO3 substrate put through the same cycle.

#### I-2: The topological conclusions do not follow (E-01, E-02, E-04)

Large mobility and non-saturating MR occur in trivial conductors and do not indicate topology. No probe of band topology was used. In the paper's own calculation neither nodal line crosses the Fermi level, and no transport is computed from the bands. **What would resolve it:** quantum oscillations with phase analysis or ARPES on a film whose conduction is isolated, and transport calculated from the DFT bands.

#### I-3: The reported Berry curvature is forbidden by symmetry (D-03)

P4/mbm has inversion, and the metal is non-magnetic. With both symmetries the Berry curvature vanishes everywhere [C-004]; a mirror also requires Omega_x = Omega_y = 0 for an isolated band on the kz = 0 plane. Fig. 6 shows Omega_y up to about 6e9 A^2 along X-M, where the bands are degenerate and Eq. (7) divides by a near-zero gap. The peaks are most likely numerical (inference). **What would resolve it:** a symmetrised Wannier model, a degenerate-subspace treatment, and a Berry phase on a loop around the line.

#### I-4: "Inaccessible in the bulk" conflicts with the paper's own calculation (E-05)

Fig. 5(b) and Sec. III.4 give a0a0c+ as the most stable structure of unstrained SrTaO3 (theta about 8 degrees, by a few meV). That is the same symmetry on which the nodal line rests. **What would resolve it:** the bulk band structure, and an experimental bulk structure. The authors can reply that bulk is reported cubic and that bulk tilts are within about 4 meV, so that only strain selects this one firmly (Sec. III.4). That supports a statement about stability, not that the phase cannot be reached in bulk; no experimental bulk structure is cited ([48] is titled as a theoretical study).

### 3.2 Major

#### I-5: The two-band parameters do not reproduce the data (C-07, C-08, C-10)

With Eqs. (5)-(6) and the values of Fig. 4(d, e):

| 7 T | 2 K | 4 K | 6 K | 10 K |
|---|---|---|---|---|
| MR from parameters (%) | 4600 | 4300 | 3200 | 2300 |
| MR measured, Fig. 3(a) (%) | 1870 | about 2060 | 2170 | 1700 |

At 2 K the predicted rho_yx is 5.9 nOhm m against about 0.8 (4 K: 4.0; from 6 K up it agrees within about 30%), and even the drawn fit of Fig. 4(b) lies about 35% below the data at 7 T. The parameters therefore give no MR maximum at 6 K, which the text attributes to compensation, and the Discussion's rejection of compensation contradicts Secs. III.2 and III.3. **What would resolve it:** a parameter table and model curves for rho_xx and rho_yx.

#### I-6: Multiple-Fermi-surface reading of the Kohler violation (C-05)

Kohler's rule is also broken by a temperature-dependent carrier density [C-007], which the paper's Fig. 4(d) itself shows.

#### I-7: Nodal-line energies (D-04)

The quoted 0.25 eV above and 0.1 eV below are only the closest approach, the values at X. In Fig. 5(d) the lines run over about 1 eV, out to about -1.0 and +1.2 eV at M.

## 4. Minor and cosmetic points

- Composition, Ta valence and octahedral rotation are not measured (A-01).
- a = 4.007 A for bulk SrTaO3 appears to be a DFT value (A-05).
- The quoted T^3 fit gives 1.8 uOhm cm at 50 K against 2.8 measured (B-03); the exponent does not identify interband phonon scattering (B-04).
- Eq. (2) needs alpha stated and independent inputs (B-06).
- The MR exponent does not indicate compensation (C-09).
- The tentative Fermi-surface reconstruction is not shown: a temperature-dependent exponent fed back from the same data is no evidence for it (B-07; hedged, and not carried into the abstract or conclusion).
- Reference [47], cited for protection of the P4/mbm nodal line, does not discuss nodal lines in the preprint read (D-02).
- Presentation (methods Topics 1, 3): duplicated growth paragraph; "Figs. S3" for S2; "Fig. 2(f)" and "2(e)" for panels (e) and (d); units of dMR/dB and d rho/dT.

## 6. References

[57] supports the c value it is cited for, but its transport result, which bears directly on the paper, is not mentioned. [47] does not support the nodal-line sentence. [46] supports the semi-Dirac statement for I4/mcm only. [82] implies the opposite of the Berry-curvature reading. [72] offers another cause of Kohler violation. [63] supports its comparison use. [48] could not be read. Okuma et al. [C-002] is relevant work that is not cited.

## 7. Methods

Growth and XRD establish epitaxy; composition, valence and rotation are missing. Substrate conduction is untested. The two-band fit does not reproduce the data. One film, few uncertainties. DFT energies and bands are adequately described; the Berry-curvature step is not sound. No data or code statement.

## 8. What would settle the open questions

1. (Smallest set for the Critical findings) Transport of the same film on LSAT or GdScO3 and of a bare, identically processed SrTiO3 substrate.
2. (Same set) Symmetry-consistent topological diagnostics and the bulk band structure.
3. Parameter table and fit curves for both tensor components.
4. Composition, valence, half-order reflections.
5. Quantum oscillations or ARPES on an isolated film.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: the metallic character reemerges (dρxx /dT > 0) | established in part |
| C-01: The film exhibits a large non-saturating quasi-quadratic magnetoresistance (MR) | established in part |
| C-03: a nonlinear Hall effect characteristic of two-band transport | established in part |
| C-06: Semiclassical two-band analysis yields carrier densities and mobilities of the order ∼… | established in part |
| D-02: the non-symmorphic symmetry ensures the presence of topological nodal lines | established |
| D-03: yielding finite Berry curvature in the vicinity of the Fermi level. | contradicted |
| E-01: The observed large mobility and unsaturated MR, indicates the presence of a… | not established |
| E-02: The coexistence of topological nodal-lines with trivial electron and hole pockets in… | not established |
| E-03: epitaxial strain of ∼2.6% imposed by the SrTiO3 (001) substrate significantly modifies… | not established |
| E-04: These findings establish that epitaxial strain drives SrTaO3 into a nontrivial topological… | not established |
| E-05: a phase inaccessible in the bulk counterpart. | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | we fabricated strained tetragonal SrTaO3 thin films on (001)-oriented SrTiO3 substrates | 1 | Partially Supported | Minor | Medium |
| A-02 | HR-XRD measurements on SrTaO3 thin films confirmed a highly oriented growth of… | 1 | Supported | none | High |
| A-03 | Reciprocal space mapping (RSM) around the (103) reflection indicates that the film… | 1 | Supported | none | Medium |
| A-04 | the estimated out-of-plane lattice parameter is ∼4.02 Å, which is consistent with… | 1 | Supported | none | High |
| A-05 | Bulk SrTaO3 crystallizes in a cubic perovskite structure with a lattice constant… | 1 | Unsupported | Minor | Medium |
| B-01 | SrTaO3 thin film, which remains metallic over the entire temperature range from… | 1 | Supported | none | High |
| B-02 | The observed high RRR indicates the excellent metallicity and high crystallinity of… | 2 | Unsupported | Major | High |
| B-03 | The fitting yields A = 1.25 × 10−5 µΩ · cm ·… | 1 | Partially Supported | Minor | Medium |
| B-04 | suggesting that the ρxx (T, 0) is governed by interband electron–phonon scattering… | 2 | Unsupported | Minor | Medium |
| B-05 | the metallic character reemerges (dρxx /dT > 0) | 2 | Partially Supported | Major | High |
| B-06 | The simulated curves capture the reentrant characteristics observed in the experimental data | 1 | Partially Supported | Minor | High |
| B-07 | the observed reentrant behavior may originate from a Fermi-surface reconstruction at low… | 3 | Unsupported | Minor | High |
| C-01 | The film exhibits a large non-saturating quasi-quadratic magnetoresistance (MR) | 2 | Partially Supported | Major | High |
| C-02 | attains to a maximum value of ∼ 2.17 × 103 % at… | 1 | Supported | none | High |
| C-03 | a nonlinear Hall effect characteristic of two-band transport | 2 | Partially Supported | Major | Medium |
| C-04 | in the present case, a clear violation of Kohler’s scaling law is… | 1 | Supported | none | Medium |
| C-05 | indicating the presence of multiple scattering times originating from the multiple FSs… | 2 | Unsupported | Major | High |
| C-06 | Semiclassical two-band analysis yields carrier densities and mobilities of the order ∼… | 2 | Partially Supported | Major | High |
| C-07 | The fits show good agreement with the experimental data, as illustrated in… | 1 | Contradicted | Major | High |
| C-08 | reaches nearly perfect compensation at 6 K (ne /nh ≈ 1.003), which… | 2 | Contradicted | Major | High |
| C-09 | This quasi-quadratic behavior points to the presence of nearly compensated electron and… | 2 | Unsupported | Minor | High |
| C-10 | This suggests that charge carrier compensation is not the underlying mechanism responsible… | 2 | Unsupported | Major | High |
| D-01 | With compressive strain, a0 a0 c+ ground state remains robust forming an… | 1 | Supported | none | Medium |
| D-02 | the non-symmorphic symmetry ensures the presence of topological nodal lines | 2 | Supported | none | Medium |
| D-03 | yielding finite Berry curvature in the vicinity of the Fermi level. | 3 | Contradicted | Critical | High |
| D-04 | These two nodal loops are located approximately 0.25 eV above and 0.1… | 2 | Partially Supported | Major | High |
| D-05 | Besides the nodal line, trivial electron and hole pockets exist near the… | 1 | Supported | none | Medium |
| E-01 | The observed large mobility and unsaturated MR, indicates the presence of a… | 3 | Unsupported | Critical | High |
| E-02 | The coexistence of topological nodal-lines with trivial electron and hole pockets in… | 3 | Unsupported | Critical | High |
| E-03 | epitaxial strain of ∼2.6% imposed by the SrTiO3 (001) substrate significantly modifies… | 2 | Unsupported | Critical | High |
| E-04 | These findings establish that epitaxial strain drives SrTaO3 into a nontrivial topological… | 3 | Unsupported | Critical | High |
| E-05 | a phase inaccessible in the bulk counterpart. | 3 | Contradicted | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. Zhang et al., Design and realization of Ohmic and Schottky interfaces for oxide electronics, Small Science 2, 2100087 (2021) | full_text | confirmed |
| C-002 | H. Okuma, Y. Katayama, F. Kadowaki, Y. Tokumoto, K. Ueno, Large Rashba spin-orbit coupling in metallic SrTaO3 thin films, Applied Physics Express 17, 093001 (2024) | full_text | confirmed |
| C-003 | G. Herranz et al., High mobility in LaAlO3/SrTiO3 heterostructures: origin, dimensionality, and perspectives, Physical Review Letters 98, 216803 (2007) | full_text | confirmed |
| C-004 | D. Xiao, M.-C. Chang, Q. Niu, Berry phase effects on electronic properties, Reviews of Modern Physics 82, 1959 (2010) | full_text | confirmed |
| C-005 | V. Rosendal et al., Octahedral distortions in SrNbO3: Unraveling the structure-property relation, Physical Review Materials 7, 075002 (2023) | full_text | confirmed |
| C-006 | N. Mohanta et al., Semi-Dirac and Weyl fermions in transition metal oxides, Physical Review B 104, 235121 (2021) | full_text | confirmed |
| C-007 | J. Xu et al., Extended Kohler's rule of magnetoresistance, Physical Review X 11, 041029 (2021) | full_text | confirmed |
| C-008 | Y. L. Wang et al., Origin of the turn-on temperature behavior in WTe2, Physical Review B 92, 180402 (2015) | full_text | confirmed |
| C-009 | Y. K. Arafath, S. Mohan, P. N. Santhosh, P. K. Muduli, Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3/SrTiO3 heterointerface, arXiv (2026) | full_text | confirmed |
| C-010 | Z. Ali, I. Khan, I. Ahmad, M. S. Khan, S. J. Asadabadi, Theoretical studies of the paramagnetic perovskites MTaO3 (M = Ca, Sr and Ba), Materials Chemistry and Physics 162, 308 (2015) | metadata | unverified |

## Appendix C: Limits of this review

- The Hall angle is small (0.019 at 7 T); no quantitative parallel-channel model of these data was built, so where the current flows remains open.
- Ref. [48] not read (publisher refused; no open copy found; one arXiv search timed out).
- [57], [47], [46], [82], [63], [72] and Herranz et al. were read as arXiv versions; published versions not opened. Arafath et al. is a preprint.
- Raw data, fit code and DFT inputs are not available; values read from plots carry reading error (about +/-0.01e4 cm2/Vs in mobility, +/-0.05 eV in band energies).
- The paper's other references were not checked.
- Nothing here is a measurement of the authors' sample; the substrate-conduction explanation is a hypothesis that the proposed controls can falsify: if the film on an insulating substrate shows the same rho(T), MR and mobility, it is wrong.
