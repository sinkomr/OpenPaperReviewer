# Group C

### C-01: t0 = 630 s

**Check.** 600 s hold plus a 30–40 s transient gives 630–640 s. Relaxation during the heating ramp, whose rate is not given, is not counted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the stated procedure.

### C-02: t0 = 100 s in the Table 1 caption

**Check.** Recomputed: the tabulated ∆S/kB follow from t0 = 630 s (to 0.1). With 100 s they would be 4.0–7.0.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, Eq. 15
- **Would settle it:** Correct the caption to 630 s.
- **Summary:** The caption value is wrong.

### C-03: f0* for Pd-Cu-Ni-P

**Check.** Eq. 2 with f0 = 10¹² Hz and ∆S/kB = 2.8–3.9 gives f0* = 1.6–4.9×10¹³ s⁻¹; 3×10¹⁸ s⁻¹ would need ∆S/kB ≈ 14.9. Eq. 11 gives f0app ≈ 1.5×10¹³ s⁻¹.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. 2, 11, Table 1
- **Would settle it:** State how f0* was obtained or remove it.
- **Summary:** The value disagrees with the paper's own equations by about five orders of magnitude.

### C-04: Brink et al. on interstitials and the boson peak

**Check.** [33] (preprint, full text) models CuNiCoFe: interstitials inserted in the crystal produce a boson peak that grows with their number, and the glass and amorphous Cu show low-frequency excess states [C-003]. These are simulations.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The source reports what it is cited for.

### C-05: Choice of f0

**Claim (verbatim).** "the true vibration frequency f0 = 1 × 1012 Hz seems to be a reasonable choice." (§5, p. 5)

**Internal evidence.** Argued from the boson-peak frequency of simulated glasses (C-04).

**Literature.** [33] supports a low-frequency vibrational excess near 1 THz [C-003]; it does not identify it with an attempt frequency. [35], by an overlapping group, uses (2–3)×10¹² Hz for the same defects [C-001].

**Alternatives.** The Debye-scale 10¹³ s⁻¹ is the usual choice. Recomputed with t0 = 630 s: f0 = 2.5×10¹² Hz gives ∆S/kB = 1.3–4.2; 10¹³ gives −0.1 to 2.8; 10¹⁴ gives −2.4 to 0.5.

**Standard practice.** The sensitivity of the result to f0 should be tabulated (P-14). The paper states the dependence but gives no range.

**Strongest reading.** 10¹² Hz is one defensible order of magnitude within an uncertainty of at least a factor of a few.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §5; C-001; C-003
- **Would settle it:** An independent measurement of the prefactor for this relaxation process.
- **Summary:** Plausible as one choice, not established, and the result depends on it directly.

### C-06: ∆S/kB from 2.1 to 5.1

**Claim (verbatim).** "the ∆S/kB values are quite significant, ranging from 2.1 to 5.1." (§5, p. 5; §6)

**Internal evidence.** Recomputed from Eq. 15 with t0 = 630 s: the table reproduces to 0.1 (three Zr-Cu B/G0 entries, 1.02, 0.62, 0.39, should be 0.93, 0.57, 0.36, which moves ∆S/kB by about +0.1). No uncertainty is given. From f0 alone (10¹²–10¹⁴ Hz) every value shifts by up to 4.6; a 5% change in A shifts them by 1.8; A = 3.1×10⁻³ instead of 3.17×10⁻³ eV/K lowers them by 0.8.

**Literature.** [35] reports 3.6 ± 2.1 to 14.8 ± 5.5 for a different process by a different method [C-001].

**Alternatives.** As for A-10: the offset can be an artefact of A, f0 and t0. Sign and size are not fixed by the data.

**Standard practice.** An error budget over A, f0, t0 and ∆H(T) is needed (P-11, P-14, P-15). The paper calls the values "rather crude" but still concludes they are significant.

**Strongest reading.** The numbers are the correct output of Eq. 15 for the chosen inputs; spread between states reflects ln(B/G0).

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** A-10
- **Basis:** paper: Eq. 15, Table 1
- **Would settle it:** An independent determination of ∆S with stated uncertainty.
- **Summary:** Arithmetic reproduces, but the values are not established as activation entropies; even their sign depends on inputs.

### C-07: Agreement with 4–15

**Claim (verbatim).** "These values generally agree with the activation entropy of defect reorientation ∆Sr … in the range 4 ≤ ∆Sr/kB ≤ 15" (§5, p. 5)

**Internal evidence.** Of the 20 tabulated values only four reach 4 (4.0, 4.0, 4.3, 5.1); sixteen lie below the quoted range.

**Literature.** [35] does report ≈4 to ≈15, with uncertainties of 2.1–5.5, and calls its accuracy relatively low [C-001]. It concerns a fast reorientation process, which the paper says is not the same quantity.

**Alternatives.** Partial overlap is expected from broad ranges. The authors could reply that the lower values of [35] carry large uncertainties (3.6 ± 2.1, 5.2 ± 2.8 in its Table 3), within which the present 2.1–5.1 overlap. That softens the disagreement, but the sentence names the range 4–15, below which sixteen of the 20 values lie, and the paper does not make the argument from uncertainties.

**Standard practice.** A comparison needs the same glasses and process (P-8).

**Strongest reading.** The upper end of the present values overlaps the lower end of the cited range.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; C-001
- **Would settle it:** Both methods applied to the same glass.
- **Summary:** Most values fall outside the range they are said to agree with.

### C-08: Entropy per defect 18–32 kB

**Check.** [36] was opened as an abstract only: it gives a defect formation entropy of 10 kB to 20 kB for its four glasses [C-002]. [35] quotes an "entropy per defect" of "18 to 32" and its reference for it is [36] itself [C-001]. The full text of [36], which was not read, may therefore report that range for a quantity or sample set the abstract does not mention. The number cannot be judged from what was read.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Would settle it:** Read the full text of [36], or have the paper say where in it 18–32 is given.
- **Summary:** The abstract of [36] gives 10–20 kB; its full text was not read.

### C-09: Consistency with entropy per defect

**Claim (verbatim).** "These ∆S/kB-values are generally consistent with the large values of the entropy per defect in MGs" (§6, p. 6)

**Internal evidence.** 2.1–5.1 against the paper's 18–32 is smaller by a factor of 3.5 to 15. §5 itself says the quantities are not the same, and that only the large values of those other quantities "have to be outlined". That answers an objection from the non-overlapping ranges alone, since different quantities need not agree; it does not supply a sense in which they are consistent.

**Literature.** Against the 10–20 kB of the abstract of [36] the values are still a factor of 2 to 10 smaller [C-002].

**Alternatives.** Both being "large" is not a quantitative agreement, and no relation between the two quantities is given.

**Standard practice.** A consistency claim needs a predicted relation (P-8).

**Strongest reading.** Both quantities are of order kB or larger and positive.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §5, Table 1; C-002
- **Would settle it:** A model linking activation entropy to defect entropy, with a numerical prediction.
- **Summary:** Different quantities with non-overlapping ranges, and no relation between them is given.

### C-10: ∆S rises toward Tg

**Claim (verbatim).** "a clear trend for increasing the activation entropy by about 39% − 74% with growing testing temperature from 0.80 Tg to 0.89 Tg for all MGs" (§5, p. 5; §6)

**Internal evidence.** Recomputed from Table 1: 39, 74, 71, 50, 67%. The absolute increases, 1.1–1.7 kB, equal the fall of ln(B/G0), independent of f0 and t0. The percentages divide by an offset that those choices set.

**Literature.** No outside data used.

**Alternatives.** The fall of B with temperature is the measured fact. It could reflect T-dependence of ∆H or of the prefactor, or a failure of ∆H = A T; Eq. 15 assigns all of it to ∆S because ∆H/kBT is fixed at A/kB (P-6, P-15).

**Standard practice.** Replicates and uncertainties are absent, though the trend is monotonic in all five glasses.

**Strongest reading.** B/G0 falls monotonically from 0.80 to 0.89 Tg in all five glasses; within the model this is a rise of 1.1–1.7 in ∆S/kB.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-10
- **Basis:** paper: Table 1, Eq. 15
- **Would settle it:** Separate ∆H(T) from ∆S(T) by an independent measurement.
- **Summary:** The monotonic trend in B is measured; the percentages and their reading as entropy depend on the model.

### C-11: Enhanced structural disorder

**Claim (verbatim).** "This indicates a significantly enhanced role of structural disorder in the relaxation kinetics upon approaching the glass transition." (§5, p. 5)

**Internal evidence.** Rests only on C-10. No structural measurement is made.

**Literature.** None cited.

**Alternatives.** The same trend follows from the paper's assumption ∆H = A T combined with slower viscosity growth at higher T.

**Standard practice.** A claim about disorder needs a measure of disorder.

**Strongest reading.** A hypothesis to test.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-10
- **Basis:** paper: §5
- **Would settle it:** A structural or thermodynamic measure of disorder for the same states.
- **Summary:** Inferred from a model-dependent number alone.

### C-12: t0 = 60 s gives 4.5–7.4

**Check.** Recomputed: 4.52–7.47.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic reproduces.

### C-13: Entropy effect fades with relaxation

**Claim (verbatim).** "the entropy effect is most significant at short times but decreases with ongoing structural relaxation." (§5, p. 5)

**Internal evidence.** Drawn from changing the assumed t0 in Eq. 15 with B held fixed. That changes an input, not the age of a sample. No ∆S is computed as a function of measurement time.

**Possible reply.** B is constant in Eq. 5, so a longer t in Eq. 15 gives a smaller ∆S. But Eq. 15 holds ∆H fixed at A T, the value assigned to the start of the run, while the paper's own Eq. 10 has ∆H growing as ln t at fixed ∆S. The time dependence can sit in either quantity.

**Literature.** None cited.

**Alternatives.** The ln t0 dependence is built into Eq. 15.

**Standard practice.** A time evolution needs values at successive times under one analysis.

**Strongest reading.** Under Eq. 15 a larger assumed t0 gives a smaller ∆S.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §5, Eq. 15
- **Would settle it:** ∆S extracted at several real ageing times with ∆H determined independently.
- **Summary:** Sensitivity to an assumed parameter is read as physical evolution.

### C-14: Detectable by entropy calculations

**Check.** No structural comparison is shown and the entropy route is not established (A-10).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-13
- **Basis:** paper: §5
- **Would settle it:** Demonstrate detection against an independent probe.
- **Summary:** Depends on the unestablished method.

### C-15: First mention in the literature

**Check.** No literature survey is given. [35] already states a first estimate of activation entropy for a related process [C-001]. A search by this review cannot establish that no earlier statement exists.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001
- **Would settle it:** A documented literature search.
- **Summary:** Priority claim not checkable here.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 5 Unsupported, 3 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: C-06, C-10
- Registry changes made in this phase: C-07 and C-09 marked not headline: title and abstract do not depend on the literature comparisons
