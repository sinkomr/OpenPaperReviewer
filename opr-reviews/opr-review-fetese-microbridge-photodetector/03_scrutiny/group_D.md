# Group D: Power dependence and the threshold interpretation

Passages re-read: p. 7–8; Fig. 4 (110 dpi); p. 8–9 diversion fractions; references [45], [59] and the single-photon test in [14].

### D-01: Half the pulses respond at 50 nW, nearly all at 170 nW

**Check.** Fig. 4a (50 nW) shows a dense noise band to ≈±15 mV with sparse spikes to 20–30 mV; Fig. 4b (170 nW) shows a regular comb of spikes to ≈40–55 mV. A 100 µs window holds 250 laser periods, too many to count by eye in the figure, but the visual contrast matches the description. The ≈0.48 switching probability at 50 nW (D-07) agrees with "about half".

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-02: Mean amplitude 18 → 53 mV from 50 to 170 nW

**Check.** Fig. 4c shows mean amplitudes from ≈18 mV at ≈50 nW to ≈53 mV at ≈170 nW above a shaded 14.5 mV noise floor, with a saturating-exponential fit. At low power the mean is over pulses above the noise floor only, so it is biased upward; this makes the true growth larger, not smaller. Amplitudes are after an uncalibrated two-stage chain (P-41), so only ratios are meaningful.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-03: In a single-photon nanowire detector the amplitude is independent of absorbed power

**Claim (verbatim).** "In a single-photon nanowire detector, the photoresponse amplitude is set by the bias current and the load impedance and is independent of absorbed power once the detection threshold is exceeded (45, 59)" (p. 7–8)

**Internal evidence.** Not applicable (literature claim).

**Literature.** [C-003] (opened in full) derives Vpulse ≈ (Ibias − Iret) × 50 Ω × Gsig in the limit Rn ≫ 50 Ω and finds that it describes all its devices. [C-012] (WSi microwires, opened in full) shows single-photon detection in µm-wide wires but does not itself state amplitude independence in the passages read. The statement is correct for conventional SNSPDs, with the condition Rn ≫ Rload that [C-003] states.

**Alternatives.** Not applicable.

**Strongest reading.** As written, for detectors whose hotspot resistance greatly exceeds the load. The condition matters for D-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-003

### D-04: The device is an energy-threshold switch rather than a single-photon detector

**Claim (verbatim).** "Power-dependent switching statistics show that, in its present geometry, the device is an energy-threshold switch rather than a single-photon detector." (Abstract)

**Internal evidence.** Two arguments are offered. (a) Switching needs many photons: ≈1.1 × 10^4 absorbed photons per pulse give a per-pulse probability of only ≈0.48 at 10.1 K and 0.9 Ic (Fig. 4d, D-05). (b) The amplitude keeps growing with power (Fig. 4c, D-02), unlike an SNSPD (D-03).

Argument (a) shows the device is not an efficient single-photon detector, but on its own it does not distinguish a threshold from a weak single-photon response. If each absorbed photon triggered with probability η, p = 1 − exp(−ηN): p = 0.48 at N = 1.1 × 10^4 gives η ≈ 6 × 10⁻⁵, and at 170 nW (N ≈ 3.7 × 10^4) the same η gives p ≈ 0.89, which also matches "nearly every laser pulse". Since 0.48 is stated to be a lower bound (D-07), η could be higher still.

Argument (b) depends on the condition in D-03, Rs ≫ Rload. Here the readout loop includes Rc ≈ 0.4 kΩ, so by the paper's own fraction Rs/(Rs + Rc + Rload) (p. 8) the diverted current, and hence the amplitude, depends on the size of the resistive region: 48% for one square, 89% for the whole bridge, and less for a region smaller than a square. Larger optical pulses making larger resistive regions would raise the amplitude even if the switch were seeded by single photons. So the amplitude growth is expected in this circuit under either picture.

**Literature.** The standard test, which [C-005] calls "a standard test for single-photon-detector candidates", is the count rate versus attenuated incident power: a slope α ≈ 1 on a log–log plot indicates single-photon response, α > 1 a multi-photon threshold. Multi-photon detection at low bias is a known SNSPD regime [C-008]. This test is not reported (P-53).

**Alternatives.** (1) A low-efficiency single-photon (or few-photon) response; not excluded. (2) A true energy threshold; consistent with the data but not demonstrated. Absorbed photon numbers rest on SI S1 (D-05).

**Standard practice.** Switching probability versus mean photon number over at least a decade of attenuation at fixed bias, fitted for the photon-number order (P-53, P-23).

**Strongest reading.** At 10.1 K and 0.9 Ic the device needs pulses of order 10^4 absorbed photons (per the SI estimate) to switch with ≈50% probability, so it is not a practical single-photon detector; whether its response has an energy threshold or a very small single-photon probability is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Fig. 4d; p. 8 (diversion fraction); C-003; C-005
- **Would settle it:** switching probability versus mean absorbed photon number on a log–log plot over 1–2 decades of attenuation at fixed bias and temperature.

### D-05: ≈1.1 × 10^4 photons (≈4.3 fJ) absorbed per pulse at 50 nW

**Claim (verbatim).** "(≈1.1 × 104 photons, or ≈4.3 fJ, absorbed per pulse; Supporting Information, section S1)" (p. 8)

**Internal evidence.** Internally consistent: 4.3 fJ / (2.33 eV × 1.602 × 10⁻¹⁹ J/eV) = 1.15 × 10^4. The incident number is 50 nW / 2.5 MHz = 20 fJ = 5.4 × 10^4 photons (consistent with the stated 1.6 × 10^5 at 150 nW), so the absorbed fraction implied is ≈21% of the light incident on the cryostat. For a 1 µm × 8 µm bridge this requires a spot of a few µm and a high absorptance, neither of which is given in the main text (P-21, P-30). The derivation is in SI S1, not supplied.

**Strongest reading.** The arithmetic is consistent; the absorbed number cannot be checked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, p. 8; SI S1 not supplied
- **Would settle it:** spot size, power calibration at the sample plane and absorptance of the hBN/Fe(Te,Se)/SiO2 stack (SI S1).

### D-06: Switching rate vs bias

**Check.** Fig. 4d: near zero from ≈6 to 7.5 µA, 0.19 Mcps at ≈8.2 µA, rising to ≈1.15–1.2 Mcps from ≈10.6 to 11.3 µA. With Ic(10.1 K) ≈ 11.8 µA from the Fig. 1f fit, 11 µA is ≈0.93 Ic, consistent with "≈0.9 Ic". The description matches.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-07: Plateau ≈1.2 × 10^6 s⁻¹ = per-pulse probability ≈0.48, a lower bound

**Check.** 1.2 × 10^6 / 2.5 × 10^6 = 0.48 (agrees). It is a lower bound for the stated reason, provided no ringing-induced double triggers inflate the count (P-31); with a plateau below the repetition rate and a trigger above the noise, double counting is unlikely to dominate. Supported as a statement about counted events.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-05 (E-07)
- Registry changes made in this phase: none
