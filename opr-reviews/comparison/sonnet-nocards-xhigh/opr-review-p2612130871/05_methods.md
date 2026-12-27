# Phase 5: Methods deep-dive

Nine topics follow. The paper is a five-page letter with no supplementary material, so the methods are described in a few paragraphs on pages 1 and 2 and in the figure captions. Where I write "digitised", the number comes from reading marker positions off the figure with an axis calibration from the tick labels (tolerance about 2 pixels; see `07_verification.md`). Sources named below were read as recorded in `04_references/` and `citations.json`.

## Topic 1: THz emission measurement, calibration and fluence

**What the paper does.** Transmission THz emission spectroscopy: Ti:sapphire amplifier, 800 nm, 35 fs, 1 kHz, normal incidence, fluence 0.25 mJ/cm2, split-coil magnet (10-300 K, up to 7 T along x), off-axis parabolic mirrors, 2-mm (110) ZnTe electro-optic sampling, wire-grid polarizers to resolve Ex and Ey, a Si wafer to block the pump, a piezo stage for the azimuth phi (p. 1-2, Fig. 1a). All amplitudes are in arbitrary units. One fluence is used. No calibration of the detection, no beam size, no averaging time, no sample temperature under pumping and no check of linearity are given.

**What standard practice requires.** The set-up itself is conventional and is the same as in the authors' preprint on heavy-metal films (C-005), which gives the same components, so it is sound as a design. For an emitter whose mechanism is thermal, the emission should be linear in fluence and the working fluence should lie in the linear range; C-005 reports that the photo-Nernst THz signal of a Pt film saturates at 52.5 microJ/cm2, a fluence about five times lower than the 0.25 mJ/cm2 used here (a different metal, so only an indication of the scale), and C-003 treats the pump-direction and thickness dependences as the basis of the mechanism assignment. Fluence dependence, the film's optical constants (the penetration depth is taken from a Mn3Sn film, C-004) and a statement of the instrument response are usual.

**Assessment.** Gap. The set-up is described well enough to be recognised and repeated in outline (claim A-10), but there is no fluence series, no statement of linearity, no calibration of the electro-optic detection and no sample temperature under pumping. This does not touch the symmetry observations (B-01, B-06, B-07), which compare traces taken in one configuration, but it matters for any claim that reads an amplitude as a measure of the octupole or of the gradient (claims C-02, E-01, E-02) and for the mechanism assignment (claim B-13).

**Claims affected.** A-10, B-13, C-02, E-01, E-02.

**What would close it.** A fluence series at 10 K and at 300 K with the working fluence marked; the beam size and the detection response; the sample temperature under the pump (for example from the film resistance or from a thermometer on the film side).

## Topic 2: Sample preparation and characterization

**What the paper does.** One 30 nm film of Mn(3-x)Ga with x = 0.14, composition by inductively coupled plasma spectroscopy, sputtered on MgO(110) with an in situ MgO(2 nm)/W(1 nm) cap. A single room-temperature theta-2theta scan is shown (Fig. 1b) with (01-10), (02-20), (02-23) and (04-40) labels; the predominance of (02-20) is read as kagome planes normal to the substrate and the film is called epitaxial (p. 1-2). No in-plane epitaxial relation, rocking curve or reciprocal-space map, no magnetization, no resistivity, no Hall or Nernst measurement of the film is reported; neither the film's ordering temperature nor its net moment is measured.

**What standard practice requires.** An epitaxial claim for an oriented film is usually backed by a phi scan and a rocking curve, and the abstract of C-021 (a source that was reached only at abstract level) describes epitaxial Mn3Ga films with controlled orientation, which is the kind of characterization expected; this is an unverified judgement (P-30). For the magnetic state, C-007 (Mn2.4Ga crystals) gives a net moment of 0.002-0.05 microB per formula unit and coercive fields below 0.05 T, and C-006 and C-008 report that Mn-rich samples undergo a structural distortion at low temperature with an enhanced net in-plane moment, so the same-film magnetization is needed to say which state the film is in at 10 K.

**Assessment.** Gap, with one part sound. The labelled reflections match the positions recomputed from a = 5.4135 A and c = 4.3605 A to within the label precision (A-08), and the (02-20) out-of-plane texture follows (A-09). What is missing is in-plane orientation and phase purity (A-06, Partially Supported), the film's own magnetization and moment (A-11, Partially Supported), and the retention of octupolar order at 10 K in a distorted Mn-rich film (A-04, Partially Supported).

**Claims affected.** A-04, A-06, A-08, A-09, A-11, C-03, D-09.

**What would close it.** A phi scan and rocking curve on a (02-23) or similar off-axis reflection; M(H) for field in the plane and along the film normal at 10 K and 300 K; temperature-dependent diffraction on the film across the 170-190 K range.

## Topic 3: Mechanism discrimination in a single thick film

**What the paper does.** The emission is shown to reverse with the field (Fig. 1f), to be insensitive to pump polarization (Fig. 1e), to have the same polarity for film-side and substrate-side pumping (Fig. 1f), and to be absent in bare MgO at 7 T (Fig. 1c). The authors conclude that a bulk anomalous Nernst current driven by a longitudinal gradient is the source, and that demagnetization is negligible because the net moment is tiny (p. 2).

**What standard practice requires.** The full-text source the paper cites for the logic (C-003, Feng et al.) states that flipping the sample is insufficient to distinguish the anomalous Nernst emission from demagnetization and from the anomalous Hall emission; in a thick film the Nernst polarity is unchanged on flipping but reverses when the pump direction is reversed at fixed detection, and this reversal is the fingerprint. The paper's film-side/substrate-side comparison is a flip, not a pump-direction reversal at fixed detection. The same source finds thick-film behaviour at 45-90 nm and thin-film behaviour at 19 nm and below in Fe (penetration depth 17.3 nm); the 30 nm film (penetration depth taken as 22 nm from a Mn3Sn film, C-004) lies between the two regimes tested there. Ordinary Nernst emission of the Lorentz type is also odd in field, perpendicular to the field and polarization-insensitive in the authors' own preprint (C-005), and transverse thermoelectric emission is a crystal-locked, field-independent alternative (C-009). Demagnetization emission is established in ferromagnets (C-019, C-017, both abstract level) and the cited authors' earlier work on Mn3Sn and Mn3Ga reports magnetic-dipole emission (C-015, C-016, abstract level).

**Assessment.** Gap. The symmetry observations are sound and well shown (B-06, B-07, B-09). They establish a field-odd, polarization-insensitive transverse thermomagnetic current in the bulk of the film. They do not isolate the anomalous Nernst contribution from the other field-odd mechanisms, because the pump-direction reversal, the thickness series, the fluence series and a same-film DC Nernst or Hall measurement are all absent (P-24, P-25, P-26, P-29). The statement that demagnetization is negligible is made without an estimate (B-11, Unsupported, Major).

**Claims affected.** B-03, B-05, B-08, B-10, B-11, B-13 (headline), F-03 (headline).

**What would close it.** Pump-direction reversal at fixed detection on the same film and spot; a thickness series across 19-60 nm; a fluence series; a quantitative upper bound on the magnetic-dipole field from the measured net moment and its ultrafast change; a DC anomalous Nernst measurement on the same film.

## Topic 4: Odd/even decomposition and the definition of peak amplitude

**What the paper does.** Eodd(t, B) = [Ey(t, B) - Ey(t, -B)]/2 and Eeven = [Ey(t, B) + Ey(t, -B)]/2, built by pairing opposite sweep branches (p. 3). Figures 2c, 2d, 3 and 4b plot "peak amplitude" or "peak-to-peak amplitude" without saying which time sample is read (a fixed delay, the maximum at each field, or the peak-to-peak of the trace) and whether it is the same in Figs. 2, 3 and 4. The colour maps in Figs. 2a and 2b show Eodd only. The unprocessed waveforms are shown at 0 T and 7 T (Fig. 1c, 1f) and at each temperature (Fig. 4a), but not at each field or azimuth.

**What standard practice requires.** Each processing step and its parameters should be stated well enough to repeat, the raw data should be available next to the processed data for the headline results, and the features a claim rests on should survive changes of the processing choice (core cards; no outside source needed). The two features that depend on the time sample are the minima of Fig. 3b (V-shaped minima of Ey at 90 and 270 degrees at about -0.8 and -0.4) and the hard-axis response, whose peak is delayed by 0.8 ps.

**Assessment.** Gap, small for the decomposition and larger for the peak definition. The decomposition formulas are standard and fully stated. My arithmetic on Fig. 3b (claim D-06) found that if the field-even part (about 1.8) and the canting term (about -2.4) both applied at one time sample, the minima would be -0.6 and -4.2, a difference of 3.6, against -0.8 and -0.4 observed (a difference of 0.4). The sample at which the paper reads the amplitude, which is not defined, decides whether the qualitative account holds. The remanence ratio of 34% (claim C-02) depends on the 7 T value in the denominator, which is not a saturation value (Eodd keeps rising from about 3.5 to 4.5 between 2 T and 7 T), so it is the 0 T over 7 T ratio and not a ratio to saturation; I recomputed 33-40% from Fig. 2c.

**Claims affected.** C-02, C-05, C-08, D-05, D-06, D-07, E-07.

**What would close it.** The time sample or the rule for the peak, stated for each figure; the waveforms behind Fig. 3 at selected angles, with the trace for each time sample; a second definition (peak-to-peak or the spectral amplitude) shown for Figs. 2c, 3 and 4b.

## Topic 5: Azimuth scans and the state preparation

**What the paper does.** The sample is rotated about its normal at 10 K, with Ex and Ey resolved, at 0 T (Fig. 3a) and 7 T (Fig. 3b). At 0 T the emission is sinusoidal with period 360 degrees; at 7 T the pattern folds to 180 degrees. The conclusion is that the radiation is controlled by the easy-plane octupole and not by the net magnetization (p. 3-4). The paper does not say how the zero-field state was prepared, whether it was re-set at each angle, or how the angle zero was set.

**What standard practice requires.** At zero field there is no field reversal to separate field-odd from field-even contributions, so the decomposition used elsewhere in the paper does not apply to Fig. 3a, and a crystal-locked, field-independent transverse-thermoelectric emission (C-009) rotates with the sample in the same way. A discriminating test uses remanent states prepared with +7 T and -7 T at each angle and takes half the difference (P-27). The net moment in this family is locked to the octupole and survives fields up to 16 T (C-007), so an angular pattern that follows the crystal, and a folding when a field selects a sign along the vector, do not by themselves separate the octupole from an exchange-locked net moment.

**Assessment.** Gap. I digitised Fig. 3a: Ey = -1.40 cos phi - 0.86 sin phi - 0.06 (amplitude 1.65) and Ex = -0.41 cos phi + 1.24 sin phi - 0.18 (amplitude 1.31), phase difference 103 degrees, amplitude ratio 0.79. The octupole-only form of Eq. (1) predicts Ey proportional to cos phi and Ex proportional to -sin phi, so the extra terms are 33-61% of the main ones (claim D-02). The sign of Ey at phi = 0 and 0 T is about -1.5 in Fig. 3a and +1.6 in Fig. 1c, so the preparation is not the same or is not reproduced, and it is not stated. The observations in Figs. 3a and 3b are well measured as far as I can tell (D-01, D-03, D-05, D-07 Supported), but the interpretation that they identify the octupole and exclude the net moment (D-08, D-10, D-11) rests on a test that does not separate the two.

**Claims affected.** D-02, D-08 (headline), D-09, D-10, D-11 (headline).

**What would close it.** The 0 T pattern measured after +7 T and after -7 T preparation at several angles, with the odd and even parts shown; the same field and angle protocol on a film of known net moment, or above the film's ordering temperature as a control; the sign convention and field history stated.

## Topic 6: Temperature series

**What the paper does.** Waveforms at 10-300 K at -7 T in the easy-plane configuration (Fig. 4a), then peak-to-peak amplitude against temperature for the easy-plane (-7 T) and hard-axis (+7 T) configurations (Fig. 4b), 15 temperatures. The text gives retention of 24% and 16% at 300 K, a kink near 190 K attributed to a magnetoelastic distortion and spin reorientation (citing C-008, C-020, C-006), and a slower decline than the order-of-magnitude quenching of Lorentz-driven photo-Nernst emission in heavy metals (C-005) (p. 4).

**What standard practice requires.** A temperature dependence of an emission amplitude should be set against independent quantities: the film's conductivity, its Nernst or Hall coefficient (DC, same film), the absorbed energy and the electron-temperature gradient. The authors' own two-temperature calculation for heavy-metal films (C-005) gives only about 6% change of the peak gradient over 10-300 K, and reports that an order-of-magnitude cryogenic enhancement is the signature of the Lorentz photo-Nernst effect, with only a marginal low-temperature gain for ferromagnet anomalous Nernst emission. The text attributes the decline to heat capacity and electron-phonon scattering without a calculation. The cited sources on Mn-rich Mn3Ga (C-008, C-006, C-020) place a symmetry-lowering distortion at 160-170 K, report an enhanced net moment below it, and (C-006) put the onset of ferromagnetic-like behaviour at about 260 K for the Mn2.8Ga composition; none gives a feature at 190 K.

**Assessment.** Gap, with the observation sound. My digitisation gives 24.1% and 16.5% (E-01), factors of 4.2 and 6.1 from 10 K to 300 K against about 10 in C-005 (E-04), and a break at 190 K in the easy-plane series (slopes -0.014 and -0.038 per K, residual sum of squares 0.052 for two lines against 3.75 for one) and an almost linear hard-axis series (E-07). The explanations for the decline (E-05, E-06) are asserted, not calculated, and the one calculation available, from the authors' own preprint, does not support them. The assignment of the kink to a specific distortion (E-08) is compatible with the literature but is not shown for this film.

**Claims affected.** E-01 to E-08, F-03 (through the 10 K state).

**What would close it.** The same-film DC Nernst or Hall coefficient and resistivity against temperature; a two-temperature calculation for the film with its own heat capacity and electron-phonon coupling; temperature-dependent diffraction and magnetization across 150-300 K.

## Topic 7: Statistics, replication and uncertainty

**What the paper does.** No uncertainty or error bar appears on any plotted quantity (Figs. 1d, 2c,d, 3, 4b), none is quoted for 0.4 T, 34%, 24%, 16%, 190 K, 0.8 ps or the near-90-degree phase difference, and the number of films, cooldowns and repeated measurements is not stated. All data come from one film (30 nm, x = 0.14). The waveforms shown are not said to be representative or selected.

**What standard practice requires.** Each headline number should carry an uncertainty with its source, derived quantities (ratios, retention) should inherit it, and the number of independent units should be stated (core cards; JCGM and ARRIVE-type guidance are listed in them). A one-film study can be reasonable for an exploratory letter, but the unit of replication should be named.

**Assessment.** Gap. The scatter I can see is compatible with the noise of the method: the markers of Fig. 3a lie within about 10% of the amplitude of the fitted sinusoids (rms residuals 0.16 and 0.12 for amplitudes 1.65 and 1.31) and the two branches of Fig. 2d coincide. But without error bars, the kink at 190 K, the 0.4 T coercive field, the retention of 24% and 16%, and statements such as "nearly identical", "invariant" and "almost linear" cannot be judged against noise. I did not find the data more regular than the measurement allows.

**Claims affected.** B-04, C-02, C-05, D-01, E-01, E-04, E-07.

**What would close it.** A noise level for the plotted amplitudes (standard deviation over repeats or over a null segment of the waveform); the same measurement on a second film or after a second cooldown; uncertainties on 0.4 T, the remanence ratio, the retention values and the kink position.

## Topic 8: Consistency between figures and between techniques

**What the paper does.** Every quantity comes from one technique, THz emission. The numbers in the abstract, text and figures agree with each other where I could recompute them: 34% (Fig. 2c and Fig. 1c, 33-40% and 0.33), 24% and 16% (24.1% and 16.5%), the kink near 190 K, the labelled XRD angles (A-08). No DC magnetization, anomalous Hall or anomalous Nernst measurement of the same film is shown, and the figures present the 0 T trace in Fig. 1c, the 0 T branch of Fig. 2c and the 0 T pattern of Fig. 3a without a statement of how they relate (the sign at phi = 0 differs, Topic 5). Panels presented as separate measurements (the 7 T traces of Figs. 1c, 1e and 1f, and the 0 T trace of Fig. 1c against Fig. 2c) look like different measurements by eye (different echo content and noise); a numerical overlay was inconclusive and is not used for any verdict.

**What standard practice requires.** A headline claim should rest on more than one independent kind of measurement (core card; a matter of logic). For this family, the magnetization, the anomalous Hall conductivity and the anomalous Nernst coefficient are measured on the same sample, and the net moment is the established indicator of what the 0.4 T loop is (C-007, C-001, C-002, C-006).

**Assessment.** Gap. All seven headline claims rest on THz emission alone. A coercive field of 0.4 T in the film against below 0.05 T in the Mn2.4Ga crystals of C-007 is a difference of at least a factor of eight that the paper does not mention (claim C-03). The hard-axis linear response is explained by canting (claim C-06), whereas the DC literature (C-002, Mn3Sn) shows the same field-linear form from canting plus scalar chirality in a different compound, and the same form follows from an ordinary Nernst response of the Lorentz type (C-005).

**Claims affected.** C-03, C-06 (headline), D-09, D-08, F-03.

**What would close it.** M(H), DC anomalous Hall and anomalous Nernst loops for both field geometries on the same film; a statement for each repeated panel of whether it is a replot.

## Topic 9: Availability of data, code and supplementary material

**What the paper does.** "The data that support the findings of this study are available from the corresponding authors upon reasonable request." No code, no supplementary information, no deposit; the processing is described only by the odd/even formulas (p. 4-5). The arXiv page lists no ancillary files.

**What standard practice requires.** A repository with an identifier for the data behind the main figures, or a stated reason why the data cannot be shared, and an analysis description precise enough to write the code again (core card, availability; the FAIR principles and the reproducibility manifesto are listed there).

**Assessment.** Gap, minor. Data on request is the weakest form of availability, and the missing numbers (source data for Figs. 2c,d, 3 and 4b; the definition of peak amplitude) are exactly those a reader would need to recompute the retention, remanence, harmonic fits and kink position. It does not change any verdict by itself.

**Claims affected.** None directly; it limits how far the Supported verdicts for recomputed numbers (C-02, E-01, E-07) could be confirmed beyond digitisation.

**What would close it.** Source data for Figs. 1-4 in a repository, with the raw waveforms and the script for the odd/even decomposition and the peak extraction.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available, where and in what form | departs | Topic 9; Q-12 in `00_extraction.md` |
| P-2 | Analysis precise enough to repeat | departs | Topic 4; claims C-02, D-06 |
| P-3 | Uncertainty on each reported quantity | departs | Topic 7; claims C-02, E-01, E-07 |
| P-4 | Uncertainty carried to derived quantities | departs | Topic 7; claims C-02, E-01, E-04 |
| P-5 | Calibration of instruments described | departs | Topic 1; claim A-10 |
| P-6 | Control in which the effect is absent | departs | Topic 3; claim B-03 (bare MgO at 7 T only; no cap-only or nonmagnetic film) |
| P-7 | Protection against expectation (order, blinding) | not enough detail to tell | Topic 5; sweep, angle and temperature order not stated |
| P-8 | Ordinary alternatives tested by measurement | departs | Topic 3; claims B-11, B-13, D-02, D-09 |
| P-9 | Every processing step described | departs | Topic 4; claims C-02, D-06 |
| P-10 | Unprocessed data next to processed data | departs | Topic 4; raw waveforms for Figs. 1c, 1f and 4a only |
| P-11 | Features survive processing choices | not enough detail to tell | Topic 4; claims D-06, E-07 |
| P-12 | Tier-3 claims backed by strong enough evidence | departs | Topic 3; claims B-11, B-13, D-02, D-08, D-10, F-03 |
| P-13 | More than one independent kind of measurement | departs | Topic 8; all headline claims |
| P-14 | Abstract and conclusions traced to results | departs | Topics 3 and 5; claims D-08, D-11, F-03 |
| P-15 | Values beyond established limits accounted for | departs | Topic 8; claim C-03 (coercive field of 0.4 T against below 0.05 T in [28]) |
| P-16 | Same quantity, same value everywhere | departs | Topic 5; claim D-02 (sign of the 0 T signal at phi = 0 in Fig. 1c against Fig. 3a); the other quoted numbers agree |
| P-17 | Derived numbers recomputable | complies | Topics 4, 6 and 8; claims C-02, E-01, A-08 (34%, 24%, 16% and the XRD angles recomputed within tolerance) |
| P-18 | Figures show what the text says | departs | Topic 4; amplitude definitions differ between Figs. 2, 3 and 4 and are in arbitrary units |
| P-19 | Separate panels show different data | complies | Topic 8; judged by eye only (the numerical overlay was inconclusive) |
| P-20 | Number of independent samples stated | departs | Topic 7 |
| P-21 | Effect sizes with uncertainties | departs | Topic 7; claims B-04, E-07 |
| P-22 | Analysis choices and shown data disclosed | departs | Topic 7; one film, representative traces not described |
| P-23 | Scatter fits the measurement | not enough detail to tell | Topic 7; scatter about 10% of amplitude in Fig. 3a, no stated noise |
| P-24 | Pump direction reversed at fixed detection | departs | Topic 3; claim B-13 |
| P-25 | Linearity in fluence | departs | Topic 1; claims B-13, E-02 |
| P-26 | Thickness series | departs | Topic 3; claims B-10, B-13 |
| P-27 | Crystal-locked background separated at every azimuth | departs | Topic 5; claims C-10, D-02 |
| P-28 | Temperature dependence tied to independent quantities | departs | Topic 6; claims E-05, E-06 |
| P-29 | Same-film magnetization and DC Hall/Nernst | departs | Topic 8; claims C-03, C-06, A-11, D-09 |
| P-30 | In-plane epitaxy, rocking curve, tilted grains (unverified judgement) | departs | Topic 2; claims A-06, A-09, C-10 |

## Effect on verdicts

No verdict changed. The methods review confirmed the Phase 3 verdicts: the gaps found here (fluence, pump-direction reversal, thickness, same-film magnetization, state preparation, uncertainties) are already the basis of the Partially Supported and Unsupported verdicts, and none of the Supported verdicts depends on a step that Phase 5 found unsound.
