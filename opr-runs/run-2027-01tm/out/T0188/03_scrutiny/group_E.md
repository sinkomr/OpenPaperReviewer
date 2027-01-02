# Scrutiny, group E: Torque and quantum oscillations

### E-01: Opposite torque

**Claim (verbatim).** "exhibits nearly opposite field dependence to that for zero-field-grown MnBi2Te4, reflecting the different spin configurations" (p.12, Fig. 4a,b)

**Internal evidence.** At 15-75 deg (Fig. 4c,d) both crystals have the same sign and main shape; the field-grown curves add a small low-field feature. At 0 and 90 deg torque vanishes by symmetry for perfect alignment, so the sign follows which side of the axis the crystal sits.

**Literature.** None needed: tau = M x H.

**Alternatives.** A sub-degree mounting difference: not excluded; no alignment or angle calibration is reported.

**Standard practice.** P-10.

**Strongest reading.** The two crystals give torque curves of the same family, opposite in sign at the symmetry angles; the field-grown one also has a low-field step, indicating a small net moment (Fig. 4a,b).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a-d
- **Would settle it:** Angle sweeps through 0 and 90 deg on both crystals.
- **Summary:** The large sign contrast appears only at 0 and 90 deg, where small misalignment sets the torque sign.

### E-02: Compensated FM from torque

**Claim (verbatim).** "impling that the spin structure for field-grown MnBi2Te4 cannot be purely ferromagnetic but instead a compensated FM" (p.13; Conclusions)

**Internal evidence.** Field-grown H_SF about 3-4 T, H1 about 8 (c) and 10 T (ab), H2 about 25 T; zero-field crystal 3.8-5.5, 11.5 and 26 T. The field-grown trace has a low-field step (Fig. 4a-c), so a net moment is present, as the authors argue.

**Literature.** Lai et al.: antiferromagnetic MnBi2Te4 has H_SF = 3.7 T, H1c about 8 T, H1ab = 10.9 T and gradual saturation toward 60 T [C-001].

**Alternatives.** The torque piece (a separate 'tiny' crystal) is largely ordinary A-type antiferromagnet with a minor ferromagnetic part: not excluded. An up-down-up stack, also antiferromagnetically coupled, could spin-flop too, so torque does not decide.

**Standard practice.** P-10, P-7: same crystal for torque and magnetization.

**Strongest reading.** The torque crystal behaves much like antiferromagnetic MnBi2Te4, plus a small net moment.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001
- **Would settle it:** Magnetization and torque on one and the same crystal.
- **Summary:** Torque resembling the antiferromagnet, plus a small low-field step, does not establish a compensated ferromagnetic structure.

### E-03: Torque angle statement

**Claim (verbatim).** "the field dependence of τ is soley determined by the angle between" (p.13)

**Internal evidence.** The paper's own tau = M x H has magnitude M(H) H sin(angle). M varying monotonically does not remove the factor M H.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** P-6.

**Strongest reading.** Sign changes of tau reflect the angle between M and H.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.13
- **Would settle it:** Reword.
- **Summary:** tau = M H sin(angle) depends on H and M(H) as well as the angle.

### E-04: 40 T oscillation

**Claim (verbatim).** "the field-grown sample exhibits a de Haas-van Alphen (dHvA) oscillation with a frequency of about half the value reported for zero-field-grown MnBi2Te4" (Abstract; p.14, Fig. 5)

**Internal evidence.** Six extrema between 1/H = 0.037 and 0.100 (about 2.5 periods). The background is not specified. FFT resolution over 8-35 T is about 1/(0.096 /T) = 10 T. No temperature or angle dependence; no oscillation visible in MR to 35 T. At exactly H parallel c oscillatory torque should vanish by symmetry, so the signal relies on tilt or anisotropy.

**Literature.** Lei et al. report 79.9 T in exfoliated electron-type flakes [C-004], not bulk crystals of the same kind.

**Alternatives.** Background residue from the magnetic features near 20-27 T seen in Fig. 4, which overlap the window. Not excluded.

**Standard practice.** P-4, P-11.

**Strongest reading.** A single periodic-looking residual near 40 T appears in one torque trace.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; paper: Fig. 3d; C-004
- **Would settle it:** Temperature and angle dependence, and stability under background choice.
- **Summary:** A weak 40 T residual over a few periods after background subtraction; not yet shown to be robustly dHvA.

### E-05: Hole band

**Claim (verbatim).** "this oscillation originates from a hole band" (p.15; Conclusions)

**Internal evidence.** kF = 0.347 /nm. Spin-degenerate sphere: n = kF^3/(3 pi^2) = 1.4e18 cm-3; cylinder with period c/3: 1.4e19 cm-3. Hall n is 2-2.4e20 cm-3 (D-05). The sign therefore belongs mainly to other carriers.

**Literature.** None.

**Alternatives.** An electron pocket, or a minority phase: not excluded.

**Standard practice.** P-11.

**Strongest reading.** The sample has dominant hole carriers and a separate small pocket may exist.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3e; paper: Fig. 5
- **Would settle it:** Angle-resolved oscillations and Fermi-surface calculation.
- **Summary:** The pocket would hold only a few percent of the Hall carriers, so the Hall sign does not identify it.

### E-06: Berry phase

**Claim (verbatim).** "The experimentally probed hole band has a nontrivial Berry phase for H // c." (p.17; Conclusions)

**Internal evidence.** Intercept 0.3 has no uncertainty; delta = -1/8 rests on E-05 and an assumed minimum cross-section. The paper's own alternative (2D) gives 0.60 pi. For torque the oscillation phase also depends on the sign of dF/dtheta and the extrema-to-index rule is not justified.

**Literature.** None verified.

**Alternatives.** Background choice shifts extrema and the intercept: not excluded.

**Standard practice.** P-2, P-11.

**Strongest reading.** A fan fit gives intercept 0.3 under the stated indexing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5d
- **Would settle it:** Full Lifshitz-Kosevich fits with temperature and angle data and error on the phase.
- **Summary:** A phase from a few extrema of one background-subtracted torque trace, with assumed hole and extremum type, does not establish it.

### E-07: kF versus band width

**Claim (verbatim).** "This value is larger than the calculated hole band width mentioned above" (p.16)

**Internal evidence.** 0.347 /nm < 0.4256 /nm; the diameter 0.694 /nm is larger than it. 'Width' is not defined.

**Literature.** None.

**Alternatives.** 'Width' may mean a half-width: cannot be told.

**Standard practice.** P-6.

**Strongest reading.** The measured orbit diameter exceeds the quoted calculated width.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.16
- **Would settle it:** Define the width.
- **Summary:** kF = 0.347 is smaller than 0.4256; only 2kF is larger.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 4 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-04
- Registry changes made in this phase: none
