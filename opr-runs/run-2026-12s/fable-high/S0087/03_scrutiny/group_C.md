# Phase 3, Group C: Ambient-pressure transport and superconductivity

Passages re-read: Results p. 6-7; Fig. 2a to 2f, 3a, 3d (cropped at 400 to 800 dpi). Recomputed quantities use a = 9.9093 Å for Rh17S15 [C-002], two formula units per cell: cell volume 9.730 × 10^-28 m^3, 4.865 × 10^-28 m^3 per formula unit.

### C-01: Tc suppressed from 5.3 K to 1.85 K by Fe

**Claim (verbatim).** "The superconducting transition temperature (Tc), defined as the onset temperature of superconductivity, is progressively suppressed by Fe doping, decreasing from 5.3 K for (x = 0) to 1.85 K for (x = 0.48)." (Results, p. 6; Fig. 2a, 2c)

**Internal evidence.** For x = 0 and 0.10 the transitions are shown three ways: zero resistance (Fig. 2a inset), diamagnetic screening with Tc = 5.3 and 4.7 K (Fig. 3a), and a heat-capacity jump (Fig. 2g). The screening is of the right size: full screening at 10 Oe is −10/(4π × 7.61 g/cm^3) = −0.105 emu/g; the measured −0.205 emu/g is 1.96 times that, as demagnetisation allows. For x = 0.27, 0.34 and 0.48 the only evidence in the main text is three points in Fig. 2c (1.95, 1.9, 1.85 K); the curves are in Fig. S7, S10, S12 (not available); magnetisation and heat capacity stop at 2 K. Across this range Tc is flat while the Fe content nearly doubles: "progressively" describes x = 0 to 0.27 only.

**Literature.** [C-003] found no superconductivity down to 1.5 K at a nominal x ≈ 1, consistent with suppression by Fe.

**Alternatives.** For x ≥ 0.27, an onset near 1.9 K that does not move with composition is also what a minority superconducting fraction of fixed composition would give; nothing in the main text excludes it.

**Standard practice.** A second probe for the low-Tc samples (P-3, P-12).

**Strongest reading.** Bulk Tc falls from 5.3 K (x = 0) to 4.7 K (x = 0.10); for x = 0.27 to 0.48 a resistive onset near 1.9 K is reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a inset, 2c, 2g, 3a; Results p. 6
- **Would settle it:** R(T) of x = 0.27 to 0.48 down to zero resistance, with susceptibility below 2 K.
- **Summary:** Bulk suppression is shown for x = 0 and 0.10; for x = 0.27 to 0.48 only a flat resistive onset near 1.9 K is reported, with the data in unavailable supplementary figures.

### C-02: No superconductivity at x = 0.67 down to 0.4 K

**Claim (verbatim).** "For x = 0.67, no superconductivity is observed down to 0.4 K." (Results, p. 6)

**Internal evidence.** The data are in Fig. S14, not available. In the main text, Fig. 2a (to 2 K) and Fig. 3a (to 2 K) show no transition for this sample, which is consistent with the claim but does not reach 0.4 K.

**Literature.** Consistent with [C-003] (no superconductivity to 1.5 K at higher Fe content).

**Alternatives.** None needed.

**Standard practice.** Nothing beyond showing the curve.

**Strongest reading.** No transition above 2 K is visible in the main-text figures.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results p. 6 (Fig. S14 not available); Fig. 2a, 3a
- **Would settle it:** Fig. S14.
- **Summary:** The 0.4 K data are in a supplementary figure that was not available; the main-text figures show no transition above 2 K.

### C-03: Negative, quasi-linear Hall resistivity at 10 K

**Check.** Fig. 2b shows ρyx negative and close to linear up to 9 T for all six samples (slight curvature for x = 0); a negative Hall coefficient is the ordinary basis for "dominant electron-type" response. The curves for x = 0.27, 0.34, 0.48 and 0.67 coincide within the line width, which the paper describes as a plateau; four separately grown compositions giving one curve is noted under P-18 and discussed in C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2b shows negative, nearly linear Hall resistivity for all six samples.

### C-04: Carrier density from 1/(eR_H), rising then constant with x

**Claim (verbatim).** "The electron carrier density ne can thus be estimated from ne = 1/(eRH) ... the carrier density ne initially increases with doping and then plateaus upon further Fe substitution" (Results, p. 6; Fig. 2c)

**Internal evidence.** The arithmetic reproduces: ρyx(9 T) = −12.0 μΩ cm (x = 0) and −2.2 μΩ cm (x ≥ 0.27) in Fig. 2b give 4.7 × 10^26 and 2.6 × 10^27 m^-3; Fig. 2c plots 0.40 and 2.5 × 10^27. As a carrier density it fails:

- The paper has "Two bands" crossing E_F (p. 5), and across the 60 K hump "the Hall coefficient reverses its sign" (p. 3). Such a coefficient is a mobility-weighted sum of electron and hole terms; 1/(eR_H) is neither density.
- The step from x = 0.10 to 0.27 is (2.5 − 0.45) × 10^27 m^-3 × 4.865 × 10^-28 m^3 = 1.0 electron per formula unit for 0.17 added Fe, about 6 per Fe; a further 0.40 Fe adds none.
- The Discussion has Fe introducing holes (p. 13); here electron density rises five-fold.
- Linearity in field does not show one carrier type: at x = 0.27 the Hall angle is 2.2/227 = 0.010 at 9 T, where a two-band Hall resistivity is linear for any densities.

**Literature.** [C-002]: "both electron-like and hole-like pockets". [C-001], whose estimate the paper follows, calls it "a crude estimate".

**Alternatives.** A changed mobility balance; an anomalous Hall term from Fe moments.

**Standard practice.** A two-band analysis (P-23, P-4); m* and T_F use n_e.

**Strongest reading.** The 10 K Hall coefficient is negative, falls five-fold between x = 0.10 and 0.27, then stays constant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b, 2c; Introduction p. 3; Results p. 5; Discussion p. 13; C-002
- **Would settle it:** a two-carrier fit of the Hall and longitudinal resistivity, or quantum oscillations.
- **Summary:** The Hall number is computed correctly, but with two carrier types and a sign-changing Hall coefficient it is not a carrier density; its step implies six electrons per Fe.

### C-05: Logarithmic upturn of the resistivity at x = 0.27

**Claim (verbatim).** "revealing a clear-cut logarithmic increase in resistivity with decreasing temperature, which is consistent with a Kondo-like scattering scenario" (Results, p. 6; Fig. 2e, Fig. S7)

**Internal evidence.** The semi-logarithmic plot is Fig. S7 (not available). Fig. 2e shows the same data on a linear scale: ρ rises from 223.3 μΩ cm at 33 K to 227.0 μΩ cm at 7 K, an upturn of 1.7%, and the "-lnT" line follows the points between about 12 and 30 K, a factor 2.5 in temperature. Over so short a span a −ln T law and a −T^0.5 law cannot be told apart by eye, and no fit comparison is given in the main text.

**Literature.** [C-003] reports resistivity minima of this kind in Rh17S15 substituted with Pd, Ir, Se and Ni and fits them with "ρ(T) = ρ0 − aT^0.5 + bT^c", the form for disorder-enhanced electron-electron interaction; it describes the minimum as "presumably disorder induced". [30] to [33] were not opened.

**Alternatives.** Electron-electron interaction in a disordered metal (ρ(8 K) is of order 100 μΩ cm or more in all samples); weak localisation; scattering from freezing spins. The paper's argument against the first two is in the Supplementary Information (C-07).

**Standard practice.** A fit over at least a decade, or a statistical comparison of the two forms (P-10, P-26).

**Strongest reading.** For x = 0.27 the resistivity rises by 1.7% on cooling from 33 K to 7 K, in a way that a logarithm describes between 12 and 30 K; this is compatible with Kondo scattering and with disorder-driven corrections.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; C-003
- **Would settle it:** fits of −ln T and −T^0.5 over the full upturn with residuals, in zero field and in field.
- **Summary:** A 1.7% upturn follows a logarithm over a factor 2.5 in temperature, too short a range to call clear-cut or to separate it from a square-root law.

### C-06: Field suppresses the upturn, reflecting Kondo-resonance splitting

**Claim (verbatim).** "this resistivity upturn is suppressed by the application of a magnetic field (Fig. S7), reflecting the splitting of the Kondo resonance induced by magnetic fields" (Results, p. 6)

**Internal evidence.** Fig. S7 was not available. Fig. 2d shows that at 10 K the magnetoresistance of x = 0.27 is negative at low field and small: the curve is marked "×10" and reaches −1.5 in plotted units, i.e. about −0.15%, before turning positive near 7 T. A −0.15% change against a 1.7% upturn is consistent with a partial suppression at most.

**Literature.** [C-003] reports the minimum temperature of its (non-Fe) doped samples to be "independent of magnetic field", and for its Fe sample "no significant effect of application of magnetic field of upto 1 T". [34], [35] not opened.

**Alternatives.** Negative magnetoresistance from suppression of spin-disorder scattering or from weak localisation gives the same sign.

**Standard practice.** P-26.

**Strongest reading.** Cannot be formed without Fig. S7.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results p. 6 (Fig. S7 not available); Fig. 2d
- **Would settle it:** Fig. S7, with the size of the field effect compared with the size of the upturn.
- **Summary:** The field dependence of the upturn is in a supplementary figure that was not available; the main-text magnetoresistance at 10 K is only about −0.15%.

### C-07: Electron-electron interaction and weak localisation excluded

**Claim (verbatim).** "these mechanisms are unlikely to be the dominant origin for the present upturn behavior because they are not consistent with our temperature-dependent transport data" (Results, p. 6-7)

**Internal evidence.** The paper says "Further details and discussion are provided in the Supplementary Information". Nothing in the main text carries the argument.

**Literature.** The uncited earlier study assigns resistivity minima in this compound family, including samples with non-magnetic dopants, to disorder [C-003]. That is a specific reason to want the exclusion shown.

**Alternatives.** These are the alternatives.

**Standard practice.** P-7, P-26: a control sample with a non-magnetic dopant at similar residual resistivity would test the point directly.

**Strongest reading.** Cannot be formed from the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Results p. 6-7 (argument in the Supplementary Information, not available); C-003
- **Would settle it:** the supplementary analysis, and ρ(T) of a crystal doped with a non-magnetic element to similar residual resistivity.
- **Summary:** The exclusion of disorder-driven mechanisms is argued only in the unavailable Supplementary Information, while an earlier study reports such minima with non-magnetic dopants.

### C-08: Negative MR at low field crossing to positive

**Claim (verbatim).** "samples with x = 0.27, 0.34, and 0.67 display negative MR at low fields, which crosses over to positive MR at higher fields" (Results, p. 7; Fig. 2d)

**Internal evidence.** Fig. 2d shows negative MR at low field for x = 0.27, 0.34, 0.48 and 0.67. Only the x = 0.27 curve becomes positive, above about 7 T; the curves for 0.34, 0.48 and 0.67 turn upward but are still negative (about −1 in plotted units) at 9 T, the highest field. x = 0.48 is plotted but not named in the sentence. The four curves are marked "×10", so the effect is a few tenths of a percent. The legend lists x = 0, but no curve in its colour can be distinguished; the preceding sentence ("For x = 0 and 0.1, positive MR is observed") can be checked for x = 0.10 only.

**Literature.** Not needed for the observation.

**Alternatives.** Not applicable to the observation.

**Standard practice.** P-8, P-17: the "×10" scaling should be stated in the caption.

**Strongest reading.** All four samples with x ≥ 0.27 have a small negative MR at low field with an upturn at high field; a sign change within 9 T is seen for x = 0.27 only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** MR to higher field, and the x = 0 curve shown distinctly.
- **Summary:** Negative low-field MR is shown for all x ≥ 0.27, but only x = 0.27 crosses to positive within 9 T, and no separate x = 0 curve is visible.

### C-09: The 33 K minimum marks the onset of Kondo scattering

**Claim (verbatim).** "These results suggest that the resistivity minimum at 33 K mark the onset of Kondo scattering" (Results, p. 7; Fig. 2e)

**Internal evidence.** Shown: a minimum at 33 K (x = 0.27) and 35 K (x = 0.34), a 1.7% upturn (C-05) and a negative MR of order 0.1% at 10 K (C-08). Kondo scattering from dilute Fe moments would give an upturn that grows with their concentration. The paper reports the opposite: "this upturn disappears for x = 0.48 and x = 0.67" (p. 6). Interaction between moments does not obviously explain this: x = 0.48 freezes at 3.2 K, x = 0.34 at 2.9 K (Fig. 3a), yet only the latter has the minimum. No Kondo temperature or Kondo-form fit is given.

**Literature.** In [C-003], Rh17S15 substituted with Pd, Ir, Se and Ni shows resistivity minima described by a disorder term; it notes that a Kondo explanation of such minima "was rejected largely on the grounds of the insensitivity of this minimum to a magnetic field". The present paper claims field sensitivity, in a figure that is not available (C-06).

**Alternatives.** (i) Disorder-enhanced electron-electron interaction or weak localisation, argued against only in the Supplementary Information (C-07). (ii) Spin-disorder scattering above the freezing at 2.7 to 2.9 K (Fig. 3a); not discussed.

**Standard practice.** A non-magnetic-dopant control, the concentration dependence of the upturn, or a discriminating fit (P-6, P-7, P-26); the claim needs one.

**Strongest reading.** x = 0.27 and 0.34 have a resistivity minimum near 33 to 35 K with a small negative magnetoresistance; Kondo scattering is one of several compatible mechanisms, and the loss of the upturn at higher Fe content does not favour it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2d, 2e, 3a; Results p. 6-7; C-003
- **Would settle it:** ρ(T, H) for a non-magnetically doped crystal of similar residual resistivity.
- **Summary:** A resistivity minimum is shown, but nothing in the main text separates Kondo scattering from disorder or spin-freezing effects, and the upturn vanishes at the highest Fe contents.

### C-10: T* = 7 K is a Kondo coherence temperature

**Claim (verbatim).** "We therefore identify T* = 7 K as the coherence temperature for x = 0.27 sample, which is substantially lower than T* = 60 K observed in the parent compound" (Results, p. 7; Fig. 2e, 3d)

**Internal evidence.** Fig. 2e shows ρ falling from 227.0 μΩ cm at 7 K to about 226.7 μΩ cm at the lowest temperature: a drop of 0.3 μΩ cm, or 0.13%. The identification rests on a resemblance to CeCoIn5 and CeCu6. Three things in the paper stand against it.

- Scale of the effect. In a Kondo lattice, coherence removes most of the magnetic scattering; here 0.13% of the resistivity is removed.
- Dilution. Coherence requires a periodic array of moments. At x = 0.27 the Fe atoms occupy 0.27/17 = 1.6% of the Rh sites at random. If instead the Rh atoms are the lattice of moments (as the Discussion proposes for the parent, with T* = 60 K), the paper does not explain why 1.6% Fe lowers T* nine-fold while γ rises.
- Competing events at the same temperatures. The same sample freezes magnetically at Tf = 2.7 K (Fig. 3a) and has a superconducting onset at 1.95 K (Fig. 2c); the undoped phase superconducts at 5.3 K.

**Literature.** For its Fe-substituted sample, [C-003] reports "a stronger decrease in resistivity below 15 K" and attributes it to "setting in of some kind of magnetic order", supported by its magnetisation data. [39] to [44] were not opened.

**Alternatives.** (i) Loss of spin-disorder scattering on approaching spin freezing. (ii) A trace of superconducting material with Tc up to 5.3 K: a 0.13% drop needs only a very small shorted fraction. (iii) The low-temperature end of the disorder correction. None is tested: no ρ(T) in a field sufficient to quench superconductivity is shown for this range, and no comparison with Tf across compositions is made (Fig. 3d shows T* only for x ≤ 0.34).

**Standard practice.** For a tier-3 identification, an independent signature of coherence (a T^2 resistivity below T*, a Hall or thermopower anomaly, optical hybridisation gap) and tests of the ordinary alternatives (P-7, P-11, P-12).

**Strongest reading.** The resistivity of x = 0.27 has a shallow maximum near 7 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e, 2c, 3a, 3d; Results p. 7; C-003
- **Would settle it:** ρ(T) below 10 K in fields from 0 to 9 T for x = 0.27 to 0.67, set against Tf and Tc of each sample.
- **Summary:** The coherence temperature is a 0.13% resistivity drop below 7 K in a sample with 1.6% Fe that also freezes at 2.7 K and shows a superconducting onset at 1.95 K; neither alternative is tested.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 3 Cannot Evaluate
- Claims that other groups depend on: C-01 (D-08, D-09, F-02); C-04 (D-03, D-04, D-05, D-09); C-09, C-10 (G-02, G-08)
- Registry changes made in this phase: none
