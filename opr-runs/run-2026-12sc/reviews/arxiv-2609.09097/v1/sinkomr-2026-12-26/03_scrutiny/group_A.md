# Group A: Device and transport

### A-01: junction-free diode in NbSe2

**Claim (verbatim).** "we report an all-vdW, highly efficient, junction-free SDE in NbSe2" (Abstract; p. 1)

**Internal evidence.** V–I curves with unequal onset currents are shown across NbSe2 contacts (Fig. 2a, 4, 5), with no superconductor–weak-link–superconductor element. In Fig. 1a, however, the only current source is wired from the bottom F3GT to the top F3GT, while V is across two NbSe2 contacts that carry no drawn current lead. As drawn, the current in the measured NbSe2 segment is whatever spreads into it, not the current I that is plotted, and the current passes through both F3GT/NbSe2 interfaces. The inset image shows the bottom F3GT under much of the NbSe2 flake, so the 'bare' segment's extent is not stated (P-21).

**Literature.** Junction-free NbSe2 diodes exist in few-layer constrictions with current driven along the NbSe2 [C-001].

**Alternatives.** A non-local voltage set by the current distribution in an F3GT/NbSe2 stack; asymmetry generated at the two contacts (thermoelectric or heating effects; 240 Ω × (0.25 mA)² ≈ 15 µW is dissipated at low temperature). Nothing shown excludes them.

**Standard practice.** Current and voltage contacts identified on a device image, with the current driven along the measured segment.

**Strongest reading.** Nonreciprocal voltage onset appears on NbSe2 contacts in a device without a Josephson weak link.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1a and inset of Fig. 1b
- **Would settle it:** A contact map and the same diode data with current injected through two NbSe2 contacts that bracket the voltage probes.
- **Summary:** Nonreciprocity is seen, but the drawn circuit leaves the current in the measured NbSe2 segment unknown.

### A-02: Curie temperature and anisotropy

**Check.** Both are referred to Sec. II of a supporting information that was not supplied; ref. [58] gives the placeholder address www.yyy.com.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** The supporting information.
- **Summary:** Magnetization data are not available.

### A-03: flake thicknesses

**Check.** The optical image shows the stack; AFM thicknesses are in the unavailable supporting information.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** The AFM profiles.
- **Summary:** AFM data are not available.

### A-04: NbSe2 transition

**Check.** Fig. 1b: resistance falls from about 0.2 Ω, passing half value near 6.5 K and reaching zero near 5.8 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1b shows the transition.

### A-05: BKT description of the junction resistance

**Claim (verbatim).** "This resembles a Berezinskii-Kosterlitz–Thouless (BKT) transition [53] that stems from proximity-induced vortex-antivortex pairs at the junction." (p. 2)

**Internal evidence.** Only the shape of R(T) is offered. There is no V ∝ I^α analysis or Halperin–Nelson fit, and the resistance saturates at about 240 Ω, which the text assigns to the F3GT layers.

**Literature.** Ref. [53] identifies a BKT tail by fitting the Halperin–Nelson form in a lateral F3GT junction [C-007].

**Alternatives.** A proximity-effect or interface-resistance drop below Tc of NbSe2 gives the same curve.

**Standard practice.** A BKT assignment needs the resistance fit or the current–voltage exponent (P-8).

**Strongest reading.** The series resistance falls gradually below the NbSe2 transition.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b; C-007
- **Would settle it:** A Halperin–Nelson fit and V(I) exponent against temperature.
- **Summary:** No analysis supports the BKT assignment.

### A-06: "lower critical field"

**Claim (verbatim).** "where the lower critical field HC1 gradually reduces to zero near TSC" (p. 2, Fig. 1c)

**Internal evidence.** Fig. 1c shows the resistive transition moving from about 3.5 T at 2 K to near zero at Tc. That is the upper (or resistive) critical field. The lower critical field marks first vortex entry and is not measured by this resistance curve.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Definition of Hc1 and Hc2.

**Strongest reading.** The resistive critical field falls to zero near Tc.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1c
- **Would settle it:** Relabel as Hc2 (or irreversibility field).
- **Summary:** The plotted field is the resistive upper critical field, not Hc1.

### A-07: MR ratio growth

**Check.** Fig. 1d: the junction MR grows from near zero above Tc to about 18 % at 2 K (242 to 285 Ω, read ±2 Ω).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1d shows the growth.

### A-08: vortex picture and tunnelling

**Claim (verbatim).** "which is in agreement with the vortex-creation picture reflected in R − T. This bypasses the tunneling mechanism" (p. 3)

**Internal evidence.** The MR increases smoothly as temperature falls (Fig. 1d). Nothing measured identifies vortices or excludes tunnelling.

**Literature.** Ref. [61] reports band splitting in atomically thin NbSe2 and no MR rise near Tc for thick NbSe2 [C-004].

**Alternatives.** Suppression of the superconducting shunt by field in a series/parallel resistance network.

**Standard practice.** A mechanism needs a discriminating measurement (P-8).

**Strongest reading.** The junction MR rises continuously on cooling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; C-004
- **Would settle it:** Current and angle dependence compared with a vortex-flow model.
- **Summary:** The mechanism is asserted.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
