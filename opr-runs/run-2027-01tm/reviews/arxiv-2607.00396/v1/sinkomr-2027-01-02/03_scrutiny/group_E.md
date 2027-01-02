# Group E: Devices and sensing

### E-01: sensitivity 7028 ± 341 μΩ·cm/T

**Claim (verbatim).** "Microfabricated anomalous Hall devices using Fe-doped Co3Sn2S2 single-crystalline nanoflakes exhibit a high Hall sensitivity of 7028 ± 341 μΩ·cm/T" (Abstract)

**Internal evidence.** Fig. 4b,c: one Co2.98Fe0.02Sn2S2 device at 173.3 K, near its Curie temperature, at a working point on the steep part of Ryx(H). Fitting the inset's vector data near the purple point gives about 2000 to 2600 Ω/T, depending on the window; with 7.0×10⁻⁵ Ω·m/T this implies a thickness of about 27 to 35 nm, inside the stated 10 to 100 nm, so the number is plausible. The main text and captions give no thickness (P-16); Section S5 was not available. A second point about 0.4 Ω lower gives about 11,000 μΩ·cm/T, so the value depends strongly on bias. The steep region spans of order 1 mT. The plural "devices" is not matched by data: one device is shown.

**Literature.** Fe-Pt sensor films reach Hall slopes near 105 μΩ·cm/T at room temperature [C-009].

**Alternatives.** A large slope arises from a very small saturation field near TC, without a large Hall angle.

**Standard practice.** Temperature, bias field, linear range, thickness and temperature coefficient (benchmark [C-010]).

**Strongest reading.** One flake device at 173.3 K has a slope of about 7000 μΩ·cm/T at one bias point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b, 4c and captions
- **Would settle it:** slope versus bias, temperature and device, with thickness.
- **Summary:** One device at 173 K and one bias; the abstract omits both conditions.

### E-02: detectability 23.5 ± 1.7 nT/Hz^0.5

**Claim (verbatim).** "and a magnetic field detectability of 23.5 ± 1.7 nT/Hz0.5 at 1 Hz." (Abstract)

**Internal evidence.** Fig. 4b: the purple spectrum is about 23 nT/Hz^0.5 at 1 Hz, matching. Noise voltage implied with 1 mA and about 2000 Ω/T is about 47 nV/Hz^0.5, physically reasonable. The ± is said to combine repeated noise measurements and the slope fit; the number of repeats is not given (P-2, P-10). The spectra are of noise at a bias point; no applied small AC field test is shown that the device resolves such a signal. Temperature 173.3 K is in the caption, not the abstract.

**Literature.** The definition used matches [C-009].

**Alternatives.** Sensitivity used in the conversion may differ at the actual bias if the bias drifts on the steep curve; a temperature drift near TC changes the slope. Neither is tested (P-16).

**Standard practice.** Bias field, bandwidth, temperature stability and preferably a known test field.

**Strongest reading.** One device at 173.3 K has a noise floor equivalent to about 23 nT/Hz^0.5 at 1 Hz at one bias point.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b caption and inset; p. 8
- **Would settle it:** detectability versus temperature and bias on several devices, with a test field.
- **Summary:** Plausible value for one device and condition that the abstract does not state.

### E-03: competitive with current sensor materials

**Claim (verbatim).** "exhibiting a competitive advantage compared with the materials used in current anomalous Hall sensors (Fig. 4c)." (p. 6)

**Internal evidence.** Fig. 4c: 23.5 nT/Hz^0.5 is below the plotted values of about 59 to 7000.

**Literature.** The plotted Fe-Pt (237.5 [C-009]) and CoFeB (76 [C-011]) values match sources, which report room-temperature operation. An interlayer-coupled sensor reports 126 nT/Hz^0.5 [C-010]. A CoFeB/Ti/CoFeB anomalous Hall sensor published in October 2024 reports 4.6 nT/Hz^0.5 at 1 Hz at room temperature (abstract) [C-012], about five times better than this work, and is not in Fig. 4c.

**Alternatives.** Not applicable.

**Standard practice.** Compare at the same temperature and against the best reported values (P-17).

**Strongest reading.** The device has a lower 1 Hz noise floor than the sensors plotted, while operating at 173 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; C-012; C-009; C-011
- **Would settle it:** an updated comparison with operating temperature listed and the 2024 result included.
- **Summary:** A room-temperature sensor with about five times lower noise is omitted.

### E-04: large angle demonstrated to help sensing

**Claim (verbatim).** "Even near the Curie temperature of nanoflakes, the advantage of materials with large θA in magnetic field detection is demonstrated." (Fig. 4 caption)

**Internal evidence.** The anomalous Hall angle of the sensor is not reported. The sensor is x = 0.02, not the x = 0.059 and 0.094 flakes that reach 25° (Fig. 4a), and is at 173.3 K, about 2 K below TC. Estimate (my calculation): the inset half-swing of Ryx is about 4.8 Ω; with thickness ≈ 35 nm (E-01) ρAH ≈ 17 μΩ cm (11 to 25 for 23 to 53 nm). For ρxx = 150, 300 or 500 μΩ cm, tanθ ≈ 0.11, 0.055, 0.033; ρxx already reaches about 150 μΩ cm or more by 90 K (Figs. 3b, 3d). No sensor with a small angle is compared under the same conditions (P-6).

**Literature.** In Fe-doped bulk crystals with x = 0.025 the angle falls steeply on approaching TC [C-003, Fig. 2f]; the pristine anomalous Hall conductivity falls to about 150 Ω⁻¹cm⁻¹ at 175 K [C-007].

**Alternatives.** High slope from a small saturation field near TC; low noise from device size and material. Neither is tied to θ, and nothing separates them (P-7). The figure's own two points show noise, not slope, deciding detectability: the point with the higher sensitivity is 2.4 times worse.

**Standard practice.** Measure θ at the operating point and compare devices of different θ.

**Strongest reading.** A Co3Sn2S2-based device near TC is a sensitive field detector; no link to a large angle is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b inset, 4c, caption
- **Would settle it:** θ of the sensor at 173.3 K, and matched devices with different θ.
- **Summary:** The sensor's angle is not given and is likely small there.

### E-05: large angle raises signal-to-noise

**Claim (verbatim).** "a large θA can generate remarkable voltage change under the same conditions of longitudinal voltage, saturation field, and dimensional ratio of devices, which can intrinsically promote the signal-to-noise performance in key chips" (p. 6)

**Internal evidence.** At fixed drive voltage, saturation field and geometry, V_Hall = tanθ × V_x × W/L, so the signal is proportional to tanθ. That part holds. The signal-to-noise part depends on the noise, which also changes with ρxx and disorder; no measurement tests it, and Fig. 4c shows noise varying independently of slope.

**Literature.** [C-009] gives a similar argument with the condition of equal Johnson noise.

**Strongest reading.** A larger θ gives a larger signal per drive voltage; better SNR needs equal noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6; C-009
- **Would settle it:** noise measured for devices differing in θ.
- **Summary:** Signal follows; SNR needs a noise condition.

### E-06: antisymmetrization of transverse data

**Claim (verbatim).** "All the measurement results of longitudinal (transverse) were symmetrized (anti-symmetrized)." (p. 8)

**Internal evidence.** The sentence closes the "Transport measurements" subsection and refers to electrical transport. Nothing shown contradicts it. The Fig. 4b inset (about −2.8 Ω at −20 mT, +6.7 Ω at +20 mT, offset about +2 Ω) belongs to the separate sensing measurement, whose subsection states no antisymmetrization (P-5). A constant offset does not affect the slope used for sensing.

**Strongest reading.** The claim as written, for the transport data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 8; Fig. 4b inset
- **Summary:** Applies to transport data; the sensing loop is separate and carries a 2 Ω offset.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
