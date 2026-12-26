# Phase 3: Group B, Second-order observations and controls

### B-01: Second-order oscillations exist

**Claim (verbatim).** "Under a perpendicular magnetic field (B), Landau-quantization-modulated second-order oscillations emerge." (Abstract)

**Internal evidence.** Figs. 1c,d and 2 show oscillations periodic with the SdH structure; S8 shows they appear in the Y channel expected for a quadratic response; S9 shows frequency independence.

**Literature.** Nonlinear quantum oscillations are predicted for Ge hole gases [C-003]; gated 2D systems show second-harmonic structure that follows the derivative of the resistivity [C-001].

**Alternatives.** The observation does not depend on the mechanism; see D-04 for origin.

**Standard practice.** Adequate for existence (P-5). (P-13)

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1c,d; 2; S8
- **Summary:** Oscillating 2ω voltages are seen on both devices and both channels.

### B-02: Quadratic current scaling

**Check.** Figs. 1e,f are parabolic and S5 is linear in I². Quadratic scaling is expected for any second-order process, including capacitive self-gating [C-001], so it does not select a mechanism.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1e,f; S5
- **Summary:** Curves are parabolic in I and linear in I².

### B-03: [100] field parity

**Claim (verbatim).** "For transport along the [100] crystallographic direction, the longitudinal signal predominantly obeys even-in-B symmetry and the transverse signal follows odd-in-B symmetry" (Abstract; II B)

**Internal evidence.** Digitizing Fig. 1c,d over 1.5-3 T: longitudinal rms even 0.87 and odd 0.28 (1e8 Ω/A); transverse odd 1.48 and even 0.47. Over 3-6 T: 2.63/0.34 and 8.8/1.2. Below 1.5 T the longitudinal dominance is weaker (0.19/0.10).

**Literature.** No outside source is needed. The gate-capacitive model of [C-001] gives an odd transverse signal and a longitudinal signal obeying R_top(B) = R_bot(-B), not parity for one contact pair by itself; an even longitudinal part common to both sides would follow from self-gating by the mean channel potential (reviewer's reasoning).

**Alternatives.** Mechanism-independent.

**Standard practice.** Symmetrized traces would be useful (optional). (P-7, P-13)

**Strongest reading.** As written, with 'predominantly'.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c,d
- **Summary:** Digitized traces confirm the stated parities.

### B-04: Zero-field response

**Check.** Fig. 1e inset and S14a show a finite quadratic V2ω_xxx at B = 0 (about 2 µV near 1 µA); S14b shows the transverse signal near zero from 1.7 to 15 K. Origin is judged in E-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e inset; S14
- **Summary:** Inset and S14 show a quadratic longitudinal and null transverse signal.

### B-05: Size of the second-order resistances

**Claim (verbatim).** "respectively demonstrate the longitudinal and transverse second-order magnetotransport signals" (II B; Fig. 1)

**Internal evidence.** S8 shows the same numbers in µV as Fig. 1c,d in 1e8 Ω/A, implying I = 100 nA if R2ω = V/I². V/I² from Fig. 1e end points is about 2 to 5 times larger than Fig. 1c between 1.48 and 2.75 T (e.g. 2.25 T: 2.4 µV/(70 nA)² = 4.9e8 against 1.0e8) and about 17 times at 3.64 T (9.5e9 against 5.7e8). Transverse: 1.9e9 against 2.4e8 at 2.25 T (8 times), and at 3.38 T 21 µV/(11 nA)² = 1.8e11 against about 1.2e9 (over 100 times). Fig. 1e,f agrees with Fig. 3a,b. Fig. 1f signs match negative fields although B is labelled positive.

**Literature.** No outside value needed.

**Alternatives.** The sweeps may use another drive or a different definition of R2ω (the source is described as a voltage source, so I would change with B); neither is stated.

**Standard practice.** State current for every trace and define R2ω (P-16). (P-11, P-16)

**Strongest reading.** Oscillations of the plotted shape and sign exist; their absolute scale is uncertain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c-f, 3a,b, S8
- **Would settle it:** The drive current against B for Fig. 1c,d and the formula used for R2ω.
- **Summary:** The R2ω scale of Fig. 1c,d is not reconciled with V/I² from Fig. 1e,f and Fig. 3.

### B-06: ν = 8/3 feature

**Claim (verbatim).** "it resolves the fragile ν = 8/3 fractional state that leaves no discernible signature in either ρxx or Rxy ." (IV; II B)

**Internal evidence.** ν = 8/3 falls at 2.39 T for p = 1.54e11; R_xxx has a shallow split peak with a dip near 2.35-2.4 T at both signs. There is no plateau, ρxx minimum, activation gap, temperature or density dependence, and no transverse counterpart is identified.

**Literature.** Ref. [58] reports pressure-tuned transitions near ν = 3/2 [C-006]; it does not concern Ge or ν = 8/3.

**Alternatives.** Splitting of a derivative-like peak (spin splitting, two nearby extrema, inhomogeneity, shape of dρxx/dn) would give the same dip.

**Standard practice.** Tracking with density as B ∝ p, temperature dependence, or a quantized Hall feature (P-8). (P-8)

**Strongest reading.** R_xxx has a reproducible substructure near ±2.35 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-006
- **Would settle it:** Gate-density dependence of the dip position and its temperature dependence down to millikelvin.
- **Summary:** A small dip in one second-harmonic trace near the 8/3 field does not identify a fractional state.

### B-07: Contact rectification control

**Claim (verbatim).** "The observed linear current–voltage dependence in the whole bias range [Figs. S7(b–e)] demonstrates that no rectification from contact diodes occurs at the electrode-sample interface." (S4.A)

**Internal evidence.** S7 lines are straight by eye up to 1 mV. The 2ω signals are of order µV on drives of order 0.1-1 mV, below what such a plot resolves. S6 shows that two contact pairs give the same trace, which argues against a single bad voltage contact.

**Literature.** Not needed.

**Alternatives.** Current-contact nonlinearity; partly answered by the absence of transverse signal at B = 0 (S14).

**Standard practice.** Quantify the residual curvature (optional). (P-5, P-6)

**Strongest reading.** No strong contact diode; the signal does not depend on the voltage pair.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S6, S7
- **Would settle it:** I-V with the quadratic coefficient fitted.
- **Summary:** Ohmic I-V lines exclude gross diodes but cannot resolve a 0.1-1% quadratic term.

### B-08: Thermoelectric exclusion

**Claim (verbatim).** "In our experiments, although the second-order longitudinal voltage exhibits even-in-B symmetry and the second-order transverse voltage shows odd-in-B symmetry, which formally agrees with the symmetry of thermally induced Seebeck and Nernst effects, thermal contributions can be excluded from our observations." (S4.C)

**Internal evidence.** P = I²R = 0.091 nW and S·ΔT = 8-80 nV recompute. ΔT = 0.1-1 mK is taken from literature, not measured; the fixed-field sweeps of Fig. 1e reach 170 nA, and about 1 µA at zero field, where the power I²R (R ≈ 343 Ω for 60 Ω/sq) is about 0.34 nW, roughly four times the estimate's 0.09 nW. The second argument assumes thermopower peaks at ρxx maxima.

**Literature.** The cited thermopower values were not opened.

**Alternatives.** Zero-field Seebeck contribution at high current.

**Standard practice.** A heater or power-dependence test (optional). (P-5, P-6)

**Strongest reading.** Heating is unlikely to explain the µV oscillations at 100 nA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: S4.C
- **Would settle it:** Measured electron temperature gradient under drive.
- **Summary:** The estimate is plausible but rests on an assumed temperature difference at 100 nA only.

### B-09: Frequency independence

**Check.** S9 overlaps from 3.77 to 777 Hz at two fields, excluding simple capacitive pickup proportional to frequency. It does not test quasistatic capacitive gating, which is also frequency independent at these rates [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. S9
- **Summary:** Traces overlap from 3.77 to 777 Hz.

## Group B summary

- Verdicts: 5 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
