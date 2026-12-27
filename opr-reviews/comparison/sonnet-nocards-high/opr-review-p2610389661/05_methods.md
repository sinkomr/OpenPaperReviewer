# Phase 5: Methods deep-dive

Eight topics. No technique cards were installed in this run; for each technique the standard of practice is taken from the literature opened in Phases 3 and 4 (citation ids in brackets).

## Topic 1: Pressure determination and alignment between experiments

**What the paper does.** Four experiments use four pressure setups (Methods pp. 6-7; SI Notes 1 and 2). XRD: DAC with helium, ruby (stated relative accuracy about 5%, ref 39) cross-checked with a gold equation of state, at 15 K. Neutrons: Paris-Edinburgh press with an ethanol-methanol mixture, pressure from the refined lead lattice parameter (ref 40), errors of 0.2-0.3 GPa, at 10-20 K. XES: DAC with ethanol-methanol, ruby, at 300 K. Transport: DAC with Daphne 7373, ruby "at ambient temperature", no stated uncertainty. The paper's coexistence argument compares neutron pressures (up to 9.9 GPa) with transport pressures (7.5 and 8.2 GPa).

**What standard practice requires.** Report the scale and its valid range, the uncertainty and the pressure gradient, and give the temperature at which the pressure was read (ruby shifts with temperature and the gauge is read at the temperature of interest or corrected); a lead gauge should be used inside the range of its equation of state, which is 80-298 K and up to 8.9 GPa [C-013]; the ruby scale is Ruby2020 [C-014]; hydrostatic limits of a medium should be taken from a primary source [C-012]. When two experiments are compared at a stated pressure they should be tied to the same scale.

**Assessment.** Gap. Four points: (a) the lead scale is used at 9.9 GPa and at 10-20 K, outside the calibrated range, and the quoted 0.2-0.3 GPa errors are fit errors; (b) the lattice parameters of the same compound at the "same" pressure differ between the neutron and XRD tables, with c about 1.6% larger in the neutron table at 5.5, 7.7 and 9.9 GPa and b 1.3% larger at 5.5 GPa and 1.6% smaller at 9.9 GPa; by interpolation of Table S1, the neutron "5.5 GPa" and "7.7 GPa" volumes correspond to roughly 3.9 and 6.2 GPa on the XRD scale (rough); (c) the ruby value in the transport cell is read at ambient temperature, not at low temperature, and no pressure gradient is reported; (d) the neutron and XES media (ethanol-methanol) are fluid only to a limit that the paper does not give, while XES reaches 20 GPa. Sound: helium for XRD, an internal marker for neutrons, and Table S1 volumes that recompute correctly (the volume falls by about 17% between 0.3 and 10 GPa). Pressure offsets of 1-3 GPa between experiments cannot be ruled out, and they are of the size of the whole disputed window (7.5-9.9 GPa).

**Claims affected.** B-01 (Major, Partially Supported), B-03, E-01, E-02, D-02, D-03, D-05.

**What would close it.** Pressure of each experiment on one common scale, with a ruby-based check of the neutron cell and low-temperature ruby readings in the transport and XES cells, gradients stated, and the lead scale's range acknowledged; or a direct co-measurement (transport and diffraction in one cell).

## Topic 2: Neutron diffraction and the magnetic refinement

**What the paper does.** Powder diffraction on D1B (2 and 5.5 GPa) and D20 (7.7 and 9.9 GPa), grinding crystals, 10-20 K (SI Note 2). Nuclear structure refined to 120 degrees in 2theta, atomic positions then fixed, and the magnetic phase refined with the ambient stripe model in a window up to 35 degrees; "the magnetic information comes from the magnetic Bragg peak (1/2,1/2,1) around 30 degrees". Result 1.4(2), 1.4(2), 1.3(2) µB, magnetic R factors 46.3, 9.3 and 11.4%. Fig. 2 shows patterns rescaled to a common wavelength and offset.

**What standard practice requires.** The ordered moment should be based on more than one reflection, a temperature scan of the order parameter, and the same instrument, normalisation and background treatment at each pressure; earlier work on this compound followed several magnetic reflections against temperature at each pressure [C-003, C-004]; a first-order loss of order should be checked for coexisting phases [C-006].

**Assessment.** Gap, with sound parts. Sound: the stripe model is the established one, raw data are deposited with ILL DOIs, the nuclear fit reaches high angles, and the persistence of the peak up to 7.7 GPa is confirmed by an independent Mössbauer study [C-006]. Gap: one reflection, no temperature dependence at any pressure (no TN under pressure), two instruments with different resolutions for the low and high pressure points, an R(mag) of 46% at 2 GPa, an error of 0.2 µB at every pressure, no integrated intensities or widths tabulated, and no upper bound on the moment at 9.9 GPa. A 15-20% change of moment within 7.7 to 9.9 GPa (the Mössbauer hyperfine field falls by about 20% over the same range) cannot be seen with the stated error, so "nearly constant" is compatible with, but does not show, constancy.

**Claims affected.** B-02, B-03 (Major), B-04, E-02, E-07.

**What would close it.** Integrated intensities and widths with errors, a temperature scan of the (1/2,1/2,1) peak (and other reflections) at 7.7 GPa, a stated upper limit at 9.9 GPa, and the same instrument for all pressures or a cross-calibration.

## Topic 3: Fe Kβ XES and the IAD analysis

**What the paper does.** Kβ spectra at 300 K from 0 to 20.1 GPa, resolution 1.2 eV, the integrated absolute difference (IAD) against an FeS2 (S = 0) reference, expressed as S/S0 in Fig. 3b; the text says it tracks "the total magnetic moment of the iron atoms".

**What standard practice requires.** The IAD is calibrated against reference compounds of known spin before it is read as a moment, S0 is stated, and the strong influence of covalency on the Kβ line is addressed [C-009, C-010]; earlier pressure XES work calibrated the moment on defined reference states [C-011, C-021].

**Assessment.** Gap. The reference (FeS2, S = 0) fixes a zero but not the scale; S0 is not given in the main text, and the two axes of Fig. 3b are scaled so that 4 µB faces S/S0 of about 1, an implicit convention that is not stated. The paper cites the covalency caveat once in the Discussion and then interprets S/S0 as spin throughout. Compression of the Fe-S bonds changes covalency, which the IAD also reads [C-009]. No measurement tests this alternative, no error bars are shown, and points between 3 and 10 GPa scatter (S/S0 about 0.6 at 3.2, 0.55 at 5.3, 0.30 at 7.1, 0.43 at 9.4 GPa, my reading, +/-0.07). The "nearly 80%" suppression is reached only above about 12 GPa; between 7 and 9.4 GPa the reading is 55-70% suppression. Sound: use of a reference compound and a high energy resolution; the measurement is element-selective, as the text says.

**Claims affected.** C-01 (Supported), C-02, C-03, C-04 (Major, headline), E-03, E-04.

**What would close it.** The absolute scale (S0 in µB with its source), error bars from repeated spectra, an analysis that separates covalency from spin (for example first-moment and difference-spectrum analysis, or a theory calculation), and an independent local probe such as the Mössbauer hyperfine field [C-006].

## Topic 4: Transport and the identification of superconductivity

**What the paper does.** Four-probe dc resistivity in a DAC with Daphne 7373, ruby pressure, Pt leads, seven pressures between 0 and 12 GPa (Fig. 4a), a zoom of 7.5 and 8.2 GPa with arrows at "onset" Tc of 10 and 22 K (Fig. 4b), Fermi-liquid fits for 2-40 K at 9.8 and 12 GPa (Fig. S3). The SC range is given as 6.5(1.0) to 9.0(0.8) GPa.

**What standard practice requires.** For this compound superconductivity was established by a field-dependent and current-dependent shift of the transition, zero resistance (in a cubic anvil press) and ac susceptibility, with the DAC giving only onset drops because of non-hydrostatic stress [C-001, C-002]; samples differ in superconductivity, and some high-quality BaFe2S3 samples did not superconduct [C-008].

**Assessment.** Gap. The resistance at 8.2 GPa falls by about 58% (1.58 to 0.67 mΩ cm) without zero resistance, and at 7.5 GPa by about 3% (2.27 to about 2.2 mΩ cm), which is a kink, not a transition. There are no field or current data, no susceptibility, no zero resistance, no second sample and no cooling-warming cycle. The onset pressures (7.5-8.2 GPa) lie 2-4 GPa below the literature values (above 10 GPa [C-001, C-002]) while no superconductivity is found at 9.8 or 12 GPa, and the possibility that a pressure-scale offset places the sample nearer 11-12 GPa than 8.2 GPa is not considered. The SC range arithmetic is correct (midpoints 6.5 and 9.0), but its bounds are the pressures of non-superconducting neighbours, not measured limits. The Fermi-liquid coefficients A in Fig. S3 are given without uncertainty or an exponent fit (D-04). Sound: the data are complete as curves, the normal state is described honestly as incomplete metallisation, and the paper says it is only an onset.

**Claims affected.** D-01, D-02 (Major, headline), D-03 (Major), D-04, D-05, E-01, E-02.

**What would close it.** Field and current dependence of the 8.2 GPa transition, ac susceptibility or a zero-resistance measurement, a second sample and a pressure cycle in the same cell, and a low-temperature pressure read-out.

## Topic 5: Single-crystal XRD under pressure

**What the paper does.** CRISTAL beamline, DAC with helium, 15 K, reconstructed (H0L) maps at 0.3 and 1.5 GPa (Fig. 1), JANA2020 refinements at six pressures (Table S1) with R values of 3.5-6.1% and CIFs deposited.

**What standard practice requires.** A symmetry change is shown by a forbidden reflection that appears or disappears, with a refinement in the two groups, and the pressure of the change is bracketed by data on both sides.

**Assessment.** Sound for the main point; gap on the location. The odd-H reflections at 0.3 GPa and their absence at 1.5 GPa are shown, the refinement statistics are given, and the files are public. The transition is bracketed only by 0.3 and 1.5 GPa, so "near 1 GPa" is an interpolation, and the 0.3 GPa volume has an implausibly small error (521.58(3)) compared with the cell lengths' errors. A later neutron and muon study found a gradual change in TN to 2.6 GPa [C-004], which bears on the coincidence argument, not on the crystallography.

**Claims affected.** A-02, A-03, A-04, A-05, A-06, A-07.

**What would close it.** A diffraction point between 0.3 and 1.5 GPa and a corrected volume error.

## Topic 6: Samples, replication and statistics

**What the paper does.** One synthesis batch (self-flux), characterised by powder XRD, SEM/EDX and STEM/EDX, with the data in ref 23 (not shown). The paper does not state how many crystals were used in each experiment; the neutron samples are ground crystals, XES uses "several" crystals, and transport uses one DAC per pressure as far as can be told. Uncertainties are given for the neutron moments and neutron pressures; none for S/S0, Tc or the SC bounds beyond the +/-1.0 and +/-0.8 GPa.

**What standard practice requires.** State the number of independent samples and measurements for each result, give uncertainties for derived quantities, and replicate a key result in an independent sample, especially for a compound whose superconductivity varies between samples [C-001, C-008].

**Assessment.** Gap. The composition (iron excess or sulfur vacancies are known to control the ground state [C-008]) is not reported here, replication is absent, and the "common batch" is a strength for consistency, but a limit for independence. Sound: the batch is shared across techniques, which removes one variable.

**Claims affected.** A-01 (Cannot Evaluate), D-02, D-03, E-02, E-09.

**What would close it.** The composition and the number of samples per measurement, plus a replicate transport run.

## Topic 7: Consistency between techniques and the coexistence inference

**What the paper does.** Combines XRD (15 K), neutrons (10-20 K), XES (300 K) and transport (2-300 K) in four cells and says that order and superconductivity coexist between about 7.5 and 7.7 GPa (Results p. 5; Discussion).

**What standard practice requires.** Coexistence is shown in the same sample and volume (neutron diffraction and transport or susceptibility in one cell, or muon or Mössbauer measurements giving volume fractions), because a first-order transition can give a phase-separated state [C-006]; the superconducting volume fraction should be stated (about 64% in the cubic anvil case [C-001]).

**Assessment.** Gap, the central one. No measurement here has both signatures: order is seen at 7.7 GPa on the neutron scale but absent at 9.9 GPa; onset superconductivity is seen at 7.5-8.2 GPa on a different scale, without zero resistance or a volume fraction. A pressure offset between cells, a pressure distribution, and phase separation all remain possible, and none is tested. The XES and neutron data are compared at different temperatures (300 K and 10-20 K), where the local moment above TN need not match the moment below it.

**Claims affected.** E-01 (Major), E-02 (Critical), E-03 (Major), E-04 (Major), E-07 (Major), E-10.

**What would close it.** Neutron diffraction with a transport or susceptibility signal in the same cell, a pressure series across 7.5-9.9 GPa, and the superconducting volume fraction.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** CIFs deposited (CCDC 2543119-2543124); neutron data through two ILL DOIs; "other data" on request (Additional information, p. 9). No code is mentioned. The SI says it belongs to a "Scientific Reports article".

**What standard practice requires.** The data behind each main-text figure (XES spectra, resistivity curves) should be deposited or attached, and analysis scripts or at least full parameter lists given.

**Assessment.** Partly sound. XRD and neutron data are public, which is good practice. XES and transport data, which carry the headline claims (decoupling, superconductivity), are available only on request, and the IAD window, background treatment and S0 are not specified for repetition.

**Claims affected.** C-02, C-03, C-04, D-02.

**What would close it.** Deposit the XES spectra, the resistivity curves and the IAD parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data behind results available | departs | Topic 8; claims C-02, D-02 |
| P-2 | Analysis repeatable | departs | Topics 2, 3, 8 |
| P-3 | Uncertainty on each quantity | departs | Topics 1, 3, 6; claims B-01, C-02 |
| P-4 | Uncertainty carried into derived values | departs | Topics 1, 4, 6; claim D-03 |
| P-5 | Calibration of instruments and gauges | departs | Topic 1; claim B-01 |
| P-6 | Control where effect should be absent | complies | Topics 3, 4; claims C-01, D-01 |
| P-7 | Steps taken against expectation | not enough detail to tell | Topic 2 |
| P-8 | Each alternative tested by measurement | departs | Topics 3, 7; claims E-04, E-07 |
| P-9 | Processing steps described | departs | Topics 2, 3; claims B-04, C-04 |
| P-10 | Unprocessed data shown or available | departs | Topic 8 |
| P-11 | Features survive processing choices | not enough detail to tell | Topic 3; claim C-03 |
| P-12 | Tier-3 claims excluded ordinary explanations | departs | Topic 7; claims E-02, E-10 |
| P-13 | Independent lines of evidence | departs | Topic 7; claims E-01, E-02 |
| P-14 | Conclusions match results | departs | Topics 4, 7; claims E-01, E-02, E-04 |
| P-15 | Values beyond established limits | departs | Topic 4; claim D-02 |
| P-16 | Same value everywhere | departs | claims F-01, F-02, E-08; Topic 1 |
| P-17 | Derived numbers recompute | departs | Topics 1, 3, 4; claim C-04 (Table S1 volumes and SC midpoints do recompute) |
| P-18 | Figures show what text says | departs | Topic 3; claims C-04, B-04 |
| P-19 | Separate panels show different data | complies | Fig. 1-4 inspected; claim A-02 |
| P-20 | Number of independent samples stated | departs | Topic 6; claims D-02, D-03 |
| P-21 | Effect sizes with uncertainties | departs | Topics 2, 3; claims B-03, E-03 |
| P-22 | Choices fixed in advance or disclosed | not enough detail to tell | Topics 4, 5; claims A-03, D-04 |
| P-23 | Scatter fits the measurement | not enough detail to tell | Topic 3; claim B-04 |
| P-24 | SC identified by the compound's criteria | departs | Topic 4; claims D-02, D-03 |
| P-25 | Pressure scale, range, gradients, comparability | departs | Topic 1; claims B-01, D-05 |
| P-26 | XES on an absolute scale; alternatives addressed | departs | Topic 3; claims E-03, E-04 |
| P-27 | Moment from more than one reflection | departs | Topic 2; claims B-02, B-03 |
| P-28 | Coexistence in one volume; phase separation tested | departs | Topic 7; claims E-02, E-07 |

## Effect on verdicts

No verdict changed. The methods review confirmed the Phase 3 verdicts: the issues above were already in the scrutiny files for B-01, B-03, C-04, D-02, D-03, E-02, E-03, E-04 and E-07.
