# Review of "Hidden Order Near the Spin-1/2 Honeycomb Lifshitz Point in Metallic Ce2Zn17"

| | |
|---|---|
| Paper | arXiv:2612.29188v2 |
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

The paper reports that Ce2Zn17 orders at 1.59 K without detectable magnetic Bragg peaks, that the order is an in-plane k = 0 antiferromagnet seen only through its c-axis excitations, and that fitted exchanges place it just beyond the honeycomb Lifshitz point, with a soft ring and an uncontrolled 1/S expansion. The measurements and the crystal-field analysis are strong: the null diffraction result, the doublet with a very small in-plane g factor, the sharp c-axis polarised modes, and the in-plane k = 0 character hold. The main problem is that "antiferromagnetic" is not established. The visible c-axis spectrum is identical for parallel and antiparallel in-plane pseudospins, and the susceptibility cusp used to choose is far larger than an in-plane antiferromagnet with the paper's own g factor can give. The smooth remanence leans against ferromagnetic order without excluding it. The exchange ratio, the RKKY attribution and the strong-fluctuation diagnosis are conditional on one restricted model fitted by linear theory, and two of the ring statements in the abstract are stronger than Sec. V shows.

**In plain language.** The material undergoes a magnetic transition that ordinary neutron diffraction cannot see, and the authors use the material's magnetic ripples to work out what is ordering. The evidence that the magnetic units lie flat in the layers is good. Whether neighbouring units point in opposite or in the same direction is not settled by the data shown, and several conclusions about how close the material is to an instability depend on modelling choices.

## 2. What the paper establishes

- A thermodynamic transition at 1.59 K, strongly suppressed by a field along c and weakly by an in-plane field (A-01, A-02).
- No magnetic Bragg intensity on cooling, with an in-plane moment bound of 0.16 muB (A-03, A-04).
- A well-isolated Kramers doublet with excited levels at 8.6 and 15.1 meV and g along c far larger than in-plane (B-01 to B-04), so that in-plane order carries mainly higher-rank multipoles (B-06).
- Sharp dispersive excitations, shown by polarisation analysis to be c-axis fluctuations (C-01, C-02), implying order in the plane (C-03) with k = 0 the simplest choice (C-06).
- A three-dimensional dispersion with low-symmetry minima and two split branches (D-01, D-02).
- Seven-parameter fits that describe the dispersion and held-out cuts to about 0.1 meV, all with J2/J1 near 0.2 (D-05, D-07, D-10).
- Large zero-point reduction and 1/S shifts within those models (E-01, E-02), reproduced here with an independent code to about 15%; a nearly degenerate c-axis ring (E-03, E-04), also recomputed; agreement of the refined model with soft modes in the tilted plane (E-06, E-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The data do not show that the in-plane order is antiferromagnetic (C-07, C-09, C-10, D-03)

**Spectra.** Rotating the pseudospins of one Ce sublattice by 180 degrees about c changes J_perp to -J_perp on every bond between the two sublattices and leaves J_z and S_zz(Q, omega) unchanged. It turns the in-plane antiferromagnet into an in-plane ferromagnet with exactly the same c-axis spectrum, at harmonic order and beyond. Models A and A' transformed this way give identical mode energies at 200 random wave vectors. The fits pick the antiferromagnet because the other A-B bonds were assumed isotropic. The conclusion that the large splitting requires anisotropy (D-03) rests on the same choice.

**Susceptibility.** Sec. IV says the antiferromagnetic character "rests on the cusp in the in-plane susceptibility". The cusp is about 1.0e-3 emu/mol. With model A and g_perp = 0.055, the in-plane pseudospin response is N_A (g_perp muB)^2 / E = 0.0323 x 0.055^2 / 3.43 = 2.8e-5 emu/mol (E in meV), about 35 times smaller. Even a free doublet at 1.59 K gives 1.8e-4. The excess over the crystal-field calculation below 10 K (2.0e-3 to 3.5e-3) is too large for the same reason (B-05). Something else makes these features, and nothing in the paper says what or which sign of ordering it implies. In the paper's favour, ferromagnetic order would make the in-plane susceptibility diverge at TN and none is seen; with g_perp this small that term is weak, and neither case is calculated.

![In-plane (top) and c-axis (bottom) susceptibility](figures/fig1b_susceptibility.png)

*The cusp in the top panel is the datum used to select antiferromagnetism. From Fig. 1(b) of Chambers et al., arXiv:2612.29188v2; cropped and rescaled.*

**Remanence.** The paper's second argument (Sec. S3.2) is that no net moment appears with the transition. Most of the 0.005 muB/Ce in-plane remanence is indeed present above TN and passes smoothly through it (Fig. S2), which leans against ferromagnetic order. Its size does not: with the paper's own Delta S/S = 0.64-0.87, ferromagnetic order would give 0.004-0.010 muB, so a weak component below TN is not excluded (C-08).

**What survives.** In-plane order with k = 0. Parallel in-plane order may well be physically less likely, but the paper does not show it is excluded. **To resolve:** fit both sign conventions with equal freedom, compute chi_perp(T) for each, and probe the in-plane components directly (NMR or muSR local fields, or large-|Q| diffraction from the rank-5 moment).

#### I-2: Proximity to the Lifshitz point and its RKKY origin depend on the chosen model (D-08, D-09)

J2/J1 = 0.199 sits 19% above 1/6. It comes from linear spin-wave fits whose leading corrections are several times the energies, with anisotropy allowed on one bond. No profile or uncertainty on J2/J1 is shown, although a profile was computed (Sec. VII). The abstract restricts the statement to the XXZ models found and Appendix B states that the corrections limit the reliability of the exchanges, but the statements of proximity in the abstract and conclusion do not carry the second limit. RKKY is not calculated. Its simplest, isotropic-spin form projected on this doublet would give in-plane couplings 1.7e-4 of the c-axis ones, hence Ising order, so the needed exchange must be orbital-dependent and multipolar, which gives no reason for the isotropic pseudospin ansatz. **Established:** within this ansatz J2/J1 is about 0.2, and couplings beyond nearest neighbour are required.

#### I-3: The 1/S breakdown is not yet a diagnostic of the material (E-05)

The calculation itself checks out. The inference that shared breakdown points to a frustration instability rather than to the parameterisation is weaker: all sets share one ansatz, one fitting method and one set of cuts; the fit tends toward the stability limit (Sec. VII); all sit within 2.5-8% in J2 of losing their classical ground state; and their corrected energies at F and q* are about 4 to 18 times the measured ones. **Established:** within this family, linear spin-wave exchanges are unreliable. A method beyond leading order on the same couplings would test the rest.

#### I-4: Two ring statements are stronger than the results (E-08, E-09)

The abstract says soft modes below TN lie on the calculated ring in three geometries. Sec. V says the third, (H,K,0), "cuts no ring" and tests diffuse scattering above TN. Of the two others, one was used to refine model A'. The diffuse lobes reproduce the predicted arrangement, but their radius is 1.22 +- 0.02 (stat) +- 0.04 (sys) times the calculation. **Established:** agreement in one independent soft-mode geometry and one refined one, and a qualitative match of the diffuse pattern.

## 4. Minor and cosmetic points

- **A-05** (Diffraction said inconclusive on a c-axis moment): On the paper's own numbers the reduced c-axis moment would still exceed the diffraction sensitivity.
- **B-05** (Low-temperature basal excess attributed to exchange): The excess is far larger than the doublet can give; the paper only suggests the mechanism, and no conclusion depends on it.
- **C-04** (Linear softening with two velocities): Softening and fading are seen; a gapless linear law is not established by five points per direction.
- **C-05** (Goldstone mode establishes in-plane order): In-plane order stands on the transverse c-axis modes; the mode itself is not shown to be gapless.
- **C-08** (Remanence unrelated to the transition): Holds for the bulk of it; a small component below TN is not excluded.
- **D-04** (Twin fraction 0.71(2)): The value relies on the model intensity ratio; a second Bragg pair disagrees and is set aside.
- **D-06** (Goldstone velocity close to measurement): Model energies at the lowest measured q are about a third below the data.
- **E-10** (Tilted-plane data are in the ordered state): Damped dispersive modes at TN can also come from short-range correlations.
- **F-01** (No spin-1/2 material known beyond the Lifshitz point): A universal negative was not searched exhaustively.
- **F-02** (Néel order survives to 0.20-0.22): Four of the five cited works give about 0.17-0.22; one gives 0.26.
- **F-03** (Route to hidden order in other ions): The route finds direction and wave vector here but not the sign within the cell.
- The arXiv listing abstract and the PDF abstract differ ("antiferromagnetic order", "three independent geometries"); they should be made the same.
- The text cites a susceptibility peak as evidence of TN = 1.59 K; the broad maxima sit near 1.7 K (A-01).

## 6. References

Refs. [2], [6], [8], [9], [10], [11] support their use; [5] supports it with a range starting at 0.17; [7] supports Neel order beyond 1/6 but places its end near 0.26, not 0.20-0.22 (F-02). [40] supports its use; [54], read in abstract only, is confirmed only as the source of the polarisation method. [49], the earlier Ising picture, was read in abstract only, so the level energies and beta attributed to it are unconfirmed. No record mismatch or notice was found on the identifiers looked up.

## 7. Methods

Thermodynamics, the crystal-field analysis (multi-temperature, with tests of background and starting values), the polarisation geometry and the twin-free (H,K,0) plane are sound. The diffraction bound is carefully converted to a moment, though no c-axis bound is printed. The spin-wave exploration uses held-out cuts but a narrow anisotropy ansatz and gives no parameter uncertainties. Beyond linear order only the first correction is available. Data and code are on request, and the 1/S result uses an unreleased development version of Sunny.

## 8. What would settle the open questions

1. Fit parallel and antiparallel in-plane states with the same anisotropy freedom and compare chi_perp(T), including the CEF Van Vleck channel. (Smallest set for I-1, with item 2.)
2. A direct probe of the in-plane or rank-5 moments.
3. A profile of chi-square in J2/J1 with anisotropy on J1 and J2.
4. DMRG, exact diagonalisation or self-consistent magnon calculations for the fitted couplings.
5. Higher-resolution cuts toward (1,1,0), with a gapped fit and the model overlaid.
6. A better-aligned basal susceptibility measurement; thermometry for the 1.6 K data.
7. Public deposit of data, scripts and the Sunny branch.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: No magnetic Bragg intensity | established |
| B-03: Strong g anisotropy hides in-plane moments | established |
| B-06: Order parameter carries higher-rank multipoles | established |
| C-01: Sharp dispersive excitations of the ordered state | established |
| C-03: Pseudospin order lies in the honeycomb plane | established |
| C-06: Ordering wave vector k = 0 | established |
| C-09: Collinear in-plane antiferromagnet at k = 0 | established in part |
| C-10: Spectrum said to place the order as antiferromagnet | established in part |
| D-03: Acoustic-optical splitting implies strong anisotropy | established in part |
| D-08: Material lies just beyond the Lifshitz point | established in part |
| D-09: RKKY supplies the competition | established in part |
| E-02: Leading 1/S shift exceeds the harmonic energy | established |
| E-05: 1/S breakdown read as proximity to a frustration instability | established in part |
| E-08: Diffuse scattering follows the predicted valley | established in part |
| E-09: Soft modes on the ring in three geometries | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Transition at 1.59 K | 1 | Supported | none | High |
| A-02 | Field anisotropy of the transition | 1 | Supported | none | High |
| A-03 | No magnetic Bragg intensity | 2 | Supported | none | High |
| A-04 | Upper bound on the in-plane moment | 2 | Supported | none | Medium |
| A-05 | Diffraction said inconclusive on a c-axis moment | 2 | Unsupported | Minor | Medium |
| B-01 | Crystal-field levels at 8.6 and 15.1 meV | 2 | Supported | none | High |
| B-02 | Ground-doublet wave function | 2 | Supported | none | Medium |
| B-03 | Strong g anisotropy hides in-plane moments | 2 | Supported | none | Medium |
| B-04 | CEF model reproduces the susceptibility | 1 | Supported | none | High |
| B-05 | Low-temperature basal excess attributed to exchange | 2 | Unsupported | Minor | Medium |
| B-06 | Order parameter carries higher-rank multipoles | 2 | Supported | none | Medium |
| C-01 | Sharp dispersive excitations of the ordered state | 1 | Supported | none | High |
| C-02 | Excitations are c-axis magnetic fluctuations | 2 | Supported | none | High |
| C-03 | Pseudospin order lies in the honeycomb plane | 2 | Supported | none | Medium |
| C-04 | Linear softening with two velocities | 2 | Partially Supported | Minor | Medium |
| C-05 | Goldstone mode establishes in-plane order | 2 | Partially Supported | Minor | Medium |
| C-06 | Ordering wave vector k = 0 | 2 | Supported | none | Medium |
| C-07 | Susceptibility cusp selects antiferromagnetic | 2 | Unsupported | Major | Medium |
| C-08 | Small in-plane remanence unrelated to the transition | 2 | Partially Supported | Minor | Medium |
| C-09 | Collinear in-plane antiferromagnet at k = 0 | 2 | Partially Supported | Major | Medium |
| C-10 | Spectrum said to place the order as antiferromagnet | 2 | Partially Supported | Major | High |
| D-01 | Three-dimensional dispersion | 1 | Supported | none | High |
| D-02 | Low-symmetry minima imply further neighbours | 2 | Supported | none | High |
| D-03 | Acoustic-optical splitting implies strong anisotropy | 2 | Partially Supported | Major | Medium |
| D-04 | Twin fraction 0.71(2) | 2 | Partially Supported | Minor | Medium |
| D-05 | Models reproduce the dispersion and held-out cuts | 2 | Supported | none | Medium |
| D-06 | Goldstone velocity close to measurement | 2 | Partially Supported | Minor | Medium |
| D-07 | All found models give J2/J1 near 0.2 | 2 | Supported | none | High |
| D-08 | Material lies just beyond the Lifshitz point | 2 | Partially Supported | Major | Medium |
| D-09 | RKKY supplies the competition | 2 | Partially Supported | Major | Medium |
| D-10 | Vertical bond is ferromagnetic and anisotropic in every fit | 2 | Supported | none | High |
| E-01 | Large zero-point reduction | 2 | Supported | none | High |
| E-02 | Leading 1/S shift exceeds the harmonic energy | 2 | Supported | none | Medium |
| E-03 | Interlayer bonds stabilise in-plane order beyond the 2D point | 2 | Supported | none | High |
| E-04 | Nearly degenerate c-axis ring | 2 | Supported | none | High |
| E-05 | 1/S breakdown read as proximity to a frustration instability | 2 | Partially Supported | Major | Medium |
| E-06 | Refined model reproduces measured minimum heights | 2 | Supported | none | High |
| E-07 | Tilted-plane minima agree with the refined model | 2 | Supported | none | Medium |
| E-08 | Diffuse scattering follows the predicted valley | 2 | Partially Supported | Major | Medium |
| E-09 | Soft modes on the ring in three geometries | 2 | Partially Supported | Major | High |
| E-10 | Tilted-plane data are in the ordered state | 2 | Unsupported | Minor | Medium |
| F-01 | No spin-1/2 material known beyond the Lifshitz point | 2 | Cannot Evaluate | Minor | Low |
| F-02 | Néel order survives to 0.20-0.22 | 1 | Partially Supported | Minor | High |
| F-03 | Route to hidden order in other ions | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mulder et al. 2010, Phys. Rev. B 81, 214419 | full_text | confirmed |
| C-002 | Ganesh et al. 2013, PRL 110, 127203 | full_text | confirmed |
| C-003 | Zhu et al. 2013, PRL 110, 127205 | full_text | confirmed |
| C-004 | Albuquerque et al. 2011, Phys. Rev. B 84, 024406 | full_text | confirmed |
| C-005 | Gong et al. 2013, Phys. Rev. B 88, 165138 | full_text | confirmed |
| C-006 | Bishop et al. 2013, J. Phys.: Condens. Matter 25, 306002 | full_text | confirmed |
| C-007 | Wessler et al. 2020, npj Quantum Mater. 5, 85 | full_text | confirmed |
| C-008 | Hernández et al. 2025, PRL 135, 146701 (read as arXiv:2412.17720v2) | full_text | confirmed |
| C-009 | Sato et al. 1988, J. Phys. Soc. Jpn. 57, 1069 | abstract | confirmed |
| C-010 | Coldea et al. 2002, PRL 88, 137203 | full_text | confirmed |
| C-011 | Moon, Riste, Koehler 1969, Phys. Rev. 181, 920 | abstract | corrected |

## Appendix C: Limits of this review

- No raw data or analysis code was available; no spectrum was refitted. Values from plots were read from rendered crops.
- The independent spin-wave and 1/S code covers models A and A' only; models 1-4, the SCGA maps and the radius extractions were not reproduced. The 15% difference in the 1/S ratios is unexplained.
- [49] read in abstract only. Refs. [47], [48], [50], [52], [53], [58] and most background references were not opened.
- Sources other than [49] and [54] were read as arXiv versions, not the published ones.
- The novelty statement F-01 was not searched exhaustively.
- Not every reference of the paper was opened; the review's own citations are those in Appendix B.
