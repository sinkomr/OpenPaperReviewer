# Group B: Device, calibration and sensitivity

### B-01: YBCO stays superconducting

**Check.** Tt/Tc is 0.28 and Fig. 5 shows both modes up to 26 K. The frequency still moves by about 2.5 MHz/K there, which matters for B-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Resonances persist to 26 K, far below Tc.

### B-02: Mode identity and coupling regime

**Claim (verbatim).** "An independent measurement in a separate cooldown utilizing a 180-degree hybrid confirms the common/differential nature of these modes and shows that they are in the undercoupled regime Qtot ≈ Qint" (II, p. 2; App. A)

**Internal evidence.** Appendix A gives resistivity, HFSS mode frequencies and the temperature dependence, and nothing on the hybrid measurement or coupling.

**Literature.** None cited.

**Alternatives.** Overcoupling or asymmetric coupling would make the Q of Fig. 4 partly a coupling Q, which neon could change.

**Standard practice.** [C-002] treats extraction of coupling and internal Q as part of a loss measurement (P-14). (P-14)

**Strongest reading.** The modes may well be as described.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. A
- **Would settle it:** Show the hybrid transmission data and fitted coupling and internal Q.
- **Summary:** Neither the hybrid measurement nor a coupling Q is shown.

### B-03: Frequency to thickness mapping

**Claim (verbatim).** "This provides a mapping between neon thickness and frequency shift fmeas = f0 + δf(t) which we are able to invert to obtain t(fmeas ) under the assumption that the neon film is uniform" (III, p. 3; Fig. 2b, Table I)

**Internal evidence.** Simulated and measured full-fill shifts agree to 2 to 12 % (Table I). The curve is monotonic but flat at both ends: 5 to 10 µm spans 1.5 % of Δfmax (about 1 MHz) and 10 to 100 µm about nothing, while the bare frequency moves about 2.5 MHz/K (Fig. 5). The liquid branch of Fig. 3a rises slightly with temperature instead of falling at that rate, so a baseline appears to have been removed, though none is described. Below 20 nm the shift is under about 1.5 MHz. The strip and gap widths that set the curve are not given. Measured solid/liquid full-fill ratios are 1.18 and 1.16, against 1.25 from the permittivities and the simulation; the text scales each phase to its measured maximum and does not discuss the gap.

**Literature.** [C-001] fits the bare frequency against temperature and subtracts it before converting to thickness; this paper does not describe its step.

**Alternatives.** A temperature-dependent f0, nonuniform or trench-filling neon, and porous solid would each change the inferred t. [C-001] uses a trench-filling model for liquid-grown films.

**Standard practice.** P-11 and P-13 are not addressed; no uncertainty on the model (P-9). (P-8, P-9, P-11, P-13)

**Strongest reading.** The inversion gives an effective uniform-film thickness, useful as a relative gauge from a few tens of nm to a few µm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 3b, 5; C-001
- **Would settle it:** State the gap widths and f0(T), and show an inversion uncertainty against t from the measured frequency noise.
- **Summary:** A model scale, resolvable over part of the plotted range; baseline handling and uncertainty are not stated, which calls for caveats.

### B-04: df/dt maximum at 1 µm

**Claim (verbatim).** "the transverse dimensions of the resonator determine the neon height t∗ that maximizes the sensitivity df /dt, which in our work is around t∗ ≈ 1 µm" (III, p. 3)

**Internal evidence.** Differential points of Fig. 2b give the slope in percent of Δfmax per µm: about 80 (0.05-0.1 µm), 63 (0.1-0.25), 74 (0.25-0.5), 53 (0.5-1), 17 (1-2.5), 3 (2.5-5). Per decade of t the change peaks between 0.5 and 1 µm. The curve is drawn on a logarithmic t axis, where its steepest point is the maximum of df/dln t.

**Literature.** Not a literature question.

**Alternatives.** Reading error of ±1.5 % of Δfmax does not change the ordering.

**Standard practice.** The distinction between absolute and fractional thickness sensitivity is needed for E-04. (P-3)

**Strongest reading.** The fractional sensitivity t·df/dt is largest near 0.7 to 1 µm; df/dt is largest for thinner films.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Plot df/dt and t·df/dt from the simulation.
- **Summary:** Fig. 2b's own points give df/dt several times larger below 0.5 µm than at 1 µm; what peaks near 1 µm is t·df/dt.

### B-05: Sensing window near 1 µm

**Check.** Fig. 2b: 0.25 to 2.5 µm covers 20 to 91 % of Δfmax. As a window in fractional sensitivity the statement holds; the df/dt wording is judged in B-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The frequency changes most per decade of thickness around 1 µm.

### B-06: 2D simulation suffices

**Check.** The line is uniform along its length and the simulated differential shifts are within 1.5 % (liquid) and 4 % (solid) of measurement. [C-003] supplies the participation method.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A uniform cross section makes 2D adequate, and Table I agrees to 2 to 4 %.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-03, B-04
- Registry changes made in this phase: none
