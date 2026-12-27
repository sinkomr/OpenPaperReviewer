# Phase 5: Methods deep-dive

## Topic 1: Structural characterization (XRD, XRR, RSM, AFM)

**What the paper does.** theta-2theta, rocking curve, phi-scan and one RSM on a 41.2 nm film (Fig. 1a, c, d, e); rocking-curve FWHM for six thicknesses (Fig. 1f, S4c); c(thickness), c(Td), c(pO2) (Fig. S4); XRR for thickness (Fig. 1b); AFM roughness (Fig. S5). Sec. II, III.A.

**What standard practice requires.** Strain state shown by RSMs for the thickness range used, uncertainty on lattice parameters, and an independent check on thickness. The insulating-substrate STA study [C-001] used TEM and a profiler for thickness.

**Assessment.** Sound for epitaxy and surface smoothness; gap for strain across thicknesses (one RSM), dislocation density (none measured), and thickness (XRR fit for one film shown). The main-text statement about c against Td reverses Fig. S4b (A-08), and the "~80 nm critical thickness" comes from a source that does not contain it (A-04).

**Claims affected.** A-01 to A-04, A-08, A-09.

**What would close it.** RSMs at the thinnest and thickest films, lattice parameters with uncertainties, a TEM cross-section.

## Topic 2: Chemical characterization (XPS)

**What the paper does.** Ta 4f spectra for three pO2 at 750 C, fitted with two doublets with equal FWHM and a fixed 4:3 ratio (Fig. 2); survey, Sr 3d and O 1s (Fig. S6). Binding energies referenced to adventitious C 1s.

**What standard practice requires.** Quantified composition with sensitivity factors; awareness that XPS probes the top few nanometres and that air exposure oxidizes reduced Ta; depth profiling or in-situ transfer for valence claims (unverified judgement, P-29).

**Assessment.** Gap. The Ta4+ trend is clear in the fits, but the Ta4+ fraction is small (5.6-10.7%), no uncertainty or air-exposure statement is given, and no Sr:Ta ratio is quoted, which weakens "stoichiometric" (A-07) and the use of XPS to explain transport (A-06, B-09). The Hall density of 2e21 cm^-3 (13% of one electron per cell) is numerically close to the Ta4+ fraction, a consistency the paper does not draw (F-02).

**Claims affected.** A-05 to A-07, B-09, F-02.

**What would close it.** Quantified Sr:Ta:O, XPS with an uncertainty on the Ta4+ fraction, depth-resolved or in-situ data.

## Topic 3: Resistivity, RRR and the identity of the conducting channels

**What the paper does.** rho(T) for pO2, Td and thickness series (Fig. 3); Fermi-liquid polynomial (Eq. 1, Table S1, Fig. S7). One film per condition is shown.

**What standard practice requires.** A control on an insulating substrate to show whether low-temperature conduction is in the film, as in [C-002] and [C-001] (STA on GdScO3 and on LSAT both give a far less conductive, lower-RRR film). With such a control missing, "nominal" resistivities and RRR cannot be assigned to the STA layer.

**Assessment.** Gap. The measurements are plausible and the parallel-channel interpretation is supported by outside controls (B-06), but this paper then analyses the low-temperature resistivity (RRR, ρ0, T^2) as though it were the film's own (B-07, B-08). The RRR of 3897 is for the 8.3 nm film (ρ300/ρ0 from Fig. 3d and Table S1 agrees), while Fig. 3a, b are not labelled with thickness. Table S1 and the main text disagree (B-08).

**Claims affected.** B-01 to B-09.

**What would close it.** An STA film on an insulating substrate in the same growth run; labelled thicknesses in Fig. 3a-b; consistent fit tables.

## Topic 4: Magnetoresistance and Hall data handling

**What the paper does.** MR defined and symmetrized, Rxy antisymmetrized, sigma_xx from rho_xx and rho_yx (Sec. III.B). Field perpendicular to the film. Data to 9 T; MR shown at 2-50 K.

**What standard practice requires.** Both field orientations or at least a statement, a note on current homogeneity (large MR and parallel channels distort geometry-dependent signals), repeated sweeps.

**Assessment.** Sound for the symmetrization steps; gap for geometry (van der Pauw and bar samples are mentioned but not tied to individual figures), for the absence of high-temperature MR data discussed in the text (D-04), and for no in-plane field data.

**Claims affected.** D-01, D-02, D-04, F-01.

**What would close it.** Show which geometry each figure uses; add in-plane field MR; show MR above 50 K.

## Topic 5: The weak-antilocalization (HLN) analysis

**What the paper does.** Delta sigma_xx = sigma_xx(B) - sigma_xx(0) in S/um is fitted with Eq. 2 with free alpha (about 1e6), B_phi, B_so and D, at 2-50 K, up to 5-6 T (Fig. 5, S8). l_phi, l_so from B = hbar/(4 e l^2); alpha_R = hbar^2/(2 m l_SO).

**What standard practice requires.** Sheet magnetoconductance in units of e^2/(pi h) and a prefactor near one [C-005], [C-001]; the HLN/ILP range of validity (field well below the transport field; unverified judgement, P-26); the mass and the mechanism for the alpha_R relation, tested against tau [C-005], [C-006]; classical MR removed or shown to be small.

**Assessment.** Gap, and the gap is large. The analysed magnetoconductance is of the size of the classical MR itself (Delta sigma of -2.7e3 S/um against a zero-field 2.9e3 S/um for the 11.4 nm film), about 1e6 times e^2/(pi h) in sheet terms, so the fit with a free alpha of about 1e6 cannot be read as WAL (D-05, D-06). No low-field zoom, residuals or parameter uncertainties are shown, the mass and film/temperature for alpha_R are not stated (E-07), and l_so is nearly the same at 11.4-41.2 nm, so the interfacial attribution rests on nothing in this analysis (E-08).

**Claims affected.** D-05, D-06, E-01 to E-10, G-01, G-02.

**What would close it.** Fit sheet magnetoconductance below about 0.5 T with alpha constrained near one, show the cusp, subtract or model the classical MR, report uncertainties, state m, and test the mechanism.

## Topic 6: The three-carrier Hall fit

**What the paper does.** Rxy(B) at 2-20 K fitted with Eqs. 3-4; n_STA and mu_STA from 300 K, mu_STO = 1000 fixed; n_2DEG, mu_2DEG, n_STO free; hole sign for the 2DEG assumed (Fig. 6).

**What standard practice requires.** Joint fit of rho_xx(B) and rho_xy(B), with parameter uncertainties and a uniqueness test; the fixed parameters consistent with the same sample's resistivity [C-002 calls its own version semi-qualitative with large errors]; mobility-spectrum analysis as an independent check [60].

**Assessment.** Gap. With mu_STA fixed at 25 cm2/Vs at 2 K while rho falls by RRR of 1e3-4e3 at constant n, the channel conductances sum to under 0.2 S, against about 32 S measured (F-06). The effective Hall mobility from the sample's own Rxy and R_sq is about 3e5 cm2/Vs. The procedure and parameter values repeat those of [28], whose authors call them semi-qualitative. Fig. 6d shows n_2DEG not temperature independent (F-09).

**Claims affected.** F-03 to F-09, G-02.

**What would close it.** A joint fit with the zero-field conductance as constraint, with uncertainties; a measurement sensitive to carrier sign.

## Topic 7: Controls and the interfacial attribution

**What the paper does.** No control sample is reported: no STA on an insulating substrate, no bare STO treated in the same way, no gate, no angle dependence.

**What standard practice requires.** The studies the paper builds on use them: [C-002] (GdScO3 control) and [C-001] (LSAT, chosen to remove interface conduction). A claim about an interface needs a measurement that changes when the interface changes.

**Assessment.** Gap. [C-001] shows alpha_R of 0.9-1.7e-12 eV m in STA with no STO interface, the same size as claimed here for the "interfacial" parameter (E-08).

**Claims affected.** B-06, B-07, E-08, F-05, G-01, G-02.

**What would close it.** The control above, plus a thickness series analysed for a film term and an interface term.

## Topic 8: Statistics, uncertainties and replication

**What the paper does.** One film per condition is shown; no number of samples; no error bars on resistivity, RRR, MR, fit parameters, alpha_R, mu_2DEG or n_2DEG; the extraction does not propagate uncertainties from l_so and mass.

**What standard practice requires.** Stated number of independent samples; uncertainties and fit intervals for each headline quantity; propagation into alpha_R (checklist cards C-UNCERTAINTY and C-STATISTICS).

**Assessment.** Gap. Every quantity in the abstract is stated without an uncertainty.

**Claims affected.** D-01, E-07, F-04, G-01.

**What would close it.** Replicate samples and confidence intervals.

## Topic 9: Consistency between techniques and across the text

**What the paper does.** Mixed thickness lists (41.2 vs 44.6 nm; 8.3 vs 8.6; 56.8 vs 56.2), growth ranges stated twice with different values, "five" vs "four" orders, main-text vs table fit values, c against Td reversed, n_2DEG described as temperature independent, tenfold MR ratio; MR above 50 K not shown; ref. [28] cited twice as [28] and [37].

**What standard practice requires.** One value per quantity; captions and text agreeing; recomputable derived numbers (checklist C-CONSISTENCY).

**Assessment.** Gap. Several items change no conclusion (B-03, A-08), others bear on claims (D-02, F-09).

**Claims affected.** A-08, B-03, B-08, D-02, F-09.

**What would close it.** An edit for consistency.

## Topic 10: Availability

**What the paper does.** Data "available from the corresponding author upon reasonable request"; no code; supplement included; SEM and EDS data referred to but not shown (A-09).

**What standard practice requires.** Repository deposit or a stated reason (FAIR guidance in the core card).

**Assessment.** Gap: data are on request only, fits cannot be redone from the shown data. The supplement itself is substantial and useful.

**Claims affected.** A-09, D-04.

**What would close it.** Deposit of the raw MR and Hall data for the films in Figs. 4-6 and the fit scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 10 |
| P-2 | Analysis repeatable | departs | Topics 5, 6; E-07, F-06 |
| P-3 | Uncertainties stated | departs | Topic 8; E-07, F-04 |
| P-4 | Uncertainties propagated | departs | Topic 8; E-07, F-04, F-06 |
| P-5 | Calibration described | not enough detail to tell | Topic 1 (thickness by XRR only for one film shown) |
| P-6 | Control where effect absent | departs | Topic 7; B-06, E-08 |
| P-7 | Randomization/blinding | not applicable (materials measurement) | Topic 8 |
| P-8 | Alternatives tested | departs | D-05, E-08, F-05; Topic 7 |
| P-9 | Processing steps described | departs | Topics 4, 5; D-05 (fit range and algorithm not stated) |
| P-10 | Unprocessed data shown | departs | D-04, D-05, A-09 |
| P-11 | Robustness to processing | departs | E-06, F-04, F-06 |
| P-12 | Evidence proportional to tier-3 claims | departs | E-08, E-09, F-04, F-05, G-01, G-02 |
| P-13 | Independent lines of evidence | departs | F-05, E-08, G-02 |
| P-14 | Conclusions match results | departs | G-01, G-02, E-05 |
| P-15 | Values beyond limits | departs | D-06 (alpha about 1e6), F-08 (3000 vs LAO/STO) |
| P-16 | Same value everywhere | departs | A-08, B-03, B-04, D-02, F-09; Topic 9 |
| P-17 | Numbers recomputable | departs | B-04, B-07, E-07, F-02, F-06 |
| P-18 | Figures show what text says | departs | A-08, B-02, D-02, F-09 |
| P-19 | Separate measurements show different data | complies (the optimal-growth curve appears in both Fig. 3a and 3b with the same label and RRR, i.e. as the same film; no unlabelled repeated trace was seen on visual inspection of Figs. 3-6 and S8) | Fig. 3, 4, 5, S8 |
| P-20 | Number of samples stated | departs | Topic 8 |
| P-21 | Effect sizes with uncertainties | departs | Topic 8 |
| P-22 | Analysis choices disclosed | departs | E-01, F-04, F-06 |
| P-23 | Scatter fits the measurement | not enough detail to tell (fit lines overlay smooth curves; no residuals) | E-01, F-07 |
| P-24 | WAL in e^2/(pi h) with prefactor near one | departs | Topic 5; D-05, D-06 |
| P-25 | Mass and mechanism for alpha_R | departs | E-07 |
| P-26 | Fit uncertainties and validity range (unverified judgement) | departs | Topic 5; D-06, E-01 |
| P-27 | Hall fit constrained by rho_xx and zero-field conductance | departs | Topic 6; F-06 |
| P-28 | Interface separated from film by a control | departs | Topic 7; E-08, F-05 |
| P-29 | XPS depth and air exposure (unverified judgement) | not enough detail to tell | Topic 2; A-05, A-07 |

## Effect on verdicts

No verdict changed in this phase.
