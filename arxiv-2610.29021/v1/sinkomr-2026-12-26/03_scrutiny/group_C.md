# Group C: Shapiro steps and diode effect

### C-01: Integer Shapiro steps

**Claim (verbatim).** "Microwave irradiation induces integer Shapiro steps." (Abstract; p. 7; Fig. 2)

**Internal evidence.** Fig. 2a-d show steps at integer multiples in A1, A2 and B1; Fig. 2e follows n h f/2e from about 4 to 20 GHz. h/2e = 2.07 uV/GHz reproduces the plotted voltages, for example -83 uV for n = -5 at 8 GHz. The text lists n up to ±4 while the figure also shows -5.

**Literature.** Integer steps in c-axis s-cuprate junctions were reported before [C-001][C-010].

**Alternatives.** Flux-flow resonances would not scale as nhf/2e over this frequency range.

**Standard practice.** Meets normal practice; B1 shows mainly the first step.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a-e
- **Summary:** Steps sit at nhf/2e in three samples and track frequency.

### C-02: Second harmonic subdominant

**Check.** No half-integer step is visible, which bounds the second harmonic at the measured conditions. All microwave data are at 6-6.5 K (T/Tc about 0.9); higher harmonics usually grow on cooling, so the statement does not extend to low temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2
- **Would settle it:** Shapiro maps at 1.6 K.
- **Summary:** Steps were measured only at 6-6.5 K, near Tc, where higher harmonics are suppressed.

### C-03: Diode effect in A1 and A2

**Check.** A1: from Fig. 1e, eta is about 0.15 at 6 K and 0.06 at 1.6 K. A2 appears only in Fig. 2c under 13.6 GHz drive, where microwave rectification cannot be separated. No field-reversal or thermal-cycle data are shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1e; Fig. 2c
- **Would settle it:** Zero-microwave I-V of A2 and a field sweep of the asymmetry.
- **Summary:** A1 is asymmetric without microwaves; A2 is shown only under irradiation.

### C-04: Diode requires second harmonic and TRSB

**Claim (verbatim).** "Phenomenologically, such a diode effect requires the CPR of the junctions to host second harmonic term and time-reversal symmetry breaking term [31,32]." (p. 8)

**Internal evidence.** The paper itself attributes the A1 asymmetry to trapped vortices (p. 6), an extrinsic route that needs no special term in the local current-phase relation.

**Literature.** Ghosh et al. explain the asymmetry of twisted Bi2212 junctions by vortex-induced, current-asymmetric Fraunhofer interference and estimate a self-field contribution [C-005]. Volkov et al. treat the intrinsic short-junction mechanism, where time-reversal breaking and a second harmonic enter [C-009]. Of the two works cited, the ac-drive study expands a general current-phase relation in harmonics, requires it to be asymmetric and gives a two-harmonic example, without saying under what conditions this arises [C-012].

**Alternatives.** Self-field with non-uniform current (Fig. 3c indicates non-uniformity), trapped vortices, microwave rectification.

**Standard practice.** Test field reversal, thermal cycling and size dependence before attributing a term to the CPR.

**Strongest reading.** Read as a statement about the effective current-phase relation of the whole junction (the sentence says "Phenomenologically"), a diode effect needs time-reversal breaking and more than one harmonic. It does not show that the interface coupling itself has an intrinsic second harmonic: self-fields and vortices can produce the effective one. The paper names trapped vortices on p. 6.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; paper: p. 6; C-009; C-012
- **Would settle it:** Diode efficiency against field, thermal cycle and junction size.
- **Summary:** True of the junction's effective current-phase relation; extrinsic self-fields or vortices can produce it without an intrinsic second harmonic.

### C-05: Diode efficiency 15% at 6 K

**Check.** (0.175 - 0.128)/(0.303) = 0.155 ± 0.02. At 1.6 K the same figure gives about 0.06, which the text does not mention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e
- **Summary:** Reading Fig. 1e gives 0.15.

### C-06: Larger than NbSe2 homojunctions

**Claim (verbatim).** "This value surpasses the typical value (around 10%) in NbSe2-NbSe2 homojunctions [28,29] and is comparable to that in the NbSe2-NbSe2 junction with intentionally introduced interface disorder [30]." (p. 6)

**Internal evidence.** 15% is from one device at one temperature.

**Literature.** The abstract of Ren et al. says weak coupling near 30 degrees greatly enhances the efficiency and strong coupling suppresses it [C-007]; values of below 1% (strong) and 10.4% at -35 mT (weak) were seen only in search-result summaries and are unverified. Lee et al. find near zero at low field in clean junctions (below 8% at higher field) and up to about 30% with degraded interfaces [C-006]. Ma et al. report a field-free effect; the value was not reached [C-008].

**Alternatives.** Not applicable.

**Standard practice.** Compare at matched field and reduced temperature.

**Strongest reading.** 15% is large compared with clean NbSe2 junctions, and within the range reported for disordered ones.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006; C-007; C-008
- **Would settle it:** Values from the three sources at matched conditions.
- **Summary:** Clean NbSe2 junctions are near zero at low field in the source read in full, so 10% is not shown to be typical.

### C-07: Susceptibility to extrinsic effects

**Check.** No homojunction control was made and no thermal or field cycling is shown. The 6 K value is 2.5 times the 1.6 K value, which the sentence does not address.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e
- **Would settle it:** Thermal-cycle and demagnetization tests on several devices.
- **Summary:** One device at one temperature, with no test of vortex trapping.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
