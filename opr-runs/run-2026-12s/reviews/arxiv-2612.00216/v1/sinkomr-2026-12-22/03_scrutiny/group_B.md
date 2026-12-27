# Phase 3: Group B, Simulation

### B-01: Model capability

**Check.** The published abstract of [10] states that the model reproduces the plateau and its temperature dependence, with arbitrary geometries, and agrees qualitatively with n-Ge [C-001]. The preprint was read [C-002]. The support is qualitative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-002
- **Summary:** [10] reports this qualitatively.

### B-02: Model ordering at fixed voltage

**Claim (verbatim).** "The model predicts that 4H-SiC yields more current than Si at any given voltage (Fig. 1)." (Sec. II, p. 3)

**Internal evidence.** In Fig. 1 the SiC curve lies above Si at every voltage shown (e.g. about 2.5e-10 against 6e-13 A/V² at 1/V = 2e-3 V⁻¹). This is a statement about the model output.

**Literature.** Lower χ for SiC (3.1 against 4.05 eV) makes this expected.

**Alternatives.** Not a claim about experiment.

**Standard practice.** Gap/anode geometry used for the voltage scale is not given.

**Strongest reading.** The simulation predicts this ordering.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1
- **Summary:** Fig. 1 shows SiC above Si over the whole plotted range.

### B-03: Simulated temperature difference

**Check.** Read from Fig. 2, the difference at 1 mA is about 350 K. It is a model output; the paper says the temperatures are not quantitatively trustworthy.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** At 1 mA Fig. 2 gives roughly 1050 K for Si and 700 K for SiC.

### B-04: Silicon failure current premise

**Claim (verbatim).** "Silicon emitters of this class are observed to fail at ISi ≈ 50 µA [11]." (Sec. II, p. 4)

**Internal evidence.** The paper's own Si group curves end at 0.6, 0.15–0.3 and 1.0 µA (Fig. 4a–c), and p. 8 says the Si emitters were at their limit at about 1 µA. That is about 50 times below the premise.

**Literature.** The abstract of [11] describes etched silicon pyramids coated with metal, in sealed X-ray generators [C-004]. The 50 µA value is not in the abstract and the full text was not available.

**Alternatives.** The premise may be right for the coated emitters of [11]; it then does not describe uncoated FIB-milled pillars.

**Standard practice.** A calibration current should come from emitters of the same geometry and surface; here the paper had its own.

**Strongest reading.** At most, a different kind of Si emitter has been reported to fail near 50 µA.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; paper: p. 8; C-004
- **Would settle it:** The value and emitter description in [11]'s full text.
- **Summary:** The Si emitters tested here failed near or below 1 µA; [11] concerns metal-coated Si pyramids.

### B-05: Criterion 1 ratio

**Check.** The model output is read correctly: about 190/50 = 3.8. Its physical meaning rests on B-04; 365 K is, as the paper says, not a plausible failure temperature.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Fig. 2 markers give 53 µA (Si) and 194 µA (SiC) near 365 K.

### B-06: Criterion 2 ratio

**Claim (verbatim).** "Reading the corresponding currents from Fig. 2 gives ISi = 166 µA and ISiC = 1.56 mA, a ratio of ×9.4." (Sec. II, p. 4)

**Internal evidence.** 0.3×1690 = 507 K agrees with 506 K, but 0.3×3100 = 930 K, not 901 K. At 930 K Fig. 2 gives about 1.65 mA, ratio about 9.9.

**Literature.** Gomer's rule [12] was not opened; applying a rule about plastic deformation to a sublimating covalent crystal is an assumption.

**Alternatives.** Other thresholds give other ratios.

**Standard practice.** The temperature used should follow from the stated melting point (P-6); uncertainty on the ratio is absent (P-2).

**Strongest reading.** With Tm-fraction thresholds the model gives a ratio near 9–10.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4; paper: Fig. 2
- **Would settle it:** A corrected Tmax and the sensitivity of the ratio to the threshold fraction.
- **Summary:** 0.3×3100 K is 930 K, not 901 K, and the temperatures are unvalidated.

### B-07: Utsumi value in comparison

**Check.** The comparison itself holds: 3.8 and 9.4 both exceed either value. The number quoted is inconsistent. p. 2 states ×2.22 and p. 4 states ×2.72 for the same ratio; recomputation gives about 2.20. Both simulated ratios exceed either value, so the conclusion of the comparison is unaffected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; paper: p. 4
- **Would settle it:** Correct the number.
- **Summary:** Both criteria do exceed Utsumi's ratio, but it is ×2.22 on p. 2 and recomputes to about 2.2, not ×2.72.

### B-08: Predicted 4–10× advantage

**Claim (verbatim).** "predict that 4H-SiC should sustain between 4 and 10 times more current before thermal failure or vacuum breakdown (VBD)" (Abstract, p. 1; p. 9)

**Internal evidence.** The range is 3.8 (365 K) to 9.4 (901 K). The lower end depends on the 50 µA premise (B-04, contradicted by the paper's Si data). The model has no breakdown physics, so 'or vacuum breakdown' has no computation behind it. p. 4 states the temperatures cannot be trusted quantitatively.

**Literature.** The model's published validation is qualitative [C-001].

**Alternatives.** With the measured Si failure current (~1 µA) as criterion 1, Fig. 2 gives ~295 K and no meaningful ratio.

**Standard practice.** A prediction needs a stated failure mechanism and an uncertainty range from parameters (doping, κ(T), contact resistance) (P-2, P-11).

**Strongest reading.** Under two assumed maximum-temperature thresholds, the simulated SiC current is 3.8–9.4 times the Si current.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II; paper: Fig. 2
- **Would settle it:** A sensitivity study of the ratio, with a validated failure criterion.
- **Summary:** It is a range between two assumed temperature thresholds; breakdown is not modelled.

### B-09: Germanium comparison

**Claim (verbatim).** "Together with the agreement over four decades of current between the same model and the germanium measurements of Shepherd and Peria [16]" (Sec. V.A, p. 8)

**Internal evidence.** Not shown in this paper.

**Literature.** The [10] preprint reports agreement over four orders with a maximum factor of two in current versus surface field, with emitter height and gap unknown, and says quantitative comparison is not yet possible [C-002]. The published abstract says 'good qualitative agreement' [C-001]. [16] was not opened.

**Alternatives.** Comparing at reported fields bypasses the field-to-voltage and transport parts of the problem.

**Standard practice.** Cite [10] for the comparison and state that it is current-field, not I–V, and contains no thermal test (P-11).

**Strongest reading.** A current-field comparison for Ge agrees within about a factor of two.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-001
- **Would settle it:** The comparison figure of the published [10].
- **Summary:** [10] compares current against field, within a factor of two, and itself calls the agreement qualitative.

### B-10: Quantitative predictive power

**Claim (verbatim).** "this supports the use of the model for numerical prediction rather than merely qualitative reasoning." (Sec. V.A, p. 8)

**Internal evidence.** Simulated currents at the failure criteria are 50–166 µA (Si) and 190–1560 µA (SiC); measured group maxima are 0.3–1.0 µA and 0.9–9.8 µA. At equal voltage the model puts SiC far above Si; the data put it below over most of the range (p. 7 admits this).

**Literature.** [10] states only qualitative agreement [C-001], and its preprint says quantitative comparison is not yet possible [C-002].

**Alternatives.** Contamination is offered for the voltage reversal but not shown (D-05).

**Standard practice.** Quantitative use needs I–V and failure current reproduced, with uncertainties (P-11).

**Strongest reading.** The model is a qualitative tool for trends.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2; paper: Fig. 4; C-001
- **Would settle it:** Overlay of simulated and measured I–V and failure currents for the same geometry and gap.
- **Summary:** Absolute currents differ by orders of magnitude, the voltage ordering is reversed, and [10] claims only qualitative agreement.

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-08
- Registry changes made in this phase: none
