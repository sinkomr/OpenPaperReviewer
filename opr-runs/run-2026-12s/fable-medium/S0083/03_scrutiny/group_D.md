# Group D: Mechanism

### D-01: Drift-limited transport ruled out

**Claim (verbatim).** "Spatial scanning and bias-dependent measurements show that this response is position-independent and bias-immune, ruling out conventional drift-limited transport" (Abstract)

**Internal evidence.** Two observations stand: the decay time does not depend on pump position (C-05, C-06), and the fast component keeps its sign and approximate size under bias of ±1 V (C-08). They rule out two specific things: a decay set by transit from the excitation point, and a fast current driven by the applied field along the channel. They do not rule out drift in a built-in field at the illuminated contact. Such a photovoltaic current has a fixed sign set by the band bending, is generated only where light reaches the contact region, and at small applied bias changes little if the bias drops mainly across the channel; it is position-independent and bias-insensitive in the same sense. The paper excludes it only by stating that the contacts have no built-in field, which is not measured (A-01, A-02), and by a comparison across different semiconductors (C-03). The bias independence of the fast lifetime is not shown (C-09).

**Literature.** The paper's Introduction itself notes that photothermoelectric and photovoltaic contributions coexist at MoS2 contact edges [9, 10] (not opened); it does not apply a test that separates them here.

**Alternatives.** Built-in-field photovoltaic current at the contact, with the decay set by carrier lifetime. Not excluded.

**Standard practice.** P-25: the usual discriminating tests are gate dependence of the photocurrent sign and size, and excitation below the gap. Fig. 1a describes a gate, and all data are at Vgate = 0.

**Strongest reading.** The fast zero-bias photocurrent is generated at or near the contact, is not driven by the applied bias, and its decay is not a channel transit time.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c inset; Fig. 3e; Results p. 4 (contacts asserted Ohmic); Fig. 1 caption (Vgate = 0 only)
- **Would settle it:** the zero-bias fast photocurrent against gate voltage, with the dark transfer curve, on a device whose contact barrier has been measured.
- **Summary:** Channel transit and bias-driven drift are excluded; drift in a built-in contact field is not, because the contacts are not characterised.

### D-02: Hot-carrier super-diffusion identified as the mechanism

**Claim (verbatim).** "identifying hot-carrier super-diffusion driven by an interfacial electron temperature gradient as the operative mechanism" (Abstract; Title; Results p. 6)

**Internal evidence.** The identification is by elimination (p. 6). No quantity that defines the mechanism is measured: no diffusion coefficient, no spatial spreading, no carrier temperature or gradient, no dependence on photon energy or fluence. Three points from the paper's data bear on it.

1. Size. The paper takes the hot-carrier diffusion coefficient to be an order of magnitude above the cold value (D-03). With Dcold = 2.6 cm²/s (μ = 100 cm²V⁻¹s⁻¹, the paper's upper bound), Dhot = 26 cm²/s, and the distance covered in 48.5 ps is √(Dt) = √(26 cm²/s × 48.5 × 10⁻¹² s) = 3.6 × 10⁻⁵ cm = 0.36 µm. Fig. 2d shows signal with the pump 2 to 4 µm from the edge, with the same lifetime and the same peak delay. To cover 4 µm in 44.6 ps needs D = L²/t = (4 × 10⁻⁴ cm)²/(44.6 × 10⁻¹² s) ≈ 3600 cm²/s, more than a thousand times the cold value. Either that signal comes from light reaching the edge (unknown spot size, P-24), and the scan does not test transport, or it needs diffusion far beyond what the paper claims.
2. Signal with the pump on gold. Fig. 2d shows 180 to 200 pA at −1 and −2 µm and about 100 pA at −4 µm, on the Au electrode, against 235 pA at the edge, with lifetimes of 42 to 50 ps (Fig. 2c inset). The electrode is 200 nm of Au on 10 nm of Ni, which is opaque at 680 nm (penetration depth of order 10 nm; a textbook value recalled here, not checked in this run). No carriers are then photoexcited in the MoS2 beneath, yet the transient is the same.
3. Rise. The traces rise in 5 to 7 ps (Fig. 1b), not on the sub-picosecond scale on which carriers are hot.

**Literature.** Refs. [14] and [21] could not be found as cited (D-03). C-006 (ref. [25], abstract) reports hot-carrier cooling in few-layer MoS2 in about 0.6 ps, some eighty times shorter than 48.5 ps; the paper bridges this only through E-06. C-001 attributes picosecond response in metal-MoS2 detectors to carrier recombination.

**Alternatives.** (a) A lifetime-limited response (C-001). (b) A thermoelectric current from heating of the contact region, metal included, which would account for the signal on gold. (c) Built-in-field photovoltaic current (D-01). (d) Device RC (A-04). None is tested (P-7, P-11).

**Standard practice.** A direct measure of transport, and dependence on photon energy, fluence, temperature and gate (P-12, P-23, P-25).

**Strongest reading.** A fast, contact-localised, zero-bias photocurrent exists whose decay is independent of position and whose sign is independent of bias. Nothing shown identifies super-diffusion of hot carriers in the semiconductor, and points 1 and 2 are hard to reconcile with it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Results p. 6 (inference by elimination, no transport measurement); Fig. 2d and Fig. 2c inset (signal and unchanged lifetime with the pump on Au and 4 µm away); Fig. 1b (rise); C-001; C-006
- **Would settle it:** a direct transport measurement (spatiotemporal imaging, or decay against channel length at fixed spot), plus the photocurrent against photon energy, fluence and gate, and with the pump on metal away from any flake.
- **Summary:** Super-diffusion is inferred by elimination with no transport measurement; identical transients with the pump on opaque gold and 4 µm away do not fit it.

### D-03: Hot carriers diffuse an order of magnitude faster

**Claim (verbatim).** "these hot carriers possess a diffusion coefficient order of magnitude higher than that of cold band-edge carriers (Dhot ≫ Dcold) [14, 21]" (Results, p. 6)

**Internal evidence.** None; the statement rests on the two citations. The paper measures no diffusion coefficient.

**Literature.** Neither [14] nor [21] could be found as cited: no article with either title is in Crossref, and OpenAlex lists no article at the stated journal, volume and first page (ref_14, ref_21). The nearest records are C-007 (same first author, journal, volume and year as [14]; heat transport in graphene) and C-008 (same first author, year and pages as [21], in another journal; ballistic propagation over 150 nm within 20 fs in a lead halide perovskite). If these are the intended sources, neither concerns MoS2 or MoSe2, and both describe enhanced transport lasting well under a picosecond, not tens of picoseconds. Whether a different, correctly cited source exists cannot be judged.

**Alternatives.** Not applicable.

**Standard practice.** A number carrying the mechanism needs a source that can be found, in the material and time window concerned.

**Strongest reading.** Enhanced transport of hot carriers shortly after excitation is reported in other materials. That it holds for the carriers and the 14 to 70 ps window of this paper has no support here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Results p. 6, reference list entries [14] and [21]; C-007; C-008
- **Would settle it:** correct bibliographic details for [14] and [21], and a diffusion measurement in the devices.
- **Summary:** The value rests on refs. [14] and [21], neither of which can be found as cited; the nearest records concern other materials on sub-picosecond scales.

## Group D summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (E-06)
- Registry changes made in this phase: none
