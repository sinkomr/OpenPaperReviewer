# Group B

### B-01: peak signal against temperature

**Check.** Fig. 2a: the t = 0 peak at 200 K is about 20 % below the peaks at 40-130 K, which nearly coincide. The trend holds, mostly between 130 and 200 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 2a.

### B-02: normalization and total power

**Claim (verbatim).** "All temperature-dependent time traces are first normalized to 1 at t = 0 ps, which is equivalent to scaling them to an overall identical total reflected power." (Sec. III)

**Internal evidence.** The text equates setting the field to 1 at t = 0 with equal total reflected power. Reflected energy is proportional to the time integral of E^2, not to the square of one sample of E. Fig. 2b traces differ strongly at 0.2-2 ps after normalization, so their integrals of E^2 are not equal by construction.

**Literature.** No outside source needed (Parseval relation).

**Alternatives.** None.

**Standard practice.** Energy normalization would divide by the integral of E^2.

**Strongest reading.** The traces are peak-normalized.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III; Fig. 2b
- **Would settle it:** Normalize by integrated E^2, or drop the equivalence.
- **Summary:** Peak normalization does not equalize reflected power.

### B-03: oscillation modulus at 0.5 and 1.0 ps

**Claim (verbatim).** "with decreasing temperature, the modulus of oscillation amplitude at these exemplary time stamps increases" (Sec. III, Fig. 2c)

**Internal evidence.** Fig. 2c: at 0.5 ps the modulus grows on cooling (about 3.1 to 5.6). At 1.0 ps the value goes from -1.5 (200 K) through about 0.1 (120-125 K) to +0.8 (40 K): its modulus falls on cooling to Tp and then rises to about half its 200 K value. The axis of Fig. 2c (x10^-2) gives amplitudes ten times smaller than the same time stamps in Fig. 2b (about -0.55 at 0.5 ps).

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** Text and panels should agree (P-8).

**Strongest reading.** The modulus at 0.5 ps increases on cooling; at 1.0 ps the signed value increases.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b, 2c
- **Would settle it:** Correct the sentence and the Fig. 2c axis factor.
- **Summary:** At 1.0 ps the modulus decreases then increases; axis factor differs tenfold from Fig. 2b.

### B-04: slope change of temporal weight

**Claim (verbatim).** "the evaluated temporal weight exhibits a change in slope as the system approaches the phase-transition temperature" (Sec. III, Fig. 2d)

**Internal evidence.** Fig. 2d: rho rises from about 0.7 (135 K) to 2.2 (120 K) and 4.6 (40 K). The steepest interval is 120-125 K (about 0.15 per K), then 130-135 K (about 0.11), against 0.04-0.06 below 120 K. The sampling is 5 K near Tp and 10-20 K elsewhere. No uncertainty, repeat, or definition of rho is given.

**Literature.** No source needed.

**Alternatives.** A smooth steepening of carrier response (mobility, plasma edge) with no phase boundary; noise in a numerical derivative (rho also rises by about 0.2 at 150 K). Neither is excluded.

**Standard practice.** Define rho, give its noise, sample uniformly (P-2, P-5, P-9).

**Strongest reading.** rho changes fastest between about 120 and 135 K in this one temperature run.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** Repeat runs with uniform temperature steps and error bars on rho.
- **Summary:** A steep region is seen, but one run without errors does not locate a transition.

### B-05: weight attributed to Dirac carriers

**Claim (verbatim).** "as the system enters the topological phase, the formation of the Dirac cone enhances the density of free electrons (Dirac-like fermions)" (Sec. III)

**Internal evidence.** No measurement separates surface from bulk carriers.

**Literature.** For Pb0.77Sn0.23Se from this growth route, Hall data give electron density 2.3-3.2 x 10^18 cm^-3 (rising on cooling below 200 K), mobility rising several-fold on cooling, and a very small surface contribution to conductivity [C-003]. The rise in density is not a surface signature: quantum oscillations assign these carriers to the bulk.

**Alternatives.** Bulk mobility: it explains a stronger low-frequency reflection on cooling with no surface states. Penetration depth (c/omega_p, of order micrometres; estimate with n = 3 x 10^18 cm^-3, m* = 0.05 m0, eps = 25) is about 1000 times a surface-state thickness. Nothing in the paper excludes the bulk.

**Standard practice.** Separate surface and bulk by thickness, doping or gating (P-3, P-15).

**Strongest reading.** The reflected transient changes with temperature.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-003; paper: Figs. 2, 5a
- **Would settle it:** Thickness or carrier-density series that isolates a surface contribution.
- **Summary:** Bulk carriers, which dominate transport, are not excluded.

## Group B summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: splits or merges, or none: none
