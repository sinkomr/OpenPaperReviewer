# Phase 3: Group E, Shocks and Mach disk

### E-01: Transient shocks follow the front

**Claim (verbatim).** "The first class consists of transient shocks that develop near the advancing gas front and migrate downstream as successive cells fill." (p. 5)

**Internal evidence.** At 10 ms (front at about 0.98 m) supersonic-to-subsonic transitions sit behind the front. The text's later examples are at 50 and 70 ms for L_A = 0.2, but Fig. 4c gives t_trav = 36 ms and Fig. 4a shows the front leaving the cavity between 30 and 40 ms. At 50 and 70 ms there is no front inside the cavity for shocks to be near; the downstream structures then are flow toward the 0 Pa outlet.

**Literature.** None needed.

**Alternatives.** Downstream structures may be set by the outlet condition; nothing separates this.

**Standard practice.** P-11 not met.

**Strongest reading.** There are early transient shocks near the front and later downstream shocks that weaken as pressure rises.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, 4c, Fig. 5a,b
- **Would settle it:** Schlieren fields at times before 36 ms, and a run with a longer downstream volume.
- **Summary:** At 50 and 70 ms the front has already left the cavity.

### E-02: A Mach disk forms near the first iris

**Check.** Fig. 5c,d show a normal shock with incident and reflected branches at x ≈ 0.42 m, spanning r ≈ ±0.019 m at 100 ms. Shock mesh convergence is not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,d
- **Summary:** Visible in the simulated fields.

### E-03: Geometry-confined Mach disk

**Claim (verbatim).** "The simulations also reveal a geometry-confined Mach disk" (Abstract)

**Internal evidence.** For all six L_A, a tenfold range of inflow and about threefold in rupture diameter, the disk stays between 40.2 and 41.75 cm, at the first-cell exit iris (Fig. 5c,e). The inlet is 0.4 m upstream. No run changes the iris.

**Literature.** Confined Mach disks in convergent ducts are cited [35]; that paper could not be read here.

**Alternatives.** A free underexpanded jet from the rupture would be expected to move its disk with orifice size and pressure ratio; the near-fixed position argues against that.

**Standard practice.** An iris-radius variation would test the cause directly; it is a further control, not needed to see the anchoring.

**Strongest reading.** A Mach disk persists at the first iris whatever the breach size. Whether it tracks the front is judged in E-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c,e
- **Summary:** Disk stays at the first iris over a tenfold range of breach size; no iris variation was run.

### E-04: Disk position and size track the front

**Claim (verbatim).** "both xMD and DMD collapse onto approximately linear relationships with xf (Fig. 5e and f)." (p. 6)

**Internal evidence.** Fig. 5e,f show monotonic trends for all six L_A: x_MD 40.2→41.75 cm and D_MD 7.4→4.1 cm as x_f goes 0.81→1.47 m. x_MD moves only 1.6 cm, in levels about 0.14 cm apart (about 12 steps), D_MD in steps of about 0.28 cm, consistent with cell-size quantisation. At a fixed x_MD near 41.2 cm, x_f spans about 1.1-1.3 m, nearly two cells, ordered by L_A; D_MD at x_f near 1.15 m also differs systematically with L_A. Front positions below 0.8 m are not shown. No fit coefficients or residuals are given.

**Literature.** None needed.

**Alternatives.** Both quantities change monotonically with time as the cavity pressure rises, so a correlation is expected without a direct link; the approximate collapse across L_A still shows a shared dependence, which is the authors' best reply: the linear trends are plainly there. It does not give the front position to better than one or two cells, or before 0.8 m.

**Standard practice.** P-18: mesh dependence of x_MD and D_MD is not shown.

**Strongest reading.** Approximately linear, monotonic relations over x_f ≈ 0.8-1.5 m, with an L_A-dependent scatter of one to two cells on inversion. This also covers the abstract's "position and size track the advancing gas front".

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5e,f
- **Would settle it:** Residuals of x_f predicted from (x_MD, D_MD), on a refined mesh.
- **Summary:** Trend holds over part of the cavity with mesh-step resolution and cell-scale scatter.

### E-05: Direct coupling to global state

**Claim (verbatim).** "This establishes a direct coupling between a localized supersonic structure and the global SLV propagation state." (p. 6)

**Internal evidence.** The evidence is a correlation between two outputs of the same run.

**Literature.** None needed.

**Alternatives.** Common cause: both follow the rise of downstream pressure with time; once x_f leaves the cavity the disk still evolves.

**Standard practice.** No perturbation test.

**Strongest reading.** The disk geometry and front position are correlated in these simulations.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e,f
- **Would settle it:** A run that changes downstream conditions at fixed front position and shows the disk responding.
- **Summary:** A correlation in time does not establish a direct coupling.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
