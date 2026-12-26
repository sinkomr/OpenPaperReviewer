# 03 Scrutiny, group E: Temperature, scope and outlook

### E-01: kBT = 60 µeV at 700 mK; MR of about 5 % is still seen

**Check.** kB × 0.7 K = 60 µeV, against 12-23 neV per electron at 0.1-0.2 mT. ED Fig. 6a shows the peak MR falling from about 30 % at 25 mK to 5 % at 700 mK.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** kBT = 60 µeV at 700 mK; MR of about 5 % is still seen.

### E-02: The stated model, with its thermal noise, gives at most about 1 % MR at 700 mK and washed-out resonances at base

**Claim (verbatim).** "The robustness of the MR that is the central phenomenology of this experiment is particularly telling, and clearly not consistent with thermal or voltage activation over an energy barrier. It is, however, consistent with the ferro-Josephson-like dynamics described above" (p. 6)

**Internal evidence.** The MR falls sixfold from 25 to 700 mK (ED Fig. 6a), so it is weakened strongly, not unaffected. In the paper's model the wall sits in a washboard with half-height M∥B = ħIc/e. At B∥ = 1 mT and Ic = 2.5 nA this is 10 µeV, against kBT = 60 µeV: γ = 0.17, and the zero-bias slope differs from the field-free one by 1.4 % of Rdw, so |MR| ≤ 1.4 %, against 4-5 % observed (≤ 2.5 % with the steepest traced slope, 3.3 nA/mT). The bound assumes Rdw ≫ R0; the base-temperature MR of 30 % suggests Rdw is nearer 0.3 of the total, which would tighten it unless Rdw grows with temperature. A slope above about 4 nA/mT with a large Rdw would evade it, and the paper says only 'a few nA/mT'. Calculation and assumptions: 05_methods.md, Topic 4.

**Literature.** Thermal fluctuations of a current-biased washboard round the threshold (Ambegaokar and Halperin, abstract only [C-010]); in the stochastic wall model there is no intrinsic pinning at any nonzero temperature [C-013]. Ref. 23's supplement finds the t2+2 dV/dI peak 'very weak by 200 mK' [C-003].

**Alternatives.** The authors' p. 6 suggestion that short walls act by inelastic tunnelling would be a different model, not yet worked out. A heavier coordinate than the model's (larger barrier per unit threshold, e.g. a torque gain above one), non-thermal stabilization, or a different mechanism.

**Standard practice.** A thermal analysis of the threshold is the normal next step for a macroscopic-coordinate claim (P-9). (P-9)

**Strongest reading.** The MR survives to 700 mK with reduced size; that alone does not favour any mechanism.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 6a; Eqs. 8-13; C-013; C-003
- **Would settle it:** dV/dI resonances against temperature, fitted with a thermally rounded threshold.
- **Summary:** The stated model, with its thermal noise, gives at most about 1 % MR at 700 mK and washed-out resonances at base.

### E-03: A sensitive nonlinear probe is shown; that it probes wall dynamics is unconfirmed

**Claim (verbatim).** "they establish nonlinear transport as a sensitive probe of isospin domain-wall dynamics at energy scales far below kBT." (Abstract)

**Internal evidence.** The sensitivity of nonlinear transport to µT fields is shown (B-05). The paper's own p. 6 says the effect would become such a probe 'Once confirmed', which the Abstract's 'establish' runs ahead of. That what is probed is isospin domain-wall dynamics is the point of C-04. The collective energy in the model is N∥ times the per-spin Zeeman energy, about 1-10 µeV, which is not far below kBT.

**Literature.** None.

**Alternatives.** See C-04.

**Standard practice.** A probe is established when what it measures is independently confirmed. (P-5)

**Strongest reading.** Nonlinear transport detects µT-scale in-plane-field effects that linear-bias thinking would miss.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-04
- **Basis:** paper: Methods; Abstract
- **Would settle it:** Independent confirmation (locking or imaging) that a resonance is a wall mode.
- **Summary:** A sensitive nonlinear probe is shown; that it probes wall dynamics is unconfirmed.

### E-04: Locking to a drive is the standard test of a Josephson-type relation

**Check.** With V = (ħ/e)⟨φ̇⟩, locking at frequency f gives steps at V = hf/e, about 4.1 µV per GHz. Heating and thermal rounding at GHz drive would have to be managed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Locking to a drive is the standard test of a Josephson-type relation.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
