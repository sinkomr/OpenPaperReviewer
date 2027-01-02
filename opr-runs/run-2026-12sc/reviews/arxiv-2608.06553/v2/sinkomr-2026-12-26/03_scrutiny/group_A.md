# Phase 3: Group A: Devices, measurement and controls

### A-01: Kinetic inductance probes stiffness

**Claim (verbatim).** "Using lumped-element resonators with inductor wires oriented relative to an in-plane magnetic field, we directly probe the superfluid stiffness via the kinetic inductance." (Abstract)

**Internal evidence.** Eqs. 1–3 are consistent: with f ∝ (Lg+Lk)^(-1/2) and Lk ∝ 1/D, Δf/f = (α/2) ΔD/D to first order. Table S1 inductances reproduce the measured frequencies (0°: 1/(2π√(1.190 nH × 0.652 pF)) = 5.71 GHz). α is not printed; Table S1 gives about (1.190−0.254)/1.190 = 0.79 for 0° and 0.64 for 45°, consistent with the ratio of Fig. 4 to Fig. 2.

**Literature.** Standard kinetic-inductance method; Ref. [28] uses the same observable [C-001].

**Alternatives.** A frequency shift could come from the capacitor, substrate or vortices; the Al/GaAs devices of the same geometry show only a small quadratic shift (Fig. S4).

**Standard practice.** α should be stated (P-2); this is a gap of reporting only.

**Strongest reading.** The resonance shift measures the change in the total (Al plus 2DEG) stiffness of the wire.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 1–3; Table S1
- **Summary:** Method is standard and the numbers are consistent.

### A-02: Frequency shift probes diagonal stiffness

**Check.** Eq. 3 follows from the definitions above it; the wire geometry fixes which component is probed. α is not quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from Eqs. 2 and 3.

### A-03: Residual out-of-plane field

**Claim (verbatim).** "we employ a robust and reproducible protocol, whose reliability we have verified through extensive consistency checks, such that the out-of-plane component of the magnetic field is ≲ 5 − 10 µT" (p.2)

**Internal evidence.** Fig. S3 shows B⊥ sweeps with a clear frequency maximum for selected fields on one resonator. No step size, fit uncertainty of the maximum or repeat measurement is given, and the "consistency checks" are not shown. The sweep axis spans about −0.5 to 1 mT.

**Literature.** No outside source needed.

**Alternatives.** A larger residual field would mainly add vortices in wide ground-plane areas; the field-cooling step at every point limits hysteresis.

**Standard practice.** A stated resolution of the maximum and one repeat sweep would normally accompany the number (P-4).

**Strongest reading.** The protocol nulls B⊥ at each point; the 5–10 µT figure is asserted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI III, Fig. S3
- **Would settle it:** Give the B⊥ step, the uncertainty of the fitted maximum and a repeat sweep.
- **Summary:** Protocol shown; the stated residual and the checks are not.

### A-04: No vortices in the inductor

**Check.** Order of magnitude: entry field of a narrow strip is of order Φ0/w² = 2.07×10⁻¹⁵ Wb / (4×10⁻⁷ m)² ≈ 13 mT for the widest wire, about a thousand times the stated residual of 10 µT.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Estimated entry field far exceeds the residual field.

### A-05: Vortex dissipation bypassed

**Claim (verbatim).** "By utilizing lumped-element microwave resonators, we intrinsically bypassed vortex-driven dissipation with the narrow inductor wires" (Summary, p.7)

**Internal evidence.** The Al/GaAs devices of the same geometry keep Qi near 10^4 at low field and above 10^3 over most of the range to 0.6 T (Fig. S4), so vortex loss does not explain the fall of Qi to about 10^2 in Al/InAs.

**Literature.** Ref. [30] reports vortex inductance measurements on Al/InAs heterostructures in a field with an in-plane component [C-008].

**Alternatives.** Vortices in the capacitor or ground plane, pinned differently on InAs than on GaAs, are limited by the B⊥ compensation and pinning sites; no direct test is shown.

**Standard practice.** Field-cooled compensation at every point meets the usual practice (P-8).

**Strongest reading.** Vortices in the inductor are not the source of the effect.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S3, S4
- **Summary:** Width estimate and control make vortex loss an unlikely cause.

### A-06: Control shows weak quadratic response

**Check.** Fig. S4(a,c,e) shows smooth, roughly quadratic shifts to 0.6 T of at most about 7 ‰, against about 10 ‰ by 0.1 T in Al/InAs. No fit to B² is shown. Fig. 2(g) reads about −0.6 ‰ at 0.2 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Control data show the stated small, smooth shift.

### A-07: Control film thickness

**Claim (verbatim).** "The microwave resonators were fabricated using 8 nm-thick epitaxially grown Al on a GaAs substrate." (p.3)

**Internal evidence.** SI IV states "10 nm-thick Al epitaxially grown on top of an intrinsic GaAs substrate" for the same reference devices. The two statements cannot both be right. The heterostructure has 5 nm Al.

**Literature.** No outside source needed.

**Alternatives.** A typo in one of the two places.

**Standard practice.** The control film thickness matters because orbital depairing of a thin film grows with thickness.

**Strongest reading.** A control with thinner than 10 nm Al exists; its thickness is ambiguous.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.3 versus SI IV
- **Would settle it:** State the thickness from growth or TEM records.
- **Summary:** Main text says 8 nm, SI says 10 nm.

### A-08: Not attributable to pair breaking

**Claim (verbatim).** "Clearly for the Al/InAs sample, the strong anisotropic suppression observed in Fig. 2(a-f) for in-plane field perpendicular to the current cannot be attributed to pair-breaking effects." (p.3)

**Internal evidence.** The control removes the 2DEG, so it tests pair breaking and vortices in an Al film and the circuit, not pair breaking in the proximitized 2DEG. The model the paper uses is itself field-induced pair breaking in the 2DEG, followed by gaplessness.

**Literature.** Ref. [28] also separates Al and InAs contributions, using a two-component model [C-001].

**Alternatives.** Anisotropic reduction of the induced gap with SOC while still fully gapped is not tested by the control. The control Al is also thicker (8 or 10 nm against 5 nm), which makes its orbital depairing an overestimate, so this does not weaken the exclusion of Al depairing.

**Standard practice.** An Al-only control is good practice and is present (P-3).

**Strongest reading.** The strong suppression does not arise from depairing of the Al film or from the circuit; it involves the 2DEG.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S4; p.3
- **Would settle it:** Say "pair breaking in the Al parent", or compare with a gapped-2DEG calculation without quasiparticles.
- **Summary:** Control excludes Al-film effects, not all 2DEG pair breaking.

### A-09: Not explained by orbital pair breaking alone

**Claim (verbatim).** "the resonance frequency exhibits a non-monotonic and strongly anisotropic evolution that cannot be explained by orbital pair breaking alone." (Abstract)

**Internal evidence.** In the sense of smooth orbital depairing of the Al parent this is shown: the Al/GaAs shift is small, smooth and weakly anisotropic (Figs. S4, S5), while Al/InAs shows an abrupt suppression over 30–100 mT. The wording should not be read as excluding orbital mechanisms in the 2DEG: the paper's own orbital Fulde–Ferrell scenario fits as well as the others (p.7).

**Literature.** Ref. [28] reports a similar abrupt anisotropic suppression [C-001].

**Alternatives.** Vortices: excluded to the degree of A-05.

**Standard practice.** Al-only control present (P-3).

**Strongest reading.** As written, for orbital depairing of the parent film.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, S4
- **Summary:** Al-only devices do not reproduce the abrupt anisotropic drop.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02, A-06, A-09
- Registry changes made in this phase: none
