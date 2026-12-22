# Group E: Energy estimate, mechanism and significance

### E-01: Magneto-optical energy

**Claim (verbatim).** "ΔEM-O = γhΔλΔH/λLaser = 1.1 x 107 eV [41-50], which yields ΔEM-O = 1.6 x 107 eV" (p. 7)

**Internal evidence.** Exponents are positive on the rendered page. Calculation with the paper's inputs: γ h = 2π x 2.8e6 s^-1 kOe^-1 x 4.3e-15 eV s = 7.57e-8 eV/kOe; x 5.2 kOe = 3.93e-7 eV; x (400/532 = 0.752) = 2.96e-7 eV. The printed 1.6e7 eV is larger by about 5e13. With γ/2π = 2.8 GHz/kOe the result would be 3.0e-4 eV. γ already contains 2π, so γħ and not γh is the energy per field.

**Literature.** No derivation is given, and no source for the expression was identified in what was read of [41-50] (several only as abstracts, [41], [42], [45] not at all).

**Alternatives.** Sign or exponent typos do not reconcile the mantissas.

**Standard practice.** Derivation and recomputable arithmetic (P-7). The factor Δλ/λLaser uses the Δλ of C-04.

**Strongest reading.** No energy is established by this expression.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** A derivation of the formula and a recomputed value from the measured shift (74 cm^-1 = 9.2 meV).
- **Summary:** The stated inputs give 3.0e-7 eV, not 1.1e7 or 1.6e7 eV, and the two printed values disagree.

### E-02: Gyromagnetic factor

**Claim (verbatim).** "γ = 2π x 2.8 MHz/kOe is the gyromagnetic factor" (p. 7)

**Check.** g µB/h = 2.0023 x 9.274e-24 J/T / 6.626e-34 J s = 28.0 GHz/T = 2.80 GHz/kOe. The paper's units are wrong by 1000; E-01 fails on separate grounds as well.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Correct the unit to GHz/kOe.
- **Summary:** The electron value is 2.8 GHz/kOe (2.8 MHz/Oe), a factor of 1000 larger.

### E-03: Energy of order 10^7 eV, like NiO magnons

**Claim (verbatim).** "Quantitative analysis shows that the associated magneto-optical energy variation is on the order of 107 eV, comparable to the magnon energy scale in NiO." (Abstract)

**Internal evidence.** The number is taken from E-01. Both it and B-04 are printed with positive exponents.

**Literature.** NiO magnon energies reach about 117 meV [C-006].

**Alternatives.** If a minus sign was dropped, 10^-7 eV would be about 1e4 times smaller than the 4 meV zero-field splitting, still not comparable.

**Standard practice.** Order-of-magnitude check (P-3).

**Strongest reading.** The measured 74 cm^-1 (9.2 meV), if real, is within the NiO magnon energy range.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Abstract, p. 5, p. 7; C-006
- **Would settle it:** Recompute the energy and restate the comparison.
- **Summary:** 10^7 eV is 10 MeV; NiO magnon energies are below about 0.12 eV.

### E-04: Intrinsic NiO magnons, not Py spin currents

**Claim (verbatim).** "the observed effect originates from magnons intrinsic to the antiferromagnetic NiO layer rather than from spin currents injected by the Py underlayer" (Abstract)

**Internal evidence.** The attenuation estimate (B-03) and the 2M assignment (D-03). Only one stack is measured.

**Literature.** NiO 2M scattering is intrinsic to NiO [C-004].

**Alternatives.** Effects through the Py (stray field, optical reflection from the metal, interfacial exchange), heating.

**Standard practice.** NiO without Py; thickness series (P-1, P-2).

**Strongest reading.** The Raman band involved is a NiO excitation; spin-current injection is not needed to explain its existence.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-05, C-02
- **Basis:** paper: Figs. 3-4, p. 5
- **Would settle it:** The same field dependence on NiO/SiO2 without Py.
- **Summary:** The effect itself is not established, and no sample without Py or with another thickness was measured.

### E-05: Direct evidence of field control

**Claim (verbatim).** "These results provide direct experimental evidence for magnetic-field control of antiferromagnetic magnon energies via magneto-optical interactions" (Abstract)

**Internal evidence.** C-02, C-03 and D-05.

**Literature.** Field effects on NiO zone-centre modes have been measured up to 7 T [C-005]; the change is summarized as below about 3 cm^-1 [C-004], far less than claimed here.

**Alternatives.** Those of D-05 and C-05.

**Standard practice.** Reproducible, reversible, controlled field dependence (P-1, P-5).

**Strongest reading.** A candidate observation that needs replication.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-05, C-02
- **Basis:** paper: Figs. 3-4; C-004; C-005
- **Would settle it:** The controlled field study listed under D-05.
- **Summary:** Rests on one Raman spectrum pair and an undefined wavelength measurement, without controls.

### E-06: Strong magneto-optical coupling

**Claim (verbatim).** "magneto-optical magnetometry measurements on Py/NiO bilayers reveal a pronounced magnetic-field-induced wavelength shift, demonstrating strong magneto-optical coupling in this antiferromagnetic system" (Abstract)

**Internal evidence.** Figs. 3 and 4 (C-02, C-04, D-05).

**Literature.** None quantifies coupling here.

**Alternatives.** As C-02 and D-05.

**Standard practice.** Define and measure a coupling constant or rotation (P-2).

**Strongest reading.** Nothing about coupling strength is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-02, D-05
- **Basis:** paper: Fig. 3, Fig. 4
- **Would settle it:** A magneto-optical measurement (rotation, ellipticity or reflectance change) with calibrated units on NiO.
- **Summary:** The wavelength shift is not an established optical measurement and no coupling constant is defined.

### E-07: Promising platform

**Claim (verbatim).** "establishing Py/NiO bilayers as a promising platform for optically probing and manipulating antiferromagnetic spin dynamics" (Abstract)

**Internal evidence.** Static spectra only; no time-resolved or driven measurement.

**Literature.** Optical excitation of NiO spin dynamics is already demonstrated in NiO crystals [C-003].

**Alternatives.** Not applicable.

**Standard practice.** Significance follows from established results (P-1).

**Strongest reading.** NiO films are optically active for two-magnon scattering.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-05
- **Basis:** paper: Figs. 3-4
- **Would settle it:** Establish the field effect first (D-05).
- **Summary:** No manipulation or dynamics is measured and the effect it builds on is not established.

### E-08: Shift originates from a magnon current

**Claim (verbatim).** "we observe a pronounced magneto-optical shift in Py/NiO bilayers originating from a magnon current in the NiO layer" (p. 11 (summary))

**Internal evidence.** None; no gradient, drive or detector for a current.

**Literature.** None.

**Alternatives.** Equilibrium excitations seen by inelastic scattering need no current.

**Standard practice.** Detect the current (P-2).

**Strongest reading.** Not supported in any narrower form as a current claim.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Figs. 1-4
- **Would settle it:** A magnon-transport measurement, or drop the term.
- **Summary:** No magnon current is measured or modelled.

### E-09: Zero-field energy enables coupling

**Claim (verbatim).** "As a result, a finite magnon energy is present at zero field, enabling efficient magneto-optical coupling." (p. 11 (summary))

**Internal evidence.** Fig. 2(b) shows k ≈ 0 modes; Fig. 4 measures the 2M band, built from zone-boundary magnons (energy set by exchange) [C-004].

**Literature.** Zero-field splitting [C-003].

**Alternatives.** Not applicable.

**Standard practice.** A model connecting the two (P-2).

**Strongest reading.** NiO has a finite zero-field magnon gap.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), Fig. 4
- **Would settle it:** A calculation showing how the k = 0 gap affects the measured 2M band.
- **Summary:** The zero-field zone-centre gap is established, but no link to coupling is given; the measured band is zone-boundary two-magnon scattering.

### E-10: Shift measures interaction strength

**Claim (verbatim).** "with the magnitude of the wavelength shift serving as a quantitative measure of the interaction strength" (p. 11 (summary))

**Internal evidence.** The only relation offered is E-01, which does not compute.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Derivation (P-2).

**Strongest reading.** None.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04, E-01
- **Basis:** paper: p. 7, Fig. 3
- **Would settle it:** A derivation relating a measured energy shift to a coupling constant.
- **Summary:** No relation between the shift and a coupling strength is derived, and the shift in nm is not physical.

## Group E summary

- Verdicts: 0 Supported, 0 Partially Supported, 7 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
