# Phase 5: Methods deep-dive

Scope. The methods were read as a whole from Secs. II to IV of the paper and Secs. S1 to S6 of the supplement, after the claim-by-claim work of Phase 3. Standard practice is taken from the benchmark sources of the ad hoc checklist items P-22 to P-30, all of which were opened: C-001 and C-010 at full text of the arXiv versions, C-016 to C-021 at abstract level only (so what rests on them is marked "abstract level" and carries Medium confidence at most). Where no benchmark applies the text says "reviewer's judgement". No benchmark is carried as an unverified judgement. Recomputed numbers and the written-out calculations are in `07_verification.md`, section 2. Ten topics follow.

## Topic 1: Crystal growth, composition, orientation and number of samples

**What the paper does.** Bi-flux growth from an arc-melted precursor with 10% extra Sb (Dy:Pt:Sb:Bi = 1:1:1:15, 1100 C for 48 h, cooled to 700 C at 2 C per hour, flux removed by centrifuging; Sec. II.A). One energy-dispersive composition, Dy:Pt:Sb = 31.3:35:33.7, with the spectrum in Fig. S1(c); a Laue pattern along [001] (Fig. S1(b)); crystals of about 1 mm (Fig. S1(d)). No diffraction measurement of the structure or lattice parameter. The paper does not say how many crystals were used or which crystal gave which figure.

**What standard practice requires.** Reviewer's judgement (no benchmark source applies): phase identity and lattice parameter from diffraction on the same batch; composition as a spread over several spots or crystals, with a statement on flux inclusions; the number of crystals behind each transport and optical result. It matters here because the Hall densities are of order 10^18 cm^-3, about 7 x 10^-5 per formula unit (my estimate with an assumed lattice parameter of 6.5 angstrom; `07_verification.md` section 2), a level that depends on small departures from stoichiometry.

**Assessment.** Gap, moderate. Sound: the growth route is given in full, the composition is within about 2 atomic percent of 1:1:1 (A-01), orientation is checked by Laue diffraction, and the optical surface is polished and referenced to an in situ gold coating. Missing: the lattice parameter (also needed in Topic 8), a spread or uncertainty for the composition, any statement on residual Bi in the quoted composition (Dy, Pt and Sb sum to 100), and the sample count.

**Claims affected.** A-01 (stands, Supported). Indirectly F-01 and F-04 (no experimental lattice parameter to set the calculations against) and D-02 (no alignment accuracy).

**What would close it.** Powder or single-crystal diffraction with the lattice parameter; composition on several spots and crystals with Bi reported; a table of crystals and contact sets against figures; the Laue alignment accuracy.

## Topic 2: Magnetization, Curie-Weiss analysis and heat capacity

**What the paper does.** Susceptibility at 5 mT with B parallel to [001] from 1.8 K (Fig. 1(a)); inverse susceptibility with a line fitted to 100-300 K giving mu_eff = 10.41 mu_B and theta_P = -14 K (Fig. 1(b)); M(B) to 7 T at 2 K (Fig. 1(c)); heat capacity at 0 to 5 T with a low-temperature inset and a broad hump near 8 K read as a Schottky anomaly (Fig. 1(d)). No lattice term is subtracted and no uncertainty is given for T_N, mu_eff, theta_P or B_c.

**What standard practice requires.** A Curie-Weiss fit is reported with its window, uncertainty and any constant term, and the free-ion comparison is made for the same quantity (effective with effective, saturation with saturation). A crystal-field or Schottky statement is normally backed by subtracting a non-magnetic lattice reference and checking the entropy, as done for HoPdBi with LuPdBi [C-011], and by a joint fit of susceptibility, heat capacity and magnetization (reviewer's judgement).

**Assessment.** Sound in the central result, gap in the numbers. Sound: the ordering near 2.2 K is seen in susceptibility and heat capacity, and the heat capacity in field gives a useful result, that the antiferromagnetic anomaly is gone by 3 to 5 T (A-02, A-06). Gap: the line plotted in Fig. 1(b) gives about 9.7 mu_B and -12 K, and the quoted 10.41 mu_B and -14 K do not follow from it (A-03; 07 section 2); the roughly 6 mu_B magnetization at 7 T is set against 10.48 mu_B, which is an effective paramagnetic moment, where the saturation moment of Dy3+ is 10 mu_B (A-04); lattice and Schottky terms are not separated and no entropy is given (A-05, hedged in the text).

**Claims affected.** A-03 (Contradicted, Minor), A-04 (Partially Supported), A-05 and A-06 (Supported); A-02 (Supported).

**What would close it.** The raw susceptibility file with the fit output, window and any constant term; M(B) along three axes with a crystal-field fit; the heat capacity of a non-magnetic analogue (LuPtSb or YPtSb) with the magnetic entropy; a table of how T_N and B_c were read.

## Topic 3: Resistivity and magnetoresistance

**What the paper does.** Four-probe AC resistivity and Hall measurements in a PPMS to 9 T on crystals with silver-epoxy contacts; the magnetoresistance is symmetrized and the Hall resistivity antisymmetrized "to remove contributions arising from contact misalignment" (Sec. II.A). rho(T) at 0, 3 and 8 T (Fig. 2(a)); transverse MR with I perpendicular to B parallel to [001] and longitudinal MR with I parallel to B parallel to [001], at 2 to 15 K (Fig. 2(b), (c)). The text reads the resistivity as semiconductor-like (B-01), the negative MR as not due to the chiral anomaly (B-03) and the high-field upturn as a Fermi-surface modification (B-04).

**What standard practice requires.** In a low-carrier, high-mobility conductor a longitudinal MR is checked for current jetting, which can produce an apparent strong negative longitudinal MR [C-017, abstract level]. Negative MR in a local-moment magnet is tested first against spin-disorder scattering, by comparison with a non-magnetic analogue or with the paramagnetic state; the two sources the paper cites for the upturn credit magnetic scattering at metamagnetic transitions [C-009] or raise a Fermi-surface change as an untested possibility [C-008]. A "semiconductor-like" label comes with an activation analysis and a stated temperature range (reviewer's judgement). In HoPdBi the broad resistivity maximum was resolved into a metallic and an activated channel plus crystal-field scattering [C-011].

**Assessment.** Mixed. Sound: raw curves in two geometries; the symmetrization is stated; the description of the MR curves is accurate (B-02); the exclusion of a chiral-anomaly origin rests on an observation that effect would not give, negative MR in both geometries and larger in the transverse one (B-03). Gap: the two geometries use different current directions and no jetting check is given; the 2 K and 2.5 K longitudinal curves differ by 17 percentage points at 3 T without comment (B-02); orbital and magnetic MR are not separated, so the upturn has an ordinary explanation (B-04); the semiconductor label rests on a 1.8-fold rise between 300 and 35 K followed by a fall (B-01).

**Claims affected.** B-01 (Partially Supported), B-02 and B-03 (Supported), B-04 (Unsupported); D-05 and G-01 through B-04.

**What would close it.** An Arrhenius analysis over the rising branch on several crystals; longitudinal MR with a second contact set or sample shape; MR of a non-magnetic analogue; an MR analysis with the orbital term from curves above T_N.

## Topic 4: Hall effect and multiband analysis

**What the paper does.** rho_xy(B) at 2 to 120 K (Fig. 2(d)), converted to sigma_xy and fitted with a semiclassical multiband model: three bands at 2 K and two bands at 4 to 50 K (Fig. S3; Sec. S3). Parameters are listed without uncertainty or fit statistic; only sigma_xy is fitted (rho_xx and the MR are not used); the failed two-band fit at 2 K is described but not shown. No magnetization-related Hall term is discussed.

**What standard practice requires.** The number of carrier species is justified by model selection or a mobility-spectrum analysis; a Bayesian mobility spectrum is one established way to avoid over-fitting [C-021, abstract level, described there for semiconductor devices]. In a magnetic conductor an anomalous Hall term, which has intrinsic and extrinsic origins [C-016, abstract level], is separated from the ordinary one before carrier types are assigned (reviewer's judgement). The fit uses rho_xx(B) and rho_xy(B) together, and its parameters are checked against the zero-field conductivity, which in the model is the sum of e n_i mu_i (an identity of the model; reviewer's judgement).

**Assessment.** Gap, serious for the fitted parameters, sound for the raw observation. Sound: the nonlinear, sign-changing Hall resistivity is plain in the data (C-01); the high-field slope fixes a net density n_h - n_e of about 1.5 x 10^18 cm^-3, and the model reproduces sigma_xy at 9 T (C-04). Gap: the three-band parameters give a zero-field resistivity of 0.65 mOhm cm against about 4.5 measured and an MR of about +520% at 9 T against -3.7% measured (C-04); the 2 K and 4 K sigma_xy curves are similar (at most 22% of the 9 T value apart) while the fitted electron density differs about twelvefold (C-03, C-05); no model-selection test; the low-field dip lies near the 0.8 T metamagnetic field and persists above T_N, where a magnetization-related Hall term is still possible (C-02).

**Claims affected.** C-01 (Supported), C-02 and C-03 (Partially Supported), C-04 (Contradicted), C-05 (Unsupported); B-04, G-01 and G-03 through them.

**What would close it.** A joint fit of rho_xx and rho_xy with uncertainties and a model-selection statistic; a mobility spectrum; Hall data against magnetization on the same crystal.

## Topic 5: Weak-antilocalization analysis

**What the paper does.** Sec. S2 and Fig. S2: the longitudinal conductivity change at four fields from 0.1 to 0.4 T, at 2, 4, 8 and 15 K, fitted with the two-dimensional Hikami-Larkin-Nagaoka form (two free parameters), giving a prefactor near 10^6, described as the number of active conduction channels, and a phase-coherence length of about 100 nm at 2 K falling to about 45 nm at 15 K. The conductivity axis is labelled with units of ohm per metre. No parameter uncertainties.

**What standard practice requires.** The form must match the dimensionality: for a single three-dimensional Weyl valley the magnetoconductivity is negative and proportional to the square root of the field at low temperature [C-018, abstract level]. The fit window and the number of parameters must constrain the prefactor and the coherence length, with uncertainties. In the two-dimensional theory the prefactor is of order one per channel (reviewer's judgement from the theory; a count of 10^6 is not a channel number). Weak antilocalization has a precedent in the rare-earth half-Heusler HoPdBi [C-011].

**Assessment.** Gap, minor in consequence. Four points for two parameters, a window that ends at 0.4 T where the MR maximum begins, a two-dimensional form for a bulk crystal, an unphysical prefactor and no uncertainties (B-05). Sound: the precedent exists, the data are shown, and the text says "can be attributed".

**Claims affected.** B-05 (Unsupported, Minor).

**What would close it.** Fits of the two- and three-dimensional forms over a window reaching beyond the MR maximum, with parameter uncertainties, on more than one crystal.

## Topic 6: Angular magnetoresistance

**What the paper does.** Rotator measurements at 2 K and 4 K and fields of 2 to 9 T (Fig. 3(b)-(m); Fig. S4(a), (b)), fitted with Delta rho / rho_0 = C_0 + C_2 cos(2 theta + phi_2) + C_4 cos(4 theta + phi_4) (Eq. 2); amplitudes against field in Fig. S4(c), (d), phases not shown; maps in Fig. 3(n), (o). The geometry is described in four inconsistent ways (D-01). No alignment accuracy, repeat scan or second crystal is stated.

**What standard practice requires.** One statement of current direction, rotation plane and angle origin, with the alignment accuracy. Harmonics are compared with those allowed by the crystal symmetry, using the expansion of the resistivity tensor of a cubic crystal [C-019, abstract level; written for ferromagnets and magnetization direction, so its use for field direction here is my adaptation] and the argument in `07_verification.md` section 2: for I along a cube axis and B perpendicular to I in an F-43m crystal only 4n harmonics are allowed. Fit residuals, a test of the number of harmonics and a repeat on a second crystal complete it (reviewer's judgement).

**Assessment.** Gap, major, with sound parts. Sound: the raw scans are shown beside the fits (Fig. S4(a), (b)); the reversal of the four-fold term is visible in them (D-03); the 4 K scans above T_N act as a partial control (D-06). Gap: inconsistent geometry; a two-fold term that the stated geometry forbids and a tilt, an off-axis current, current inhomogeneity or strain could produce (D-02); a two-fold sign change that the figure does not show, and that the dual-axis layout of Fig. S4(c) can suggest (D-07); fits that miss detail at 5 to 9 T (D-04); amplitudes in units that contradict Eq. (2); and magnetoresistance at fixed angles presented as a second, independent measurement of the same 4 T scale (D-05).

**Claims affected.** D-01 (Unsupported), D-02 (Partially Supported), D-03 and D-06 (Supported), D-04 (Partially Supported), D-05 (Partially Supported), D-07 (Contradicted); G-01 and F-04 through them.

**What would close it.** One consistent geometry statement with the alignment accuracy and offset angle; a repeat on a second Laue-aligned crystal; the fitted phases and residuals in a table; the allowed-harmonics analysis.

## Topic 7: Infrared reflectivity, Kramers-Kronig analysis and Drude-Lorentz fits

**What the paper does.** Reflectivity from 130 to 18000 cm^-1 with a Fourier-transform spectrometer and microscope, the polished ab surface partly coated with about 100 nm of gold as reference; Kramers-Kronig analysis with the routines of ref. [36]; Drude-Lorentz fits with RefFIT (ref. [37]) using a Drude term, phonons and Lorentz terms (Fig. 4; Sec. II.A). The low- and high-frequency extrapolations are not described. Uncertainties are given only for the screened plasma frequency (Fig. 5(b)). The text counts three Lorentz oscillators and the figure labels four (L1 to L4*). sigma_dc from Eq. (3) is compared with transport (Fig. 5(a)) and the plasma frequencies with GdPtBi (ref. [46]).

**What standard practice requires.** The Kramers-Kronig extrapolations and the oscillator set are stated; the fit parameters carry uncertainties and are checked for degeneracy, since the RefFIT approach treats the oscillator number as a free modelling choice that must be reported [C-020, abstract level]. The lowest measured frequency is compared with the Drude width. Literature values are compared like for like (same quantity and temperature), and a band-topology statement is drawn only from features that are diagnostic in the measured window: in GdPtBi the linear regime needs twice the chemical potential below the window [C-001].

**Assessment.** Mixed. Sound: the in situ gold reference is standard; Eq. (3) is applied consistently (E-02); the null on a linear conductivity is hedged and holds as written (E-03); the paper itself says the trends are "more pronounced in the transport data" and that the comparison with calculated spectra of other half-Heusler compounds "should not be overinterpreted". Gap: extrapolations not described; a scattering rate of 262 cm^-1 equal to twice the lowest measured frequency (130 cm^-1); one Drude term where the Hall data indicate at least two carrier types; optical and transport conductivities that differ by 11% at 5 K and 26% at 295 K and whose temperature dependences differ in size (E-01); a plasma-frequency comparison with GdPtBi that is five to nine times off, not "slightly larger" (E-05); an inference about band crossings drawn from an optical null (E-04); a T^2 Drude-weight law attributed to TaAs, where the cited work reports a T^2 law for the scattering rate [C-002] (E-06).

**Claims affected.** E-01, E-02, E-06, E-07, E-08 (Partially Supported); E-03 (Supported); E-04 (Unsupported); E-05 (Contradicted); E-09 (Cannot Evaluate).

**What would close it.** The extrapolations and fit parameters with uncertainties in a table; a Hagen-Rubens check of the dc limit on the crystal used for transport; a Drude-subtracted spectrum; a calculated interband conductivity at the measured density.

## Topic 8: First-principles calculations

**What the paper does.** VASP with GGA and the Tran-Blaha meta-GGA (MBJGGA), a Hubbard U_eff of 8 eV on the Dy 4f states, spin-orbit coupling, 600 eV cutoff and a 16 x 16 x 16 mesh, at the "equilibrium lattice parameter obtained via geometry optimization" (the value is not given; Sec. II.B). Non-magnetic and ferromagnetic runs, a 1% smaller lattice, magnetization along [001], [011] and [111], and a ferromagnetic density of states (Figs. 6, 7, 8, S6, S7). Not calculated: the antiferromagnetic state, any optical conductivity, any Fermi surface or transport coefficient. The treatment of the Dy 4f states in the non-magnetic run is not stated.

**What standard practice requires.** The lattice parameter is stated and compared with experiment, and the sensitivity of the headline result (gap, band order) to functional, lattice parameter, U and 4f treatment is shown; the source the paper cites for the functional dependence says the sensitivity "calls for more detailed experimental works" [C-010]. A calculation is tied to a measurement by calculating the measured quantity, as [C-001] does with the interband conductivity of GdPtBi, and not by qualitative resemblance.

**Assessment.** Partly sound. Sound: the paper shows its own sensitivity openly (a 27 meV gap with trivial order in MBJGGA, a zero gap with inversion in GGA, 0.25 eV for a 1% smaller lattice, a 15 meV partly inverted gap with a ferromagnet), says that following the Fermi surface is "beyond the scope", and hedges the boundary statement (F-07). Gap: the lattice parameter and the 4f treatment are not stated; the calculated state (ferromagnetic) is not the measured one; the calculations are linked to the data only by resemblance (F-04, F-05); the LuPtSb parallel rests on a reference that could not be opened (F-02).

**Claims affected.** F-01 (Partially Supported), F-02 (Partially Supported), F-03 and F-07 (Supported), F-04 (Unsupported), F-05 (Partially Supported), F-06 (Contradicted); G-01 and G-04 through F-03 and F-04.

**What would close it.** The experimental lattice parameter with the calculation repeated at it; an antiferromagnetic run; a calculated Fermi surface and magnetoresistance tensor for three field directions; a calculated interband conductivity compared with the measured spectrum.

## Topic 9: Consistency between techniques

**What the paper does.** Combines magnetization, heat capacity, transport, optics and calculations into one picture (Sec. V) without a table of quantities obtained in more than one way.

**What standard practice requires.** Quantities that two techniques measure should agree in scale and units, and agreement claimed in the text should be recomputable from the figures (reviewer's judgement; checks in `07_verification.md` section 2).

**Assessment.** Gap, with several points that agree. Agrees: the Hall densities (net 1.5 x 10^18 cm^-3; total about 3.4 x 10^18 cm^-3 in the three-band fit) and the plasma frequency (180 meV) need an optical mass of 0.04 to 0.14 of the electron mass, and the optical scattering rate then gives a mobility of 250 to 840 cm^2 V^-1 s^-1, which brackets the mean mobility implied by the measured conductivity (about 410 cm^2 V^-1 s^-1) but is 5 to 16 times below the conductivity-weighted mobility of the three-band Hall fit (about 3900 cm^2 V^-1 s^-1), the C-04 inconsistency seen from the optical side; sigma_dc from Eq. (3) reproduces the fitted 133 S cm^-1 (`07_verification.md` section 2). Does not agree: the Curie-Weiss numbers and the plotted line (A-03); the Hall-fit conductivity and the measured resistivity (C-04); optical and transport conductivities (E-01); the 27 meV gap with the electron and hole densities of 10^18 cm^-3 at 2 K and with the gap of about 4 meV implied by an activated fit of the resistivity rise (B-01, E-08); the "2.4 eV" band labelled as the gap beside a 27 meV calculated gap (F-06). The 4 T scale in the magnetoresistance, the angular magnetoresistance and the heat capacity is shared, but the first two are one data set at fixed angles and the third shows the sample outside the antiferromagnetic state at 2 K above about 2 to 3 T (D-05, A-06).

**Claims affected.** A-03, C-04, E-01, E-08, F-06, D-05, G-01, G-03.

**What would close it.** A short table of every quantity obtained in two ways, on one crystal, with uncertainties.

## Topic 10: Statistics, uncertainty, replication and availability of data

**What the paper does.** One crystal appears to be measured throughout (not stated). Almost no uncertainties: only the screened plasma frequency has error bars, no fit statistics, no counts of repeats. The choice of conditions is not explained: angular scans at two temperatures and six fields, the Hall fit with three bands at 2 K and two bands at 4 to 50 K, the weak-antilocalization window. There is no data or code availability statement; the supplement (Secs. S1 to S6, Figs. S1 to S7) is supplied and holds the raw angular scans and the fit figures that several claims need.

**What standard practice requires.** An uncertainty on each headline quantity with its components; the number of independent samples; disclosure of choices that affect the result; a statement of where the data can be found (core checklist; reviewer's judgement).

**Assessment.** Gap. Sound: the supplement is supplied and honest about the raw angular curves and the poor fits at some fields; hedging words ("suggests", "can be attributed") are used in several places. Missing: everything listed above.

**Claims affected.** A-03, B-05, C-03, C-04, D-02, D-04, E-01 and every quantity quoted without an uncertainty.

**What would close it.** An availability statement with the raw files for Figs. 1 to 5 and S2 to S4; an uncertainty with each quoted quantity; the number and identity of crystals.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability, where and in what form | departs | No availability statement; Topic 10 |
| P-2 | Analysis described well enough to repeat | departs | Calculation inputs, extrapolations, fit constraints missing; Topics 4, 7, 8; claims F-01, C-03 |
| P-3 | Uncertainty on each reported quantity | departs | Claims A-03, C-04, D-02, B-05; Topics 2, 4, 10 |
| P-4 | Uncertainty carried into derived quantities | departs | Claims E-01, E-02, C-04; Topics 4, 7 |
| P-5 | Instrument calibration described | not enough detail to tell | Instruments named, calibration not described; Topic 1 and Topic 7 |
| P-6 | Control where the effect should be absent | departs | No non-magnetic analogue; 4 K data a partial control; claims A-05, B-04, D-06; Topics 2, 3 |
| P-7 | Alternatives tested by measurement | departs | Claims B-04, C-02, E-04, F-04, G-01, G-02; Topics 3, 4, 6 |
| P-8 | Steps from raw data to result described | departs | Extrapolations and fit ranges absent; claims E-01, C-03; Topics 4, 7 |
| P-9 | Unprocessed data shown beside processed | departs | Raw angular scans and reflectivity shown; Hall and MR only symmetrized; claims C-01, D-04; Topics 3, 6 |
| P-10 | Robustness to processing choices | not enough detail to tell | No test shown; the Hall nonlinearity and the C_4 reversal are visible in raw data; claims B-05, C-03, D-04 |
| P-11 | Evidence in proportion to claim size | departs | Claims B-04, G-01, G-02, D-05; Topics 3, 6 |
| P-12 | More than one independent measurement | departs | MR and angular MR not independent; claims D-05, G-01; Topics 6, 9 |
| P-13 | Conclusions no stronger than results | departs | Claims B-01, G-02, G-03, G-04, F-01; Topic 9 |
| P-14 | Values beyond theory or others' data, with comment | departs | HLN prefactor near 10^6, GdPtBi comparison; claims B-05, E-05; Topics 5, 7 |
| P-15 | One value and unit everywhere | departs | Geometry labels, 4-50 K typo, Lorentz count, Egap, C_2 and C_4 units; claims D-01, F-06, C-03; Topics 6, 7 |
| P-16 | Quoted numbers can be recomputed | departs | Curie-Weiss, three-band conductivity, free-ion moment; claims A-03, A-04, C-04; Topic 9 |
| P-17 | Figures show what the text says | departs | Fig. S4(c) dual axis, Fig. S5 geometry; claims D-07, D-01; Topic 6 |
| P-18 | Separate panels show different data | departs | MR and AMR presented as independent; claims D-05, B-02; Topics 3, 6 |
| P-19 | Number of independent samples stated | departs | Not stated; claims B-02, D-02; Topics 1, 10 |
| P-20 | Choices that affect the result disclosed | departs | Fields and temperatures chosen, 2 K three-band fit; claims C-03, D-03, A-06; Topics 4, 6, 10 |
| P-21 | Scatter plausible, fitted curves marked | complies | Data scatter as expected; fits drawn as solid lines and described as fits; Fig. 1(b), S2 to S4 |
| P-22 | Carrier-number justification in the Hall fit | departs | Claims C-03, C-04, C-05; Topic 4 [C-021] |
| P-23 | Anomalous Hall term separated | departs | Claim C-02; Topic 4 [C-016] |
| P-24 | Jetting and alternatives for the MR | departs | Claims B-03, B-04; Topic 3 [C-017] |
| P-25 | HLN form and fit window appropriate | departs | Claim B-05; Topic 5 [C-018] |
| P-26 | Angular geometry and allowed harmonics | departs | Claims D-01, D-02, D-07; Topic 6 [C-019] |
| P-27 | Extrapolation and Drude-Lorentz fits described | departs | Claims E-01, E-02; Topic 7 [C-020] |
| P-28 | Like-for-like optical comparison | departs | Claims E-04, E-05, E-06; Topic 7 [C-001] |
| P-29 | Calculation inputs and sensitivity | departs | Partly met: functional, lattice and magnetic state varied and shown; lattice parameter and 4f treatment not stated; claims F-01, F-02, F-03; Topic 8 [C-010] |
| P-30 | Calculation tied to a measured quantity | departs | No optical conductivity, Fermi surface or transport calculated; claims F-04, F-05; Topic 8 [C-001] |

## Effect on verdicts

No verdict changed as a result of this phase. (Before this phase, in the Phase 3 files, G-01 was re-graded from Unsupported to Partially Supported and the headline flag of D-07 was set to no when the headline-severity rule of the rubric was applied; both are explained in `07_verification.md`, section 6.)
