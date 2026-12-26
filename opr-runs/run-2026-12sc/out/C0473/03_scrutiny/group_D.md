# Group D: Dot detuning

Visibility widths used below, from the Fig. 4 datasets [C-006]: for each gate value, the peak Fourier amplitude of p(ee|ee) between 90 and 150 MHz over 3–40 ns (noise floor removed), smoothed over three points; "width" is the range above half the maximum. Gate steps are about 0.02–0.04 mV. The same measure was applied to the authors' simulation files. These widths depend on the metric (a plain rms metric gives broader single-dot and outer-pair widths), so only differences of about a factor of two or more are used.

| Sweep | Measured width (mV) | ≈ µeV at α = 0.03 | Model width (µeV) |
|---|---|---|---|
| L1, L2 (single) | 0.28, 0.16 | 8, 5 | 18, 18 |
| R1, R2 (single) | 0.32, 0.43 | 10, 13 | 18, 17 |
| Left chain, right chain | 0.12, 0.08 | 4, 2 | 6, 6 |
| Outer pair (g) | 0.24 | 7 | 11 |
| Inner pair (h) | 0.14 | 4 | 13 |

### D-01: Single-dot detuning

**Check.** The maps and the data show fringes fading over a few tenths of a millivolt, with late-time p(ee|ee) 0.45–0.49 at the scan edges. At the sweet spot one detuned dot gives no splitting to first order [C-001] but makes the chain first-order sensitive to noise on the other dot, which explains decay without a tilted axis.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a–d; C-001; C-006
- **Summary:** Visibility falls and the signal relaxes to one half.

### D-02: Same-chain detuning

**Check.** Fig. 4e,f: fringes confined to a narrow band and late-time p(ee|ee) ≈ 0.85–0.89 at the edges, as a longitudinal splitting requires [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Faster suppression with return toward one.

### D-03: One dot in each chain

**Claim (verbatim).** "Detuning one QD in each chain suppresses oscillations on a similar scale but keeps the decayed signal near p(ee|ee) ≈ 0.5" (p. 8)

**Internal evidence.** The decayed value near 0.5 is clear. "Similar scale" holds for the inner pair (0.14 mV against 0.08–0.12 mV for same-chain) but less for the outer pair (0.24 mV, two to three times broader, and comparable to single-dot sweeps of 0.16–0.43 mV). The Fig. 4 caption's statement that panels a–d stay visible over a broader range than e–h holds for e,f and not clearly for g.

**Literature.** Not needed. **Alternatives.** Unequal lever arms or coupling on the four dots. **Standard practice.** A width per panel would settle it.

**Strongest reading.** Cross-chain detuning keeps the signal at one half; the inner pair is about as sensitive as a whole chain, the outer pair less.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e–h; C-006
- **Would settle it:** Report the visibility width of each panel.
- **Summary:** The outer pair is markedly less sensitive than same-chain detuning.

### D-04: Qubit distributed over all four sites

**Claim (verbatim).** "coherent oscillations require all chain QDs near resonance, confirming that the encoded qubit is distributed across every site of the two chains" (p. 9)

**Internal evidence.** Detuning any one of the four dots far enough reduces the visibility (table above), so all four affect the dynamics. That establishes dependence on every dot. It does not by itself "confirm" the spatial structure of the modes: many four-site two-level systems lose coherence when any site is moved.

**Literature.** The expected behaviour of two-site chains is as observed [C-001].

**Alternatives.** Cross-capacitance detuning a neighbour during a single-dot sweep; added noise sensitivity of a generic coupled-dot system.

**Standard practice.** The quantitative comparison with the model is the test (E-01).

**Strongest reading.** All four dots take part, consistent with the two-chain encoding.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Methods VIII
- **Would settle it:** A quantitative match of all eight panels to the model against an alternative without the Majorana structure.
- **Summary:** Dependence on all dots is shown; "confirming" the distribution is stronger.

### D-05: Comparison with a charge qubit

**Claim (verbatim).** "provides a direct comparison to a conventional charge qubit [32, 33], for which no coherent oscillations are resolved under the same measurement conditions" (p. 9)

**Internal evidence.** The comparison requires the detuned dot of each chain to drop out, leaving two resonant dots and the coupler. The scans span about ±0.4 mV, which at the assumed α_i ≈ 0.03 (Methods VII) is about ±12 µeV (both gates of a pair are swept over the same 0.8 mV). That is below t = Δ = 20 µeV in Table 1. At µ = 12 µeV a two-site chain at t = Δ is still a chain: µ/2t = 0.3. So the far edges of the scan are partly detuned chains, not a double dot. Also, in the inner-pair sweep (h) the two dots that stay resonant are L1 and R2, which do not touch the coupler, so only the outer-pair sweep (g) has the geometry of a coupled double dot. No separate charge-qubit configuration was set up or optimized.

**Literature.** Charge qubits in double dots have shown coherent oscillations in the cited work; the cited simulation [C-003] also compares the two kinds.

**Alternatives for no fringes.** Intermediate detuning of a four-dot system: tilted or weakened coupling plus noise, without any charge-qubit limit being reached.

**Standard practice.** A control tuned as a charge qubit, with its own optimized coupling (P-6). The lever arm, t and Δ used here are the paper's model values, not measurements. Neither the abstract nor the conclusion uses this comparison.

**Strongest reading.** Within the scanned range, fringes disappear when one dot of each chain is detuned.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g,h, Methods VII, Table 1
- **Would settle it:** Detune the outer dots to |µ| much larger than t (several times the present range), or gate off the outer dots and measure the double dot after its own optimization.
- **Summary:** The scan does not reach a double-dot limit, so no charge-qubit control was measured.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
