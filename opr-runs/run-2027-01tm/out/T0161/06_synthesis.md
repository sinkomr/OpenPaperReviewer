# Review of "Nonunitary triplet superconductivity in the Z2 topological metal SrPd2As2"

| | |
|---|---|
| Paper | arXiv:2605.24536v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports µSR on a polycrystalline SrPd2As2 sample with electronic-structure, phonon and symmetry analysis. The two measured results stand: the superfluid density is flat at low temperature, and the zero-field relaxation rate rises below T_c by an amount well above its errors, which is the usual signature of broken time-reversal symmetry. The two steps from these data to the title do not stand. The phonon mechanism is not excluded: the paper's own T_c formula gives the measured value at µ* = 0.18, inside the range it quotes, and the Eliashberg gap map has no convergence information. The nonunitary triplet state is a symmetry-allowed candidate, not a demonstrated one: its gap is never computed on the material's Fermi surface, and the reported dirty-limit character of SrPd2As2 crystals is not addressed. Separately, the field-dependence analysis does not match the stated H_c2, and a literature value of the heat-capacity jump is misreported.

**In plain language.** The experiment finds that SrPd2As2 becomes a superconductor with no obvious holes in its energy gap, and that tiny magnetic fields appear at the same time, which is unusual. The paper then argues for a particular exotic kind of electron pairing. That argument is a reasonable idea, but the calculations shown do not establish it or rule out the ordinary explanation.

## 2. What the paper establishes

- The sample has the expected ThCr2Si2-type structure (A-01), and the calculated bands with spin-orbit coupling show separated band sectors and surface states crossing E_F (A-03, A-06).
- Below T_c ≈ 0.94 K the zero-field relaxation rate rises by about 0.004 µs⁻¹, equivalent to about 0.005 mT, against flat normal-state points (B-01, B-04). Read in the usual way, this is broken time-reversal symmetry (B-02). It rests on one technique and one powder batch.
- A vortex state forms (C-01), and the superfluid density saturates at low temperature, visible already in the raw 5 mT relaxation rate (C-04). The Uemura ratio places the compound well in the conventional range (C-08).
- Phonons are stable and the calculated coupling λ = 0.65 agrees with an independent value (D-01).
- The symmetry analysis is sound where it is textbook: the irreducible representations, the Ginzburg-Landau minima, the nonunitarity of the chosen d-vector, its two point nodes on a sphere, and the disfavouring of the chiral singlet (E-01, E-03, E-05, E-06, E-07).

## 3. Main problems

### 3.1 Critical

#### I-1: A conventional phonon mechanism is not ruled out (D-02, D-03, D-04)

The quoted T_c = 1.27 K comes from the Allen-Dynes McMillan formula at µ* = 0.16. The same formula and inputs give 1.11 K at µ* = 0.17 and 0.95 K at µ* = 0.18 (2.47 to 0.69 K over the paper's range 0.10–0.20), so the difference from 0.94 K carries no information about the mechanism; the appendix itself calls the value "slightly higher". The nodal gap of Fig. 4 spans 0–0.6 meV, up to 2Δ/k_BT_c ≈ 11 for a λ = 0.65 calculation, with no fine grids, smearing, cutoff or convergence test. A disagreement between such a map and the data questions the calculation before it questions phonons. **To resolve:** converged Δ(k) with settings, T_c from the same solution, and its dependence on µ*.

#### I-2: The triplet state is allowed, not shown (E-08, E-09, E-10, E-11)

The Ginzburg-Landau analysis lists which states symmetry permits; with β1–β3 and A, B unknown it cannot select one, and no pairing calculation is made (E-10). The node-avoidance argument holds for the continuum d-vector along the k_z axis, where Fig. 1(e) shows no band crossing E_F, but a lattice-periodic form is not evaluated, and small pockets surround the axis where the gap is nearly zero (E-08). No superfluid density is computed for the proposed state. Its gap, sqrt(A²k_z² + B²k_⊥²) − |Ak_z| on the lower branch, is anisotropic on a sphere for any A/B, and for A ≠ 0 its point nodes are quadratic, with a density of states linear in energy. In the reviewer's fits to points read from Fig. 3(c) on a spherical surface, reduced χ² is about 0.3 for A/B ≤ 0.3 but 1.6 for A = B (the paper's illustrative choice), against 0.09 for an isotropic gap. So the state can be compatible with the data for some parameters; that it is indistinguishable from isotropic on the real Fermi surface needs a calculation (E-09). Single crystals of SrPd2As2 are reported in the dirty limit (mean free path 11.6 nm, ξ(0) = 69 nm) [C-001], while this powder has the same T_c; unconventional states are usually sensitive to such disorder, and the paper does not discuss it (E-10). What survives is that the data as analysed do not exclude the state (E-11). **To resolve:** λ⁻²(T) for a lattice form of the d-vector on the DFT sheets, fitted to the data, plus disorder measurements on this batch.

#### I-3: "Clean platform" and topological-superconductor outlook (F-01, F-02)

No disorder measure is given for the powder, and the only published one for the compound says dirty limit [C-001]; a platform for bulk triplet pairing also presupposes I-2 (F-02). The topological criteria the paper's route relies on are formulated for time-reversal-invariant pairing [C-012, C-013], while the proposed state breaks that symmetry; no invariant or surface spectrum of the superconducting state is computed (F-01). The compound remains worth testing because its normal state is reported to be topological.

### 3.2 Major

#### I-4: The vortex-lattice analysis does not use the stated H_c2 (C-02)

Eq. 4 with H_c2 = 70 mT and λ = 321 nm does not reproduce the drawn curves in Fig. 3(b) (0.28 against 0.14 µs⁻¹ at 30 mT). The curves fit with H_c2 ≈ 42 mT at 0.07–0.6 K (reviewer's least-squares fit to points read from the figure; λ ratios from these fits reproduce Fig. 3(c)). The stated condition H/H_c2 ≤ 0.25 is broken at 20 and 30 mT and does not match the source, whose bound is a lower one [C-009]. Bulk H_c2 from [30] is roughly 14 mT at 0.8 K, yet 20 and 30 mT signals persist there, and σ_sc vanishes near 0.95 K at every field. This changes λ (about 360 nm with 70 mT) and may change the shape of λ⁻²(T). **To resolve:** the H_c2(T) used, refits, and H_c2 measured on this powder.

#### I-5: A single isotropic gap is not discriminated (C-03)

The "anisotropic s-wave" alternative has nodes. The reviewer's fits to points read from Fig. 3(c) give reduced χ² ≈ 0.1 for gap minimum/maximum anywhere from 1 down to about 0.5. "Fully gapped" stands; "isotropic" does not follow. **To resolve:** fit the anisotropy as a free parameter.

## 4. Minor and cosmetic points

- [30] gives the measured ΔC_e/γ_nT_c = 0.77(5), α = 1.30(4); the quoted 1.03(8) is its α-model value for α = 1.50, which fits the critical field [C-001]. The reduction from BCS is larger than the paper states, which leaves its argument from a reduced jump standing (C-09).
- In Fig. 1(f) the surface branch well separated from bulk states stays about 0.05 eV or more above E_F, and the branches reaching E_F lie in the bulk continuum, so no isolated surface state crossing E_F is shown (A-07).
- p. 3 names Sr-4p, Pd-4d, Pd-4p as the main states at E_F; Fig. 1(c) shows As-4p and Pd-4d, with Sr-4p smallest (A-02).
- The third Fermi sheet is small pockets at the zone faces, not an open or necked sheet (A-05).
- The Z2 index is stated without Wilson loops or parities (A-04).
- The LF run shows the fields are static or slow, not that they are intrinsic (B-03). PCA re-analyses the same spectra and cannot identify the cause (B-06).
- Δ(0) and λ_eff(0) carry fit errors only (C-05, C-06); powder averaging is not shown to explain the larger λ (C-07).
- [30] concluded conventional s-wave pairing, which the introduction does not convey (C-10).
- The loop-current criterion of [73] is misworded (E-02).
- d × d* should read 2iAk_z(Bk_x, Bk_y, −Ak_z) (E-04).
- Refs. [3] and [75] are the same article; "see SM" points to nothing supplied; TF temperatures in the Methods (up to 0.8 K) differ from those plotted; m* = 1.44 m_e assumes a band mass of m_e without saying so; σ_nm ≈ 0.14 µs⁻¹ is about twice σ_KT ≈ 0.073 µs⁻¹ without comment.

## 6. References

Reference [30] supports H_c2 = 70 mT, κ and T_c, but not the quoted jump and not a hint of unconventional pairing. Brandt [56] gives the formula but not the stated validity range. [73] supports the exclusion of loop currents only in part. [20], [29], [51], [72] support their use; [3] supports the framework. [7] reports the effect, but the quoted mT values were not found printed. [21] and [39] were read as abstracts only; the CaPd2As2 field value could not be checked. [39], cited only for electronic structure, also reports λ = 0.66 and T_c = 2.05 K for this compound and calls that acceptable agreement with experiment. All 76 references with DOI links match their records; [28] carries a correction (background).

## 7. Methods

ZF-µSR detection is sound (flat normal-state baseline, onset at T_c); fixed parameters are not stated. The TF chain shows clear raw low-temperature saturation but has an unresolved H_c2 and a narrow model set. Characterization is structural only, with no bulk superconducting or disorder measurement of this batch. The phonon spectrum and λ are sound; the gap solution lacks convergence information. The symmetry analysis is correct as a classification and stops short of a quantitative test. No data-availability statement is given.

## 8. What would settle the open questions

1. Superfluid density of a lattice E_u d-vector on the DFT sheets, fitted to Fig. 3(c). *(smallest set)*
2. Converged Eliashberg gap and T_c(µ*), with inputs. *(smallest set)*
3. Heat capacity, resistivity (mean free path) and H_c2(T) on the µSR batch. *(smallest set)*
4. Refit of σ_sc(H, T) with H_c2(T) stated, and a free-anisotropy gap fit.
5. A second batch or clean single crystals for ZF-µSR; a second probe of broken time-reversal symmetry such as polar Kerr.
6. Parity products for the Z2 index; a surface Fermi contour; a BdG invariant for the proposed state.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: Z2 topological metal, index (1; 111) | not established |
| A-06: surface states cross E_F (calculation) | established |
| B-01: spontaneous fields below T_c | established |
| B-02: time-reversal symmetry broken | established |
| C-04: fully gapped | established |
| D-02: phonon pairing insufficient because T_c is overestimated | not established |
| D-03: Eliashberg theory predicts a nodal gap | not established |
| D-04: phonon mechanism ruled out | not established |
| E-08: nodes where there are no electronic states | established in part |
| E-09: isotropic-like thermodynamic response | established in part |
| E-10: nonunitary triplet state stabilized | not established |
| E-11: consistent with nonunitary triplet pairing | established in part |
| F-01: topological superconductivity candidate | established in part |
| F-02: clean platform for triplet pairing | not established |

"Not established" for A-04 means the evidence is not shown (verdict Cannot Evaluate), not that it is doubted.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase identification | 1 | Supported | none | High |
| A-02 | Orbital character | 1 | Contradicted | Minor | High |
| A-03 | SOC gap between band sectors | 1 | Supported | none | Medium |
| A-04 | Z2 index | 2 | Cannot Evaluate | Minor | Medium |
| A-05 | Fermi-sheet shape | 1 | Partially Supported | Minor | Medium |
| A-06 | Surface states at E_F | 1 | Supported | none | Medium |
| A-07 | Isolated surface states at E_F | 2 | Contradicted | Minor | Medium |
| B-01 | Rise of λ_ZF | 2 | Supported | none | High |
| B-02 | TRS breaking | 3 | Supported | none | Medium |
| B-03 | LF decoupling argument | 2 | Unsupported | Minor | High |
| B-04 | Spontaneous field size | 1 | Supported | none | High |
| B-05 | Comparison of field values | 1 | Supported | none | Medium |
| B-06 | PCA evidence | 2 | Partially Supported | Minor | Medium |
| C-01 | Vortex state | 1 | Supported | none | High |
| C-02 | Validity of the Brandt analysis | 1 | Contradicted | Major | Medium |
| C-03 | Isotropic model preferred | 2 | Partially Supported | Major | Medium |
| C-04 | Fully gapped state | 1 | Supported | none | Medium |
| C-05 | Gap value | 2 | Partially Supported | Minor | Medium |
| C-06 | Penetration depth | 2 | Partially Supported | Minor | Medium |
| C-07 | Polycrystal explanation | 1 | Unsupported | Minor | Medium |
| C-08 | Uemura classification | 1 | Supported | none | Medium |
| C-09 | Heat-capacity jump from [30] | 1 | Contradicted | Minor | High |
| C-10 | Prior work on SrPd2As2 | 1 | Partially Supported | Minor | High |
| D-01 | Phonons and coupling | 1 | Supported | none | Medium |
| D-02 | T_c overestimate | 3 | Unsupported | Critical | High |
| D-03 | Nodal gap from Eliashberg | 3 | Unsupported | Critical | Medium |
| D-04 | Phonon mechanism ruled out | 3 | Unsupported | Critical | High |
| E-01 | Symmetry classification | 1 | Supported | none | Medium |
| E-02 | Loop supercurrent excluded | 1 | Partially Supported | Minor | Medium |
| E-03 | GL minima | 1 | Supported | none | High |
| E-04 | Expression for d × d* | 1 | Contradicted | Cosmetic | High |
| E-05 | State is nonunitary | 1 | Supported | none | High |
| E-06 | Only two point nodes | 1 | Supported | none | High |
| E-07 | Singlet state excluded | 1 | Supported | none | Medium |
| E-08 | Nodes avoid the Fermi surface | 2 | Partially Supported | Major | Medium |
| E-09 | Isotropic-like response | 3 | Partially Supported | Major | Medium |
| E-10 | Triplet state stabilized | 3 | Unsupported | Critical | High |
| E-11 | Consistency with triplet pairing | 3 | Partially Supported | Major | Medium |
| F-01 | Topological superconductivity candidate | 3 | Partially Supported | Major | Medium |
| F-02 | Clean platform | 3 | Unsupported | Critical | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | V. K. Anand, H. Kim, M. A. Tanatar, R. Prozorov, D. C. Johnston, Superconducting and normal-state properties of APd2As2 (A = Ca, Sr, Ba) single crystals, Phys. Rev. B 87, 224510 (2013) | full_text | confirmed |
| C-002 | P. K. Biswas et al., Evidence for superconductivity with broken time-reversal symmetry in locally noncentrosymmetric SrPtAs, Phys. Rev. B 87, 180503 (2013) | full_text | confirmed |
| C-003 | S. K. Ghosh, J. F. Annett, J. Quintanilla, Time-reversal symmetry breaking in superconductors through loop supercurrent order, New J. Phys. 23, 083018 (2021) | full_text | confirmed |
| C-004 | V. K. Anand et al., Time-reversal symmetry breaking and s-wave superconductivity in CaPd2Ge2: A µSR study, Phys. Rev. B 108, 224519 (2023) | full_text | confirmed |
| C-005 | T. Tula et al., Machine learning approach to muon spectroscopy analysis, J. Phys.: Condens. Matter 33, 194002 (2021) | full_text | confirmed |
| C-006 | V. K. Anand, H. Kim, M. A. Tanatar, R. Prozorov, D. C. Johnston, Superconductivity and physical properties of CaPd2Ge2 single crystals, J. Phys.: Condens. Matter 26, 405702 (2014) | full_text | confirmed |
| C-007 | E. Karaca et al., Theoretical investigation of superconductivity in SrPd2Ge2, SrPd2As2, and CaPd2As2, Phys. Rev. B 93, 054506 (2016) | abstract | confirmed |
| C-008 | Aarti et al., Time-reversal symmetry breaking in the s-wave superconductor CaPd2As2 probed by µSR, Phys. Rev. B 110, 144506 (2024) | abstract | unverified |
| C-009 | E. H. Brandt, Properties of the ideal Ginzburg-Landau vortex lattice, Phys. Rev. B 68, 054506 (2003) | full_text | confirmed |
| C-010 | S. K. Ghosh, M. Smidman, T. Shang, J. F. Annett, A. D. Hillier, J. Quintanilla, H. Yuan, Recent progress on superconductors with time-reversal symmetry breaking, J. Phys.: Condens. Matter 33, 033001 (2021) | full_text | confirmed |
| C-011 | E. R. Margine, F. Giustino, Anisotropic Migdal-Eliashberg theory using Wannier functions, Phys. Rev. B 87, 024505 (2013) | full_text | confirmed |
| C-012 | L. Fu, E. Berg, Odd-parity topological superconductors: theory and application to CuxBi2Se3, Phys. Rev. Lett. 105, 097001 (2010) | abstract | confirmed |
| C-013 | T. H. Hsieh, L. Fu, Majorana fermions and exotic surface Andreev bound states in topological superconductors: application to CuxBi2Se3, Phys. Rev. Lett. 108, 107005 (2012) | abstract | confirmed |
| C-014 | R. Prozorov, R. W. Giannetta, Magnetic penetration depth in unconventional superconductors, Supercond. Sci. Technol. 19, R41 (2006) | full_text | confirmed |

## Appendix C: Limits of this review

- [21] and [39] read as abstracts only (publisher refused access; repository copies unreachable). The CaPd2As2 field value in B-05 is unchecked; La7Rh3 [15] was not opened.
- All other sources were read as arXiv versions, not as published.
- A source on the disorder sensitivity of Sr2RuO4 was searched for and no open copy was found; the disorder argument rests on [30] and on the review [3].
- Numbers read from figures carry the reading uncertainties given in the extraction. The reviewer's fits use those read points, not the authors' data; reduced χ² values assume an error of 0.043 per point.
- The gap-model comparison for the triplet state uses a spherical surface for a few values of A/B, not the DFT Fermi surface.
- No raw data, input files or code were available. DFT, phonon and Eliashberg calculations were not rerun.
- The intake question was not asked: the run was automated.
