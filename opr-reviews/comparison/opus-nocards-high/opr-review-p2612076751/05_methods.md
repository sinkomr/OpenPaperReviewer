# Phase 5: Methods deep-dive

## Topic 1: Samples and their characterization

**What the paper does.** Bi-flux growth, EDS composition Dy:Pt:Sb = 31.3:35:33.7, Laue orientation, an optical image of mm-sized crystals (Sec. II.A; Fig. S1). Transport contacts on crystals with a (001) surface; optics on a polished face.

**What standard practice requires.** For a half-Heusler whose band order depends on the lattice parameter at the 1% level [C-007], a measured lattice parameter (powder or single-crystal XRD) and a check for flux inclusions; EDS with uncertainties; dimensions of transport bars; a statement of how many crystals were measured and which measurement used which crystal.

**Assessment.** Gap. The composition is Pt-rich by about 2 at.% (no uncertainty), which in half-Heuslers often means antisite or vacancy defects that set the carrier density; no lattice parameter is reported, although the calculations are run at a DFT-optimized one; bar dimensions (needed for the geometric factor and for demagnetization in the AMR) are not given; the number of crystals is not stated.

**Claims affected.** A-01, F-06, G-03, D-03, C-04.

**What would close it.** XRD lattice parameter; EDS uncertainties and a check for residual Bi; bar dimensions; a table of which crystal was used for which measurement.

## Topic 2: Magnetization, Curie-Weiss analysis and heat capacity

**What the paper does.** chi(T) at 0.1 T with a Curie-Weiss fit (Fig. 1(b)), M(B) to 7 T at 2-8 K (Fig. 1(c)), C(T) in fields to 5 T (Fig. 1(d)).

**What standard practice requires.** Fit range and uncertainties for mu_eff and theta_P; comparison with the correct free-ion values (10.65 muB, gJ J = 10 muB) [C-010]; a phonon background (nonmagnetic analogue) before a Schottky attribution; demagnetization correction where M is large.

**Assessment.** Gap. The plotted Curie-Weiss line gives mu_eff of about 9.7 muB and theta_P of about -12 K, not the quoted 10.41 muB and -14 K (A-03); the free-ion value is misquoted as 10.48 muB (A-04); the high-field moment is compared with the wrong quantity (A-06). The lambda anomaly and its field suppression are clean (A-02, A-07, A-09). The Schottky attribution has no phonon subtraction and no CEF fit (A-08).

**Claims affected.** A-03, A-04, A-06, A-08.

**What would close it.** The fit range and fitted values with uncertainties; a CEF fit to C_mag with a phonon background from LuPtSb or YPtSb.

## Topic 3: Magnetotransport processing and internal consistency

**What the paper does.** Four-probe ac resistivity; MR symmetrized and Hall antisymmetrized in field (Sec. II.A); rho(T) in fields (Fig. 2(a)), TMR and LMR isotherms (Fig. 2(b),(c)), rho_xy (Fig. 2(d)); sigma_xy conversion and fits (SI S3).

**What standard practice requires.** Consistent data across panels that show the same quantity; stated geometric factors; for an AMR rotation, a statement on whether the odd-in-B part was removed.

**Assessment.** Gap. Symmetrization is stated, which is good practice. But rho(T) in fields and the MR isotherms disagree: at 100 K and 8-9 T the rho(T) curves imply about +11% MR against +0.4-1% in the isotherm, and at 50 K about -3% against -12.5% (B-03). The sigma_xy curves at 30 and 50 K in Fig. S3 are a factor of about 3.5 and 13 below those computed from Fig. 2 (C-06). Whether rho(theta) was symmetrized is not stated; the 2 K, 9 T curve shows a dip at 180 degrees not present at 0 degrees (D-04), which would be an odd-in-B contribution.

**Claims affected.** B-03, B-04, C-06, D-04.

**What would close it.** Replotting both views from the same data files; stating the bar geometry; symmetrized rho(theta) = [rho(theta) + rho(theta + 180)]/2.

## Topic 4: Multiband Hall analysis

**What the paper does.** sigma_xy(B) fitted with two-band (4-50 K) and three-band (2 K) Drude models (SI S3, Fig. S3); carriers of order 10^18 cm^-3 and mobilities of order 10^3 cm^2 V^-1 s^-1 (Sec. III.D).

**What standard practice requires.** Joint fits of sigma_xx(B) and sigma_xy(B), or at least the constraint sigma_xx(0) = e sum(n_i mu_i); parameter uncertainties; a model-selection criterion; in a magnetic compound, an anomalous term R_s M tested [C-012].

**Assessment.** Gap. The fitted carriers give sigma_xx(0) 1.7-2.2 times the measured value at 4-50 K and 6.7 times at 2 K (C-05); no uncertainties; the switch from two to three bands at 2 K is justified by fit quality only and then interpreted as Fermi-surface reconstruction (C-07); an anomalous Hall term, large in sister Dy compounds [C-013], [C-014], is not considered, and M(B) at 2-8 K has the shape needed to produce the low-field sign change (C-03). The order-of-magnitude carrier density and mobility are robust: they follow from the single-band high-field slope too (C-04).

**Claims affected.** C-03, C-05, C-06, C-07, G-01, G-02.

**What would close it.** A joint sigma_xx/sigma_xy fit with R_s M included, using the measured M(B), with uncertainties and an information criterion for the number of bands.

## Topic 5: Angular magnetoresistance: geometry, symmetry and fitting

**What the paper does.** rho(theta) at 2 and 4 K, 2-9 T, I || [010] and B in the (010) plane (Fig. 3; Fig. S4); fits with C2 and C4 terms with free phases (Eq. 2); a second geometry in Fig. S5 not analysed.

**What standard practice requires.** For cubic Td symmetry with this geometry, no second-order (two-fold) term is allowed in the paramagnetic state [C-011]; so the two-fold term needs an identified source (misalignment, shape and demagnetization, strain, domains). Fits should report phases, uncertainties and a test with higher harmonics.

**Assessment.** Gap. The data are clear and plentiful, and the four-fold component and its sign change at 2 K are well resolved. But the two-fold term, present above TN, is interpreted without any symmetry discussion (D-03, D-08, F-08); the abstract's statement that both components change sign is contradicted by Fig. S4(c) (D-05); the phases are free and unreported, so the sign of the amplitudes is not defined; at 2 K above 5 T the two-harmonic fit misses sharp features (D-04); the Fig. 3 caption names the wrong rotation plane (D-01).

**Claims affected.** D-01, D-03, D-04, D-05, D-08, F-08, G-02.

**What would close it.** A symmetry analysis of the allowed harmonics; the AMR of a second bar of different shape, or a demagnetization estimate; fits with fixed phases and C6, C8 terms, with uncertainties.

## Topic 6: Infrared spectroscopy, Kramers-Kronig analysis and Drude-Lorentz fits

**What the paper does.** Reflectivity 130-18000 cm^-1 with an in situ gold reference (Sec. II.A); KK analysis with Tanner's routines; Drude-Lorentz fit with one Drude term, two phonons and four Lorentz oscillators (Fig. 4(b) inset); omega_p, omega_p^scr, gamma and sigma_dc versus T (Fig. 5).

**What standard practice requires.** A description of the low- and high-frequency extrapolations used for KK [C-001]; identification of quantities that lie outside the measured window; fit uncertainties.

**Assessment.** Mostly sound, with a gap in extrapolation. The in situ gold overcoating is good practice; Eq. 3 recomputes correctly from the plotted omega_p and gamma, and optical and transport sigma_dc agree within 10% below 50 K (E-04). Gaps: the extrapolations are not described, although gamma (155-262 cm^-1) lies close to the lower edge of the window, so the Drude parameters lean on the extrapolation; the 2.4 eV "gap" in Fig. S6 lies beyond the measured range and is not marked as extrapolated (E-10); only omega_p^scr has error bars. The comparison with GdPtBi misstates the magnitude (E-06).

**Claims affected.** E-04, E-05, E-06, E-10.

**What would close it.** The extrapolation procedure; Fig. S6 with measured and extrapolated parts distinguished; uncertainties on omega_p and gamma from the fit.

## Topic 7: Interpretation of the optical data against Dirac/Weyl expectations

**What the paper does.** Argues from the absence of linear sigma_1 and of T^2 Drude-weight scaling that DyPtSb lacks three-fold crossings and Dirac carriers (Sec. III.D).

**What standard practice requires.** Before using the intrinsic laws, check the regime: linear sigma_1 requires mu near the node [C-001]; the T^3 carrier law applies for T > T_F [C-002]; check what the cited experiment reports [C-009].

**Assessment.** Gap. With about 10^18 cm^-3 carriers and a large Drude weight, neither signature is expected even for a material with crossings away from EF; the TaAs citation reports a T^2 law for the scattering rate, not the spectral weight (E-08, E-09). The observations themselves are correctly described (E-07). The paper does say that "Dirac-like contributions cannot be excluded", which is the right hedge, but the abstract and Sec. V drop it.

**Claims affected.** E-08, E-09, F-10, G-03.

**What would close it.** An estimate of T_F and mu from the carrier density and the calculated bands; a calculated interband sigma_1 for the DFT bands.

## Topic 8: Band-structure calculations

**What the paper does.** VASP, GGA and MBJGGA, GGA+U with Ueff = 8 eV, SOC, equilibrium (optimized) and 1% compressed lattice parameters, NM and FM states, magnetization along three directions (Sec. II.B; Figs. 6-8, S7).

**What standard practice requires.** The lattice parameter used and its comparison with experiment; for half-Heuslers, MBJ results at the experimental lattice constant [C-007]; the treatment of the 4f shell in the "nonmagnetic" calculation; a Ueff dependence when a conclusion relies on 4f positions; for comparisons with transport, a transport calculation or at least a symmetry mapping.

**Assessment.** Gap. Calculating several functionals and lattice parameters is a strength; the sensitivity is shown honestly. But the lattice parameter is not given and none was measured; the MBJ gap changes ninefold for 1% (F-03), so the headline "narrow-gap semiconductor" rests on an unstated number (F-06); the 4f treatment in the NM calculation is not stated; the Ueff statement is unsupported (F-09); the calculations are FM, not AFM, and no transport is calculated (F-08). The announced Sec. S6 on Fermi surfaces is missing from the SI.

**Claims affected.** F-02, F-06, F-08, F-09, G-03, G-04.

**What would close it.** Lattice parameter used and measured; MBJ at the experimental value; DOS for two smaller Ueff values; the missing Fermi-surface section.

## Topic 9: Uncertainty, replication and availability

**What the paper does.** Single values without uncertainties for nearly all quantities; error bars only on omega_p^scr; no data or code statement; one crystal per measurement as far as can be told; SI included in the PDF, with one announced section missing.

**What standard practice requires.** Uncertainties on fitted and derived quantities; the number of samples; data availability (P-1 to P-4, P-20).

**Assessment.** Gap. This affects all quantitative claims but changes none of the verdicts on its own: the main findings are qualitative, and the quantitative inconsistencies found in this review are larger than any plausible uncertainty.

**Claims affected.** All quantitative claims; none changes verdict.

**What would close it.** A data and code availability statement; uncertainties; the number of crystals.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability statement | departs | Topic 9 |
| P-2 | Code or reproducible analysis | departs | Topics 4, 5, 8, 9 |
| P-3 | Uncertainties on quantities | departs | Topic 9; C-05, D-05, E-05 |
| P-4 | Uncertainties carried to derived values | departs | Topics 4, 6 |
| P-5 | Calibration and geometric factors | not enough detail to tell | Topics 1, 6 (gold reference described; bar dimensions missing) |
| P-6 | Null comparison or second geometry | departs | Topic 5; D-03, A-08 |
| P-7 | Guarding analysis choices | departs | Topics 4, 5 |
| P-8 | Alternatives tested by measurement | departs | B-09, C-03, D-08, E-08, G-02 |
| P-9 | All processing steps described | departs | Topics 3, 5, 6 (symmetrization stated; KK extrapolations, AMR phases not) |
| P-10 | Unprocessed data shown | complies | Figs. 2, 3, 4(a), S4(a),(b) |
| P-11 | Robustness to processing choices | departs | D-04, F-09, Topics 4, 5 |
| P-12 | Tier-3 evidence strength | not applicable | no tier-3 claims |
| P-13 | Independent measurements per headline | departs | G-01, D-08, F-10 (optics and transport agree on sigma_dc, E-04, complies) |
| P-14 | Abstract matches results | departs | B-02, D-05, F-06, G-01 |
| P-15 | Values against reference limits | departs | A-04, A-06 |
| P-16 | Same value throughout | departs | C-02, D-01, D-05, E-10 |
| P-17 | Derived numbers recomputable | departs | A-03, C-05 (sigma_dc from Eq. 3 complies, E-04) |
| P-18 | Figures show what text says | departs | D-01, D-05, E-01, E-10 |
| P-19 | Separate panels show different data | complies | Figs. 2, 3, S4 checked by digitization |
| P-20 | Number of samples stated | departs | Topics 1, 9 |
| P-21 | Analysis choices disclosed | departs | D-04, C-07, Topic 4 |
| P-22 | Scatter plausible; calculated curves marked | departs | E-10 (extrapolated part of Fig. S6 not marked); scatter otherwise plausible |
| P-23 | Source of two-fold AMR term | departs | D-03, D-08, F-08; Topic 5 |
| P-24 | Anomalous Hall term considered | departs | C-03; Topic 4 |
| P-25 | Multiband fits constrained | departs | C-05, C-06, C-07; Topic 4 |
| P-26 | Out-of-window quantities flagged | departs | E-10; Topic 6 |
| P-27 | Lattice parameter and functional dependence | departs | F-06, G-03; Topic 8 (functional dependence reported, complies in part) |
| P-28 | HLN applicability and magnetic origin | departs | B-07 |
| P-29 | Curie-Weiss and free-ion values | departs | A-03, A-04, A-06; Topic 2 |

## Effect on verdicts

No verdict changed.
