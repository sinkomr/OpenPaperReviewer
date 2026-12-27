# Group B: Devices, setup and device parameters

Re-read before judging: Sec. II, Sec. IV, App. C (Fig. S2), App. E.1 (Fig. S4), App. I (Fig. S9), App. K, Sec. VI.

### B-01: measurement setup and temperatures

**Check.** The cryostat, temperatures, current source, amplifiers and digitiser are described (Sec. IV, App. C, Fig. S2). Temperatures are mixing-chamber values ("typically 30 mK"); no thermometer or electron temperature is stated (P-34), which matters little because no claim depends on the exact temperature. The digitiser is named NI PCI-5992 in Sec. IV and PXI 5922 in App. C, a labelling inconsistency. Supported as a description.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-02: plaquette inductance 1.9 pH

**Check.** Recomputed from App. I Eq. S1 with r = a/√2 = 141.4 nm and s = 75/3 = 25 nm: 2π × 141.4 nm × 1.2566 µH/m × ln(5.657) = 1.94 pH, matching 1.9 pH. The formula's source [S6] could be read only as an abstract, which does not give the formula [C-004], so the prefactor of Eq. S1 is unverified; the value is an order-of-magnitude estimate by its nature. The main text does not contain the "about 2 pH" that App. I says it does.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-03: βL > 1 for the Au devices

**Claim (verbatim).** "A value of βL > 1 is also consistent with what we discussed in the main text and Sec. I of the appendix." (App. K, S p. 22; Sec. VI calls βL of the Au devices "significant")

**Internal evidence.** No βL value or junction critical current is given; App. I gives only L ≈ 1.9 pH. With βL ≡ 2πLIc/Φ0 (Sec. III), βL = 1 needs Ic = Φ0/(2πL) ≈ 173 µA per junction. The Au N = 40, M = 20 array carries ≈580 µA in total (Fig. 3b, Fig. S7h) through at least 2R = 20 parallel rows beside the hole, so the per-junction Ic is at most ≈29 µA and βL ≲ 0.17. The N = 54, M = 34 array (≈420 µA) gives less, and N = 66, M = 46 (≈65 µA, Fig. S11a) gives βL ≈ 0.02.

**Literature.** [S6] links 1D/2D behaviour to the ratio of plaquette geometric to Josephson inductance (abstract [C-004]); no value for these devices.

**Alternatives.** The inductance of the loop around the hole, or kinetic inductance of the thin islands, could be larger than the plaquette value; the paper estimates neither and argues from the plaquette value.

**Standard practice.** A screening parameter used to explain data should be computed from stated L and junction Ic (P-3, P-17).

**Strongest reading.** A plaquette inductance of about 2 pH is established; βL > 1 is not, and on the paper's own numbers βL ≈ 0.2 or less for the Au devices if the plaquette inductance is the relevant one.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. I (L = 1.9 pH); Fig. 3(b), Fig. S7(h), Fig. S11(a) (array Ic); Sec. III (βL definition)
- **Would settle it:** the junction critical current and the inductance relevant to screening (plaquette, hole loop or kinetic), giving a numerical βL per device.

### B-04: COMSOL excess field under 1% in the middle of the array

**Check.** Fig. S4 (log colour scale, %) shows field excess of 10–100% near the lead edges, about 1–10% in the hole, and the lowest values (blue–cyan, ≲1%) in the array arms away from the leads. The statement is consistent with the map at the stated model level (leads as perfect diamagnets, islands non-superconducting). The model is described as simple, and its use for a quantitative correction is taken up under D-09.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (E-04, E-09)
- Registry changes made in this phase: none
