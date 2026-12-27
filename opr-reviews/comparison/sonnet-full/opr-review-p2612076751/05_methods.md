# Phase 5: Methods deep-dive

Nine topics. Practice that is sound is credited where it appears (the two independent probes of the antiferromagnetic transition, the directly visible plasma edge, the agreement of optical and Hall mobilities at 120 K, and the open presentation of both the GGA and MBJ results).

## Topic 1: Crystal growth and characterization

**What the paper does.** Bi-flux growth from an arc-melted precursor with 10 % excess Sb, 1100 C for 48 h, slow cooling to 700 C, centrifuging (Sec. II.A, Fig. S1). SEM-EDS composition Dy:Pt:Sb of 31.3:35:33.7 and a Laue pattern along [001] (Fig. S1(b),(c)).

**What standard practice requires.** Composition and structure should be verified on the measured crystals by a method with stated accuracy, phase purity shown by diffraction (powder or single crystal) with a lattice parameter, and flux (Bi) inclusions checked for, because Bi is itself a low-carrier semimetal with a large MR.

**Assessment.** Gap. The growth route is described and the crystals appear single-grained; but no diffraction lattice parameter, no purity of the starting materials, no EDS uncertainty or spot count, and no check for Bi inclusions is given. The Dy-poor, Pt-rich composition by EDS lies within the usual accuracy of the method, so no discrepancy is claimed. The missing lattice parameter matters because the DFT gap is very sensitive to it (E-05).

**Claims affected.** A-01, A-02, A-03, E-01.

**What would close it.** Powder or single-crystal X-ray diffraction with a lattice parameter, EDS with uncertainty and several spots, and a statement on Bi inclusions (for example from a susceptibility signal at the Bi superconducting temperature or a Bi diffraction line).

## Topic 2: Magnetometry and heat capacity

**What the paper does.** MPMS susceptibility 1.8 to 300 K and M(B) to 7 T; PPMS relaxation calorimetry with a He3 insert to 0.5 K (Sec. II.A, Fig. 1). Curie-Weiss fit over 100 to 300 K gives mu_eff = 10.41 muB and theta_P near -14 K; a lambda anomaly at 2.2 K and a Schottky hump at 8 K are reported.

**What standard practice requires.** The Curie-Weiss range, the term subtracted and the normalization should be stated; the free-ion comparison should use the Hund's-rule value g sqrt(J(J+1)) = 10.65 muB for Dy3+; a transition should have an entropy balance (about R ln of the ground-state multiplicity); a lattice term should be subtracted before a Schottky term is discussed.

**Assessment.** Mixed. The transition is shown by two independent probes (susceptibility maximum and a specific-heat anomaly that moves with field) and is well supported (A-04, A-05, A-11). Gaps: no sample mass, addenda or lattice subtraction or entropy check (P-36 to P-38); the plotted Curie-Weiss slope gives about 9.6 muB, not 10.41 muB (A-06); the free-ion value is quoted as 10.48 muB rather than 10.65 muB (A-07); and the reduced 7 T moment is compared with an effective moment instead of gJ = 10 muB (A-10).

**Claims affected.** A-04 to A-11.

**What would close it.** Provide the Curie-Weiss fit range and residuals, the lattice-subtracted magnetic entropy (compared with R ln of the crystal-field ground state), and mass and addenda for the heat capacity.

## Topic 3: Resistivity, magnetoresistance and geometry

**What the paper does.** Four-probe ac transport on a (001) surface with silver epoxy contacts and a rotator; MR symmetrized and Hall antisymmetrized; field to 9 T (Sec. II.A, III.B, Fig. 2).

**What standard practice requires.** Sample dimensions, contact layout and current should be stated; longitudinal MR in a field parallel to current should be checked against current jetting, which is a known artefact for mobilities of a few thousand cm2/Vs [C-015]; and the rotation geometry should be labelled consistently.

**Assessment.** Gap. Dimensions, excitation current and frequency are not given; jetting is not tested although the paper's own mobilities are 700 to 4600 cm2/Vs (B-07, C-11), and the plane labels differ between the text, Fig. 3 and the supplement (C-11). On the other hand the main MR features are visible in raw curves and in both configurations, which supports the descriptive claims (B-04, B-05, B-06).

**Claims affected.** B-01 to B-09, C-11.

**What would close it.** State the geometry and current; add a current-jetting test (voltage contacts on opposite faces or a squeeze test) for LMR; unify the plane labels.

## Topic 4: Hall effect and the multiband fits

**What the paper does.** The Hall conductivity sigma_xy is fitted with a semiclassical multiband expression: three bands at 2 K, two bands at 4 to 50 K, with single-band estimates above 120 K (SM Sec. S3, Fig. S3, Fig. 2(d)).

**What standard practice requires.** A multiband fit should use rho_xx(B) and rho_xy(B) together [C-014]; give parameter uncertainties and correlations; justify the number of bands; consider an anomalous Hall term in a magnetically ordered state near a metamagnetic field; and check that the fitted parameters reproduce the measured zero-field resistivity and MR.

**Assessment.** Gap, with a contradiction in one respect. Fitting sigma_xy alone does give a good description of sigma_xy (I recomputed sigma_xy(9 T) = 10.1 kS/m from the 2 K parameters). But the same parameters give a zero-field conductivity of 1536 S/cm against 233 S/cm measured (a factor 6.6) and a classical MR of +520 % at 9 T against about -2 % measured (B-13), so the three-band set is not the physical carrier system or the fit has not been constrained by the longitudinal data. No uncertainties, no comparison with a two-band fit and no anomalous Hall treatment is shown (B-11, B-12, B-14).

**Claims affected.** B-10 to B-15, C-08, F-01.

**What would close it.** A simultaneous fit to rho_xx, rho_xy and the MR with parameter uncertainties, a two-band versus three-band information-criterion comparison, and a statement on the anomalous Hall contribution.

## Topic 5: Angular magnetoresistance and harmonic analysis

**What the paper does.** rho(theta) at fixed fields (2 K and 4 K) is fitted with C0 + C2 cos(2 theta + phi2) + C4 cos(4 theta + phi4) and the amplitudes C2 and C4 are plotted against B (Eq. 2, Fig. 3, Fig. S4).

**What standard practice requires.** Higher harmonics should be tested when the fit leaves structured residuals; phases should be fixed by symmetry or reported, because a free phase allows an amplitude 'sign change' to be a phase shift of pi; alignment error should be stated; and a second geometry or crystal should show the same crossover (ad hoc items P-66 to P-68, unverified judgement).

**Assessment.** Gap, with a contradiction. At 7 and 9 T at 2 K the two-harmonic fit does not capture narrow features (C-03). The text says both components change sign near 4 T, but Fig. S4(c) shows the C2 amplitude negative at all fields at 2 K; only C4 crosses zero (C-04). The sign change of C4 rests on six field values and a free phase (C-05). The same crossover at 4 K occurs above TN (C-08, C-09, C-10).

**Claims affected.** C-01 to C-11, B-09, F-01.

**What would close it.** Fits with 6- and 8-fold terms and reported residuals; phases fixed or reported with uncertainty; measurements at a second rotation plane and above TN at a finer field grid; a second crystal.

## Topic 6: Infrared reflectivity, Kramers-Kronig and Drude-Lorentz fitting

**What the paper does.** Reflectivity from 130 to 18000 cm^-1 on a polished ab surface with a partial gold coating as reference; Kramers-Kronig analysis with Tanner's routines; Drude-Lorentz fits with RefFIT using one Drude term, two phonons and Lorentz oscillators (Sec. II.A, III.D, Fig. 4, 5, Eq. 3).

**What standard practice requires.** State the low-frequency extrapolation and the sample size against the beam; consider more than one Drude component where Hall shows several carrier types; give uncertainties; check plasma frequencies and sigma_dc against transport [C-009].

**Assessment.** Mostly sound for what the data show. The plasma edge and its temperature dependence are directly visible (D-01, D-03, D-10), Eq. 3 reproduces the optical sigma_dc (I recomputed 164 and 133 S/cm), and optical and Hall mobilities agree at 120 K (612 against 667 cm2/Vs). Gaps: the low-frequency extension and the fit uncertainties are not stated; a single Drude term; the optical sigma_dc is 26 % below the transport value at 295 K and changes less with temperature (D-02, D-05, D-14). The absence of linear sigma1 (D-06) is a valid observation but a broad Drude tail limits what it excludes (D-07). The 'energy gap' of 2.4 eV in the SM is a labelling error (D-13).

**Claims affected.** D-01 to D-14.

**What would close it.** State the low-frequency extension and test the plasma-frequency values against it; fit with two Drude terms; compare the optical and transport sigma_dc at the same temperatures with uncertainties; compare the low-T spectra with sigma1 of GdPtBi on the same scale.

## Topic 7: First-principles calculations

**What the paper does.** VASP with GGA (PBE) and MBJ, Ueff = 8 eV on Dy 4f, SOC, a relaxed lattice parameter, 600 eV and a 16x16x16 grid; non-magnetic and ferromagnetic configurations only (Sec. II.B, IV, Fig. 6, S7).

**What standard practice requires.** Name and justify the functional for the quantity that carries the claim; use the measured lattice parameter or show sensitivity; treat the 4f shell and the AFM configuration; and compare calculated gaps with a measured gap or at least allow for the functional error [C-013, C-002].

**Assessment.** Gap. The paper presents both the MBJ gap and the GGA inverted result and says the outcome depends on the functional, which is open practice. But the narrow-gap description rests on the MBJ result, a relaxed lattice parameter and no AFM configuration, and a 1 % lattice change moves the gap by a large amount (E-01, E-05). The calculation illustrates but does not test the field-dependent transport claims (E-07, E-08, F-02).

**Claims affected.** E-01 to E-08, F-01 to F-04.

**What would close it.** Calculations at the measured lattice parameter, with the AFM and field-polarized configurations, a Fermi-surface or conductivity calculation, and a calculated optical conductivity for comparison with Fig. 4.

## Topic 8: Consistency between techniques

**What the paper does.** Transport, optics, Hall and DFT are used to describe one carrier system (Sec. III.D, V).

**What standard practice requires.** Quantities obtained in different ways should agree in scale and units, with disagreements explained [C-014].

**Assessment.** Partly consistent. Optics and Hall agree on mobility at 120 K (612 against 667 cm2/Vs) and on carrier density at low T within the stated factor (the optical m* is about 0.14 m_e at 5 K from n = 3.4e18 cm^-3 and wp = 180 meV). The three-band Hall parameters at 2 K are not consistent with the measured sigma and MR (B-13). The plasma frequency is stated to be 'slightly larger' than in GdPtBi (D-11) but at 10 K it is about 5 to 8 times larger.

**Claims affected.** B-13, B-15, D-02, D-05, D-11.

**What would close it.** A joint fit to the transport and optics with a common set of carrier parameters.

## Topic 9: Reproducibility, uncertainty and data availability

**What the paper does.** No number of crystals, no repeat samples, no error bars on most fitted quantities, no data or code statement; the Supplementary Information is appended to the PDF (Phase 0).

**What standard practice requires.** Number of independent samples; uncertainties carried to derived quantities; data and fit parameters for headline figures made available.

**Assessment.** Gap. Results appear to come from one crystal for each measurement and the fitted values carry no stated uncertainty; no data availability statement was found. The supplement is supplied and covers the headline fits.

**Claims affected.** All, in particular B-12, C-05, D-14.

**What would close it.** State the number of crystals, give fit uncertainties and release the data and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | no data statement; Phase 0; Topic 9 |
| P-2 | Analysis repeatable | departs | fit details missing for KK extension and Hall parameters; B-12, D-14; Topics 4, 6 |
| P-3 | Uncertainties on fitted values | departs | none given; B-12, C-05; Topic 9 |
| P-4 | Uncertainties in derived quantities | departs | not carried; B-15, D-02 |
| P-5 | Instrument calibration | not enough detail to tell | Sec. II.A names instruments only; Topic 6 |
| P-6 | Control where effect absent | departs | no paramagnetic-state or non-magnetic control for the 4 T feature; C-07, C-08 |
| P-7 | Steps against expectation shaping | not enough detail to tell | fit choices (3 vs 2 bands) not justified; B-14 |
| P-8 | Ordinary alternatives tested | departs | orbital MR, AMR above TN not tested; B-09, C-08 |
| P-9 | Processing steps described | complies | symmetrization, KK, DL fit named; Topic 6 |
| P-10 | Unprocessed data shown | complies | Fig. 2 and Fig. S4(a) show data; claim B-04 |
| P-11 | Robustness to processing choices | departs | number of harmonics, KK extrapolation, Drude terms not varied; C-03, D-14 |
| P-12 | Evidence proportioned to claim | departs | FS reconstruction rests on fits; C-08, B-14 |
| P-13 | Independent probes per headline | complies | transport plus optics plus DFT for the multiband picture; F-01 (but see B-13) |
| P-14 | Conclusion no stronger than result | departs | abstract wording on both components changing sign; C-04, F-01 |
| P-15 | Values beyond established limits | departs | free-ion moment quoted as 10.48 muB, should be 10.65; A-07 |
| P-16 | Same value and units everywhere | departs | geometry labels, 450 K text; C-11 |
| P-17 | Numbers recomputable | departs | Curie-Weiss slope, three-band parameters; A-06, B-13 |
| P-18 | Figures show what text says | departs | Fig. S4(c) vs the text on C2; C-04 |
| P-19 | Panels show different data | complies | no duplicated panels found; Fig. 3 and S4 are different views of the same data |
| P-20 | Number of independent samples | not enough detail to tell | not stated; Topic 9 |
| P-21 | Effect sizes with uncertainties | departs | C2, C4 without errors; C-05 |
| P-22 | Analysis choices disclosed | departs | which fields shown and bands used; B-14, C-03 |
| P-23 | Scatter in keeping with errors | not enough detail to tell | no error bars; Fig. S3(f) |
| P-24 | Contacts and ohmic behaviour | departs | not stated; Topic 3 |
| P-25 | Resistance to resistivity | departs | dimensions not stated; Topic 3 |
| P-26 | Hall offset separation | complies | antisymmetrization stated; Topic 4 |
| P-27 | Hall model with rho_xx and rho_xy together | departs | sigma_xy only, no MR constraint; B-13 |
| P-28 | Current jetting | departs | not tested; B-07, Topic 3 |
| P-29 | Excitation level and heating | not enough detail to tell | current not stated |
| P-30 | Absolute reflectance scale | complies | gold reference stated; sample size vs beam not given; Topic 6 |
| P-31 | KK extrapolations stated | departs | low-frequency extension not stated; Topic 6 |
| P-32 | Polarization and anisotropy | not applicable | cubic crystal; microscope optics not discussed |
| P-33 | Drude and Lorentz fit choices | departs | single Drude term, no cut-off dependence; D-14 |
| P-34 | Moment normalization | not enough detail to tell | no sample mass; Topic 2 |
| P-35 | Curie-Weiss definition and range | complies | 100 to 300 K stated; slope check A-06 |
| P-36 | Heat-capacity mass and addenda | not enough detail to tell | not stated; Topic 2 |
| P-37 | Lattice and Schottky subtraction | departs | no lattice subtraction; A-08 |
| P-38 | Entropy balance | departs | not shown; A-05 |
| P-39 | Growth route reported | complies | profile and ratios given; purities missing; A-01 |
| P-40 | Competing phases and Bi residues | departs | not checked; Topic 1 |
| P-41 | Composition on crystals | complies | EDS given without uncertainty; A-02 |
| P-42 | Homogeneity within and among crystals | departs | not shown; A-02, A-03 |
| P-43 | Single grain | complies | Laue shows one orientation; A-03 |
| P-44 | Which crystal per dataset | not enough detail to tell | not stated; Topic 9 |
| P-45 | Nodes and Fermi level for Dirac comparison | complies | calculation shows linear CBM; D-09 |
| P-46 | Jetting excluded, chiral-anomaly angular dependence | departs | neither tested; B-07 |
| P-47 | Anomalous Hall separation | departs | not addressed; B-11 |
| P-48 | MR against ordinary multiband explanations | departs | B-09, B-13 |
| P-49 | Functional justified | complies | both GGA and MBJ shown; E-01 |
| P-50 | Convergence and versions | complies | cutoff and k-mesh stated; versions not |
| P-51 | Structural model matches sample | departs | relaxed lattice, no AFM; E-01, E-05 |
| P-52 | 4f correlation and U range | departs | single U = 8 eV; E-01 |
| P-53 | SOC and magnetic configurations | departs | SOC included; only NM and FM compared; E-01 |
| P-54 | Gap compared with measured | departs | no measured gap; E-01, D-12 |
| P-55 | Calculation tests interpretation | departs | illustrates only; E-07 |
| P-56 | Model matches resolution | departs | three bands, six parameters; B-12 |
| P-57 | Parameter correlations | departs | not reported; B-12 |
| P-58 | Weights and error model | not enough detail to tell | not stated |
| P-59 | Residuals and goodness | departs | not shown; C-03, B-12 |
| P-60 | Criterion for added component | departs | none; B-12, C-05 |
| P-61 | Fixed or bounded parameters | not enough detail to tell | not stated |
| P-62 | HLN regime and prefactor | departs | two parameters, four field points, alpha about 1e6; B-08 |
| P-63 | Number of samples | not enough detail to tell | Topic 9 |
| P-64 | Field history and calibration | not enough detail to tell | sweep and rate not stated |
| P-65 | TN claim tied to order-parameter and bulk signature | complies | chi, C and field shift; A-04, A-05 |
| P-66 | Phases fixed or free | departs | free phases, sign change vs pi shift; C-05 |
| P-67 | Higher harmonics tested | departs | not tested; C-03 |
| P-68 | Alignment error and second geometry | departs | not stated; Fig. S5 not discussed; C-11 |

## Effect on verdicts

No verdict changed. The methods topics repeat or sharpen findings already made in Phase 3: the Hall-fit inconsistency (Topic 4, B-13), the C2 sign claim (Topic 5, C-04) and the single-Drude-term limit (Topic 6, D-14) were each established in the claim blocks before the topics were written.
