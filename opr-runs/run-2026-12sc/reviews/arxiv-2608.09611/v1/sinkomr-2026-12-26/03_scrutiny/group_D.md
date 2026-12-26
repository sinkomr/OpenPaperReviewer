# Group D: Junctions and SQUID

### D-01: proximitisation of the buried quantum well

**Claim (verbatim).** "We further demonstrate proximitisation of a buried germanium quantum well in a gate-defined Josephson junction/SQUID on a Ge/SiGe heterostructure." (Abstract)

**Internal evidence.** Switching current in both junctions is tuned by its gate and vanishes near −1.75 V (raw maps: 16–17 nA at −1.9 V, about 1 nA at −1.8 V, 0 at −1.75 V) [C-001]; Fraunhofer-like patterns and SQUID oscillations with the expected loop area are seen.

**Literature.** The same kind of evidence is used for PtSiGe junctions [C-003].

**Alternatives.** A metallic short of alloy across the 70 nm gap would not be switched off by the gate. A surface channel is not excluded by gating alone, but the Hall bar shows a high-mobility gas in the same stack.

**Standard practice.** P-5, P-14. Multiple Andreev reflections or gap spectroscopy would be good to have; the paper says the gap is not yet characterised.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-001
- **Summary:** Gate-controlled supercurrent with interference shows proximity coupling.

### D-02: independent gate control

**Check.** Fig. 3a, c and raw runs 204 and 202 [C-001] show each junction's switching current set by its gate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Each junction is tuned by its own gate.

### D-03: no transport across junction 2 at zero gate voltage

**Check.** No data at 0 V are shown; the gate maps in the archive run from −1.9 to −1.7 V [C-001], where the superconducting branch is already gone at −1.75 V. A finite resistance is not the same as no transport.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a, c; C-001
- **Would settle it:** A resistance or current trace of junction 2 at zero gate voltage.
- **Summary:** No zero-gate data are shown.

### D-04: Fraunhofer-like oscillations about zero field

**Check.** Fig. 3b shows a central lobe and side lobes; symmetry about zero follows partly from the hand-set offsets of −0.8 and −0.7 mT [C-001], which the text acknowledges as a hysteresis correction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Interference pattern is clear; its centre is set by an offset correction.

### D-05: irregular pattern caused by variable diffusion depth

**Claim (verbatim).** See registry (p. 4).

**Internal evidence.** The pattern departs from a sinc form. The only structural input is one cross-section of junction 1 (Fig. 2d), across the junction and not along its width.

**Literature.** None cited.

**Alternatives.** Non-uniform current density from disorder or gate edges, flux focusing by the wide leads, trapped vortices. Nothing excludes them.

**Standard practice.** A current-density reconstruction, or a model of a junction with varying length that reproduces the data.

**Strongest reading.** The junction is probably non-uniform; variable diffusion is one candidate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV, Fig. 3b
- **Would settle it:** Imaging along the junction width, or a current-density analysis.
- **Summary:** One candidate cause is offered and others are not tested.

### D-06: smaller period for the wider junction

**Check.** First minima near 1.3 and 2.2 mT; fitted effective areas 1.58 and 0.88 µm² [C-001], a ratio of 1.8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Periods scale roughly inversely with width.

### D-07: asymmetric SQUID

**Check.** The fit gives Ic1 ≈ 14.6–14.8 nA and Ic2 ≈ 32.6–33.2 nA [C-001], a ratio of 2.2–2.3, and oscillations on the envelope are plain in Fig. 3e. Gate voltages for this run are not given, and Ic2 is larger than the 17–23 nA seen for junction 2 alone at −1.9 V (P-14).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** SQUID oscillations with roughly 2:1 junctions are seen.

### D-08: Ic1,2 taken from the single-junction fits

**Claim (verbatim).** See registry (p. 5).

**Internal evidence.** Asserted.

**Literature.** The authors' notebook fixes only the two junction effective areas from the Fraunhofer fits; the amplitudes Ic01 and Ic02 are free parameters fitted again to the SQUID data, together with loop area and field offset. They come out as 14.8 and 32.6 nA against 13.0 and 21.9 nA from the single-junction fits [C-001].

**Alternatives.** The sentence can be read as taking only the field dependence (shape and area) from the single-junction fits. The SQUID run is at a different gate setting (asymmetric regime, Sec. IV), so new amplitudes are expected. The sentence does not say they are refitted.

**Standard practice.** P-6: state which parameters are free.

**Strongest reading.** The junction areas, and so the envelope shapes, come from the single-junction fits; the amplitudes are fitted to the SQUID data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** A statement of the free parameters.
- **Summary:** Envelope areas come from the single-junction fits, but both critical currents are refitted on the SQUID data.

### D-09: effective loop area

**Check.** A 0.197 mT period gives Φ0/ΔB = 10.5 µm², matching the fit (10.47, 10.48 µm²) [C-001]. No uncertainty is given on either the fitted or the geometric area (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Loop area follows from the oscillation period.

### D-10: excess area from flux focusing

**Check.** The excess is 5 % on a geometric value quoted without uncertainty or definition (inner, outer or mean path); any of these could cover it. The much larger effective junction areas (0.88 against 0.07 µm²) show focusing is present, but the loop excess is not shown to come from it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 5
- **Would settle it:** The geometric area with its definition and uncertainty.
- **Summary:** The 5 % excess is within what the area definition could explain.

### D-11: self-inductance negligible

**Claim (verbatim).** See registry (p. 5).

**Internal evidence.** No number is given. Estimate made here: Δ = 1.76 k_B Tc = 0.28 meV; taking a sheet resistance of 100 Ω (above the 20–40 Ω measured four-terminal resistances), kinetic inductance per square ħR/(πΔ) = 75 pH; about 26 squares around the loop gives L ≈ 2 nH; 2·L·(15 nA)/Φ0 ≈ 0.03.

**Literature.** Eq. 1 is the standard two-junction expression without inductance.

**Alternatives.** None needed.

**Standard practice.** A one-line estimate in the text.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An order-of-magnitude estimate gives a screening parameter of a few per cent.

## Group D summary

- Verdicts: 7 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
