# Group C: Comparison of the two cryostats and the η parameter

Re-read: §2, §3.2.4 (pp. 7–8), Eq. 1, Fig. 4(a,b) at 250 dpi, Fig. 5.

Values read from Fig. 4(b) (Mo, 14 T system, 4.5 K): zero-voltage plateau from ≈ −3.5 to ≈ +4.5 mA on the forward sweep (mirror image on the backward sweep); the resistive branch is linear to ±20 mA, reaching ≈ ±0.055 V, a slope of ≈ 2.8 Ω. In the CCR (Fig. 4(a)) the switching current is ≈ 12.5 mA and the resistive slope ≈ 7.5 Ω, equal to the normal-state resistance in Fig. 1(a). The dissipation at the moment of switching is therefore ≈ (12.5 mA)² × 7.5 Ω ≈ 1.2 mW in the CCR and ≈ (4.5 mA)² × 2.8 Ω ≈ 0.06 mW in the 14 T system, about 20 times less.

### C-01: More symmetric response in the 14 T system

**Claim (verbatim).** "In contrast, the same thin film exhibits a substantially more symmetric response in a 14T cryogenic system" (Abstract)

**Internal evidence.** Fig. 4(b): the forward and backward sweeps nearly overlap, with a small residual hysteresis. Compared with Fig. 4(a), this curve is far more symmetric between the two sweep directions. The observation stands as stated. The difference comes with two other changes, discussed under C-02: the switching current is about three times smaller, and the resistive branch has about a third of the normal-state resistance.

**Literature.** Not needed for the observation.

**Alternatives.** Bear on the cause (C-02), not on the observation.

**Standard practice.** Repeat sweeps and state that the 14 T data are on the same contacts (P-16, P-40); not stated, but not needed to see the curve.

**Strongest reading.** In the 14 T system the I-V of the Mo film shows much smaller hysteresis than in the CCR at the same nominal temperature.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(a,b)

### C-02: The 14 T system gives more efficient cooling (improved thermalization)

**Claim (verbatim).** "The second was a 14 T cryogenic system, which provides more efficient cooling by both thermal conduction through the sample holder and thermal convection by the helium vapor-mediated heat transfer." (§3.2.4, p. 7)

**Internal evidence.** No measurement supports this. There is no sample-mounted thermometer, no comparison of the sample and sensor temperatures, no thermal-relaxation measurement, and no test of how the I-V depends on sweep rate or dwell time (P-7, P-32, P-34, P-36). The support offered is a schematic (Fig. 5) and a room-temperature heat simulation (Fig. 6; E-10). The data themselves point the other way on one count. If Joule heating made the film switch early in the CCR, better cooling should raise the switching current or leave it unchanged. Instead it is about three times lower in the 14 T system (≈ 4.5 vs ≈ 12.5 mA at the same nominal 4.5 K). The resistive branch also has ≈ 2.8 Ω rather than ≈ 7.5 Ω, so the state reached above switching is not the full normal state seen in the CCR. The paper does not comment on either difference.

**Literature.** In the hotspot picture, the size of the hysteresis is set by the dissipation in the resistive state compared with the heat-removal capacity, and hysteresis disappears when the critical current is low enough (for instance close to Tc) [C-006, C-001 (abstract)]. At ≈ 20 times lower dissipation at switching (see above), much smaller hysteresis is expected in the 14 T data whatever the cooling.

**Alternatives.**
1. The true sample temperature in the 14 T system is higher, closer to Tc = 5.8 K. That would lower Ic and remove the hysteresis. It is not excluded: no thermometer comparison is given.
2. The film changed between measurements (further oxidation, ageing, thermal cycling). That would lower Ic and change R. Not excluded: the order and the interval between measurements are not stated (P-40).
3. Different contacts or voltage-probe spacing. That could explain 2.8 vs 7.5 Ω. Not excluded (P-16).
4. A remanent field in the 14 T superconducting magnet lowering Ic. Not excluded (P-35).

**Standard practice.** Compare at equal critical current or reduced temperature; vary the sweep rate and dwell; use pulsed I-V; and put a thermometer on the sample, or compare I-V curves against a bath-temperature series in each system (P-6, P-7).

**Strongest reading.** The two systems produce different I-V curves for the film. The 14 T system has an additional exchange-gas pathway, but that this pathway, rather than a lower switching current or a different sample state, produced the change is not shown.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,b) (Ic ≈ 12.5 vs ≈ 4.5 mA; resistive slope ≈ 7.5 vs ≈ 2.8 Ω); Fig. 5 (schematic only); §2 (no sample thermometry or sweep-rate data); C-006
- **Would settle it:** I-V curves in both systems at several bath temperatures and sweep rates, compared at equal switching current, with R(T) re-measured in the 14 T system on the same contacts.

### C-03: η quantifies the diode-like shift

**Claim (verbatim).** "For quantitative analysis the diode-like shift in the I-V characteristic is quantified by the parameter (η) calculated using equation.1 … Here IC- is the switching current corresponding to the transition from the normal state to the superconducting state and IC+ is the switching current corresponding to the transition from the superconducting state to the normal state" (p. 8)

**Internal evidence.** By the paper's own definition, IC+ is the current at which the film leaves the superconducting state and IC− the current at which it re-enters it, both "during a negative to positive current sweep". Eq. 1 therefore measures (Ic − Ir)/(Ic + Ir), the relative width of the hysteresis loop. Recomputation gives the quoted values (C-04, D-04). Eq. 1 does not compare currents of opposite polarity both leaving the superconducting state. For a perfectly polarity-symmetric hysteretic film it gives a large η, as seen in Fig. 4(a,c).

**Literature.** The standard diode efficiency is η ≡ (jc+ − abs(jc−))/(jc+ + abs(jc−)), with jc± the critical currents in the positive and negative directions [C-004, Eq. (7)]. The abstract's own first sentence defines the SDE by "direction-dependent critical currents". Return currents are a separate quantity limited by self-heating [C-005].

**Alternatives.** None. This is a matter of definition.

**Standard practice.** P-41, P-42.

**Strongest reading.** Eq. 1 is a well-defined hysteresis parameter. It is not a measure of diode-like (polarity) asymmetry.

- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 8 definitions of IC+ and IC−; Abstract sentence 1; C-004
- **Would settle it:** Recompute η from switching currents of opposite polarity, each measured from the superconducting state.

### C-04: η = 0.71 (CCR) and 0.16 (14 T) for Mo

**Check.** From Fig. 4(a): (12.5 − 2)/(12.5 + 2) ≈ 0.72; from Fig. 4(b): (4.5 − 3.5)/8 ≈ 0.13. Both agree with the quoted values within the ±0.5 mA reading error and the 1 mA step. That error is large for the 14 T value: η could lie anywhere from about 0.05 to 0.3. No uncertainty is given (P-3). The numbers are right as values of the paper's hysteresis parameter; what they mean is judged in C-03.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: 77.5% decrease, 4.4-fold reduction

**Check.** (0.71 − 0.16)/0.71 = 0.775 and 0.71/0.16 = 4.44, so the arithmetic is right. The three significant figures overstate the precision, given the step-limited uncertainty noted in C-04.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: Hysteresis persists in the 14 T system but asymmetry is suppressed

**Claim (verbatim).** "Remarkably, for the same film measured in the 14 T cryogenic system, the hysteretic I-V behavior persists, but the pronounced current-direction asymmetry is largely suppressed, resulting in a nearly symmetric I-V response, as shown in Figure 4 (b)." (p. 8)

**Internal evidence.** Fig. 4(b) shows a small residual hysteresis and a nearly symmetric response, so each half of the sentence describes the figure. But the paper's "asymmetry" (η, Eq. 1) is the switching-versus-return difference, which is the hysteresis (C-03). The sentence presents as two separate behaviours (hysteresis persisting, asymmetry suppressed) what is a single quantity that fell from 0.71 to 0.16.

**Literature.** C-004.

**Alternatives.** Not applicable.

**Standard practice.** P-41.

**Strongest reading.** In the 14 T system the hysteresis is much reduced but not zero.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(b); p. 8 Eq. 1 definitions
- **Would settle it:** Report hysteresis width and polarity asymmetry as separate quantities.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (E-01, E-05, E-09, F-01), C-03 (B-02, D-04)
- Registry changes made in this phase: none
