# Group C: comparison with transport

### C-01: Resistive tail read as vortex creep

**Check.** Fig. S3 shows tails that widen with field, the usual signature of flux creep or flow. A resistive tail can also come from inhomogeneity, which was not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A field-broadened tail is consistent with vortex motion.

### C-02: Extent of the tail at 0.5 T

**Check.** Fig. S3d-f: the 0.5 T curves leave the noise floor near 0.88, 0.92 and 0.95 Tc.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the plotted data.

### C-03: Use of the 0.5 T window for the FMR data

**Claim (verbatim).** "Since the vortex state is highly hysteretic, it is justified to use this field value for the discussion of the vortex-creep regime in the FMR experiments." (p. 8)

**Internal evidence.** Asserted. Resonance fields run from about 40 mT at 5 GHz to 361 mT at 20 GHz (Fig. S1c), never 0.5 T. At 0.1 T the tails are much narrower (down to about 0.94, 0.965, 0.975 Tc, Fig. S3d-f) than at 0.5 T.

**Literature.** No source is cited.

**Alternatives.** Trapped flux from a previous sweep could remain at lower field, but its density and mobility then differ from a 0.5 T field-cooled state measured with 1 mA.

**Standard practice.** The vortex state would be determined at the fields and history of the FMR run (P-23).

**Strongest reading.** 0.5 T gives the widest tail of those measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S1c; paper: Fig. S3d-f
- **Would settle it:** Transport with the FMR field history, at the resonance fields, or resistance measured during FMR.
- **Summary:** The window used is the widest one, at a field the FMR data never reach.

### C-04: Enhancement coincides with the creep regime

**Claim (verbatim).** "The enhancement coincides with the finite-resistance vortex-creep regime of the Nb layers" (abstract; Fig. 3)

**Internal evidence.** Fig. 3 overlays two curves, each divided by its own Tc: FMR onset (5.5, 7.2, 7.9 K) and transport at 0.5 T (6.22, 6.58, 7.06 K). Converted to kelvin, the damping peaks are at about 5.2, 7.0 and 7.7 K (peak T/Tc times FMR Tc, ±0.1 K from the reading; an error in the FMR Tc cancels in this product, and Fig. S4 labels a 7.7 K data set). The 0.5 T tails span about 5.48-6.22, 6.05-6.58 and 6.71-7.06 K. No peak lies in its tail. At 5.2 K the 30 nm film is at zero resistance at every measured field; at 7.0 K the 45 nm film is normal at every measured field; at 7.7 K the 70 nm film is normal above about 0.22 T, in a resistive tail between about 0.1 and 0.22 T, and at or near zero resistance below that.

**Literature.** No outside source is needed.

**Alternatives.** The offset may be thermometry or patterning differences, or field. A field shift cannot explain 45 nm (above the zero-field transition) and has the wrong sign for 30 nm. The paper notes that the two Tc differ and normalizes each, which assumes the answer.

**Standard practice.** Both quantities would be measured on one temperature scale at the same fields (P-4, P-13, P-23).

**Strongest reading.** Each quantity changes somewhere below its own transition temperature. Their overlap in temperature and field is not established; for 70 nm it could hold over a limited range of fields.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Fig. S2; paper: Fig. S3a-f
- **Would settle it:** Simultaneous resistance and linewidth on the same chip, at the resonance fields.
- **Summary:** In kelvin the damping peaks fall outside the 0.5 T resistive tails of all three samples.

### C-05: Excess disappears into the pinned state

**Claim (verbatim).** "and disappears upon cooling into the pinned vortex state" (abstract)

**Internal evidence.** In all three samples the excess over αn is gone at lower T (Fig. 3). Whether the state there is the pinned one rests on the alignment of C-04: in kelvin the 30 nm peak itself sits where transport shows zero resistance.

**Literature.** Lower damping at low temperature is what quasiparticle freeze-out gives [C-001].

**Alternatives.** Gap opening reduces spin absorption with no reference to vortices.

**Standard practice.** Pinning would need to be shown at the FMR fields and frequencies; at GHz frequencies vortices oscillate even when dc creep is absent, which the paper does not address (P-23).

**Strongest reading.** The excess disappears on cooling.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Fig. 3; paper: Fig. S3; C-001
- **Would settle it:** The same measurement as for C-04.
- **Summary:** The excess vanishes on cooling; the link to pinning is not shown.

### C-06: Magnitude follows the dissipative transport

**Claim (verbatim).** "Third, its magnitude follows the dissipative transport properties over a broad range of Nb thicknesses." (p. 3)

**Internal evidence.** Fig. 3: R/Rn rises monotonically over five decades up to Tc, while the excess damping is present at one or two points and is back at or below zero nearer Tc (0.98-0.99) where R/Rn is largest below the jump. The peak sizes are 17, 17 and 12 % while the tail widths differ by more than a factor of two. No correlation is quantified.

**Literature.** No source is cited.

**Alternatives.** Two features that each lie below a Tc will look related on normalized axes.

**Standard practice.** A plot of excess damping against resistance, with errors, would test it (P-15).

**Strongest reading.** Both have structure below Tc.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a-c
- **Would settle it:** Excess damping plotted against flux-flow resistance at matched temperature and field.
- **Summary:** Damping falls back where the resistance is still rising.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-03
- Registry changes made in this phase: none
