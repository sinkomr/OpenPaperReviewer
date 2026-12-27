# Group A: Devices and architecture

### A-01: Device structure

**Check.** The micrograph and schematic show the array; no independent gap or width metrology is given, which a routine structural statement does not need. Device B's junction count differs (1000 and 200) and is given in Fig. 2c.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. II, p. 2; Fig. 1a,b
- **Summary:** Stated geometry, illustrated by the schematic and micrograph.

### A-02: Linear dispersion regime

**Check.** With LJ = 180 pH (1.5 nH), a 1 THz plasma frequency needs CJ ≈ 0.14 fF (≈ 17 aF); even CJ ten times larger leaves it far above the 11 GHz highest mode of device A. The CJ value is not given. A planar Al/InAs chain elsewhere shows no plasma-frequency curvature up to 12 GHz [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II; C-002
- **Summary:** Order of magnitude is consistent with the paper's LJ and a sub-femtofarad CJ; CJ itself is not quoted.

### A-03: Josephson inductance dominates

**Claim (verbatim).** "both the geometric and kinetic inductance contributions are expected to be at least a factor 100 smaller than the Josephson inductance." (Sec. III, p. 3)

**Internal evidence.** No kinetic inductance, sheet resistance or geometric inductance of this film or line is given. The f ∝ 1/√LJ step and the statement that the modulation reflects LJ rest on it. Review estimate: a CPW has of order 0.5 pH/µm geometric inductance, ≪ 180 pH per 1 µm cell; the film term is Lk,sq × (length/width) with length/width < 1/3, so it reaches 1.8 pH (1/100 of 180 pH) only if Lk,sq exceeds about 6 pH.

**Literature.** Not addressed by a cited value.

**Alternatives.** A series inductance Ls changes f(B)/f(0) by about Ls/(2 LJ(0)) at most where LJ(B) is large, so even Ls of a few per cent of LJ would not change the qualitative result.

**Standard practice.** An inductance budget with the film's Lk is normal (P-7).

**Strongest reading.** LJ dominates the series inductance; the margin is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p. 3
- **Would settle it:** The measured or calculated sheet kinetic inductance of the 10 nm Al and the CPW geometric inductance per unit length.
- **Summary:** Dominance is very plausible but the factor of 100 rests on no stated number.

### A-04: Vortex dissipation mitigated

**Claim (verbatim).** "we successfully mitigated the severe dissipation typically caused by Abrikosov vortex motion in thin films subjected to out-of-plane magnetic fields." (Sec. VI, p. 5; also Sec. I, p. 2)

**Internal evidence.** No internal quality factor, linewidth or loss rate appears at any field. There is no comparison resonator without the array. Sec. IV states that the sample is heated above the Al critical temperature before each field value to remove hysteresis and frequency jumps from vortex trapping. Sec. II says the coupling was made large so that the resonance stays observable where 'the internal quality factor is strongly suppressed'.

**The paper's own argument.** Sec. I says that because the array cuts the film into submicron islands, vortex nucleation and flow in the centre conductor are severely restricted, and that the high impedance reduces the effect of residual losses. This is a plausible design argument, not a measurement of either: the ground plane and feedline are not segmented by it, Sec. IV reports hysteresis and frequency jumps from vortex trapping, and Sec. II says Qi is strongly suppressed at high field.

**Literature.** Ref. [78] is cited for vortex dissipation in planar resonators; it was checked only as a record and no verdict rests on it.

**Alternatives.** Visibility at high field follows from the deliberately strong coupling and from thermal cycling that limits trapped flux; neither needs the array to suppress vortex motion.

**Standard practice.** Qi versus field, ideally against a control film resonator (P-4, P-5).

**Strongest reading.** The array resonances remain visible up to 8 mT when the sample is field-cooled point by point with strong coupling.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II; paper: Sec. IV
- **Would settle it:** Qi (or internal linewidth) versus B for the array, field-cooled and field-swept, beside a continuous-film control resonator.
- **Summary:** No quality factor or comparison device is reported, and the sample is warmed above Tc before every field point.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-04
- Registry changes made in this phase: splits or merges, none
