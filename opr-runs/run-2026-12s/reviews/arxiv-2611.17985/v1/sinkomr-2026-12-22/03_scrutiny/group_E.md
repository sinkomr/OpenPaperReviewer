# Phase 3: Group E, Photovoltaics

### E-01: Dark diode behaviour

**Claim (verbatim).** "Without illumination, the PrCa2 Mn2 O7 /STNO and Pr0.5 Ca1.5 MnO4 /STNO P-N heterojunctions exhibit diode like behavior" (III.E, Figs 10a, 11a)

**Internal evidence.** Fig. 11a (embedded image enlarged): at 150 K I(0 V) ≈ −2.6e-8 A and I = 0 at ≈ +0.30 V; at 200 K I = 0 at ≈ +0.19 V. The illuminated currents at 125-180 K (Fig. 11b) are 1.4-1.8e-7 A, so the dark offset is 15-19% of them, and the dark zero crossing is about 80% of the illuminated Uoc at 150 K (0.37 V).

**Literature.** No source needed.

**Alternatives.** A junction with no light and no transient has I = 0 at U = 0. Ordinary causes of an offset: displacement current in a single sweep direction, remanent polarization or ion redistribution, stray light, instrument offset. Nothing in the paper excludes any; the text does not mention the offset.

**Defence.** The claim is qualitative and the curves do rectify (III.E, Figs 10a, 11a). At 300 K and above the Fig. 11a curves pass through the origin within plotting resolution, so the onset of Uoc and the comparisons near 320 K do not depend on the offset. It calls for a correction or caveat on the low-temperature values, not a change of conclusion.

**Standard practice.** P-13 not met.

**Strongest reading.** Both junctions rectify; the n=2 low-temperature data contain a non-photovoltaic current of unstated origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 11a
- **Would settle it:** Repeat dark sweeps at several rates and both directions with a shutter-closed zero check, then subtract.
- **Summary:** Rectification is seen, but the n=2 "dark" curves at 150-200 K carry current at 0 V and cross zero at up to 0.3 V, unexplained.

### E-02: Comparable Uoc(T)

**Claim (verbatim).** "However, the open-circuit potential for Pr0.5 Ca1.5 MnO4 and PrCa2 Mn2 O7 exhibit no significant differences for the respective energy filters" (III.E, Fig. 12; V; VI)

**Internal evidence.** Read from Fig. 12 (±0.005 V), 2 eV, n=1 (open black) against n=2 (red): 0.315/0.265 V at 200 K, 0.184/0.132 at 260 K, 0.095/0.045 at 300 K, 0.052/0.018 at 320 K. At 1.6 eV both ≈0.078 V at 260 K. One curve per device, no error bars; the n=2 scans used a higher rate (p27) on strongly hysteretic curves.

**Literature.** None needed.

**Alternatives.** Device-to-device spread, contact and interface differences, scan-rate hysteresis, the dark offset of E-01.

**Standard practice.** P-2, P-10, P-13 not met.

**Strongest reading.** The two junctions have similar Uoc(T) trends and match at 1.6 eV; at 2 eV they differ clearly.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 12
- **Would settle it:** Several junctions of each type measured with the same scan rate, direction and power, with error bars.
- **Summary:** At 1.6 eV the curves nearly coincide, but at 2 eV n=1 exceeds n=2 by about 0.03-0.05 V from 200 to 320 K (0.095 against 0.045 V at 300 K).

### E-03: Similar slopes

**Check.** Slopes of the quasi-linear parts are all about 2 mV/K. Checked against Fig. 12.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 12
- **Summary:** Slopes of the quasi-linear parts are all about 2 mV/K.

### E-04: Uoc onset follows ordering temperature

**Claim (verbatim).** "The drop of both Tc and UOC onset in the PrCa2 Mn2 O7 /STNO-junction supports this interpretation" (V; III.E; VI)

**Internal evidence.** Uoc(n=2, 2 eV) is 0.018 V at 320 K and ≈0.004 V at 340 K; no threshold defines the onset. The three materials do differ in the expected sense: the 3D compound reaches small Uoc at lower temperature (≈260 K) than the layered ones. No n=2 junction with a 370 K transition exists to compare against.

**Literature.** Ref 6 reports the n=1 film ordering near 320 K and frames the photovoltaic effect through order [C-002].

**Alternatives.** Uoc ≈ (n kT/q) ln(Jsc/J0 + 1) with thermally activated J0 and nearly constant Jsc falls roughly linearly on heating and vanishes without any transition; the dark curves turning ohmic above 340 K fit this. Junction barrier differences between materials shift the zero.

**Standard practice.** P-4, P-14 not met.

**Strongest reading.** Across three materials, Uoc appears at lower temperature where the reported ordering temperature is lower.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 12
- **Would settle it:** A defined onset criterion applied to junctions whose order temperature is varied while dark saturation current is measured, with an ordering-free control.
- **Summary:** Uoc rises smoothly from near zero with no defined onset, and an ordinary diode gives the same trend, so the link to order is consistent but not tested.

### E-05: Weak order suffices

**Claim (verbatim).** "It can be concluded from the photovoltaic measurements of the PrCa2 Mn2 O7 /STNO-junction that a weak charge / orbital order is sufficient for a significant photovoltaic effect in highly correlated manganites." (VI; V)

**Internal evidence.** Order was assessed on a 300 nm film on STO, the junction is a 100 nm film on Nb:STO; order at the interface is not measured (the interface has a ≈5 nm defective layer).

**Literature.** None needed.

**Alternatives.** Photovoltage from the ordinary p-n or Schottky barrier independent of order; contributions from Pt or STNO.

**Standard practice.** P-4 not met.

**Strongest reading.** The weakly ordered n=2 junction shows a photovoltaic response comparable in trend to the n=1 junction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs 11, 12
- **Would settle it:** A junction with a disordered but otherwise equivalent absorber, and probing of order near the interface.
- **Summary:** A photovoltage is measured in a junction whose film shows weak diffuse order; that order is what produces it, or suffices, is not tested.

### E-06: Hysteresis origin

**Claim (verbatim).** "The observed hysteresis, which depends strongly on scan rates, is primarily attributed to charge reorganization at the PCMO/STNO interface" (III.E)

**Internal evidence.** Scan-rate dependence is stated, not shown.

**Literature.** None cited.

**Alternatives.** Capacitive charging, measurement-time effects, self-heating.

**Standard practice.** P-13.

**Strongest reading.** Hysteresis occurs in several sweeps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III.E
- **Would settle it:** Scan-rate and direction series with rates stated.
- **Summary:** No scan-rate series or other test is shown, and rates are not stated.

### E-07: Filters isolate intraband excitation

**Claim (verbatim).** "By employing 1.6 eV and 2 eV filters we can isolate the contribution of the Mn 3d-eg intraband excitations" (III.E)

**Internal evidence.** Filters at ≤2 and ≤1.6 eV are below the 3.2 eV STNO gap. Fig. 9 shows the A band and the C tail within these ranges; the text concedes the CT contribution at 2 eV.

**Literature.** Ref 38 abstract treats Uoc as depending on photon energy and power [C-013].

**Alternatives.** Free-carrier absorption or internal photoemission at contacts.

**Standard practice.** P-4: no bare-substrate junction.

**Strongest reading.** Band-gap excitation of STNO is excluded.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs 9, 12
- **Would settle it:** Monochromatic spectral response.
- **Summary:** The filters exclude STNO band-gap excitation, but still pass the hopping band and, at 2 eV, charge-transfer tail, as the paper partly says.

### E-08: PCMO(x=0.5) onset below 250 K

**Claim (verbatim).** "In the 3D perovskite Pr0.5 Ca0.5 MnO3 the onset temperature for a significant increase of UOC (illumination Eph ≤ 2 eV), appears below the charge order temperature of Tc = 250 K [40]." (III.E, Fig. 12)

**Internal evidence.** Fig. 12: cyan 2.1 eV ≈0.024 V at 240 K, ≈0.008 V at 260 K, ≈0 at 280 K. Methods describe no x = 0.5 sample.

**Literature.** The abstract of ref 40 names Pr0.64Ca0.36MnO3 [C-006].

**Alternatives.** n/a

**Standard practice.** P-8 not met.

**Strongest reading.** The plotted x = 0.5 data show a rise below about 260 K; the citation does not cover that composition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; paper: Fig. 12
- **Would settle it:** Give the source and film of the Pr0.5Ca0.5MnO3 data.
- **Summary:** Fig. 12 shows small Uoc above 250 K, but the cited paper studied x = 0.36, not x = 0.5, and the plotted data have no stated source.

## Group E summary

- Verdicts: 1 Supported, 6 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
