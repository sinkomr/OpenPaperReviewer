# Group C: Loss mechanisms

### C-01: Misalignment on cooling

**Check.** The passive run of Fig. 4 loses all signal and realignment recovers it (P-5); thermal contraction is the ordinary cause. The size of the effect depends on design: the bench of [21] stayed coupled to 3 K [C-001] (see A-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4
- **Summary:** Shown for this bench by the passive cooldown.

### C-02: Main loss mechanisms

**Claim (verbatim).** "This suggests that the main temperature dependent loss mechanisms are related to the increased divergence of the emitted beam and blueshift of the filter’s transmission window." (Sec. IV, p.3)

**Internal evidence.** The evidence is that focus and filter angle were the adjustments mainly needed. No beam profile or cold filter spectrum is measured (P-12).

**Literature.** [21] saw its 20 nm passband move 8 nm lower on cooling a different filter [C-001], so cold passband shifts occur.

**Alternatives.** Fiber-to-lens spacing changing mechanically (defocus, which is not a change in divergence of the fiber's emission); tip or tilt drift; receiving-side drift.

**Standard practice.** A wavelength scan or angle scan warm and cold, and a log of motor steps (P-6, P-12).

**Strongest reading.** Defocus at the emitter and filter angle are the adjustments that recover most power.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-001
- **Would settle it:** Log motor positions and scan the filter angle at several temperatures.
- **Summary:** The adjustments point to defocus and passband shift but neither quantity is measured.

### C-03: Tuning the window by rotation

**Check.** Angle tuning of an interference filter is standard thin-film optics: λ(θ) = λ0·(1 − sin²θ/neff²)^½. It moves the passband only to shorter wavelength, so it can offset a cooling blueshift only by reducing a tilt set warm. The tilt angles are not given and no spectrum is shown (P-12); the text reports that rotating the filter restored power.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, IV
- **Summary:** Rotation tunes the passband; the warm tilt that makes compensation possible is not stated.

### C-04: Fundamental limitation

**Claim (verbatim).** "suggesting a fundamental temperature dependent limitation in our U-bench design that is currently out of our control." (Sec. V, p.4)

**Internal evidence.** The cold loss stayed above the warm one despite manual effort.

**Literature.** [21] reports a 1.6 dB cold penalty without in situ alignment on another bench [C-001]; the penalty here is about 1.6–2.65 dB (4.2 minus 2.6 to 1.55).

**Alternatives.** Limits of manual optimisation in a coupled five-motor space, filter peak transmission or width at low temperature, lens index and shape change, fiber and feedthrough loss in the cryostat.

**Standard practice.** An automated scan or loss budget before calling a limit fundamental (P-6).

**Strongest reading.** With this design and manual procedure the warm loss was not recovered cold.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V; C-001
- **Would settle it:** An automated multi-axis optimisation and an in-cryostat fiber-only reference.
- **Summary:** The data show a shortfall, not that it is fundamental.

### C-05: Lens xy as cause

**Check.** Offered explicitly as a possibility. Lens decentre changes the pointing of the collimated beam and the three-piezo stage has no lateral axis, so it is physically plausible; other causes (see C-04) are not excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III, V
- **Summary:** A reasonable hypothesis, stated as one.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
