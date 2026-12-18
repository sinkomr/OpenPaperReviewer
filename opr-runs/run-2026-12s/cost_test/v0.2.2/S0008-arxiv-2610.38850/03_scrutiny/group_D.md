# Group D: Nonlinear transverse response in Co2MnGa (Fig. 4, SI Sec. 3)

Values read off Fig. 4 and SI Figs 4–5 come from panels rendered at 350 dpi or more. Fig. 4 amplitudes: ±15 nV. SI Fig. 5 percentages: ±0.1 %.

### D-01: large anomalous Nernst response in Co2MnGa [25]

**Check.** Ref. 25 (full text, C-002) reports S^A_yx of about 6.0 µV/K at room temperature in Co2MnGa single crystals, "approximately seven times larger than any anomalous Nernst thermopower value ever reported for a conventional ferromagnet". The source is bulk crystals; this paper measures a 30 nm sputtered film. As a statement about the material the citation supports it; whether the film behaves alike is an assumption, and the paper does not use it as a quantity.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the cited work reports a large ANE in Co2MnGa (bulk).

### D-02: near-quadratic current scaling, exponents close to two

**Check.** Fig. 4 M1 and A1: Im V_xy^2ω is about +640 nV (+1 T) and −690 nV (−1 T) at 1 mA, and the fitted slopes are +636.55 and −686.97 nV/mA² (the two agree with the plotted values and differ from each other by 8 %). A1 gives p = 2.03 ± 0.06 (20 K) and 1.98 ± 0.03 (300 K); SI p. 8 gives p = 2.034 ± 0.056 at 20 K, consistent. The two exponents are within about 1 s.d. of 2. The range is described three ways: caption "0.1–1 mA", A1 "0.5–1 mA, independent test", SI "0.5–1 mA" (Q-10), which does not change the exponents, since they agree between SI and A1. The fits include an offset b (A1). A 10-point sweep is plotted for 300 K only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the exponents and slopes agree between figure and SI; the current range is labelled inconsistently.

### D-03: the field-odd component also follows I²

**Check.** A1 states that |Im V_odd| scales as I^p over 0.5 to 1 mA with the same p at 20 and 300 K. The paper says this "does not identify its origin", which is correct: Joule heating and an electronic second-order response both give I² (the benchmark C-004 uses the I² law to show a second-order response, not its origin).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the I² law is shown and its limited meaning is stated.

### D-04: the imaginary component varies strongly and reverses sign

**Check.** Fig. 4 M2: Im V_xy^2ω at +1 T runs from about −330 nV (20 K) through zero near 30 K to about +520 nV (80 K), with the −1 T data a mirror image; A2 gives V_odd = −284.7 nV at 20 K and +666.5 nV at 300 K. The sign reversal is visible in the +1 T data alone. M2 carries the note "−1 T drift check: NONPASS", and the text refers to "stationarity issues in earlier negative-field measurements" (Q-11); the reversal is present in both polarities, so it does not rest on the failed check alone. "Varies strongly" is an understatement of a change of sign.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the sign reversal is visible in the +1 T data; the −1 T drift check failed.

### D-05: evidence against the simplest transport-scaling picture

**Claim (verbatim).** "QUANTA therefore treats the temperature dependence as evidence against the simplest transport-scaling picture, but not as sufficient for a unique microscopic assignment." (pp. 6–7)

**Internal evidence.** The test is Im V^2ω normalized by (Re V_xx^ω)². Re V_xx changes by 3.28 % (A4: "R span 3.28%"; M4 reads 164.2 to 169.2 mV, ±0.3, i.e. 3.0 ± 0.3 %), so its square changes by about 6 to 7 %, while Im V changes sign (M2), so no fixed coefficient fits: this follows from the plotted M2 and M4 directly (calculation). The normalized quantity is not plotted. The caution about the phase decomposition is in the text: a temperature-dependent phase shift can move one component through zero. The quadrature (imaginary) component dominates the signal here. A response with a thermal lag would appear there, and so would a phase offset of the reference, so the decomposition does not separate the origins (P-11). The −1 T drift check fails (D-04).

**Literature.** Ref. 25 (C-002) supports a large ANE in Co2MnGa; it says nothing about Joule-heated films.

**Alternatives.** A phase rotation of the lock-in reference, thermal lag of a Joule-heating response, or a temperature-dependent electronic coefficient. The paper concedes that these are open.

**Standard practice.** The fixed-coefficient test would be shown for the complex magnitude as well as for Im (P-9, P-11). The claim is hedged and no unique assignment is made.

**Strongest reading.** Im V_odd^2ω does not scale with (Re V_xx)² with a temperature-independent coefficient between 20 and 300 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 M2, M4, A4
- **Summary:** a fixed-coefficient V_xx² scaling is excluded by M2 and M4; no origin is assigned.

### D-06: the frequency spectra do not collapse

**Claim (verbatim).** "after normalization at a common reference frequency, the spectra do not collapse onto a single curve. Instead, their shapes change substantially with temperature." (p. 7)

**Internal evidence.** Fig. 4 D3 (±1 T, I = 1 mA): at 3555 Hz the ratio to f0 is about +50 % (26 K), −14 % (40 K), +18 % (20 K), +5 % (80 K) and −1 % (300 K); A3 quotes +50 % and −14 %. No error bars are plotted. The two largest deviations are at 26 and 40 K, on either side of the zero crossing near 30 K (M2). If the plotted amplitude is that of the imaginary component, the normalizing value at f0 is small near that crossing and the ratio is sensitive to small phase or offset shifts; the figure label is "|V_odd(f)|/|V_odd(f0)|" and does not say which component is meant (Q-12). The other three temperatures stay within 20 %. The paper itself writes that transfer and history limits remain (A3).

**Literature.** None needed.

**Alternatives.** Phase rotation, drift between frequency steps, and the normalization instability named above.

**Standard practice.** Differences between spectra are judged against their uncertainty (P-3, P-23). None is given.

**Strongest reading.** The spectra at 26 and 40 K differ from the others by 14 to 50 % at the highest frequency; whether this exceeds the measurement uncertainty, or is an artifact of normalizing near a zero crossing, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 D3 and A3, M2
- **Would settle it:** D3 with error bars, for both components and the complex magnitude.
- **Summary:** shape changes are plotted, but without uncertainty and strongest next to a zero crossing.

### D-07: this rules out a fixed-shape frequency response

**Claim (verbatim).** "This rules out a simple picture in which temperature merely rescales a fixed frequency response, while remaining consistent with either multiple contributions or a single process with temperature-dependent dynamics." (p. 7)

**Internal evidence.** The inference stands on D-06. The statement is hedged on the other side ("consistent with either"). Its weak point is that D-06 has no uncertainties and the largest effects sit at the zero crossing.

**Literature.** None needed.

**Alternatives.** As D-06.

**Standard practice.** An exclusion is made against an uncertainty (P-3, P-11).

**Strongest reading.** Shape changes of 14 to 50 % at 26 and 40 K argue against a fixed shape if they exceed the noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-06
- **Basis:** paper: Fig. 4 D3
- **Summary:** "rules out" is stronger than an uncertainty-free plot allows.

### D-08: the conductance-basis fit is ill-conditioned

**Check.** Recomputed: for g = G/⟨G⟩ spanning 1 ± 0.0164 (a 3.28 % span) at 15 equally spaced points, the basis [1, g, g²] has condition number about 4.7×10^4 (calculation, numpy), against the reported "about 48,000" in A4. M4 gives a span of about 3.0 to 3.3 % (±0.2), consistent with 3.28 %. SI Fig. 4f gives R of about 165 to 172 Ω, consistent with M4's 164 to 169 mV at 1 mA. The statement follows from the numbers.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** the span and condition number reproduce.

### D-09: both electronic and thermoelectric origins remain plausible

**Claim (verbatim).** "…retains both electronic and thermoelectric origins as plausible, leaving the microscopic attribution inconclusive." (p. 7)

**Internal evidence.** Q1 (I², D-02/D-03), Q2 (sign reversal, D-04/D-05), Q3 (spectral shapes, D-06/D-07) and Q4 (D-08) each leave both origins open, and the caption says so. An order-of-magnitude check shows why the size alone cannot decide. Assumptions (stated, not from the paper): S = 6 µV/K (bulk, C-002); film thickness 30 nm (p. 10); Hall-bar width w = 10 µm (the paper does not give it). For a Nernst voltage V = S ΔT_z w / t, the observed 0.64 µV needs ΔT_z = V t / (S w) = (0.64×10^-6 × 30×10^-9) / (6×10^-6 × 10^-5) = 3×10^-4 K across the film. The Joule power at 1 mA RMS is about 165 µW (165 Ω × (1 mA)²). Over an assumed 5×10^-10 m² the heat flux is about 3×10^5 W/m², and across the film at κ ≈ 10 W/(m K) it gives about 1 mK (an assumed conductivity). The estimate supports the paper's conclusion in size: a millikelvin-scale gradient is sufficient. Sensitivity: each factor of three in w, κ or the area changes ΔT_z by the same factor; the conclusion survives a factor of 3 either way. This is a calculation under stated assumptions, not a measurement.

**Literature.** C-002 (ANE size), C-004 (the I² and 2ω criteria for a second-order response).

**Alternatives.** The paper names both origins and also the phase issue; it does not name the substrate heat path or a contact-resistance (rectifying) contribution.

**Standard practice.** A conclusion that the attribution is open is the right one for this dataset (P-8, P-14).

**Strongest reading.** The conclusion as written: the attribution is inconclusive.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 caption and Q1–Q4, SI p. 8–9; C-002
- **Summary:** each test leaves both origins open, and a size estimate agrees.

### D-10: each step rules out progressively simpler explanations

**Claim (verbatim).** "Each step rules out progressively simpler explanations, while the remaining evidence is still insufficient to distinguish uniquely between electronic and thermal origins." (p. 7)

**Internal evidence.** The paper's own account of the four steps: Q1 "does not identify its origin"; Q2 is "evidence against the simplest transport-scaling picture" (D-05); Q3 "rules out a simple picture" of fixed shape (D-07); Q4 "cannot reliably separate the candidate contributions". So Q2 and Q3 exclude something and Q1 and Q4 exclude nothing.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** Two of four steps (Q2, Q3) exclude a simple picture; Q1 and Q4 are neutral.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6–7, Fig. 4 caption (Q1, Q4)
- **Summary:** "each step" overstates; the paper's own Q1 and Q4 rule out nothing.

### D-11: the field-sweep protocol was revised from 85 points to 25 × 6

**Check.** SI Fig. 4b shows the 300 K sweep with about 85 points per branch, and c to e show the revised 25 points × 6 repeats at 100, 20 and 2 K, at 100 nA and 0.01 T/s. The statement is borne out. The coarsening is real: the nominal field spacing goes from 18 T/84 ≈ 0.21 T to 18 T/24 = 0.75 T, with only 2 to 4 points across the switching near zero field in c to e (Q-18). The paper does not assess whether the revised protocol improved information; the claim does not say it did.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the revision is shown; its benefit is not assessed.

### D-12: the reference resistor reproduces the shift on the 20 µA range

**Check.** SI Fig. 5b: sample, 20 µA range, about +4.2 ± 0.3 % at 200 nA; c: reference resistor, same range, about +4.1 %; d: resistor on the 2 µA range, about −0.6 %, inside the ±1 % margin; e: sample on the 2 µA range, about −0.7 ± 0.25 % (top lock-in). So the shift is a property of the source range and wiring, not the sample, as the SI says (the origin is not established). Standard practice, a reference resistor in place of the sample, was followed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the resistor shows the same 4 % shift on the same source range.

### D-13: 200 nA was not qualified

**Claim (verbatim).** "The resulting evidence supported retaining 100 nA excitation, whereas 200 nA was not qualified for subsequent measurements." (SI p. 10)

**Internal evidence.** In SI Fig. 5e (2 µA range, sample restored) the 200 nA point is about −0.7 ± 0.25 % (top lock-in) and −0.35 ± 0.7 % (bottom), both inside the shaded ±1 % margin; SI Fig. 5d (resistor) is −0.6 %. By the margin the figure displays, 200 nA appears to pass on the 2 µA range. The decision that it was "not qualified" rests on a criterion that is not stated (Q-13); the paper says the diagnostic did not establish the origin.

**Literature.** None needed.

**Alternatives.** A second criterion on the return point or on the uncertainty could be what was used.

**Standard practice.** A rejection criterion is stated with the data (P-22).

**Strongest reading.** 100 nA was retained, and 200 nA was not adopted; the criterion for rejecting it is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI Fig. 5e
- **Would settle it:** the rule applied, with the 200 nA values and their uncertainties.
- **Summary:** 200 nA lies inside the displayed ±1 % margin on the 2 µA range.

### D-14: adapts protocols, investigates via reference measurements, examines signals without assuming origin (Co2MnGa)

**Claim (verbatim).** "In magnetic topological material Co2 MnGa, it adapts field-sweep protocols, investigates unexpected responses through reference measurements and examines nonlinear Hall signals without assuming their microscopic origin." (p. 2)

**Internal evidence.** Adapts protocols: SI Fig. 4 (D-11). Reference measurements: SI Fig. 5 (D-12), with a human operator doing the exchange. Nonlinear signals without assuming origin: Fig. 4 (D-09). The "nonlinear Hall" label in the section title ("Investigating the nonlinear Hall response") names an origin the conclusion declines to assign; the claim's own wording ("without assuming") covers that. One device, one campaign. The reference test was proposed by the agent, a routine step.

**Literature.** C-002 (ANE), C-004 (the quadratic I–V and 2ω criteria only).

**Alternatives.** A person could have proposed the same steps.

**Standard practice.** Q1 to Q4 (current exponent, temperature, frequency, conductance scaling) follow a sensible order of checks for a second-harmonic signal; C-004 supports only the I² and 2ω criteria and a temperature dependence (it works at zero field, with no field-parity or frequency sweeps), so the rest of the order is the reviewer's judgement; a Joule-heating estimate was not given (P-27), which is added here under D-09.

**Strongest reading.** The claim as written: each of the three activities is documented in the SI or Fig. 4 for one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: SI Figs 4–5, Fig. 4
- **Summary:** the three activities are documented for one device, with human steps marked.

### D-15: identifies the additional controls needed

**Claim (verbatim).** "QUANTA therefore carries this uncertainty into its final conclusion and identifies the additional controls needed for a more definitive assignment." (p. 7)

**Internal evidence.** The main text does not list the controls. Fig. 4 A4 notes "Other checks: thermal subtraction not validated"; SI p. 8–9 says the campaign motivated "matched-field, frequency and return controls", which were done. The needed future controls (for example a heater or a different geometry) are not named.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Controls named by the agent would be listed (P-6, P-8).

**Strongest reading.** The conclusion carries the uncertainty; the controls are not listed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 4 A4
- **Would settle it:** the agent's list of additional controls from the final report.
- **Summary:** the controls are asserted and not listed.

## Group D summary

- Verdicts: 10 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-09, D-14 (E-01)
- Registry changes made in this phase: none
