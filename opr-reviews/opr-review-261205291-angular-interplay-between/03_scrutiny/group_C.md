# Group C: Angle-resolved rectification map (Fig. 2)

Passages re-read: Sec. II.B (pp. 5–6), Fig. 2 rendered at 250 dpi, Fig. 3(c,e), Methods B.

### C-01: Vector-current synthesis yields a meaningful two-dimensional map

**Claim (verbatim).** "a continuously rotating in-plane a.c. vector current, Ia.c.(ϕ, t) = |I0|[sinϕx̂+cosϕŷ]sin(ωt), is synthesized by coherently superposing two orthogonal a.c. currents with the same frequency and phase … This configuration eliminates the need for complex device geometry and yields a two-dimensional rectification map" (Sec. II.B, pp. 5–6)

**Internal evidence.** Methods B describe two Keithley 6221 sources at 10 kHz synchronised by an external trigger, the components Ix = I0 sinϕ sin ωt and Iy = I0 cosϕ sin ωt, and the reconstruction V∥ = Vx sinϕ + Vy cosϕ. This is a clear and repeatable recipe. What is not shown in the main text: (a) that the two sources stay phase-locked at the 1 mA level into a nonlinear, switching load (a phase error makes the net current trace an ellipse, not a line); (b) the current distribution in the disc, which equals a uniform field along ϕ only near the centre and depends on ϕ near the contacts; (c) device dimensions and which contacts sense Vx and Vy (P-24, P-25, P-26). The current is not "continuously rotating": for each ϕ a fixed-direction a.c. current is applied, in 10° steps (Methods B).

**Literature.** The same technique was used in [22] [C-005] on Nd0.8Sr0.2NiO2, with control measurements on gold films and a ring-shaped device to exclude geometric artefacts; such controls are not shown here.

**Alternatives.** Angular structure from the contact layout: at ϕ = 0° or 90° the whole current passes through one contact pair, at ϕ = 45° each pair carries I0/√2 ≈ 0.71 I0. Any threshold set at the contacts (current crowding at the junction of a contact arm and the disc, [C-002]) then varies with ϕ with fourfold symmetry, and any difference between the two pairs adds a twofold term. Supplementary Section S4 may treat this; it was not available.

**Standard practice.** For multi-terminal angle-resolved transport: a current-distribution calculation or a reference device of an isotropic film in the same geometry, and checks that results do not depend on which contacts are used (P-26).

**Strongest reading.** A well-defined, reproducible scan of nominal current direction and amplitude is achieved; that ϕ is the local current direction in the region that sets the rectification threshold is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a); Methods B; C-002; C-005
- **Would settle it:** the same vector-current rectification and Ic(ϕ) scans on an isotropic reference superconductor (for example an NbN or Nb film) patterned into the identical eight-terminal disc.

### C-02: Two distinct rectification windows

**Claim (verbatim).** "Intriguingly, two distinct rectification windows are resolved, both strongly anisotropic, bounded by dashed curves in Fig. 2(c)." (Sec. II.B, p. 6)

**Internal evidence.** Fig. 2(c) shows a single sinuous band of nonzero Vd.c. in the 600–1000 μA range whose lower edge dips to about 640 μA near ϕ ≈ 90° and 270° and rises to about 950 μA near 40°, 150°, 210° and 320°. Dashed curves drawn on the map divide it into two windows, but the criterion for drawing them is not stated (P-2, P-14), and the text concedes that "along some directions, only one broadened window is observed". In the extracted polar maps the two regimes overlap in current: the low-current map (Fig. 3c) spans about 600–950 μA and the high-current map (Fig. 3e) about 700–1000 μA (radial axes as printed). In Fig. 2(b) many traces show two separate steps, which supports two thresholds at some angles, but the windows are not separated quantitatively (for example, by distinct onset and offset currents with their angular dependence plotted).

**Literature.** None needed.

**Alternatives.** Two thresholds could come from two regions of the device (for example the two contact pairs, or the disc centre and its arms) switching at different currents, which would give two windows without two superconducting processes.

**Standard practice.** An objective rule for assigning each angle–current point to a window, applied before comparing with other data (P-8, P-16).

**Strongest reading.** The rectification occupies a strongly anisotropic band; at many angles two separate switching steps are visible; the division into two windows across all angles is a drawn interpretation.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(b), 2(c), 3(c), 3(e); Sec. II.B p. 6
- **Would settle it:** the four switching currents (onset and offset of each window) extracted from each trace of Fig. 2(b) by a stated rule and plotted against ϕ.

### C-03: Vd.c.(ϕ+π) = −Vd.c.(ϕ)

**Check.** The polar maps show the sign reversal. Note that it is guaranteed by the method: reversing ϕ by π inverts both a.c. components, which is a half-period time shift and leaves the raw d.c. voltages Vx and Vy unchanged, while the reconstruction V∥ = Vx sinϕ + Vy cosϕ changes sign. The relation is therefore a consistency check of the reconstruction, not an independent test of the physics; [C-004] uses the same kind of reversal as a signature that a nonzero response breaks twofold rotation. The claim, which says only that the relation holds and is "consistent with previous nonreciprocal measurements", is correct.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-04: Twofold low-current and fourfold high-current envelopes

**Claim (verbatim).** "More importantly, the envelope of low-current rectification window is dominated by a twofold anisotropy, whereas the envelope of high-current window is governed mainly by a fourfold pattern." (Sec. II.B, p. 6)

**Internal evidence.** The polar maps Fig. 2(e)/3(c) (low) show a figure-of-eight with lobes along 0°/180°; Figs. 2(d)/3(e) (high) show an X with lobes near ±45° and ±135°. The visual impression matches the text. But (a) no harmonic decomposition, amplitudes or uncertainties are given (P-18, P-40); (b) the radial axes start at 600 μA and 700 μA, which magnifies the apparent anisotropy; (c) π-periodicity of the envelope is automatic (C-03), so "twofold" means here a C4-breaking cos 2ϕ term, whose size is not given; (d) each envelope is built from the window assignment in C-02, which is not described.

**Literature.** Angle-resolved nonreciprocity work [C-004] fits the angular dependence of both longitudinal and transverse channels with harmonic series and reports fit quality; the transverse channel and fits are not shown here (P-46).

**Alternatives.** The fourfold term coincides with the contact layout (C-01 alternatives); the twofold term coincides with the two contact pairs (0° is the y pair, 90° the x pair). Crystal-axis C4 anisotropy would produce the same fourfold pattern if the crystal axes are aligned with the contacts, which the paper does not state (Q-8).

**Standard practice.** Harmonic fits of the boundary currents, with amplitudes, uncertainties and fit quality, plotted on axes starting at zero.

**Strongest reading.** The rectification band has an angular structure with visible twofold (axis 0°/180°) and fourfold (axes near 45°) components, and the authors' two regimes display these respectively; their relative weights are not quantified.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2(c–e), 3(c), 3(e); C-004
- **Would settle it:** fits of the window boundaries to cos(nϕ) harmonics (n = 2, 4) with amplitudes and uncertainties for each window.

### C-05: The window reflects the range where superconducting fluctuations are active

**Claim (verbatim).** "The rectification window therefore reflects the range over which superconductivity-related fluctuations become active, and constitutes an essential attribute of superconducting nonreciprocity rather than a secondary measurement detail." (Sec. II.B, p. 6)

**Internal evidence.** The windows in Figs. 1(e) and 2(b) are abrupt steps to a nearly constant ≈ −5 mV and back. That is the signature of a current range in which one polarity of the a.c. cycle is dissipative and the other is not, that is, the range between the critical currents of the two polarities. For such half-wave switching, Vd.c. ≈ R I0/π; with Vd.c. ≈ 5 mV and I0 ≈ 0.85 mA this implies R ≈ π × 5 mV / 0.85 mA ≈ 18 Ω in the resistive half-cycle (a review estimate). Nothing in the main text identifies "fluctuations" as the cause of the window, as opposed to deterministic switching at two different thresholds.

**Literature.** The window form between two critical currents is the standard behaviour of superconducting rectifiers [33, 41] [C-009, C-010]; not opened in this run.

**Alternatives.** Deterministic switching at polarity-dependent critical currents, with or without heating hysteresis.

**Standard practice.** To attribute the window to fluctuations, show its dependence on temperature or noise consistent with a fluctuation model.

**Strongest reading.** The window is the current range between the two polarity-dependent switching thresholds; that it is set by fluctuations is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(e), 2(b)
- **Would settle it:** the dc I–V curves for both polarities at the same angle, showing the two critical currents that bound the window.

### C-06: At least two distinct nonreciprocal thresholds

**Claim (verbatim).** "The emergence of two such windows further reveals at least two distinct nonreciprocal thresholds, potentially associated with different superconducting processes." (Sec. II.B, p. 6)

**Internal evidence.** Where Fig. 2(b) shows two separate steps, there are at least two thresholds. Across all angles this rests on the window separation of C-02. "Potentially associated with different superconducting processes" is hedged; regions of the device switching at different currents would also give two thresholds (C-02 alternatives).

**Literature.** None needed.

**Alternatives.** Spatially separate switching regions.

**Standard practice.** As for C-02.

**Strongest reading.** At many angles there are two switching thresholds; that they belong to two superconducting processes is open.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 2(b), 2(c)
- **Would settle it:** as for C-02, plus a local probe or a sub-divided device showing where each threshold occurs.

### C-07: Map extends "deep in the zero-resistance state"

**Claim (verbatim).** "yields a two-dimensional rectification map, Vd.c.(Ia.c., ϕ), including deep in the zero-resistance state where conventional probes become largely insensitive." (Sec. II.B, p. 6)

**Internal evidence.** The map is taken at 2 K, far below the zero-resistance temperature (~10–11 K, Fig. 1c), so the sample's zero-current state is zero-resistance. But Vd.c. is nonzero only where the device is dissipative in one half-cycle (C-05), near the critical current; at currents below the window Vd.c. = 0. So the probe is sensitive at the critical-current scale, which is also accessible to the conventional critical-current measurement the paper itself uses (D-05).

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** Not applicable.

**Strongest reading.** The map is recorded at 2 K, well below the zero-resistance temperature, at currents near the critical current.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1(c), 2(b), 3(d)
- **Would settle it:** not a matter of data; the wording would need to say that the signal arises at currents near the critical current.

## Group C summary

- Verdicts: 1 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-04
- Registry changes made in this phase: none
