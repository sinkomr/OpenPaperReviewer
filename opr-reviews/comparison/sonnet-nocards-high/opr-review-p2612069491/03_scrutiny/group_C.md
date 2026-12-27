# Phase 3: Group C: Power dependence, I-V curves and illumination method (300 nm film)

### C-01: Dome I rise of Tc-onset

**Claim (verbatim).** "Tconset first undergoes a slight enhancement from 86.1 K to 87.1 K at low power densities (up to 27.7 mWcm-2)." (p. 6; Fig. 2g)

**Internal evidence.** Fig. 2g shows Tc-onset rising from about 86.1 K (0) to about 86.8 K (13.8) and 87.1 K (27.7 mW/cm2): about +1.0 K. The paper's dark Tc-onset for this film is 86.57 K in Fig. 1g and about 87.1 K in Fig. 2d (the pristine wavelength-series point), so the 'enhanced' value equals a dark value from another run, and the spread between dark values (about 1 K) equals the effect. No uncertainty or repeat is given. For the 15 nm film the rise is 0.4 K (81.7 to 82.1 K), and the Fig. 1g dark Tc-onset of that film is already 82.10 K.

**Literature.** Light-induced Tc increases in oxygen-deficient YBCO are documented (refs 9-11; abstract of ref 11 read, C-009), but there the effect is persistent and large in metallic oxygen-deficient films, a different regime from a 1 K shift in a film the paper calls optimally doped.

**Alternatives.** Run-to-run variation of the dark Tc (about 1 K between this paper's own dark runs), thermometer offset, or measurement history (ascending power sequence with persistent photoconductivity) would each give a small apparent rise. None is tested.

**Standard practice.** An effect of 1 K on a quantity whose repeatability is not stated needs repeat runs, a stated uncertainty and a reversed sweep (P-3, P-21, P-25, P-26). (Checklist items: P-3, P-21, P-25, P-26.)

**Strongest reading.** In one ascending series, Tc-onset rose by about 1 K between 0 and 27.7 mW/cm2; whether this exceeds the run-to-run variation of the dark Tc (about 1 K in the paper's own figures) is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g, Fig. 2d, Fig. 1g
- **Would settle it:** Repeated dark and low-power sweeps in separate cooldowns with a stated uncertainty on Tc-onset, and a descending-power sweep.

### C-02: Tc-onset minimum of 71.2 K

**Check.** In Fig. 2g, at 155.9 mW/cm2 the three series read about 74 K (Tc-onset, grey squares), 72.6 K (Tc-0.5Rn, red) and 71.2 K (Tc-zero, blue). The value 71.2 K is therefore the Tc-zero, not the Tc-onset; Fig. 5, which is said to be derived from Tc-onset, has its minimum near 75 K. The text value disagrees with the paper's own figure by about 3 K.

- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 2g, Fig. 5
- **Would settle it:** Correct the text to the plotted Tc-onset minimum (about 74 K) or state that 71.2 K is the Tc-zero.

### C-03: Tc-onset recovery to 81.6 K

**Claim (verbatim).** "Subsequently, upon increasing the intensity to 181.4 mWcm-2, Tconset rapidly recovers to 81.6 K." (p. 6; Fig. 2g)

**Internal evidence.** Fig. 2g shows Tc-onset at about 74 K (155.9), about 75 K (about 165), about 78 K (about 170) and 81.6 K (181.4 mW/cm2): a rise of about 7.5 K over a 16 percent increase in power, through several intermediate points, so the recovery is more than a single point. The 81.6 K value is below the dark 86 K. The same sweep gives Rn that is still rising (Fig. 2f). The tangent-construction Tc values are read from curves in Fig. 2e that are legible but not individually labelled.

**Literature.** None cited for the recovery.

**Alternatives.** A jump of this steepness over a few mW/cm2 is also what a change in the actual illuminated power or spot position, a change in contact heating, a jump of the temperature offset, or the order of the measurement would produce; none is excluded. Power densities come from a calibration in Fig. S2 (not supplied).

**Standard practice.** A non-monotonic result that is the paper's main finding should be repeated, with a denser power grid across the transition and a reversed sweep. (Checklist items: P-7, P-11, P-19, P-25.)

**Strongest reading.** In this one series Tc-onset recovers from about 74 K to 81.6 K between 155.9 and 181.4 mW/cm2 through several intermediate points.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g

### C-04: Tc-zero and Tc-0.5Rn follow the same trend

**Check.** Fig. 2g shows Tc-zero and Tc-0.5Rn following the same rise, dip and partial recovery as Tc-onset, at lower values. Same series, so this is not an independent confirmation.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: Rn(90 K) is non-monotonic

**Check.** Fig. 2f: Rn(90 K) is about 1.43 ohm at 0, rises to about 1.89 ohm near 240 mW/cm2 (+33 percent), falls to 1.52 ohm near 417 and 1.61 ohm at 833 mW/cm2. The curve is non-monotonic as stated. Its peak (about 240 mW/cm2) lies at a different power than the Tc dip (155.9) or the Tc recovery (181.4).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-06: ramp-rate control removes thermometry error

**Claim (verbatim).** "Control experiments with different ramping rates can eliminate the issue of inaccurate thermocouple temperature measurements (Fig. S5)." (p. 6; Fig. S5)

**Internal evidence.** The control is in Fig. S5, which was not supplied, so its content cannot be judged. In the main text no thermometer position, calibration or sample-temperature check is given. The incident power is up to 833.0 mW/cm2 on a spot of radius 5.9 mm (area pi x 0.59^2 = 1.09 cm2), about 0.91 W incident, 0.19 W at 172.9 mW/cm2.

**Literature.** Bozbey et al. 2003 (C-012, abstract) concerns YBCO transition-edge bolometers, i.e. films held in their transition respond to absorbed light as thermal sensors; it is a reason why the temperature of the film under light needs independent justification.

**Alternatives.** Varying the ramp rate tests thermal lag between the thermometer and the sample. It does not test a steady temperature offset between the film and the thermometer caused by absorbed light, which would remain the same at any ramp rate and would shift Tc by that offset. A ramp-rate control can therefore not by itself 'eliminate' thermometry inaccuracy under illumination.

**Standard practice.** A sample-side thermometer (or a calibration of the film's own resistance against temperature in the dark with the same contacts, compared with the illuminated state) is the usual check (P-24). (Checklist items: P-5, P-6, P-8, P-24.)

**Strongest reading.** Cannot be judged: the control is not available, and as described it addresses lag, not steady offset.

- **Verdict:** Cannot Evaluate
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. S5 not supplied; p. 5 spot radius and power density
- **Would settle it:** Fig. S5 together with an independent film-temperature measurement under illumination (for example a calibrated film-resistance thermometer in the normal state, or a thermometer on the sample).

### C-07: hysteretic I-V curves and weak links

**Claim (verbatim).** "Near the superconducting transition temperature, the I–V curves exhibit hysteretic loops and nonlinear behavior, reflecting the competition between superconducting phase coherence and normal-state fluctuations arising from multiple superconducting regions or weak-link effects17." (p. 6; Fig. 2h)

**Internal evidence.** Fig. 2h shows I-V curves between plus and minus 10 mA from 71.4 to 81.4 K at 172.9 mW/cm2 with hysteretic, nonlinear loops. The paper's next sentences attribute similar behavior in wires to self-stabilizing hot spots. Hysteresis in the I-V curves of a resistively shunted superconductor at high currents is a standard signature of Joule self-heating; the film dimensions and current density are not stated.

**Literature.** Ref 17 (Tafuri and Kirtley, weak links in cuprates; record matches, not read) is a general review of weak links. It supports that weak links give nonlinear I-V behavior; not read for hysteresis.

**Alternatives.** Joule heating by the transport current of up to 10 mA (hot-spot hysteresis) and laser heating are alternatives to weak links. The paper names hot spots in the following sentence but then does not return to the point.

**Standard practice.** Hysteretic I-V loops are normally tested for self-heating by pulsed-current measurements or by varying the bath conditions. (Checklist items: P-8, P-24.)

**Strongest reading.** Hysteretic nonlinear I-V loops appear at 172.9 mW/cm2 in the transition; the weak-link attribution is not distinguished from self-heating, which the paper itself raises.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h, p. 6-7
- **Would settle it:** I-V curves at lower currents and pulsed current, with film dimensions, to give current density.

### C-08: hot spots under light in wires (refs 18, 19)

**Claim (verbatim).** "These phenomena are also commonly observed in superconducting wires due to the formation and evolution of self-stabilizing hot spots under light illumination18,19." (p. 6-7)

**Internal evidence.** No data of the paper are involved. The statement says I-V hysteresis and nonlinearity are commonly observed in wires owing to hot spots 'under light illumination'.

**Literature.** Ref 19 (Stockhausen et al., abstract read, C-007) studies self-heating in NbN microbridges through the hysteresis current density, with thermal-balance modeling: current-driven self-heating, no illumination. Ref 18 (Il'in et al., abstract read, C-008) is about the cross-section dependence of the critical current in Nb and NbN bridges; its abstract mentions neither hot spots nor illumination. So both are about current-driven effects in different materials and geometry; the statement 'under light illumination' is not what either reports (as far as their abstracts show; full texts not read).

**Alternatives.** Not applicable to a citation claim. The inference left to the reader, that the hysteresis in Fig. 2h is understood as a hot-spot effect, is itself a statement that the film is heated.

**Standard practice.** A citation for light-induced hot spots would be a photoresponse study (for example nanowire single-photon detectors, cited in refs 1 and 2). (Checklist items: P-8, P-24.)

**Strongest reading.** Hot-spot self-heating hysteresis in thin superconducting bridges is documented (ref 19), for current-driven heating; the 'under light illumination' part is not supported by the sources as read.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-008
- **Would settle it:** Full texts of refs 18 and 19, or a photoresponse reference for hot-spot formation.

### C-09: negligible photovoltaic effect implies few oxygen defects

**Claim (verbatim).** "In our experiments, the photovoltaic effect is negligible, as no variation of I–V curves or open circuit voltage is observed even at the maximum laser intensity. This indicates a relatively low concentration of oxygen defects in the YBCO films20." (p. 7)

**Internal evidence.** No voltage or I-V data under illumination without current, no contact configuration and no laser spot position are shown for this statement. The paper's own mechanism for Dome I is a change in oxygen content (p. 10), which sits uneasily with 'a relatively low concentration of oxygen defects'.

**Literature.** Ref 20 (Yang et al., full text read, C-001): the photovoltaic effect in YBCO ceramics with Ag-paste contacts arises at the superconductor-metal interface (proximity potential); the authors report no voltage or I-V change when the laser spot is away from the electrodes ('no variation of I-V curves and no Voc can be observed'), and the text does not mention defects or oxygen concentration. So the source ties the photovoltaic effect to the contact interface and does not link it to oxygen defects.

**Alternatives.** The absence of a photovoltage is expected for a spot not on a contact interface (ref 20's own result), and says nothing about oxygen defect concentration.

**Standard practice.** Defect concentration would be inferred from Tc, c-axis length, Hall or Raman data against a calibration. (Checklist items: P-6, P-8.)

**Strongest reading.** No photovoltage was reported in this paper's measurements (no data shown); the inference to a low oxygen-defect concentration is not supported by ref 20 or by any measurement in the paper.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; paper: p. 7, p. 10
- **Would settle it:** A direct defect or oxygen-content measurement, such as Raman O(4) line position (as used in ref 21) or a c-axis-versus-oxygen calibration.

### C-10: 532 nm penetration depth of 70-80 nm

**Claim (verbatim).** "The penetration depth of the 532 nm laser in YBCO has been reported to be 70–80 nm21." (p. 9)

**Internal evidence.** The 70-80 nm value is taken from ref 21 and used to claim the 15 nm film is fully penetrated and about a quarter (75/300) of the 300 nm film. The arithmetic 75/300 = 0.25 is correct.

**Literature.** Ref 21 (Li et al., Raman studies of laser-written patterns, abstract read, C-004): the abstract describes laser writing in O2 or N2 at power densities of about 2 mW/um2 and the Raman signature of oxygen content; it does not mention a 532 nm penetration depth. The full text was not reached, so whether 70-80 nm appears there could not be checked.

**Alternatives.** Optical absorption depth in YBCO at 532 nm depends on orientation and oxygen content; the quantity needs the c-axis optical constants.

**Standard practice.** An optical absorption depth would be cited from ellipsometry or reflectance data on c-axis films. (Checklist items: P-15.)

**Strongest reading.** Cannot be judged: the source's full text was not read.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 9; C-004
- **Would settle it:** The full text of ref 21, or ellipsometry data for c-axis YBCO at 532 nm.

### C-11: laser spot size and intensity calibration

**Claim (verbatim).** "with a laser spot size of 5.9 mm in radius and laser intensity calibrated in Fig. S2." (p. 3; Fig. S2)

**Internal evidence.** The calibration is in Fig. S2 and was not supplied. The main text does not state whether the intensity is the peak or the average over the spot, whether the beam is uniform, the sample size relative to the 11.8 mm spot diameter, the reflectance, or the power meter and its uncertainty. The quoted powers are written to four significant figures (155.9, 172.9, 181.4, 241.8) with no uncertainty. At 833.0 mW/cm2 the spot of area 1.09 cm2 carries about 0.91 W.

**Literature.** No literature involved.

**Alternatives.** A jump in Tc between 155.9 and 181.4 mW/cm2 sits within a 16 percent change of power; the uncertainty of the calibration is comparable.

**Standard practice.** Power density is normally given with its measurement method, beam profile and uncertainty (P-3, P-5). (Checklist items: P-3, P-5, P-24.)

**Strongest reading.** Cannot be judged: the calibration is not available.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig. S2 not supplied
- **Would settle it:** Fig. S2, with beam profile, the sample-to-spot geometry and the power-meter uncertainty.

## Group C summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-10
- Registry changes made in this phase: none
