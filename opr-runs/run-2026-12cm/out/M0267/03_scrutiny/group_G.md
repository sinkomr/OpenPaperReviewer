# Group G: Energy-storage estimate

### G-01: Breakdown field up to 19.7 MV/cm

**Check.** 13.6 × 5.8/4 = 19.7. A secondary source quotes Wang's relation as 1.36 (Eg/4)^α V/nm with α = 1 above 4 eV [C-009]; the original's abstract does not state it [C-016]. It is an intrinsic bound, and real films would break down lower.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The formula matches the published relation for insulators and the value is stated as an ideal bound.

### G-02: Emulated Ue values at 3, 5, 7 MV/cm

**Claim (verbatim).** "Supposing the maximum polarization is reached at E = 3, 5, and 7 MV cm-1, our preliminary estimation shows that the maximum theoretical Ue = 138.9, 231.4, and 323.9 J cm-3, respectively" (Sec. 2.3, p. 12; Fig. S11)

**Internal evidence.** No switching field of DyScO3 is measured or calculated. The curves place the transition at about 0.7 Em for each chosen Em, with a shape borrowed from PbZrO3, the polarization from C-03 and zero loss. Calculation: U ≈ E_sw × Pmax plus a small linear term, so dU/dE_sw ≈ 0.65 C m⁻² ≈ 65 J cm⁻³ per MV cm⁻¹. A linear dielectric with εr = 15-30 stores ½ε0εrEm² = 33-65 J cm⁻³ at 7 MV cm⁻¹.

**Literature.** Ref. 42 reports PbZrO3 thin films with a ferrielectric state and anisotropic critical fields [C-017]; nothing links its transition slope to DyScO3.

**Alternatives.** If the switching field exceeds Em or Eb, as the Introduction suggests for bulk, no transition occurs and U is the linear value.

**Standard practice.** Calculate the switching field, or label the figure as an illustration. (P-5, P-11)

**Strongest reading.** An illustration: if DyScO3 switched losslessly near 2-5 MV cm⁻¹ with Pmax = 65 µC cm⁻², it would store a few hundred J cm⁻³.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-03
- **Basis:** paper: Sec. 2.3, p. 12; paper: Fig. S11; paper: Sec. 1, p. 4; C-017
- **Would settle it:** A measured, or first-principles, critical field and loop for DyScO3.
- **Summary:** The switching field, which sets the answer, is chosen by hand.

### G-03: Ue limit 299.8 J/cm3 at 7 MV/cm

**Claim (verbatim).** "our evaluation yields that the theoretical limit of energy-storage density is up to Ue ≈ 299.8 J cm-3 at 7 MV cm-1" (Abstract, p. 2; Sec. 2.3, p. 13; Fig. 5a,b)

**Internal evidence.** The curve DSO-3 assumes a sharp transition near 5 MV cm⁻¹ to Pmax = 65.4 µC cm⁻². Calculation: the upper bound for that Pmax and Em is the rectangle Pmax × Em = 458 J cm⁻³ and the linear-dielectric value is 33-65 J cm⁻³; the result can fall anywhere between, set by the assumed switching field. So 299.8 is neither an upper limit nor a prediction. The paper elsewhere quotes 323.9 and, with P = 112.5, 557.4 as "maximum" values. The Fig. 5 caption does say the figure assumes ideal efficiency and insulation.

**Literature.** No source gives a DyScO3 critical field.

**Alternatives.** Not applicable.

**Standard practice.** A computed or measured switching field with uncertainty propagation. (P-5, P-6, P-11)

**Strongest reading.** A hypothetical value under stated ideal assumptions, not established as attainable or as a bound.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** G-02
- **Basis:** paper: Sec. 2.3, pp. 12-13; paper: Fig. 5; paper: Sec. 1, p. 4
- **Would settle it:** Measured or computed E-induced transition field and polarization in DyScO3.
- **Summary:** The value follows from assumed switching field, polarization and zero loss; it is not a limit.

### G-04: Doubled Ue with P = 112.5

**Claim (verbatim).** "If taking the maximumly estimated value of P = 112.5 μC cm-2, the energy density will close to be doubled, with Ue = 557.4 J cm-3 at 7 MV cm-1" (Sec. 2.3, p. 12)

**Internal evidence.** The input 112.5 should be 95.5 by the paper's stated coefficient (C-02). The loop assumptions of G-02 apply.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** As G-02. (P-6)

**Strongest reading.** None beyond an illustration.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-02, G-02
- **Basis:** paper: Sec. 2.1, p. 10; paper: Sec. 2.3, p. 12
- **Would settle it:** As G-03.
- **Summary:** It uses a polarization that is arithmetically wrong, in the same assumed loop.

### G-05: Scaling coefficient 1.13 times that of relaxors

**Claim (verbatim).** "the scaling coefficient of Ue with the maximum electric field for DyScO3 is estimated to be 1.13 times that of the best-performance relaxor ferroelectrics" (Abstract, p. 2; Sec. 2.3, p. 13; Fig. 5c)

**Internal evidence.** 41.2 = (299.8 − 135)/(7 − 3) J cm⁻² MV⁻¹ from the three constructed loops; because the switching field was scaled with Em, the slope is a property of the recipe. 36.5 is a fit through many relaxor films (41.2/36.5 = 1.13), a baseline above which the paper itself lists exceptions, so it is not "the best". The 261 J cm⁻³ film at 6.9 MV cm⁻¹ quoted on p. 3 (ref. 7) is not plotted and lies well above that line (about 193 there). In U/Em, not the same quantity as a slope, Sm-BFBT (about 152 at 3.5 MV cm⁻¹, Fig. 5c) already equals DyScO3 (about 43).

**Literature.** (Al,Sc,B)N in Fig. 5c is itself a calculated value of 308 J cm⁻³ [C-015].

**Alternatives.** Not applicable.

**Standard practice.** Compare like with like: measured recoverable Ue and efficiency. (P-5, P-6)

**Strongest reading.** The constructed curve has a slope 13% above a relaxor trend line.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** G-03
- **Basis:** paper: Sec. 2.3, p. 13; paper: Fig. 5c; C-015
- **Would settle it:** Measured recoverable Ue of a DyScO3 capacitor at several fields.
- **Summary:** Three self-constructed points are compared with a fit through measured devices; the slope is fixed by the construction.

### G-06: Outperforms nearly all reported data

**Claim (verbatim).** "the storage performance of DyScO3 can be much higher than nearly all the reported data" (Sec. 2.3, p. 13)

**Internal evidence.** The comparison points are mostly measured with efficiencies near 80%; DyScO3 has no measured point. A calculated nitride (308) is above the DyScO3 line at 6 MV cm⁻¹.

**Literature.** [C-015].

**Alternatives.** None.

**Standard practice.** As G-05. (P-5)

**Strongest reading.** None for a real capacitor.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** G-03
- **Basis:** paper: Fig. 5c; C-015
- **Would settle it:** As G-05.
- **Summary:** Hypothetical lossless values are set against measured devices.

## Group G summary

- Verdicts: 1 Supported, 0 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
