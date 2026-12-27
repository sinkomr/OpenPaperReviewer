# Group C: Mechanism: avalanche and regeneration

### C-01: ionization index n = 32

**Claim (verbatim).** "showing the high impact ionization value n=32 for Fig. d" (Fig. 1f caption; abstract; p. 5; conclusion)

**Internal evidence.** The x-axis of Fig. 1f is ln VAK from 2.845 to 3.18, that is VAK = 17 to 24 V. The straight line covers ln V = 2.845 to 2.935 (17.2 to 18.8 V). Its slope, from (2.845, -3.3) to (2.935, -0.4), is 32, so the arithmetic of the slope is right. But ln(1 - 1/M) reaches 0, meaning M diverges, at about 19-20 V. The snapback of Fig. 1d is at 183 V (ln V = 5.21), and its forward trace starts at about 31 V at zero current, so it has no blocking-branch data at 17 to 24 V at all. The plotted data therefore cannot come from the curve of Fig. 1d, as the caption says. The source of the data, the definition of M and the reference current are not given (P-7, P-21).

**Literature.** The model M = 1/(1 - (V/VB)^n) is the empirical form used in the cited study [C-001], which defines M from a saturation current and requires VB to be the breakdown voltage of the curve analysed. That study reports n = 6-16 in bilayer MoS2 [C-001].

**Alternatives.** A steep current or multiplication onset can come from trap-filled-limit conduction or barrier lowering at a contact. A power-law fit over a 1.6 V window (a factor 1.09 in voltage) cannot tell these from avalanche (P-8).

**Standard practice.** M from a stated dark saturation current, fitted up to VB over a range of V, with fit uncertainty, on several devices.

**Strongest reading.** Some unidentified data set with a breakdown near 19 V has a local logarithmic slope of about 32.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1f axes; Fig. 1d; C-001
- **Would settle it:** the raw I-V used for Fig. 1f, the definition of M, and the fit to the Fig. 1d curve itself.
- **Summary:** The fitted data break down near 19 V, not at the 183 V of the curve they are said to come from.

### C-02: outperforms conventional semiconductors

**Claim (verbatim).** "which outperforms that of conventional semiconductors" (conclusion)

**Internal evidence.** No values for any conventional semiconductor are given. References 39-45, which concern avalanche in Si, Ge, GaAs, SiC, GaN and WSe2, are listed but never cited in the text. The claim rests on n = 32, which C-01 does not support (P-11).

**Literature.** The cited study says its n of 6-16 is higher than for silicon [C-001]. In the empirical form M = 1/(1 - (V/VB)^n) [C-001], introduced for step junctions [C-006], n sets how sharply M rises toward VB; a larger value is not by itself better performance, which depends on ionization coefficients, multiplication noise, gain at a given field and repeatability.

**Alternatives.** A large apparent n can result from a non-avalanche steep onset.

**Standard practice.** A table of values with conditions, and a figure of merit that means something for the application.

**Strongest reading.** None beyond the unsupported fit.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: conclusion p. 10; reference list pp. 14-15; C-001
- **Would settle it:** a valid extraction of ionization coefficients and a tabulated comparison.
- **Summary:** No comparison is shown and the value compared is not established.

### C-03: regenerative p-n-p-n feedback

**Claim (verbatim).** See registry: carriers generated at J2 turn on the pnp and npn segments and start regeneration (p. 5).

**Internal evidence.** The description is the textbook thyristor mechanism applied to the device; no measurement isolates it. There is no single-junction, n-p-n or p-n-p control, no transistor gain, no potential profile, and no test that snapback vanishes when a junction is removed (P-5, P-10). The Fig. 1d inset shows a fourth, unlabelled electrode on the n1 stripe; whether it was floating is not stated.

**Literature.** None cited for the mechanism in this device.

**Alternatives.** (i) Trap filling or field-assisted defect ionization, which the cited study finds governs breakdown in bilayer MoS2 transistors [C-001]; (ii) barrier lowering at a Schottky contact; (iii) charging of cable and device capacitance under current sourcing (at 25 nA, 100 pF needs 0.2 s to reach 50 V, far longer than the 4 ms pulse of p. 7; C is not stated, and 10 pF would need 20 ms); (iv) self-heating, which is small at nA snapback (50 V x 25 nA = 1 uW) but not at the 183 V, 15 uA point (2.7 mW). None is tested (P-6).

**Size check (calculation, assumed numbers).** A transistor base passes a fraction of about 1/cosh(W/L) of injected minority carriers. The inset gives n1 and p2 widths W of about 4-7 um. With W = 5 um, L = 0.3, 1 and 3 um give about 1e-7, 0.013 and 0.36. A low-voltage ON state needs the two gains to sum to about 1, so L of several um, which for D = 0.8 cm2/s (mobility 30 cm2/Vs) means a lifetime of order 100 ns. Drift in the bases would relax this. No diffusion length or lifetime is given.

**Standard practice.** Gain or diffusion-length measurement, control structures, transient turn-on.

**Strongest reading.** The device has four alternating stripes and an S-shaped I-V; thyristor action is one candidate explanation.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: p. 5; p. 7; Fig. 1d inset; C-001
- **Would settle it:** the same measurement on single-junction and three-segment controls, with measured diffusion length.
- **Summary:** Regeneration is described, not demonstrated, and ordinary alternatives are not excluded.

### C-04: flooded ON state

**Check.** No measurement of carrier density or potential in the ON state is shown. The claim also sits badly with the data: two forward-biased junctions in this material pair should drop a few volts at most. The traces of Figs. 1d and 2c reach about 4 to 6 V, but the zero-gate statistics give 17 to 28 V (Fig. 2d) and the dark trace of Fig. 4b about 32 V, so in most devices much of the voltage is across something else, such as channel or contact resistance or a junction that has not collapsed.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5; Fig. 2d; Fig. 4b
- **Would settle it:** a potential profile (operando KPFM) in the ON state.
- **Summary:** The ON-state picture is asserted, and large ON voltages in most devices argue against its simple form.

### C-05: photocurrent peaks at J2

**Check.** Fig. 1e shows one strong line of photocurrent near 6.3 um, growing with voltage from 0.2 to 3.9 V. The dotted guide lines (near 2.6, 4.6, 6.3, 7.3 and 9.5 um) are not labelled, so which is J1, J2 or J3 cannot be read, and their spacing of 1-2 um differs from the 4-7 um stripes of the device in the Fig. 1d inset. The caption says "zero gate bias" for a map plotted against anode voltage.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; Fig. 1d inset
- **Would settle it:** a map with labelled junctions overlaid on an image of the same device.
- **Summary:** One interface dominates the photocurrent, but it is not identified on the figure.

### C-06: J1 and J3 forward-biased

**Check.** Weak photocurrent at an interface can come from a small local field, a small offset, or series limitation; it does not show forward bias. Under forward A-K bias the assignment follows from the assumed doping (A-04), not from the map.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; p. 5
- **Would settle it:** a potential profile under bias.
- **Summary:** Low photocurrent does not establish junction polarity.

### C-07: avalanche at J2 triggers switching

**Claim (verbatim).** See registry: regeneration "triggered by an avalanche process localized at the high-field J2 junction" (p. 5).

**Internal evidence.** The three supports are the photocurrent map, the Miller fit and the temperature trend. The map stops at 3.9 V, below every breakover voltage plotted in the paper (lowest about 5 V, Fig. 2h; 183 V in Fig. 1d), where no avalanche is expected; it shows carrier collection at a junction. The fit is of unidentified data (C-01). The temperature trend is not diagnostic (C-09) and reverses at CG = +2 V (E-02).

**Literature.** The cited study identifies avalanche in MoS2 using breakdown together with electroluminescence and finds it defect-mediated [C-001].

**Alternatives.** As listed under C-03.

**Standard practice.** Multiplication measured against dark current near breakover, electroluminescence or photocurrent gain at high bias, at the junction.

**Strongest reading.** At low bias the largest photocurrent is collected at one interior interface.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e; Fig. 1f; Fig. 1g
- **Would settle it:** photocurrent or electroluminescence mapping at bias close to breakover, showing gain at J2.
- **Summary:** No measurement shows multiplication at J2 at the breakover bias.

### C-08: screening and 1D confinement

**Check.** This explains an n that C-01 does not establish. Reference 37 is a theory of exciton drift and does not treat multiplication [C-003]; reference 36 offers reduced screening and confinement as a possible reason for large n in uniform MoS2 channels, not for a 1D interface [C-001]. No calculation is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-01
- **Basis:** paper: p. 5; C-003; C-001
- **Would settle it:** a transport calculation or a comparison of junction and uniform-channel devices.
- **Summary:** An offered explanation without support for the interface part.

### C-09: temperature rise indicates avalanche

**Claim (verbatim).** See registry (Fig. 1g caption).

**Internal evidence.** Fig. 1g, CG = 0 V: VBO rises monotonically from about 29 V at 21 C to 71 V at 120 C. A positive coefficient is expected of avalanche and not of tunnelling. The size is large: a factor 2.4 in 99 K, about 1.5 percent of the room-temperature value per kelvin. No avalanche model is compared (from this reviewer's recollection, not checked, silicon junctions change by about 0.1 percent per kelvin). Order of sweeps and recovery on cooling are not given.

**Literature.** The cited study also reports the critical voltage rising with temperature and attributes it to phonon scattering, with saturation [C-001].

**Alternatives.** Irreversible annealing or desorption in ambient during sequential heating; temperature-dependent trap occupancy; contact-barrier changes. None is excluded (P-6). At CG = +2 V the trend reverses (Fig. 3).

**Standard practice.** Heating and cooling cycles and a quantitative comparison.

**Strongest reading.** The trend is consistent with avalanche on one device; it does not identify it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1g; Fig. 3; C-001
- **Would settle it:** up and down temperature sweeps on several devices, compared with a multiplication model.
- **Summary:** A positive coefficient is compatible with avalanche but not diagnostic here.

## Group C summary

- Verdicts: 0 Supported, 2 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
