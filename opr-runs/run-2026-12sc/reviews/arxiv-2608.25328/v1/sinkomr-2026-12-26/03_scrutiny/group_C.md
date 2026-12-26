# Phase 3: Group C, Kinetic inductance and mechanism

### C-01: Bound on the kinetic inductance change

**Claim (verbatim).** "these calculations and data give a bound on the change in kinetic inductance of no more than 2.5pH/□ or a change less than 8%." (p. 4, Fig. 3)

**Internal evidence.** Fig. 3 reaches about 2.3 pH/□ at 47 mT; 2.3/30 = 7.7%. This holds for the perpendicular chip up to 47 mT.

**Literature.** Not needed.

**Alternatives.** Changes in mismatch or ground-plane inductance would also change the delay; all of it is assigned to L_k.

**Standard practice.** State the zero-field delay, the geometric inductance and the TWPASolver inputs (P-3). These are missing, so the right-hand axis cannot be re-derived.

**Strongest reading.** As written, for the perpendicular orientation and the stated assumption of a purely reactive change.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** The data reach about 2.3 pH/□ at 47 mT, under 8% of 30 pH/□.

### C-02: Comparison with GL

**Claim (verbatim).** "GL predicts a nonlinear trend with applied magnetic field, whereas the data show a linear trend. This suggests that the observed increase does not arise purely from screening currents" (p. 4, Fig. 3)

**Internal evidence.** GL and data agree to about 12–15 mT and separate above (Fig. 3). The curve uses λ_L = 450 nm, outside the 200–380 nm quoted on p. 2, and γ = 10, with no source or sensitivity study.

**Literature.** Not needed.

**Alternatives.** Vortex entry (strip estimate about 7 mT, claim A-02) ends the Meissner state the calculation assumes, so the calculation is not expected to hold there.

**Standard practice.** Justify inputs and show their effect on the curve (P-5).

**Strongest reading.** A Meissner-state calculation with these inputs does not describe the data above about 15 mT.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3 and p. 2
- **Would settle it:** The GL curve over the range of λ_L, ξ and γ allowed for this film.
- **Summary:** The shapes differ above about 15 mT, but the GL inputs are not justified and vortices were expected there.

### C-03: Compensation by re-tuning

**Claim (verbatim).** "magnetic field penetration does not destroy the superconducting state, rather it perturbs the kinetic inductance to a higher value, which can be compensated for in the operation of the device." (p. 4)

**Internal evidence.** The delay data (⊥) support a modest change in L_k. Compensation is not shown for ⊥: all averages at 17 and 20 mT are negative (Fig. 4 bottom left). For ∥, no delay or L_k data are given, and the best gain over all settings still falls with field above 0.75 T (Fig. 5).

**Literature.** Not needed.

**Alternatives.** Gain may be limited by loss, which re-tuning cannot remove.

**Standard practice.** Show gain at re-optimised settings against field for each orientation (P-5).

**Strongest reading.** The film stays superconducting over the tested fields, and part of the in-plane gain reduction at intermediate field can be offset by changing bias and pump frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4, 5
- **Would settle it:** Re-optimised gain against field for both chips, with L_k from delay for the parallel chip.
- **Summary:** Superconductivity survives, but no re-tuning is shown to restore perpendicular gain and in-plane L_k was not measured.

### C-04: Cause of the gain loss

**Claim (verbatim).** "we have determined that the loss of gain is unlikely to be due to suppression of the superconducting condensate under magnetic fields." (p. 5, conclusion)

**Internal evidence.** Gain disappears by 20 mT ⊥ while L_k has changed by only about 1 pH/□ (Figs. 3, 4), which argues against condensate suppression there. For ∥, where gain falls from 0.5 to 1.5 T, neither L_k nor insertion loss is reported.

**Literature.** [C-001] reports in its device that gap suppression alone does not explain the in-plane insertion loss, which supports the idea for a similar stack but was not measured here.

The paper also argues (p. 4) that the gain profile keeps its shape, which covers the ∥ traces of Fig. 4; no calculation shows what a given L_k change would do to that shape, and the optimum pump does move with field (D-10), so this is weak support for the in-plane case.

**Alternatives.** In-plane pair breaking, or vortices from a small perpendicular component; neither is measured.

**Standard practice.** Measure L_k and loss in the orientation the conclusion covers (P-5).

**Strongest reading.** Out of plane, the gain loss is not explained by the small change in L_k.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; Fig. 4
- **Would settle it:** Delay and unpumped |S21| of the parallel chip from 0 to 1.5 T.
- **Summary:** Shown, indirectly, only for perpendicular field up to 47 mT.

### C-05: Loss and on/off gain

**Claim (verbatim).** "a pure dissipation would be invisible in an on/off measurement of gain." (p. 4)

**Internal evidence.** Only loss that is lumped outside the amplifying region cancels in the on/off ratio. Parametric gain grows along the line with the local pump current, so distributed loss that attenuates the pump reduces on/off gain. The conclusion states that added dissipation "counteracts the amplification along the transmission line, reducing the peak gain", the opposite of this premise.

**Literature.** [C-002] distinguishes on/off gain from true gain (on/off reduced by insertion loss) and discusses insertion loss in its gain analysis.

**Alternatives.** Not applicable. No conclusion depends on the premise: the conclusion (p. 5) itself has dissipation reducing peak gain.

**Standard practice.** Report insertion loss with gain (P-11).

**Strongest reading.** A passive loss outside the gain region cancels in on/off gain; a loss that also weakens the pump does not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, conclusion
- **Would settle it:** A coupled-mode calculation with the measured loss applied to pump, signal and idler.
- **Summary:** Distributed loss attenuates the pump and signal inside the line and so lowers on/off gain, as the conclusion itself says.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
