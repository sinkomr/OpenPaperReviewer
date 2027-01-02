# Group F: PbTe field-effect device: capacitive sensing

### F-01: 1.2 MHz gate-induced shift

**Check.** Fitted centres in the raw VNA map go from 364.79 to 363.55 MHz between 0 and 2 V (1.25 MHz) [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from the raw data.

### F-02: Accumulation layer raises the capacitance

**Claim (verbatim).** "This accumulation layer shortens the effective spacing between the capacitor plates and increases the capacitance." (Sec. V, p. 6)

**Internal evidence.** The device does not conduct below V_G ≈ 0.65 V (Fig. 5h; deposited conductance < 0.01 up to 0.655 V). The resonance moves at −0.60 ± 0.03 MHz/V from 0 to 0.6 V and −0.69 ± 0.01 MHz/V from 0.7 to 2 V (fit uncertainties) [C-001]: no step where carriers enter, though the conductance scan is a separate measurement (F-07), so its turn-on voltage may not carry over exactly. An order-of-magnitude check: PbTe of 12 nm with ε_r ≈ 1350 is electrically equivalent to about 0.1 nm of a dielectric with ε_r ≈ 9, so moving charge within it changes a 50 nm gate capacitance by about 0.2%, not by the several fF inferred.

**Literature.** Gate-sensing C–V measurements separate device and parasitic capacitance [C-004].

**Alternatives.** Capacitance of the gate lead, contact overlap or substrate that varies with gate voltage; dielectric nonlinearity; charge in CdTe. None is excluded.

**Standard practice.** P-4, P-16: no reference resonator or gate without a nanowire.

**Strongest reading.** The resonance shifts smoothly with V_G; its origin is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f,h; C-001
- **Would settle it:** Measure the same gate geometry without a nanowire.
- **Summary:** The shift runs at nearly the same rate below and above the measured turn-on, so accumulation is not shown to cause it.

### F-03: Charges in the CdTe substrate

**Claim (verbatim).** "the resonance continues to shift toward higher frequencies even after the device is pinched off. We attribute this behavior to gate-induced charges in the CdTe substrate." (Sec. V, p. 6)

**Internal evidence.** The shift below pinch-off is real (F-01, F-02). The attribution rests on a 0.3 eV conduction-band offset and on depleting electrons from PbTe into CdTe. Below pinch-off there are few or no mobile electrons to move.

**Literature.** The measured offset at PbTe/CdTe(111) is 1.145 ± 0.05 eV [C-002].

**Alternatives.** Lead or overlap capacitance, dielectric or interface charge.

**Standard practice.** P-5, P-16.

**Strongest reading.** Something other than the conducting channel contributes to the shift.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f,h; C-002
- **Would settle it:** Vary substrate or capping and compare.
- **Summary:** No measurement supports the substrate-charge explanation.

### F-04: CdTe conduction band only 0.3 eV above PbTe

**Claim (verbatim).** "The conduction band of CdTe is only 0.3 eV above that of PbTe" (Sec. V, p. 6)

**Internal evidence.** No source is given.

**Literature.** XPS on PbTe/CdTe(111) gives a type-I alignment with ΔE_C = 1.145 ± 0.05 eV and ΔE_V = 0.135 ± 0.05 eV (abstract) [C-002].

**Alternatives.** Other orientations, strain or Eu alloying could change the value; the paper cites none.

**Standard practice.** P-8.

**Strongest reading.** CdTe forms a conduction-band barrier to PbTe.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002
- **Would settle it:** Cite the source of the 0.3 eV value.
- **Summary:** The published measurement is about 1.1 eV.

### F-05: Parallel-plate estimate of 4.8 fF

**Claim (verbatim).** "This value is comparable with the capacitance of the PbTe device estimated using a parallel plate model CPbTe = ϵA/d = 4.8 fF." (Sec. V, p. 6)

**Internal evidence.** ε A/d with A = 200 × 100 nm² and d = 50 nm gives 4.8 fF only for ε_r = 1350, the PbTe value quoted in Sec. I (4.78 fF). The capacitor plates are the gate and the electrons in the nanowire; the dielectric between them is Al2O3 (plus capping), not PbTe. With ε_r ≈ 9–10 the same geometry gives 0.032–0.035 fF, about 100 times smaller than the 3.9 fF inferred from the shift. The 590 fF total is not derived, and if it includes the 2.8 pF series capacitor the inferred device change also shifts by a few tens of per cent.

**Literature.** Elementary electrostatics.

**Alternatives.** Fringing fields, a larger effective area or a higher-permittivity oxide (the Al2O3 value is a textbook figure, not checked here) could raise the value by a small factor, not 100.

**Standard practice.** P-2, P-8.

**Strongest reading.** The inferred 3.9 fF is far larger than the gate–nanowire capacitance, so it does not come from it.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. I (ε ≈ 1350), Sec. V, Appendix A
- **Would settle it:** Give the dielectric stack and recompute with the gate dielectric.
- **Summary:** The estimate uses the semiconductor's permittivity for the gate dielectric.

### F-06: About 1 fF resolution, enough for parity readout

**Claim (verbatim).** "our rf circuit can differentiate a capacitance change of ∼1 fF, sufficient for parity readout" (Sec. V, p. 6)

**Internal evidence.** The paper words this as what the shift "suggests". The only input is the size of the observed shift. No noise, integration time or bandwidth of a frequency or capacitance measurement is given; the data are swept VNA traces.

**Literature.** Aghaee et al. report a quantum-capacitance change up to 1 fF read with SNR 1 in 3.7 µs [C-005]: the requirement includes a time.

**Alternatives.** A slow VNA fit can resolve small shifts that a microsecond readout cannot.

**Standard practice.** P-13.

**Strongest reading.** The resonator's frequency responds to femtofarad-scale changes in total capacitance on VNA timescales.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V; C-005
- **Would settle it:** Measure capacitance noise against integration time.
- **Summary:** Resolution and speed are not measured.

### F-07: Conductance fluctuations uncorrelated with resonance

**Claim (verbatim).** "The conductance fluctuations are not correlated with the resonance frequencies during the VG scan." (Sec. V, p. 6)

**Internal evidence.** The resonance map has 21 gate points at 0.1 V steps; the conductance trace has much finer structure. The file headers date the VNA map 28 September 2025 and the conductance scan 2 October 2025 [C-001], so they are not one scan. The resonance is smooth at this resolution.

**Literature.** Not applicable.

**Alternatives.** Correlations finer than 0.1 V or changed between runs would be missed.

**Standard practice.** P-11.

**Strongest reading.** No correlation is visible between a coarse resonance map and a separately taken trace.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5f,h; C-001
- **Would settle it:** Record both simultaneously on a fine gate grid.
- **Summary:** The data compared are coarse and, by their headers, not simultaneous.

### F-08: Capacitive sensing compatible with these nanowires

**Claim (verbatim).** "We demonstrate the compatibility of the rf technique, including both ... capacitive sensing, with these nanowires." (Abstract)

**Internal evidence.** A top gate connected to the resonator shows a 1.25 MHz shift over 2 V (Fig. 5f,g). The shift shows no step at the turn-on seen in a separate conductance scan (F-02), and the size estimate that ties it to the nanowire is wrong (F-05). The abstract names PbTe-Pb devices; the capacitive device is bare PbTe.

**Literature.** Capacitance reflectometry normally separates the device part from parasitics [C-004].

**Alternatives.** Gate-lead, overlap or substrate capacitance.

**Standard practice.** P-4, P-16.

**Strongest reading.** A resonator wired to the top gate of a PbTe device works and shows a gate-voltage-dependent frequency; sensing of the nanowire's charge is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e–h; C-001
- **Would settle it:** A capacitive signal with a step at channel turn-on, or a no-nanowire control.
- **Summary:** A cavity shift is observed but not shown to sense the nanowire.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-02
- Registry changes made in this phase: none
