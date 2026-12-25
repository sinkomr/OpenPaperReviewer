# Phase 3: Group E, Leakage and polarization

### E-01: Bilayer leaks more

**Claim (verbatim).** "The leakage current for the single layer of BFO is lesser compared to the bilayer of LCO/BFO."

**Internal evidence.** Fig. S3a: about 30 times more current in the bilayer at ±4 V. The axis reads amperes, up to ≈0.9 A at 4 V, which is several watts into a thin-film pad and not credible as written; electrode area is not given. The curves also show current at zero bias (P-13).

**Literature.** No source.

**Alternatives.** Unit or compliance error; different electrode areas or shorted pads.

**Standard practice.** Current density with electrode area, several devices (P-7).

**Strongest reading.** The bilayer device measured passes much more current than the BFO device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3a
- **Would settle it:** Current densities with units checked, on several pads.
- **Summary:** The ratio is shown; the absolute units are implausible.

### E-02: Leakage from Fe heterovalency

**Claim (verbatim).** "The higher leakage current in the bilayer arises due to hetero-valency of Fe ions, which causes the electronic instability in BFO layer"

**Internal evidence.** Asserted. No measurement links the leakage to Fe valence.

**Literature.** Cited works [S4-S6] were not read.

**Alternatives.** Conduction through or injection from LCO, a different top interface (Au on LCO against Au on BFO), pinholes, oxygen vacancies.

**Standard practice.** Leakage mechanism analysis and device statistics (P-6).

**Strongest reading.** The bilayer is leakier.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 25
- **Would settle it:** Temperature- and thickness-dependent I-V with several electrodes.
- **Summary:** The cause is asserted without a test, and the polarization argument uses it.

### E-03: Remanent polarization values

**Claim (verbatim).** "The remnant polarization values for BFO and LCO/BFO films are recorded as 48.0 and 31.5 μC/cm2 respectively."

**Internal evidence.** Fig. S3b: the loops are rounded and, for BFO, the charge falls between about 5 V and the maximum voltage, the signature of a large conduction contribution. The methods state PUND but no PUND result is shown. Maximum voltages differ (±11 V and ±10 V). The bilayer reads about 30 µC/cm² at zero volts in the figure. One device each (P-7, P-17).

**Literature.** Lossy samples can give closed charge-voltage loops that look like ferroelectric hysteresis [C-003].

**Alternatives.** Leakage inflating or distorting both values; series voltage drop on LCO.

**Standard practice.** Saturated loops and PUND switched charge (P-17).

**Strongest reading.** The apparent remanent charge in a 100 Hz loop is smaller for the bilayer.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S3b
- **Would settle it:** PUND switched polarization versus voltage and pulse width.
- **Summary:** The numbers are loop readings from leaky devices, not established remanent polarizations.

### E-04: BFO polarization unchanged on cooling

**Claim (verbatim).** "the electrical polarisation remains unaffected for single layer film of BFO"

**Internal evidence.** Fig. S3d: the negative remanence is similar at 30 and 300 K (≈ −45 and −48), the positive one differs (≈ 40 against 48), and the apparent coercive voltage falls from about 7 to 5.5 V on cooling, opposite to the usual behaviour of switching.

**Literature.** Siemons et al. address the strain-temperature phases of BFO films; the abstract does not settle this point [C-011].

**Alternatives.** Leakage-dominated loops whose shape changes with temperature.

**Standard practice.** PUND at both temperatures (P-17).

**Strongest reading.** The loop height is similar at both temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3d; C-011
- **Would settle it:** PUND at 30 and 300 K.
- **Summary:** Roughly similar, with visible differences the text does not mention.

### E-05: Bias-enhanced transfer lowers polarization

**Claim (verbatim).** "when we apply an electric biasing across the bilayer ... Fe2+ concentration enhances in BFO layer ... This results in the decrement in the value of remnant polarisation of the bilayer sample measured at temperature 30 K"

**Internal evidence.** The 30 K datum (Fig. S3c, Pr = 18.8 µC/cm²) is an ordinary 100 Hz P-V loop on a device with no static bias history reported. The HAXPES bias states were measured on a separate occasion at 20 K. Nothing connects the two: no P-E after a bias, no valence measurement during the loop (P-5, P-6). The authors could reply that the loop itself applies bias; it sweeps both polarities at 100 Hz, does so at 300 K too, and no valence was measured in it. The supplement infers that leakage increases on cooling from the lower Pr, without an I-V at 30 K.

**Literature.** The paper cites [35-37] in the passage for strain and spin state; they were not read and do not replace a measurement under bias.

**Alternatives.** More voltage dropped across a more resistive LCO at low temperature; incomplete switching at ±10 V; changed leakage contribution to the loop. None is excluded.

**Standard practice.** P-E and I-V versus temperature and bias history with controls (P-17).

**Strongest reading.** The bilayer's apparent loop is smaller at 30 K than at 300 K.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Fig. S3c, pp. 15-16, 26
- **Would settle it:** PUND before and after a dc bias at 20-30 K, with I-V and a BFO control.
- **Summary:** A temperature change in a loop is attributed to a bias effect that was not applied or measured in that experiment.

## Group E summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-05
- Registry changes made in this phase: none
