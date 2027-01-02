# Group A: Devices, phase diagram and hysteresis


### A-01: Second device

**Check.** Device 2 (13.1 nm, opposite alignment) shows hysteresis, Chern states and current-induced noise with onset near 16 nA (Figs. S1, S2). It does not show field dependence, temperature dependence or the hierarchy on which the charge-order reading rests, so 'the main results' is wider than what was repeated (P-9).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S1, S2
- **Would settle it:** Temperature dependence of noise, hysteresis and Rxy in Device 2.
- **Summary:** Chern states, hysteresis and noise repeat in Device 2; field and temperature tests are not shown for it


### A-02: Gate hysteresis

**Check.** Forward and backward scans differ strongly near ν = -2.4 with both D and ν as fast axis (Figs. 1C-E, S3-S5), and a hysteretic region also appears in Device 2 (Fig. S1A-B).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** hysteresis is shown for both sweep axes and two devices


### A-03: Hysteresis only near one place

**Check.** Fig. 1C, and Fig. S3C, also show differences near ν = 0 (D ≈ -0.05 V/nm, saturating the ±0.3 h/e² scale) and near ν = -2 (D ≈ 0.14 V/nm) (P-8). The statement is wrong as written; the region near ν = -2.4 is one of three.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1C; paper: Fig. S3C
- **Would settle it:** Rephrase, and say what the other two features are.
- **Summary:** Fig. 1C itself shows hysteresis near ν=0 and ν=-2 as well


### A-04: Confinement excludes contact artefacts

**Check.** A feature confined in (ν, D) and repeated in Device 2 makes a global wiring or contact fault unlikely. Contact resistance in a dual-gated device depends on the gates, so confinement alone does not exclude every contact effect; the premise of a single confined region is also inaccurate (A-03) (P-4).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1C
- **Would settle it:** Repeat with other contact configurations or two-terminal contact resistances over the same gate range.
- **Summary:** confinement argues against a global fault, not against gate-dependent contact effects


### A-05: Memory effect distinct from valley/Chern switching

**Claim (verbatim).** "We note that the memory effect observed here is distinct from the reported hysteresis in rhombohedral graphene systems, which is associated with valley polarization or Chern number switching" (p. 4)

**Internal evidence.** The argument offered is that reported valley-switching hysteresis has sharp boundaries while this one has line-to-line streaks. The paper's own maps show the Hall signal changing with sweep direction: Fig. S3D-E has a negative Rxy patch near D ≈ 0.08 V/nm in one D-scan only, Fig. S3F shows ΔRxy beyond ±0.3 h/e², and Fig. S5C-D differ strongly in Rxy near ν = -2.4 between ν-scan directions.

**Authors' best reply.** Magnetic and magnetic-domain fluctuations are excluded by Fig. 3A, and hysteresis shares the region and roughly the temperature and current dependence of the noise. Fig. 3A, however, tests current-driven noise at fixed gates, not gate-sweep hysteresis, and sharing a region does not identify the mechanism.

**Literature.** Waters et al. report, in pentalayer mRG near two holes per cell, ubiquitous magnetic switching with hysteretic Hall sign changes on sweeping n or D [C-005]. Zheng et al. report electric-field switching of the orbital moment in the tetralayer [C-006].

**Alternatives.** Orbital-magnetization (valley) domain switching driven by gate sweeps, including a disordered, many-domain version with no sharp boundary. Nothing shown excludes it: Rxy is itself hysteretic.

**Standard practice.** Separate hysteresis in Rxy sign from hysteresis in Rxx, for example by sweeping at fields well above the switching field (P-4).

**Strongest reading.** The hysteresis includes a noisy, streaked component that differs in appearance from sharp Chern switching.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S3D-F, S5C-D; C-005
- **Would settle it:** Gate-sweep hysteresis measured at |B| well above the coercive field (e.g. 0.25 T): if it persists unchanged, valley switching is not its source.
- **Summary:** own data show Hall hysteresis with sweep direction, and valley switching is not tested


### A-06: Bias-annealed protocol

**Check.** The protocol is described (pp. 18-19) and gives reproducible maps. The 20-30 nA pulse lies in the depinning and noise range, so it resets the state to whatever the pulse leaves behind; streaks remain in Figs. 1G-H, and nothing shows the result is the ground state or independent of pulse amplitude (P-5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 18-19; Fig. 1G-H
- **Would settle it:** Maps at several pulse amplitudes and after thermal cycling above 1 K.
- **Summary:** a defined, useful reset protocol, but not shown to reach the ground state


## Group A summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Registry changes made in this phase: none
