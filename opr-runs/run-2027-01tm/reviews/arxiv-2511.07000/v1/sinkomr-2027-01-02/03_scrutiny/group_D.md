# Phase 3: Group D, AC response and circuit analysis

### D-01: Sublinear V′(ν)

**Check.** Power laws with p = 0.46 (sI) and 0.60 (sII) are visible over about a decade in frequency at several temperatures in two crystals (SI Fig. 3); "about 0.5" covers both loosely. This concerns V′, not σ (A-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(a) inset, SI Fig. 3; C-001
- **Summary:** Both crystals show sublinear V′(ν) below Tg.

### D-02: Crossover at ν0

**Check.** Fig. 3 shows a V″ cusp (sign change in SI Fig. 8) at ν0 and a flattening of V′ from about ν² to a weaker power at 30 and 45 K. The exponents hold over less than a decade.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, SI Fig. 8
- **Summary:** V″ changes sign and V′ flattens near ν0 above Tg.

### D-03: Surface screening at 17 K

**Claim (verbatim).** "At low 𝑇 = 17 K (𝑇 < 𝑇𝑔 ), where surface conductivity dominates, viz., 𝑉′(𝜈) ∝ 𝜈 0.6 over the entire 𝜈 window (Fig. 3(b)), the highly conducting surface layer effectively shields most of the bulk" (Results, p. 6)

**Internal evidence.** The inference rests on the exponent: p ≤ 1 is read as surface conduction. No thickness, area or surface-preparation dependence is shown for SmB6, and at 17 K and kHz no screening estimate is given.

**Literature.** The cited TCMI work obtained about linear V(f) for a Bi2Se3 surface state [C-002]; 0.6 is not that behaviour.

**Alternatives.** A bulk or inhomogeneous conducting response with self-screening; magnetic or relaxational susceptibility.

**Standard practice.** P-4: vary thickness or damage the surface.

**Strongest reading.** At 17 K the response differs qualitatively from that at 30–45 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-002
- **Would settle it:** Repeat after thinning the crystal or modifying its surfaces.
- **Summary:** An exponent alone does not locate the current at the surface.

### D-04: Need for an inductance

**Claim (verbatim).** "an additional inductance (L) component is needed, which represents the reactive response of the light high-mobility surface quasiparticles." (Results, p. 6; Fig. 4; SI X)

**Internal evidence.** I evaluated the circuit with Table II values (R1 + CPE ∥ (R2 + L), ω = 2πν), which reproduces the plotted Z ranges at 25–45 K. At 45 K, ν > ν0, removing L = 9 nH changes Z by at most 0.002 Ω out of a −Z″ range of 3.3 Ω. At 2 K removing L = 0.7 µH changes Z by at most 0.18 Ω against 4.5 Ω. Over 25–90 K the largest change is 0.02 Ω (1.4% of the −Z″ range, at 25 K). The curve bending comes from the CPE exponent n = 1.10–1.16, which is outside 0 ≤ n ≤ 1 for a passive element and gives it a negative real admittance.

**Literature.** Direct impedance of SmB6 finds an inductive branch below about 4–5 K, with L near 10⁻⁶ H [C-010]; that does not support nH values at 25–90 K.

**Alternatives.** A CPE with n > 1, or any smooth two-parameter distortion, with no inductance.

**Standard practice.** P-17: report fits with and without L and parameter errors. Circuit and data axes are scaled separately ("we match the shape, not the values").

**Strongest reading.** The V″(V′) curves differ in shape on the two sides of ν0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Table II, Fig. 4(c); C-010
- **Would settle it:** Fit the complex data with calibrated scaling, with and without L.
- **Summary:** The quoted inductances barely change the simulated curves, so L is not required.

### D-05: Capacitive to capacitive-inductive crossover

**Claim (verbatim).** "Nyquist impedance analysis reveals a crossover from purely capacitive to capacitive-inductive behavior" (Abstract, p. 1)

**Internal evidence.** The quantities plotted are pickup voltages of a coil pair, overlaid on a simulated circuit with independently chosen axes and offsets; they are not a sample impedance. The inductance that defines the second state has no visible effect above Tg (D-04; at most about 4% at 2 K), and Table II does not match the overlays at 2 and 5 K (D-06). The V″ sign change above Tg (D-02) is a real observation but is not a sample capacitance or inductance.

**Literature.** Impedance measured with electrodes on SmB6 shows an inductive response at low T [C-010]; it is a different measurement.

**Alternatives.** Induced-current phase rotation with frequency (skin-effect or sheet-inductance) changes the sign of a quadrature signal without any new carrier species.

**Standard practice.** P-3: no transfer function from coil voltage to impedance.

**Strongest reading.** The authors can answer that the sign change of V″ is seen without any circuit (Fig. 3(a), SI Fig. 8). It is, and D-02 rates it Supported. It is not a narrower form of this claim: a sign change of a coil voltage does not identify a capacitive or an inductive element in the sample, and no calibration links the two. No crossover of circuit character is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 4, SI Table II, SI Fig. 10
- **Would settle it:** Derive the coil response for a complex sheet conductance and fit V′, V″ directly.
- **Summary:** The circuit's inductor has no visible effect above Tg and the voltages are not impedances.

### D-06: Circuit parameters against the plotted curves

**Claim (verbatim).** "It is observed that the data for 𝑇 < 𝑇𝑔 is modelled by a single type of equivalent R1 - R 2 -CPE- L model for the entire 𝜈 range." (SI X, p. 39; Fig. 10(a))

**Internal evidence.** The circuit's Z′ near these frequencies is about R1 + R2. Table II gives 100.4 Ω at 2 K and 95.3 Ω at 5 K; my evaluation spans 100.4–101.3 and 95.3–96.1 Ω. The plotted Z′ axes span 122.2–123.2 Ω and 112.5–113.5 Ω. At 13–22 K the two agree, and at 9 K they differ by about 1 Ω. Separately, the voltages plotted at 25–55 K are several times smaller than V″ in Fig. 3(a) and SI Fig. 8 at the same temperatures (45 K: −15 to 0 µV in Fig. 4(b), about 48 µV at low ν in Fig. 3(a)).

**Literature.** Not applicable.

**Alternatives.** Different runs or excitation levels, or mistaken table entries; none is stated.

**Standard practice.** P-11: parameters should reproduce the curves and data should be the same across figures.

**Strongest reading.** The paper calls the values representative because only shapes are matched (p. 6). That covers the scaling between V and Z, not a Z′ axis that the listed parameters cannot produce. Smooth curves can be drawn over the low-temperature data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Table II, Fig. 10(a), Fig. 4(b), Fig. 3(a)
- **Would settle it:** Release V′(ν), V″(ν) and the parameter files.
- **Summary:** Tabulated resistances miss the plotted Z′ by 17–22 Ω at 2 and 5 K.

### D-07: Phase sign change

**Check.** The sign change agrees with V″ in SI Fig. 8. The plotted magnitudes do not: Fig. 3 at 17 K gives |V″|/V′ ≈ 9, a phase of about 84° (1.46 rad), whereas Fig. 9 shows 1.4–2.1 "degrees"; read as radians, values up to 4.3 exceed the ±π/2 range of the stated arctan. The definition or axis needs correction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 9, Fig. 3
- **Would settle it:** Recompute φ from V′ and V″ and state units.
- **Summary:** The sign change holds; the phase values do not follow from V′ and V″.

### D-08: Localization correction as the origin of ν^0.5

**Claim (verbatim).** "introduces a 𝜈 1/2 correction to 𝜎(𝜈). This correction is consistent with 𝑉 ′ (𝜈) (∝ 𝜎(𝜈)) ~ 𝜈 ~0.5" (Discussion, p. 7)

**Internal evidence.** In σ = σD[1 − (Q/kFΛ)²][1 − Λ/Lν], with Λ = 1 nm and Lν = (D/2πν)^½ = 11 µm at 4 kHz, Λ/Lν ≈ 9×10⁻⁵. The frequency-dependent part changes σ by about 0.01%, whereas V′ changes severalfold over the measured band; it cannot make σ ∝ ν^0.5.

**Literature.** The form is a perturbative correction to Drude conductivity for disordered conductors [52, 53].

**Alternatives.** Electromagnetic screening (A-03).

**Standard practice.** P-11: compare the predicted size with the data.

**Strongest reading.** Such a correction may exist; it is far too small to matter.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Show the predicted and measured σ(ν) on one absolute scale.
- **Summary:** The correction is about 10⁻⁴, orders too small to give a ν^0.5 law.

### D-09: Diverging length below Tks

**Claim (verbatim).** "We identify a characteristic length scale, ℒ𝜈0 (𝑇), associated with the high-mobility phase, exhibiting an almost divergent trend below 𝑇𝑘𝑠" (Abstract, p. 1; Fig. 4(f))

**Internal evidence.** Fig. 4(f) has no point below about 13 K, and SI Fig. 7(b) and its text say no ν0 exists at 2, 5 and 9 K. So nothing is measured below Tks = 7 K. The authors could answer that ν0 has moved below the frequency window: the fit puts it near 1.6 kHz at 9 K, under the lowest plotted frequencies, so its absence does not refute a divergence. It also does not show one. The data rise from about 5 to 12 µm between 80 and 13 K; Tc = 5 ± 2 K is an extrapolation. Lν0 = (D/2πν0)^½ with D assumed constant is a re-expression of ν0^(-1/2). Below Tg, ν0 is a shallow |V″| minimum with no sign change and no V′ crossover, unlike its definition above Tg. The text also states the trend as below Tg (p. 7).

**Literature.** D rests on Λ ~ 1 nm and τ from a thin-film terahertz study [54], not on these crystals.

**Alternatives.** A smooth temperature dependence of sheet conductance moves the screening frequency; no diverging length is implied.

**Standard practice.** P-6: fit alternatives without divergence and report the fit range.

**Strongest reading.** ν0 falls on cooling from about 90 to 13 K (Fig. 4(f), SI Fig. 7(b)), so the length computed from it with fixed D rises from about 4.6 to 12 µm. That narrower statement is established; a trend that is almost divergent below 7 K is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(f), SI Fig. 7(b)
- **Would settle it:** Find a resolvable crossover below 7 K, or compare with non-divergent forms.
- **Summary:** The length grows on cooling to 13 K; divergence below 7 K is extrapolation only.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 2 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05, D-06
- Registry changes made in this phase: none
