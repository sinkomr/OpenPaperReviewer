# Group C: Transport and diode efficiency

### C-01: asymmetric I-V

**Claim (verbatim).** "positive current produces an almost dissipationless branch up to an abrupt switching event, whereas negative current produces a finite-voltage branch at much lower current." (p. 7-8, Fig. 4a)

**Internal evidence.** Fig. 4a-c shows zero voltage to an abrupt jump for positive current and a gradual voltage rise for negative current; Fig. 5d-e shows the pattern mirrored after reversal, which argues against a fixed geometric or instrumental asymmetry (P-6).

**Literature.** The same phenomenology is reported for SC/FM bridges [C-007] [C-017].

**Alternatives.** Heating, contacts or lithographic edge asymmetry do not reverse with magnetization; Fig. 5e excludes them as the main cause.

**Standard practice.** The reversal is a good internal control. Data are for pulsed current; pulse duty cycle is not given.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4a, 5d, e
- **Summary:** The asymmetry is plain in the I-V curves and reverses with the magnet.

### C-02: ordering of the critical currents

**Check.** Fig. 4d, e: at every temperature Ic+ > Ic-, with ratios of 8 to 13 for 10 nm and 3 to 11 for 20 nm. These are values at the 5 µV criterion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Figs. 4d, e show it at the stated criterion.

### C-03: efficiency at 2.8 K

**Claim (verbatim).** "At 2.8 K, the diode efficiency is approximately 78% for Mo2N(10)/FePt and 50% for Mo2N(20)/FePt." (p. 8, Fig. 4f)

**Internal evidence.** From Fig. 4d, e: (0.570-0.072)/(0.642) = 78%; (3.95-1.32)/(5.27) = 50%. Both agree. Fig. 4a shows the red '2.8 K' curve jumping at 0.52 mA, while Figs. 4b and 4d give 0.57 mA at 2.8 K and 0.52 mA at 3.0 K; the legend or one value is wrong. Fig. 4c's curve labelled 3.6 K lies at about 0.65 mA with its line at 2.76 mA, which are the 4.0 K points of Fig. 4e, not 3.6 K (0.84 and 3.21 mA).

**Literature.** No outside source bears on the values.

**Alternatives.** With Ic+ = 0.52 mA the 10-nm value would be 76%, so the labelling question moves it little.

**Standard practice.** The criterion (5 µV over 80 µm) is given only in the caption; its effect is treated under C-04 (P-8).

**Strongest reading.** The values are correct at the 5 µV criterion; two panel labels need correction.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 4a-e
- **Summary:** Recomputed values agree; panel labels in Fig. 4a and 4c appear wrong.

### C-04: 85% and near-ideal

**Claim (verbatim).** "yielding diode efficiencies up to approximately 85% in the thinner bilayer." (Abstract; pp. 8, 13; with "Near-ideal" in the abstract's first sentence)

**Internal evidence.** Fig. 4d gives 85.5% at 3.4 K with Ic+ = 0.37 and Ic- = 0.029 mA at 5 µV. The value depends strongly on where the threshold is set. Readings for Mo2N(10)/FePt: at about 43 µV (top of Fig. 4b) Ic- ≈ 0.125 and 0.066 mA, giving (0.57-0.125)/(0.695) = 64% at 2.8 K and (0.37-0.066)/(0.436) = 70% at 3.4 K. At 1 mV (Fig. 4a, positive branch still at zero voltage up to its jump) Ic- = 0.312 and 0.247 mA, giving 25% and 20%. Comparing the two jumps in Fig. 4a: (0.516-0.413)/(0.929) = 11% at 2.8 K, (0.437-0.378)/(0.815) = 7% at 3.2 K, (0.372-0.342)/(0.714) = 4% at 3.4 K. The abstract's 'opposite polarity develops dissipation at much lower current' is correct, but neither it nor the conclusion states the threshold. An efficiency of 85% is 15 points short of ideal, and the 20-nm bilayer is at 50% at the lowest temperature.

**Literature.** A voltage criterion is a usual way to define Ic where the transition is gradual; no source was read that sets a standard value.

**Alternatives.** The large number reflects the early flux-flow onset on one branch; the current at which each branch leaves the low-voltage state for the high-voltage state is nearly symmetric.

**Standard practice.** Efficiency against criterion, or both the onset and the switching efficiencies, would normally be given (P-9, P-17, unverified judgement).

**Strongest reading.** A field-free onset-current efficiency of about 85% at a 5 µV criterion, at 3.4 K, in one device's data; about 4% between switching currents at the same temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, b, d
- **Would settle it:** Efficiency plotted against voltage criterion from the noise floor to the jump, for each temperature.
- **Summary:** 85% holds only at a 5 µV onset criterion; the two switching currents differ by a few percent.

### C-05: rise with temperature

**Claim (verbatim).** "It increases with temperature, reaching approximately 85% at 3.4 K for the thinner bilayer and approximately 83% near 6 K for the thicker bilayer" (p. 8, Fig. 4f)

**Internal evidence.** Fig. 4f shows a monotonic rise at 5 µV. Between switching currents in Fig. 4a the difference falls from 11% to 4% from 2.8 to 3.4 K.

**Literature.** No outside source bears on it.

**Alternatives.** The rise can come from the flux-flow foot moving down with temperature (thermally activated entry), which the paper mentions.

**Standard practice.** A second criterion would test whether the trend is a property of the diode or of the threshold (P-9).

**Strongest reading.** The 5 µV onset efficiency rises with temperature.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a, f
- **Would settle it:** Efficiency(T) at several criteria.
- **Summary:** The trend holds for the onset criterion and reverses for the switching currents.

### C-06: fraction of depairing current

**Claim (verbatim).** "One current polarity remains nearly dissipationless up to a sizable fraction of the estimated depairing current" (Abstract; pp. 9-10)

**Internal evidence.** Recomputed from the paper's inputs: I_dep(0) = 3.57 and 12.4 mA; at 3.2 and 4.4 K, 1.25 and 4.95 mA; 0.43 mA and 2.2 mA are 35% and 45%. With the Tc read from Fig. 1a (4.69, 6.62 K) they become 1.50 and 5.31 mA, so 29% and 41%. At 2.8 K (stated inputs) 33% and 43%.

**Literature.** The formula is Clem and Kogan's dirty-limit result (1.491 N e Δ0^1.5 (D/ħ)^0.5, equivalent to the 0.74 form) with their quoted (1-t^2)^1.5 approximation [C-010]. D and ρ come from [14], not read.

**Alternatives.** Errors in D, ρ (taken from single Mo2N films) or the effective thickness move the fraction; a reduced effective thickness raises it.

**Standard practice.** No uncertainty is given; Hc2 of the bilayers was not measured (P-4).

**Strongest reading.** The robust branch carries a few tenths of the estimated depairing current.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-010
- **Summary:** About 30 to 45% on the nominal estimate, which is a sizable fraction.

### C-07: depairing estimate

**Check.** Arithmetic reproduces 3.6 and 12.4 mA (and λ(0) ≈ 540 and 450 nm) with D = 3.6e-5 m2/s and ρ = 120 µΩ·cm. The inputs rest on [14], which was not read, and on the stated Tc (see A-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The stated formula and inputs give the stated numbers.

## Group C summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
