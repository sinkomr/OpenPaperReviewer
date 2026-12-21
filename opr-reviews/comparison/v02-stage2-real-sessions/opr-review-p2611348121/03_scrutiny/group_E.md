# Group E: Synthetic validation and generality

### E-01: Tighter bounds leave only 6 eÅ vertical configurations

**Check.** The statement matches the text and Fig. 3c for the one circled synthetic TLF (vertical, 6 eÅ), whose configurations remain vertical with 6 eÅ except one at 5 eÅ. As a validation it is self-consistent only: the synthetic observables come from the same simulator used for the inversion ("inverse crime", C-012), so recovery of the true configuration shows the search works, not that it is accurate for a real device with model error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 3c shows what the text states, for one synthetic TLF generated with the same model

### E-02: Volume contracts to z = 16 to 38 nm, x width 2 nm, y width 5 nm

**Check.** The numbers match the text on p. 4 and Fig. 3c. The location of the synthetic fluctuator is not stated in text or caption, only marked in Fig. 3a. The case is one TLF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the printed extents follow from the text and figure for the single synthetic TLF

### E-03: More effective for vertically oriented fluctuators

**Claim (verbatim).** "This method is generally more effective at more precisely localizing vertically oriented fluctuators." (p. 4)

**Check.** Evidence: Fig. 3 (one vertical, 6 eÅ) and Fig. 7 (three horizontal at 7, 9 and 4 eÅ; one vertical at 2 eÅ). The three horizontal cases give large volumes spanning tens of nm in all directions, which supports the direction of the claim. "Generally" rests on five cases with orientation confounded by position and dipole magnitude, and no statistic. First-principles reasoning supports it: vertical dipoles couple to the vertical gate fields that dominate (see D-03 calculation), horizontal ones to fringe fields.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 7, App. D
- **Would settle it:** many synthetic TLFs per orientation at matched depths and dipoles, with the localization volume reported as a function of orientation
- **Summary:** the five cases show the trend; "generally" is not supported by a statistic

### E-04: Vertical fluctuators have larger lever arms on average

**Claim (verbatim).** "Additionally, among the synthetic TLFs tested, vertically oriented fluctuators exhibit, on average, larger gate-TLF detuning lever arms than their horizontally oriented counterparts." (p. 4)

**Check.** No lever arms for the synthetic TLFs are tabulated; Fig. 6b shows one set only. The statement is plausible from the geometry (E-03) but is asserted. 

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, App. D; Fig. 6b
- **Would settle it:** a table of the simulated lever arms of the synthetic TLFs by orientation
- **Summary:** plausible, but no lever arms of the synthetic TLFs are shown

### E-05: A vertical fluctuator is much more likely to be measured

**Claim (verbatim).** "This indicates that it is much more likely that a vertically oriented fluctuator is measured because they result in a stronger shift to the chemical potential of the sensing dot compared to horizontally oriented fluctuators of the same electric dipole moment." (p. 4)

**Check.** Fig. 4 counts the configurations (on the uniform search grid) with a shift below a 20 µV threshold: about 1, 4.5 and 5.5 × 10⁶ for z, x and y orientations (±0.3, read from Fig. 4d), so far fewer vertical configurations than horizontal ones fall below the threshold. This supports a detection-bias statement for equal dipole moment and uniform position. The statement "it is much more likely that a vertically oriented fluctuator is measured" needs a prior over the orientation and size of real TLFs and a sourced noise threshold (the 20 µV is not from [15], Q-20). It also does not bear on whether this TLF is vertical, since the data decide that (Fig. 8).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, p. 4; C-001
- **Would settle it:** a sourced detection threshold and a prior on orientation, with the detection probability computed over both
- **Summary:** Fig. 4 shows lower detectability for horizontal dipoles; "much more likely" needs a threshold and a prior

### E-06: Applicability across positions, dipole moments and orientations

**Claim (verbatim).** "We further demonstrate the applicability of this approach across a range of fluctuator positions, electric dipole moments, and orientations" (Conclusion)

**Check.** Five synthetic TLFs (Figs. 3, 7): the true location (yellow crosses) appears to lie within, or at the edge of, the surviving volume in all four of Fig. 7 (3-D plots, read by eye). The approach runs for all of them; its precision does not hold up for the horizontal ones (volumes of tens of nm in every direction, "all electric dipole moments tested are represented" App. D). With one forward model and no stated coverage statistic, "applicability" is shown in the sense of recovering containment in self-generated cases.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 7, App. D; C-012
- **Would settle it:** coverage and bias over many synthetic TLFs, generated with a different or perturbed model
- **Summary:** five self-generated cases are recovered; precision is poor for horizontal dipoles and no coverage is quantified

### E-07: Large volume under the larger uncertainties

**Check.** Matches the text and Fig. 3b (z = 5 to 79 nm; x = −179 to −65; y = 178 to 265; dipoles 3 to 10 eÅ). Volume about 7 × 10^5 nm³ (calculation). Consistent with the larger assumed uncertainties.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3b and the text agree

## Group E summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06 (F-01, F-03)
- Registry changes made in this phase: none
