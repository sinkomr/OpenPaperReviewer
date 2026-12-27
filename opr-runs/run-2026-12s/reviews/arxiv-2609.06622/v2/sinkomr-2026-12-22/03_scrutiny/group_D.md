# Scrutiny, group D: magnetisation

### D-01: Diamagnetic transition

**Claim (verbatim).** "exhibit a pronounced diamagnetic response below approximately 2.5 K, coinciding with the lower-temperature resistive transition" (p. 9)

**Internal evidence.** Fig. 4d and SI Fig. 7a-f show onsets at or just below 2.5 K, moving down with field. The coincidence is with the zero-resistance transition (about 2.4 K). The size of the signal is treated in F-02.

**Literature.** Not needed.

**Alternatives.** An instrumental offset would not be suppressed by field in this way.

**Standard practice.** Met for onset.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4d, SI Fig. 7a-f
- **Summary:** Single crystals and crystal collections from three batches turn diamagnetic below about 2.4-2.5 K.

### D-02: FC-ZFC difference

**Claim (verbatim).** "The difference between the FC and ZFC responses can additionally be associated with magnetic flux trapping and vortex pinning in the mixed state." (p. 9)

**Internal evidence.** Fig. 4d: ZFC -2.9, FC -2.0 'emu mol⁻¹' at 1.8 K, 50 Oe, H⊥c. SI Fig. 7c (one crystal, 50 Oe, H⊥c): ZFC -0.67×10⁻³, FC -0.98×10⁻³ emu g⁻¹. With M = 3020 g/mol, -2.9/3020 = -0.96×10⁻³ and -2.0/3020 = -0.66×10⁻³: the same two curves with labels exchanged. SI Fig. 7f also gives ZFC ≈ -0.67×10⁻³ at 50 Oe. The Fig. 4d axis is labelled χg with molar units.

**Literature.** Not needed.

**Alternatives.** The two figures could be two different crystals that happen to give the same two values; not stated.

**Standard practice.** Consistent labels and units. A FC (Meissner) signal larger than ZFC shielding is not what flux trapping produces.

**Strongest reading.** Where ZFC exceeds FC (Fig. 4d; SI Fig. 7a, b) the difference has the sign that flux trapping gives; for the batch 4 crystal the labels in Fig. 4d and SI Fig. 7c cannot both be right.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, SI Fig. 7c
- **Would settle it:** Raw MPMS files with protocol.
- **Summary:** The expected sign appears in Fig. 4d and batch 1 data, but SI Fig. 7c gives the opposite labels for the same two values.

### D-03: Volume fraction not determinable

**Claim (verbatim).** "an accurate conversion of the measured magnetic susceptibility into an absolute superconducting volume fraction is not possible" (p. 9)

**Internal evidence.** Per TaS2 unit per layer period, M = 3020/8 = 377.5 g/mol and V = (√3/2)(3.32 Å)²(12.42 Å) = 118.6 Å³, so ρ = 5.29 g cm⁻³ and ideal χg = -1/(4πρ) = -1.50×10⁻² emu g⁻¹ Oe⁻¹ before demagnetisation.

**Literature.** Demagnetisation factors for plates are available [C-005].

**Alternatives.** Not applicable.

**Standard practice.** Quote an estimated 4πχ with stated density and shape (P-22).

**Strongest reading.** A high-precision fraction is not available.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9, p. 13
- **Would settle it:** Report mass, dimensions and estimated fraction.
- **Summary:** An exact value is not possible, but the density follows from the paper's own cell to a few per cent, enough to estimate the fraction.

### D-04: Sharp diamagnetism in other batches

**Claim (verbatim).** "Crystals from other batches also show a sharp diamagnetic transition below 2.5 K" (p. 9)

**Internal evidence.** SI Fig. 7a,b,d,e: signals still steepening or linear at 1.8 K; no sharp step.

**Literature.** Not needed.

**Alternatives.** Not needed.

**Standard practice.** Not sharp by the plotted data.

**Strongest reading.** Batches 1 and 2 show diamagnetic onsets below about 2.5 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI Fig. 7a, b, d, e
- **Would settle it:** Data below 1.8 K.
- **Summary:** Diamagnetic onsets are seen, but broad, unsaturated at 1.8 K and small.

### D-05: M(H) hysteresis

**Claim (verbatim).** "exhibits the characteristic hysteretic behaviour expected for a type-II superconductor" (p. 9)

**Internal evidence.** Fig. 4e reaches -7.1 emu g⁻¹ near +40 Oe. Ideal shielding without demagnetisation at 40 Oe is -1.50×10⁻² × 40 = -0.60 emu g⁻¹, 12 times smaller. A demagnetising factor near 0.9 (thin plate, H∥c) could close most of that gap, but sample and orientation are not stated, and the χ data imply |M| of order 0.05 emu g⁻¹ at 50 Oe for H⊥c. The unit or normalisation is probably wrong.

**Literature.** Demagnetisation of plates [C-005].

**Alternatives.** Thin plate with H∥c; mass or unit error.

**Standard practice.** State sample, orientation, mass; show virgin curve.

**Strongest reading.** The loop is hysteretic below a few hundred oersted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d, Fig. 4e
- **Would settle it:** Restate units, mass and orientation.
- **Summary:** A hysteretic loop is shown, but its magnitude does not fit the rest of the data.

### D-06: Lower critical field

**Claim (verbatim).** "From the low-field deviation of the M(H) curve from the initial linear Meissner response, the lower critical field" (p. 10)

**Internal evidence.** Fig. 4e at full ±1000 Oe scale does not resolve a linear Meissner region or its end.

**Literature.** Plate demagnetisation matters for penetration fields [C-005].

**Alternatives.** The value may be the field of first flux entry at edges.

**Standard practice.** Low-field M(H) with fit residuals.

**Strongest reading.** Flux enters at fields of tens of oersted.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e
- **Would settle it:** Fine-step virgin curve.
- **Summary:** No virgin-curve fit, deviation criterion, demagnetisation correction or uncertainty is shown.

### D-07: Upper critical field

**Claim (verbatim).** "The magnetization remains irreversible up to fields of approximately 400 Oe" (p. 10)

**Internal evidence.** Irreversibility ends below Hc2 in general. Fig. 4c has the upper transition at 2.17 K in 1 kOe, above the 1.8 K of Fig. 4e, and Fig. 5b keeps zero resistance to 2 kOe for H⊥c. The lower transition reaches 1.8 K near 250 Oe (Fig. 4c).

**Literature.** Not needed.

**Alternatives.** Not needed.

**Standard practice.** Define Hc2 from transport or reversible magnetisation and state orientation.

**Strongest reading.** Magnetic irreversibility at 1.8 K ends near 400 Oe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c, Fig. 4e, Fig. 5b
- **Would settle it:** Hc2(T) with stated criterion and orientation.
- **Summary:** Where the loop closes is an irreversibility field; resistive transitions persist to well above 400 Oe.

## Group D summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
