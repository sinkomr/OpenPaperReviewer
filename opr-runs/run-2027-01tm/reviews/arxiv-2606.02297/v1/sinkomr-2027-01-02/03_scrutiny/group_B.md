# Phase 3: Group B: Device A: plateaus in the wide nanoribbon

### B-01: No earlier demonstration

**Claim (verbatim).** "the direct demonstration of quantized conductance in 1D Cd3As2 channels has remained elusive" (Introduction, p. 3)

**Internal evidence.** Asserted.

**Literature.** The earlier device paper cited as ref [38] already reports "clear conductance plateaus" in a suspended Cd3As2 nanowire p–n junction (near 0.5 e2/h, attributed there to quantum Hall edge states after allowing for contact resistance) and a plateau near 1e2/h in a nanoribbon [C-001]. A Cd3As2 thin-film quantum point contact with conductance plateaus from quantum Hall edge-mode transmission at 9 T has also been reported [C-007].

**Alternatives.** The intended meaning may be "quantization attributed to transverse 1D subbands", which ref [38] did not claim; the sentence does not say that.

**Standard practice.** P-13.

**Strongest reading.** Plateaus had been reported in these nanostructures; their interpretation as 1D subband quantization is what is new.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-001; C-007
- **Would settle it:** A statement of what is new relative to ref [38].
- **Summary:** Conductance plateaus in Cd3As2 nanowires and ribbons were already reported in ref [38].

### B-02: 2e2/h plateaus in Device A

**Claim (verbatim).** "conductance plateaus appear at integer multiples of 2e2/h in the n–n regime under high magnetic fields" (Abstract, sentence 3; Fig. 2(b,c))

**Internal evidence.** Fig. 2(c), V_L = 18.4 V (reading ±0.15 e2/h): at 9 T a sloping shoulder from ≈ 2.0 to 2.2 e2/h and a faint inflection near 3.9; at 8 T the shoulder is ≈ 2.2-2.3 and at 6 T ≈ 2.5; there is nothing at 6 e2/h or above at 5-9 T. The dashed guides, not flat regions, draw the eye to 2 and 4. The Fig. 2(b) colour map (2-14 e2/h) shows colour bands but no quantitative flatness. A flat step near 7.9 e2/h at 1 T is not discussed.

**Literature.** InSb and InAs quantization (refs [4], [6]) shows repeated flat steps; not used here as a numerical benchmark.

**Alternatives.** Landau-level or quantum-Hall edge transport in a perpendicular field (l_B ≈ 8.6 nm at 9 T, far below the 80 nm thickness); universal fluctuations or resonances giving isolated shoulders.

**Standard practice.** P-4, P-7, P-8: derivative (transconductance) plots, several gate values and fan diagram are what the claim needs.

**Strongest reading.** At 8-9 T there is a weak shoulder near 2e2/h and at most a trace of a second near 4e2/h.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** dG/dV_R versus V_R and B, showing steps at fixed conductance 2, 4, 6 e2/h.
- **Summary:** One weak shoulder near 2e2/h and a faint kink near 4e2/h do not show a series of integer-multiple plateaus.

### B-03: Plateaus absent at zero field

**Check.** At 0 T the line cut in Fig. 2(c) has no feature, and shoulders appear only at high field. The word "pronounced" overstates the 9 T curve (see B-02), and the 1 T trace does show a short step near 7.9 e2/h.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** Transconductance map versus B.
- **Summary:** Field-induced shoulders are seen; they are weak.

### B-04: Confinement subbands as cause

**Claim (verbatim).** "The observed conductance quantization is attributed to 1D subband formation arising from transverse confinement in the nanowire." (Results, p. 9)

**Internal evidence.** The support is that features appear in a narrow channel and sharpen with field. No dependence on width, gate or field angle tests subband spacing.

**Literature.** Refs [4], [6] concern InSb nanowires with different band structure.

**Alternatives.** Quantum Hall or Landau-level edge states: at 9 T the magnetic length (8.6 nm) is much smaller than the 80 × 330 nm section and µB ≈ 60, so magnetic rather than geometric confinement should set the spectrum. The same group earlier attributed plateaus in such devices to quantum Hall edge states or left their origin open [C-001]. The paper does not discuss this.

**Standard practice.** P-8, P-9, P-11: fan diagram and angle dependence.

**Strongest reading.** The shoulders may reflect one-dimensional modes, of either geometric or magnetic origin.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: p. 9, Fig. 2(c); C-001
- **Would settle it:** Plateau gate positions versus B and field angle compared with subband and Landau-level models.
- **Summary:** Magnetic (quantum Hall) confinement, the obvious alternative at 9 T, is not tested.

### B-05: Why spin splitting is unresolved

**Claim (verbatim).** "This is likely due to the resulting Zeeman splitting (ΔEZ = g*µBB) being insufficient to overcome level broadening in the wide and thick nanoribbon" (Results, p. 9)

**Internal evidence.** The paper gives g* ≈ 43 (from Device C) and a surface subband spacing of ≈ 5 meV for this geometry. Zeeman energy at 9 T: 43 × 0.0579 meV/T × 9 T ≈ 22 meV (with the model's g_s = 18.6, ≈ 9.7 meV). For 2e2/h steps with resolved subbands the broadening must be below ≈ 5 meV, so a 10-22 meV splitting would not be hidden by it; kT at 2 K is 0.17 meV.

**Literature.** None cited for this sentence.

**Alternatives.** A much smaller g in Device A; accidental degeneracy of different orbital and spin levels; non-subband origin of the shoulders.

**Standard practice.** P-11.

**Strongest reading.** Spin splitting in Device A is not seen; the reason is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 9-10, 15
- **Would settle it:** g measured in Device A by bias or angle dependence.
- **Summary:** The paper's own scales make Zeeman splitting larger than the broadening that the plateaus allow.

### B-06: Width renormalizes g and spacing

**Claim (verbatim).** "the wider dimensions lead to a renormalization of the effective g-factor and reduced subband spacing that prevents the resolution of spin splitting" (Results, p. 9)

**Internal evidence.** No g-factor or spacing was measured in Device A.

**Literature.** Pryor and Flatté find that confinement quenches orbital moment and pushes g toward 2 in III-V quantum dots [C-006]; this supports a size dependence, with wider structures closer to the bulk value, in a different material system.

**Alternatives.** Anisotropy of g with field direction and density dependence (g falls away from the Dirac point in Jeon et al. [C-003]) could also differ between devices.

**Standard practice.** P-11.

**Strongest reading.** g can depend on geometry; how it differs between A and C is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-006
- **Would settle it:** Measured g in both geometries.
- **Summary:** No measurement of g or spacing in Device A.

## Group B summary

- Verdicts: 0 Supported, 2 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03
- Registry changes made in this phase: splits or merges, or none (none)
