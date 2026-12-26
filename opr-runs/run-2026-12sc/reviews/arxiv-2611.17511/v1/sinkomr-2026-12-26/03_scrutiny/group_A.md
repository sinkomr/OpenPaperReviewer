# Scrutiny: group A, Samples, measurement and extraction

### A-01: Sample set

**Check.** The n column of Table S1 (8, 16, 17, 16, 7, 10, 12, 22, 16, 10) sums to 134 (P-9, P-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Sample counts add up.

### A-02: Area formula

**Claim (verbatim).** "include the overlap of the top electrode with the two sidewalls of the bottom electrode" (p4, p19)

**Check.** The formula is stated, but tb is never given. Inferred from lth = 340 nm and Ath = 0.141 um2: tb = (0.141 - 0.1156)/(2 x 0.34) = 37 nm, and the HAR minimum area (0.045 um2 for 0.2 x 0.15 um) gives the same. Sidewalls are 20 to 37 % of the smallest areas, so the number matters. Square Set A dimensions come from SEM of a duplicate wafer (p19).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p4, p19, Table 1 caption
- **Would settle it:** State tb for each process.
- **Summary:** The bottom-electrode thickness needed to compute every area is not stated.

### A-03: Origin of I1 and I2

**Claim (verbatim).** "result from sideband scattering of quasiparticles mediated by ABSs" (p4; Fig. 2b)

**Internal evidence.** The step at 2Delta/e is unambiguous (I1). A finite current exists between Delta and 2Delta and grows with area. But the shape in Fig. 2b (600 dpi crop) is not that of a two-particle step. The step at 2Delta is sharp (about 10 uV), while the current near Delta/e (about 190 uV) is at a minimum or in the noise and rises over 80 to 100 uV. The 0.153 um2 trace peaks near 270 uV and is flat or falling up to 340 uV.

**Literature.** In the tunnel limit theory gives a sharp onset at eV = Delta with step tau/2 of the main step [C-001]. My Floquet-Keldysh calculation for one channel with tau = 0.01 gives I/(tau Gn Delta/e) = 0.88, 1.29, 1.58, 2.21, 2.77 at eV/Delta = 1.05, 1.35, 1.5, 1.7, 1.8: a monotonic rise, not a maximum then a plateau.

**Alternatives.** Environmental resonances, or other non-junction processes. Greibe et al. [C-002] saw a comparable subgap step (2e-3) in Al/AlOx/Al junctions fall by up to two orders of magnitude when one electrode was driven normal, and concluded that pinholes do not explain it. Nothing here excludes this: no SIN, field or temperature control, no dI/dV (P-4, P-5, P-12).

**Standard practice.** An identification of MAR would show the onset at Delta/e and compare the I-V shape with theory (P-11).

**Strongest reading.** Some of the current between Delta and 2Delta is very likely two-particle Andreev current; that all of I2 is <tau2> of the junction's channels is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-001; C-002
- **Would settle it:** dI/dV around Delta/e compared with MAR theory, plus magnetic-field and temperature dependence or a SIN control.
- **Summary:** The onset and shape of the subgap current do not match the two-particle step, and no control excludes other sources.

### A-04: Step height scales as tau^n

**Check.** Cuevas et al. Eq. (30) gives the n-th tunnel-limit step proportional to tau^n [C-001]; my numerics agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard theory, confirmed in the cited Hamiltonian treatment.

### A-05: tau_e and Ne formulas

**Claim (verbatim).** "the two primary observables reflecting the behavior of" (p4, Eqs. 2-3)

**Internal evidence.** I2/I1 = <tau2>/<tau> needs a prefactor of one, which depends on where each current is read. The paper gives no voltage (P-3, P-6); Fig. 2b draws I2 over about 290 to 360 uV (1.6 to 2.0 Delta).

**Recomputation.** Theory [C-001] and my calculation give: jump at Delta = 0.5 tau times the jump at 2Delta; I(1.5 Delta)/I(2.05 Delta) = 1.1 tau; I(1.8 Delta)/(main step) = 1.8 tau. So the absolute tau_e and Ne carry an unstated factor of about 2 either way. Area exponents are unaffected if the window is fixed.

**Alternatives.** None beyond the choice of window.

**Strongest reading.** tau_e is proportional to the second-to-first moment ratio with a prefactor of order one that the paper does not fix.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p4, Fig. 2b; C-001
- **Would settle it:** State the bias window and fit the MAR lineshape.
- **Summary:** The absolute values depend by about a factor of two on an unstated read-off voltage.

### A-06: Gn scales with area

**Check.** Fig. 3a,d follow Gn = C A within the marker scatter; medians in Table S1 are consistent with them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Linear conductance-area relation is visible.

### A-07: Gn power law in exposure

**Claim (verbatim).** "decreases with oxidation exposure according to a powerlaw dependence" (p4)

**Check.** Fig. S3 plots tau_e and Ne/A, not Gn. The Rn A medians of Table S1 (676, 918, 1906, 3090 at 15, 30, 120, 240 Torr·min) do follow a power law of exponent about 0.55.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Table S1, Fig. S3
- **Would settle it:** Cite Table S1 or plot Gn against exposure.
- **Summary:** True from Table S1, but the figure cited does not show it.

## Group A summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03, A-05
- Registry changes made in this phase: none
