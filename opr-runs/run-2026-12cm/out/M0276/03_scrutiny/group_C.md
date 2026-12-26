# Group C: Damping and wave attenuation

### C-01: Damping bandwidth, 12 decades

**Claim (verbatim).** "Its loss factor, tan δ, remains above 0.5 from 101 to 1013 Hz" (Abstract; Results, p. 11; Fig. 3a)

**Internal evidence.** Read from Fig. 3a (±0.05 in tan δ, ±0.2 decade): tan δ ≈ 0.47 at 10 Hz, crosses 0.5 near 20 Hz; the last data point is near 10^12.6 Hz. These end-point gaps are small (0.3 and 0.4 decade) and would alone be a minor overstatement. Fig. 3b agrees on the crossing but carries the CL-HEN curve to about 10^14.7 Hz, two decades past Fig. 3a. DMA covered only 0.01–100 Hz, so everything above 100 Hz is shifted data.

Derivation: if E* ∝ (iω)^n locally, then E* = |E*|(cos nπ/2 + i sin nπ/2), so tan δ = tan(nπ/2) with n = dlnE'/dlnω. From Fig. 3a, E' rises from about 10^4.9 MPa at 10^10.7 Hz to 10^5.15 MPa at 10^12.5 Hz: n ≈ 0.13, predicted tan δ ≈ 0.2; plotted tan δ is 1.7–2.0. Between 10^7 and 10^9 Hz, n ≈ 0.47 predicts about 0.9 against a plotted 2.2–2.7. A tolerance of 0.05 on n moves the first prediction only over about 0.13–0.29. Using |E*| (Booij–Thoone form) gives the same result (n ≈ 0.09). The −50 and −40 °C stretches are single isothermal sweeps, so shifting cannot cause the mismatch.

**Literature.** Loss factor above 0.5 over about ten decades by the same TTS route has been reported [C-005]; no outside source is needed for the failure here.

**Alternatives.** Ice formation below the brine freezing point, vertical shifts not applied, instrument compliance or a clamping artefact in tension DMA, or a mis-scaled modulus axis could each produce this; none is excluded.

**Standard practice.** TTS needs thermorheological simplicity and no phase change (P-6, P-7); the result should satisfy Kramers–Kronig (P-8).

**Strongest reading.** Measured tan δ exceeds 0.5 over part of the shifted range at sub-ambient temperatures; at the 20 °C reference it is mostly below 0.5 in the directly measured window.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Fig. 3b; Methods, DMA
- **Would settle it:** Publish raw E', E'' at every temperature with shift factors, DSC to −50 °C, and a van Gurp–Palmen and Kramers–Kronig check of the master curve.
- **Summary:** The paper's loss factor is inconsistent with its own modulus slopes at high reduced frequency; the plotted range (about 20 Hz to 10^12.6 Hz) is also slightly narrower than stated.

### C-02: Peak tan δ above 3

**Claim (verbatim).** "reaches a maximum value exceeding 3" (Abstract; Results, p. 11; Fig. 3a)

**Internal evidence.** The maximum (about 3.3 near 10^6 Hz) lies in the −20 °C segment. Within that segment E' rises with n ≈ 0.65, which by tan δ ≈ tan(nπ/2) gives about 1.6, roughly half the plotted 3–3.3. The approximation is rougher near a sharp peak, hence Medium confidence.

**Literature.** Peaks of about 2.2 are reported for a recent damping gel [C-004].

**Alternatives.** Partial freezing of the CaCl2 solution (recollection: a solution of this strength freezes well above −50 °C) or slip in the grips at low temperature.

**Standard practice.** A tan δ this large in a solid gel needs a direct check by a second method (P-9).

**Strongest reading.** The instrument reported tan δ above 3 for one temperature segment.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a
- **Would settle it:** Raw temperature sweeps at 1 Hz with DSC on the same specimen.
- **Summary:** The peak of about 3.3 comes from −20 °C data whose own modulus slope implies a far smaller loss factor, and no independent measurement supports it.

### C-03: WLF shift factors

**Check.** No main-text figure or constant allows this to be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Results, p. 11
- **Would settle it:** Supply shift factors, fitted C1, C2 and reference temperature.
- **Summary:** The shift-factor plot and constants are not supplied, and the reference temperature is not stated.

### C-04: Master curve as a material property

**Claim (verbatim).** "Dynamic mechanical data of CL-HEN collected at different temperatures were shifted to a common reference temperature using time–temperature superposition (TTS) 40 , yielding master curves as a function of reduced frequency" (Results, p. 11; Fig. 3a)

**Internal evidence.** Fig. 3a has E' ≈ 1.5×10^5 MPa and E'' ≈ 2.5×10^5 MPa at the top: 150–250 GPa, of the order of steel. At 0.01–0.1 Hz it shows E' ≈ 7–10 MPa, while Fig. 2a (strain rate 0.1 s⁻¹) has a stress of only about 0.3 MPa at stretch 2, a small-strain slope (Figs. 2a, 2e) of about 0.3–0.4 MPa: a gap of about 20- to 30-fold, more than the difference between small-amplitude and tensile testing would suggest. A unit slip (kPa for MPa) would repair the top end and worsen the low end.

**Literature.** Not needed.

**Alternatives.** Axis mislabelling, specimen geometry entered wrongly in the DMA software, or ice at low temperature.

**Standard practice.** Check the low-frequency modulus against quasi-static tests (P-8).

**Strongest reading.** Frequency sweeps at several temperatures were shifted into a smooth curve; its magnitudes cannot be taken as measured properties.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Fig. 2a
- **Would settle it:** Raw data, DSC, and a direct high-frequency measurement (torsional resonator or ultrasonics) compared with the curve.
- **Summary:** The curve shows moduli of about 100–250 GPa for a water-containing gel and, at low rates, moduli tens of times the tensile test's.

### C-05: Comparison with other damping materials

**Claim (verbatim).** "CL-HEN exhibited both a higher peak tan δ and a broader damping bandwidth 1,13,43–45" (Results, p. 12; Fig. 3b)

**Internal evidence.** From Fig. 3a, CL-HEN is above 0.5 from about 10^1.3 to 10^12.6 Hz: about 11.3 decades. In Fig. 3b it is drawn to 10^14.7 Hz (about 13 decades), two decades past Fig. 3a; APFG there is at or above 0.5 from about 10^-4 to 10^7.7 Hz.

**Literature.** Its source gives the highly damping range of APFG as 10^-4 to 10^7 Hz, 11 decades [C-004].

**Alternatives.** The stated 12 decades would exceed APFG by about one; a clear margin depends on the Fig. 3b extension, which Fig. 3a does not show.

**Standard practice.** Comparisons need equal thresholds and reference temperatures (P-9).

**Strongest reading.** The plotted peak is higher than the compared peaks, subject to C-02; a clearly broader bandwidth is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-004
- **Would settle it:** Compare bandwidth at one threshold and one reference temperature from tabulated data.
- **Summary:** Fig. 3a gives about 11 decades above 0.5, close to a compared gel's 11 to 12; a wider margin rests on a curve extension Fig. 3a does not show.

### C-06: Ultrasonic heating

**Claim (verbatim).** "The accumulated heat energy in CL-HEN increased throughout excitation, reached approximately 290 J within 15 s and substantially surpassed the corresponding values for the commercial silicone and rubber dampers." (Results, p. 12; Fig. 3c)

**Internal evidence.** 290 J in 15 s is 19 W into the specimen. No mass, heat capacity, temperature field average or transducer power is given.

**Literature.** Not needed.

**Alternatives.** Better acoustic coupling of a wet gel than of dry elastomers, or different mass, would change the comparison.

**Standard practice.** Calorimetry needs mass, heat capacity and loss correction (P-13).

**Strongest reading.** Under this setup CL-HEN heats more than the two commercial samples.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Methods, Ultrasonic excitation
- **Would settle it:** State specimen masses, heat capacities, transducer electrical power and the heat equation used.
- **Summary:** Stronger heating of CL-HEN is shown, but the joule values cannot be reproduced and coupling to each material is not controlled.

### C-07: Ball-drop vibration

**Check.** Read peaks of about 200 (silicone) and 45 m/s² (rubber) against a few m/s² for CL-HEN. The elastomers' grades and the number of drops are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e
- **Summary:** The traces in Fig. 3e agree with these ratios for the tested samples; one trace each and unspecified commercial grades limit generality.

### C-08: Rebound energy absorption

**Claim (verbatim).** "The apparent energy absorption fractions, estimated from the drop and rebound heights, were 32%, 69% and 99% for PAAm, SEN and CL-HEN, respectively" (Results, p. 13; Fig. 3f,g)

**Internal evidence.** In Fig. 3f the PAAm specimen is a wide disc while SEN and CL-HEN are small thin pieces. 1 − h/h0 at h0 = 20 cm gives 99% for a rebound of about 2 mm.

**Literature.** Not needed.

**Alternatives.** Geometry, thickness and surface adhesion affect rebound.

**Standard practice.** Controls of equal geometry (P-3).

**Strongest reading.** CL-HEN returns very little rebound energy in this test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; Methods
- **Would settle it:** Repeat with equal specimen geometry, include HEN, and describe the PAAm control.
- **Summary:** Little rebound from CL-HEN is seen, but the PAAm control is visibly a different, wider specimen, its recipe is not given, and HEN is omitted.

### C-09: Ultrasonic attenuation coefficients

**Claim (verbatim).** "The acoustic attenuation coefficients increased with frequency, reaching approximately 1.8, 2.2 and 3.4 Np mm⁻1 at 1, 2.5 and 5 MHz, respectively" (Results, p. 13; Fig. 3h,i; Eq. (2))

**Internal evidence.** From Fig. 3h the amplitudes are about 3.5 V and 0.12 V: ln(3.5/0.116) = 3.4 per mm, consistent with the quoted 96.7% reduction. Methods record both specimens under identical excitation and acquisition conditions, so gain cancels in the ratio. Derivation: 3.4 Np/mm × 4 mm = 118 dB absorption, which needs high drive and receive gain (neither stated) to leave 3.5 V. One thickness pair, no uncertainty.

**Literature.** Not needed.

**Alternatives.** The 5 mm specimen coupled badly (air gap) or differed in composition; a two-point method cannot detect this.

**Standard practice.** Insertion-loss measurements use a reference path and several thicknesses (P-15).

**Strongest reading.** Far less signal passed the 5 mm specimen than the 4 mm one at 5 MHz; the absolute coefficients rest on that single pair.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 3h; Methods, Acoustic attenuation
- **Would settle it:** Give drive voltage and receive gain, a water reference, three or more thicknesses, and repeat specimens.
- **Summary:** The 4/5 mm ratio gives 3.4 Np/mm, but it rests on one thickness pair without uncertainty, and the implied 118 dB loss needs a gain the paper does not state.

### C-10: Comparison with polyurea attenuation

**Check.** The source [C-008] has no open copy that was found; the paper quotes no number from it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Results, p. 13
- **Would settle it:** Quote the polyurea values, frequency and temperature in the text.
- **Summary:** No polyurea value is given and the cited article could not be opened.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04, C-09
- Registry changes made in this phase: none
