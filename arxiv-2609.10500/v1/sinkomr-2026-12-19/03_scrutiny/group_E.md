# Group E: Phonon bottleneck and "phonon engineering"

### E-01: Response time "quantitatively synchronized" with the phonon scattering lifetime

**Claim (verbatim).** "Furthermore, ultrafast pump-probe spectroscopy reveals that the macroscopic response time is quantitatively synchronized with the microscopic optical-to-acoustic phonon scattering lifetime governed by the intrinsic phonon bottleneck." (Abstract)

**Internal evidence.** The only evidence is Fig. 4a (ΔR/R decays at 5, 13 and 30 nm) and Fig. 4c (two sets of three lifetimes). Reading Fig. 4c (±1.5 ps): τPTE ≈ 29, 45, 70 ps and τph-ph ≈ 32, 45, 65 ps at 5, 13, 30 nm. Three observations: (1) the on-chip traces behind τPTE are not shown, and the thicknesses of the devices in Figs 1–3 are not given; (2) how τph-ph is obtained from the bi-exponential fits of Fig. 4a is not said (p. 12), and the τph-ph points have no error bars; (3) Fig. 4a itself runs the other way: the ΔR/R decay is slowest for 5 nm and fastest for 30 nm. The time to fall to 0.37 is ≈100 ps (5 nm), ≈55 ps (13 nm), ≈15 ps (30 nm) (±10 %), and at 150 ps the signals are ≈0.29, 0.14 and 0.03. Both the fast and the slow part of these decays shorten with thickness, whereas Fig. 4c shows τph-ph rising from 32 to 65 ps. None of the natural definitions of τph-ph rises with thickness: the 1/e time falls (see above), and a bi-exponential fit of digitised Fig. 4a traces (t > 3 ps, my reading, ±15 % on each time) gives a slow component of ≈170, ≈90 and ≈55 ps and a fast component of ≈20, ≈10 and ≈13 ps at 5, 13 and 30 nm; neither rises 32 → 45 → 65 ps. So the plotted τph-ph is not the decay time, nor either fit component, of the Fig. 4a traces as drawn; the paper does not say which quantity it is. Agreement within ≈5 ps for all three pairs, with no error bars on one series, is also tighter than two independent measurements by different techniques normally agree (P-23).

**Literature.** [26] (record only, unverified) is cited for the method; [25] resolves to a record with a different title (few-layer, not monolayer; C-010).

**Alternatives.** Thickness itself affects both quantities (channel resistance, absorption, thermal contact to the substrate and the electrode, defect density); with three thicknesses any two monotonic quantities correlate. A third variable (R·C, heat sinking) is not excluded.

**Standard practice.** A prediction made before the comparison, a defined extraction, error bars on both, more than three points, and a test where thickness is held fixed (P-13, P-19, P-23).

**Strongest reading.** Two sets of three lifetimes, both rising with thickness from ≈30 to ≈65–70 ps, are plotted in agreement; the τph-ph set is not derivable from the decays shown in Fig. 4a.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a versus Fig. 4c, p. 10; p. 12 (fits described only as bi-exponential)
- **Would settle it:** the on-chip traces for each thickness, the ΔR/R fit parameters and the definition of τph-ph, with error bars on both series.
- **Summary:** the τph-ph values rise with thickness although the ΔR/R decays in Fig. 4a fall faster with thickness; three points and no derivation.

### E-02: τextraction tracks τph-ph point by point

**Check.** As plotted in Fig. 4c the two series differ by ≈3, 0 and 5 ps at 5, 13 and 30 nm; the τPTE error bars are ≈±5 ps (5 nm), ±2.5 ps (13 nm), ±6 ps (30 nm). The text cites a non-existent Fig. 4d. The provenance problems of E-01 apply: no raw traces for τPTE, undefined τph-ph, opposite trend in Fig. 4a. N = 3 devices of unstated identity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** the traces and the fit definitions.
- **Summary:** as plotted the two series agree within ≈5 ps at three thicknesses, but τph-ph is not derivable from Fig. 4a.

### E-03: ΔR/R decay is the optical-to-acoustic phonon scattering lifetime

**Check.** Fig. 4a is a pump (400 nm) and probe (680 nm) differential reflectance at the A-exciton resonance, fitted with two exponentials (p. 12). A reflectance change at an exciton resonance reports carrier and exciton populations (state filling, screening, band renormalization) and their recombination and cooling; it is not a direct measure of the optical-phonon population or of its decay, and nothing in the paper separates the two (no Raman, no phonon-specific probe, no fluence dependence). Which exponential is "τph-ph" and why is not stated. The excitation differs from the electrical experiment (3.1 eV vs 1.82 eV; fluences not given). This reasoning rests on general knowledge of the technique and on [26], which was not opened (C-016, unverified).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Would settle it:** a phonon-specific measurement (time-resolved Raman or phonon-population probe) on the same flakes, or an excitation-matched comparison.
- **Summary:** a reflectance decay at an exciton resonance is assigned to a phonon decay time with no phonon-specific evidence.

### E-04: The bottleneck is the rate-limiting step

**Claim (verbatim).** "This quantitative synchronization demonstrates that the dissipation rate of the hot-phonon bottleneck constitutes the rate-limiting step for interfacial charge extraction (τextraction ≈ τph-ph)." (p. 9)

**Internal evidence.** Rests on Fig. 4c alone, which fails as evidence (E-01 to E-03). Even if the two series were independent and equal, a correlation of three points across thickness would not show causation: no experiment changes the phonon lifetime at fixed thickness and sees the extraction time follow. Rate-limiting step is a statement about mechanism, which D-01 does not establish.

**Literature.** [23] and [24] (records only, unverified) are theory of anharmonic decay and hot phonons; neither is opened.

**Alternatives.** A common thickness dependence of electrical and thermal properties (see E-01).

**Standard practice.** An intervention that alters the phonon lifetime (temperature, isotope, strain) with the electrical decay measured on the same device (P-8, P-13).

**Strongest reading.** None beyond E-02's narrow, unverified plot.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c, p. 9–10
- **Would settle it:** the electrical decay versus a controlled change of the phonon lifetime at fixed thickness.
- **Summary:** a three-point correlation of undefined provenance is read as showing a rate-limiting step.

### E-05: A ≈1.0 THz acoustic–optical gap [5,6]

**Check.** [5] (opened) shows a gap in monolayer MoS2: from its Fig. 3 (±1 meV) the acoustic branches top out at ≈28.7 meV (≈6.9 THz) and the lowest optical branches start at ≈34.8 meV (≈8.4 THz), a gap ≈6 meV ≈1.5 THz (±0.3 THz), versus the quoted "~1.0 THz". The text of [6] gives no value. The cited "Fig. 4a" is the ΔR/R panel, not a dispersion; no dispersion is in the paper. The gap exists; the number is ≈50 % off, and the figure reference is wrong.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Summary:** [5] shows a gap of ≈1.5 THz in monolayer MoS2, not ≈1.0 THz, and the paper's figure reference is wrong.

### E-06: The gap "severely impedes" Klemens decay

**Claim (verbatim).** "This energy gap severely impedes the Klemens decay channel, wherein zone-center optical phonons decay anharmonically into pairs of lower-frequency acoustic modes [23]." (p. 9)

**Internal evidence.** Asserted; no dispersion, phase-space or decay-rate calculation. The kinematic condition for this channel is that the optical frequency not exceed twice the acoustic maximum, not the existence of a gap between the branches. From [5] Fig. 3 (monolayer MoS2): zone-centre optical modes E2g and A1g at 48 and 50 meV; the acoustic maximum ≈28.7 meV, so 2×28.7 ≈ 57 meV exceeds 50 meV and the channel is energetically open (±2 meV on the sum). Whether it is slow depends on the anharmonic coupling and phase space, which the paper does not compute. The flake thicknesses (5–30 nm) are not monolayers.

**Literature.** [23] was not opened (C-013, unverified); [5] (C-001) provides the dispersion.

**Alternatives.** Other decay channels (Ridley, optical to optical plus acoustic) and carrier-phonon coupling set the lifetime.

**Standard practice.** A computed decay rate for the relevant mode (P-30).

**Strongest reading.** MoS2 has a ≈1.5 THz gap between acoustic and optical branches (E-05); that this slows optical-phonon decay is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9 (no calculation); C-001
- **Would settle it:** a computed or measured optical-phonon lifetime for MoS2 (and MoSe2).
- **Summary:** a gap alone does not close the Klemens channel; [5]'s dispersion leaves it energetically open and no rate is computed.

### E-07: A pronounced hot-phonon bottleneck is triggered

**Check.** No phonon population, carrier density or carrier temperature is measured. A hot-phonon bottleneck requires an optical-phonon population well above equilibrium, which depends on excitation density, not given. The pulse energy (12.5 pJ; peak fluence ≈2 mJ/cm² by my estimate, uncertain by 2–3×) suggests high density, so a bottleneck is possible, but its effect would be to slow carrier cooling, and how that sets the extraction time is argued, not shown. The sentence cites [25] (record mismatch: few-layer MoS2, C-010), [24] (record mismatch, C-011) and [27] (not opened).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Summary:** asserted; no phonon, density or temperature data; the density that would trigger a bottleneck is not stated.

### E-08: MoSe2/Ag's 14.2 ps follows from a weaker bottleneck

**Claim (verbatim).** "With accelerated cooling, the hot-carrier extraction lifetime in the MoSe2/Ag device is compressed to 14.2 ps, correspondingly expanding the intrinsic 3-dB bandwidth to 7.5 GHz." (p. 9)

**Internal evidence.** One MoSe2/Ag device (apparently) against one MoS2/Au device. They differ in the contact metal (Ag versus Ni/Au), flake thickness (not given), geometry and resistance (not given), and the MoSe2 trace has a faster rise but noisy decay. No MoSe2 pump–probe, phonon or gap data are shown; [5,6] concern MoS2 only (C-001, C-002); [28], the only support for faster MoSe2 cooling, could not be located (C-009). The bandwidth is not "correspondingly" expanded (B-03: ratio 1.7 against a lifetime ratio of 3.4).

**Alternatives.** Contact metal and R·C; thickness; defect density; Ag/MoSe2 interface. None excluded.

**Standard practice.** Several devices per material with matched geometry and contacts (P-20, P-8).

**Strongest reading.** A MoSe2/Ag device decays faster (≈14 ps) than a MoS2/Au device (≈48 ps); the cause is unidentified.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b,c; C-001; C-009
- **Would settle it:** MoSe2 and MoS2 devices with the same contact metal and thickness, with MoSe2 pump–probe.
- **Summary:** the faster decay is observed in one device pair; the phonon attribution rests on no MoSe2 data and an unlocatable reference.

### E-09: "Phonon engineering" as a paradigm

**Claim (verbatim).** "Our findings establish phonon engineering as a viable paradigm to tailor non-equilibrium optoelectronic dynamics, offering a blueprint for zero-bias, ultrafast, self-powered devices." (Abstract)

**Internal evidence.** The paper contains no device whose phonon spectrum was deliberately changed with a predicted, then observed, change in speed. The evidence is Fig. 4c (three thicknesses of one material; E-01) and Fig. 1 (two materials with different contacts; E-08). "Self-powered devices" is not supported by any responsivity, dark current or noise data (F-04). The headline depends on E-01, E-04 and E-08.

**Literature.** [24] (record mismatch) is cited; no source is cited for engineering speed via phonons.

**Alternatives.** The correlations arise from thickness and contact differences.

**Standard practice.** An intervention on the phonon system with a predicted effect on speed (P-12, P-14).

**Strongest reading.** The paper suggests that phonon properties might be one of several controls of the response; this is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-04, E-08
- **Basis:** paper: Fig. 1, Fig. 4c, p. 9–10, p. 11
- **Would settle it:** a controlled change in phonon properties with the electrical speed measured on the same devices.
- **Summary:** no phonon-spectrum intervention and a non-derivable correlation; a design paradigm is not established.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 6 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04
- Registry changes made in this phase: none
