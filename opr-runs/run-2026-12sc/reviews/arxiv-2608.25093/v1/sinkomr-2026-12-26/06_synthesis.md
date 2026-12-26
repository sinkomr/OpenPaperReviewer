# Review of "Probing bulk superconductivity in centrosymmetric Te-doped PtBi2 single crystals"

| | |
|---|---|
| Paper | arXiv:2608.25093v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports single crystals of PtBi1.96Te0.04 (nominal) with the centrosymmetric P-3m1 structure and bulk superconductivity near 2.4 K, gives critical fields and length scales, and adds point-contact and ARPES data. The bulk superconductivity is well established: zero-field-cooled shielding near 100 %, a field-cooled signal near 75 % and a heat-capacity anomaly of the expected size. The main problems are in the point-contact part: the abstract says contacts reach about 3 K while Fig. 6 reaches 5.2 K, and a contact critical field of 4 T is stated without data. The single termination and the absence of Fermi arcs follow from the centrosymmetric structure, although one ARPES survey map is a weak test of them on its own. "Conventional" pairing and the mechanism of the metal-to-semimetal transition are not tested by these experiments.

**In plain language.** The crystals do superconduct throughout their volume at about 2.4 degrees above absolute zero, and the measurements showing this are convincing. The statements about metal tips pressed onto the crystal are weaker: one number in the paper's summary does not match its own figure, and a magnetic-field value is given with no data behind it.

## 2. What the paper establishes

- A small trigonal cell described by the centrosymmetric model (A-01).
- Full diamagnetic shielding (B-01) and bulk superconductivity with onset near 2.4 K seen in two thermodynamic probes and in resistance (B-03, B-09).
- Normal-state γ and β (B-04), type II behaviour (C-06), WHH-extrapolated Hc2(0) of about 6.3 and 4.7 kOe (C-01), coherence lengths (C-02) and a weak anisotropy near Tc (C-03).
- Contact statistics (D-02), a single contact near 5 K (D-03), and an appropriately cautious reading of the contact spectra as giving no gap information (D-06).
- A clear contrast in band structure with γ-PtBi2 measured under the same conditions, consistent with loss of the folded bands (E-01, E-06).
- A single surface termination and no Fermi arcs, as the centrosymmetric structure requires [C-014] (E-02, E-03). The one ARPES map agrees but would not show this alone: a given γ-PtBi2 sample also shows essentially one termination [C-001, preprint].
- Related literature statements F-02 and F-05, and no earlier single-crystal XRD found by a limited search (G-02).

Methods done well: two field orientations on single crystals; zero-field-cooled, field-cooled, low-field and heat-capacity data on the same crystal; the parent compound measured by ARPES under matched conditions; an explicit allowance for composition uncertainty in γ and β.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Point-contact statements (D-01, D-04)

The abstract gives an enhancement "up to Tc ∼ 3 K". Fig. 6 has seven of 14 contacts above 3.0 K and one at 5.2 K, and the body says the largest is about 5 K. About 3 K is the mean; even without the Co contacts, which the paper says need more statistics, the maximum is 3.5 K. The critical field "up to 4 T" has no data anywhere in the paper; the work cited for comparison states up to 3 T, with plotted points near 2 T or below [C-005, preprint; the published version was not opened]. Resolution: give the mean and range in the abstract; show field sweeps and state the criterion.

## 4. Minor and cosmetic points

- (A-02) "(Bi+Te):Pt ≈ 1.8" is the ICP-OES value from another crystal; EDS on the measured crystal gives 1.67.
- (A-03) Compositions for other x are not shown; x = 0 is listed among deficient samples and also called stoichiometric.
- (A-04, B-02) Tc(x) and the volume fractions of other compositions are in a supplement that is not available.
- (A-05) The estimate against Te inhomogeneity assumes linear Tc(x), but 2 % Te is at the reported structural boundary (2.4 % as quoted in [C-003]).
- (B-01) Fig. 4 at 5 Oe and 1.8 K gives ΔM about 11 % larger than Figs. 2a and 3.
- (B-05, cosmetic) β = 1944r/Θ³ needs J mol⁻¹ K⁻⁴; with mJ it gives 13.5 K.
- (B-06) ΔC/γTc ≈ 2.1 reproduces from Fig. 2b (2.07 ± 0.1 here) but the construction and uncertainty are not given.
- (B-07) "Within the strong coupling limit" is more than a jump ratio shows; it indicates α ≈ 2.1.
- (B-08) γ ratio is 1.7 ± 0.4; the x = 0 data are not shown.
- (C-01, no verdict change) The fit is printed as hc2(T − Tc2), which has the wrong sign; resistive midpoints give 5.1 kOe for H⊥ab.
- (C-04, C-05) Hc1(0) depends on the fit form (about 15 to 28 Oe), so λab may be about 370 to 540 nm; Fig. 5 has points at 1.95 and 2.2 K with no isotherm in Fig. 3.
- (D-05) Two of six Ag contacts read 2.4 K.
- (E-02, E-03, no verdict change) The number of cleaves and the resolution are not given; high-resolution maps with a marked positive control would test both statements directly.
- (E-04) "Excellent quantitative agreement" is a visual overlay after a 0.53 eV shift.
- (E-05) ARPES does not "confirm" that inversion breaking drives the transition. The data are consistent with the calculation the paper cites, where the distortion that controls the transition breaks inversion and translational symmetry [C-002].
- (F-01) A secondary source gives the Te threshold as 2.4 %, not 2 %.
- (F-03, cosmetic) [17] is a tunnelling study, cited with [10] for ARPES nodes.
- (F-04, cosmetic) [39] (preprint) does not mention MoTe2.
- (G-01) No measurement tests whether the superconductivity is "conventional": heat capacity stops at 1.8 K, about 0.78 Tc. Bulk superconductivity is established; its pairing state is open.
- (G-03) Weyl nodes approach the Fermi level only on the noncentrosymmetric side, in a very narrow doping window.

## 6. References

Supporting their use: [9], [18], [36]. In part: [20] (abstract only), [31], [35] (preprint; a correction to the published article was not opened), [13] (abstract only). Not supporting as used: [15] for 4 T, [39] for MoTe2, [17] for an ARPES result. Not read: [3] (publisher returned HTTP 503).

## 7. Methods

Thermodynamic evidence for bulk superconductivity is sound. Zero-temperature extrapolations depend on the model, most for Hc1. Composition and structure were measured on different crystals, and the Te level sits at the structural boundary. Point-contact criteria and field data are missing. The ARPES comparison with the parent is sound for folded bands and weak for null results. No data statement or supplement is available.

## 8. What would settle the open questions

1. Point-contact field sweeps with a stated criterion, and a corrected abstract range (D-01, D-04).
2. XRD and calibrated composition on the thermodynamic crystal; post the supplement (A-02 to A-05).
3. Heat capacity or penetration depth below about 0.3 Tc (G-01, B-06, B-07).
4. Restating the transition mechanism as consistency with DFT (E-05).
5. High-resolution ARPES on both compounds with several cleaves, to show the surface statements directly (E-02, E-03).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: centrosymmetric structure | established |
| B-01: full shielding in the selected crystal | established |
| B-03: bulk superconductivity at about 2.4 K | established |
| C-01: Hc2(0) of 6.3 and 4.7 kOe | established |
| D-01: slight contact enhancement up to about 3 K | established in part |
| E-01: ARPES corroborates centrosymmetry | established |
| E-02: single surface termination | established |
| E-03: absence of Fermi arcs | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | centrosymmetric structure | 1 | Supported | none | Medium |
| A-02 | (Bi+Te):Pt ratio | 1 | Partially Supported | Minor | High |
| A-03 | deficiency across the series | 1 | Cannot Evaluate | Minor | High |
| A-04 | Tc(x) weakly affected | 2 | Cannot Evaluate | Minor | Medium |
| A-05 | Te inhomogeneity not sole cause | 2 | Unsupported | Minor | Medium |
| B-01 | full shielding | 2 | Supported | none | High |
| B-02 | highest volume fraction among compositions | 1 | Cannot Evaluate | Minor | High |
| B-03 | bulk superconductivity at 2.4 K | 2 | Supported | none | High |
| B-04 | γ and β | 1 | Supported | none | High |
| B-05 | Debye temperature formula | 1 | Contradicted | Cosmetic | High |
| B-06 | jump ratio 2.1 | 2 | Partially Supported | Minor | High |
| B-07 | strong-coupling limit | 2 | Partially Supported | Minor | Medium |
| B-08 | doubling of γ | 2 | Partially Supported | Minor | High |
| B-09 | resistive transition | 1 | Supported | none | High |
| C-01 | Hc2(0) values | 1 | Supported | none | Medium |
| C-02 | coherence lengths | 1 | Supported | none | High |
| C-03 | low anisotropy | 1 | Supported | none | High |
| C-04 | Hc1(0) and Tc1 | 2 | Partially Supported | Minor | High |
| C-05 | penetration depth and κ | 2 | Partially Supported | Minor | High |
| C-06 | type II magnetization | 1 | Supported | none | High |
| D-01 | "slight enhancement up to ~3 K" | 2 | Partially Supported | Major | High |
| D-02 | mean contact Tc | 1 | Supported | none | High |
| D-03 | largest contact Tc | 2 | Supported | none | Medium |
| D-04 | critical field up to 4 T | 2 | Unsupported | Major | High |
| D-05 | Cu and Ag tips | 2 | Partially Supported | Minor | High |
| D-06 | thermal regime | 1 | Supported | none | Medium |
| E-01 | ARPES consistent with centrosymmetry | 2 | Supported | none | Medium |
| E-02 | single surface termination | 2 | Supported | none | Medium |
| E-03 | absence of Fermi arcs | 2 | Supported | none | Medium |
| E-04 | excellent quantitative agreement | 2 | Partially Supported | Minor | High |
| E-05 | inversion breaking drives metal-semimetal transition | 3 | Partially Supported | Minor | High |
| E-06 | larger Brillouin zone | 1 | Supported | none | Medium |
| F-01 | 2 % Te restores symmetry | 1 | Partially Supported | Minor | Medium |
| F-02 | no thermodynamic bulk SC in γ-PtBi2 | 2 | Supported | none | Medium |
| F-03 | nodes by ARPES, [10, 17] | 1 | Partially Supported | Cosmetic | High |
| F-04 | point-contact enhancement in MoTe2, [39] | 1 | Partially Supported | Cosmetic | Medium |
| F-05 | Pt1.26Bi2 at 2.4 K | 1 | Supported | none | Medium |
| G-01 | "conventional" superconductivity | 2 | Partially Supported | Minor | High |
| G-02 | first single-crystal XRD | 1 | Supported | none | Low |
| G-03 | Weyl nodes approach EF with Te | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kuibarov et al., Evidence of superconducting Fermi arcs, Nature 626, 294 (2024) | full_text | confirmed |
| C-002 | Palumbo, Cornaglia, Facio, Interplay between inversion and translation symmetries in trigonal PtBi2, Phys. Rev. B 112, 205125 (2025) | full_text | confirmed |
| C-003 | Vocaturo et al., Electronic structure of the surface-superconducting Weyl semimetal PtBi2, Phys. Rev. B 110, 054504 (2024) | full_text | confirmed |
| C-004 | Takaki et al., Enhanced Superconductivity in Close Proximity to Polar-Nonpolar Structural Phase Transition in Se/Te-Substituted PtBi2, J. Phys. Soc. Jpn. 91, 034703 (2022) | abstract | confirmed |
| C-005 | Bashlakov et al., Electron-phonon interaction and point contact enhanced superconductivity in trigonal PtBi2, Low Temp. Phys. 48, 747 (2022) | full_text | confirmed |
| C-006 | Naidyuk, Gloos, Anatomy of point-contact Andreev reflection spectroscopy from the experimental point of view, Low Temp. Phys. 44, 257 (2018) | full_text | confirmed |
| C-007 | Kvitnitskaya et al., Point-contact enhanced superconductivity in trigonal PtBi2: quest for the origin of high-Tc, Supercond. Sci. Technol. 39, 055004 (2026) | full_text | confirmed |
| C-008 | Huang et al., Sizable superconducting gap and anisotropic chiral topological superconductivity in the Weyl semimetal PtBi2 (2025) | full_text | confirmed |
| C-009 | Changdar et al., Topological nodal i-wave superconductivity in PtBi2, Nature 647, 613 (2025) | full_text | confirmed |
| C-010 | Kudo et al., Superconductivity of the Stuffed CdI2-type Pt1+xBi2, J. Phys. Soc. Jpn. 90, 063706 (2021) | abstract | confirmed |
| C-011 | Zabala et al., Enhanced weak superconductivity in trigonal γ-PtBi2, J. Phys.: Condens. Matter 36, 285701 (2024) | abstract | confirmed |
| C-012 | Johnston, Elaboration of the α-model derived from the BCS theory of superconductivity, Supercond. Sci. Technol. 26, 115011 (2013) | full_text | confirmed |
| C-013 | Sheet, Mukhopadhyay, Raychaudhuri, Role of critical current on the point-contact Andreev reflection spectra between a normal metal and a superconductor, Phys. Rev. B 69, 134507 (2004) | full_text | confirmed |
| C-014 | Armitage, Mele, Vishwanath, Weyl and Dirac semimetals in three-dimensional solids, Rev. Mod. Phys. 90, 015001 (2018) | full_text | confirmed |
| C-015 | Xing et al., Topological behavior and Zeeman splitting in trigonal PtBi2-x single crystals, npj Quantum Materials 5, 10 (2020) | metadata | unverified |
| C-016 | Shipunov et al., Polymorphic PtBi2: Growth, structure, and superconducting properties, Phys. Rev. Mater. 4, 124202 (2020) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary material [26] was not available (placeholder URL, no arXiv ancillary files).
- Full texts of [20], [18] and [13] were not opened; [3] was not read.
- Sources read as preprints where a finding rests on them: [9], [15], [31], [35], [36].
- "Full text" for long sources means the text was obtained and the relevant passages were searched and read, not every page.
- No raw data are available. Plot values were read from rendered figures.
