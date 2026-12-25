# Group E

### E-01: Edge-barrier result ΔIc = δjc

**Claim (verbatim).** "Once the local current density exceeds the edge-dependent critical value ... Thus, ∆�� = ���� − ���� = ���." (pp. 11-12, Fig. 4b)

**Internal evidence.** The derivation compares only one edge per current polarity. Both edges must be checked: with thresholds jc+δ (upper) and jc (lower) and screening density j, Ic+ = min(jc+δ-j, jc+j) and Ic- = min(jc+δ+j, jc-j). Hence for 0 ≤ j: ΔIc = min(2j, δ). ΔIc = δ requires 2j ≥ δ; at j = 0 the model gives ΔIc = 0. The text states neither condition.

**Literature.** Hou et al., which the paper cites, give exactly these two regimes: currents jc ± aBz below aBz = δjc/2 (ΔIc ∝ Bz) and saturation above [C-001].

**Alternatives.** A field-free diode in this model needs a local edge field from CoPt large enough that 2j is of order δjc; it is not estimated.

**Standard practice.** An estimate of the stray-field screening current against δjc is needed (P-9).

**Authors' reply.** The paper supplies the local field: the CoPt stray field (pp. 13-14). With any nonzero stray field, ΔIc = sign(j) min(2|j|, δjc), so the orientation zeros and sign changes and the reversal with M all survive. The finding is a missing condition on the formula; no conclusion changes.

**Strongest reading.** With a sufficient local field, an edge asymmetry gives ΔIc up to δjc; asymmetry alone gives none.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 11-12; C-001
- **Would settle it:** State min(2j, δjc) and estimate j from the CoPt stray field.
- **Summary:** Result holds only above a field threshold that the text omits; at zero local field it is zero.

### E-02: Interface boundary condition makes side-edge barriers differ

**Check.** Asserted: no Ginzburg-Landau calculation, boundary parameter or estimate shows how a bottom-face condition with C3v symmetry yields unequal side-edge barriers. Ref. 42, the one opened, concerns general surface boundary conditions [C-008], not this mechanism; refs. 40 and 41 were not read.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 11
- **Would settle it:** A GL calculation of the edge barrier with an orientation-dependent interface term.
- **Summary:** Mechanism is proposed without a calculation.

### E-03: Magnetic point group selection rule

**Check.** Checked independently: time reversal gives ΔIc(n,M) = -ΔIc(n,-M), a mirror gives ΔIc(n,M) = ΔIc(σn,-M); together ΔIc(n,M) = -ΔIc(σn,M), zero for n on a mirror line. With C3 this gives Mz cos 3θ for mirrors at 30, 90, 150°. This is a leading harmonic; higher ones (cos 9θ) are also allowed. Note 6 was not available.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The selection rule follows from the stated symmetry.

### E-04: Antisymmetry over the whole field range after -1 T

**Check.** Supplement not supplied and not found (no arXiv ancillary files, no published version). The magnet's remanence also changes sign with the initialization field, so these data alone would not separate it from magnetization.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** Fig. S5 with field history.
- **Summary:** Data are only in Fig. S5.

### E-05: Reversal with magnetization

**Claim (verbatim).** "the sign of ∆�� switches when the CoPt magnetization is reversed at zero field" (p. 14)

**Internal evidence.** Fig. 5c,e: after ±60 mA pulses at 300 K, zero-field ΔIc is positive or negative over four cycles (+0.9 to +1.3, -0.9 to -1.2 mA). Fig. 5c reads about +1.65 and -0.6 mA, the latter outside the range of Fig. 5e. The saturated-state data (S5) are not available.

**Literature.** Stray-field control of the polarity is known [C-009], [C-010].

**Alternatives.** A fixed magnet or trapped-flux offset would not change sign with current writing, provided no field was applied between write and read; the field history is not stated (P-8).

**Standard practice.** Stating the field protocol between writes is needed.

**Strongest reading.** Current-written states of the 0° device give opposite diode polarity.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,e
- **Summary:** Sign follows the written state in four cycles.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: see registry
- Registry changes made in this phase: none
