# Group B: Electrical transport

Re-read before judging: p. 6 (electrical methods), pp. 15-16 and Table 1.

### B-01: Forward and reverse resistance

**Check.** Values are as in Table 1. The multimeter model, range, test current and probe contact are not stated (P-25, P-27), so the readings are resistances at an unknown, small excitation on a nonlinear device. The number of specimens is "3-5" (p. 6) and "four" (Table 1) (P-3). The values are accepted as the readings obtained.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-02: "Resistivities" of 95 and 390 Ω m

**Claim (verbatim).** "Using an average specimen thickness of 0.46 ± 0.02 mm and an average contact area of 22.8 ± 1.4 mm², the corresponding resistivities were 95 ± 40 Ω m for the forward direction and 390 ± 120 Ω m for the reverse direction." (p. 15)

**Internal evidence.** Recomputed from the means: 2.0 kΩ × 22.8 mm² / 0.46 mm = 99 Ω m and 7.9 kΩ × 22.8 mm² / 0.46 mm = 392 Ω m, consistent with the stated 95 and 390 (the paper may average per-specimen values). The arithmetic holds.

**Literature.** For n-type Si single crystals at 300 K, a carrier density of 7.0 × 10¹⁸ cm⁻³ gives an electrical conductivity of 1.4 × 10² S/cm, i.e. ρ ≈ 7 × 10⁻⁵ Ω m [C-001, Table 1]. The paper's 95 Ω m is about six orders of magnitude higher, and lies between the values for nominally undoped Si (σ = 5.6 × 10⁻⁵ S/cm, ρ ≈ 180 Ω m) and for 2.3 × 10¹⁴ cm⁻³ (σ ≈ 5 × 10⁻² S/cm, ρ ≈ 0.2 Ω m) in the same table [C-001]. The number is therefore not the resistivity of a heavily doped Si substrate, or of any layer, but a two-terminal device resistance (junction plus probe contacts) scaled by geometry.

**Alternatives.** Not applicable; the issue is what the number is.

**Standard practice.** Converting R to ρ assumes ohmic contacts and uniform conduction through a homogeneous material (P-25, P-26), neither of which holds for a diode measured with pressed probes.

**Strongest reading.** RA/L for the device is ≈ 95 and ≈ 390 Ω m; these are geometry-normalized device resistances, not material resistivities.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; C-001
- **Would settle it:** label the quantities as normalized device resistances, or report the Si resistivity measured separately (e.g., four-point probe on the Si side).

### B-03: Rectifying behaviour

**Claim (verbatim).** "Room-temperature electrical measurements demonstrated rectifying behavior of the metal/semiconductor heterostructure with strong asymmetry between forward and reverse directions." (Abstract)

**Internal evidence.** The only evidence is the pair of multimeter readings (Table 1): reverse ≈ 4× forward, with the lower resistance in the polarity the paper defines as forward (negative on n-Si). No current-voltage curve is shown. The direction of the asymmetry is the one a Schottky diode on n-Si gives, and the specimen is cut from a commercial Schottky rectifier, so rectification is expected.

**Literature.** Schottky diodes are normally characterized by I(V) curves, from which barrier height, ideality factor and rectification are extracted; Pompidou et al. do this for Ti/n-Si and Ti/p-Si junctions [C-002].

**Alternatives.** A two-terminal multimeter reading on a diode depends on the meter's test current; asymmetric probe contacts (one probe on Al, one on bare Si) could also produce some asymmetry. With n = 4, the forward and reverse means differ by 5.9 kΩ against a combined standard error of 2.5 kΩ (t ≈ 2.4); whether the readings were paired by specimen is not stated (P-17).

**Standard practice.** An I(V) curve over ±0.5-1 V (P-31) would show the rectification directly. A ratio of 4 at an unknown excitation is a weak characterization for a Schottky diode, so "strong asymmetry" is not quantified; this is a note, because the qualitative claim (the device rectifies, in the expected direction) is not in doubt.

**Strongest reading.** The device conducts more easily in the forward polarity, as a Schottky rectifier should; the size of the rectification is not characterized.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### B-04: Reverse about four times forward

**Check.** 390/95 = 4.1 and 7.9/2.0 = 4.0, as stated. The ratio is a property of the meter's operating point as well as of the device (P-27); the claim is the ratio only, which holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (F-04); B-02 (cross-check in E-04)
- Registry changes made in this phase: none
