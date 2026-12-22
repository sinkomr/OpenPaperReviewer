# Group C: Mechanism

### C-01: Regenerative p-n-p-n thyristor switching

**Claim (verbatim).** "Unlike single-junction 2D diodes, this multijunction architecture exhibits thyristor-like nonlinear switching" (Abstract; Conclusion; title)

**Internal evidence.** What is measured is an S-shaped characteristic (B-03) that moves with CG, temperature and light. No single-junction, three-layer or uniform-channel control shows that four alternating layers are needed. Junction polarity is unshown (A-03). No current gain of either transistor segment is measured; no control-gate current is reported although CG is a metal contact on p2 biased up to 8 V relative to the cathode. Turn-over current varies from about 0.1 nA (Fig. 2c) to 15 uA (Fig. 1d). The lateral domains are micrometres wide (Fig. 1d inset), and no carrier diffusion length is given to show the two transistor segments are coupled.

**Literature.** A p-n-p-n structure can switch by regenerative feedback; the cited texts [35] were not readable. Current-controlled negative resistance also arises from bulk mechanisms without junctions, as in the organic crystal of ref. 22 [C-001], and SCLC with traps [C-004] gives strongly nonlinear curves.

**Authors' reply.** The abstract says "thyristor-like", and the curves do look like a thyristor's. p.5, however, states that a regenerative process drives the switching, which the shape alone does not show.

**Alternatives.** Self-heating (at Fig. 1d turn-over, 183 V x 15 uA = 2.7 mW in a micrometre-scale region of a 1.2 nm film); trap filling and charge trapping (seconds-scale ramp-rate dependence, D-07); Schottky-contact breakdown; capacitive charging under current sourcing at nA currents. None is excluded by a measurement.

**Standard practice.** A thyristor demonstration normally shows controls, gate-current triggering with I_G measured, and voltage-biased bistability. (P-3, P-4, P-6, P-13)

**Strongest reading.** A lateral multidomain WSe2/MoSe2 device shows tunable snapback; that it is p-n-p-n regenerative action is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 1d, 2c; C-001; C-004
- **Would settle it:** Same-flake controls with one, two and three junctions under identical sweeps, plus trigger current versus gate current.
- **Summary:** No control or measurement separates thyristor action from other sources of snapback.

### C-02: Avalanche at J2 triggers switching

**Claim (verbatim).** "Gate modulation, temperature-dependent transport, and spatial photocurrent mapping reveal field-driven carrier dynamics and validate the avalanche mechanism across atomically sharp 1D lateral junctions." (Conclusion; p.5; Abstract)

**Internal evidence.** Of the three lines cited: the Fig. 1f fit is not traceable to the switching curve (C-03); the photocurrent map is at 0-4 V, far below turn-over (C-08); the positive temperature coefficient at CG = 0 (C-05) is compatible with avalanche but is large (29 V to 71 V between 21 and 120 C) and reverses with CG = 2 V. Gate modulation does not identify avalanche.

**Literature.** Ref. 36 links a positive temperature coefficient of breakdown voltage to phonon scattering in MoS2 transistors and attributes impact ionization there to defect states. It also reads that positive coefficient as confirming avalanche [C-003], which is the authors' best support; the sign reversal at CG = 2 V and the untraceable fit remain.

**Alternatives.** Trap filling, self-heating and contact-limited injection; none tested.

**Standard practice.** Multiplication factor measured under voltage bias with a defined unmultiplied current; breakdown versus junction length. (P-4, P-6, P-11)

**Strongest reading.** Impact ionization is possible; it is not demonstrated as the trigger.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 1e-g; C-003
- **Would settle it:** Multiplication versus voltage at J2 alone (single junction), with temperature dependence.
- **Summary:** None of the three lines isolates avalanche.

### C-03: Impact-ionization index n = 32 for the switching device

**Claim (verbatim).** "A high impact ionization index (n ≈ 32) was recorded under open-gate conditions, demonstrating efficient avalanche multiplication" (Conclusion; Abstract; Fig. 1f)

**Internal evidence.** The caption states the fit is 'for Fig. d'. Fig. 1f spans ln(V_AK) = 2.84 to 3.18, that is 17 to 24 V, and its line crosses zero near ln V = 2.95 (V_B about 19 V). Fig. 1d turns over at 183 V (ln V = 5.21) and its blocking branch spans about 30-183 V. The plotted data therefore are not the Fig. 1d open-gate breakdown. The slope itself recomputes: (3.3 - 0.4) / (2.935 - 2.845) = 32. The definition of M and of the unmultiplied current is not given, and the line covers only the points below saturation.

Fig. 1d has no data below about 30 V, so the 17-24 V points cannot come from the curve shown there. A caption error (another curve, for example one turning over near 19 V as in Fig. 2c) is possible, but then n does not describe the 183 V device.

**Literature.** Ref. 36 uses the same Miller form and reports n of 6-16 in MoS2 transistors [C-003].

**Alternatives.** A different device or a different quantity on the axis.

**Standard practice.** State the data source, M definition and fit range (P-11). (P-5, P-8, P-11)

**Strongest reading.** Some data set with a turn-over near 19 V gives slope 32; it is not shown to belong to the 183 V device.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1d, Fig. 1f, p.4 caption
- **Would settle it:** The raw I-V behind Fig. 1f and its M definition.
- **Summary:** Fit voltage range is about ten times below the curve it is said to describe.

### C-04: Outperforms conventional semiconductors

**Claim (verbatim).** "demonstrating efficient avalanche multiplication which outperforms that of conventional semiconductors." (Conclusion)

**Internal evidence.** No comparison appears in the text; the comparison of materials mentioned on p.9 is not shown. The Miller exponent is an empirical sharpness parameter that depends on device and fit range; a larger value is not by itself better multiplication.

The authors could point to the material comparison mentioned on p.9 (perhaps in the supplement, not supplied); an exponent that is not traceable (C-03) and depends on fit range would still not rank materials.

**Literature.** Ref. 36 also reads a larger n as more efficient multiplication, for MoS2 [C-003]; that reading does not give a figure of merit across device types.

**Standard practice.** Compare ionization coefficients at matched field. (P-6)

**Strongest reading.** Not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Conclusion; C-003
- **Would settle it:** Ionization coefficient versus field compared with silicon.
- **Summary:** No comparison shown; n is not a performance metric.

### C-05: Breakover voltage rises with temperature at CG = 0

**Claim (verbatim).** "At CG=0V, with increasing temperature, the breakover (snapback) voltage (VBO) increases (Fig. 1g)." (p.5, Fig. 1g)

**Internal evidence.** Fig. 1g turn-over voltages rise monotonically from about 29 V at 21 C to 71 V at 120 C. The inset axis labelled 'log IAK (nA)' repeats the linear values (turn at 5.6 against about 5.5 nA), a labelling error.

**Strongest reading.** In this device V_BO rises with temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1g
- **Summary:** Shown directly.

### C-06: Temperature trend indicates avalanche

**Claim (verbatim).** "An increase in breakdown voltage with rising temperature indicates avalanche-dominated carrier multiplication." (Fig. 1 caption)

**Internal evidence.** A positive coefficient argues against tunnelling breakdown. The rise here is by a factor of about 2.4 over 100 K with no estimate of what phonon scattering would give, and the sign reverses at CG = 2 V (Fig. 3).

**Literature.** Ref. 36 treats a positive coefficient as confirmation of avalanche, with other processes competing [C-003].

**Alternatives.** Trap emission or temperature-dependent series resistance can also shift turn-over voltage.

**Standard practice.** Compare with a model magnitude. (P-4)

**Strongest reading.** Consistent with avalanche, not proof of it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g, Fig. 3; C-003
- **Would settle it:** Multiplication measurement versus temperature on a single junction.
- **Summary:** Compatible with avalanche but not specific.

### C-07: Photocurrent localized at J2

**Check.** Fig. 1e shows one maximum near 6.2 um growing with anode voltage up to 4 V. Domain positions are marked only by faint lines, so the J2 assignment rests on them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e
- **Summary:** Shown directly.

### C-08: Photocurrent corroborates avalanche triggering

**Claim (verbatim).** "The regenerative feedback underlying thyristor operation is triggered by an avalanche process localized at the high-field J2 junction, corroborated by spatially resolved photocurrent mapping (Fig. 1e)." (p.5)

**Internal evidence.** The map stops at 4 V, while turn-over is 17-183 V. A reverse-biased p-n junction collects photocarriers without any multiplication. The map shows no gain.

**Literature.** None needed.

**Alternatives.** Ordinary field-assisted collection.

**Standard practice.** Map near turn-over and normalise to unity-gain photocurrent. (P-4)

**Strongest reading.** J2 is the reverse-biased, photoactive junction at low bias.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Would settle it:** Photocurrent gain at J2 as a function of bias up to turn-over.
- **Summary:** Low-bias collection does not show avalanche.

### C-09: On state floods the inner bases

**Claim (verbatim).** "After snapback, in the ON state, the n1 and p2 regions are heavily flooded with the injected electrons and holes, respectively, far exceeding their intrinsic doping concentrations" (p.5)

**Internal evidence.** No carrier density, doping level or lifetime is given or estimated. On-state voltages of 10-30 V (Figs. 2a, 3d, 4b) are far above two forward junction drops, which this picture does not explain.

**Standard practice.** An estimate from current, width and lifetime. (P-4)

**Strongest reading.** A textbook description, not a finding of this work.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3d
- **Would settle it:** Estimate injected density and on-state voltage budget.
- **Summary:** Asserted; on-state voltages are large.

### C-10: Confinement and screening explain multiplication

**Claim (verbatim).** "It is attributed to reduced dielectric screening, a high electric field within the narrow depletion region, and quantum confinement at the 1D interface36,37." (p.5)

**Internal evidence.** No test separates these factors, and the value explained (n = 32) is in question (C-03).

**Literature.** Ref. 36 offers confinement and screening as a possibility for MoS2 channels [C-003]; ref. 37 is a theory of exciton transport at WSe2-MoSe2 interfaces and treats no impact ionization [C-005].

**Strongest reading.** A hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003; C-005
- **Would settle it:** Dependence of multiplication on screening or interface geometry.
- **Summary:** Cited works do not establish it for this interface.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03
- Registry changes made in this phase: none
