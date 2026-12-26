# Phase 3: Group B, Plume wavelength

### B-01: oxygen-free model predicts wavelength trends

**Claim (verbatim).** "A model that ignores oxygen predicts how their wavelength changes with cell density and chamber geometry" (abstract)

**Internal evidence.** This review re-solved the LSA (Eqs. S17–S20); its curves match the plotted ones. They convert wavelengths with 76 mm, but Methods give chambers 51 mm tall (the 1/8 chamber in Fig. 2B measures about 6 mm). For the same 3 mm chamber, panels A and B use S = 1, Pe_cell = 50; panel C's inputs give S = 1.8×10⁻³, Pe_cell = 3.3 (its Pe_cell implies Lz = 10 mm); Lz/b is 17. With Pe_cell = Lz/b and 51 mm, the gap-scan prediction rises if S at 3 mm is 0.3 or less, and is nearly flat (19, 15, 17, 22 mm at b = 0.6–6 mm) at the S = 1 of the other panels. Density and height predictions fall in the measured direction.

**Literature.** Not a literature question.

**Alternatives.** Each sweep may have used a different culture: measured wavelengths at b = 3 mm are 3.9, 15 and 8 mm in panels A, C and D. No densities are given per sweep.

**Standard practice.** P-24: inputs derived from stated dimensions and densities.

**Strongest reading.** Sec. V claims trends, not values, with S and Pe_cell known to an order-one factor. That holds for density and height; it does not cover panel C's factors of about 560 in S and 15 in Pe_cell against panel A.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 and caption; paper: Sec. VI.C
- **Would settle it:** Recompute all curves from one table of b, Lz, n0 and Vc per sweep.
- **Summary:** Density and height trends hold; the gap-width trend depends on an S and Pe normalisation unlike that of the other panels.

### B-02: LSA matches simulation

**Check.** Fig. S1A,B show simulated plume numbers on the LSA curve within a few plumes. The independent LSA gives N = 17.4 at S = 1, Pe = 50, as plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. S1A,B show close agreement; this review's LSA reproduces the curve values.

### B-03: density and height shorten wavelength

**Check.** Read from Fig. 2: 5.3 to 3.5 mm with density and 9.5 to 3.5 mm with height; end-to-end changes exceed run spread. Two runs per point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Both sweeps fall monotonically in the averages, by more than the ±1-plume bars end to end.

### B-04: gap widening lengthens wavelength

**Claim (verbatim).** "increasing b from 0.127 to 6.0 mm lengthens the wavelength from ∼ 2 to ∼ 18 mm" (Sec. II.B, p. 5)

**Internal evidence.** Fig. 2C means are about 2.0, 3.3, 26, 15 and 17.5 mm. The text omits the maximum at b = 1.5 mm, which all three runs show. The two narrowest gaps have one run each.

**Literature.** No outside source bears on it.

**Alternatives.** Plume counting at wide gaps, where funnels have two walls, could miscount.

**Standard practice.** P-17.

**Strongest reading.** Wavelength is shorter in the two narrow gaps than in the three wide ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2C
- **Would settle it:** Replicate runs at narrow gaps and a stated counting rule.
- **Summary:** End points are right; the rise is not monotonic, with a maximum near 26 mm at b = 1.5 mm.

### B-05: same direction in all sweeps

**Claim (verbatim).** "In all three sweeps the predicted wavelength changes in the same direction as the measured one" (Sec. II.B, p. 5)

**Internal evidence.** End to end, all three agree: in Fig. 2C the measurement goes from about 2 to 18 mm and the curve from 2 to 16 mm. Step by step it does not: between b = 1.5 and 3 mm all three runs fall (mean about 26 to 15 mm) while the curve rises, and at 1.5 mm the measurement is about 3.5 times the prediction.

**Literature.** Not a literature question.

**Alternatives.** A change of regime across wide gaps is possible and untested.

**Standard practice.** P-5, P-12.

**Strongest reading.** The sentence describes the net change across each sweep, as the preceding one does ("from 0.127 to 6.0 mm lengthens").

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2C; paper: Sec. II.B
- **Would settle it:** More gap widths between 0.75 and 6 mm with replicates.
- **Summary:** The net direction agrees in all sweeps, but the gap scan is not monotonic: measured wavelength falls from b = 1.5 to 3 mm while the prediction rises.

### B-06: LSA tracks simulated onset and measured rate direction

**Check.** Fig. S2 averages rise with density and height; in the gap scan 1/τ is flat between relative gap 5 and 12, which the caption says. The criterion for τ is only qualitative, and the gap curve carries the input choice of B-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The averages of 1/τ rise broadly with σmax; the caption states the flat stretch in the gap scan.

### B-07: tilt follows curve

**Claim (verbatim).** "The measurements follow it over most of the range: the wavelength grows from ∼ 8 mm at the vertical to ∼ 13 mm at 60◦" (Sec. II.B, p. 5)

**Internal evidence.** S0 is fitted at 0°, so the curve passes through that point. At 30° and 45° the means are about 6 and 7 mm against 9 and 10.5 mm. The caption states the fit.

**Literature.** No outside source bears on it.

**Alternatives.** Run-to-run spread at 0° (6.3 and 10.8 mm) is as large as the departures.

**Standard practice.** P-20.

**Strongest reading.** Wavelength at 60° is larger than at vertical, as the cos φ law predicts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2D
- **Would settle it:** More runs per angle and angles between 60° and 90°.
- **Summary:** Four angles, one fitted by construction and two below the curve; only 60° independently agrees.

### B-08: non-monotonic tilt

**Claim (verbatim).** "at 30◦ and 45◦ the wavelength falls below its value at ϕ = 0 before growing again" (Sec. II.B, p. 5)

**Internal evidence.** Runs at 0°: 6.3 and 10.8 mm. At 30°: 5.5 and 7.0 mm; at 45°: 8.5 and 6.4 mm. One run rises from 0° to 45°. The ±1-plume bars do not include this spread.

**Literature.** No outside source bears on it.

**Alternatives.** Sampling scatter between suspensions.

**Standard practice.** P-18, P-20.

**Strongest reading.** One of two runs shows a dip.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2D
- **Would settle it:** Several paired runs from the same suspension at 0° and 30°.
- **Summary:** The dip is smaller than the difference between the two runs at 0°.

### B-09: plumes need only upward swimming

**Claim (verbatim).** "Plumes require only upward swimming." (abstract)

**Internal evidence.** The model of Sec. II with swimming only upward is unstable and forms plumes in simulation (Fig. S1). In experiment plumes need in-plane gravity (Fig. 2D). This agrees with classical bioconvection theory as the paper describes it.

**Literature.** Evaporation alone can drive plumes in salty suspensions in open thin cells (C-003); the density dependence (B-03) and short onset make buoyant cells the simpler reading, though no killed-cell control is shown.

**Alternatives.** Evaporative salt accumulation at the open surface; not controlled, though the evaporation plumes of C-003 took far longer to develop than these.

**Standard practice.** P-7: a non-motile control is good practice and not required for this reading.

**Strongest reading.** Upward swimming by dense cells suffices to make plumes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S1; paper: Fig. 2D
- **Summary:** An oxygen-free upward-swimming model produces the instability, and plumes vanish when in-plane buoyancy does.

### B-10: flat chamber keeps front, no plumes

**Check.** Fig. 2D bottom frame matches the description. One frame; the number of repeats is not stated, and the movie does not include it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2D
- **Summary:** The 90° frame shows a surface line and a second line beneath it with nothing hanging.

## Group B summary

- Verdicts: 5 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
