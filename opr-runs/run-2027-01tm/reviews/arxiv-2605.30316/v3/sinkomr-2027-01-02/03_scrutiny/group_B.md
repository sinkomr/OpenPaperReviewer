# Phase 3: Group B: Quarter-metal magnetization and model

### B-01: Magnetization mapped in 3-15 layers

**Claim (verbatim).** "to map the orbital magnetization of electron-doped rhombohedral graphene devices ranging in thickness between 3 and 15 layers" (Abstract)

**Internal evidence.** Fig. E1 and Fig. 1 show gate-dependent fringe-field maps for all six layer numbers. Calibrated magnetization is given for 6, 13 and 4 layers only, and the signal includes the spin moment, about 1 µB per carrier, which is small against the peak values.

**Literature.** Method as in [24] [C-018].

**Alternatives.** Electric-field pickup is subtracted (Fig. S2) and is linear, unlike the sharp diagonal features.

**Standard practice.** One device per layer number for most (P-9); the shared phenomenology serves as replication.

**Strongest reading.** As written, as a map of fringe field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1a,b, E1a-f
- **Summary:** ΔB phase diagrams are shown for 3, 4, 5, 6, 13 and 15 layers.

### B-02: Magnetization peaks at finite density

**Claim (verbatim).** "Magnetization within the quarter metal phases peaks at finite density" (Abstract)

**Internal evidence.** Fig. 1c,d show sharp maxima at n_e ≈ 1.5 (6L) and 2.5×10^12 cm^-2 (13L); Fig. E1 shows the same ridge in the other devices.

**Literature.** Consistent with the 9.5 µB per electron reported at high density in five layers [C-002].

**Alternatives.** A position-dependent calibration sign cannot create a peak at fixed position.

**Standard practice.** Six layer numbers (P-9).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c,d; Fig. E1
- **Summary:** Seen in every layer number measured and in calibrated line cuts for 6L and 13L.

### B-03: Peak consistent with the ring of fire

**Claim (verbatim).** "consistent with concentration of the Berry curvature in a finite-momentum ‘ring of fire’" (Abstract)

**Internal evidence.** The calculated self-rotation moment is concentrated on a ring (Fig. 1f,g) and the model M rises faster at high density (Fig. 1h). The model M is monotonic: it has no peak. At n_e = 2.5×10^12 cm^-2 it reads 4.8×10^12 µB cm^-2, against 25×10^12 in Fig. 1d, a factor of 5.2; adding 1 µB of spin per carrier (2.5×10^12) gives 7.3×10^12, still a factor of 3.4. The paper says it compares Fig. 1h with Figs. 1c-d but does not mention the difference in size. The calculation is at D = 0.9 V/nm, the 13L line cut near 0.72-0.78 V/nm. The paper attributes the fall after the peak to leaving the quarter metal, so the peak position is set by the phase boundary.

**Literature.** The ring of Berry curvature is established in the band-structure works cited [C-004, C-005].

**Alternatives.** Exchange enhancement, absent from the Hartree model, could change both size and density dependence. Nothing in the paper tests this.

**Standard practice.** A comparison of theory with data at the same D, with both on one axis (P-7).

**Strongest reading.** The growth of magnetization with density inside the quarter metal is qualitatively what occupation of high-Berry-curvature states predicts. The size and the peak are not reproduced.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d,h; p. 3; C-004; C-005
- **Would settle it:** The model evaluated along the measured (n_e, D) trajectory with interaction renormalization, overlaid on Fig. 1d.
- **Summary:** The model reproduces a rise with density, but not the peak, and is about five times smaller than the 13L data.

### B-04: Bulk magnetization of order 10 µB in all layers

**Claim (verbatim).** "The fringe fields peak at finite ne with maximal bulk magnetization of order 10 Bohr magnetons per electron (Fig. E2)." (p. 3)

**Internal evidence.** Fig. E2a,b give about 11 µB per carrier (6L, 13L); Fig. 2d uses a 0-8 scale for 4L. No calibrated values are given for 3, 5 or 15 layers, and no uncertainty.

**Literature.** 9.5 µB per electron in five layers elsewhere [C-002].

**Alternatives.** None for the order of magnitude where shown.

**Standard practice.** P-2.

**Strongest reading.** Of order 10 µB per electron in 4, 6 and 13 layers.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3; Figs. 2d, E2
- **Would settle it:** Calibrated peak values with uncertainties for 3, 5 and 15 layers.
- **Summary:** Stated for all layer numbers; calibrated ring-of-fire values are shown for 6 and 13 layers, with 4 layers at a 0-8 scale.

### B-05: Drop at low density

**Check.** Fig. 1d dips to about -2.5×10^12 µB cm^-2 near n_e = 1.0×10^12; Fig. 1c dips slightly. A sign change is predicted for this system [C-012].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1c,d
- **Summary:** Visible in both line cuts.

### B-06: Model contributions rise at high density

**Check.** Both curves steepen above n_e ≈ 2×10^12 cm^-2. Eqs. S15 and S16 agree with the wave-packet result for self-rotation and centre-of-mass terms [C-017] (checked by rewriting them with inter-band velocity matrix elements).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1h; Eqs. S15, S16; C-017
- **Summary:** Fig. 1h shows it; the expressions match the standard theory.

### B-07: Fall after the peak from leaving the quarter metal

**Check.** The valley-unpolarized half metal at higher density is established in trilayers [C-003] and quantum oscillations in Fig. E3b show the degeneracy change in 4L. For 6L and 13L it is inferred.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; paper: Fig. E3b
- **Summary:** Matches the established half-metal/quarter-metal sequence.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
