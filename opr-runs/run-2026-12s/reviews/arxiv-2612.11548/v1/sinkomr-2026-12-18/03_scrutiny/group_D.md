# Phase 3: Group D (conclusions and significance)

### D-01: Quasi-static thermoelectric voltage amplification at 25 mK

**Claim (verbatim).** "We demonstrate quasi-static thermoelectric voltage amplification using an asymmetric aluminum-based superconducting tunnel junction at a bath temperature of 25 mK." (Abstract)

**Internal evidence.** The ingredients are shown: a heat-dependent current against the voltage (A-06, Fig. 6), an NDR region (B-01), and load-dependent gain of 7.7–11.4 dB at 25 mK that follows the circuit law (C-01, C-03), reproduced on a second device (C-08). "Quasi-static" is stated in the abstract and the acquisition is stepped (App. A4); the waveforms in Figs. 3, 4 and 8 are phase-folded samples of a static response. "Thermoelectric" rests on A-06 and A-07: heat input is needed (0 pW gives none), and the sign, bipolar form and size agree with the theory in [14] and with my BCS estimate at T2 ≈ 0.4 K, although the hot-electrode temperature is not measured.
**Literature.** The amplifier concept and the gain relation are those of [24] (C-001); the experiment realizes them at lower gain and with a non-zero bias.
**Alternatives.** Output inferred from current (B-03, Minor); non-thermal injection (A-07, Minor). Neither changes the demonstration that a gain greater than unity of the junction voltage with respect to the source voltage occurs when the heaters are on.
**Standard practice.** An amplification demonstration normally gives gain, linearity, noise and bandwidth. Here, gain and linearity at DC are given and the missing items are acknowledged on p. 5; the claim is limited to quasi-static operation.
**Strongest reading.** As written, which includes the qualifier "quasi-static", the claim is established.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1, 3, 5, 6
- **Summary:** Quasi-static gain at 25 mK, with heater-off control, on two devices; origin and calibration caveats are Minor elsewhere.

### D-02: First demonstration

**Claim (verbatim).** "To our knowledge, this is the first experimental demonstration of voltage amplification driven by bipolar superconducting thermoelectricity" (p. 2)

**Check.** The claim is hedged ("to our knowledge") and narrowly worded: amplification driven by the bipolar superconducting thermoelectric effect. The proposal for such an amplifier is the same group's [24] (C-001, a 2026 simulation paper); the paper's [10] (a thermally modulated SINIS transconductance amplifier) is a different mechanism. My search was limited to a few web queries and the arXiv records I opened; I found no earlier experimental demonstration of this specific mechanism, and I found older work on negative-resistance quasiparticle SIS amplifiers driven by a DC bias, which I did not open and which does not use a thermal bias. A priority claim cannot be established from the paper alone, and a negative search of this size does not establish it either.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Would settle it:** a systematic literature search (including the older SIS negative-resistance amplifier literature and thermoelectric tunnel-junction experiments).
- **Summary:** Narrow and hedged; I found no earlier experiment but the check was limited.

### D-03: "Establish ... a mechanism for direct voltage-to-voltage amplification at mixing-chamber temperatures"

**Claim (verbatim).** "These results establish bipolar superconducting thermoelectricity as a mechanism for direct voltage-to-voltage amplification at mixing-chamber temperatures." (Abstract; Conclusions)

**Internal evidence.** What is shown is quasi-static (stepped) gain of a one-port circuit: the "input" is a source voltage Vin behind a series resistance RL + Rseries (10–17 kΩ plus 0.70 kΩ) and the "output" is the voltage across the same junction terminals. The gain G = 1/(1 − x) is a negative-resistance voltage-divider gain (Eq. 1) and so depends on the source resistance relative to |rd| ≈ 19 kΩ. In the experiment the load and the heater-bias resistor are at room temperature ("both the external load and the heater-bias series resistor were at room temperature", p. 5). The output is reconstructed from the current (B-03). No frequency is stated, the output line is filtered at 3 Hz, and the paper states "The present measurements establish quasi-static amplification, and the electrical bandwidth and input-referred noise remain to be measured" (p. 5). The quoted 100 MHz cutoff is a model value for other parameters (D-05); for these 50 µm² devices my estimate is about 1–2 MHz (D-05). Power: the heaters dissipate ≈ 137 pW, but the room-temperature bias resistor carries 125 nA × 1 MΩ and dissipates ≈ 15.6 nW (calculation), 230 times the 68 pW quoted (D-04).
**Literature.** [24] lists the figures of merit expected of such an amplifier: gain, 1 dB compression, THD, input-referred noise, bandwidth and thermal load (C-001); gain and THD are measured here, the rest not (P-24).
**Alternatives.** The central ones are about scope, not artefacts: quasi-static versus dynamic; a one-port reflection-type gain versus a gain between isolated ports; a room-temperature load versus a cold one.
**Standard practice.** "Establishing" an amplifier mechanism normally includes at least a frequency-dependent gain and a noise measurement, since an amplifier with unknown noise and bandwidth can be neither compared with nor used in place of existing amplifiers; the paper says so itself on p. 5.
**Reply the authors could make.** The abstract says "quasi-static" two sentences earlier, Sec. I limits the target to "slowly varying signals", p. 5 states the limits, and the Conclusions only say the approach "suggests" and "could enable" mixing-chamber amplification; "mechanism" is shown by load-dependent gain that follows Eq. 1 on two devices. **Why it does not remove the finding.** The abstract's last sentence repeats "establish" without the qualifier, and Sec. I (p. 2) writes "establishing its viability for direct voltage-to-voltage amplification at mixing-chamber temperatures"; viability for an amplifier needs bandwidth, noise and a cold load, which p. 5 says are not measured, so the paper's headline wording goes beyond a limitation it states. The mechanism in the quasi-static sense stands (below).
**Strongest reading.** Heat-driven negative differential resistance of an asymmetric Al-based S/I/NS junction at 25–200 mK bath temperature yields quasi-static voltage gain up to about 11–15 dB for a source voltage in series with a room-temperature load; dynamic gain, noise, and operation with a cold load and a cold bias circuit are not demonstrated.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: p. 5 (bandwidth and noise remain to be measured, load and bias resistor at room temperature); Sec. I p. 2 ("establishing its viability"); App. A2 (filter DC–3 Hz); Eq. A2; C-001
- **Would settle it:** a measurement of gain versus frequency (to at least the MHz range) and of the output noise referred to the input, with the load and bias resistors at the mixing chamber.
- **Summary:** Quasi-static gain is established; "establish ... direct voltage-to-voltage amplification" is broader than DC data, no noise and a warm load support.

### D-04: Attractive for integration at the mixing chamber

**Claim (verbatim).** "make this approach particularly attractive for integrating voltage amplification directly at the mixing chamber." (p. 5; Conclusions)

**Internal evidence.** The paper's argument is "Operation at 25 mK, low local heating power, and compatibility with established superconducting fabrication techniques". The 68 pW is the estimated power reaching the hot electrode. The next sentences state that it "does not represent the total amplifier power consumption or the thermal budget of an integrated device" and that integration would need a heat budget "that includes dissipation in the local load and heater-bias circuitry". Calculation from the paper's numbers: the 1 MΩ resistor at IH = 125 nA dissipates IH² Rs = (125 × 10⁻⁹ A)² × 10⁶ Ω = 15.6 nW; the source supplies ≈ 15.8 nW in all. This is 230 times PH and 115 times Ptot, and it would have to sit at the mixing chamber (or be replaced by a cold current source whose consumption is not given). The load dissipation is negligible (IT² RL ≈ (1.3 nA)² × 12 kΩ ≈ 0.02 pW). [24]'s own thermal-load estimate is "~1 nW" (C-001), which is of the same order. The mixing-chamber cooling power at 25 mK is not given in the paper, so whether 16 nW is "low" is not established; nothing here shows that it is high.
**Literature.** [1] is cited for the cooling-power constraint and says that the mixing-chamber stage has a cooling power of around 100 µW at 100 mK (C-006, opened in Phase 7); the paper's 16 nW bias-circuit dissipation is far below that figure, but the cooling power at 25 mK is lower and not given.
**Alternatives.** Not applicable; this is an engineering prospect.
**Strongest reading.** The hot electrode needs about 70 pW; the total consumption of the present bias circuit is ≈ 16 nW; whether that is attractive for integration depends on a cooling power and a noise figure that are not given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5 (the limitation is stated in the same paragraph), p. 3 (IH ≃ 125 nA, Rs = 1 MΩ); calculation above
- **Would settle it:** the total dissipation of an integrated bias circuit and load, compared with the cooling power at 25 mK, and the input-referred noise.
- **Summary:** "Low local heating power" is 0.4 % of the ≈ 15.8 nW supplied (15.6 nW is in the bias resistor); the paper states the limit in the same paragraph.

### D-05: RC cutoff of about 100 MHz from [24]

**Internal evidence.** The paper gives the figure for "representative circuit parameters [24]" and does not give the capacitance of its own junctions. [24] assumes a 1 µm² junction with CT = 50 fF (specific capacitance 50 fF/µm²) and RL = 1.8 kΩ, and finds a −3 dB cutoff "around 180 MHz, set by the RC time constant of the junction" (C-001; `ref_24.md`). I reproduced that value with f = 1/(2π Req C), Req = [1/RL − 1/|rd|]⁻¹ = 18 kΩ (RL = 1.8 kΩ, |rd| = 2.0 kΩ from its 20 dB), C = 50 fF: 177 MHz. For these devices (A: ≈ 50 µm², from the paper) at the same specific capacitance (assumption, taken from [24]; not measured here), C ≈ 2.5 pF, and with the loads of Fig. 3 (RL,eff = 11.7–14.7 kΩ, |rd| = 19.2 kΩ, Req = 30–63 kΩ) the same formula gives f ≈ 2.1 to 1.0 MHz (calculation). The cutoff scales linearly with the assumed C; if the capacitance per area were 2 times smaller, the result would still be 2–4 MHz, about 25 to 50 times below 100 MHz. This is an order-of-magnitude estimate under the stated assumption. The paper says bandwidth "remain[s] to be measured", so no claim of 100 MHz for these devices is made explicitly.
**Strongest reading.** [24] gives a ≈ 180 MHz cutoff for a 1 µm² design; the paper's phrase is accurate as a citation, but "order 100 MHz" would not apply to the 50 µm² junctions without a smaller area or lower |rd|/RL.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, App. A1 (area ≈ 50 µm²); C-001
- **Would settle it:** the measured gain at MHz frequencies, or the measured junction capacitance.
- **Summary:** The figure is [24]'s for a 1 µm² junction; for the paper's 50 µm² devices, the same RC formula gives about 1–2 MHz.

### D-06: Cooling power limits amplifiers near millikelvin devices

**Check.** A background statement supported in the paper by [1] (a transistor-amplifier readout paper, C-006, opened in Phase 7: "since the mixing chamber stage has a cooling power of around 100 µW at 100 mK, the HBT circuits must operate with powers similar or less in order to avoid heating"). The statement is generic (power dissipation at the mixing chamber must stay within the cooling capacity); it is not a result of the paper.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-006
- **Summary:** Reasonable background; the cited source [1] states the same constraint for mixing-chamber amplifiers.

### D-07: Direct voltage amplification at the mixing chamber is largely unexplored

**Check.** Hedged ("largely"); the paper's own group's [24] is a 2026 proposal for this (C-001) and [10] is a related thermally modulated amplifier (C-007, opened in Phase 7 as its arXiv preprint: a numerical proposal for a quasiparticle-injection SINIS transconductance amplifier, not a bipolar-thermoelectric one). My limited search found no experimental work on the specific topic (see D-02). The statement is background.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Consistent with what I found, which was a limited search.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
