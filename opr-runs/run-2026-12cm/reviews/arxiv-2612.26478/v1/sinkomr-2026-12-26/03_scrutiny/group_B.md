# Group B: Resistive signature against structure

### B-01: Minimum persists beyond xc

**Check.** Fig. 1(d–f) mark minima near 28–30 K. I differentiated the ρ(T) curves of Fig. 7 (vector-read, 4–14 K windows): x = 0.167 has a clear minimum at 29–31 K; x = 0.170 and 0.166 have broad, shallow ones (17–35 K), consistent with the wide error bands.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Present in all three crystals, shallow and poorly located in two.

### B-02: Another method needed near xc

**Claim (verbatim).** "this study reveals the need for alternative methods for determining Ts near xc" (Abstract; §3.1, §4)

**Internal evidence.** Fig. 1(c) (x = 0.152, splits) and 1(d) (x = 0.167, does not) have similar dρ/dT with Tmin = 35 and 30 K and overlapping error bands (28.5–42.5 K and about 26–34 K).

**Literature.** No outside source needed.

**Alternatives.** The two crystals could differ in ways other than nematic order; that does not restore a diagnostic.

**Standard practice.** One counter-example suffices for this claim (P-10).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1(c, d)
- **Summary:** Two crystals with and without the structural transition give similar resistive minima.

### B-03: Ts coincides with Tmin

**Claim (verbatim).** "The temperature corresponding to the bifurcation of the a and b lattice parameters and therefore the true structural and electronic transition temperature Ts is found to coincide with the temperature of a local minimum in dρ/dT." (§4, p. 12)

**Internal evidence.** Ts against Tmin: 88.9/87 K (x = 0), 56.1/52 K (x = 0.127), 31.0/35 K (x = 0.152). The plotted error bands, read from the vector graphics, are 85.7–88.7, 48.5–54.5 and 28.5–42.5 K: Ts for x = 0.127 lies 1.6 K outside, and for x = 0 it lies 0.2 K outside. Section 3.1 (p. 10) says that for x < 0.15 the two coincide "to within the fitting error". Differentiating the ρ(T) curve of Fig. 7 for x = 0.127 puts the minimum at 47–50.5 K (4–14 K windows; the minimum is broad), 6–9 K below Ts. For x = 0, XRD is from a crystal of another study [21] and ρ from a different one, so it is not a same-crystal test. No thermometer cross-calibration between the diffractometer and the transport set-up is given.

**Literature.** No outside source needed.

**Alternatives.** Thermometry offset in the gas-filled XRD chamber, a doping gradient sampled differently by the two probes, or the difference between a derivative minimum and the transition onset.

**Standard practice.** Cross-calibration and an error on Tmin that covers the definition used (P-3, P-5).

**Strongest reading.** The minimum in dρ/dT lies within about 2–9 K of the XRD onset, below it for x = 0.127 and above it for x = 0.152.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1(a–c), Fig. 7, Table 2
- **Would settle it:** Measure ρ and diffraction on the same crystal with one calibrated thermometer, and quote Tmin from the derivative itself.
- **Summary:** Offsets of 2–4 K (up to 9 K by re-differentiation), one outside the stated error.

### B-04: Resistivity suffices for x < 0.15

**Claim (verbatim).** "We can therefore state that for 0 ≤ x < 0.15 and 50 K ≤ Tmin ≤ 90 K, Ts can be reliably determined purely from resistivity measurements." (§3.1, p. 10)

**Internal evidence.** The range 0 ≤ x < 0.15 rests on two compositions: x = 0 (not a same-crystal comparison) and x = 0.127. Nothing is measured for 0 < x < 0.127, and the latter shows a 4 K offset outside the band (B-03).

**Literature.** No outside source supplied by the paper.

**Alternatives.** Strain, contacts or inhomogeneity could move the minimum in other crystals.

**Standard practice.** Several S-doped crystals across the range (P-15).

**Strongest reading.** In the one S-doped crystal with x < 0.15, a deep minimum sits about 4–9 K below Ts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(a, b)
- **Would settle it:** Same-crystal XRD and ρ on several compositions below x = 0.13.
- **Summary:** A range-wide reliability statement rests on one same-crystal S-doped comparison with a several-kelvin offset.

### B-05: Fluctuations obscure the minimum

**Claim (verbatim).** "Low T superconducting fluctuations and phenomena associated with the quantum critical point at xc ≈ 0.16 are likely to obscure the minimum" (§3.1, p. 10)

**Internal evidence.** The claim is hedged ("likely"). No measurement in the paper separates the two causes, or separates them from the minority phase of §2.

**Literature.** [23] puts superconducting fluctuations in FeSe below T* ≈ 20 K [C-009], lower than the 30 K minima, and for x = 0.

**Alternatives.** Minority nematic regions or smeared transitions from doping spread.

**Standard practice.** Field or composition dependence on these crystals (P-7).

**Strongest reading.** Something other than a bulk structural transition produces a minimum near 30 K for x ≥ 0.16.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.1; C-009
- **Would settle it:** dρ/dT in magnetic field on the same crystals.
- **Summary:** Candidate causes are plausible but untested, and minority phases are a third.

### B-06: Minimum persists at 35 T

**Claim (verbatim).** "the minimum in dρ/dT persists even in a large field of 35 T [17], indicating that superconducting fluctuations alone cannot be responsible" (§3.1, p. 10)

**Internal evidence.** No data of the paper.

**Literature.** [17] could not be read: publisher returned HTTP 503 twice, OpenAlex lists no open copy, arXiv title search found none, and the repository copy at Radboud was blocked by the network policy [C-007].

**Alternatives.** Not assessable.

**Standard practice.** A figure number in [17] would let a reader check (P-7).

**Strongest reading.** Not judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-007
- **Would settle it:** Read the 35 T derivative curves of [17].
- **Summary:** The cited source was not accessible in this run.

## Group B summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
