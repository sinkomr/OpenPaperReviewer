# Phase 3: Group E: Model, energy scales and surface-state attribution

### E-01: Conduction through surface states (title)

**Claim (verbatim).** "Quantized Conductance through Surface States" (Title)

**Internal evidence.** The title attributes the quantization to surface states. The paper says "a direct separation of surface and bulk contributions is not established" (p. 4). No measurement is surface-sensitive: no Aharonov-Bohm, thickness or angle dependence, or simulated conductance compared with data. The model is a 30 × 30 nm wire with the field along z; devices are 100-330 nm. The energy window argument holds only near the Dirac point, but Device A plateau cuts are taken at V_L = 18.4 V, far on the n side.

**Literature.** Kaladzhyan and Bardarson give quantized surface-state conductance in a Weyl wire model with flux along the axis, not a perpendicular field [C-005]. Surface-state interference in Cd3As2 wires has been reported with field along the wire (ref [26]) [C-009].

**Alternatives.** Bulk subbands, bulk Landau levels, quantum Hall edge states (ref [38]'s reading) [C-001].

**Standard practice.** P-8, P-9, P-11: a surface-specific observable.

**Strongest reading.** The model permits surface modes; the measurements do not identify them.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: title, p. 4, pp. 9-10; C-001
- **Would settle it:** Field-angle and thickness dependence, or Aharonov-Bohm periodicity in the same devices.
- **Summary:** The title states a surface-state origin that no measurement tests and the text says is not established.

### E-02: Simulation: only surface subbands in the bulk gap

**Claim (verbatim).** "Due to transverse confinement, the bulk states acquire a sizable energy gap (indicated by the horizontal dashed line A), while the topological surface modes persist within this bulk gap." (Results, p. 9; Fig. 2(d))

**Internal evidence.** Fig. 2(d) shows bands split into a low set and a dense set; labels mark "surface state" below line A. No wavefunctions or localisation measure are shown, and the field value for the panel is not stated. The simulated section is 30 × 30 nm.

**Literature.** The Hamiltonian and parameters are those of Jeon et al. [C-003]; conversion of units checks.

**Alternatives.** The low-energy modes could be quantized bulk states of a 30 nm wire.

**Standard practice.** P-11, P-14: probability density of the low modes and dependence on size.

**Strongest reading.** The model has discrete low-energy modes below a denser set; their surface character is asserted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Note S2
- **Would settle it:** Cross-sectional probability densities of the modes.
- **Summary:** Surface character of the modes is labelled, not shown.

### E-03: Spacing scaling across devices

**Claim (verbatim).** "for the thicker nanowire devices (Devices A and B), the larger transverse dimensions lead to smaller subband spacing" (Results, p. 13)

**Internal evidence.** Perimeters: C (200 × 50 nm) 500 nm; A (330 × 80) 820 nm; B (diameter 100 nm) 314 nm. With h v_F/P at 1e6 m/s: C 8.3 meV, A 5.0 meV, B 13 meV. So B should have the largest spacing of the three, not a smaller one than C. B is also not "thicker" in perimeter, and the paper elsewhere explains B's spin resolution by its larger spacing (p. 13).

**Literature.** None needed.

**Alternatives.** The sentence may have meant cross-sectional thickness; the stated scaling is with the relevant transverse dimension.

**Standard practice.** P-1, P-11.

**Strongest reading.** The ordering holds for A relative to C only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 11-13, estimate h v_F/P
- **Would settle it:** Corrected sentence with spacings for all three devices.
- **Summary:** Device B has a smaller perimeter than C, so its spacing is larger, not smaller.

### E-04: Energy estimates for 300 x 80 nm

**Check.** h v_F/P = 4.14e-15 eV s × 1e6 m/s / 760 nm = 5.4 meV and πħv_F/80 nm = 26 meV recompute. The SI model's own A = 0.275 eV nm gives v_F = A/ħ = 4.2e5 m/s near the node, which would give 2.3 and 11 meV; Jeon et al. measure 9.4e5 m/s at higher energy [C-003]. A 330 × 80 nm ribbon has P = 820 nm, not 760.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10, Note S2; C-003
- **Would settle it:** One stated v_F used in both.
- **Summary:** Arithmetic is right for v_F = 1e6 m/s; the model used elsewhere implies a value 2.4 times smaller.

### E-05: Simulations support unresolved spin splitting and surface origin

**Claim (verbatim).** "Numerical simulations suggest that these features represent unresolved spin split subbands due to the smaller subband spacing in wider channels, and support the interpretation that the observed quantization may originate from surface-state-dominated conduction." (Abstract, sentence 4)

**Internal evidence.** Fig. 2(d) is a band structure only. No simulation compares widths, so "smaller subband spacing in wider channels" is a scaling estimate; spin splitting unresolved is contradicted in scale by the paper's own g (B-05). The SI says conductance is obtained in the Landauer formalism, but no simulated conductance is shown. The paper words the surface origin as "may".

**Literature.** Kaladzhyan and Bardarson support surface-mode quantization in principle, in a Weyl model without Zeeman term in this setting [C-005].

**Alternatives.** As in E-01.

**Standard practice.** P-11, P-14: simulated G(E) at the measured field and widths.

**Strongest reading.** A surface-mode model is one possible description; the simulations shown do not test either the unresolved-spin explanation or the origin.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(d), Note S2
- **Would settle it:** Simulated conductance versus energy for the device widths at 9 T.
- **Summary:** Band structure of a small wire permits, but does not support, the interpretation.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02, E-03
- Registry changes made in this phase: splits or merges, or none (none)
