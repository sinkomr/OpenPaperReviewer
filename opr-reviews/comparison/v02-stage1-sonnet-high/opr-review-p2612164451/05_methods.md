# Phase 5: Methods deep-dive

## Topic 1: Film growth and structural characterisation

**What the paper does.** PLD from a Sr2Ta2O7 target (powder XRD against a reference pattern, Supp. S1), TiO2-terminated STO substrates (AFM terraces of 0.4 nm, Supp. S2), a growth series in pO2 and Td, thickness by XRR, theta-2theta, rocking curve, phi scan and RSM on a SmartLab diffractometer, and AFM and XPS (pp. 2-4; Supp. S1-S6).

**What standard practice requires.** Phase identification and strain state shown for the films measured, with thickness fixed by an independent method and instrument resolution stated. For these STA films, [30] (C-001) used cross-sectional TEM as well as XRD, because the metastable Ta4+ perovskite can degrade.

**Assessment.** Sound for what it shows: epitaxy, phase, coherent strain for one mapped film, and narrow rocking curves are documented (A-01, A-02, A-03, A-06). Gaps: the RSM thickness is not stated, no cross-sectional TEM or interface characterisation is shown (intermixing or oxygen-vacancy layers at the STA/STO interface are not examined), and the instrument resolution for the 0.08 deg width is not given. The 750 C growth in a reducing atmosphere also reduces the STO substrate, a fact the paper uses but never measures.

**Claims affected.** A-04, A-05 (citation points), C-10.

**What would close it.** Cross-sectional TEM/EELS at the interface, RSM of each film, and a bare STO substrate heated under the same conditions.

## Topic 2: XPS valence analysis

**What the paper does.** Ta 4f fits with two doublets, equal FWHM and a 4:3 area ratio, giving 5.6-10.7% Ta4+ (Fig. 2); Sr 3d and O 1s in Supp. S4.

**What standard practice requires.** Fit uncertainty, probing depth and surface-layer treatment for a surface-sensitive technique used to describe a film; a check that carrier density follows the valence.

**Assessment.** Gap, with a favourable consistency check. No uncertainty or depth is given, and surface oxidation of the metastable phase would make Ta4+ look smaller. The Hall density agrees with 10.7% Ta4+ within 1.2 times for one film (A-09, 07_verification.md). Ad hoc item P-30 is answered "not enough detail to tell".

**Claims affected.** A-07, A-08, A-09, B-04.

**What would close it.** Fit uncertainties, a depth profile or a thickness series in XPS, and a stated sample thickness.

## Topic 3: Zero-field transport and what "resistivity" measures

**What the paper does.** Four-terminal measurements on "bar-shaped and square" samples, resistivity from 2 to 300 K (Fig. 3), RRR, and a rho0 + AT^2 + BT^3 fit (Table S1). Values near 1e-8 to 1e-7 ohm cm at 2 K are called "nominal" once (p. 5).

**What standard practice requires.** For a film on a conducting or semiconducting substrate, a statement that the quantity is a sheet resistance times thickness and that the substrate and interface carry current in parallel; geometry, current and a film-only control. [28] (C-002) makes exactly this point and shows STA on an insulating substrate with an RRR of a few.

**Assessment.** Gap. The paper later argues for parallel conduction, but treats rho(T), RRR (B-03), the Fermi-liquid fit (B-07), A and B as properties of the STA layer. Table S1 and the main text disagree (B-07). The film with RRR 3897 is not identified by thickness. No uncertainty is given on any fitted coefficient.

**Claims affected.** B-02, B-03, B-05, B-06, B-07, B-08.

**What would close it.** A control series on an insulating substrate; geometry and current stated; a table of rho_300K, rho_2K, RRR and fit coefficients with uncertainties per film.

## Topic 4: Magnetoresistance and Hall measurements

**What the paper does.** Symmetrised MR and antisymmetrised Hall data at 2-300 K to 9 T (Figs. 4, 6, S9), single-band n and mu at high temperature (n of about 2e21 and 0.7e21 cm^-3; mu of 25-1060 cm2/Vs), non-linear Hall at low temperature.

**What standard practice requires.** Geometry factors, thickness, and a cross-check between Hall and zero-field resistivity.

**Assessment.** Sound where the data are simple (the high-temperature Hall data recompute from the plotted Rxy to the quoted n, C-05). The low-temperature data raise a consistency problem: |Rxy| = 7.5 ohm at 9 T against a sheet resistance of 0.03 ohm, i.e. a Hall angle of the order of 240 against the zero-field resistance (mu_H of order 3e5 cm2/Vs), while MR at 9 T is only 12 times the zero-field value. This is not discussed.

**Claims affected.** C-01, C-05, C-06, C-07, C-08.

**What would close it.** Report R_xx(B) and R_xy(B) together, with geometry and thickness.

## Topic 5: The three-carrier Hall fit

**What the paper does.** Eqs. (3)-(4); n_STA, mu_STA from room temperature and mu_STO = 1000 cm2/Vs fixed; n_2DEG, mu_2DEG, n_STO fitted; the 2DEG sign assigned as hole-like (p. 10).

**What standard practice requires.** A mobility-spectrum or joint R_xx/R_xy fit, parameter uncertainties, sensitivity to fixed values, and an independent determination of each channel (C-010 for the mobility spectrum approach, abstract level; [28] C-002 for the authors' precedent, which calls its own analysis "semi-qualitative").

**Assessment.** Gap, and the central one for the 2DEG claim. The fixed mu_STA is the 300 K value while Fig. S9(b) shows it rising 30- to 40-fold by 100 K (C-08); the model's total conductance is about 0.1 S against 32 S measured; the sign of the 2DEG is chosen; n_2DEG and mu_2DEG come without uncertainties and n_2DEG is not smooth (C-12). The same approach is taken from [28] without its caveat.

**Claims affected.** C-07, C-08, C-09, C-10, C-11, C-12, C-13, C-14, E-01.

**What would close it.** A joint fit of R_xx(B) and R_xy(B) with free parameters and bounds, reported uncertainties, a bare STO control and an STA film on an insulating substrate.

## Topic 6: WAL analysis with the HLN formula

**What the paper does.** HLN (Eq. 2) with a free prefactor of about 1e6, a free B^2 term, fitted to Delta sigma_xx = sigma_xx(B) - sigma_xx(0) with sigma_xx from rho_xx and rho_yx, over 0-5 T and 2-50 K; B_phi and B_so converted to l_phi and l_so (pp. 7-8).

**What standard practice requires.** The 2D formula with a prefactor of order one on a magnetoconductance of the scale e^2/(pi h) per sheet, a fit range below B_so, the classical magnetoresistance handled as a small term, and parameters with uncertainties ([30] C-001, [56] C-006, [55] C-007; the theory in [45] C-005 is for 2D systems).

**Assessment.** Gap, and the most serious one. The fitted Delta sigma is 1e4 to 1e6 times a quantum correction (D-01); the prefactor absorbs the difference (D-02); the Hall angle enters sigma_xx directly; no field-angle test is shown. B_phi, B_so, l_phi, l_so, the T^-0.5 exponent and alpha_R all inherit this.

**Claims affected.** D-01, D-02, D-03, D-04, D-05, D-06, D-07, D-08, D-09, E-01.

**What would close it.** Low-field magnetoconductance after removing the classical term (tilt angle or parallel field), with a prefactor near one and quoted uncertainties.

## Topic 7: Extraction and benchmarking of alpha_R

**What the paper does.** alpha_R = hbar^2/(2 m l_so) with no mass, film or temperature stated; a benchmark in Fig. 5(d) (p. 8).

**What standard practice requires.** A stated mass, uncertainty and temperature; a like-for-like benchmark with correct labels ([30] C-001 and [59] C-003 use m of 2.8 m0 and state their films and substrates).

**Assessment.** Gap. With m = 2.8 m0 and l_so of about 11 nm the value follows, with m0 it would be about 3 times larger. The benchmark figure puts STA below three oxide interfaces and the SrNbO3 point is labelled "STO" while [59] uses LSAT (D-10, D-11, D-12).

**Claims affected.** D-08, D-09, D-10, D-11, D-12.

**What would close it.** The mass and its source; a corrected, cited benchmark table.

## Topic 8: Consistency between techniques

**What the paper does.** Not attempted; each technique is interpreted by itself.

**What standard practice requires.** Quantities obtained in different ways should agree in scale: Hall conductance against rho_xx, MR against mobility, Hall n against XPS valence, and the thickness series against each other.

**Assessment.** Mixed. Hall n agrees with the Ta4+ fraction in order of magnitude (sound). Sheet conductance, Hall angle and MR do not agree (Topics 4, 5, 6). Thicknesses are labelled inconsistently (8.3/8.6, 41.2/44.6, 56.8/56.2, 11.4/11 nm; Q-11), and some statements disagree with figures (S4b, 6d, 3a caption).

**Claims affected.** B-02, B-05, C-12, A-03.

**What would close it.** A single table of per-film quantities (thickness, rho, RRR, n, mu, MR) and an explicit consistency check.

## Topic 9: Statistics, uncertainty and replication

**What the paper does.** One sample per thickness for each measurement appears to be shown; no uncertainties on MR, n, mu, B_phi, B_so, l, alpha_R, A, B or the Ta4+ fraction; no repeat samples.

**What standard practice requires.** Uncertainties from the fits (propagated into l and alpha_R) and replicate films for headline values (JCGM-style reporting, P-3, P-4, P-20).

**Assessment.** Gap. Every headline number is a single-sample value without error bars. Statistics are not otherwise at issue for this kind of measurement.

**Claims affected.** C-01, C-11, D-08, D-09.

**What would close it.** Fit uncertainties and at least two films per headline condition.

## Topic 10: Availability of data and code

**What the paper does.** "Available from the corresponding author upon reasonable request"; no code. Supplementary material is included in the PDF.

**What standard practice requires.** A repository or a stated reason, and fit scripts when analysis choices (fixed values, fit window, mass) decide the result.

**Assessment.** Gap. The decisive analysis choices (fixed values, fit window, mass, prefactor) are partly unstated, and the raw R_xx and R_xy traces are not available.

**Claims affected.** C-08, D-02, D-08.

**What would close it.** Deposit the raw traces and fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 10 |
| P-2 | Analysis precise enough to repeat | departs | C-08, D-02, D-08; Topics 5-7 |
| P-3 | Uncertainty on headline quantities | departs | A-05, A-07, C-01, D-08; Topic 9 |
| P-4 | Uncertainties carried into l and alpha_R | departs | D-08; Topic 9 |
| P-5 | Calibration described | not enough detail to tell | A-01, A-02; Topic 1 |
| P-6 | Control where effect should be absent | departs | B-06, C-07, C-10, C-11 |
| P-8 | Alternatives tested by measurement | departs | C-07, C-11, D-09 |
| P-9 | Processing steps described | complies in part | D-01 (sigma_xx definition and quadratic term given; fit window and values not) |
| P-10 | Raw traces available | not enough detail to tell | C-04, D-01 |
| P-11 | Robustness to fit window and quadratic term | departs | D-01, D-03 |
| P-12 | Evidence proportional to tier-3 claims | departs | C-11, D-09, D-10, E-01 |
| P-13 | Independent lines of evidence | departs | C-11, D-09, E-01 |
| P-14 | Conclusions matched to results | departs | D-06, E-01; abstract vs Fig. 5(d) |
| P-15 | Values beyond established limits | complies | D-10, D-11 (the claim to rank high is the issue, not an excessive value) |
| P-16 | Same quantity, same value | departs | A-03, B-02, B-07, D-12; Topic 8 |
| P-17 | Derived numbers recompute | complies in part | A-02, A-09, C-05 recompute; C-08, D-08 depend on unstated inputs |
| P-18 | Figures show what the text says | departs | B-08, C-12, D-05, D-10, D-11 |
| P-19 | Separate measurements are different data | complies | Figs. 4, 5, S8 show distinct curves; no duplication seen |
| P-20 | Number of independent samples stated | departs | A-01, C-01; Topic 9 |
| P-21 | Effect sizes with uncertainties | departs | C-09, D-03, D-07 |
| P-22 | Analysis choices disclosed | departs | C-08, D-08 |
| P-23 | Scatter fits the measurement | not enough detail to tell | C-09, C-12, D-03 (n_2DEG shows jumps; fitted curves overlay smooth data) |
| P-24 | WAL magnitude at quantum scale, fit range | departs | D-01, D-02 |
| P-25 | Mass, film, temperature for alpha_R | departs | D-08, D-09 |
| P-26 | l_phi exponent and 2D condition | departs | D-06, D-07 |
| P-27 | Multi-carrier fit constraints and consistency | departs | C-07, C-08, C-11 |
| P-28 | Interface attribution measured | departs | C-11, C-15, D-09 |
| P-29 | Fermi-liquid T^2 against T^3 | departs | B-07 |
| P-30 | Ta4+ fraction and bulk valence | not enough detail to tell | A-07, A-09 |

## Effect on verdicts

No verdict changed.
