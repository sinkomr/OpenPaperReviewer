# Phase 3: Group D, Onset, spacing and comparison with bands

### D-01: Onset predicted with no adjusted amplitude

**Claim (verbatim).** "Without an adjusted interaction amplitude, the measured energy reproduces the Percoll concentration at which bands appear." (Abstract; Significance; p. 7; Discussion p. 9)

**Internal evidence.** Eq. 6 multiplies the pair term by phi_0. The paper then writes "we divide the interaction term by the bulk volume fraction", so the drive becomes E_int k^2/(phi_gel zeta), which by Eq. 11 is n_c W_tw k^2/(phi_s zeta), and the threshold E_int > 4 phi_gel l^2 aVG = 20.6 aJ. With Eq. 6 as written, nu from the dense samples and phi_0 = 0.03, about 690 aJ would be needed (largest value 60.7 aJ). The strongest reply is "Assuming a locally jammed system": a cell keeps its neighbours on dilution, so g(r) normalised to the bulk density grows as 1/phi_0 and phi_0 cancels. That is sound as far as it goes, but it gives a drive n_c W_tw/zeta, smaller than the paper's by 1/phi_s (4 to 7). Bands then need n_c W_tw > 69 aJ, and the dense samples reach at most about 35 aJ. The paper's own 3% data also do not keep the neighbour count: 1.4 at IPS 80% (SI S12), giving n_c W_tw of about 13 aJ. A local phi_0 of 0.3 or 0.5 with the paper's nu needs 69 or 41 aJ, and the banding IPS 63% sample has 36.6 aJ. With the closure the threshold has no hematocrit dependence, while the 1% sample does not band (SI S13; the Discussion says this is missing).

**Literature.** The earlier model's amplitude was chosen to match experiments [C-001]. SI S1(vi) puts it at about 820 aJ on the closure's own scale, about 40 times the threshold; it does not support the closure.

**Alternatives.** That E_int (20 to 60 aJ) and aV sigma_rho r_c (about 20 aJ) are comparable may be coincidence: r_c, phi_gel and the closure are choices.

**Standard practice.** A parameter-free prediction needs a prefactor derived or measured, and a test on a condition not used to choose it. (P-11, P-12, P-24)

**Strongest reading.** n_c W_tw is within an order of magnitude of the buoyancy scale aV sigma_rho r_c. That is much weaker than predicting the onset concentration without an adjusted amplitude, so no narrower form of this claim is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 7 (closure after Eq. 11); Eqs. 6, 10, 11; SI S1(v); SI S12; SI S13; C-001
- **Would settle it:** Derive the drive and mobility for a dilute aggregating suspension, or measure the initial growth rate against IPS and hematocrit and show the threshold follows.
- **Summary:** The closure makes the drive 4 to 7 times n_c W_tw, even granting that neighbour number survives dilution; without that excess no measured condition bands.

### D-02: Onset between IPS 27 and 63%

**Claim (verbatim).** "The experimental onset therefore lies between IPS 27 and 63%, the two neighboring concentrations of the series." (p. 7, Fig. 5A,B)

**Internal evidence.** The band power fraction jumps from 3-4% to 27%. IPS 63% holds about one fortieth of the power of IPS 90% and its centroid (2.49 mm) is close to that of the noise-floor tube at IPS 27% (2.58 mm). The fraction is taken over 2-5 mm while the spacing uses 1.2-5 mm.

**Literature.** Band formation above a threshold was reported before [C-001].

**Alternatives.** Density mismatch or mixing differences between tubes could change contrast; only one realization each.

**Standard practice.** Replicate tubes and donors would be expected (P-18). (P-18, P-10)

**Strongest reading.** In the one series shown, a periodic signal appears at IPS 63% and 90% and not at 0 and 27%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5B; SI S7; Table S3
- **Would settle it:** Replicate tubes at intermediate concentrations and several donors.
- **Summary:** One tube per concentration from one donor; the IPS 63% line is weak.

### D-03: Model classification agrees with experiment

**Claim (verbatim).** "The full one-dimensional model, solved with the measured drive of each of the fifteen conditions and with ℓ = 270 µm, within one standard deviation of the value from the band spacing, agrees with this grouping" (p. 7, Fig. 5C, S8)

**Internal evidence.** The main text does not print G. SI S9 gives PL = 8 g/L, and sigma_buoy = 2.67e-3 s^-1 with alpha = aV/zeta = 2e-5 gives G = 134 kg/m^4. The hematocrit-series media, 1.089 and 1.097 g/mL (Fig. 6 caption), differ by the same 8 g/L, so over a column of about 5 cm the solver is close to that series (160). The IPS series, which supplies the onset being matched, used mean density +-0.007 g/mL (Methods): 14 g/L, about 280 (230 over 6 cm). The threshold is proportional to G: 43 aJ at 280 and 36 aJ at 230, so IPS 60% (28 to 39 aJ) and, at 280, the IPS 63% tube (36.6 aJ) would be predicted not to band. The general Methods statement of +-0.005 g/mL does not fit either figure exactly.

**Literature.** The published source gives a meniscus 5 cm from the tube base and a range of 8 mg/mL for its hematocrit series, and prints its simulated gradient as 1.6 "g (mL cm)^-1", evidently mg, i.e. 160 kg/m^4 [C-001].

**Alternatives.** The realized IPS-series gradient may be shallower than the syringe densities imply; it was not measured. The source reports a test gradient close to its design.

**Standard practice.** The model gradient should be that of the series it is compared with (P-24). (P-24, P-8)

**Strongest reading.** With the stated solver settings, the fifteen conditions split at 15% band score as reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI S9; Methods p. 11; Fig. 6 caption; C-001
- **Would settle it:** Measure the density profile of the tubes and rerun with that G.
- **Summary:** The solver gradient matches the hematocrit series but is about half that of the IPS series whose onset it is compared with.

### D-04: One critical concentration from E_int against E_buoy

**Claim (verbatim).** "All fifteen measured energies fall on the correct side of it" (p. 8, Fig. 5E, Eq. 14)

**Internal evidence.** E_buoy = 19620 x 9e-17 x 4 x 2.8e-6 J = 19.8 aJ, as stated. The displacement r_c is chosen, not derived, and Eq. 14 contains no gradient steepness, although the model's threshold is proportional to it. "Correct side" refers to an assignment of the confocal conditions to banded or unbanded that was not observed for those samples; the only direct data are tubes at IPS 27 and 63%.

**Literature.** sigma_rho = 4 kg/m^3 as used before [C-001].

**Alternatives.** Any threshold energy between 16.2 and 28.2 aJ sorts them equally.

**Standard practice.** A test would use conditions near the predicted onset, IPS 50 and 60%. (P-4, P-11)

**Strongest reading.** E_buoy falls in the gap between the two groups of E_int for phi_gel between 0.21 and 0.36.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 14; SI S1; Table S1
- **Would settle it:** Band tubes at IPS 40, 50, 55 and 60% with two different gradient steepnesses.
- **Summary:** The sorting holds for chosen r_c and phi_gel, on extrapolated energies, against an onset known only to lie between 27 and 63%.

### D-05: Band spacing 2.3 mm

**Claim (verbatim).** "Λexp = 2.3 ± 0.2 mm, with the width of the line as its uncertainty" (p. 3; SI S7)

**Internal evidence.** Fig. 2E has maxima near 1.6, 1.9, 2.3 and 3.1 mm, the tallest at 3.1 mm. The centroid is stable across frames of one tube but changes to 2.72 mm for a 1.8-6 mm window (Table S2). The unbanded IPS 27% tube gives 2.58 mm (Table S3). A flat spectrum in k over 1.2-5 mm has centroid 2/(1/5 + 1/1.2) = 1.94 mm. The stated 0.2 mm is not the line width, which the text puts at 1.6 to 3.2 mm.

**Literature.** Not needed.

**Alternatives.** Envelope leakage, optical distortion by the curved wall (stated) and tube-to-tube variation.

**Standard practice.** Several tubes and a test of significance of the peaks would be expected. (P-10, P-3)

**Strongest reading.** The IPS 90% tube has periodic structure with wavelengths mainly between 1.6 and 3.2 mm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2E; Table S2; Table S3
- **Would settle it:** Image several IPS 90% tubes with index matching and report the spacing distribution.
- **Summary:** A centroid of a broad multi-peak spectrum; it depends on the window and is near what structureless spectra give.

### D-06: Stiffness length from frozen fastest mode

**Claim (verbatim).** "The stiffness length is instead obtained from the band spacing [Fig. 2E]. The bands are the fastest-growing mode of the instability, sharpened by nonlinear growth and frozen in" (p. 7; Abstract)

**Internal evidence.** Support for "frozen fastest mode" is the model's own behaviour. The Discussion says profiles during centrifugation "would decide this" and do not exist. Coarsening or merging, convection and hydrodynamic coupling could set the spacing. The quoted 7% follows from a spacing uncertainty that is not the line width: 1.6 to 3.2 mm would give l from 180 to 360 um (Lambda/(2 pi sqrt2)). The solver runs use 270 um.

**Literature.** Earlier work reports merging of bands during centrifugation in simulation [C-001].

**Alternatives.** Any mechanism producing millimetre periodicity.

**Standard practice.** Time-resolved imaging is the usual test (P-25). (P-25)

**Strongest reading.** If the model and the frozen-mode assumption hold, l is a few hundred micrometres.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7; Discussion p. 9; SI S6
- **Would settle it:** Record profiles during centrifugation and compare the initial wavelength and growth rate.
- **Summary:** l = 259(18) um is what the model needs to give 2.3 mm; that the pattern is the frozen linear mode is assumed.

### D-07: Solver reproduces linear spacing

**Claim (verbatim).** "The relation Λ∗ = 2π 2 ℓ is tested by the solver, which reproduces it over a factor 1.8 in ℓ within 15%" (p. 7; SI S9)

**Internal evidence.** Table S5: 1.95/1.70, 2.25/2.40, 2.78/3.01. SI S2 quotes a different test (factor 3.2, 0.98 +- 0.05) without data. The centroid also moves from 2.25 mm on 256 points to 2.45-2.50 mm on 1024 points, inside the quoted 15%.

**Literature.** Not needed.

**Alternatives.** Integer number of bands and discretization, as stated.

**Standard practice.** A grid convergence study would be expected.

**Strongest reading.** The solver follows the linear wavelength to about 15%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table S5
- **Summary:** Table S5 ratios are 1.15, 0.94 and 0.92; grid dependence remains.

### D-08: One l gives the mean spacing of five samples

**Claim (verbatim).** "One value of ℓ therefore gives the mean band spacing of both series." (p. 9; Table S8, Fig. 5F)

**Internal evidence.** Measured centroids 2.49, 2.24, 2.35, 2.26, 2.73 mm against model 2.50, 2.45, 2.45, 2.45, 2.45: mean absolute difference 0.158 mm. Predicting 2.40 mm for every sample gives 0.154 mm, and the mean of the measurements 0.157 mm, so the four other samples cannot distinguish the model from a constant. The model centroid stays at 2.45-2.55 mm for all drives, "including the runs that stay below the threshold" (SI S13). The measured spectra have 3 to 5 maxima and the model 1 or 2. These runs divide the drive by 0.624<psi>, 1.6 times the onset convention; with <psi> none of the five reaches the 15% threshold at 75 min (SI S13). The same factor would lower the nominal onset threshold to about 13 aJ, below several IPS 40 and 50% conditions classed as unbanded.

**Literature.** Published simulation compared in Fig. 5F [C-001].

**Alternatives.** Window-limited centroid of broad spectra.

**Standard practice.** Agreement should be compared with a null predictor (P-11). (P-11, P-17, P-24)

**Strongest reading.** The model's centroid lies within the spread of the measured centroids.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table S8; SI S13; Fig. 5F
- **Would settle it:** Predict a spacing that changes with a controlled variable (gradient steepness, IPS) and test it.
- **Summary:** A constant 2.40 mm does as well as the model, so the four other samples do not test it.

### D-09: Improvement over the published model

**Claim (verbatim).** "For the hematocrit series, the present model lies 0.1 to 0.3 mm from the measured centroids and the simulation of Ref. (24) 0.8 to 1.2 mm." (p. 9)

**Internal evidence.** Model centroids 2.45 against 2.35, 2.26, 2.73 differ by 0.10, 0.19, 0.28 mm; published 3.54, 3.32, 3.51 differ by 1.19, 1.06, 0.78 mm. SI S13 states that rescaling the published spectra to the measured centroid removes most of the difference.

**Literature.** Published kernel amplitude was chosen to match experiment [C-001].

**Alternatives.** The fitted l.

**Standard practice.** A comparison with equal numbers of fitted quantities.

**Strongest reading.** With l taken from the IPS 90% tube, centroids are closer than those of the unfitted published kernel length.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S8; SI S13; C-001
- **Would settle it:** Compare both models with their length scales fitted to the same sample.
- **Summary:** The numbers hold, but the gain comes from setting l from a measured spacing.

### D-10: Predicted time of appearance

**Claim (verbatim).** "the seven banding conditions reach the band-score threshold between 48 and 69 min, against a centrifugation of 60 min" (p. 8; SI S10)

**Internal evidence.** Table S6 gives 48-69 min for the confocal-condition runs, as claimed; five of the seven have crossed by 60 min (SI S10). For the banded samples themselves, SI S13 gives 55-56 min (IPS 90), 63-64 (76%) and 76-78 min (63%): only IPS 90% crosses by 60 min, although the 63% and 76% tubes show bands. S13 says these times follow from the perturbation amplitude and when it is added, and S10 offers its times only as a comparison with the spin duration. The 60 min is stated for the IPS series; the source paper's linear-gradient protocol spins 30 min [C-001], and the present paper gives no time for the hematocrit series.

**Literature.** [C-001].

**Alternatives.** A different spin time may have been used for the hematocrit series; if it was 30 min, no modelled time is compatible with its bands.

**Standard practice.** Predicted times need time-resolved data. (P-13, P-24)

**Strongest reading.** In the onset-map runs the banding conditions cross the threshold in 48 to 69 min: times of order an hour, which depend on grid and seeding.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S6; SI S10; SI S13; C-001
- **Would settle it:** State the spin time of every tube and image during the run.
- **Summary:** The quoted times are those of Table S6, but they depend on seeding; for the tube samples only IPS 90% crosses by 60 min.

### D-11: Onset sharpest at the same l

**Claim (verbatim).** "Matching the measured spacing and obtaining the sharpest onset are different requirements on the same number, and both are met at ℓ = 270 µm." (SI S9)

**Internal evidence.** Sharpness 0.05, 3.46, 0.64, 0.13 at l = 190, 270, 340, 460 um: the maximum is located only between 190 and 340. No experiment measures how sharp the onset is, so this is not a second requirement the data impose.

**Literature.** None.

**Alternatives.** Coincidence with the sample set and the threshold.

**Standard practice.** Finer scan and a measured onset curve.

**Strongest reading.** Of four values, 270 um gives the steepest jump in band score.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S5
- **Would settle it:** Scan l finely and measure band contrast against IPS.
- **Summary:** Four values of l were tried, and sharpness in one gap is not a measured property.

### D-12: Orientation: axial growth wins above onset

**Claim (verbatim).** "in the measured structure, growth along the field overtakes growth in the plane just above the simulated onset window" (Discussion p. 9; SI S8)

**Internal evidence.** The ratio of axial to lateral second-moment lengths falls from 0.96 (first shell) to 0.63 at R = 15 um with no plateau. With 0.96 the axial threshold is about 310 aJ and nothing bands horizontally (SI S8). The value 0.63 is taken at the edge of the data, where the lengths are dominated by the background (SI S6), and is then applied to a length of 270 um. The stacking axis is also assumed aligned with the field.

**Literature.** Rouleaux grew along the field in a microscope centrifuge with Percoll [C-004], which supports alignment qualitatively at dilute conditions.

**Alternatives.** Other anisotropic effects (walls, hydrodynamics) could select horizontal bands.

**Standard practice.** An orientation measurement in banded samples. (P-10, P-13)

**Strongest reading.** Contact structure has a small anisotropy; whether it selects horizontal bands is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI S8; SI S6; C-004
- **Would settle it:** Measure stack orientation and anisotropy of fluctuations in banding samples.
- **Summary:** The anisotropy is read from a window-dependent quantity that the paper says carries no information at the stiffness scale.

### D-13: Threshold falls with hematocrit

**Claim (verbatim).** "The two series therefore suggest a threshold along which the Percoll concentration needed for bands decreases with increasing hematocrit" (p. 9, Fig. 6B)

**Internal evidence.** At 1% the threshold is above 76%, at 3% below 63%. The wording is "suggest". The model has no such dependence, which the Discussion says.

**Literature.** [C-001] reports bands above about 1% hematocrit.

**Alternatives.** Different syringe densities and spin times between series.

**Standard practice.** Replicates on a common protocol.

**Strongest reading.** In these tubes, bands need more than 1% hematocrit at IPS 76% and less than 63% IPS at 3%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6B; C-001
- **Would settle it:** A grid of tubes in IPS and hematocrit on one protocol.
- **Summary:** The ordering follows from the tubes, but the series differ in gradient and each point is one tube.

## Group D summary

- Verdicts: 1 Supported, 10 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
