# Phase 3: Group C, Method and the FeSe reference

### C-01: Signal is dP/dH

**Check.** Standard for field-modulated CW EPR; resonator background is also part of the signal. Checked against paper: Sec. 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard for field-modulated CW EPR; resonator background is also part of the signal.

### C-02: Nonlinear field dependence implies superconductivity

**Claim (verbatim).** "The existence of such nonlinear magnetic-field dependences indicates superconductivity of the sample and its belonging to the class of type II superconductors [15]." (Sec. 2, p. 2)

**Internal evidence.** The argument runs one way: vortices give field-dependent absorption. No step shows that only superconductors do.

**Literature.** [15] (read as arXiv:2608.06602) studies an FeSe crystal whose Tc it fixes by magnetometry [C-015]; it shows what a known superconductor does, not the converse. Field-dependent low-field absorption also occurs in non-superconducting magnetic materials [C-019].

**Alternatives.** Magnetoresistance of conducting grains; ferro- or ferrimagnetic resonance and low-field absorption from Fe-rich or Fe7Se8 phases; resonator and quartz background. No control excludes any (P-4).

**Standard practice.** A superconductivity assignment from microwave loss needs an onset temperature, hysteresis or phase behaviour, and a second method (P-12). (checklist P-4, P-5, P-12)

**Strongest reading.** For a crystal already known to be superconducting, the curves change at its Tc.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 2; C-015; C-019
- **Would settle it:** Empty-resonator and non-superconducting FeSe-derived powder spectra under identical settings.
- **Summary:** Vortices can cause field-dependent loss, but the converse does not follow; many other sources give curved signals.

### C-03: Crystal signal flat at 11 K

**Check.** Fig. 1 shows a flat trace apart from two narrow resonances. Checked against paper: Fig. 1; C-015.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 1 shows a flat trace apart from two narrow resonances.

### C-04: Resonances at 1400 and 3400 Oe, g = 4.2 and 2.0

**Claim (verbatim).** "the dependence at T=11 K shows two resonant EPR signals: a broader one at 1400 Oe and a narrower one at 3400 Oe, corresponding to g-factor values of 4.2 and 2.0, respectively [15]." (Sec. 3.1, p. 3)

**Internal evidence.** hν/μ_B = 0.672 T at 9.407 GHz, so g = 6720 Oe / H: 1400 Oe gives 4.8 and 3400 Oe gives 1.98. Fig. 1 shows the low-field feature near 1580 ± 50 Oe (g = 4.25).

**Literature.** [15] gives 1400 Oe with g ≈ 4.8 [C-015].

**Alternatives.** None.

**Standard practice.** Quote field and g consistently. (checklist P-2)

**Strongest reading.** Two resonances near g = 4.2-4.8 and 2.0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-015
- **Would settle it:** State the measured resonance field.
- **Summary:** 1400 Oe gives g = 4.8; the plotted feature is near 1580 Oe, which does give 4.2.

### C-05: Crystal minima near 1300 Oe

**Claim (verbatim).** "These dependences have minima in the region of a magnetic field of about 1300 Oe with two branches to the left and right of this minimum." (Sec. 3.1, pp. 2-3)

**Internal evidence.** Read from the vector markers of Fig. 1: running-median minima at about 1750 Oe (6.2 K) and 2350 Oe (3.5 K), each broad (± 400 Oe). At 1300 Oe both traces are still falling.

**Literature.** [15] states the minima are at 2000-2500 Oe [C-015].

**Alternatives.** None.

**Standard practice.** Text should match figure. (checklist P-2)

**Strongest reading.** Broad minima between about 1700 and 2500 Oe.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-015
- **Would settle it:** Correct the field.
- **Summary:** The plotted minima lie near 1750 Oe (6.2 K) and 2350 Oe (3.5 K).

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
