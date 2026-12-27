# Methods deep-dive (Phase 5)

Nine topics. The paper's practice is sound for the structural characterisation and for the plain transport measurements, and weak wherever a fitted model is asked to carry a claim. Claim ids refer to `02_claims_registry.md` and to the Phase 3 files; C-0nn are citation ids in `citations.json`; P-n are items of `01_checklist_and_references.md`. Page numbers are PDF page numbers.

## Topic 1: Growth and structural characterisation

**What the paper does.** Pulsed laser deposition from a polycrystalline Sr2Ta2O7 target onto TiO2-terminated SrTiO3 (KrF laser, 600 to 750 degrees C, 1e-5 to 1e-3 torr, cooled at 10 degrees C per minute in the growth atmosphere); thickness "calibrated against the laser pulse count via X-ray reflectometry" (Sec. II, p. 2). Theta-2theta of one film (Fig. 1(a)), a rocking curve of 0.08 degrees (Fig. 1(c)), a phi-scan (Fig. 1(d)), a reciprocal space map near (103) giving a = 3.908 and c = 4.046 angstrom (Fig. 1(e)), c against thickness, temperature and pressure (Fig. S4) and AFM roughness (Fig. S5) (Sec. III.A, pp. 3 to 4). The strain of about -2.5 % uses a bulk value of 4.007 angstrom taken from a calculation [33]; a critical thickness of about 80 nm is attributed to [30].

**What standard practice requires.** A reciprocal space map with the film at the substrate's in-plane wavevector shows coherent registry for the film that was mapped; each panel must name its sample; lattice constants and widths need defined uncertainties; a strain value needs a measured or sourced reference lattice parameter. The closest earlier work, STA on LSAT, found relaxed films (a = 0.402 nm, c = 0.406 nm), rocking curves of about 0.5 degrees at best, quality that degrades above 38 to 42 nm and no critical thickness of 80 nm for STA on STO [C-002]; the earlier STA/STO study notes that the bulk lattice parameter of STA is not well known [C-001].

**Assessment.** Sound for the main structural statements, with gaps of detail. The map, the phi-scan, the absence of other reflections and the trend of c with oxygen pressure are standard and correctly read (A-01, A-05, A-07 and A-08 are Supported). Gaps: the film behind Fig. 1(e) is not named and its c = 4.046 angstrom lies outside the 4.02 to 4.04 angstrom range quoted for the series, and the error bars of Fig. S4 are drawn but not defined (A-03); in Fig. 1(a) the STA peaks are about 2 to 3 degrees wide in 2theta (a coherence length of 3 to 4 nm) against a rocking curve of 0.08 degrees, and the caption does not say whether the curve is smoothed or fitted; the rocking curve is six times narrower than the best values in [30], on another substrate, so "comparable" is loose (A-06); the text gives the direction of c against growth temperature the wrong way round (A-12); the strain is the upper end of a range of -1.7 to -2.5 % (A-02); the critical thickness is not in [30] (A-04); and the reading of c as improved crystallinity has no crystallinity measure behind it (A-13).

**Claims affected.** A-01 to A-08, A-12, A-13.

**What would close it.** Sample identification for every panel, raw scans with a fine-step theta-2theta and the bare substrate's rocking curve, c and widths with defined uncertainties for several samples, a measured bulk or relaxed lattice parameter, and the corrected text and source.

## Topic 2: X-ray photoelectron spectroscopy and the link between Ta4+ and carriers

**What the paper does.** XPS at room temperature with the energy scale set on the adventitious C 1s line at 284.8 eV; Ta 4f spectra fitted with Lorentzian-asymmetric doublets, Ta5+ at about 26.5 and 28.4 eV and Ta4+ at about 24.9 and 26.8 eV, with all widths held equal and the 4f7/2 to 4f5/2 intensity ratio fixed at 4:3 (Sec. III.A, p. 4). The Ta4+ fraction is 5.7, 7.9 and 10.7 % at 3e-3, 3e-4 and 3e-5 torr (Fig. 2, p. 5). A survey spectrum of one film (Fig. S6(a), p. 20) is read as showing "stoichiometric Sr, Ta, and O without extraneous secondary phases", and the pressure as "a precise method" of controlling Ta4+/Ta5+ and carrier density.

**What standard practice requires.** A fitted Ta4+ fraction needs a stated background, a fit uncertainty and some estimate of how the split depends on the model, and a surface-sensitive survey spectrum cannot show bulk stoichiometry or phase purity. No source was read for these points (unverified judgement; general practice of core-level fitting).

**Assessment.** Gap. The constraints are stated, which is to the paper's credit, and the rise of Ta4+ with falling pressure is a fair reading of three points. The arithmetic of one electron per Ta4+ ion is consistent with the Hall density of one film (10.7 % of 1.55e22 cm-3 is 1.7e21 cm-3, against 2e21; A-10 is Supported). The gaps are the background and the uncertainty of the fractions; the Ta4+ 4f5/2 component (about 26.8 eV) lies within 0.3 eV of the Ta5+ 4f7/2 component (about 26.5 eV), so the split depends on the model; there is one film per pressure; the survey gives no atomic ratios and cannot establish stoichiometry (A-09); and between 3e-4 and 3e-5 torr the Ta4+ fraction changes by a factor of 1.35 while the resistivity changes by 2.6 orders of magnitude at 300 K and 4.7 orders at 2 K, so the fraction is not the only variable. Hall data exist only at the optimum, so "precise" control of the carrier density is not shown (A-11). XPS also probes only the top few nanometres and finds 89 % Ta5+ even in the best film.

**Claims affected.** A-09 to A-11.

**What would close it.** Fit background and uncertainties, more films and pressures, atomic ratios with a depth profile, and the Hall density at each pressure.

## Topic 3: Resistivity, residual resistivity ratio and Fermi-liquid fits

**What the paper does.** Resistivity from 2 to 300 K for two pressures, two growth temperatures and six thicknesses (Fig. 3, p. 6); a residual resistivity ratio RRR = rho(300 K)/rho(2 K) from 31 to 3897; the form rho0 + A T^2 + B T^3 fitted over 2 to 200 K in the text and 2 to 250 K in Sec. S5, with Table S1 and Fig. S7; the statement that no film shows a low-temperature upturn; resistivities called "nominal", that is computed with the nominal thickness (Sec. III.B, pp. 5 to 6).

**What standard practice requires.** The fit values and range must be the same in text and table, with uncertainties. [41] reports for SrNbO3 on KTaO3 rho(300 K) = 28 micro-ohm cm and a dominant T^2 term (T* = 180 K), which implies A of order 3e-4 micro-ohm cm K-2 [C-009]. [42] shows that electron-phonon scattering gives a T^2 resistivity in SrMoO3, SrWO3, SrTaO3, SrNbO3 and SrVO3, so a T^2 law alone does not identify electron-electron scattering [C-010]. The earlier STA/STO study reports rho(2 K) near 8e-9 ohm cm with RRR near 1e4, and about 1e-4 ohm cm, almost independent of temperature, for STA on insulating GdScO3 [C-001].

**Assessment.** Gap in the fits and their reading; the measurement itself is sound. The resistivities, their steep dependence on pressure and the low-temperature value are as plotted (B-01 is Supported). Gaps: the pressure effect is five orders in the text, four orders in the caption and 4.7 (2 K) or 2.6 (300 K) orders in the figure (B-02); the film grown at 3e-4 torr rises by about 25 % on cooling in Fig. 3(a), against "complete absence of any low-temperature resistivity upturns" (B-07); the main-text rho0, A and B are not a row of Table S1, the table reproduces the plotted resistivity at 250 K for three of the six films only, the fit range differs and the fifth film is labelled 44.6 nm in Table S1 and Fig. S7 but 41.2 nm elsewhere (B-08); the crossover temperature A/B is 17 to 19 K for three films, so "dominant T^2" fails above about 18 K, and the cited source assigns a T^2 law to electron-phonon scattering (B-09); the optimum (3e-5 torr, 750 degrees C) is at the edge of the conditions explored (B-04); RRR is only a rough guide to defects (B-03); and for thicknesses of 11.4 nm and above the sheet resistance hardly depends on thickness (0.027 to 0.047 ohm at 2 K), while n times t is the same for the two films with Hall data (Fig. S9(c)), so the nominal thickness is not the conducting thickness (B-05, B-06).

**Claims affected.** B-01 to B-09.

**What would close it.** One set of fit values with ranges and uncertainties, the sheet conductance against thickness, an explanation of the 3e-4 torr curve, a bare-substrate control, and a calculation of the phonon contribution.

## Topic 4: Contacts, geometry and the magnetoresistance and Hall measurements

**What the paper does.** Aluminium wires "ultrasonically bonding ... directly to the film surface" are said to give Ohmic contacts; four-terminal magnetoresistance and Hall measurements were made on "co-deposited bar-shaped (linear geometry) and square (van der Pauw geometry) samples" in a 9 T cryostat (Sec. II, p. 2), with the field perpendicular to the film. The magnetoresistance is symmetrised in field and the Hall resistance antisymmetrised (pp. 7 and 8). Magnetoresistance is shown for four of the six films at 2 to 50 K (Fig. 4, p. 7); the linear Hall response at 100 to 300 K is in Fig. 6(b) and Fig. S9.

**What standard practice requires.** The earlier STA study bonded aluminium wires in the same way and states that Ohmic contacts were confirmed down to the lowest temperature, with van der Pauw measurements from 2 to 300 K [C-002]; the earlier STA/STO study used indium contacts in the van der Pauw geometry [C-001]. For a film on a conducting substrate the current, the dimensions and the layers reached by the contacts should be stated, and a claim for the series should be shown for every film over the range the analysis uses.

**Assessment.** Sound for the headline magnitude, with gaps of documentation. The 1225 % at 2 K and 9 T of the 11.4 nm film is a direct reading in a standard geometry, the traces are symmetrised as stated, and the four panels of Fig. 4 differ in shape and amplitude as independent measurements should (C-01 and E-01 are Supported). Gaps: no current-voltage check of ohmicity and no statement that bonded wires do not reach the interface; currents, dimensions and geometry factors are not given, nor which geometry gave which figure; the 8.3 and 56.8 nm films and all fields above 50 K are missing (C-03, C-05); the "tenfold" ratio is 3.6 to 6.9 from the paper's own panels (C-02); the comparison with earlier work overlooks that [28] reports about 4e4 % at 9 T for STA/STO and [43] up to 1.5e5 % for SrNbO3/STO (C-04); there is one sample per thickness and one field direction.

**Claims affected.** C-01 to C-05, D-01, E-01.

**What would close it.** Current-voltage curves and a statement of current, dimensions and geometry, the whole magnetoresistance set to 300 K with a Kohler plot, repeat samples and field-angle data.

## Topic 5: Weak-antilocalization analysis with the Hikami-Larkin-Nagaoka expression

**What the paper does.** Eq. (2), the Hikami-Larkin-Nagaoka expression with a prefactor alpha, characteristic fields B_phi and B_SO and a quadratic term D B^2, fitted to the magnetoconductance (in S per micrometre) from 0 to 5 T at 2 to 50 K for the 22.3 nm film (Fig. 5(a)) and for the 11.4, 32.5 and 41.2 nm films (Fig. S8); B_phi, B_SO, l_phi and l_so against temperature in Fig. 5(b), (c), (e), (f). The fitted alpha is about 1e6, described as "commonly observed in multi-channel 3D conductors" (Sec. III.B, p. 8).

**What standard practice requires.** The expression is a two-dimensional, diffusive-regime theory [C-019, abstract only]. Earlier oxide-interface work writes the correction in units of e^2/(pi h) with a prefactor of order one [C-007, C-006], finds the diffusive regime to hold up to 4 T where the mean free path is a few nanometres [C-007], and requires the field to be far below B_e, about 100 T in that system [C-008]. [55] reports B_SO of 0.35 to 0.65 T and B_phi of 0.15 to 0.25 T, with B_phi rising linearly in temperature [C-006]. A test of dimensionality (field angle), a fit restricted to low field, residuals and parameter uncertainties are expected.

**Assessment.** Gap, and the most serious one in the paper. The low-field cusp is real, linear in |B| and film- and temperature-dependent (E-01 is Supported). The fit, however, needs alpha of about 1e6 (9e5 for the 22.3 nm film, 2.5e6 for the 11.4 nm film), five to six orders from order one; the fitted change is 45 to 90 % of the whole film conductivity, which is the size of a classical magnetoconductance and not of e^2/(pi h) = 1.2e-5 S; the paper's own transport gives mean free paths of 250 nm or more, far above the fitted l_phi of 30 to 35 nm, and B_e of 2 to 3 mT or less, so the 5 T range lies outside the diffusive regime; and l_phi falls below the film thickness above about 15 K, so the two-dimensional form is not shown to apply (E-02, E-03). Four free parameters describe smooth monotonic curves, and on the plotted scale the sub-0.5 T region where weak antilocalization would sit is a few percent of the axis (E-04). B_SO has spikes of 10.1 T and 5.1 T at 12 K (E-07); the plotted fits of l_phi(T) fall by factors of 3.4 to 4.1 from 10 to 50 K, an exponent of 0.75 to 0.9 and not the stated 0.5 (E-10); B_phi rises 10 to 24 times over the same range (E-11); and no residuals, uncertainties or angle dependence are given.

**Claims affected.** E-02 to E-11, F-06.

**What would close it.** A fit of the sub-0.3 T window in units of e^2/(pi h) with an order-one prefactor, with residuals and uncertainties, a comparison with a model without the quantum terms, and the field-angle and thickness dependence.

## Topic 6: From the spin-orbit length to a Rashba parameter, and the comparison

**What the paper does.** alpha_R = hbar^2/(2 m l_SO), with l_SO from B_SO, gives alpha_R of about 1.2e-12 eV m (Sec. III.B, p. 8; Fig. 5(f) shows l_so of 11.4 to 12.1 nm at 2 K). The value is compared with 1.0e-12 eV m for SrNbO3 [30, 59], said to exceed other metallic oxide films, and set in Fig. 5(d) (eV nm, logarithmic axis) among twelve systems, with the conclusion that STA hosts "one of the largest" values among oxide interfaces.

**What standard practice requires.** A stated effective mass, temperature and film, and a test of the spin-relaxation mechanism, for example that the spin-orbit rate scales with the scattering time, before a Rashba parameter is deduced [C-003]. [59] takes m = 2.76 m0 with the Dyakonov-Perel rate [C-003]; [30] takes m = 2.8 m0 "assuming a parabolic band structure and a single spin winding" [C-002]; [56] writes a form that differs by a factor of the square root of two [C-007]. A ranking needs a table of benchmark values with sources, methods and conditions. CaZrO3/SrTiO3 is reported at 12 to 15e-12 eV m (abstract only) [C-015].

**Assessment.** Gap. The mass is not stated: 1.2e-12 eV m needs m times l_SO of about 32 nm m0, which is about 2.8 m0 for 11.5 nm, whereas the free-electron mass would give 3.3e-12 eV m for that length; over the plotted l_so (4.0 to 12.1 nm) the relation gives 1.1 to 3.4e-12 eV m, a factor of three that a single number hides (F-01, F-02). The mechanism is not tested, the length comes from the fit of Topic 5, and the location at the interface is assumed (Topic 7). The splitting 2 alpha k_F, about 3 meV for the 2DEG and 9 meV for the film, is never given (F-06). The numerical comparison with SrNbO3 is fair (F-03), but "exceeds values reported in other metallic oxide thin films" fails against the SrNbO3 value and against the STA range of [30] (F-04). In the paper's own Fig. 5(d), STA is the fifth of seven oxide systems, below CaZrO3/STO, EuO/KTO, Al/KTO and LaAlO3/STO, and the cited sources place 1e-12 eV m among, not above, oxide-interface values (F-05); the "SrNbO3/STO" point conflicts with [59], whose films are on LSAT, and [59] is not in the caption's source list (F-03).

**Claims affected.** F-01 to F-07, G-03, G-04.

**What would close it.** A stated mass with its source and uncertainty, a mechanism test, a direct probe of the splitting (spin-resolved photoemission, beating of quantum oscillations or gate dependence) and a benchmark table.

## Topic 7: Multi-carrier Hall fit and the separation of the channels (a cross-technique check)

**What the paper does.** A three-channel model (film, interfacial 2DEG, substrate; Eqs. (3) and (4), Sec. III.B, p. 10) is fitted to R_xy(B) at 2 to 20 K for two films. Of six parameters it fixes the film density and mobility at their 300 K values (about 2e21 cm-3 and 25 cm^2 V-1 s-1) and the substrate mobility at about 1000, and leaves the 2DEG density and mobility and the substrate density free; the 2DEG is set to be hole-like in Eq. (4). The results are a 2DEG mobility of about 3000 cm^2 V-1 s-1 (3050 for 11.4 nm and 2920 for 32.5 nm at 2 K) and a substrate density of about 1e16 cm-3. R_xy(B) is shown for the 11.4 nm film only (Fig. 6(a)).

**What standard practice requires.** The free parameters must be fewer than the independent features of R_xx(B) and R_xy(B), and both curves should be fitted together [C-011]. The earlier STA/STO fit reduced six parameters to three with independent measurements of STA on insulating GdScO3, called the result semi-qualitative and noted that two parameter sets fit equally well [C-001]. A mobility-spectrum analysis finds densities and mobilities without assuming the number of carriers (abstract only) [C-022]. Doped SrTiO3 reaches mobilities of 22 000 cm^2 V-1 s-1 at 4.2 K [C-016].

**Assessment.** Gap, and central to the headline. Only R_xy is fitted, with three free parameters for a smooth monotonic curve and no residuals or uncertainties. The cross-checks between techniques fail: the three channels give a zero-field sheet conductance of 0.10 S against about 32 S measured (a factor of about 310) and a 9 T magnetoresistance of 35 % against 1220 %; the film mobility fixed at its 300 K value contradicts the film's own resistivity, which at constant density implies about 8e4 cm^2 V-1 s-1 at 2 K, about 3250 times the fixed value; and the fitted 2DEG carries about 0.03 to 0.05 % of the current, while the magnetoconductance attributed to the interface in Topic 5 is 1500 to 2000 times the conductance of that 2DEG (D-06, D-09, F-07). The hole-like sign is an input, not a result (D-09); n_2DEG at 20 K is 3.0 (11.4 nm) and 4.4 (32.5 nm) times its value at 2 K, not the "slight decrease with cooling" of the text (D-08); the 32.5 nm film's R_xy is not shown (D-10); and a similar mobility and spin-orbit length in films of different thickness do not separate an interface from a film origin (F-07). The non-linearity itself is real and needs carriers or bands of both signs (D-04).

**Claims affected.** D-04 to D-12, F-07, G-04.

**What would close it.** A joint R_xx and R_xy fit with bounds, parameter scans and uncertainties, a mobility-spectrum analysis, a film on an insulating substrate and a bare substrate, and angle and thickness dependence.

## Topic 8: Controls, replication and uncertainty across the paper

**What the paper does.** No bare SrTiO3 substrate with the same thermal history and no film on an insulating substrate; one sample per condition (the number is not stated); no uncertainty on any fitted parameter or lattice constant, and error bars in Fig. S4 that are drawn but not defined; films that differ by technique without explanation (XPS on three films at three pressures, magnetoresistance on four of six films, weak-antilocalization fits on four, Hall fits on two); a pressure range in Sec. II (1e-5 to 1e-3 torr) that differs from the one used in the results (3e-5 to 3e-3 torr). The paper itself says that transport includes "an oxygen-deficient bulk STO substrate" (Sec. III.B, p. 5).

**What standard practice requires.** The earlier STA studies separated film from substrate and interface with insulating substrates (GdScO3 [C-001]; LSAT, "to exclude interface conduction" [C-002]), and a SrNbO3 study warns that SrTiO3 substrates "might have become conductive under reductive growth conditions" [C-009]. Replicates and uncertainties on every fitted quantity are expected where values are compared across thicknesses.

**Assessment.** Gap. The paper acknowledges a conducting substrate, yet no measurement separates substrate, film and interface, so each headline that locates an effect at the interface lacks its control (D-09, F-07). The processing steps chain without uncertainty: symmetrisation, a fit of B_phi and B_SO, then lengths, then alpha_R, so a failure in the fit passes unchanged into the final number (F-02). Single samples leave the thickness trends open to growth-to-growth variation (B-05, C-03).

**Claims affected.** A-03, B-05, B-06, C-01, C-03, D-09, E-04, F-02, F-07.

**What would close it.** A control sample, repeat samples, and uncertainties carried to the final values.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** "The data ... are available from the corresponding author upon reasonable request" (Data availability, p. 10); no code. The supplement (Sections S1 to S7, Figs. S1 to S9, Table S1) is inside the same 24-page PDF and contains every item the text points to; no ancillary files are on arXiv.

**What standard practice requires.** Core card C-AVAILABILITY: data in a repository with an identifier or a stated reason why not, and an analysis described well enough to write it again.

**Assessment.** Gap for data and code; sound for the supplement, which is complete for what the text cites. Missing, though a reader would look for them: low-temperature Hall curves of the 32.5 nm film, weak-antilocalization fits of the 8.3 and 56.8 nm films (those of the 11.4, 32.5 and 41.2 nm films are in Fig. S8 and that of the 22.3 nm film in Fig. 5(a)), the magnetoresistance of the 8.3 and 56.8 nm films and above 50 K, tables of fit parameters with uncertainties, and any control sample.

**Claims affected.** None; the registry carries no claim on availability.

**What would close it.** A deposit of the raw and processed data and of the fitting scripts, together with the missing items.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available and located | departs | Topic 9 |
| P-2 | Analysis code or full detail | departs | Topics 5, 7, 9 |
| P-3 | Uncertainty on each quantity | departs | Topics 1 to 8; 18 claims, among them A-02, C-01, D-06, E-04, F-02 |
| P-4 | Uncertainty carried to derived values | departs | Topics 6 to 8; A-09, D-06, F-01, F-02 |
| P-5 | Instrument calibration described | not enough detail to tell | Topics 1, 2, 4 (thickness calibration and XPS energy scale are stated; currents, dimensions and geometry factors are not) |
| P-6 | A control without the effect | departs | Topics 7, 8; B-04, B-06, C-01, D-09, F-07 |
| P-7 | Alternatives tested by measurement | departs | Topics 3, 5, 7, 8; 16 claims, among them B-09, D-09, E-02, F-06, F-07 |
| P-8 | Every processing step described | departs | Topics 1, 2, 5; A-01, A-05, A-10, E-03 |
| P-9 | Raw data shown or available | departs | Topics 4, 7; C-05, D-10 |
| P-10 | Robustness to processing choices | departs | Topics 5, 7; D-06, E-04 |
| P-11 | Evidence in proportion to wording | departs | Topics 2, 5, 7; A-11, D-09, E-02, F-06, G-04 and three more |
| P-12 | Independent lines of evidence | departs | Topics 5, 6, 7; D-09, E-02, F-06, F-07, G-04 and five more |
| P-13 | Conclusions match results | departs | Topic 6; E-02, F-06, G-02 to G-05 |
| P-14 | Values beyond limits discussed | departs | Topics 5, 6, 7; A-06, D-09, D-11, F-05 and seven more |
| P-15 | Same value everywhere | departs | Topics 1, 3, 5; 15 claims, among them A-12, B-07, B-08, E-10, F-05 |
| P-16 | Numbers can be recomputed | departs | Topics 1, 3, 6, 7; 14 claims, among them A-02, B-08, C-02, E-03, F-02 |
| P-17 | Figures show what text says | departs | Topics 1, 3, 5, 6; 16 claims, among them A-06, A-12, B-07, E-10, F-05 |
| P-18 | Separate panels, separate data | complies | Topic 4 (Figs. 3 to 6, S8 and S9 viewed as page images: the panels differ; no image analysis was done) |
| P-19 | Independent samples stated | departs | Topics 4, 8; A-01, A-03, B-05, C-01, C-03, D-01, D-09, D-10 |
| P-20 | Effect sizes with intervals | departs | Topic 8; A-11, C-02 |
| P-21 | Analysis choices disclosed | departs | Topics 2, 4, 8; A-10, C-03, C-05, D-06, E-04, F-02 |
| P-22 | Scatter fits the measurement | not enough detail to tell | Topic 5; E-04, E-07, E-10 |
| P-23 | HLN diffusive regime holds | departs | Topic 5; E-02, E-03, E-04, E-11, F-02 |
| P-24 | Prefactor of order one | departs | Topic 5; E-02, E-03, E-05, F-02 |
| P-25 | Spin-relaxation mechanism tested | departs | Topic 6; F-01, F-02 |
| P-26 | Mass, temperature, film stated | departs | Topic 6; F-01, F-02 |
| P-27 | Dimensionality and location shown | departs | Topics 5, 7; E-02, F-07 |
| P-28 | Multi-carrier fit well posed | departs | Topic 7; D-06, D-07, D-09 |
| P-29 | Channels reproduce conductance and MR | departs | Topic 7; D-06, D-09 |
| P-30 | Substrate, film, interface separated | departs | Topics 7, 8; D-09, F-07 |

## Effect on verdicts

No verdict changed. The cross-technique checks of Topic 7 and the chaining of Topic 8 were already built into the Phase 3 verdicts on D-06, D-09, E-03, F-02 and F-07, and the other topics repeat points already recorded in the Phase 3 files.
