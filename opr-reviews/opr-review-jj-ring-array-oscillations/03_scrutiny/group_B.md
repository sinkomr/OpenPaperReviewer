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

**Internal evidence.** The paper never states a βL value or a junction critical current. Sec. I (App. I) gives only L ≈ 1.9 pH. With βL ≡ 2πLIc/Φ0 (Sec. III), βL = 1 needs Ic = Φ0/(2πL) = 2.068×10⁻¹⁵ / (2π × 1.9×10⁻¹²) ≈ 173 µA per junction. The Au N = 40, M = 20 array has a total Ic ≈ 580 µA (Fig. 3b, Fig. S7h); across the hole the current is carried by at least 2R = 20 parallel rows (more in the full-width columns), so the per-junction Ic is at most ≈29 µA, giving βL ≲ 0.17. The Au N = 54, M = 34 array (Ic ≈ 420 µA) gives a smaller value, and the N = 66, M = 46 array (Ic ≈ 65 µA, Fig. S11a) gives βL ≈ 0.02. On the paper's own numbers βL is of order 0.1 or less, not above 1.

**Literature.** [S6] relates the 2D/1D crossover to the ratio of plaquette geometric to Josephson inductance (abstract read [C-004]); it gives no value for these devices.

**Alternatives.** A larger relevant inductance could apply: the inductance of the loop around the hole, or kinetic inductance of the thin Nb islands, is not the plaquette geometric inductance. The paper does not estimate either. If the relevant inductance were the hole loop, βL could be larger, but the paper's argument (Sec. VI, App. K) cites the plaquette estimate.

**Standard practice.** A screening parameter used to explain data should be computed from a stated inductance and junction Ic (P-3, P-17). Neither the junction Ic nor a βL value is given.

**Strongest reading.** The paper establishes a plaquette geometric inductance of about 2 pH; it does not establish βL > 1, and its own numbers suggest βL ≈ 0.1 or less for the Au devices if the plaquette inductance is the relevant one.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: App. I (L = 1.9 pH); Fig. 3(b), Fig. S7(h), Fig. S11(a) (array Ic); Sec. III (βL definition)
- **Would settle it:** the junction critical current (from an array of known width or a single test junction) and the inductance relevant to screening (plaquette, hole loop or kinetic), giving a numerical βL per device.

### B-04: COMSOL excess field under 1% in the middle of the array

**Check.** Fig. S4 (log colour scale, %) shows field excess of 10–100% near the lead edges, about 1–10% in the hole, and the lowest values (blue–cyan, ≲1%) in the array arms away from the leads. The statement is consistent with the map at the stated model level (leads as perfect diamagnets, islands non-superconducting). The model is described as simple, and its use for a quantitative correction is taken up under D-09.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 3 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (E-04, E-09)
- Registry changes made in this phase: none
