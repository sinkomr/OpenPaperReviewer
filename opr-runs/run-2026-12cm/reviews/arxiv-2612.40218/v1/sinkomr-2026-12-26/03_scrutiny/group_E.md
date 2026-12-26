# Group E: Low-voltage circuits

### E-01: Highest gain in the 'subthreshold region'

**Claim (verbatim).** "the subthreshold region yields the highest intrinsic gain while maintaining minimal power consumption ... (Fig. 3A-C)" (p. 5)

**Internal evidence.** The maps show gm/gd rising toward small |VGS| and large |VDS|. But the bias called subthreshold is not subthreshold in the usual sense. In the Fig. 3D inset (VDS −3 V) the current changes only from ≈30 to ≈58 nA/µm between VGS −0.2 and −0.5 V, i.e. about 1 V per decade. From Fig. 3E at VGS −0.3 V: I_D ≈ 36 nA/µm × 15 µm = 0.54 µA and gm ≈ 2.5 µS, so gm/I_D ≈ 4.6 V⁻¹, equivalent to SS ≈ ln10/4.6 = 500 mV/dec, against ≈34 V⁻¹ expected at 67 mV/dec. (I_D is read at VDS −3 V and gm at −2 V; the curves are saturated there.)

**Literature.** None needed.

**Alternatives.** A parallel leakage path (metallic CNTs, ungated current) would give a flat floor of tens of nA/µm with large ro; a shifted threshold would put these biases above threshold.

**Standard practice.** Show the transfer curve of this device and mark the bias points. (P-4, P-6)

**Strongest reading.** Intrinsic gain is highest at low current in this device; that it is the steep subthreshold regime of Fig. 2F is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3D, Fig. 3E, Fig. 2F
- **Would settle it:** The transfer curve of the 15/10 µm device with gm/I_D at the marked points.
- **Summary:** gm/I_D at the 'subthreshold' bias is about one seventh of that expected from the quoted SS.

### E-02: Intrinsic gain above 1,000

**Check.** Fig. 3E gives 1/gd ≈6×10⁸ Ω × gm ≈2.5×10⁻⁶ S ≈1500 at VDS −2 V, VGS −0.3 V, consistent with the colour scale of Fig. 3C and the point in Fig. 3F. One 10 µm device; gd is small and its noise is not discussed. (P-2)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3E, F
- **Summary:** Recomputed from Fig. 3E.

### E-03: Several orders above stretchable devices

**Check.** Fig. 3F plots a stretchable organic device at ≈300 and this work at ≈1500: a factor of 5. Only the single CNT point (≈1.7) is three orders lower. Flexible points reach 10⁴–3×10⁴; no rigid point is plotted. (P-6)

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3F
- **Would settle it:** The values and sources of every point in Fig. 3F.
- **Summary:** The figure shows a factor of about 5 over the best stretchable point.

### E-04: CLM and DIBL limit output resistance

**Check.** No DIBL value (Vt shift with VDS), no length dependence of gd and no single-gate comparison is given. The assignment in Fig. 3D is a label. (P-3)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3D, E
- **Would settle it:** DIBL in mV/V for single- and dual-gate devices and gd versus Lch.
- **Summary:** Neither mechanism is measured.

### E-05: 200 mV inverters with gain above 60

**Claim (verbatim).** "the inverters operate reliably at supply voltages down to 200 mV, with voltage gains > 60 and sufficient noise margin (Fig. 3G)" (p. 5; p. 2)

**Internal evidence.** Fig. 3H shows this work's gain at VDD 0.2 V as ≈23 (±3), at 0.3 V ≈55, and above 60 only from 0.4 V. Fig. 3G does show a full-swing 0.2 V transfer curve with NM_L 0.29 VDD and NM_H 0.51 VDD, and the slope of its steep section, measured on a 1200 dpi render, is only about 25–40 V/V. The VSS rail voltage of the pseudo-CMOS inverter is not given.

**Literature.** None needed.

**Alternatives.** A different device or larger |VSS| could give higher gain; not stated.

**Standard practice.** State VSS and give gain from the same curve. (P-6, P-12)

**Strongest reading.** An inverter switches at VDD 0.2 V with positive margins and a gain of about 23.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3H, Fig. 3G
- **Would settle it:** The derivative of the Fig. 3G curve and the VSS used.
- **Summary:** Fig. 3H gives a gain of about 23 at 0.2 V.

### E-06: 110 mV logic

**Claim (verbatim).** "These advances enable 110-mV picowatt-level logics ... the supply voltage can be further reduced to 110 mV while still maintaining positive noise margins, representing a recordlow among flexible and stretchable inverters" (Abstract; p. 5)

**Internal evidence.** No transfer curve, gain or noise margin at 110 mV appears; the lowest point in Figs. 3G, H is 200 mV. VSS, which supplies the pseudo-CMOS load, is not given, so 'supply voltage' counts only VDD.

**Literature.** A search found no flexible inverter claimed below 100 mV, and no basis to test the record.

**Alternatives.** If |VSS| is much larger than VDD the total supply is not 110 mV.

**Standard practice.** The curve at 110 mV with all rail voltages (P-12). (P-5, P-12)

**Strongest reading.** Inverter operation at VDD 200 mV (VSS unstated) is shown; 110 mV and picowatt power are not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3G, H
- **Would settle it:** The 110 mV transfer curve with VSS and noise margins.
- **Summary:** Inverter operation is shown at 200 mV; nothing is shown at 110 mV or for power.

### E-07: Picowatt static and dynamic power

**Claim (verbatim).** "Static and dynamic power consumption are reduced to 5.2 pW and 164.8 pW, respectively, again orders of magnitude below prior stretchable inverters and competitive with the best flexible ICs." (p. 5)

**Internal evidence.** No current trace, VDD, VSS, frequency, load or method is given. The bias at which gain is analysed draws ≈0.54 µA at |VDS| 2 V (≈1 µW) per transistor, so the picowatt figures must refer to a very different operating point.

**Literature.** None needed.

**Alternatives.** Power excluding the VSS rail, or computed from CV²f, would give small numbers; neither is stated.

**Standard practice.** Measured rail currents at stated voltages and frequency. (P-12)

**Strongest reading.** No power value is established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Rail currents for VDD and VSS with frequency and load.
- **Summary:** Power values appear without data or conditions.

### E-08: Inverters stable under strain

**Check.** No strained-inverter curve, strain value or count appears. (P-13)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** Inverter curves at stated strains in both directions.
- **Summary:** No strained-circuit data are shown.

### E-09: Inverter and transistor yield

**Claim (verbatim).** "a fabrication yield of 93% for 56 inverters at 300 mV, corresponding to a transistor yield above 98% out of 224 transistors (Fig. 3I)" (p. 5)

**Internal evidence.** 93 % of 56 is 52 working, 4 failed. The pass criterion is not stated and Fig. 3I appears to show a bar at every site. Transistors were evidently not tested singly: 4 failed inverters mean at least 4 and at most 16 bad transistors of 224, i.e. a yield between 92.9 % and 98.2 %. 'Above 98 %' is the upper end, not a floor.

**Literature.** None needed.

**Alternatives.** Failures could be interconnect faults.

**Standard practice.** Criterion and site map. (P-7)

**Strongest reading.** Inverter yield about 93 % by an unstated criterion; transistor yield between 93 % and 98 %.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5
- **Would settle it:** The pass criterion and a transistor-level test.
- **Summary:** The transistor figure does not follow from the inverter count.

### E-10: Footprint nine times smaller

**Check.** No image of the 3,600 µm² inverter is shown. [15]'s abstract gives 100,000 transistors/cm² including interconnects [C-001], about 4,000 µm² for four transistors at that density, which makes a factor of nine worth checking; [15]'s own inverter size could not be read. (P-6)

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6; C-001
- **Would settle it:** Layouts and footprints of both inverters.
- **Summary:** Neither inverter's size can be checked.

### E-11: Oscillation at 0.3 V

**Check.** Fig. 3K shows a periodic signal with period ≈1.1 ms at VDD 300 mV. Its amplitude is only ≈7 mV peak to peak; probe loading is not discussed. The oscillation itself is shown. (P-12)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3K
- **Summary:** A periodic output at the quoted frequency is shown.

### E-12: Lowest-voltage flexible or stretchable RO

**Check.** A web search found no flexible or stretchable RO below 0.3 V, but it was not exhaustive and the cited works were not read. Fig. 3N does not plot the 0.3 V point. (P-5)

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 6, Fig. 3N
- **Would settle it:** A table of minimum VDD for the cited and other ROs.
- **Summary:** Priority could not be checked.

### E-13: Robust switching at 0.3 V

**Check.** The only 0.3 V circuit trace has a swing of ≈7 mV, about 2 % of VDD (Fig. 3K); at 4 V it is ≈37 mV, under 1 % (Fig. 3L). Attenuation by the measurement chain could explain this but is not stated. No on/off ratio or noise margin at 0.3 V is given for the RO. (P-12)

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3K, L
- **Would settle it:** Probe impedance and the internal swing through a buffered output.
- **Summary:** The shown output swing does not demonstrate robust switching.

### E-14: Stage switching frequency up to 26 MHz

**Claim (verbatim).** "the ROs achieved stage-delay frequencies exceeding 13.56 MHz at 4 V ... ring oscillators with 26.3-MHz switching frequencies" (p. 6; Abstract; Fig. 3L–N)

**Internal evidence.** Fig. 3L: f_o = 1.84 MHz and 'switching frequency' 18.4 MHz = 10 f_o, consistent with 2N f_o for five stages (Fig. 3J appears to show five stages and an output buffer; the text does not state the number). At 7 V the spectrum peaks at 2.6 MHz (Fig. 3M), giving ≈26 MHz, matching the abstract's 26.3 MHz. The body never states 26.3 MHz or that it needs 7 V.

**Literature.** 'Stage-switching frequency' is also used by [15] [C-001].

**Alternatives.** Not applicable.

**Standard practice.** State N, VDD and the definition. (P-6, P-12)

**Strongest reading.** Inverse stage delay of about 18 MHz at 4 V and 26 MHz at 7 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3L–N
- **Summary:** Follows from the oscillation frequencies for five stages.

### E-15: ROs meet RFID requirements

**Claim (verbatim).** "meeting the operational threshold for RFID communication ... ring oscillators with 26.3-MHz switching frequencies meeting RFID requirements" (p. 2; Abstract; Fig. 3N caption)

**Internal evidence.** The 26.3 MHz is 1/(stage delay), i.e. 2N times the oscillation frequency. The highest frequency any shown circuit produces is 2.6 MHz (Fig. 3M), below the 13.56 MHz carrier. No circuit is clocked by, divides or processes a 13.56 MHz signal, and no rectifier, demodulator or tag function is shown. The stage delays quoted need VDD of 4–7 V (≈54 ns at 4 V, ≈38 ns at 7 V) with an unstated VSS. The paper does define its threshold as a stage-switching frequency above 13.56 MHz (p. 2, p. 6), and that is met.

**Literature.** 13.56 MHz operation in stretchable devices has been shown with diodes [C-003].

**Alternatives.** A short stage delay is necessary but not sufficient for carrier-frequency logic, which also needs margin over the delay at realistic fan-out and load.

**Standard practice.** Demonstrate a circuit function at the carrier frequency. (P-5)

**Strongest reading.** At VDD of 4 V and above the inverter stage delay (≈38–54 ns) is shorter than the 13.56 MHz period (≈74 ns). That necessary condition for HF RFID logic is shown; operation at the carrier, or any RFID function, is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3L, M, N
- **Would settle it:** A frequency divider or demodulator driven at 13.56 MHz at stated power.
- **Summary:** Inverse stage delay exceeds 13.56 MHz, but no circuit operates at the carrier or performs an RFID function.

### E-16: On par with flexible ROs

**Check.** Fig. 3N shows flexible ROs at ≈3×10⁻¹⁰ s stage delay and several at 5×10⁻⁹ to 3×10⁻⁸ s, against ≈4×10⁻⁸ s here at 7 V: the best flexible ones are about 100 times faster. Only some flexible points are comparable or slower. The legend numbers [29]–[37] are also offset by one from the reference list. (P-6)

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3N
- **Would settle it:** A table of stage delay and VDD with correct reference numbers.
- **Summary:** The paper's figure shows flexible ROs about 100 times faster.

### E-17: Inverter limitations overcome

**Check.** Fig. 3H shows gain and VDD far better than the plotted stretchable inverters even with the corrected values (≈23 at 0.2 V; ≈370 at 0.7 V against ≤50 at 2–5 V). The footprint part is not checkable (E-10). Gain and voltage stand. (P-5)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3H
- **Summary:** The gain and voltage advance is clear in Fig. 3H.

## Group E summary

- Verdicts: 4 Supported, 3 Partially Supported, 5 Unsupported, 3 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-01, E-07, E-15
- Registry changes made in this phase: none
