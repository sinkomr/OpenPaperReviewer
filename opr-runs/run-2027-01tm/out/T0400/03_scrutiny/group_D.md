# Phase 3: Group D, Hall-bar transport

### D-01: Mobility and quantum Hall

**Check.** Fig. 4a: n = 5.2×10^11 cm^-2 (text rounds to 5), Rxx(0) ≈ 1.5 kΩ, ν = 4 plateau at 6.45 kΩ (h/4e² = 6.453 kΩ), zero Rxx near 5.4 T where nh/eB ≈ 4.0. With μ = 2.4×10^4 the sheet resistance is 500 Ω, so Rxx/ρ ≈ 3 squares, matching a 180 × 60 µm bar.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Values are mutually consistent.

### D-02: Gate dependence of the peak

**Check.** Fig. 4b shows peaks at about -0.32 to -0.78 V rising from about 160 to 1240 kΩ with Vback from 0 to +10 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Summary:** Plain in the figure.

### D-03: Edge coherence length

**Claim (verbatim).** "we can estimate the edge state coherent length λ at the gate bias Vback = 0 V and B⊥= 0 T for the samples A and B" (p. 9)

**Internal evidence.** The estimate sets Rxx = (h/2e²)(L/λ), which assumes the bulk carries no current. With L = 50 µm and Rxx = 150 kΩ it gives 4.3 µm. The device is described as 40 × 20 µm, so the 50 µm is unexplained. No bulk data exist for sample B. The paper's own Corbino value at the same back gate, about 10 µS per square (100 kΩ), gives a bulk Rxx of at most 2 squares × 100 kΩ = 200 kΩ for a 40 × 20 µm bar, comparable to the measured 145-150 kΩ. The Fig. 4b peak at the same back gate and 300 mK (180 × 60 µm bar, about 160 kΩ) is also comparable to it. The Corbino value is at 300 mK and λ is extracted from 30 mK data, where the bulk was not measured and may be much more resistive. At Vback = +10 V the peak is 1.24 MΩ (Fig. 4b); since a parallel bulk only lowers the resistance, the edge resistance there is at least that.

**Literature.** The method of [C-001] is applied there to samples whose bulk is localized (Corbino conductance vanishing at 300 mK). [C-002] reports λ of 5-11 µm with bulk near 100 MΩ per square.

**Alternatives.** Bulk conduction (disorder states) can carry much or all of the Vback = 0 V current; nothing shown excludes it. Trivial edge conduction is a further possibility [C-006].

**Standard practice.** λ needs negligible bulk conductance and a length series or non-local test (P-2, P-14, P-16).

**Strongest reading.** The numbers are at most an order-of-magnitude figure for an unseparated edge-plus-bulk resistance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 7, 9, Figs. 3c, 4b,c; C-001
- **Would settle it:** Rxx at the charge neutrality point for several edge lengths, with Corbino conductance at the same temperature and gates.
- **Summary:** The bulk is not shown to be negligible, so λ is not extracted; the length used is unexplained.

### D-04: Data show high quality

**Check.** The inference rests on λ (D-03). The quantum Hall data (D-01) support reasonable quality separately.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** Use mobility and bulk conductance as the quality measures.
- **Summary:** Quality cannot be read from a λ that is not established.

## Group D summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
