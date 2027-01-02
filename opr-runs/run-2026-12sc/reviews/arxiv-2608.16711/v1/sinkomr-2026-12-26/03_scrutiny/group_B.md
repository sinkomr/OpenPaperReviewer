# Group B: Andreev enhancement

### B-01: Plateaus enhanced beyond normal values

**Claim (verbatim).** "Superconducting correlations induced in the ballistic channel enhance the conductance plateaus beyond their normal-state values." (Abstract)

**Internal evidence.** Fig. 2b: the zero-field traces exceed the high-field traces by a factor of about 1.2–1.25 at all plateaus above N = 1, and the excess is removed by |B⊥| ≈ 10 mT. Fig. 2a shows the same trend with B∥.

**Literature.** Enhancement of QPC plateaus by Andreev reflection has been reported before in a semiconductor–superconductor device [C-007].

**Alternatives.** A field-dependent series or parallel path (for example the Al film switching) would change the correction. The 1.7 K trace and the finite-bias gap features (Fig. 2c) make Andreev reflection the more economical account. A phase-coherent increase near zero bias (reflectionless tunnelling) is part of the same Andreev physics.

**Standard practice.** A field and temperature control is given (P-7).

**Strongest reading.** As written, with "induced in the channel" meaning Andreev reflection at a contact 350 nm from the constriction.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a–c
- **Summary:** The enhancement disappears with field and coexists with gap features.

### B-02: Steps of about 1.25 × 4e²/h

**Check.** Zero-field plateaus in Fig. 2b read about 9, 15, 20, 25, 30, 35 e²/h for N = 2–7 (±1), ratios 1.13–1.25. "Approximately 1.25" holds for the upper plateaus. At V_CG = 11 V, G(0) = 30.5 gives 1.27 against 24 and 1.16 against the finite-bias value 26.3 (Fig. 2c).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ratios of 1.15–1.25 are consistent with the approximate statement.

### B-03: Transparency of 0.9

**Claim (verbatim).** "Our observed enhancement factor Gs /Gn ≈ 1.25 corresponds to an effective interface transparency of τ ≈ 0.9" (p. 2)

**Internal evidence.** Calculation (BTK, one interface, zero bias, T = 0, Z² = (1−τ)/τ): G_s/G_n = 2τ/(2−τ)². At τ = 0.9 this is 1.49; at τ = 0.88 (the value used on p. 5) it is 1.40. Setting it to 1.25 gives 1.25τ² − 7τ + 5 = 0, τ = 0.84. Thermal smearing is negligible (k_BT ≈ 0.9 µeV against Δ ≈ 110 µeV).

**Literature.** The formula is the standard BTK zero-bias result; the 1982 paper was not opened. The calculation is the review's own; the paper's Ref. [26] is recorded as [C-012], not opened.

**Alternatives.** The supplement may fit the whole line shape, or use another definition of G_s. Applying a single-interface formula to a QPC in series with an interface 350 nm away is itself an assumption. The measured trace (G(0) = 30.5, peaks 35.5, normal 26.3) is much broader than BTK at T = 0, so no τ follows uniquely (P-23).

**Standard practice.** A fit of G(V) with stated broadening.

**Strongest reading.** A highly but not perfectly transparent interface, τ ≈ 0.84 in the simplest model.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2 (G_s/G_n ≈ 1.25), Fig. 2c
- **Would settle it:** the supplementary extraction of τ.
- **Summary:** The zero-bias BTK relation gives 0.84 for a ratio of 1.25, not 0.9.

### B-04: Suppression with field

**Check.** Figs. 2a,b show the traces falling towards the 4Ne²/h lines as |B| rises; at |B⊥| ≥ 10 mT they stay there. Field suppression of Andreev enhancement is reported in the cited kinds of system [C-008, C-009].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2b; C-008
- **Summary:** Traces return to normal values with field.

### B-05: Order-of-magnitude anisotropy

**Claim (verbatim).** "the Andreev enhancement in GQPC persists up to in-plane magnetic fields B∥ (Fig. 2(a)) an order of magnitude larger than in the out-of-plane B⊥ configuration (Fig. 2(b))" (p. 2)

**Internal evidence.** The colour bars span ±58 mT and ±12 mT. In both panels the extreme traces are at or near the normal values, so the fields at which the enhancement is lost differ by about 5, not 10 or more. The fitted critical fields (320 and 20 mT) differ by 16, but they are not what Fig. 2(a) shows. In the Fig. 2c map at V_CG = 11 V the zero-bias conductance read from the colour scale is about 30 at B∥ = 0, 28 at +55 mT and 25 at −55 mT (±1), so most of the enhancement goes well before 320 mT; the map is centred away from zero applied field.

**Alternatives.** Loss of phase coherence or a tilt producing an out-of-plane component could remove the enhancement while the Al gap survives.

**Strongest reading.** Enhancement survives to about five times larger in-plane than out-of-plane field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a–c
- **Would settle it:** G(V_CG) traces up to the in-plane field where the enhancement vanishes.
- **Summary:** Figs. 2a,b show a ratio near 5 in the field that removes the enhancement.

### B-06: Fluctuations from QPC–contact reflections

**Claim (verbatim).** "Reproducible mesoscopic fluctuations remain superimposed on the conductance plateaus, which we attribute to partial reflections between the QPC and the superconducting contact." (p. 2)

**Internal evidence.** The fluctuations repeat across field traces. No period, length-scale or bias dependence is analysed.

**Alternatives.** Disorder or resonances inside the constriction, or interference with the parallel path, would look alike. Their absence at 1.7 K (Fig. 1c) shows phase coherence matters but does not locate the cavity (P-8).

**Strongest reading.** Reproducible coherent fluctuations are present.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1c, 2a, 2b
- **Would settle it:** a Fabry–Pérot analysis of the period in Fermi wavelength against L = 350 nm.
- **Summary:** The proposed cavity is not tested.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
