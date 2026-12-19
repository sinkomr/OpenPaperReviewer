# Group B: Field-driven superconductor-insulator transition (Fig. 2)

Fig. 2 (p. 16) re-read at 100 dpi and cropped at 300 dpi. Reference files for [62], [34], [64], [67], [68], [69], [40] were written in Phase 4 (`04_references/`) and are cited by citation id (C-001 [64], C-002 [67], C-003 [68], C-004 [69], C-005 [62], C-006 [34], C-008 [40]).

### B-01: Single crossing point at Bc = 0.345 T, Rc = 3980 Ohm, independent of T

**Check.** In Fig. 2b the isotherms from 0.3 to 1.9 K cross within a narrow region at about 4.0-4.1 kOhm, with no visible drift of the crossing with temperature at this resolution, so "one single point ... insensitive to temperature" is a fair description. By contrast the crossing in a different twisted-trilayer device drifts with T and Rc varies by about 20% of R_N [C-001], so this is a stronger crossing than that one. The value Bc = 0.345 T does not match the plotted arrows: on the 300 dpi render the arrows sit at about 0.37 T (right) and 0.38 T (left), i.e. 7-10% larger (reading uncertainty about 0.01 T). Rc = 3980 Ohm agrees with the plot (about 4.05 kOhm). The scaling collapse in Fig. 2c must have used a fitted Bc; which value is not stated (P-16, P-22).

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b arrows vs Sec. II.B p. 5
- **Would settle it:** a table of Bc and Rc with uncertainties per isotherm pair, and the Bc used in Fig. 2c.

### B-02: Rc = 0.62 RQ, of the order of the bosonic quantum resistance

**Check.** RQ = h/4e^2 = 6453 Ohm; 3980/6453 = 0.617, so "about 0.62 RQ" is arithmetically right. "Of the order of" is a weak statement and is hedged in the same sentence ("not expected to be strictly universal"). The cited theory [62] predicts a finite universal resistivity at the field-tuned SIT (abstract, C-005); the numerical value near RQ is the standard dirty-boson expectation, also stated in the experimental literature (C-003: "the resistance at the critical point approaches RQ"). A value 38% below RQ is within the 1-30 kOhm spread reported across systems (C-008). The claim as worded is supported; its use as evidence of a bosonic transition is judged under B-03 and B-14.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: "universal critical resistivity of Rc ≈ 0.62 RQ"

**Claim (verbatim).** "with a universal critical resistivity of Rc ≈ 0.62 RQ" (Abstract; Sec. II.B)

**Internal evidence.** One crossing, in one device, at one filling and displacement field (B-01). Three facts bear on what the number means. (1) Rc equals the zero-field normal-state resistance of the same state: the plateau for T between about 2 and 6 K is 3.9-4.0 kOhm in Fig. 2a, 1a and 3e inset, and Rc = 3980 Ohm; the isotherms must cross where rho(B) is independent of T, and in a normal state whose resistance hardly changes with T this happens near the normal-state value. (2) The paper states two incompatible things: "universal" (abstract) and "its precise value is not expected to be strictly universal" (Sec. II.B), and in the Introduction "need not be exactly universal". (3) Universality as the paper uses it (other contact pairs, a 1.26 degree device, the doping-driven SIT, in-plane field) rests entirely on the missing SM (B-12, B-13, C-06); in the one case reported in the text the exponent changes (zν = 1.5 against 2.3).

**Literature.** In the strongly disordered limit Rc approaches RQ and Bc/Bc2 tends to 0, while in the weak-disorder limit Rc is "indistinguishable from the normal-state resistance" and the scaling is classical-percolation-like (zν near 1.3); one weakly disordered InOx film has Rc of about 4.1 kOhm close to its normal-state value [C-003]. The review of Sacépé et al. lists critical resistances from 1 to 30 kOhm, with a 'tendency to fluctuate ... around the resistance quantum' for strongly disordered systems [C-008]. The paper does not report Bc2, so its position on the Steiner phase diagram cannot be placed.

**Alternatives.** A crossing at the normal-state resistance of a correlated state with weak T dependence (no bosonic physics needed); a fermionic (pair-breaking) transition; the "Rc = RQ" match is partial (0.62, not 1).

**Standard practice.** A universality claim needs the same Rc across independent devices, fillings and tuning parameters with uncertainties (P-20, P-24); that evidence is stated but not shown.

**Strongest reading.** In this device the field-tuned isotherms cross at 3980 Ohm (0.62 RQ), the same value as the zero-field normal-state plateau, to within the resolution of the figures.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b, 1a, 3e inset (Rc equals the plateau); Sec. II.B p. 5 (non-universality stated); C-003; C-008
- **Would settle it:** Rc and the normal-state resistance for several devices and fillings, with Bc2 for each, plotted as in C-003.

### B-04: Zero Hall resistance supports localised bosons

**Check.** The Fig. 2b inset shows R_xy flat at about zero (within roughly 0.1 kOhm) from -1.5 to 1.5 T at 60 mK, while R_xx rises to about 7 kOhm. R_xy = 0 is trivial in the superconducting state. In the insulating state a near-zero Hall resistance can also arise at a filling where the Hall coefficient changes sign or where carriers of both types are compensated, and nu = 2.5 is a half-filling point where such a reset is likely; no Hall density versus nu, and no statement of symmetrisation, is given (P-9). The theory the paper cites for the bosonic SIT predicts "finite, nonzero" universal Hall resistivity at the transition (abstract only, C-005), which the paper does not discuss; whether a zero Hall value is expected depends on particle-hole symmetry, which is not addressed.

**Strongest reading.** R_xy is zero within about 0.1 kOhm up to 1.5 T at 60 mK at this filling.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b inset; C-005
- **Would settle it:** Hall coefficient versus nu and T through nu = 2.5, with the symmetrisation stated.

### B-05: rho_xx follows -ln T at zero bias

**Check.** The Fig. 2a inset (semi-log, about 0.1 to 1.5 K) shows the curves for B of 0.5 T and above approximately linear in ln T above about 0.15 K, flattening below, and Fig. 3e (Idc = 0, green) continues the trend to about 6 K (about 1.7 Rc at 0.06 K). A straight line over about 1.5-2 decades is a fair reading; the last points bend below the dashed line. No fit range or slope is given (P-3, P-9). That the dependence is not thermally activated is evident.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-06: Persistence of ln T at 1 T rules out weak localisation

**Claim (verbatim).** "the persistence of logarithmic dependence at B⊥ = 1 T therefore rules out WL as the origin of the insulating state." (Sec. II.B, p. 5)

**Internal evidence.** The orbital weak-localisation correction in two dimensions is quenched by a perpendicular field of order ħ/(4eL_phi^2), about 0.2 mT to 16 mT for L_phi between 1 and 0.1 micrometre (4e L^2 in the denominator); the ln T at 1 T is therefore not weak localisation in that sense, and the magnetoresistance in Fig. 2b is positive, not negative. The claim in this narrow sense holds. The statement "the origin of the insulating state" is broader: the same field-independent ln T arises from electron-interaction (Altshuler-Aronov) corrections and from Coulomb effects in granular conductors, where the conductivity depends on ln T "independent of ... presence of a magnetic field" [C-002]; and a device of the same family attributes ln T at about 0.45 T to 2D Anderson localisation, i.e. quantum interference, and calls the insulator "fundamentally different from the Bose insulators" [C-001]. None of these is tested here.

**Alternatives.** Altshuler-Aronov or granular-Coulomb ln T [C-002]; Anderson localisation with strong scattering [C-001]; Kondo-like scattering from local moments.

**Standard practice.** P-26: test the ln T for its field and in-plane-field dependence, and the sign of magnetoresistance in the log regime.

**Strongest reading.** Orbital weak localisation is not the cause of the ln T at 1 T.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B p. 5, Fig. 2b; C-002; C-001

### B-07: Phase fluctuations logarithmically renormalise the inter-puddle tunnelling conductance [67]

**Claim (verbatim).** "phase fluctuations can logarithmically renormalize the inter-puddle tunneling conductance [67], which appears as an approximately logarithmic increase of resistance over a finite temperature window." (Sec. II.B, p. 5)

**Internal evidence.** The sentence is the whole of the mechanism offered for the ln T insulator; no fit of the data to a formula from [67] is shown (no slope, no tunnelling conductance g, no charging energy).

**Literature.** I read [67] in full (C-002). It treats Coulomb interaction in a granular normal metal at temperatures where weak localisation is suppressed: with an effective action in terms of a phase variable (an electron-charge phase, from the Ambegaokar-Eckern-Schön action), it finds at large tunnelling conductance g that the conductivity has a ln T dependence "independent of dimensionality and presence of a magnetic field", corresponding to Altshuler-Aronov corrections, and at small g exponential (activated) decay. It is not a theory of Cooper-pair puddles; the temperature range is 'not very low' with respect to weak localisation, and the quantity logarithmic in T is the conductivity, not the resistance. A ln T dependence is therefore what the source gives for ordinary (fermionic) granular conductors; it is not evidence for bosons.

**Alternatives.** The same formula describes a granular normal metal with Coulomb interaction. The paper does not say which feature separates its insulator from that case.

**Standard practice.** P-26: show the fit and the parameters, and a test (for example B-parallel dependence or Zeeman response) that separates the pair and the electron case.

**Strongest reading.** A Coulomb-interaction-driven ln T from an inhomogeneous conductor [C-002] is a candidate explanation, and it does not discriminate bosonic from fermionic carriers.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B p. 5; C-002 (full text)
- **Would settle it:** a fit of rho(T) and dV/dI to the formulas of [67] with fitted g and charging energy, and a measurement discriminating pair from electron tunnelling (for example shot noise or a Josephson-type response).

### B-08: ln T persists to T_Delta ~ 6 K, matching T*

**Check.** Fig. 3e inset (dV/dI at Idc = 0, 1 T) shows a shallow minimum near 6 K at about 3.95 kOhm and a rise above; Fig. 1b gives T* near 6 K at B = 0. The temperatures agree. But a minimum of the resistance of a flat curve (a few per cent) is the temperature at which the log term and the ordinary metallic increase balance, so the match of two such crossover temperatures is weak evidence of "the same origin"; the two features are at B = 0 and 1 T and both could belong to the normal-state resistance peak (A-04). A-06 treats what T* means.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e inset, Fig. 1b

### B-09: Scaling collapse with zνB ≈ 2.3

**Check.** Fig. 2c plots nine isotherms (0.30-1.10 K) against |B - Bc|/T^(1/2.3) on a log axis from about 0.003 to 0.4, and the data fall on two branches (B > Bc rising to 1.4, B < Bc falling toward 0) with small spread for the smaller scaling variable and visible splay of both branches at the largest. This is a good-looking single-parameter collapse. Missing: the uncertainty on zνB (a comparable analysis quotes 2.3 ± 0.2, C-003), the fit procedure, the Bc and Rc used (B-01), and any test with fixed alternative exponents such as 4/3 or 3/2 (C-003 did this, P-11, P-21). The window 0.3-1.1 K ends near Tc (about 1.05-1.2 K). The abscissa unit is printed T/K^2.3, but the variable is T/K^(1/2.3) (cosmetic). As a statement that a collapse with zνB near 2.3 is found, the evidence is adequate; its interpretation is B-10.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-10: zνB = 2.3 is the fingerprint of quantum-percolative collapse of a phase-coherent network

**Claim (verbatim).** "zνB ≃ 2.3 reflects a quantum-percolative collapse of the phase-coherent Cooper-pair transport network, where strong phase quantum fluctuations lead to localized bosons without global phase coherence [68,69]." (Sec. II.B, p. 6; Conclusions)

**Internal evidence.** The only evidence is the number. No quantity in the paper probes whether the transport network is phase coherent or percolative. The exponent product alone does not fix ν and z, and no uncertainty is given.

**Literature.** [68] (C-003): in strongly disordered InOx films zν = 2.3 ± 0.2, a fit that agrees with 7/3 for quantum percolation, together with Rc approaching RQ and Bc/Bc2 tending to 0; for weakly disordered films Rc is about the normal-state resistance and zν is about 1.3 (classical percolation). [69] (C-004): quantum percolation in the quantum Hall plateau transition, ν = 2.4 ± 0.2, z = 1, a different system. [40] (C-008): exponents extracted from scaling "ranging from zν = 0.6 to 2.4", so the same number occurs with different interpretations, and "the quantum scaling analysis ... has not been able to bring fruitful insight" by itself into the physics. In a related twisted-trilayer device an apparent zν near 1 at higher T and a divergence near the QCP are reported, with zν = 1.5 at a second filling, and the interpretation is a quantum Griffiths phase [C-001]. This paper's own doping-driven transition gives 1.5 (SM) and is assigned "a distinct microscopic mechanism".

**Alternatives.** Classical or quantum percolation of an inhomogeneous fermionic conductor; Griffiths physics; a nearly T-independent normal state making any crossing scale with a generic exponent.

**Standard practice.** To tie zν to a mechanism, measure ν and z separately (for example with the electric-field scaling of dV/dI) or establish that the other signatures of the quantum percolation limit (Rc near RQ with Bc2 much larger than Bc) hold (P-24).

**Strongest reading.** The data collapse with zν near 2.3, a value numerically equal to the quantum-percolation exponent 7/3.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II.B p. 6, Fig. 2c (number only); C-003; C-008
- **Would settle it:** separate ν and z, and an uncertainty on zν from fits at fixed 4/3 and 7/3.

### B-11: zνB = 2.3 is in line with the 2D quantum percolation model

**Check.** The quantum-percolation value of the exponent product is 7/3 = 2.33 (z = 1, ν = 7/3) in [68] (C-003) and ν = 2.4 ± 0.2 with z = 1 in [69] (C-004); 2.3 agrees numerically. "In line with" is a numerical statement and holds (the physical interpretation is B-10).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-12: Doping-driven SIT with zνB = 1.5 and Rc ≈ 0.62 RQ

**Check.** Evidence is only in SM Note 4, not supplied. A related device reports zν near 1.5 at a different filling and reads it as classical percolation [C-001]; that does not test this claim.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** SM Note 4.

### B-13: Reproduction across contact pairs and a 1.26 degree sample

**Check.** The only evidence is SM Note 3, not supplied. This reproduction is the sole support for "universality" in the abstract and for generalising from one device (P-20).

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Would settle it:** SM Note 3, with Rc, Bc and zν with uncertainties per contact pair and per sample.

### B-14: "these observations systematically establish a scenario of a bosonic superconductor-insulator quantum phase transition"

**Claim (verbatim).** "To sum up, these observations systematically establish a scenario of a bosonic superconductor-insulator quantum phase transition driven by magnetic fields." (Sec. II.B, p. 5; Abstract: "compelling evidence of a bosonic superconducting quantum phase transition")

**Internal evidence.** What the figures show in this device at nu = 2.5, D = -0.6 V/nm: a field-tuned transition from zero resistance to an insulating state with a near-T-independent crossing (B-01), a clean single-parameter collapse (B-09), a ln T insulator (B-05), a Hall signal at zero (B-04) and a zero-bias peak in dV/dI (C-02). Each pillar of the "bosonic" reading is weaker than presented: Rc is 0.62 RQ and equals the normal-state plateau (B-03); the ln T is generic for granular and interacting conductors (B-06, B-07); the zero Hall resistance is not diagnostic (B-04); the exponent matches a number whose interpretation is not tied to the data (B-10); the zero-bias peak admits a heating explanation (C-02). Evidence that would distinguish bosons from fermions, such as a pair-specific signal above the critical field (flux-quantum h/2e oscillations, shot noise, Josephson-type effects, or a measurement of the amplitude of the order parameter) is absent. The in-plane-field leg rests on missing SM (C-06) and on a Zeeman route, which is pair-breaking.

**Literature.** C-003: the same two numbers (Rc, zν) place different films in a fermionic or a bosonic branch depending on Bc/Bc2; C-008: the quantum scaling analysis "has become a mandatory figure for a phase-driven" quantum breakdown of superconductivity while "it has not been able to bring fruitful insight" into the physics; C-001: in the nearest prior twisted-trilayer SIT the insulator is classified as Anderson-localised, with a different crossing behaviour.

**Alternatives.** (a) A fermionic pair-breaking SIT with Rc set by the normal-state resistance [C-003, weak-disorder branch]; (b) fermionic localisation or Coulomb-interaction corrections [C-001, C-002]; (c) Zeeman pair breaking for in-plane fields; (d) electron heating in the nonlinear data. The paper excludes WL (B-06) and nothing else.

**Standard practice.** P-8, P-13, P-24: independent probes of the carriers' charge; a control of the normal-state resistance; Bc2.

**Strongest reading.** A field-driven transition from a superconductor to an insulator occurs, with scaling and signatures that are compatible with a bosonic picture and do not exclude fermionic ones.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a-c, Sec. II.B pp. 5-6; C-001; C-003; C-008
- **Would settle it:** a measurement sensitive to the charge or pair nature of the carriers in the insulating state (for example shot noise or Little-Parks-type periodicity in a patterned geometry), plus Bc2 and the normal-state resistance in the same device.

## Group B summary

- Verdicts: 4 Supported, 7 Partially Supported, 1 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-09, B-14
- Registry changes made in this phase: none
