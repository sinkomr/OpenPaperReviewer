# Group B: switching current

### B-01: Quadratic-to-linear crossover

**Claim (verbatim).** "The crossover, expected near G0, indeed appears as a smooth transition from a quadratic to a linear evolution." (p. 2)

**Internal evidence.** Fig. 2 shows I_S following G_N^2 at low G_N (from ~4.7 pA at 0.007 G0) and running nearly parallel to I_C above a few G0, with dense points and no jumps. Fig. S1(b) shows the same.

**Literature.** I_S as the peak of the supercurrent follows [C-014].

**Alternatives.** The observation itself does not depend on its cause. The cause is treated in D-03 and E-08: the position of the bend follows the voltage broadening.

**Standard practice.** No uncertainties or repeat count (P-2, P-12); the smooth trend over two junctions does not depend on them.

**Strongest reading.** As written, for the measured I(V) with this setup.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; Fig. S1(b)
- **Summary:** The data show the change of slope clearly in two junctions.

### B-02: I_S/I_C values

**Claim (verbatim).** "In the DCB regime, IS is more than two orders of magnitude below IC ; the ratio IS /IC rises to a saturating value of about 0.67 in the linear regime" (p. 2)

**Internal evidence.** The lower inset of Fig. 2 starts near 0.007 and reaches 0.01 near 0.011 G0 (read +-15 %). The quadratic region runs to about 0.05-0.1 G0, where the ratio is 0.05-0.1. So "more than two orders" holds only for the lowest setpoints. The 0.67 plateau is read correctly and uses the fitted I_C; against the AB value, 0.67 x 1.4 = 0.94.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** No uncertainty on the plateau (P-2).

**Strongest reading.** I_S/I_C is below 0.1 throughout the quadratic regime, below 0.01 at the lowest setpoints, and saturates near 0.67 relative to the fitted I_C.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2 lower inset
- **Would settle it:** Say "at the lowest conductances" and name the I_C used for 0.67.
- **Summary:** "Two orders below" holds only at the lowest setpoints, not throughout the quadratic regime.

### B-03: Second dataset

**Check.** Fig. S1 shows a second junction up to 36.6 G0 with the same behaviour.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. S1 reproduces the trend.

### B-04: Zero-bias conductance diverges within resolution

**Claim (verbatim).** "At the highest conductances, GN > 10 G0 , where tip and sample are in contact, GZB → ∞ within our resolution, as expected for dissipationless Cooper pair tunneling" (p. 2)

**Internal evidence.** Figs. 1(c) and S1(c) show vertical steps at zero bias. The junction voltage is V_B - R_L I with R_L = 484.1 Ohm (SM II). The resolution is not given, nor how R_L was found (P-3). If R_L came from the same high-conductance slope, the divergence would be partly by construction; the paper calls it a wiring quantity and cites the instrument papers.

**Literature.** A step at zero bias is expected when the junction's own width, R I_C, far exceeds the noise.

**Alternatives.** An R_L error leaves a small positive or negative residual slope.

**Standard practice.** Quote the lower bound on G_ZB and the R_L uncertainty (P-2, P-3).

**Strongest reading.** The junction resistance is too small to resolve after subtracting R_L; the bound is not quoted.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2; SM II; SM VI
- **Would settle it:** R_L with its uncertainty and determination, and the implied lower bound on G_ZB.
- **Summary:** The step is visible, but the resolution that bounds it is not stated.

### B-05: Dissipative to dissipationless

**Claim (verbatim).** "we conclude that the data trace a continuous transition from dissipative to dissipationless Cooper pair tunneling." (p. 2)

**Internal evidence.** Low G_N: a peak with finite slope matched by P(E) theory (Fig. 4(e)). High G_N: a step (Fig. 1(c)). The continuity is shown (B-01). What the finite slope at low G_N measures is not the junction alone: with Eq. S43 at 10 mK and R = 67 Ohm the junction's own peak has a half width of pi rho kT/e = 0.028 uV, while the measured peak sits at 2-3 uV, set by the 4.4 uV broadening. The position in G_N of the change from peak to step follows that broadening (Fig. in 06_synthesis): where the reimplemented I_S has log slope 1.5 it is at 0.19, 0.72 and 2.9 G0 for 1.1, 4.4 and 17.6 uV.

**Literature.** [C-003] treats the same broadening as an external term; [C-006] found noise broadening essential.

**Alternatives.** (i) Resolution crossover: the computed peak becomes a step once R I_C exceeds the broadening; not excluded, and it reproduces the model curve of Fig. 2. (ii) Instability from the 484 Ohm series line, which the paper mentions for the middle range; not tested.

**Standard practice.** Show how the result depends on the broadening or on temperature (P-13).

**Strongest reading.** As written: the measured I(V) changes continuously from a peak with finite zero-bias slope to a step that is vertical within resolution. The claim states no location and no cause. The paper itself says (p. 2) that temperature and energy resolution shift the crossover, and (p. 2) that G_ZB diverges "within our resolution"; where it lies is judged under D-03.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2; Fig. 1(c); Fig. 2; Fig. 4(e)
- **Summary:** Finite slope turns continuously into a resolution-limited step; the paper says resolution shifts where this happens.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05
- Registry changes made in this phase: none
