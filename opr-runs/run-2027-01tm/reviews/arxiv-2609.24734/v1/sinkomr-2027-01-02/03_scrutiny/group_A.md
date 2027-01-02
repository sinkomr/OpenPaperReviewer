# Phase 3: Group A, Device and phase diagram

### A-01: twist angle and moiré period

**Check.** Recomputed: n0 = ns/4 = 9.675×10¹¹ cm⁻², cell area 1.034×10⁻¹² cm², λ = (2A/√3)^½ = 10.93 nm; with graphene–hBN mismatch 1.68 % this gives θ ≈ 0.88°. No uncertainty is quoted (minor gap, P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4
- **Summary:** Period and angle follow from the quoted full-filling density.

### A-02: resistance peaks at ν = 1, 2, 4

**Check.** Fig. 1c shows the peaks; integer filling of a fourfold miniband identifies ν = 4 as full filling. Correlation origin of ν = 1, 2 is the usual reading; no thermal gap is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c
- **Summary:** Integer-filling peaks at partial miniband filling are normally correlation-driven.

### A-03: flat band overlapping a dispersive band

**Claim (verbatim).** "The strong periodic moiré potential gives rise to flat band, which overlaps with the higher Dirac-like dispersion band on the electron-doped side at 𝐷 = 0 V/nm" (p. 4)

**Internal evidence.** No band structure, parameters or method appear in the main text; Supplementary Note 2 was not obtainable.

**Literature.** Not checked against an independent calculation.

**Alternatives.** A single hybridized miniband with strong interactions, without separable f and c states, is not excluded by anything in the main text.

**Standard practice.** A Kondo-lattice proposal normally shows the bands, the orbital character and the filling of each (P-12).

**Strongest reading.** Moiré bands exist; their division into localized and itinerant parts is not shown here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4
- **Would settle it:** The band structure at D = −0.43 V/nm with orbital-resolved fillings.
- **Summary:** The band calculation that supplies the f–c two-band premise is only in the unavailable supplement.

### A-04: direction of D and proximity to the moiré interface

**Claim (verbatim).** "where electrons are pushed away from or toward the moiré interface by the applied displacement electric field, respectively" (p. 3)

**Internal evidence.** Fig. 1a draws D>0 pointing from the top gate down to the back gate and places the moiré at the upper hBN; Fig. 1c labels D>0 "moiré-distant". The force on an electron is −eE, so a downward field pushes electrons up, toward the moiré. The drawing and the labels cannot both be right.

**Literature.** None needed: elementary electrostatics.

**Alternatives.** The arrow, the drawn moiré side, or the sign convention of D may be wrong.

**Standard practice.** The gate-voltage to D relation would fix the sign (P-3); it is in the unavailable Supplementary Note 1.

**Strongest reading.** One of the two regimes is moiré-proximal; which sign of D that is cannot be checked from the main text.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1a; Fig. 1c; p. 3
- **Would settle it:** The D(Vtg, Vbg) formula with its sign, and a corrected schematic.
- **Summary:** With the D>0 arrow of Fig. 1a and an upper moiré interface, electrons at D>0 move toward the moiré, opposite to the moiré-distant label.

### A-05: Chern insulators in both regimes

**Claim (verbatim).** "Chern insulating states near 𝜈 = 1 are observed in both the moiré-distant and moiré-proximal regimes" (p. 4)

**Internal evidence.** Fig. 1d,e (D>0) show a loop and a ridge with the C = 1 slope. Fig. 1f (D<0) shows a loop of about ±2 kΩ, and the text itself says this side does not follow the Středa formula (p. 4–5).

**Literature.** Not needed.

**Alternatives.** An anomalous Hall metal explains the D<0 loop.

**Standard practice.** A Chern insulator is normally shown by quantized Rxy, vanishing Rxx and the Středa slope (P-7).

**Strongest reading.** A Chern state at D>0; an anomalous Hall effect at D<0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1f,g; p. 4–5
- **Would settle it:** Rxx and Rxy against field at ν = 1 on both sides.
- **Summary:** Anomalous Hall loops appear in both regimes; only the D>0 side shows a Středa-consistent Chern state.

### A-06: C = 1 from the Landau fan

**Claim (verbatim).** "In the moiré-distant regime, the Chern insulating state with Chern number 𝐶 = 1 is confirmed by the Landau fan diagram" (p. 4)

**Internal evidence.** Fig. 1e: the ridge moves from ν ≈ 1.00 to ≈ 1.05 over 2 T. C = 1 requires Δn = eΔB/h = 4.8×10¹⁰ cm⁻², i.e. Δν = 0.050, which agrees within the reading uncertainty (about ±0.015).

**Literature.** Středa relation, standard.

**Alternatives.** C = 0 is excluded by the slope; C = 2 would need Δν ≈ 0.10.

**Standard practice.** Rxy in Fig. 1d saturates near 9 kΩ, not h/e² = 25.8 kΩ; the state is not quantized at 1.5 K, which is a caveat on "insulating".

**Strongest reading.** A ν = 1 state with Středa slope C = 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e
- **Summary:** The drawn ridge slope matches C = 1.

### A-07: broken time-reversal symmetry

**Check.** The loops in Fig. 1d,f are direct evidence of broken time-reversal symmetry. Orbital rather than spin origin is inferred from weak spin–orbit coupling in graphene, not measured here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,f
- **Summary:** Hysteretic anomalous Hall loops show broken time-reversal symmetry; orbital character follows the graphene context.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-03, A-04
- Registry changes made in this phase: none
