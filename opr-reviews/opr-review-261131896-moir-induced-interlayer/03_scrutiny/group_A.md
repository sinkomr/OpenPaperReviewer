# Group A: Devices and technique

Re-read: p. 1 para 3, Fig. 1(a), Fig. 3 caption, p. 4-5 and Fig. 4(a)-(b); [11] (C-001); [64] (C-017).

### A-01: TLG/hBN device aligned, λM ≈ 14.5 nm

**Claim (verbatim).** "In a perfectly aligned ABC trilayer graphene (TLG)/hBN moiré device with λM ≈ 14.5 nm [11] (Fig. 1(a))" (p. 1, para 3)

**Internal evidence.** The main text gives no measurement of λM for this device: no transport data, no satellite resistance peaks, no density of full filling. Fig. 1(a) is an optical micrograph and cannot show alignment. The value is attached to [11]. λM is used again as the dashed line of Fig. 3(a), so it sets which line-cut of the model is compared with the data. A rough check: for graphene on hBN with lattice mismatch δ ≈ 1.7-1.8 %, the maximum moiré period is about a(1+δ)/δ = 0.246 nm × 1.017 / 0.017 ≈ 14.7 nm (δ = 1.7 %) to 0.246 × 1.018 / 0.018 ≈ 13.9 nm (δ = 1.8 %). 14.5 nm is therefore close to perfect alignment, and the value is plausible.

**Literature.** [11] reports a TLG/hBN device in which "a moiré superlattice with a period of 15 nm" forms (C-001). The paper's 14.5 nm is close to this but not identical, and the main text does not say whether the device here is the device of [11] or how 14.5 nm was obtained.

**Alternatives.** If λM were nearer 13-14 nm, Fig. 3(a) shows the calculated γEPC and EEPC at a given Δ change appreciably. The comparison in Fig. 3(b) would then use a different line-cut.

**Standard practice.** A moiré period is normally obtained from the carrier density at full filling of the superlattice band in transport on the same device (P-24). Its uniformity over the infrared spot also matters (P-25). Neither is shown in the main text; either may be in the SM.

**Strongest reading.** The device is described as aligned, and its λM is taken to be about 14.5 nm. How this was measured is not in the material available.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1, Fig. 1(a), Fig. 3 caption; C-001
- **Would settle it:** the transport data of this device giving the full-filling density, and hence λM, with its uncertainty

### A-02: FTIR photocurrent spectroscopy probes absorption at the phonon energy

**Claim (verbatim).** "we used FTIR photocurrent spectroscopy [41] to probe the absorption of infrared photons by the hybridized electron-phonon states at the phonon energy" (p. 1, para 3)

**Internal evidence.** The method is cited to [41], and the details are deferred to the SM. The main text does not state the spectral resolution, the light source, the temperature or the photocurrent mechanism. The acknowledgments name NSLS-II beamlines 22-IR-1 and 22-IR-2. The interpretation of photocurrent as absorption assumes that the responsivity varies slowly across a few meV. That is reasonable for a feature a few meV wide on a smooth background (Fig. 1c), but it is not demonstrated.

**Literature.** [41] could not be opened beyond its bibliographic record (C-003). The analogous Fano analysis of an EPC-dressed phonon in bilayer graphene used direct infrared absorption (C-005). Photocurrent detection of the same physics is an extension, not a different principle.

**Alternatives.** A sharp feature in responsivity, for example a thermal or dielectric resonance of the stack, would appear in photocurrent without being absorption in the graphene. This bears on B-05 and B-07 and is treated there.

**Standard practice.** Resolution and calibration of the energy axis (P-23, P-27, P-40) and the beamline configuration (P-42) should be in the paper. Here they are deferred to the SM, which was not available.

**Strongest reading.** Photocurrent spectroscopy is an established probe of interband absorption in gated graphene devices. Treating it as an absorption proxy is a standard working assumption.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 1; acknowledgments; C-005

### A-03: tBLG 1.8° twist and moiré-gap dips

**Claim (verbatim).** "There is a 1.8◦ twist angle between the two layers of graphene … we observed two dips that are symmetric about the charge-neutrality dip at Vg ≈ 0 V. They correspond to when the Fermi level is tuned into the moiré gaps [64]." (p. 4)

**Internal evidence.** Fig. 4(b) shows the conductance falling from about 170 µS to near zero at about ±16 V, with a smaller dip near 0 V. This is the transport signature of the superlattice gaps at full filling. The main text does not say how 1.8° was determined. For 1.8°, λ = a / (2 sin(θ/2)) = 0.246 / (2 × 0.0157) ≈ 7.8 nm. The full-filling density is then 4 / (√3/2 λ²) ≈ 7.5 × 10¹² cm⁻². Whether this matches ±16 V depends on the gate capacitance, which is not given (P-34).

**Literature.** [64] reports "clear evidence for insulating states at the superlattice band edges" in small-angle tBLG (C-017), which supports reading the outer dips as moiré gaps.

**Alternatives.** The dips are not contact or gate-leakage effects: they are symmetric and sit at the expected filling scale, though the scale cannot be checked without the capacitance. The angle could differ from 1.8° by an amount the paper does not state.

**Standard practice.** The twist angle is usually derived from the full-filling density and the gate capacitance (P-24, P-34), with its spread across contacts (P-25). Here the identification of the dips is supported, but the angle's derivation and uncertainty are not given.

**Strongest reading.** The device shows two superlattice gaps symmetric about neutrality, consistent with a small-angle tBLG. The value 1.8° is asserted without its derivation.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), p. 4; C-017
- **Would settle it:** the hBN thickness or gate capacitance and the full-filling density, giving θ with an uncertainty

## Group A summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01 (Fig. 3 line-cut), A-03 (D-07)
- Registry changes made in this phase: none
