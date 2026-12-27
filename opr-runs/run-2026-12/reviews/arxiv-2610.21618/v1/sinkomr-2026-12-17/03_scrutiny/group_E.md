# Group E: Mechanism, electrical reset and device simulation (Figs 3b, 5, S4, S5)

### E-01: Oxygen vacancy as the candidate defect [29,31,32]

**Claim (verbatim).** "the most plausible candidate so far, and it was previously observed: it is a deep donor with a (2+/0) transition level about 1 eV below the conduction band, its charge-state transitions involve large lattice relaxations [31,32], and anion vacancies of this type have been identified as a source of persistent photoconductivity in II-VI and chalcopyrite semiconductors [29]" (Sec. 3.2, p. 7)

**Internal evidence and literature.** Ref. [29] was opened (C-001, arXiv preprint): it predicts, by first-principles calculation, that VO in n-ZnO gives persistent n-type photoconductivity by photoionisation (VO0 to VO2+ + 2e, optical thresholds about 2.4 to 2.83 eV) and that the large relaxation between the two charge states makes the state metastable; it also notes that calculated (2+/0) levels range from about 0.5 eV above the valence band to about EV + 2.7 eV, which includes the "about 1 eV below the conduction band" of the text (about 2.4 eV above the valence band). So the large relaxation and the PPC class are supported, as a prediction ("identified" overstates a calculation). The (2+/0) number and "previously observed" rest on [31,32], which I could not open (C-009). The source concerns bulk n-ZnO, not Mg-alloyed ZnMgO at a buried interface; its mechanism depends on the high electron affinity of ZnO and its optical thresholds are above 2.4 eV.

**Alternatives and standard practice.** Not applicable to a background statement; the paper itself calls the identification "still just a hypothesis" (p. 8).

**Strongest reading.** Theory predicts vacancy-related metastability and persistent photoconductivity in n-ZnO; applying it to this interface is the paper's hypothesis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; paper: Sec. 3.2, p. 7-8
- **Would settle it:** the full text of [31] and [32] for the level, and a measurement on this stack.
- **Summary:** [29] supports vacancy PPC as a prediction in bulk n-ZnO; the level and "observed" rest on unopened [31,32].

### E-02: Direction of charge transfer deduced from the electrical experiments

**Claim (verbatim).** "The direction of the charge transfer can be deduced from the electrical experiments presented below, independently of the defect identification." (Sec. 3.2, p. 7)

**Internal evidence.** The experiments are: reverse bias erases the potentiated photocurrent and can push it below its initial value (Fig. 5a,b: 0.79 of the first exposure, E-03); the erasure scales with the reverse voltage (Fig. 5d,e, E-07); forward bias maintains the persistent conductance under bias and raises the state in Fig. S4 (a run the authors call qualitative only because of an unplanned negative-bias period); 1450 nm light erases (Fig. 3b). These show that the stored change is controlled by field and by light. Which charge moves, where, and with which sign is a further step: the paper's sign assignment is carried by the SCAPS mapping (E-09, E-10), not by a measurement of the charge (no C-V, admittance, Kelvin probe or capacitance transient). The paper dismisses one alternative (surface photodesorption, E-12) but does not address field-driven drift of mobile ions or vacancies (the standard mechanism of bias-reset in oxide memories, which the paper itself cites as [4], not opened here; C-011), trapping in Se or at the MoO3/Au contact, or a barrier or doping change in ZnMgO by photoionised donors (the effect predicted in [29], which increases the electron concentration).

**Standard practice.** Charge sign and site are established with a capacitance-voltage or admittance measurement of the junction before and after the state change, or with a layer-resolved control (P-26, P-8).

**Strongest reading.** The stored change is erased by reverse bias and by light and is enhanced by forward bias, consistent with a field-controlled charge population; the sign and location of that charge are not measured.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5, pp. 9-10; Fig. S4, p. 22; C-001
- **Would settle it:** capacitance-voltage and admittance spectra of the junction in the potentiated, relaxed and reverse-biased states.
- **Summary:** Field and light control of the stored change are shown; the sign and site of the charge are inferred, not measured.

### E-03: Reverse-bias reset

**Claim (verbatim).** "When a reverse bias of −1 V is applied in the dark instead, only 8 % of the change remains after 5 min, and a second period under bias brings the photocurrent 38 % below its initial value" (Sec. 3.2, p. 9)

**Internal evidence.** Fig. 5b (300 dpi, +/- 0.02): the red series peaks at 1.53 at about 4 min, is at about 1.035 at 9.3 min (5 min later: 0.035/0.53, about 7 %, +/- 4 %: consistent with 8 %), then reaches a minimum of 0.79 at 14.3 min, after which it rises again to 1.45. The minimum, 0.79 of the first exposure, is 21 % below the initial value, not 38 %; relative to the peak the fall is 48 %. Neither equals 38 %. The photocurrent traces of Fig. 5a agree with 0.79 (the first exposure after the second period reads about 115 nA against about 145 nA at the start). The nominally identical first series reach 1.29 (rest) and 1.53 (bias), a 19 % spread between two runs of the same procedure on one device.

**Strongest reading.** A -1 V bias in the dark removes about 90 to 95 % of the change within 5 min and, applied for longer, brings the photocurrent about 21 % below its initial value, after which it can be potentiated again.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b, p. 9
- **Would settle it:** state the normalisation behind "38 %" or correct the value; repeat the reset on a second device.
- **Summary:** The below-initial reset is shown, but Fig. 5b gives 21 %, not the 38 % in the text.

### E-04: Relaxation of the stored state in the dark

**Check.** Fig. 5b grey series: peak 1.29 at about 3.5 min, 1.11 at 8.5 min (5 min later: 0.11/0.29 = 38 %, +/- 7 %), 1.005 at 23.5 min (20 min later: about 2 %). Agrees with 40 % and 2 %. One device, one run (P-20); the relaxation is slow and not monotonic in shape (1.055 at 13.5 min, 1.045 at 18.6 min).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 5b gives 38 % after 5 min and 2 % after 20 min, in one run.

### E-05: Short reverse bias (10 s) is not sufficient

**Claim (verbatim).** "A short application of the reverse bias (10 s) is not sufficient, which shows that the reset is a gradual (analogue) and field-driven process and not just the effect of the bias switching itself." (Sec. 3.2, p. 9)

**Check.** No figure or table shows a 10 s application of the reverse bias; Fig. 5a,b show the 5 min reset and Fig. 5c-e show 1 s resets at read bias. The conclusion that the reset is "analogue" and "field-driven" and not a switching artefact rests on data not shown.

**Strongest reading.** The reset depends on the duration of the reverse bias, as shown by the difference between the 5 min series and the rest in the dark; the 10 s result is asserted only.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2, p. 9 (no figure for the 10 s case)
- **Would settle it:** the reset reproduced for 10 s, 1 min and 5 min in one figure.
- **Summary:** The 10 s result and the inference drawn from it are not shown.

### E-06: Undershoot at 0 V explained by the built-in field

**Claim (verbatim).** "removing it is already a reverse step, so that the built-in field alone empties part of the states which were filled under 0.5 V before the train, and these refill in the dark under the read bias" (Sec. 3.2, p. 9)

**Check.** Fig. 5c shows that interrupting the 0.5 V read bias for 1 s lets the current undershoot below its initial value even at 0 V, recovering in about 10 s. The paper explains this by emptying and refilling of interface states under the read bias, i.e. the read bias itself stores state in the dark. No control is shown in which the same 1 s interruption is applied without a light train, so a generic transient of the junction after a bias interruption (capacitive or trap relaxation) is not separated from a light-written state; Fig. S1 shows only a steady read at 0.5 V. The explanation also implies that persistent photoconductance under 0.5 V is partly maintained by the bias (the paper says so, p. 9).

**Strongest reading.** Interrupting a forward read bias produces an undershoot whose size depends on the voltage applied during the interruption; its cause is not separated from a dark transient.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,d, p. 10; Fig. S1, p. 20
- **Would settle it:** the same read-bias interruption sequence without a light train.
- **Summary:** The explanation is untested; no dark control for the bias interruption.

### E-07: Voltage dependence of the electrical reset

**Check.** Fig. 5d (300 dpi): R at 20 s is about -0.2 at 0 V and about -1.0 at -1.4 V, roughly monotonic with scatter of about 0.2 between neighbouring voltages; R at 2 s is about -0.7 to -1.35. Fig. 5e: R at 0.5 s about 0.56 at -0.25 V and 0.31 at -1 V; at 5 s 0.68 to 0.52. The trend with voltage is visible in both readout modes. One device, one measurement per voltage; the voltage was swept in sequence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 5d,e show the monotonic voltage dependence, in one device and one sweep.

### E-08: Sub-gap erasure consistent with optical or photothermal emptying

**Claim (verbatim).** "photons whose energy is too low to be absorbed in Se (1450 nm, below the Se band gap of about 1.95 eV) erase the potentiated state much faster than a rest in the dark (Figure 3b), which is consistent with an optical or photothermal emptying of trapped carriers rather than with a generation of carriers in the Se" (Sec. 3.2, p. 7-8)

**Check.** The faster erasure is shown (C-03). That 1450 nm photons are not absorbed in Se is physically correct for a band gap of 1.95 eV (Se gap 1.95 +/- 0.04 eV, C-003). The interpretation is hedged ("consistent with", "optical or photothermal"). It excludes carrier generation in Se but not heating of the ITO and Au by the 1450 nm LED, which the paper names as an option; no temperature control. Note that the optical thresholds of the oxygen vacancy in the paper's own source are 2.4 to 2.83 eV (C-001), so the emptied traps are not oxygen vacancies in that picture; the sentence does not say they are.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Hedged reading of Fig. 3b; excludes carrier generation in Se; thermal effect left open as stated.

### E-09: Drift-diffusion model reproduces the changes with a shift of interface charge

**Claim (verbatim).** "The potentiation measured at 365 nm (×1.38) is reproduced by a decrease of the positive interface charge of 2 to 7×1010 q cm−2, and the depression measured at 455 nm (×0.78) by an increase of 4 to 13×1010 q cm−2, depending on the window parameters." (Sec. 3.2, p. 8)

**Check.** Fig. S5 (read, +/- 0.1 on the ratio): Eg 3.6 eV: 365 nm ratio 1.3 at -5 and 1.6 at -10 (x1.38 near -6.5), 455 nm ratio 0.82 at +10 and 0.70 at +20 (x0.78 near +13); Eg 3.9 eV: 365 nm 1.95 at -5 (x1.38 near -2.5), 455 nm 0.73 at +5 (x0.78 near +4). These agree with the quoted ranges. The direction (positive charge lowers, negative raises the photocurrent; larger effect at 365 nm) is as stated in both panels. The agreement is a fit of one free parameter (the charge) to each measured ratio; the model parameters were calibrated to the EQE (window doping, Se lifetime 10 ps: a diffusion length of about 3.4 nm from D = 0.0119 cm2/s), so that only carriers generated within a few nm of the interface are collected and the photocurrent is sensitive to the interface by construction. Se parameters in Table S1 (band gap, mobility) match C-003.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Charge shifts read from Fig. S5 match the quoted ranges; the model is a one-parameter fit per ratio.

### E-10: The two wavelengths drive interface charge in opposite directions

**Claim (verbatim).** "The two wavelengths therefore drive the interface charge in opposite directions, and ultraviolet light reduces the positive charge as expected from electron capture and blue light increases it as expected from photoionisation, which is consistent with the direction that we observed in the electrical experiments." (Sec. 3.2, p. 8)

**Internal evidence.** The model shows that a positive charge shift can lower the photocurrent and a negative shift raise it (E-09); it does not show that the charge is what changed. The assignments "electron capture" for 365 nm and "photoionisation" for 455 nm follow from the sign of the photocurrent change in batch A, and are reversed for 455 nm in batch B, where 455 nm light potentiates (Figs 3a, 5a,b), so the 455 nm process cannot be one fixed process; the paper treats the crossover as batch dependent. Other model parameters (interface recombination, band offset, window doping, Se lifetime) would also change the ratios; S5 reports which parameters allow a similar EQE at both wavelengths, not which reproduce the stored-state change. The model has no leakage and cannot be used for the dark conductance (S5), the quantity most of the electrical experiments use, so the claimed consistency with "the direction that we observed" is a qualitative sign match: reverse bias lowers the photocurrent below its start (Fig. 5b), which fits a positive charge increase.

**Literature.** In [29] (C-001) VO photoionisation gives a persistent increase of free electrons; the paper's photoionisation step adds positive interface charge but its dark-conductance observation is read as electron capture, so the picture rests on the paper's own sign assignment.

**Strongest reading.** Interface charge shifts of 1e10 to 1e11 q cm-2 of opposite signs can reproduce the two photocurrent changes in the model; whether the charge is what changes is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S5, p. 23; Sec. 3.2, p. 8; Fig. 3a, p. 6; C-001
- **Would settle it:** a measurement of the interface charge in each state (C-V, admittance) and a sensitivity analysis of the ratios to the other model parameters.
- **Summary:** Model reproduces both ratios with a charge shift of opposite signs; it does not show that the charge is what changes.

### E-11: Low EQE indicates collection limited by the junction

**Claim (verbatim).** "The low external quantum efficiency of the devices (about 15 %, and it is decreasing at higher flux) indicates that the collection of the photogenerated carriers is limited by the junction" (Sec. 3.2, p. 8)

**Check.** The low EQE shows poor collection. Recomputing from Table S1: with mobility 0.46 cm2 V-1 s-1 (C-003) and a bulk lifetime of 10 ps, the diffusion length is sqrt(0.0119 cm2/s x 1e-11 s) = 3.4 nm, and 13 % of the 455 nm photons are absorbed within 5 nm of the interface (Fig. 4c, D-04); the model's 12 to 15 % EQE is therefore carried by carriers generated within a few nm of the interface, with the 500 nm Se bulk contributing nothing. That is collection limited by the Se bulk lifetime and the near-interface region together, rather than by "the junction" alone; the calibrated lifetime is itself fitted, and Todorov's 100 nm Se devices collect far more. The remark that the EQE decreases at higher flux is consistent with the first-pulse values of Fig. 2b (about 3 % at 1.5e15). The inference stands in spirit (photocurrent dominated by the interface region); the attribution to the junction is not separated from the Se bulk.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table S1, p. 23; Fig. 4c, p. 7; C-003
- **Would settle it:** EQE of devices with different Se thicknesses and a fit of the lifetime independent of the EQE.
- **Summary:** Photocurrent dominated by the near-interface region; what limits collection (junction versus Se bulk lifetime) is not separated.

### E-12: Photodesorption of oxygen is unlikely

**Check.** The argument from the geometry (interface buried beneath 500 nm of Se and Au) is valid for surface photodesorption, and the additional argument that a surface process would not explain the depression by low-energy photons or the electrical reset is reasonable. The statement does not address other alternatives (E-02). It is correctly limited to the mechanism named.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Valid geometric argument against surface photodesorption; other alternatives are treated in E-02.

### E-13: Abstract mechanism: potentiation is interface defects filled with electrons

**Claim (verbatim).** "the stored state is erased by a reverse bias in a voltage-dependent way and by sub-gap light, which indicates that potentiation corresponds to interface defects filled with electrons, in agreement with drift-diffusion simulations" (Abstract; Sec. 3.2; Conclusions)

**Internal evidence.** Established: the stored change in batch B is erased by reverse bias with a voltage dependence (E-07, E-03) and accelerated by 1450 nm light (C-03), and a drift-diffusion model can reproduce the batch A photocurrent ratios with small interface-charge shifts of opposite signs (E-09). Not established: that the stored change is a population of electrons trapped in interface defects. There is no direct measurement of interface charge or of trap occupancy; the claim that the direction can be deduced independently of the defect identification (E-02) does not hold as stated, and the interpretation of the dark-conductance undershoot rests on an untested bias-interruption explanation (E-06). The paper hedges in the text ("is consistent with", "still just a hypothesis", p. 8) and in Sec. 4 (finer crossover mapping and temperature-dependent rates "would allow a quantitative test"), yet the abstract and the Conclusions state the attribution. The experiments of Figs 3b and 5 are in batch B, the simulation matches batch A, and the two batches have opposite 455 nm behaviour (C-06). The oxygen-vacancy model in C-001 predicts a persistent increase of free electrons by photoionisation, and has optical thresholds above 2.4 eV, which differ from the paper's sign assignment and from the sub-gap erasure.

**Literature.** C-001 supports vacancy-related metastability in n-ZnO as a class; it does not test this interface.

**Alternatives.** Mobile-ion or vacancy drift under bias (the standard oxide-memory mechanism, [4] cited by the paper), photoinduced doping change in ZnMgO (the effect of C-001), trap states in Se or at the MoO3/Au contact, a thermal effect of the 1450 nm LED. None is excluded by a measurement.

**Strongest reading.** The stored state in batch B is field- and light-erasable, which is consistent with, and does not exclude, a field-controlled population of charged interface traps.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 3b, p. 6; Fig. 5, pp. 9-10; Fig. S5, p. 23; Sec. 3.2, p. 8; C-001
- **Would settle it:** capacitance-voltage, admittance or deep-level measurements on the same devices in each state, plus a control with a different window (for example TiO2) or Se thickness to locate the traps.
- **Summary:** Erasure by field and light is shown; "interface defects filled with electrons" is a consistent hypothesis, not an established identification.

## Group E summary

- Verdicts: 5 Supported, 6 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-07, E-08, E-09, E-10 (E-13); E-13 (H-03)
- Registry changes made in this phase: none
