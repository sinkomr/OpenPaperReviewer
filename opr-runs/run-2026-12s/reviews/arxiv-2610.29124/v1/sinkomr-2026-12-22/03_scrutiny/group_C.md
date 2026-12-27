# Group C: Model and simulated interference

### C-01: φ0 form of the current-phase relation

**Claim (verbatim).** "SOC at an inversion-symmetry-breaking interface mediates a coupling between the interfacial magnetization and the Josephson current, leading to a magnetization-dependent CPR" (p. 8, Eq. (1))

**Internal evidence.** Eq. (1) is a phenomenological form; I2 is added by hand.

**Literature.** Buzdin [C-003] derives a ground-state phase shift proportional to spin-orbit strength and exchange field in a Rashba magnetic weak link.

**Alternatives.** Not applicable to the statement of a model form.

**Standard practice.** Its applicability to a direct FTS/FTS contact is an assumption, which the paper states as following theory.

**Strongest reading.** With Rashba coupling and an in-plane moment, a φ0 term is allowed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003; paper: Eq. (1)
- **Summary:** The first-harmonic phase shift proportional to magnetization is Buzdin's φ0 junction.

### C-02: Both terms give a diode

**Check.** For a fixed nonzero φ0 (not a multiple of π), sin(φ - φ0) + i2 sin 2φ has unequal extrema. The condition that m+ be fixed, not induced by the current itself, matters in F-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1), Fig. 2e
- **Summary:** Follows from Eq. (1) for a phase shift that is not a multiple of π.

### C-03: Simulated Fraunhofer nonreciprocity

**Claim (verbatim).** "the critical current Fraunhofer patterns as a function of the external magnetic field are laterally shifted by the corresponding in-plane aligned magnetization, giving the dominant contribution to non-reciprocal transport." (Supp. Note 3B, Supp. Fig. 3c-d)

**Internal evidence.** Supp. Fig. 3c-d show shifted Ic+ and Ic- envelopes. Read at zero flux, |η| is about 2 % (x) and under 1 % (y), against about 10 % measured. Eqs. (S1)-(S3) are unchanged under h → -h, m → -m, φ → -φ, which requires Ic+(Φ) = |Ic-(-Φ)|. Panel d obeys this. Panel c does not: both peaks are at negative flux (-0.07, -0.13) and the nodes at -1.08 and +0.90. A remanent moment or added offset would do that; none is stated.

**Literature.** None needed.

**Alternatives.** A branch-dependent initial magnetization in the solver could explain panel c.

**Standard practice.** P-12: no quantitative overlay; parameters chosen by hand.

**Strongest reading.** A static model with induced moment can offset Ic+ and Ic- envelopes; it is not shown to give the measured zero-field value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Supp. Fig. 3a-d, Eqs. (S1)-(S5)
- **Would settle it:** The simulation code and initial state, and simulated η(B) overlaid on Fig. 2d.
- **Summary:** The simulation gives offset envelopes but almost no zero-field diode, and its x pattern is off-centre without a stated reason.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
