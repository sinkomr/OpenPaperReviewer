# Group A: samples, measurement and superconducting parameters

### A-01: Stack isolates the Nb contribution

**Claim (verbatim).** "This symmetric sample design minimizes spin-backflow asymmetries and isolates the contribution of the Nb to the effective Gilbert damping." (p. 1)

**Internal evidence.** Nothing is measured to show it. The stack (Fig. S1a) is Ta/Pt/Nb/Py/Nb/Pt: Ta/Pt below and Pt above, both strong spin sinks behind the Nb.

**Literature.** Jeon et al. report that in stacks with strong spin-orbit sinks behind Nb, spin currents are larger below Tc than above it [C-002], so the sinks are part of the response.

**Alternatives.** Damping changes can come from the Nb, the Pt sinks seen through the Nb, the Py itself (field inhomogeneity, C-010) or the interfaces. No Nb-free or Pt-free reference separates them.

**Standard practice.** A reference film without sinks and one with an insulating spacer is the usual way to isolate one layer's contribution (P-5).

**Strongest reading.** The two Nb layers are nominally equal, which reduces top/bottom asymmetry.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1a; paper: p. 1; C-002
- **Would settle it:** Damping of Py with and without the Nb layers, and with and without the Pt sinks, over the same temperatures.
- **Summary:** Equal Nb thickness is shown; isolation of the Nb contribution is not.

### A-02: Lorentzian extraction of Hr and linewidth

**Check.** Fig. 2a shows a resonance well described by Eq. (S1), a standard symmetric plus antisymmetric form.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard line-shape fit, shown to work at 9 K.

### A-03: Linear-in-frequency extraction of the damping

**Claim (verbatim).** "The effective Gilbert damping parameter αeff is extracted using the standard linear relation" (p. 2; Fig. S4)

**Internal evidence.** Linear fits look good at 9.0 and 7.7 K. My reading of Fig. S4 gives slopes 0.455 and 0.515 mT/GHz, i.e. α of about 13.4e-3 and 15.2e-3 (γ/2π = 29.5 GHz/T), consistent with Fig. 2b. At 4.0 K the intercept rises from 0.65 to 3.95 mT and the slope nearly halves.

**Literature.** The relation is standard. Jeon et al. show that Meissner screening and trapped flux in thick (about 100 nm) Nb/Py/Nb add superconductivity-induced linewidth; for Nb of 60 nm or less they report linewidth narrowing monotonically below Tc and only small field shifts [C-010], so the size of the effect in these films is open.

**Alternatives.** Each frequency is measured at a different resonance field (40 to 361 mT, Fig. S1c), so vortex density, Meissner field and even whether Nb is superconducting (Fig. S3) change along one fit. A field-dependent broadening then changes the fitted slope without any change in Gilbert damping. Nothing in the paper excludes this.

**Standard practice.** One would fit at matched field states, report the intercept against temperature, or use a second geometry (P-8, P-21, P-22).

**Strongest reading.** Above Tc the slope is a sound damping measure; below Tc it is an effective slope that may contain field-dependent broadening.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. S1c; paper: Fig. S3; paper: Fig. S4; C-010
- **Would settle it:** Linewidth against temperature at fixed frequency and field for all temperatures and samples, with the intercepts of every fit.
- **Summary:** Sound above Tc; in the superconducting state the slope mixes field-dependent effects.

### A-04: FMR-derived critical temperatures

**Claim (verbatim).** "from which the critical temperature Tc = 7.9 (7.2, 5.5) K is extracted for tNb = 70 (45, 30) nm." (p. 2; Fig. S2)

**Internal evidence.** Tc is taken from the onset of H_an^SC. The 45 nm trace jumps between 0 and 3 mT from 7.0 to 7.5 K and the 30 nm trace scatters by about 1 mT from 5.0 to 5.8 K. No criterion or uncertainty is given.

**Literature.** The transport data of the same paper give zero-field transitions of 8.00, 6.85 and 6.38 K (Fig. S3a-c, my reading, ±0.02 K).

**Alternatives.** The FMR values are 0.1 K below transport for 70 nm, 0.35 K above for 45 nm and 0.9 K below for 30 nm. A field suppression lowers Tc, so it cannot put the 45 nm value above the zero-field transport one. Thermometry or sample differences are possible and not discussed.

**Standard practice.** An onset criterion, an uncertainty and a thermometer check between the two setups would be expected (P-3, P-4).

**Strongest reading.** H_an rises somewhere near the quoted temperatures, to within a few tenths of a kelvin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S2; paper: Fig. S3a-c
- **Would settle it:** Resistance measured in situ on the FMR chip, or Tc from both methods with one thermometer.
- **Summary:** Approximate onsets only; they disagree with transport in both directions.

### A-05: Field suppression of the transport Tc

**Check.** Fig. S3a-c gives Tc(0) minus Tc(0.5 T) of 6.38−6.22 = 0.16 K (30 nm), 6.85−6.58 = 0.27 K (45 nm) and 8.00−7.06 = 0.94 K (70 nm). Only the 70 nm sample lies in 0.5 to 1 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3a-c
- **Would settle it:** Tabulate Tc(H) for each sample.
- **Summary:** Two of the three samples shift by under 0.3 K.

### A-06: Coherence length of the 30 nm film

**Check.** sqrt(Φ0/(2π × 1.15 T)) = 16.9 nm recomputes. The value is for 2 K on an unpatterned film whose R(H) has two steps (Fig. S5); this does not change the order of magnitude.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Arithmetic correct; it is a 2 K value from one film.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04, A-06
- Registry changes made in this phase: none
