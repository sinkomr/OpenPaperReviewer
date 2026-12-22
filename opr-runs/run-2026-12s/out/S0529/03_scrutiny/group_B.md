# Group B: Modes and Josephson inductance

### B-01: LJ from plasmon modes

**Claim (verbatim).** "The Josephson inductance of the constituent planar junctions can be derived by probing the low-energy plasmon modes of these devices." (Abstract)

**Internal evidence.** Two resonances fitted at zero field (Fig. 2a), a ladder of modes in device B (Fig. 2c) and a field modulation that collapses toward zero (Fig. 2b) identify the modes as array plasmons dominated by junction inductance. The text states an absolute uncertainty of about 20%.

**Literature.** The same route from mode frequencies to LJ and impedance is used for Al/InAs chains in [C-002].

**Alternatives.** Box or cable modes would not modulate with the Fraunhofer period.

**Standard practice.** Standard; C0 should be reported (P-6).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract
- **Summary:** Field-dependent resonances of both devices track LJ as the model requires; the absolute value carries the stated 20% uncertainty.

### B-02: Coupling shifts the mode spacing

**Claim (verbatim).** "The shift of the resonance frequencies can be reproduced using a model including the coupling capacitance, discussed in Appendix A. Fitting the model parameters to the measured resonance frequencies yields a value for both the coupling capacitance CC" (Sec. III, p. 3; App. A)

**Internal evidence.** Two parameters (ω0, ωC) are fitted to two measured frequencies, so a solution is not a test. Neither CC nor ω0 is reported. Review calculation with f1 = 2.368 and f2 = 11.17 GHz: the lossless series-capacitor condition has the solution θ1 = ω1/ω0 = 0.704, ω0/2π = 3.36 GHz, so the model is self-consistent. The ratio f2/f1 = 4.72 (bare λ/4: 3) is the direction strong capacitive loading gives. App. A writes 'real part' where the reactances require the imaginary part, and has CJ where C0 is meant in β and Eq. A2.

**Literature.** Standard transmission-line theory.

**Alternatives.** Array dispersion or the line's own impedance could add to the shift; with two points they cannot be separated.

**Standard practice.** A third mode or a simulation of the layout would test it (P-6).

**Strongest reading.** A two-parameter capacitive-loading model can account for the two observed frequencies.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 3; App. A
- **Would settle it:** Report CC and ω0, and predict a third mode or the 200/1000-junction ladder of device B without refitting.
- **Summary:** Two parameters fitted to two frequencies cannot test the model, and the fitted values are not given.

### B-03: Scaling survives strong coupling

**Check.** Re-derived: tan(Nω√(LJ C0)) = √C0/(ω√LJ CC) depends on ω√LJ alone at fixed C0 and CC. The result holds in the lossless model with an ideal series capacitor (the line's 50 Ω environment neglected), despite the C0/CJ slip in the printed equation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: App. A, p. 6
- **Summary:** The resonance condition depends on ω and LJ only through ω√LJ, within the lossless model.

### B-04: Zero-field inductance values

**Claim (verbatim).** "At zero field, Josephson inductances of 180 pH and 1.5 nH per junction were determined for devices A and B, respectively." (Sec. III, p. 3; footnote [95])

**Internal evidence.** The ±20% systematic is stated. The inputs (C0, ω0) are not, so neither value can be recomputed from the paper. Appendix Fig. C.2a shows device A at about 2.37 GHz (cooldown 1) and 2.86 GHz (cooldown 2). At fixed C0 and coupling, LJ ∝ f⁻², so cooldown 2 gives 180 × (2.37/2.86)² ≈ 124 pH. Fig. 2b starts near 2.8 GHz, so it is evidently cooldown-2 data, while Fig. 2a is cooldown 1; neither caption says so. 18 missing junctions are handled as stated in [95].

**Literature.** C0 from conformal mapping [79] was not opened.

**Alternatives.** A change of C0 or CC between cooldowns (ALD or surface change) could absorb part of the shift.

**Standard practice.** Give C0, f0 and LJ per device and cooldown (P-8).

**Strongest reading.** Device A had LJ ≈ 180 pH (±20%) in cooldown 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. C.2a; paper: Fig. 2b
- **Would settle it:** A table of C0, CC, f0 and LJ for each device and cooldown.
- **Summary:** The 180 pH holds for one cooldown; the other cooldown's data imply about 124 pH.

### B-05: Relative shift free of the geometry error

**Check.** LJ(B)/LJ(0) = [f(0)/f(B)]² within one cooldown, independent of C0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. III, p. 3
- **Summary:** A field-independent capacitance error cancels in the ratio.

### B-06: Modes of device B

**Check.** Fig. 2c (cropped at 600 dpi) shows the labelled branches. The guides are stated to be by eye; the m assignments are consistent with a spacing near 1.05 GHz (1000 junctions) and about five times that (200 junctions).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. IV, p. 4; Fig. 2c
- **Summary:** Several modes of the 1000-junction array and two of the 200-junction array are visible.

### B-07: Tunability over a broad field range

**Claim (verbatim).** "Here, we demonstrate their tunability over a broad range of out-of-plane magnetic fields." (Abstract; Secs. I and VI)

**Internal evidence.** Fig. 2b shows the central lobe and about nine side lobes to 8 mT, lobe apexes falling from about 1.6 GHz to 0.7 GHz; Fig. 2c shows side lobes of device B. Each field point is taken after warming above Tc (Sec. IV), so the tunability shown is between field-cooled states, not under continuous sweep.

**Literature.** Fraunhofer modulation of junction arrays in this material is established [C-001].

**Alternatives.** None needed for the observation.

**Standard practice.** The thermal-cycle protocol is stated (P-2).

**Strongest reading.** As written, for field-cooled operation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract; Secs. I and VI
- **Summary:** Device A's resonance follows about nine side lobes out to 8 mT.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05, B-06
- Registry changes made in this phase: splits or merges, none
