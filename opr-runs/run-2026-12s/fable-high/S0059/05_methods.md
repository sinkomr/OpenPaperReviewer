# Phase 5: Methods deep-dive

## Topic 1: Sample series and structural characterization

**What the paper does.** Eight stacks MgO(001)//CoO(5)/Cu(t)/Pt(2), t = 0-6 nm in 1 nm steps and 25 nm, grown in one system with Cu and Pt deposited in situ (p. 4; SI-1; SI-2). XRR with fits for the 4 and 25 nm samples (Fig. 1a); HAADF-STEM with FFT and a GPA strain map for one sample (Fig. 1b, c); EELS maps and profiles for one lamella (Fig. S2).

**What standard practice requires.** A thickness series is normally characterized member by member where the conclusions depend on thickness, with nominal thicknesses calibrated and the sample behind each image identified (P-5, P-14, P-24).

**Assessment.** Sound for what is shown: the XRR curves show fringes to 12°, the strain map gives the Cu misfit expected from lattice constants (−15% against −14.2%), and the dislocation spacing of 1.3 nm equals the expected 1.28 nm (A-05, A-06). Gap: two of eight samples have XRR and one has microscopy; the sample behind Figs. 1(b), (c) and S2 is not named (its Cu layer is 6.8 ± 0.3 nm wide in Fig. S2b); fit parameters and uncertainties are not tabulated. The transport signal changes most steeply between 4 and 6 nm, and the thin end of the series (1-3 nm), where continuity of Cu on an oxide is least certain, has no structural data.

**Claims affected.** A-02, A-03, A-04; indirectly C-06, C-07.

**What would close it.** XRR fit tables for all samples, or the sheet resistance of each trilayer against thickness, and identification of the imaged sample.

## Topic 2: Angular-dependent transverse magnetoresistance

**What the paper does.** Hall bars 6 µm wide along [100]; 105 µA with polarity reversal, a settling delay and 100-fold averaging; in-plane field of 11 T rotated at 200 K; both rotation senses recorded (p. 6; SI-1). Raw ΔRxy(α) is shown for every sample (Fig. S1).

**What standard practice requires.** Current reversal to remove thermal voltages, both sweep directions to expose hysteresis, raw data for every sample (P-8, P-9, P-26); for the assignment of a signal to the antiferromagnet, a field dependence across the spin-flop field and a reference without the antiferromagnet (C-001, C-006; P-17, P-18).

**Assessment.** Sound as a measurement: the procedure is standard and fully described (B-03), the noise is small against every feature used, the scatter looks like that of a real point-by-point measurement, and the 0 nm scan reproduces the published CoO/Pt signal (B-05). The 5 nm and 25 nm scans show a drift or small irregularities that do not affect what is read from them. Gap: one field and one temperature. The earlier study of CoO/Cu* separated the two signal components by their field dependence (C-001); here that handle is absent, as is any scan on a sample without CoO.

**Claims affected.** C-02, D-02, D-04.

**What would close it.** Angular scans at several fields from below to above the spin-flop field for at least the 3, 6 and 25 nm samples, and the same scan for Cu(6)/Pt(2) on MgO.

## Topic 3: Extraction of the amplitudes and the normalisation in Fig. 3

**What the paper does.** States that "we extracted the amplitudes of both the hysteretic and sinusoidal components as a function of Cu interlayer thickness from the transverse Rxy measurements" (p. 8) and plots ΔRxy/R̄xx (Fig. 3). The legend labels the sinusoidal series "A × sin²".

**What standard practice requires.** The fit function, the angular range, the definition of each amplitude and the normalising resistance, so that Fig. 3 can be rebuilt from Fig. S1 (P-2, P-8, P-10).

**Assessment.** Gap. None of these is given, and R̄xx is neither defined nor tabulated. The procedure can be guessed from the supplementary material of C-001 (hysteretic amplitude as the shift that aligns the two sweeps; sinusoidal amplitude from a sin² fit after that shift), and with that guess the 6 nm ratio of the two amplitudes read from Fig. 2(d) is 2.3 ± 0.25, against 2.8 in Fig. 3. The 5 nm sample is in Fig. S1 and not in Fig. 3, with no explanation (P-14, P-25); it lies in the interval where both amplitudes change most. The qualitative statements built on Fig. 3 (B-08, B-09, C-01) are visible in the raw scans and do not depend on the extraction; the quantitative ones (C-06, C-07) do.

**Claims affected.** B-08, B-09, C-01, C-06, C-07, D-02.

**What would close it.** A description of the extraction, a table of amplitudes and R̄xx for all eight samples, and the 5 nm point.

## Topic 4: Current division between Cu and Pt

**What the paper does.** Estimates layer resistivities from a simplified Fuchs-Sondheimer formula with room-temperature bulk values and literature mean free paths, and divides the current between two parallel sheets (SI-3). It measures resistivities of CoO/Cu and CoO/Pt bilayers, finds the uncapped 3 nm Cu five times more resistive than the model, and therefore relies on the model.

**What standard practice requires.** Current division from measured sheet resistances of the stack and of a reference layer, or a model validated against them, with an uncertainty (P-3, P-4, P-23).

**Assessment.** The arithmetic is correct (C-03, P-15). Gap: the quantity needed is available to the authors and not used. The longitudinal resistance of every trilayer was measured (it normalises Fig. 3); subtracting the sheet conductance of the CoO/Pt reference from that of each trilayer gives the Cu sheet conductance and the current share directly. Without it, the shares are model values built from a mixed parameter set (ℓPt from C-007 belongs with a different bulk resistivity and specularity; bulk values are for room temperature, the measurement is at 200 K), and the statement that they are lower estimates is not borne out by the measured Pt resistivity (C-05).

A flag, at low confidence, for the authors to check against their own numbers. Dividing the gap between the two sweeps in Fig. S1 by the hysteretic value in Fig. 3 gives an implied R̄xx of 47/0.91 = 52 Ω at 3 nm, 35/0.99 = 35 Ω at 4 nm, 17.5/2.57 = 6.8 Ω at 6 nm and 3.4/1.88 = 1.8 Ω at 25 nm (mΩ divided by 10⁻³; reading uncertainty about 10%), and the sinusoid at 0 nm gives 20.7/0.12 = 172 Ω. The implied ratio between 4 and 6 nm is about 5, where the SI-3 model gives 17.3/9.05 = 1.9. If this reading reflects the actual resistances, the Cu layer becomes much more conductive between 4 and 6 nm than the model assumes, in the same interval where the magnetoresistance amplitudes jump. The reading depends on an extraction that the paper does not describe (Topic 3), so it is not used for any verdict.

**Claims affected.** C-03, C-05, C-06, C-07, D-02.

**What would close it.** A table of measured sheet resistances at 200 K for all trilayers and the CoO/Pt reference, and Fig. 3 replotted against the measured Cu current share.

## Topic 5: Controls for the location and nature of the source

**What the paper does.** Uses the 0 nm sample (CoO/Pt) as the reference for the Pt contribution and the published CoO/Cu* result as the reference for the Cu contribution. It excludes the oxidised Cu surface by capping, the Cu volume by citation (D-05), and concludes that the CoO/Cu interface is the sole source (pp. 9-10).

**What standard practice requires.** For an attribution to one interface: stacks in which each candidate source is removed or changed in turn (C-CONTROLS 1 and 3; P-6, P-7, P-20), as in C-004 (SiN-capped Cu/CoO/Co with SiN/Cu/Co and SiN/CoO/Co controls) and C-003 (MgO-capped Cu); and a thickness dependence compared with what interfacial and volume sources predict (P-19), as in C-010 and C-001.

**Assessment.** The two end-member references are sound and establish that two contributions of opposite sign are present (D-01, D-11). Gap: no stack isolates the CoO/Cu interface. Every sample showing the signal also contains a Cu/Pt interface, a Pt layer and a Cu volume. The comparison of 6 and 25 nm weighs against a source in the Pt or at the top interface, which is useful evidence the paper does not spell out. The thickness dependence, the one data set that bears on interface against volume, is read only as "saturation" (C-06). A fixed interfacial contribution shunted by added Cu would fall between 6 and 25 nm roughly as the sheet conductance grows (8.6-fold in the SI-3 model); the amplitudes fall to 73%. That does not rule out the interface (the efficiency may grow with the scattering time in thicker Cu), but it is not the pattern the cited works read as interfacial, and it is not discussed.

**Claims affected.** D-02, D-04, D-06, D-08, D-09, E-02, E-03, E-04.

**What would close it.** CoO/Cu capped in situ by an insulator without spin-orbit coupling; CoO/thin spacer/Cu/Pt; Cu/Pt on a non-magnetic oxide; more thicknesses between 4 and 25 nm.

## Topic 6: Interface chemistry by EELS

**What the paper does.** Elemental maps and atomic-fraction profiles across one FIB lamella at 300 kV (SI-4; Fig. S2), from which it reports no significant oxidation at CoO/Cu and no CuO at Cu/Pt, and concludes in the main text that Cu-O bonds form at the CoO/Cu interface.

**What standard practice requires.** A statement about bonding needs a bonding-sensitive measurement, such as the fine structure of the Cu L2,3 and O K edges or depth-resolved photoemission as in C-004, with the spatial resolution stated (P-22).

**Assessment.** Sound for the limited statement the SI makes: within about 1.3 nm resolution (read from the 10-90% widths of the profiles) there is no oxide layer in the Cu, at CoO/Cu or at Cu/Pt in that lamella (A-07, A-08). Gap: the probe size, quantification method and sample identity are not given; a composition profile cannot show bonding; the Cu and O signals above the Pt layer (17.5-20 nm) are not discussed; and the conclusion drawn in the main text (bonds form) is the opposite kind of statement from the one the data are offered for (no oxidation seen).

**Claims affected.** A-04, A-07, D-06, D-10, D-08.

**What would close it.** Atomic-resolution fine-structure spectra across the CoO/Cu interface, and a profile of a capped sample after air storage.

## Topic 7: Replication, uncertainty and stability

**What the paper does.** One sample per thickness; error bars are the standard deviation of 100 repeated readings at each angle (SI-1). No second device, repeated growth, repeated scan or later re-measurement is reported. All transport is at 200 K.

**What standard practice requires.** The number of independent samples and devices behind each result, and repeated or time-resolved measurements where reproducibility or stability is claimed (C-STATISTICS 1; P-21, P-24).

**Assessment.** The statistical error of each reading is small and stated, which is adequate for the observations in group B. Gap: the error bars in Fig. 3 reflect reading noise, not sample-to-sample variation, which is what matters for a point-to-point comparison across separately grown samples; and the abstract's reproducibility, stability and ambient-condition statements have no data behind them (E-01).

**Claims affected.** C-01, C-06, E-01.

**What would close it.** A second device or growth for at least the 4, 5 and 6 nm samples; a repeat after weeks in air; a scan near room temperature.

## Topic 8: Availability of data and analysis

**What the paper does.** No data or code statement. The raw angular scans are shown as figures for all samples.

**What standard practice requires.** Data for the main results in a repository or a stated reason, and an analysis described well enough to repeat (C-AVAILABILITY; P-1, P-2).

**Assessment.** Showing every raw scan is good practice and made most of this review's checks possible. Gap: no numerical data, no resistance values, no extraction procedure.

**Claims affected.** None directly.

**What would close it.** Deposit the Rxy(α) and Rxx data and the analysis script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 3, 8 |
| P-3 | Uncertainties stated | departs | A-02, C-03; Topics 1, 4 |
| P-4 | Uncertainties propagated | departs | C-03, C-05; Topic 4 |
| P-5 | Calibration described | not enough detail to tell | Topic 1 |
| P-6 | Control where effect absent | departs | D-02, D-04; Topic 5 |
| P-7 | Alternatives tested by measurement | departs | D-08, D-09; Topic 5 |
| P-8 | Processing steps described | departs | Topic 3 |
| P-9 | Raw data shown | complies | B-01; Topic 2 |
| P-10 | Robust to processing choices | not enough detail to tell | Topic 3 |
| P-11 | Evidence excludes ordinary explanations | departs | D-08, D-09 |
| P-12 | Independent lines of evidence | departs | D-06, D-08, D-10 |
| P-13 | Abstract matched to results | departs | B-02, D-02, E-01, E-03 |
| P-14 | Same samples everywhere | departs | C-01; Topics 1, 3 |
| P-15 | Numbers recomputable | complies | A-06, C-03, C-04 |
| P-16 | Figures match text | complies | B-07; panel labels in Fig. S1 are wrong (cosmetic) |
| P-17 | Reference without antiferromagnet | departs | D-04; Topic 2 |
| P-18 | Field dependence | departs | C-02, D-04; Topic 2 |
| P-19 | Thickness dependence against a model | departs | C-06, C-07; Topic 5 |
| P-20 | Control stacks isolating the source | departs | D-08, D-09, E-03; Topic 5 |
| P-21 | Reproducibility and stability data | departs | E-01; Topic 7 |
| P-22 | Bonding-sensitive probe | departs | A-07, D-10; Topic 6 |
| P-23 | Measured current division | departs | C-03; Topic 4 |
| P-24 | Number of samples and devices | not enough detail to tell | A-03; Topic 7 |
| P-25 | Selection of data disclosed | departs | C-01; Topic 3 |
| P-26 | Scatter fits the measurement | complies | Topic 2 |

## Effect on verdicts

No verdict changed.
