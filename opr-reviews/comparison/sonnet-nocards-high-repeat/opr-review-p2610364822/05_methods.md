# Phase 5: Methods deep-dive

Technique cards: none installed (ablation). Standard-practice statements below are the reviewer's own judgement unless a source id is given; sources opened are C-001 to C-012.

## Topic 1: Sample preparation and microstructure

**What the paper does.** Cu-x wt% Nb alloys (compositions as discussed in A-07; two samples, Cu10wt%Nb-10-01 and Cu20wt%Nb-11-02, are measured) prepared by melt-drop into a Cu crucible with an estimated cooling rate of 2800 K/s; microstructure (dm = 1.2 μm, Dm, ρ = 1.785 grain/μm^2) taken from the authors' earlier paper [16]; sample dimensions in Table 1 (Secs II.I, IV).

**What standard practice requires.** Characterisation of the actual measured pieces (SEM sections, grain-size distribution, Nb fraction by EDS) with the statistics stated, and a consistent geometry. The preparation literature [24] (C-002) reports a strong dependence of Nb connectivity on cooling rate and composition.

**Assessment.** Gap. The SEM images are not in the PDF; the numbers are self-cited from [16] (C-011) and are internally inconsistent (density 1.785 per μm^2 with 1.05 μm grains covers 1.5 times the area); Table 1 gives densities of 22.5 and 26.25 g/cm^3, which cannot be true for Cu-Nb, so mass or dimensions refer to something other than the stripes. The 2800 K/s figure is an estimate by the same authors. Sound element: the preparation route is described in enough detail to repeat in outline, and the compositions are stated.

**Claims affected.** A-01, A-02, A-03, A-04, A-07, F-01.

**What would close it.** SEM sections of the measured pieces with the grain-size histogram and the area-coverage calculation, EDS composition, and a corrected Table 1.

## Topic 2: dc and ac magnetometry

**What the paper does.** ZFC/FC dc magnetisation at 15-150 Oe (Figs 1-2), ac susceptibility χ'(T) at several excitation fields (Figs 3-6), M(H) loops and characteristic fields Hc1, Hc2, Hc1J, Hc2J (Figs 7-13); two transitions Tc(H) and TcJ(H) are read off.

**What standard practice requires.** Susceptibility normalised to the full-screening value with a demagnetisation correction, with χ'' shown to identify the intergranular loss peak (P-28; reviewer's judgement, Itzler et al., C-006, for a different system); transition temperatures defined by a stated criterion; data of both field-cooled and zero-field-cooled branches.

**Assessment.** Partly sound. The two-step transitions are visible in the raw ZFC/FC curves and are the best-supported observation in the paper (B-01). Gaps: χ' is not normalised (values −4.4, −4.3, −7, −1.6 across Figs 3-6 without a rule), the TcJ criterion is not stated, the field dependences quoted in the text (a 0.33 K shift over 1-5 Oe in ac data versus a slope of about 3.6 kOe/K in Fig 7) do not agree, and Fig 9 has an axis labelled in kOe with Hc1 = 400 Oe.

**Claims affected.** B-01, B-02, B-03, B-05, B-06, B-07, B-09, B-10, D-10.

**What would close it.** Normalised χ' and χ'' for each figure with the criteria for Tc and TcJ, and a single table of characteristic fields with the temperature and the way each was obtained.

## Topic 3: Hall-sensor field calibration

**What the paper does.** A Hall sensor with ten transverse bridges in series with the sample is used to calibrate the field; two residual-field determinations (0.19 and 0.23 Oe) lead to a 0.21 Oe correction (Sec II.III).

**What standard practice requires.** Documented calibration with the sensor type and sensitivity, its position relative to the sample, the field history, and the remanent field of the magnet after high-field excursions (P-5).

**Assessment.** Gap. The calibration data are said to be "elsewhere or in the supplementary material", which contains only a private note; the arXiv abstract gives the sensor in μm and the PDF in mm; the sensor carries the sample current in series without discussion.

**Claims affected.** C-01, C-07.

**What would close it.** The calibration curves, the sensor specification and the remanent-field record before each Ic(H) run.

## Topic 4: Transport and critical-current extraction

**What the paper does.** R(T) at several fields and angles (Figs 14-15), I-V curves at 2 and 4 K (Figs 16-18) and Ic from a voltage criterion (stated as 1e-7 V) to give Ic(H); Ic(0) = 156 mA and Jc = 406 A/cm^2 for Cu20wt%Nb (Secs II.III, III).

**What standard practice requires.** An electric-field criterion with the voltage-tap spacing, the current protocol (pulsed or dc, heating control), and a cross-section consistent with the quoted Jc (P-24).

**Assessment.** Gap. The tap spacing is not stated; Fig 17 (4 K, Ic about 35-45 mA, no field dependence between 0 and 20 Oe) and Fig 18 (4 K, 0.16 to 0.095 A over 0-16 Oe) disagree for the same sample and temperature; the Fig 18 axes read "mA" with values in A and the two panels show the same data; the stated geometry (0.2 × 0.01 cm^2) gives 78-90 A/cm^2 for 156-175 mA and not 406 A/cm^2; the normal-state resistance of 1.56e-4 Ohm implies 7.8e-7 Ohm cm, 370 times the Cu value used in the estimate of Sec II.III. The raw I-V curves are shown (a sound element), which allows these checks.

**Claims affected.** C-03, C-04, C-05, C-06, C-08, C-10, C-11, D-08.

**What would close it.** A statement of the field criterion, tap spacing and cross-section, a reconciled Fig 17/18, and the corrected Jc.

## Topic 5: Analytical estimates (ξ, λ, κ, resistivity, E_J)

**What the paper does.** BCS coherence length, GL lengths from Hc2 and Hc2J, λ, κ, a Maxwell effective-medium resistivity and E_J = kBTcJ (Secs II.II, II.III, III; Eqs 4-37).

**What standard practice requires.** The same quantity obtained by different routes should agree or the difference be explained, with inputs and uncertainties (P-3, P-4, P-17); the Nb benchmarks (Tc = 9.25 K, κ about 1; C-001).

**Assessment.** Gap. Recomputation gives 168 nm for Eq 6 against the printed 122 nm, 144-148 Å for Eq 12 against 187.5 Å, 210 Å for the printed "21 Å", 5e-23 Ohm cm for Eq 20 against 5e-24, and E_J with temperatures that do not match the labelled TcJ of Figs 1-2. The λ estimate (Eq 16) and κ arithmetic are correct for their inputs. The estimates are not used to constrain any measurement.

**Claims affected.** D-01 to D-10, B-06.

**What would close it.** One table of inputs, formulas and results with uncertainties, and removal of numbers that cannot be reproduced.

## Topic 6: Interference model and fit

**What the paper does.** Takes the model of [23] (Eqs 38-46), chooses R/λc = 1.5 and H1 = 15 Oe, modifies the exponent from 1/2 to 2 (Eq 55), reads a 24 Oe period from the dashed curve and converts it to a grain spacing (Eqs 57-62) (Sec III).

**What standard practice requires.** Parameters fixed from independent data, the fit shown against data with a statistic, the unmodified model compared, the data figure included (P-2, P-11, P-21, P-27); the loop geometry tied to the measured microstructure.

**Assessment.** Gap, the largest in the paper. The data figure is replaced by "Ref. [XX]"; Eqs 44, 47 and 49 are blank; the printed ζ = 0.065 does not follow from the stated inputs (ζ = 0.27 would); the derived diameter 1.0474 μm equals the grain diameter and not the spacing, and loop areas from the SEM diameters (1.2-2.2 μm) would give about 4-18 Oe, not 24 Oe.

**Claims affected.** C-07, E-01 to E-07, F-03.

**What would close it.** The Ic(H) data, the unmodified fit, a consistent ζ and loop definition.

## Topic 7: Consistency between techniques and sample labels

**What the paper does.** Uses two samples (Cu10wt%Nb and Cu20wt%Nb) across techniques and labels some figures under one sample and captions under the other.

**What standard practice requires.** The same sample, temperature and field for compared quantities (P-16, P-18, P-19).

**Assessment.** Gap. Fig 12's panel and caption name different samples; TcJ and H scales in Figs 1-2 (6.5-7.01 K at 15-150 Oe) differ from Fig 8 (a few Oe of HcJ at 4.6-5.6 K); the transport and magnetisation measurements are never compared on one sample under the same conditions.

**Claims affected.** B-05, B-06, C-03, E-02, D-10.

**What would close it.** A table assigning each figure to a sample, temperature and field range.

## Topic 8: Statistics and replication

**What the paper does.** Two samples measured of "more than 50" prepared; one Ic(H) data set; no error bars on Tc, TcJ, Hc values or fits.

**What standard practice requires.** Replicate samples with the unit of replication stated, uncertainties on derived quantities, disclosure of selection (P-20, P-21, P-22).

**Assessment.** Gap. "Completely reproducible" (A-04) is asserted without data.

**Claims affected.** A-04, B-03, C-07, E-03, E-05.

**What would close it.** Repeat measurements on further samples and uncertainties throughout.

## Topic 9: Availability of data and supplementary material

**What the paper does.** Refers to calibration data "elsewhere or at the supplementary material"; figure placeholders "Ref. [XX]"; SEM images attributed to "Ref. [18]".

**What standard practice requires.** Deposited data or a stated reason (P-1); every cited figure present.

**Assessment.** Gap. No data or code statement; the supplementary section contains a private note to a co-author and no data.

**Claims affected.** C-01, C-07, A-05, E-01 to E-05.

**What would close it.** A data repository with the raw I-V curves, M(T), χ(T) and the Ic(H) data, and the missing figures.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 9; C-07 |
| P-2 | Analysis repeatable | departs | Topic 6; E-02, E-03 |
| P-3 | Uncertainty on reported quantities | departs | Topics 5, 8; B-03, D-01 |
| P-4 | Uncertainty carried into derived values | departs | Topic 5; D-04, E-05 |
| P-5 | Instrument calibration described | departs | Topic 3; C-01 |
| P-6 | Control with claimed effect absent | departs | Topics 4, 6; C-07, F-01 |
| P-7 | Blinding and protocol fixed in advance | not enough detail to tell | Topic 4; C-04 |
| P-8 | Alternatives tested by measurement | departs | Topic 6; E-01, E-07, F-01 |
| P-9 | Processing steps described | departs | Topics 2, 4; C-04, B-10 |
| P-10 | Raw data beside processed | departs | Topic 4; C-07 (raw I-V shown, Ic(H) not) |
| P-11 | Features survive processing changes | departs | Topic 6; E-03 |
| P-12 | Evidence in proportion to claim | departs | E-01, E-07, F-02 |
| P-13 | Independent measurements per headline claim | complies | B-01 (magnetisation and ac data); departs for E-01, C-03 |
| P-14 | Abstract matches results | departs | F-02, F-03 |
| P-15 | Values against established limits | departs | B-03, D-06; Topic 5 |
| P-16 | One value and unit per quantity | departs | Topic 7; D-10, C-04 |
| P-17 | Derived numbers recomputable | departs | Topic 5; D-01, D-03, C-05, C-08 |
| P-18 | Figures show what text says | departs | Topic 7; C-04, B-06 |
| P-19 | Panels show different data | departs | Topic 4; C-04 (Fig 18 panels) |
| P-20 | Number of independent samples | departs | Topic 8; A-04 |
| P-21 | Effect sizes with uncertainties | departs | Topic 8; E-03 |
| P-22 | Exclusions and selection disclosed | not enough detail to tell | Topic 8; C-04 |
| P-23 | Scatter consistent with measurement | not enough detail to tell | Topic 4; E-03 |
| P-24 | Ic criterion stated | departs | Topic 4; C-04 |
| P-25 | Bulk Nb benchmarks used correctly | departs | Topic 5; B-04, D-06 |
| P-26 | Percolating Nb excluded | departs | Topic 1; F-01, B-02 |
| P-27 | ΔH tied to a physical area, pattern shown | departs | Topic 6; E-01, E-05 |
| P-28 | χ' normalisation and loss peak | departs | Topic 2; B-10 |

## Effect on verdicts

No verdict changed.
