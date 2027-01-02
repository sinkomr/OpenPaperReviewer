# Review of "Unusual Dual Flat Bands and two-dimensional Dirac-node Arc State in Kagome Metal Ni3In2S2"

| | |
|---|---|
| Paper | arXiv:2601.18317v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Supplementary Figures 2-14, which the paper relies on, were not available.

## 1. Summary

The paper reports ARPES, STM and DFT on Ni3In2S2: a surface flat band on the S termination said to be protected by weak-topological-insulator physics, a kagome-derived flat band near 100 meV with a 5 meV bandwidth, and a two-dimensional Dirac-node arc on the In termination. The spectroscopic observations largely stand: an S-only peak 30-40 meV below EF seen by ARPES and STS, a weakly dispersive band near 110 meV, and a linear Dirac-like crossing near 0.18 eV at M. The interpretations attached to them do not stand as written. The most important reason concerns topology: the quoted weak indices (111) guarantee no surface state on the (001) face, which is the face measured. The node arc is a segment where a splitting is not resolved, not a demonstrated line of exact nodes, and similar features were reported earlier, by one study as bulk nodal lines and by another as surface states. One ARPES panel also contains an unexplained rectangular region.

**In plain language.** The authors mapped how electrons move on two different cleaved faces of a crystal. One face shows a pile-up of electron states just below the highest filled energy, and two independent instruments see it. The explanation offered, that topology forces this state to exist, does not follow from the numbers quoted. Several other conclusions need data that were not posted.

## 2. What the paper establishes

- A peak in the S-termination spectrum 30-40 meV below EF, absent on the In termination, by ARPES and STS and reproduced in the calculated local density of states (B-01, E-03). The two-probe comparison on two terminations is well designed.
- A weakly dispersive surface-band feature with a width of about 30 meV (B-03).
- A weakly dispersive band at 105-130 meV near the zone centre on both faces, seen at two photon energies (C-01), which in the laser data is flat to within about 10 meV over the window shown (Fig. 2g).
- A linear, unresolved-gap Dirac-like crossing near -0.18 eV at M on the In face, with slope about 2.6 eV angstrom, i.e. about 4e5 m/s (D-01, D-04), and paired features in constant-energy maps (D-08).
- The 100 meV band lies closer to EF than the flat bands reported in FeSn, CoSn and CsTi3Bi5 (C-07). Structure and imported mobility statements are consistent with sources (A-01, F-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Weak-topological-insulator protection does not follow, and the proposed mechanism rests on it (B-05, B-06)

With strong index zero, a face with m_i = nu_i (mod 2) carries 0 or 4 surface Dirac points, none guaranteed [C-002]. The indices are (111) in the primitive cell used by reference 12, so the weak vector points along c and the (001) cleavage face is that face. Independently: surface parities are pi(Gamma) = delta_Gamma delta_T and pi(M) = delta_L delta_F; their product over Gamma and three equivalent M points is the strong index, +1, so pi(Gamma) = pi(M) and no Kramers partner switching is forced. Reference 12 computes four cones on (001) [C-001]: that is the "4" of "0 or 4", allowed but not required. A state can still exist there (termination state, nodal-ring drumhead, or a mirror-Chern-protected state, which z4 = 2 permits), but the paper shows none of these. The "compressed Dirac cone" mechanism (B-06) is a sketch (Fig. 2h) built on the same premise. Resolution: a mirror Chern number and surface connectivity calculation, or removal of "topological".

### 3.2 Major

#### I-2: The "Dirac-node arc" is an unresolved splitting over a segment, with an untested bulk alternative (D-03, D-06, D-07)

- The MDC width 0.04 inverse angstrom times 2.62 eV angstrom is about 105 meV, comparable to the gaps being tracked.
- Gaps in Fig. 3h (about 105 meV at ky = 0.49, 62 meV at 0.55) exceed the separation of EDC maxima in Fig. 3g (about 81 and 38 meV). No fitting procedure is given.
- Along the mirror line Gamma-M, exact degeneracy of spin-split bands over a finite interval is not symmetry-protected (reviewer's group-theory judgement, not checked against a source); Kramers degeneracy is required only at M.
- Reference 12 saw the same parallel lines joining to a node near 0.2 eV and assigned them to bulk nodal lines running along the stacking direction [C-001], which would also show no kz dispersion. Reference 26 instead assigns them to surface states [C-003], and approximate node arcs along Gamma-M are reported in related R-3m compounds [C-007]; neither makes an exact degeneracy protected. The kz data are in an unsupplied figure.

The supported statement is: near M there is a segment of about 0.1-0.2 inverse angstrom along Gamma-M with no resolved gap. Resolution: EDC fits with gap upper limits at laser resolution, the photon-energy map against the bulk calculation, spin-resolved data.

#### I-3: An unexplained rectangular region in the In-termination spectra (B-07)

Fig. 2d,e contain a rectangle (k = -0.8 to -0.25 inverse angstrom, 0 to -0.32 eV) whose background and noise differ from the surroundings, with straight edges. The caption calls panel d an original 34 eV spectrum and does not mention it. It lies on the Gamma-M path where the In face is said to lack the surface flat band, and the In curve of Fig. 4c integrates this path. The STS result does not depend on it. This review draws no conclusion about how the region arose. Resolution: state what it is and show the unmodified spectrum.

![Fig. 2d,e of the paper, cropped, showing the rectangle at upper left of both panels](figures/fig2de_crop.png)

*What to look at: the upper-left rectangle in both panels. From Fig. 2 of Liang et al., arXiv:2601.18317v1; cropped and rescaled from the image embedded in the PDF, no other change.*

#### I-4: Kagome flat band: origin and priority are stronger than the evidence (C-03, C-06)

The kz-integrated calculation (Fig. 1g) shows Ni-3d weight but no separable flat band. Its largest DOS peak is near -0.17 eV, with a smaller one near -0.11 eV, and Figs. 2c,f show no distinct line near Gamma at -0.11 eV. Ordinary band extrema and surface-resonance states are not excluded; the charge-density and orbital figures were not supplied. The "first observation" claim inherits this. Resolution: orbital- and kz-resolved calculation overlaid on photon-energy-dependent data.

#### I-5: Circular dichroism is asserted in the abstract but not shown (D-11)

Only Supplementary Fig. 12. Resolution: supply it, preferably at several photon energies.

## 4. Minor and cosmetic points

- A-02: "newly discovered" is wrong; the structure was determined in 2005 (Cosmetic).
- A-03, A-04: termination evidence is in unsupplied figures.
- B-02: binding energy is about 30 (STS), 40 (ARPES, DFT) and 55-75 meV (laser second derivative).
- B-04, E-01: theory-experiment agreement is qualitative; no overlay.
- B-08: a DOS peak is shown, enhanced correlation is not.
- C-02: the laser image (Fig. 2g) agrees with a very flat feature (within about 10 meV over k of about -0.06 to 0.18 inverse angstrom); the 5 meV value cannot be checked without the unsupplied EDC analysis, a momentum range and an uncertainty.
- C-04, C-05: orbital character and C3 patch not assessable.
- C-08: CoSn also has a dxz/dyz flat band.
- D-02: the 76 meV gap cannot be checked.
- D-05: "exceptionally high" velocity is below Bi2Se3 (5e5) and graphene (1.1e6 m/s).
- D-09, D-12: laser cuts and CD interpretation need EDCs and photon-energy dependence.
- D-10: node arcs are not limited to the three compounds named.
- E-02: QPI is compared with Fermi surfaces by shape; Fig. 4d,e have no q scale, QPI measures scattering vectors [C-014], and no joint or T-matrix density of states is computed.
- F-01: penetration into the bulk is speculation.
- F-02: the hedged link to transport has no data or estimate; reference 26 explains the mobility with compensated bulk carriers [C-003].
- Methods: "3 mol", "2 mol" for gram quantities should be molar ratios.

## 6. References

Reference 12 is quoted correctly for the invariants but does not support protection of a flat band on (001), and it reports the M-point line features with a bulk interpretation. References 26 (mobility; it calls the M-point lines surface states), 33 (surface flat band in Co3Sn2S2) support their use. References 11, 19, 34 support the energy comparison; the orbital contrast is broader than reference 11 shows. References 35 and 36 do not support calling 4e5 m/s exceptionally high. All other reference records checked match (58, a book, not checked); references 38-42 were not deep-dived.

## 7. Methods

Sound: two photon sources including a 1.5 meV laser system, termination-resolved measurement, independent STS. Gaps: supplement absent; processing parameters not stated; an unmarked region in Fig. 2d,e; no uncertainties except vF; QPI without q scale or simulation; topological protection not analysed on the measured face; calculation model and convergence not described; data on request only.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) mirror Chern number and surface-state connectivity on (001) for both terminations.

Then: (2) state what the rectangle in Fig. 2d,e is; (3) post Supplementary Figs. 2-14; (4) EDC fits with gap upper limits along Gamma-M at laser resolution; (5) photon-energy map against bulk nodal-line dispersion; (6) spin-resolved ARPES; (7) flat-band EDC positions with uncertainties and an orbital-resolved overlay; (8) JDOS/T-matrix QPI.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: flat band near EF on S face only | established |
| B-05: protected by weak-TI bulk | contradicted |
| C-01: weakly dispersive band near 100 meV | established |
| C-02: bandwidth about 5 meV | not established (analysis not supplied; laser image consistent) |
| C-03: kagome interference origin | established in part |
| C-06: first observation in 322 family | established in part |
| D-01: gapless linear Dirac crossing at M | established |
| D-03: surface or 2D state | not established |
| D-07: 2D Dirac-node arc | established in part |
| D-11: pronounced circular dichroism | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Structure | 1 | Supported | none | High |
| A-02 | Newly discovered material | 1 | Contradicted | Cosmetic | High |
| A-03 | Termination identification | 2 | Partially Supported | Minor | Medium |
| A-04 | STM step edge | 2 | Cannot Evaluate | Minor | High |
| B-01 | S-only surface flat band | 2 | Supported | none | High |
| B-02 | TSFB binding energy | 2 | Partially Supported | Minor | Medium |
| B-03 | TSFB bandwidth | 2 | Supported | none | Medium |
| B-04 | Calculated TSFB and its extent | 2 | Partially Supported | Minor | Medium |
| B-05 | Weak-TI origin of TSFB | 3 | Contradicted | Critical | High |
| B-06 | Novel flat-band mechanism | 3 | Unsupported | Major | High |
| B-07 | In-terminated spectra of Fig. 2d | 1 | Partially Supported | Major | High |
| B-08 | DOS peak and correlations | 2 | Partially Supported | Minor | High |
| C-01 | Weakly dispersive band near 100 meV | 2 | Supported | none | High |
| C-02 | 5 meV bandwidth | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | Kagome destructive-interference origin | 2 | Partially Supported | Major | Medium |
| C-04 | Orbital character | 2 | Cannot Evaluate | Minor | High |
| C-05 | Triangular C3 spectral patch | 2 | Cannot Evaluate | Minor | High |
| C-06 | First observation in the 322 family | 3 | Partially Supported | Major | Medium |
| C-07 | Closer to EF than other kagome flat bands | 1 | Supported | none | High |
| C-08 | Orbital contrast with CoSn and CsTi3Bi5 | 1 | Partially Supported | Minor | Medium |
| D-01 | Linear gapless Dirac crossing at M on In surface | 2 | Supported | none | High |
| D-02 | S-terminated gap of 76 meV | 2 | Cannot Evaluate | Minor | Medium |
| D-03 | Surface origin from no kz dispersion | 2 | Cannot Evaluate | Major | High |
| D-04 | Fermi velocity value | 2 | Supported | none | Medium |
| D-05 | Velocity exceptionally high | 2 | Contradicted | Minor | High |
| D-06 | Gap evolution and closing point | 2 | Partially Supported | Major | Medium |
| D-07 | 2D Dirac-node arc | 3 | Partially Supported | Major | Medium |
| D-08 | Line pairs in constant-energy maps | 1 | Supported | none | High |
| D-09 | Laser confirmation of gapped-to-gapless | 2 | Partially Supported | Minor | Medium |
| D-10 | Rarity of node arcs | 1 | Contradicted | Minor | High |
| D-11 | Circular dichroism | 2 | Cannot Evaluate | Major | High |
| D-12 | CD implies OAM or spin texture | 2 | Partially Supported | Minor | Medium |
| E-01 | ARPES-DFT agreement | 2 | Partially Supported | Minor | Medium |
| E-02 | QPI matches Fermi surface | 2 | Unsupported | Minor | Medium |
| E-03 | STS, ARPES and DFT agree on the peak | 2 | Supported | none | High |
| F-01 | Surface resonance penetrates and conducts | 2 | Unsupported | Minor | High |
| F-02 | Arc state underlies transport | 3 | Unsupported | Minor | High |
| F-03 | Record mobility imported | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., Endless Dirac nodal lines in kagome-metal Ni3In2S2, npj Comput. Mater. 8, 155 (2022) | full_text | confirmed |
| C-002 | Fu, Kane and Mele, Topological Insulators in Three Dimensions, Phys. Rev. Lett. 98, 106803 (2007) | full_text | confirmed |
| C-003 | Fang et al., Record-high mobility and extreme magnetoresistance on kagome-lattice in compensated semimetal Ni3In2S2, Sci. China Mater. 66, 2032 (2023) | full_text | confirmed |
| C-004 | Weihrich, Anusca and Zabel, Half-Antiperovskites: Structure and Type-Antitype Relations of Shandites M3/2AS (M = Co, Ni; A = In, Sn), Z. Anorg. Allg. Chem. 631, 1527 (2005) | abstract | confirmed |
| C-005 | Xia et al., Observation of a large-gap topological-insulator class with a single Dirac cone on the surface, Nat. Phys. 5, 398 (2009) | full_text | confirmed |
| C-006 | Siegel et al., Many-body interactions in quasi-freestanding graphene, PNAS 108, 11365 (2011) | full_text | confirmed |
| C-007 | Dai et al., Experimental Observation and Spin Texture of Dirac Node Arcs in Tetradymite Topological Metals, Phys. Rev. Lett. 126, 196407 (2021) | full_text | confirmed |
| C-008 | Scholz et al., Reversal of the Circular Dichroism in Angle-Resolved Photoemission from Bi2Te3, Phys. Rev. Lett. 110, 216801 (2013) | full_text | confirmed |
| C-009 | Kang et al., Topological flat bands in frustrated kagome lattice CoSn, Nat. Commun. 11, 4004 (2020) | full_text | confirmed |
| C-010 | Kang et al., Dirac fermions and flat bands in the ideal kagome metal FeSn, Nat. Mater. 19, 163 (2020) | full_text | confirmed |
| C-011 | Yang et al., Observation of flat band, Dirac nodal lines and topological surface states in Kagome superconductor CsTi3Bi5, Nat. Commun. 14, 4089 (2023) | full_text | confirmed |
| C-012 | Ekahana et al., Inhomogeneity in electronic phase and flat band in magnetic kagome metal Co3Sn2S2, Commun. Mater. 6, 235 (2025) | full_text | confirmed |
| C-013 | Huang et al., Discovery and construction of surface kagome electronic states induced by p-d electronic hybridization in Co3Sn2S2, Nat. Commun. 14, 5230 (2023) | abstract | corrected |
| C-014 | Wang and Lee, Quasiparticle scattering interference in high-temperature superconductors, Phys. Rev. B 67, 020511 (2003) | full_text | confirmed |
| C-015 | Damascelli, Hussain and Shen, Angle-resolved photoemission studies of the cuprate superconductors, Rev. Mod. Phys. 75, 473 (2003) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figures 2-14 were not available (no ancillary files; no published version found).
- Published versions of most sources were not opened; preprints were read. C-004 and C-013 abstract only.
- Reference 58 (book) not checked; references 38-42 not deep-dived. Priority statements were searched only briefly.
- Figure values were read by eye from the embedded images (about ±10 meV); the Fig. 2g flat-band positions from intensity-weighted pixel columns (about ±5 meV).
- The symmetry argument in I-2 is the reviewer's judgement and was not checked against a source.
- No raw data were available.
