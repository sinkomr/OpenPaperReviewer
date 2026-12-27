# Phase 3: Group B: Phase diagram, resistance peak and the two temperature scales

### B-01: Tc maximum at v = 2.5, called half filling

**Claim (verbatim).** "superconductivity is observed optimally doped with the highest Tc at half filling of the flatband" (Introduction, p. 3; Fig. 1c, 1d)

**Internal evidence.** Fig. 1d shows the Tc dome peaking near v = 2.5 at D = -0.6 V/nm, and Fig. 1c (right) shows the Tc maximum in D near -0.6 V/nm. The location of the maximum is therefore shown. The label 'half filling of the flatband' is not derived: the paper counts v per moire cell, the superconducting dome spans v = 2 to 3, and in the usual counting for a four-fold-degenerate conduction band (v = 0 to 4) half filling is v = 2. The main text does not say what band or counting is meant, and cites only [30] (a twisted-bilayer-on-WSe2 paper) for it.

**Literature.** [30] was not opened; its topical fit to 'symmetry breaking at half filling of the moire conduction flatband' in ATTG is not checked (see 01_checklist, Part B).

**Alternatives.** v = 2.5 may be the filling where the dispersive Dirac band and the flat band hybridise under the applied D (the paper itself says D hybridises them), not a commensurate filling of one band.

**Standard practice.** P-19/P-42: a filling label that carries an interpretation (commensurability, density wave) normally comes with the band structure or the insulating states that fix the filling scale.

**Strongest reading.** The Tc maximum lies at v ~ 2.5 for D = -0.6 V/nm. That v = 2.5 is 'half filling' is a label, not a result.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c, 1d; Sec. II.A
- **Would settle it:** The filling scale from the correlated-insulator or Landau-fan data of the same device, and a statement of which band 'half filling' refers to.

### B-02: Resistance peak attributed to a density wave

**Claim (verbatim).** "The resistivity peak near ν = 2.5 can be attributed to symmetry breaking at half filling of the moiré conduction flatband [30], or equivalently to a metallic density wave commensurate with the moiré superlattice [54,55]" (Sec. II.A, p. 4; Abstract ('density-wave-like resistance peak'))

**Internal evidence.** Evidence is the existence of a maximum of rho_xx(v) near v = 2.5 at T > 2 K (Fig. 1a). No probe of an order parameter is shown: no temperature dependence of a modulation, no Hall-density reset, no nonlinear or thermal signature, no spectroscopy. The sentence is hedged ('can be attributed'), but 'or equivalently' treats a symmetry-breaking reconstruction and a metallic density wave as the same explanation, and the abstract and introduction ('suggesting an intimate correlation between superconductivity and density wave') go on to use the density wave as a fact.

**Literature.** [54] is a theory of density waves in twisted bilayer graphene and [55] reports charge order by STM in that system (both background, not opened). Neither concerns alternating twisted trilayer graphene at v = 2.5.

**Alternatives.** A resistance maximum can reflect a crossover into a correlated or reconstructed Fermi surface, a change of Hall density, scattering between the flat band and the Dirac band, or incipient symmetry breaking of another kind (for example flavour polarisation). Nothing in the paper separates these.

**Standard practice.** P-26, P-40: a density-wave claim normally needs a static modulation with its own transition, distinguished from other reconstructions.

**Strongest reading.** A resistance maximum near v = 2.5 exists above about 2 K in this device. Its origin is not determined; a density wave is one of several candidates.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a; Sec. II.A
- **Would settle it:** A probe of an order parameter at v = 2.5 (for example Hall-density reset versus T, a thermal or nonlinear signature, or a spectroscopic modulation).

### B-03: T* ~ 6 K as the pairing temperature

**Claim (verbatim).** "The observation of two characteristic temperatures, T* and Tc, suggests a scenario of pairing and condensation at high and low temperatures, respectively" (Sec. II.A, p. 4; Abstract ('distinct temperature scales for the pairing (~6 K) and the condensation (~1 K)'))

**Internal evidence.** T* is defined in Fig. 1b by purple arrows as 'the onset temperature T* of the deviation from metallic behavior' of rho_xx(T). At v = 2.5 the curve is metallic above ~6 K and then plateaus or rises weakly (B-05). This is a resistive crossover. No measurement of a pairing gap, pseudogap, Nernst signal, diamagnetism or paraconductivity is shown, and the weak upturn above Tc is the opposite sign to superconducting fluctuation conductivity. The same 6 K reappears as where field-independent resistance sets in (Fig. 2a, 3e), i.e. where the system becomes an ordinary metal at ~4 kOhm, which is equally the temperature where other scattering or interaction corrections turn on.

**Literature.** Refs [59-61] are cuprate and FeSe reviews and data on preformed pairs (records checked, not opened). They show the idea, not that this device has it. The Sacepe review [C-003] stresses that distinguishing preformed pairs requires tunnelling or related probes: it describes the pseudogap of preformed Cooper pairs as seen in local tunnelling spectra, not in transport alone.

**Alternatives.** (i) a crossover from a Fermi liquid to a correlated or reconstructed metal with the resistance peak of B-02; (ii) Altshuler-Aronov or Coulomb corrections that turn on below a temperature set by the dimensionless conductance; (iii) Kondo-like or flavour-fluctuation scattering. The paper excludes none of them by measurement.

**Standard practice.** P-7: each ordinary alternative is normally tested by a measurement; for preformed pairs that means a gap or pseudogap probe, or fluctuation diamagnetism or Nernst data.

**Strongest reading.** The device shows two resistive temperature scales near v = 2.5: a crossover near 6 K and a superconducting transition near 1 K. Assigning the upper one to pairing is a hypothesis.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1d; Fig. 2a; Sec. II.A; C-003
- **Would settle it:** A spectroscopic or thermodynamic probe at 2-6 K (tunnelling gap, Nernst signal, fluctuation diamagnetism, or shot noise of the charge carriers) showing whether pairs exist above Tc.

### B-04: 'Establishes the central phase-fluctuation premise'

**Claim (verbatim).** "This separation between T* and Tc establishes the central phase-fluctuation premise of our study: the fragile low-energy degree of freedom is the global phase coherence of preformed pairs, rather than the local pairing amplitude itself." (Sec. II.A, p. 4)

**Internal evidence.** The sentence converts the existence of two resistive scales into the identification of which degree of freedom is fragile. Two scales are also expected for a Fermi-liquid-to-superconductor transition in a BKT-limited 2D film (Tc below the mean-field scale), without any preformed pairs. The paper gives no estimate comparing TBKT with the phase stiffness or the pairing gap, and no measured superfluid stiffness (which refs [28,29] provide for related materials).

**Literature.** Emery and Kivelson [2] is the concept source (record checked, not opened); applying it needs a small superfluid stiffness shown for this device. Not done.

**Alternatives.** Amplitude suppression plus fermionic dissipation, or a standard BKT transition set by stiffness with the amplitude scale close to Tc.

**Standard practice.** P-8: a tier-3 premise needs evidence that excludes the ordinary explanation; none is given.

**Strongest reading.** The paper adopts a phase-fluctuation framework as a working premise. The data shown do not establish it.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-03
- **Basis:** paper: Sec. II.A, Fig. 1b, 1d
- **Would settle it:** Superfluid stiffness of the same device against TBKT, together with a pairing-scale probe (see B-03).

### B-05: rho_xx(T) at v = 2.5

**Check.** Fig. 1b and the 0 T curve in Fig. 2a show a metallic slope above about 6 K, a plateau near 4 kOhm from roughly 1.5 to 5 K, and a fall to zero below about 1.2 K. T* has no stated numerical criterion, so '6 K' is a read-off, but the qualitative description matches the figures.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-06: 6.8 kOhm at v = 2.5 under field

**Check.** In Fig. 1f the 2 T and 4 T curves both reach about 6.8 kOhm at v = 2.5, so the value is the same at the two fields. It is a local maximum in v rather than a plateau: the 4 T curve rises to about 8 kOhm at v ~ 3.7. Conversion from measured resistance to sheet resistance (geometry) is not given (P-32). No uncertainty is stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-07: 6.8 kOhm 'close to RQ' read as bosonic transport

**Claim (verbatim).** "the saturated ρxx is close to RQ = h/4e2, consistent with transport dominated by quantum fluctuations of paired bosons" (Sec. II.A, p. 4)

**Internal evidence.** Recomputed: RQ = h/4e^2 = 6453 Ohm, so 6.8 kOhm = 1.05 RQ and the critical value 3980 Ohm = 0.62 RQ. The two 'quantum-resistance' values the paper uses therefore differ by a factor of 1.7, yet both are said to reflect bosons. The 6.8 kOhm value occurs at the resistance maximum of Fig. 1a, a feature the paper itself attributes to a different mechanism (a density wave, B-02); in Fig. 1f the same resistance maximum reaches ~8 kOhm (1.2 RQ) at v ~ 3.7 for 4 T. A value within 5% of RQ at a single filling in a single device is not by itself a quantisation.

**Literature.** Sacepe et al. [C-003] report that critical and insulating-side resistances across materials span 'a range from 1 to 30 kOhm' and scatter around RQ for strongly disordered systems; being near RQ is common and not diagnostic of pairs.

**Alternatives.** The saturated value is the height of the high-temperature resistance maximum recovered once superconductivity is suppressed; or a normal-state resistance fixed by the flat-band and Dirac-band conduction. Neither is excluded.

**Standard practice.** P-11, P-54: closeness to a universal constant is persuasive only if it holds across fillings, devices or disorder strengths.

**Strongest reading.** At v = 2.5 under 2-4 T the device's resistance is 1.05 RQ (6.8 kOhm). Whether that reflects bosons is untested.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a, 1f; recomputation RQ = 6453 Ohm; C-003
- **Would settle it:** The same saturated resistance measured at several fillings and on a second device, showing it is pinned to RQ and does not track the local resistance maximum.

### B-08: Intimate correlation between superconductivity and density wave

**Check.** The only evidence is that the resistance maximum and the Tc maximum fall at the same filling in one device. The density wave itself is not shown (B-02), so a correlation with it cannot be shown. Sec. II.C goes on to say Cooper pairing 'competes against the density wave' as if established.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: Fig. 1a, 1d; Sec. II.A
- **Would settle it:** Evidence for the density wave (B-02) and its filling and field dependence relative to Tc.

## Group B summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04, B-05, B-06
- Registry changes made in this phase: none
