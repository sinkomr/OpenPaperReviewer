# Phase 3: Group B, Averages and performance

### B-01: Cycle-to-cycle fluctuations

**Check.** Fig. 5a shows broad distributions of heat and of the computed work.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; paper: Fig. 5a
- **Summary:** Fig. 5a shows broad distributions of heat and of the computed work.

### B-02: Work and efficiency measured directly

**Claim (verbatim).** "the macroscopic scale of the granular gases makes each heat exchange and work input directly measurable." (p. 2; also Abstract)

**Internal evidence.** Q_H and Q_L are differences of capacitor energies from the measured V_C and nominal capacitances. W is defined by Eq. (11) as (1−λ)/λ U_L and η by Eq. (16) from the same voltages. No current or power of G is recorded (p. 3). The green symbols of Fig. 4a are therefore U_L rescaled, and their agreement with Eq. (5) does not test the work.

**Literature.** None.

**Alternatives.** "Measurable" could mean only that the scale permits it. The currents i_H and i_L follow from the resistors in the bath branches, but the branch of G has none, so this circuit does not record the work. The computed value could equal the supplied work only for a lossless compression (A-09).

**Standard practice.** A direct work measurement needs the source current (P-9).

**Strongest reading.** Heat exchanges are obtained cycle by cycle; work and efficiency are those of an idealized compression.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, step (4) and acquisition
- **Would settle it:** Record the current from G and report W and η from it.
- **Summary:** Heats follow from measured V_C; the work and hence the efficiency are computed from V_C by a formula, not measured.

### B-03: Pumping condition

**Check.** Fig. 4a: Q_L is −1.1e-9 J at r = 0.26 and +2.2e-9 J or more from r = 0.40, matching the sign change near λ² = 0.25.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Fig. 4a: Q_L is −1.1e-9 J at r = 0.26 and +2.2e-9 J or more from r = 0.40, matching the sign change near λ² = 0.25.

### B-04: Average heat and work formulae

**Check.** Rederived: the averages follow, with κ referring to C1 (the paper does not say which).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (1)–(5)
- **Summary:** Rederived: the averages follow, with κ referring to C1 (the paper does not say which).

### B-05: Energy balance

**Claim (verbatim).** "⟨Q_H⟩+⟨Q_L⟩+⟨W⟩ = (1−λ)κkT_H, which corresponds to the energy dissipated during the expansion (step 2)." (p. 4, Eq. (6))

**Internal evidence.** With Eqs. (3) and (5) the sum is (1−λ)κkT_H as stated. The circuit additionally loses (1−λ)U_L in R_Z at step 4, absent from the balance because W omits it.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** An energy balance of a device normally lists all dissipation (P-9).

**Strongest reading.** The identity holds for the idealized cycle.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 3, step (4)
- **Would settle it:** Include the C2 discharge loss and the measured source energy.
- **Summary:** Algebraically right for the stated W, but the circuit also dissipates (1−λ)U_L when C2 is discharged.

### B-06: Agreement of average energies

**Claim (verbatim).** "Figure 4 compares the measured values of ⟨Q_H⟩, ⟨Q_L⟩, and ⟨W⟩ with the theoretical predictions of Eqs. (3) and (5)" (p. 4)

**Internal evidence.** The next sentence calls the agreement satisfactory. Signs and slopes follow the lines. Two identities follow from Eq. (1) without any theory. (a) Q_H + Q_L/λ = (U_L[n] − U_L[n−1])/λ telescopes, so <Q_H> + 2<Q_L> should be below 0.1e-9 J for the roughly 2.7e3 cycles inferred. From the plotted markers it is, in 1e-9 J, 0.17, 0.40, 2.07, 0.31, 1.16, 1.39, 1.47, 1.68, 2.00, 7.00, 2.54, 2.49 and 3.13 for the states from r = 0.044 to 1.43. (b) Q_L − W = −λU_H ≤ 0, yet at r ≈ 0.91 one state has <Q_L> = 16.11 and <W> = 12.95. At constant kT_H, <Q_L> − <W> should be about −4.7; it is −4.5 to −4.7 at r ≤ 0.26 and −1.0 to −4.1 at the other states from r = 0.52. The marker zero is the drawn zero line, and the three values add up to the plotted sum markers to 0.01. Those sum markers lie mostly near the constant of Eq. (6), but that does not test identity (a). Error bars (about ±2.5e-9 J, undefined) do not excuse an identity between averages of the same cycles.

**Literature.** None.

**Alternatives.** Different records for different quantities, capacitance or gain values that differ from λ = 0.5, or plotting error could produce (a) in part; (b) cannot arise if Q_L and W use the same U_L. The paper does not allow a choice. kT is also not defined operationally: if taken from the same voltages, Eqs. (3) and (5) test equilibration and independence only.

**Standard practice.** Definition of kT measurement, error bars, cycle numbers and the data behind the figure (P-2, P-7, P-8).

**Strongest reading.** The mean heats have the predicted signs and vary roughly linearly with r, with departures from the lines of up to about 4e-9 J.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a; paper: Eq. (1)
- **Would settle it:** Recompute all four means from the same cycle set and release the per-cycle U_H and U_L.
- **Summary:** Trends agree, but the plotted means break identities that hold exactly for any data by Eq. (1).

### B-07: Coefficient of performance against experiment

**Claim (verbatim).** "Eq. (8) is compared with the corresponding experimental measurements for λ = 0.5 (C1 = C2 = 10.0µF) in Fig. 4b, showing again satisfactory agreement" (p. 4)

**Internal evidence.** All nine points lie on or above the curve. They should be <Q_L>/<W> of Fig. 4a but are not: at r = 0.262 Fig. 4a gives −1.13/3.51 = −0.32 while Fig. 4b plots +0.27; at r = 1.43, 0.92 against 0.84; at r = 0.87, 0.81 against 0.73. The Fig. 4a ratios lie further from Eq. (8) than the Fig. 4b points do. The state at r = 0.17 (ratio −0.39, inside the axis range) is not plotted. Error bars mostly leave the axis, so the comparison has little power. With the source energy of A-09 (at least 1.5 U_L), the ratio for the circuit as built is at most two thirds of the plotted quantity.

**Literature.** None.

**Alternatives.** Panel b may come from different records or another estimator; none is stated, and Eq. (8) defines <η> as <Q_L>/<W>, the ratio of the panel a means.

**Standard practice.** The estimator, its uncertainty and any omitted states should be given (P-2, P-4).

**Strongest reading.** The idealized ratio rises with r roughly as Eq. (8), within very large uncertainties.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a; paper: Fig. 4b
- **Would settle it:** State the estimator for the Fig. 4b points and reproduce them from the Fig. 4a means.
- **Summary:** Points do not equal the ratios from Fig. 4a, all lie above the curve, and the ratio uses computed rather than supplied work.

### B-08: Choice of capacitances ensures pumping

**Check.** For any kT_L < kT_H, λ can be chosen with λ² < kT_L/kT_H, which is the "suitable choice" meant; Eq. (7) states the condition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (7)
- **Summary:** For any colder bath, capacitances satisfying Eq. (7) can be chosen.

### B-09: Single cycles go either way

**Check.** Heat histograms have both signs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** Heat histograms have both signs.

### B-10: Net energy transferred

**Check.** Eq. (2) is Q_H − Q_L, which counts the input and output legs together rather than one transferred quantity.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (1), (2)
- **Would settle it:** a corrected statement, checked against the measured data
- **Summary:** Eq. (2) is Q_H − Q_L, which counts the input and output legs together rather than one transferred quantity.

### B-11: Refrigerator for all larger ratios

**Check.** Holds for λ² < r < 1; above r = 1 the source bath is the hotter one, and Fig. 4 extends to 1.43 although L is defined as the weaker vibration.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; paper: Fig. 4
- **Would settle it:** a corrected statement, checked against the measured data
- **Summary:** Holds for λ² < r < 1; above r = 1 the source bath is the hotter one, and Fig. 4 extends to 1.43 although L is defined as the weaker vibration.

## Group B summary

- Verdicts: 5 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06, B-07
- Registry changes made in this phase: none
