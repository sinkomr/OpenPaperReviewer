# Group G: Comparisons, generality and significance

### G-01: Metrics surpass most reported MoS2 FETs on SiO2 or STO

**Claim (verbatim).** "device metrics that surpass most reported MoS₂ FETs on SiO₂ or STO, including a room-temperature subthreshold swing of 641 mV/dec and a field-effect mobility approaching 50 cm²/V · s" (p. 12)

**Internal evidence.** No table or list of devices is given; the only comparison is the p. 7 assertion with refs 44-46 and 53-55 (B-07, B-10). The paper's own SiO2 device has SS of 4.255 V/dec (SI-2d), so 641 mV/dec is better than that, in line with the larger capacitance (45-135 nm SiO2 equivalent). The 50 cm2/Vs depends on Cg (B-09; 17 cm2/Vs with the simulated Cg).

**Literature.** For multilayer MoS2 on SiO2 the opened full text gives 30-60 cm2/Vs (C-001); for MoS2 gated through a transferred SrTiO3 dielectric the SS is 66 mV/dec (C-004), a tenth of 641; a ferroelectric-polymer top gate reaches 11.7 mV/dec (C-003); monolayer MoS2 with HfO2 reaches at least 200 cm2/Vs (C-005).

**Alternatives.** A lower SS than that of 300 nm SiO2 back gates follows from capacitance alone.

**Strongest reading.** The narrower statement established is that the room-temperature SS is lower than for typical 300 nm SiO2 back-gated MoS2 devices; the mobility is typical of multilayer MoS2 on SiO2; neither surpasses the STO-dielectric device of the paper's own ref 62.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-10
- **Basis:** paper: p. 7, p. 12, SI-2d; C-001, C-004
- **Would settle it:** a table of SS, mobility and gate capacitance for the devices compared, normalised to equal capacitance.
- **Summary:** Mobility is typical of SiO2 devices and the SS is ten times that of an STO-dielectric MoS2 FET the paper cites; only a narrower statement against SiO2 back gates holds.

### G-02: Rivals or exceeds ultrahigh-k and ferroelectric top gates

**Claim (verbatim).** "electrostatic control and switching performance that rival or exceed devices built with ultrahigh-κ or ferroelectric top gates" (p. 12)

**Internal evidence.** No such device is measured or tabulated in the paper. The paper reports SS of 641 mV/dec at 300 K and 135 mV/dec at 20 K, an on/off ratio of about 500 and a gate swing of several volts (Fig. 2c, 3b, 3d). Refs 61 and 62, which the paper cites for these approaches (p. 11), give the opposite.

**Literature.** MoS2 FETs with a ferroelectric polymer top gate reach 11.7 mV/decade at room temperature (C-003, abstract); MoS2 with a transferred STO ultrahigh-k top dielectric gives 66 mV/dec and an on/off ratio of 1e8 at 1 V (C-004, abstract). Their SS values are 10 to 55 times lower than 641 mV/dec, and the on/off ratio of 1e8 compares with about 500 here (Fig. 2c).

**Alternatives.** None that would make 641 mV/dec comparable; the 20 K value of 135 mV/dec is still above 66 mV/dec at room temperature.

**Standard practice.** A benchmark table at equal supply voltage (P-24).

**Strongest reading.** None: the metrics shown are inferior to those of the devices named in the claim.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** none
- **Basis:** paper: p. 12, Fig. 2c, Fig. 3d; C-003, C-004
- **Would settle it:** none needed for the contradiction.
- **Summary:** The paper's own refs 61 and 62 report SS of 11.7 and 66 mV/dec, against 641 mV/dec here.

### G-03: A reproducible fingerprint, independently validated by simulation

**Claim (verbatim).** "a direct, reproducible fingerprint of the STO dielectric anomaly, independently validated through temperature-dependent capacitance simulations" (p. 12)

**Internal evidence.** (i) Reproducibility: the temperature-dependent lateral-gate data are from one device (Fig. 3); Devices 2 and 3 are shown at room temperature only (SI-1), and need 10-30 V on the lateral gates (up to 14 V and 30 V against 1.5-2.5 V for Device 1); the back-gate curves of SI-4 turn round near 110-120 K, not 70 K, and it is not stated whether they are from the same device. (ii) Validation: the simulation uses the Barrett permittivity as input and returns a capacitance proportional to it; its agreement with an analytic capacitance of the same permittivity (D-09) does not test the interpretation, and no simulated Vth or transfer curve is compared with the measurement. (iii) The turnaround is a 0.35 V effect (D-04).

**Alternatives.** As in D-06.

**Strongest reading.** The narrower statement established is that one device shows a Vth maximum near 60 K, and the calculated capacitance rises with the permittivity; reproducibility and independent validation are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Fig. 3, SI-1, SI-4, SI-3
- **Would settle it:** temperature-dependent data on several devices with simulated transfer curves compared with measurement.
- **Summary:** One device, a back-gate turnaround at a different temperature, and a simulation that shares its input with the calculation it "validates".

### G-04: Reliable operation from room temperature to the cryogenic regime

**Claim (verbatim).** "operate reliably from room temperature down to the cryogenic regime" (p. 12)

**Internal evidence.** One device works as a transistor from 300 to 20 K (Fig. 3b), but with a mobility falling to 3 cm2/Vs at 40 K (E-05), Schottky-like I-V below 60 K (Fig. 3a), a current at VLG = +2 V falling by about 250 times, traces that roll over at 20-30 K, and no repeated cool-downs, hysteresis or stability data. The lowest temperature is 20 K (the text says 10 K).

**Standing of the sentence.** The sentence is hedged ("offers a potential route to high-performance, interface-preserving MoS₂ field-effect transistors that operate reliably from room temperature down to the cryogenic regime", p. 12), the device does conduct and is gated at every temperature to 20 K (Fig. 3b), and the mobility loss is stated by the paper itself (p. 11, Fig. 3e) and is judged in E-05. What is missing, repeat cool-downs and a second device, is a caveat after which the sentence stands as a statement about one device.

**Strongest reading.** One device conducts and is gate-modulated from 300 K to 20 K; it is not shown to operate "reliably" or with high performance at low temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-05
- **Basis:** paper: Fig. 3a-b, 3e, p. 5
- **Would settle it:** repeated cool-downs of several devices with stability and hysteresis data.
- **Summary:** One device is gated down to 20 K; "reliably" is not shown (one device, no repeat cool-downs), and the mobility loss is judged in E-05.

### G-05: Directly extensible to quantum devices

**Claim (verbatim).** "the same architecture demonstrated here for classical FET metrics is directly extensible to quantum device applications" (p. 12)

**Internal evidence.** Asserted. No measurement in the quantum regime (confinement, quantum dot or point contact, charge noise, a lever arm) is shown. The channel is a 42 nm flake, 25.5 x 15.4 µm in size, gated through gaps of 1.5 µm in a bulk-like conducting regime. The paper ends by naming "the realization of gate-defined quantum confinement on STO" as future work, while the title and Abstract 7 present the platform as unified for quantum devices. The properties it would depend on (charge noise and loss of a quantum-paraelectric substrate, permittivity at the fields used) are not examined; the paper's own ref 34 shows that the permittivity varies with field.

**Alternatives.** None apply; this is a prospective claim.

**Strongest reading.** The lateral-gate geometry is the one used in gate-defined quantum devices; whether this architecture works for them is untested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 12, title
- **Would settle it:** a gate-defined constriction or dot on STO with charge-noise and confinement measurements at millikelvin temperatures.
- **Summary:** No quantum-regime measurement is shown, and the paper itself leaves quantum confinement to future work.

### G-06: A promising platform for low-power 2D electronics and cryogenic quantum devices

**Claim (verbatim).** "The dielectric-free MoS₂ surface, combined with enhanced electrostatic control, makes this architecture a promising platform for low-power two-dimensional electronics and cryogenic quantum devices." (Abstract 7)

**Internal evidence.** "Dielectric-free" holds only in the sense of no deposited dielectric (an HMDS layer is present, F-03). Enhanced electrostatic control is judged in C-01 and F-04, low power has no analysis (SS of 641 mV/dec, on/off of about 500, a gate swing of several volts, Vth of -3.4 V), and quantum devices are untested (G-05). "Promising" is a hedge.

**Literature.** STO-dielectric MoS2 transistors with 66 mV/dec and 1e8 on/off at 1 V exist (C-004).

**Strongest reading.** A lateral-gated MoS2 on STO is a design worth exploring; the results shown do not demonstrate low power or suitability for quantum devices.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** G-05
- **Basis:** paper: Fig. 2c, Fig. 3, p. 12; C-004
- **Would settle it:** power and supply-voltage benchmarks and a quantum-regime demonstration.
- **Summary:** The design is possibly worth exploring; low power and quantum use are not shown.

### G-07: Broadly applicable, fabrication-friendly, extensible

**Claim (verbatim).** "We therefore propose planar lateral gating on STO as a broadly applicable, fabrication-friendly platform for both low-power classical electronics and emerging cryogenic and quantum MoS₂-based technologies, readily extensible to other 2D semiconductors" (p. 12)

**Check.** Offered as a proposal. The evidence is one detailed device and two room-temperature devices needing larger gate voltages, MoS2 only, on a 500 µm single-crystal substrate patterned by e-beam lithography; "scalable" and "readily extensible to other 2D semiconductors" are not tested.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** G-05
- **Basis:** paper: p. 12, SI-1
- **Would settle it:** devices on other semiconductors and a wafer-scale demonstration.
- **Summary:** A proposal with no test of generality or scalability.

### G-08: Quantum transport demonstrations in MoS2

**Claim (verbatim).** "demonstrations of important quantum transport phenomena such as Shubnikov-de Haas oscillations9,10, Coulomb blockade11–13 , and conductance quantization14–17" (p. 2)

**Check.** The records (titles from the Crossref records; the sources themselves were not opened) show: [9] is Shubnikov-de Haas oscillations in Bi2Se3; [10] is a ScienceDirect topics page; [11] is a theoretical paper on spin-orbit coupling and qubits; [12] and [13] are MoS2 quantum-dot and Coulomb-blockade experiments; [14] is split-gated MoS2; [15] is bilayer graphene; [16] and [17] are WSe2. So Coulomb blockade in MoS2 is supported by the titles of [12] and [13], while the other two phenomena are cited to works on other materials or to a web page. The sentence is background and no headline claim depends on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: pp. 2, 13-14 (reference list)
- **Would settle it:** MoS2 sources for Shubnikov-de Haas oscillations and conductance quantization.
- **Summary:** Titles show only the Coulomb-blockade citations are MoS2 experiments; others concern Bi2Se3, graphene or WSe2.

### G-09: Atomically thin TMDs and scaling

**Check.** A widely held background statement, cited to refs 1-8 (records match; not opened). The channel of this paper is a 42 nm multilayer, so the sentence is not a statement about the device.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** An established background view that the device itself does not test.

### G-10: Gate-stack engineering matters

**Check.** A widely held view (refs 21-27, records match; not opened), consistent with the literature opened for other claims, such as the effect of the dielectric on mobility in C-001.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A standard motivation, supported by the dielectric dependence of mobility reported in C-001.

## Group G summary

- Verdicts: 2 Supported, 5 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: G-05
- Registry changes made in this phase: none
