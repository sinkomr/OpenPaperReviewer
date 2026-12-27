# Phase 3: Group C, Resistance peaks and miniband interpretation

### C-01: Single peak in the unpatterned region

**Check.** The plain-gate region shows one peak growing with field, as established for gated bilayer graphene. It is a sound control for the patterned region.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** One peak that grows along the diagonal: standard gapped bilayer behaviour and a useful internal control.

### C-02: Extra peaks under patterned-gate bias

**Claim (verbatim).** "Strikingly, as VSL increases, two distinct peaks emerge at intermediate voltages (dark red bands in Fig. 2d), followed by the appearance of a third peak at higher VSL ." (Results, p. 2; Fig. 2c-f)

**Internal evidence.** Figs. 2, S3 and S4 show the extra peaks in two sweep directions and both polarities. "Third peak" is weak (about 8-12 kΩ on a 300 kΩ scale) but visible.

**Literature.** —

**Alternatives.** —

**Standard practice.** —

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c-f, S3, S4
- **Summary:** Shown in line cuts, maps and the reverse sweep, for both polarities.

### C-03: Peaks mirror with polarity

**Check.** Figs. 2c,e and S6 show the mirrored pattern. The words "band gap opening" are interpretation, judged in C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The weak feature changes side with the sign of V_SL.

### C-04: Insulating states characteristic of minibands

**Claim (verbatim).** "Near the charge neutrality point, we observe insulating states characteristic of miniband formation." (Abstract)

**Internal evidence.** Fig. S5b: the IS2 peak moves from V_TG - V_D = -0.09 V (V_SL = 1.4 V) to -0.41 V (4.4 V); IS3 from +0.23 to +0.33 V. Full-miniband gaps of a 50 nm triangular lattice belong near multiples of ±0.125 V (n_s = 1.85e15 m^-2) from neutrality at any V_SL; the data give 0.7 to 3.3 n_s, continuously. This does not rest on the choice of V_D: the separation between IS2 and the central peak at fixed V_SL is itself a density difference, and it grows continuously (the paper notes the growth, p. 3). Gap widths shift positions by only about Δ/e, tens of mV. Fig. S5c turns the positions into a "period" from about 65 to 29 nm.

**Literature.** Gate-defined superlattices show satellite peaks at fillings set by the unit cell [C-001], [C-002], [C-003], including the bilayer device the model is taken from [C-002].

**Alternatives.** Two-region picture (speculative, not tested here): holes and surround reach local neutrality at different V_TG, offset in proportion to V_SL, and each region gaps under its own displacement field. This gives peaks that move linearly and gaps of tens of meV. The paper's own simulated density contrast (0.86e16 m^-2 at 2 V, about 0.29 V of top gate per volt) is large enough to produce the observed separation of about 0.1 V per volt. D4 is offered against this (F-07).

**Standard practice.** Peaks at fixed multiples of n_s, or Landau fans emanating from them (P-10, P-11).

**Strongest reading.** Biasing the patterned gate produces additional resistive features, absent with a plain gate. Their positions do not show miniband filling. The paper's replies (electrostatic effective period, D4, calculated maps) are judged in C-05, F-07 and B-04.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. S5b,c, S6; C-001; C-002
- **Would settle it:** Show features at densities independent of V_SL equal to multiples of 4/A, with Landau fans from them.
- **Summary:** The secondary peaks move continuously with V_SL; miniband gaps of a fixed lattice sit at fixed density.

### C-05: Voltage-dependent effective period

**Claim (verbatim).** "The effective reduction of the period is a consequence of the electrostatics of the patterned gate voltage when a finite voltage is applied." (SI p. 10)

**Internal evidence.** Fringing fields change the shape and amplitude of the potential, not its translational period, so the area per cell and the miniband filling density are fixed. The inferred L also exceeds the lithographic 50 nm at low V_SL (about 65 nm), which "reduction" does not cover.

**Literature.** [C-002] reports resistance peaks stationary at integer fillings of the lithographic cell across back-gate voltage.

**Alternatives.** —

**Standard practice.** —

**Strongest reading.** The inferred L is a restatement of the peak positions, and shows they are not set by the lattice.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S5c; C-002
- **Would settle it:** As for C-04.
- **Summary:** A periodic potential keeps the period of the pattern whatever its amplitude or profile.

### C-06: Dispersive features distinct from moiré

**Claim (verbatim).** "Here, the highly resistive miniband features exhibit dispersive behavior in the gate voltage phase space (see Figs. 2h and 2j), governed by both VT G and VSL ." (Results, p. 3)

**Internal evidence.** The features do disperse. In a superlattice of fixed period, gate voltages change gap sizes but not the filling density at which a miniband gap occurs, so dispersion in density is not a property expected of minibands (C-04).

**Literature.** —

**Alternatives.** Local neutrality points of two regions disperse with gate voltages.

**Standard practice.** —

**Strongest reading.** The resistive features disperse with both gates.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Figs. 2h,j, S5
- **Would settle it:** As for C-04.
- **Summary:** The dispersion is observed; that these features are miniband features is not shown.

### C-07: Robust against sweep configuration

**Check.** Fig. S4 reproduces the three features. The conclusion drawn from it, that a "periodic electric field" governs them, is not separated from a two-region origin by changing which gate is swept.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The V_SL sweeps reproduce the features.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04
- Registry changes made in this phase: none
