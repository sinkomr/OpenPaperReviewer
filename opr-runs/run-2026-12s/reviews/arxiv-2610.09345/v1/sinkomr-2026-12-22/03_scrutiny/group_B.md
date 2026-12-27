# Scrutiny, group B: Calibration and polarization correction

### B-01: Initial 3He polarization

**Check.** Eq. 9 re-derived from Eqs. 1, 5, 8 (ratio = 2 cosh(O PHe)). Pa is insensitive to this error: dPa = O(1-Pa^2) dPHe, about 0.002.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 9; Fig. 5
- **Summary:** Eq. 9 is correct and the value is consistent with the NMR decay curve.

### B-02: Nuclear and NMR polarizations agree

**Claim (verbatim).** "confirming that the values of the 3He polarization deduced from the measurements of the nuclear reflection and the NMR signal showed good agreement" (Sec. 4.1, p. 14)

**Internal evidence.** Fig. 5 has three open circles; the first fixes the NMR scale, so two (21 h, 42 h) test it. Both lie on the curve within ±0.05-0.06.

**Literature.** None needed.

**Alternatives.** Agreement within errors would also allow a decay noticeably different from the NMR one: the whole 0-42 h change is about 0.22.

**Standard practice.** Adequate as a consistency check (P-9). Kenji is not shown.

**Strongest reading.** The two later nuclear points are consistent with the NMR decay within about ±0.06.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Would settle it:** More nuclear determinations, or smaller errors, for both cells.
- **Summary:** Only two points are independent of the normalization, with error bars about a quarter of the total decay.

### B-03: Polarizer polarization Pp

**Claim (verbatim).** "The values of Pp deduced from the measurements of the nuclear reflection were averaged, yielding Pp = 0.86 ± 0.06." (Sec. 4.1, p. 14)

**Internal evidence.** Eq. 10 gives PpPa from a nuclear peak. Fig. 6(a), summing the 14 omega points: ++ = 12.0e-3, +- = 1.27e-3, asymmetry 0.81, so Pp = 0.81-0.85 for Pa = 0.99-0.95. Fig. 4(c), subtracting the flat level (0.055, 0.045) and summing X = 34-39: ++ = 4.64, +- = 0.05, asymmetry 0.98 (0.90 even with no subtraction over X = 35-38). With Pa = 0.99 that is Pp of about 0.98, or at least 0.91. Reading uncertainty of the summed +- is about ±0.05, so asymmetry 0.98±0.02. Sec. 4.1 (p. 13) presents Fig. 4 as the t = 0 measurement, where Pa is highest, so a low Pa cannot reconcile it with 0.86. The individual Pp values, their number and their times are not given.

**Literature.** Eq. 10 follows from Eqs. 1 and 2 (re-derived).

**Alternatives.** Possible: the two datasets differ in cell, omega or background treatment, and the paper says Pp includes environmental background and guide-field depolarization (p. 14), though Sec. 3 treats it as constant. If Pp were 0.98, a lower Pa could not explain 0.81 within the Fig. 5 range (it would need PHe near 0.34); Fig. 4(c) may integrate a region that is not the one used for Pp. Nothing in the paper settles this.

**Standard practice.** Pp is normally reported with its individual determinations and checked for constancy (P-12, P-3).

**Strongest reading.** Pp = 0.86±0.06 is consistent with the Fig. 6(a) scan; it is not shown to describe all the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); Fig. 6(a); Eq. 10
- **Would settle it:** List every Pp determination with time, cell and integration region, and reconcile Fig. 4(c) with Fig. 6(a).
- **Summary:** The two nuclear datasets shown imply very different PpPa (about 0.98 and 0.81); only the second fits the quoted value.

### B-04: Background model

**Claim (verbatim).** "In the present experiment, the background signals were mainly due to imperfect shielding of the detector and the neutron flight path." (Sec. 3, p. 11)

**Internal evidence.** The rim-weighted background looks similar in Fig. 4(a) and (b). No off-Bragg data versus time or 3He state are shown.

**Literature.** No outside source.

**Alternatives.** Background that passes through the 3He cell scales with Ta, which more than halves over a cell's use (Fig. 5); one time-independent map would then over- or under-subtract.

**Standard practice.** Background measured in both 3He states and at more than one cell age (P-5).

**Strongest reading.** A flat background dominated by stray neutrons that bypass the cell would satisfy the assumption.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 3; Fig. 4(a),(b)
- **Would settle it:** Off-Bragg maps in both spin states early and late in a cell's use.
- **Summary:** Background origin and its independence of time and spin state are assumed, not tested.

### B-05: Two channels suffice

**Check.** From the quoted positions the component of Q along the vertical polarization is at most 5% of |Q|; the chiral term scales with it, and it vanishes for the collinear models considered. The general polarized theory is [C-008] (abstract only).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3; C-008
- **Summary:** Separated nuclear and magnetic peaks and P nearly perpendicular to Q justify the assumption.

### B-06: Correction equations

**Check.** The determinant of the Eq. 1-2 matrix is 2Pp(Pa1+Pa2); the inverse matches Eqs. 3, 4 and 13. Matrix formalism as in [C-005] (abstract only).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 1-4, 13
- **Summary:** Re-inverting the 2x2 system reproduces Eqs. 3, 4 and 13.

### B-07: Correction established and validated

**Claim (verbatim).** "We established the correction procedure for the time-dependent neutron polarization and transmission using a nuclear Bragg reflection and the NMR signal, and confirmed its validity." (Sec. 5, p. 21)

**Internal evidence.** The corrected +- at (H,0,2) is zero within error (Fig. 6(b)). But Pp was obtained from the asymmetry of this same 102 reflection assuming I+- = 0, so a vanishing corrected +- follows from the calibration when the data are representative. The paper does not say whether the Fig. 6 scan was among the averaged data. The Fig. 4(c) asymmetry disagrees with Fig. 6(a) (B-03).

**Literature.** The matrix correction itself is established [C-004, C-005] (abstracts).

**Alternatives.** The Fig. 6 scan is a separate omega scan, so it does exercise the time-dependent algebra; but it has the same known-zero reflection that fixed Pp. An error common to all data (wrong background, pixel dependence of Pa, a sign convention) would partly be absorbed into Pp.

**Standard practice.** An independent test uses a reflection or time not used in calibration, or a sample of known flipping ratio (P-12, P-13, P-5).

**Strongest reading.** The procedure is implemented consistently and, for the 102 scan, removes the leakage to within about 2-3% of the peak.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4.1; Fig. 6; Fig. 4(c)
- **Would settle it:** Correct a second nuclear reflection, at a different detector position and cell age, with Pp fixed from 102, and report the residual +-.
- **Summary:** The check reuses the calibrating reflection, so it shows self-consistency, not an independent validation.

### B-08: Reciprocal-space reduction

**Claim (verbatim).** "We also establish a data reduction procedure to convert the 2D intensity maps into three-dimensional intensity distributions in reciprocal space, correcting for the effect of imperfect 3He polarization." (Abstract)

**Internal evidence.** The 102 peak falls at H = -1.00 (Fig. 6(b)) and the sliced maps are shown (Fig. 7). The algebra is checked (B-06).

**Literature.** UB-matrix mapping is routine.

**Alternatives.** None relevant to the existence of the procedure.

**Standard practice.** Code and pixel-to-Q calibration are not given (P-1, P-2); the description suffices for the principle. Its accuracy depends on B-03 and B-07.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3; Figs. 6(b), 7
- **Summary:** The procedure is described and applied, with peaks at the expected indices.

### B-09: Ta curve from Eq. 5

**Claim (verbatim).** "The time evolutions of Ta(t) and Pa(t) were also obtained using Eqs. 5, 6, and 7, as shown in Fig. 5." (Sec. 4.1, p. 14; Fig. 5)

**Internal evidence.** With rho d = 18.8, O = 3.53. At t = 0 (PHe = 0.82) Eq. 5 gives 0.265 for Tcell = 1 and 0.242 for 0.91; plotted 0.260±0.004. At 60 h (PHe = 0.519): 0.094 and 0.085; plotted 0.096±0.004.

**Literature.** None.

**Alternatives.** A different rho d for this plot could also explain it.

**Standard practice.** State what was plotted (P-10).

**Strongest reading.** Pa(t) reproduces; Ta(t) has the right time dependence with the glass factor apparently omitted. A constant factor is absorbed in the scale Tp if both cells have the same Tcell.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** Medium
- **Basis:** paper: Eq. 5; Fig. 5
- **Would settle it:** The expression used for the dotted curve.
- **Summary:** The plotted Ta matches Eq. 5 with Tcell set to 1, not 0.91.

## Group B summary

- Verdicts: 4 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-06, B-07, B-08
- Registry changes made in this phase: none
