# Phase 3: Group C: Shapiro steps and harmonics

### C-01: Frequency and step visibility

**Check.** Features at the arrows are shoulders and shallow dips rather than deep minima, but the trend is visible. The field used for Fig. 3 is not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Summary:** Integer steps move apart and half-integer features become visible at 7.86 GHz.

### C-02: Reduced-frequency formula

**Claim (verbatim).** "related to the reduced frequency ω = ϕ0 f /2πRIc" (Sec. II.B, p. 4)

**Internal evidence.** With phi0 = h/2e, the RSJ reduced frequency is hf/(2e Ic R) = f phi0/(Ic R). The printed expression is smaller by 2 pi.

**Literature.** Raes et al. [C-006] (abstract) support that fractional steps from a skewed CPR appear only at higher reduced frequency.

**Alternatives.** Not applicable.

**Standard practice.** Quote the value of the reduced frequency at each drive frequency.

**Strongest reading.** Fractional steps are expected to be more visible at higher reduced frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 4; C-006
- **Would settle it:** Correct the definition to f Phi0/(Ic R).
- **Summary:** The dependence on reduced frequency is right; the formula carries an extra factor of 2 pi.

### C-03: Half-integer steps as unambiguous signature

**Claim (verbatim).** "This is unambiguously detected via microwave irradiation experiments through the observation of half-integer Shapiro steps" (Abstract; Sec. II.B: 'direct signature of significant second-order harmonics', p. 4)

**Internal evidence.** Inflections at ±0.5 hf/2e are visible in Fig. 4(a) and dips at flux 0.5 in Fig. 5(j). Only one temperature (10 mK) is shown.

**Literature.** Half-integer steps in highly transmissive InSb junctions were attributed to a non-equilibrium state from their temperature dependence [C-004]; other origins are noted in [C-011].

**Alternatives.** Fluxoid switching in a SQUID with inductance [C-009]: disfavoured here because LIc/Phi0 is about 0.007. Capacitance: unlikely for SNS junctions, not measured. Microwave-induced non-equilibrium harmonics [C-004]: nothing in the paper excludes them.

**Standard practice.** Temperature and frequency dependence of the half-integer step width (P-12).

**Strongest reading.** The half-integer features are consistent with the second harmonic that the dc data independently require (C-04); by themselves they do not detect it unambiguously.

**Authors' best reply.** The dc diode effect already shows higher harmonics. That supports their presence, not the statement that the half-integer steps by themselves detect them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(a), 5(j); C-004; C-011
- **Would settle it:** Temperature dependence of half-integer against integer step widths, and an equilibrium CPR measurement.
- **Summary:** Half-integer features are present, but a drive-induced or non-equilibrium origin is not excluded.

### C-04: Higher harmonics in the junctions

**Claim (verbatim).** "the presence of higher-order harmonics in the current-phase relation (CPR) - is easily generated within these junctions" (Abstract; Sec. II.B, p. 4)

**Internal evidence.** The dc data alone require higher harmonics: LIc/Phi0 is about 0.007 (B-09), and two sinusoidal junctions with negligible inductance give Ic+ = |Ic-| at every flux, yet the two differ by up to 100 nA and change sign periodically (Fig. 2b,c). The skewed flux dependence and the half-integer features agree. The fitted ratios (0.1 and 0.97) do not fix the size in either junction (B-10), which the claim does not state.

**Literature.** At least one highly transmitting junction, giving sizable higher harmonics, is the condition for this effect [C-002].

**Alternatives.** Inductive skew is too small here; drive-induced harmonics [C-004] cannot explain the dc effect.

**Standard practice.** A direct CPR measurement would give the size per junction.

**Strongest reading.** As written: higher harmonics are present in these junctions.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b),(c); paper: pp. 2-3; C-002
- **Summary:** The flux-periodic dc diode effect with negligible inductance requires higher harmonics in at least one junction.

### C-05: Boundary weakening is an artefact

**Claim (verbatim).** "may be attributed to a non-intrinsic phenomenon caused by AC current measurement" (Sec. II.B, p. 4)

**Internal evidence.** The statement is hedged ('may') and the paper says it does not study the effect.

**Literature.** De Cecco et al. [C-007] trace missing low-index steps to electron overheating and hysteresis; Kalashnikov et al. [C-008] note heating-related disappearance of critical currents. Neither names an AC-current-measurement artefact.

**Alternatives.** Electron overheating with hysteretic switching.

**Standard practice.** A heating test.

**Strongest reading.** A similar feature has been seen elsewhere and linked to heating.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c)-(e); C-007; C-008
- **Would settle it:** Repeat with pulsed drive or at raised temperature, as in ref. 47, to test heating.
- **Summary:** The cited works point to heating, and no test is made on this device.

### C-06: Half-integer features at several fields

**Check.** Visible as inflections rather than flat plateaus.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a),(d)-(g)
- **Summary:** Features at half-integer voltage appear in the curves at the fields shown.

### C-07: Strongest near half flux

**Claim (verbatim).** "The HISSs are most pronounced at a magnetic flux near -1/2 ϕ0" (Sec. II.B, p. 4)

**Internal evidence.** Fig. 4(d) shows the clearest bands near ±0.5. In Fig. 4(a) the inflections at -0.36 and -0.65 Oe look similar, so the contrast is modest. With the fitted currents the first harmonic is reduced, not removed, at half flux.

**Literature.** Seen near half flux in [C-001].

**Alternatives.** Not applicable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d); C-001
- **Summary:** The half-integer bands are clearest in the -0.65 Oe map, as interference predicts.

## Group C summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
