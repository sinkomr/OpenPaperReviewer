# Group D: Hysteresis and resonance feature

### D-01: Hysteretic Fraunhofer pattern

**Claim (verbatim).** "The main-lobe maxima exhibit clear sweep-direction dependence, revealing a hysteretic response" (p. 9, Fig. 3a)

**Internal evidence.** Fig. 3a shows the two sweep directions with maxima at -6 G and +22 G, visibly displaced. One sweep range (±200 G) is shown.

**Literature.** Qiu et al. [C-002] report magnetic-history dependence in similar stacked junctions, with hysteresis after large field bias.

**Alternatives.** The cause is judged in D-02.

**Standard practice.** Repeat loops would be good to have.

**Strongest reading.** As written: the pattern depends on sweep direction.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a; C-002
- **Summary:** The two maps are visibly displaced, maxima marked at -6 and +22 G.

### D-02: Hysteresis read as interfacial magnetism

**Claim (verbatim).** "Such behavior is consistent with a field-history-dependent magnetic state at the junction interface … The observation therefore supports the presence of interfacial magnetism in the present vdW junction." (p. 10)

**Internal evidence.** The shift is shown. No temperature, sweep-range or reference-junction data accompany it.

**Literature.** Hysteretic patterns occur in junctions with ferromagnetic barriers [C-008]. Surface ferromagnetism in FeTe1-xSex has Kerr evidence [C-004], polar, hence out-of-plane, whereas the model here takes in-plane moments. Qiu et al. [C-002] attribute in-plane hysteresis in FTS junctions to ferromagnetism. A trapped vortex shifts Ic(B) in non-magnetic junctions [C-001].

**Alternatives.** Flux pinned in the electrodes after sweeping to ±200 G, and magnet remanence, both produce sweep-direction shifts.

**Standard practice.** P-3 not met for this device.

**Strongest reading.** The hysteresis is consistent with interfacial magnetism, which independent work makes plausible, but does not by itself show it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; C-001; C-002; C-004; C-008
- **Would settle it:** Hysteresis against maximum sweep field and temperature (below and above Tc), with a non-magnetic reference junction in the same magnet.
- **Summary:** Consistent with magnetism, but magnet remanence and flux pinned in the superconducting flakes are not excluded.

### D-03: Prior hysteretic patterns in FTS junctions

**Claim (verbatim).** "Similar hysteretic Fraunhofer patterns have also been reported in vdW Josephson junctions formed by stacking independently exfoliated FTS flakes" (p. 10)

**Internal evidence.** Citation only.

**Literature.** Qiu et al. [C-002] report a resistance hysteresis loop, and that after large field bias the critical-current map shows hysteresis while the Fraunhofer patterns become ill-developed.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Magnetic hysteresis, including in critical-current maps, was reported in such junctions; the same paper also reports a field-free diode, which this sentence and the rest of the paper do not mention.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002
- **Would settle it:** Cite the specific result: history dependence of resistance and critical current after large field bias, and the field-free diode.
- **Summary:** The source reports hysteresis after large field bias with ill-developed patterns, not clean shifted patterns like Fig. 3a.

### D-04: Fixed-voltage feature

**Claim (verbatim).** "this feature remains concentrated around a nearly field-independent characteristic voltage, 𝑉𝑉MR ≅ 170 μV. Notably, the feature appears within the Fraunhofer lobes and is suppressed near the nodes." (p. 10, Fig. 3b)

**Internal evidence.** Fig. 3a already shows the dV/dI structure, so it does not depend on the binning (P-5); Fig. 3b places it at ±170 µV, following the lobes. Supp. Fig. 4a shows it under By.

**Literature.** None needed.

**Alternatives.** None for the observation.

**Standard practice.** No uncertainty on 170 µV is given; optional.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a-b, Supp. Fig. 4a
- **Summary:** Visible in both dV/dI and bin-count maps, for both field directions.

### D-05: Exclusion of Fiske steps

**Claim (verbatim).** "This behavior distinguishes it from conventional Fiske resonances29-32, which originate from geometric cavity modes of the Josephson junction" (p. 10, Supp. Note 4A)

**Internal evidence.** The feature is strongest at the pattern centre, where Fiske steps of a uniform junction vanish, and stays at 170 µV under Bx and By with junction lengths 16.7 µm and 7-8.7 µm (Supp. Fig. 4).

**Literature.** Standard Fiske theory; no source is needed for the length scaling stated in Eq. (S6).

**Alternatives.** Resonances of the flakes, electrodes or substrate not tied to the junction length are not covered by this argument; see D-06.

**Standard practice.** Adequate for the Fiske alternative specifically.

**Strongest reading.** As written, for junction cavity modes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b, Supp. Fig. 4
- **Summary:** Maximum weight at the pattern centre and the same voltage for 17 µm and 8 µm directions argue against junction Fiske modes.

### D-06: Resonance identified as magnetic

**Claim (verbatim).** "Magnetic-field measurements reveal a hysteretic Fraunhofer pattern and magnetic-resonance-induced voltage feature, evidencing interfacial magnetism coupled to the Josephson current." (Abstract; pp. 10, 13)

**Internal evidence.** The voltage does not move with field up to ±200 G in either direction. Field independence is also what any fixed electromagnetic mode does. No measurement is sensitive to magnetization as such. The simulation reproduces the shape once ωM is put in (D-08).

**Literature.** Resonance between Josephson oscillations and magnetization in φ0 junctions is predicted theory [C-009]; it does not identify this feature.

**Alternatives.** An electromagnetic mode of the flakes, leads or environment near 82 GHz, pumped by the ac Josephson current, would also follow Ic(B) and be independent of field direction.

**Standard practice.** One line of evidence for a tier-3 identification (P-6).

**Strongest reading.** The junction has a finite-voltage feature at about 170 µV whose strength follows the Josephson current; a magnetic resonance is one candidate.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, Supp. Fig. 4; C-009
- **Would settle it:** A test that only a magnetic mode passes: shift of the resonance with large static field, temperature dependence near the magnetic ordering, or independent spectroscopy of an 82 GHz mode.
- **Summary:** A resonance-like feature tied to the Josephson current is shown; that it is magnetic is not tested.

### D-07: Frequency conversion

**Check.** Recomputed: 2e × 170 µV / h = 82.2 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 10
- **Summary:** 2eV/h = 82.2 GHz.

### D-08: Simulated resonance steps

**Claim (verbatim).** "Numerical simulations combining Landau–Lifshitz–Gilbert (LLG) dynamics with a resistively and capacitively shunted junction (RCSJ) model reproduce the observed behavior, including voltage steps at ±𝑉𝑉MR" (p. 10, Fig. 3d)

**Internal evidence.** Fig. 3d reproduces steps that follow the lobes. Its voltage axis has no values. (S7) sets ωM/ωJ = 0.87, with ωJ = 2eI1R/ħ. From Figs. 1d-2a, IcR is about 35 µA × 2.7-3 Ω ≈ 100 µV, so a 170 µV resonance corresponds to ωM/ωJ of order 1.7, about twice the input (I1 read from Supp. Fig. 3 is near Ic/1.2, which raises it). A different effective R would remove the mismatch; R is not stated. This estimate is this review's.

**Literature.** None needed.

**Alternatives.** Any damped oscillator of the same frequency coupled to φ gives similar steps.

**Standard practice.** P-12: the resonance frequency is an input, so reproducing its position is not a test.

**Strongest reading.** An RCSJ junction coupled to a resonator produces steps of this shape.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d, Eqs. (S4), (S7)
- **Would settle it:** State R, I1 and ωM used, and label the voltage axis of Fig. 3d in volts.
- **Summary:** Shape is reproduced with the frequency set by input; the voltage scale is not shown and the stated ratio does not match the measured IcR.

### D-09: Softened antiferromagnetic resonance

**Claim (verbatim).** "Such an intermediate energy scale is naturally explained by our model, in which predominantly in-plane magnetic moments, ferromagnetically aligned … are antiferromagnetically coupled between the top and bottom layers via a relatively weak interlayer exchange interaction" (pp. 10-11)

**Internal evidence.** A frequency between two broad ranges can be fitted by many mechanisms. Supp. Note 1 gives ωM = γ√((Jex+K2)K1)/(µ0 Ms) with BM = √((Jex+K2)K1)/Ms and (S4) BM = 2000 G. Assuming g ≈ 2 (28 GHz/T), BM = 0.2 T gives about 6 GHz; 82 GHz needs about 2.9 T. The µ0 convention in these definitions is inconsistent as printed, so the check carries that caveat. Simulations set ωM/ωJ separately and use BM only to scale the field.

**Literature.** The cited FMR and AFMR ranges are for other materials and fix nothing about FTS.

**Alternatives.** A ferromagnet with a large anisotropy field; a non-magnetic mode.

**Standard practice.** No independent determination.

**Strongest reading.** The proposed structure is a hypothesis compatible with choosing a resonance frequency.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. (S1), (S4)
- **Would settle it:** Independent values of Jex, K1 and Ms, or a measurement of the mode against field large enough to resolve an antiferromagnetic resonance.
- **Summary:** No exchange or anisotropy value is determined, and the simulation's BM = 2000 G corresponds to a few GHz, not 82 GHz.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-09
- Registry changes made in this phase: none
