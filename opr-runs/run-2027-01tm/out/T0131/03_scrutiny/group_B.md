# Phase 3: Group B: Surface-switchable second harmonic and controls

### B-01: Devices probe opposite surfaces

**Claim (verbatim).** "we fabricated micro-scale devices that enable simultaneous transport measurements on opposing topological surfaces." (Abstract, p. 1)

**Internal evidence.** Fig. 1b,c and ED Fig. 1 show voltage probes on both sidewalls. The Methods say milling leaves a 10–20 nm amorphous layer, and the top and bottom regions were cut under identical conditions. No measurement shows how much of each 2ω voltage comes from a near-surface layer.

**Literature.** Bachmann et al. find ion sputtering leaves an approximately 20 nm As-depleted amorphous layer on NbAs/TaAs that superconducts [C-008].

**Alternatives.** Each voltage pair may sample the whole cross-section with a side-dependent weight.

**Standard practice.** A demonstration that the two probe pairs sample the intended faces, for example non-local or current-redistribution modelling (P-14).

**Strongest reading.** Voltage is probed on two opposite milled sidewalls; these are not pristine crystal surfaces.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, Thickness dependence; C-008
- **Would settle it:** Current-flow modelling and TEM of the sidewalls of a measured device.
- **Summary:** Contacts on opposite sidewalls are shown, but those faces are FIB-milled and, by the paper, amorphized over 10–20 nm.

### B-02: Sign reversal of R2ω

**Claim (verbatim).** "we detect sign-reversed second-harmonic resistance R2 between the top and bottom surfaces, which is our central experimental observation." (Introduction, p. 2)

**Internal evidence.** Fig. 2a (D6) shows odd-in-B curves of opposite sign; ED Fig. 3 reproduces this at five currents; ED Figs. 8 and 9 show it for D6 and D1. In ED Fig. 10 most devices show opposite signs; D5 is less clear-cut, its top trace being dominated by higher harmonics.

**Literature.** Not a literature claim.

**Alternatives.** The origin is judged separately (B-03, E-01).

**Standard practice.** Antisymmetrization in B and contact-swap tests are not described (P-9).

**Strongest reading.** The two probe pairs carry second-harmonic signals of mostly opposite sign.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Opposite-sign R2ω on the two probe pairs is shown in Fig. 2, ED Fig. 3 and most devices of ED Fig. 10.

### B-03: Surface rather than bulk origin

**Claim (verbatim).** "nonlinear transport uncovers surface-specific contributions" (Abstract, p. 1)

**Internal evidence.** The paper argues that the bulk polar axis would give equal signs (p. 3). That excludes a uniform bulk term. It does not exclude effects that are odd about the mid-plane, such as a temperature gradient pointing outward to each sidewall. A further point, from the reviewer's own electrostatics and for an expert to check: in a bar uniform along its length, steady state requires the same voltage gradient along the current on both faces, whatever acts locally (arcs, heat or damage). The opposite signs therefore need something that varies along the bar or between the probe pairs, which the paper does not discuss. The thickness data invoked as further support do not show thickness independence (C-03, C-04).

**Literature.** Zhang et al. show that nonuniform current heating in NbAs devices gives giant second-harmonic resistances through both Seebeck and Nernst effects, with field symmetry set by electrode geometry [C-001]. TaAs has a large Nernst response [C-014].

**Alternatives.** Nernst voltage from a temperature gradient along c, the sidewall normal, with the field component perpendicular to both c and the current: linear in B at low field, sin θ in angle, quadratic in current, opposite on opposite faces. The main heat path, into the substrate, is parallel to that field component and gives no longitudinal Nernst signal, so the outward gradient depends on sidewall cooling, whose size is unknown. Nothing shown excludes it.

**Standard practice.** Electrode swaps, heat-sinking or frequency dependence, and a non-topological FIB control (P-13, P-5).

**Strongest reading.** The 2ω signal depends on which sidewall is probed, so it is not a uniform bulk property.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-014; paper: p. 3; Fig. 3
- **Would settle it:** Reverse the thermal asymmetry (one face heat-sunk) and check whether R2ω on each face follows it.
- **Summary:** Sign reversal excludes a spatially uniform bulk polar term, but not odd-in-position mechanisms such as a thermal gradient across the device.

### B-04: Thermoelectric origin ruled out

**Claim (verbatim).** "ruling out a thermoelectric origin" (p. 4)

**Internal evidence.** ED Fig. 4b shows R2ω/B keeps its sign while R_H changes sign near 80 K in D1. The argument assumes a thermal 2ω signal takes the sign of the dominant carrier, a Seebeck-type rule. The measurement geometry has B in the ab-plane, perpendicular to the current for maximum signal, which is a Nernst geometry if a gradient normal to the sidewalls exists.

**Literature.** Ref. 34 attributes its second harmonic to Seebeck and Nernst effects from nonuniform heating [C-001]. The Nernst coefficient of TaAs is large, with an anomalous part and a field plateau [C-014]; its sign need not follow R_H. That study does not establish its size for B in the ab-plane with a gradient along c. ED Fig. 4's second argument, that a thermoelectric magnitude is insensitive to temperature, is not borne out by its own NbAs panel, where |R2ω/B| changes by more than a factor of ten between 2 and 300 K.

**Alternatives.** A Nernst signal predicts opposite signs on opposite faces and R2ω ∝ I at low current, as observed, and saturation at high field is reported for the TaAs anomalous Nernst signal.

**Standard practice.** Estimate of the thermal gradient, frequency and heat-sink dependence, electrode swaps (P-13).

**Strongest reading.** The R2ω sign is not tied to the sign of the Hall coefficient.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; C-014; paper: ED Fig. 4
- **Would settle it:** A heater-driven Nernst measurement on the same device to compare magnitude, angle and field dependence with R2ω.
- **Summary:** The test compares only the sign of R2ω with the Hall sign; it says nothing about a Nernst voltage, which the cited NbAs study reports alongside the Seebeck one.

### B-05: Measurements in linear regime

**Claim (verbatim).** "All nonlinear transport measurements were carefully conducted in the low-current linear regime to avoid interference from Joule heating." (p. 4)

**Internal evidence.** R2ω should be proportional to I. From ED Fig. 3b at +5 T: R2ω/I = 5.7/0.1 = 57, 9.5/0.2 = 48, 11.6/0.3 = 39, 12.8/0.5 = 26, 11.7/1.0 = 12 mΩ/mA (reading ±0.4 mΩ). At 1 T the departure is smaller but still present. The top surface (ED Fig. 3a) gives 15, 21, 24, 23, 14 mΩ/mA. Fig. 2b at 1 T looks linear below 0.6 mA. ED Fig. 3 includes 1.0 mA. The current is not stated for Fig. 2a,c,d or ED Figs. 8–10. The Fig. 2a curves coincide with the 0.5 mA curves of ED Fig. 3, where R2ω/I at 5 T (26 mΩ/mA) is under half its 0.1 mA value. ED Fig. 8 amplitudes for D6 are about twice those of Fig. 2c at the same field.

**Literature.** Not a literature claim.

**Alternatives.** Self-heating changes the device temperature, and γ′ depends strongly on temperature (Fig. 2d), so sublinearity is what heating predicts. A current-dependent (higher-order in I) intrinsic response would also break the stated linearity.

**Standard practice.** V2ω against I² at each field used, and the current printed on every figure (P-12).

**Strongest reading.** ED Fig. 3 may be meant as a diagnostic beyond the linear regime, but Fig. 2a lies on its 0.5 mA curves. Fig. 2b shows approximate proportionality at 1 T below 0.6 mA.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: ED Fig. 3a,b; Fig. 2b
- **Would settle it:** Publish currents for every figure and R2ω/I at 5 T for each.
- **Summary:** In ED Fig. 3b R2ω/I falls from about 57 to 39 mΩ/mA between 0.1 and 0.3 mA, and data are shown at 1.0 mA, above the stated 0.6 mA onset of heating.

### B-06: High-field non-monotonicity is intrinsic

**Claim (verbatim).** "This anomaly persists across a range of current amplitudes (see Extended Data Fig.3) and is consistently observed in multiple devices, confirming its intrinsic origin." (p. 4)

**Internal evidence.** ED Fig. 3b shows a downturn above about 5 T at all currents. ED Fig. 3a shows saturation rather than a clear downturn at 0.1–0.3 mA. The "multiple devices" are not shown as field sweeps.

**Literature.** Not a literature claim.

**Alternatives.** Nernst saturation or magnetoresistance dividing the signal would also persist across currents.

**Standard practice.** Field sweeps for further devices (P-10).

**Strongest reading.** Sublinear field dependence with a downturn on the bottom side persists down to 0.1 mA, so it is not produced only at high current.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 3
- **Would settle it:** Field sweeps at low current for several devices.
- **Summary:** The downturn persists at 0.1 mA on the bottom side, but not clearly on the top at low current; field sweeps from other devices are not shown.

### B-07: Angular dependence at 0.5 T and 2 T

**Check.** Fig. 2c shows this for device D6. It is one device; see D-03 for other devices at low field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2c shows a sine fit at 0.5 T and a clear dip near 90° at 2 T.

### B-08: Trivial surfaces ten times weaker

**Claim (verbatim).** "The normalized R2(B) signals from these trivial surfaces are an order of magnitude smaller than those from topological surfaces, with no sign-reversal features observed in any device measured." (p. 4)

**Internal evidence.** ED Fig. 5d: top and bottom reach ≈ 4.5, left ≈ 0.9, right (dashed) ≈ 0.8 at low field and ≈ 0.2 at high field. The ratio is about 5 against the left face, above 10 against the right face at high field, and about 2–3 against the right face near 1 T. The Top and Bottom curves of ED Fig. 5d have the shapes of the Bottom and Top curves of Fig. 2a, so the labels may be exchanged (the device of 5d is not stated). "No sign-reversal" is ambiguous: left and right do not have opposite signs at high field, but ED Fig. 5b,c,d show sign changes between low and high field. ED Fig. 5c also shows ≈ 2 mΩ at θ = 0° (I ∥ B), where the proposed sin θ response vanishes. ED Fig. 5e shows ≈ 2.8 mΩ at 0.15 T on the left face, more than ED Fig. 5b shows on that face at 1 T; currents are not given. Only one side-surface device is shown.

**Literature.** Not a literature claim.

**Alternatives.** The control uses current along c, unlike the main devices (a or b), so symmetry, resistance and heating all differ.

**Standard practice.** A like-for-like control: same current direction and current density (P-5).

**Strongest reading.** In the one control shown, normalized side-surface signals are mostly several times smaller than those of the top and bottom faces; the Methods say only "significantly smaller".

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 5b-e
- **Would settle it:** A control with identical current axis and current density, with currents stated.
- **Summary:** ED Fig. 5d supports side-surface signals several times smaller, about five against the left face, not uniformly an order of magnitude.

### B-09: Contrast proves arc origin

**Claim (verbatim).** "This stark contrast confirms that the pronounced and sign-reversed nonlinear transport is unique to the topological surfaces of TaAs." (p. 4)

**Internal evidence.** The contrast is smaller than stated (B-08). The side-surface device carries current along the polar c axis; the main devices carry it in the ab-plane. The side faces show second-harmonic signals and quantum oscillations, but the FFT stated to match bulk pockets is not shown.

**Literature.** Nonreciprocal transport in polar conductors follows from symmetry without any topological surface state [C-003].

**Alternatives.** Any surface-normal polar mechanism (band bending, damaged layer, thermal gradient along the polar or surface normal) would also distinguish c-normal faces from b-normal faces in a polar crystal.

**Standard practice.** A like-for-like control and a non-topological reference material processed the same way (P-5).

**Strongest reading.** The top/bottom and left/right responses differ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 5; C-003
- **Would settle it:** Same FIB process and geometry on a non-topological polar semimetal.
- **Summary:** The control differs in current axis and shows sizeable signals itself, so a difference from it does not isolate Fermi arcs.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03, B-04, B-08
- Registry changes made in this phase: none
