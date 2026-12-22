# Group D: Interpretation and conclusions

### D-01: Observation of a violation

**Check.** Follows from C-01: a single dot, violations at 0.5, 2 and 3.25 T.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3b-d shows it.

### D-02: Attribution to electron-electron interaction

**Claim (verbatim).** "This unambiguously proves the presence of correlations induced by electron-electron interaction." (Sec. VI, p. 6; abstract)

**Internal evidence.** The violating fields are described by a three-state model whose single-occupancy constraint is Coulomb blockade, with rates from waiting times. A toy version without the blockade (double occupancy allowed, same rates, computed in this review) gives no violation at any of the three violating fields (0.5, 2, 3.25 T), which supports the role of blockade. The word "unambiguously" rests on the Abanov-Ivanov premise alone.

**Literature.** [C-001] covers only non-interacting fermions in one scattering problem.

**Alternatives.** Classical fluctuations of rates, spectral wandering or a bistability can violate the rule (A-04), and the paper reports a bistability at 6 T. The saturation of C_F,m/t at the violating fields and the agreement with a stationary Markov model argue against this for those fields. Spin relaxation and Auger ejection involve phonons and photons, outside the theorem.

**Standard practice.** A stationarity test and an explicit argument excluding classical mixtures (P-4, P-9).

**Strongest reading.** The data are well explained by, and are strong evidence for, blockade-induced correlations in a three-state dot; they are not a model-independent proof of electron-electron interaction.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VI, Fig. 3; C-001
- **Would settle it:** Split-record cumulants showing stationarity at 0.5-3.25 T.
- **Summary:** Blockade model explains the data, but the violation alone does not prove electron-electron interaction.

### D-03: Not an effective single-particle picture

**Claim (verbatim).** "the counting statistics cannot be of generalized binomial type and, therefore, not be understood within an effective single-particle picture." (Sec. VI, p. 6)

**Internal evidence.** Negative (-1)^(m-1) C_F,m at three fields is incompatible with any set of p_j in [0,1].

**Literature.** Definition of generalized binomial statistics [C-002].

**Alternatives.** A mixture of single-particle distributions is also not generalized binomial, which is consistent with the claim as worded.

**Standard practice.** Adequate for this claim.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b-d
- **Summary:** Follows directly from the measured violations.

### D-04: Magnetic field as the control parameter

**Claim (verbatim).** "an external magnetic field is the decisive parameter that controls the appearance of a sign-rule violation." (Sec. II, p. 2)

**Internal evidence.** Field is not varied alone: IT is 0.1, 0.5, 0.5, 1, 1, 1 and ΓA ranges over 0.055-9.4 kHz with no monotonic trend. Recomputation: with the 6 T rates, lowering only Γ↑↓ from 2.09 to 0.115 kHz brings back a violation, so field-dependent relaxation does control it there.

**Literature.** None needed.

**Alternatives.** Changes in laser intensity, detuning or ΓR could equally switch the violation on or off.

**Standard practice.** Vary B at fixed laser settings, or show by the model which parameter matters (P-4).

**Strongest reading.** Field, through spin splitting and relaxation, is one important control; the data do not isolate it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I
- **Would settle it:** A field sweep at fixed trion-laser intensity.
- **Summary:** Laser intensity and rates change along with field.

### D-05: Violation at intermediate fields

**Check.** Experiment and model both show it at 0.5, 2 and 3.25 T; the 6 T model does not and the end fields do not.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown at three fields.

### D-06: Three states necessary, not sufficient

**Check.** Necessity for incoherent two-state counting follows from App. B (B-09); insufficiency from the 6 T rates (C-07).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** App. B plus the 6 T example.

### D-07: Information beyond waiting times

**Claim (verbatim).** "the violation of the sign rule provides new information that cannot be deduced from conventional statistical quantities, such as the waiting-time distribution." (Sec. VI, p. 6)

**Internal evidence.** In the paper's model every Auger event resets the dot to empty, so intervals between events are independent, each the sum of an empty time and an occupied time. The process is renewal: w_emp and w_occ fix all P_N(t) and all factorial cumulants. The paper itself computes Fig. 3 from rates fitted only to waiting times.

**Literature.** [C-009] makes the same complementary use of the two analyses.

**Alternatives.** For non-renewal processes (correlated successive waiting times, such as the 6 T bistability) long-time cumulants do contain information the single-interval distributions lack.

**Standard practice.** State the condition.

**Strongest reading.** Factorial cumulants make the violation visible and can test the renewal assumption; in the stationary model used they add nothing that the waiting times do not determine.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV, V, App. A; renewal argument
- **Would settle it:** A statement restricted to non-renewal statistics, with a test on the data.
- **Summary:** In the paper's own renewal model the waiting times determine all cumulants.

### D-08: Tool to unambiguously prove interaction

**Claim (verbatim).** "we aim at establishing the measurement of factorial cumulants as a useful and feasible experimental tool to unambiguously prove interactioninduced correlations" (Sec. VI, p. 6)

**Internal evidence.** Rests on D-02.

**Literature.** [C-001], [C-002].

**Alternatives.** Classical mixtures and detector effects can give violations (A-04, C-08).

**Standard practice.** Needs stationarity and detector checks alongside the sign test.

**Strongest reading.** A useful and feasible diagnostic of non-generalized-binomial statistics, which points to interaction once classical fluctuations are excluded.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Sec. VI; C-001
- **Would settle it:** A stated protocol with stationarity checks.
- **Summary:** A useful diagnostic, but not unambiguous proof of interaction on its own.

### D-09: Minimal model

**Check.** Among incoherent rate models with one counted transition, two states cannot violate (B-09) and the blockaded spinful orbital can. "Minimal" is within that class.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Holds within the rate-equation class considered.

### D-10: Equivalence to two-terminal transfer

**Check.** Counting ejections into states from which electrons do not return is formally unidirectional transfer between two reservoirs. The paper does not show that the laser-driven Auger step is an instance of non-interacting elastic scattering, which the theorem needs; Auger ejection is itself a Coulomb process.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Summary:** The counting equivalence is plausible; the mapping onto the theorem's premises is not shown.

### D-11: Bosonic nature explains earlier positive cumulants

**Claim (verbatim).** "In all these cases, the violation of the fermionic sign rule is simply due to the bosonic nature of the counted objects." (Sec. V, p. 6)

**Internal evidence.** One sentence covering photons [39], Cooper-pair avalanches [49] and spin excitations [50].

**Literature.** [C-012] links positivity for photons to their bosonic nature, tentatively. [C-011] explains the super-Poissonian Andreev statistics by avalanches of events triggered by single-electron tunnelling and does not invoke boson statistics. [50] was not opened.

**Alternatives.** For Andreev events, interaction-driven bunching is the reported mechanism.

**Standard practice.** Separate the three cases.

**Strongest reading.** For photons the link is suggested by the cited work; for Andreev avalanches it is not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-011; C-012
- **Would settle it:** A source showing that bosonic statistics is the cause in the Andreev case.
- **Summary:** The Andreev source attributes bunching to avalanches, not to boson statistics.

## Group D summary

- Verdicts: 5 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none
