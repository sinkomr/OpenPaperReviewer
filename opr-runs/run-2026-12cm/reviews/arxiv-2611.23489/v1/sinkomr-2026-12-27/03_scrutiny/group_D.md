# Phase 3: Group D, HDC, energy and significance

### D-01: HDC demonstrated at cryogenic temperature

**Claim (verbatim).** "High-accuracy cryogenic hyperdimensional computing (HDC) is demonstrated using Hf0.5Zr0.5O2 (HZO) ferroelectric capacitors (FeCAPs)" (Abstract)

**Internal evidence.** The HDC result is obtained by injecting bit flips, derived from state statistics, into ISOLET hypervectors in software; no HDC operation runs on the capacitors. 'High accuracy' holds only when FeCAPs hold the test vectors and the class vectors are error-free. With class vectors, or both, in FeCAPs, 4 K medians are about 48 % after wake-up and about 70 % after cycling (Fig. 9c), against about 92 % error-free.

**Literature.** The cited method paper, with the same pipeline at room temperature, keeps about 83 % with errors in both, so the outcome depends strongly on the state statistics used [C-001].

**Alternatives.** Not applicable: the claim is about what was done.

**Standard practice.** Say 'simulated' and report all three placements beside the error-free baseline (P-19).

**Strongest reading.** Software HDC emulation with measured-error bit flips stays near baseline when only the test vectors are corrupted.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13; paper: Fig. 9c
- **Would settle it:** Inference with all stored vectors read from devices.
- **Summary:** Software error injection; about 48 % with all vectors in FeCAPs after wake-up.

### D-02: Up to 92 % accuracy at 4 K

**Claim (verbatim).** "FeCAP-stored vectors achieve up to 92 % classification accuracy at 4 K" (Abstract; p. 13)

**Internal evidence.** The 92 % is the median for test vectors only after 10⁸ cycles (about 92.0; after wake-up about 91.5, which the Fig. 9 caption rounds to 91). The dashed line at about 92.3 is the reference level, and the method paper states 92.3 % as the error-free accuracy of this task and encoding [C-001]. So the figure shows that test-vector errors have little effect. The abstract's 'FeCAP-stored vectors' does not say that the class vectors are error-free; with them stored, accuracy is about 48 % (wake-up) and 70 % (cycled). p. 13 and the Fig. 9 caption do name test vectors, but the abstract and conclusions quote 92 % without it.

**Literature.** See [C-001].

**Alternatives.** Accuracy near baseline would result from any storage whose errors are small relative to HDC's tolerance for test-vector noise, including 300 K (about 91.3 %).

**Standard practice.** Name the placement and give the baseline (P-19).

**Strongest reading.** Test vectors in 4 K FeCAPs give about 91.5–92 %, near the 92.3 % error-free level.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 9c; paper: p. 13; C-001
- **Would settle it:** The abstract number with placement and baseline, or class-vector results.
- **Summary:** Applies to test vectors only; class vectors in FeCAPs give 48–70 %.

### D-03: Fatigue improves 4 K accuracy through smaller sigma

**Claim (verbatim).** "Fatigue reduced accuracy at 300 K but improved it at 4 K by decreasing the variability (σ) of higher-voltage states" (p. 13)

**Internal evidence.** The accuracy change is in Fig. 9c (about 48 to 70 % for class or both). No σ after cycling is plotted anywhere: Figs. 4a and 9a are before cycling, and the error bars in Fig. 7d look similar before and after, with no visible narrowing. The same cycled 4 K states give many-fold larger multiplication error (Fig. 8b), which points to less distinguishable states, not tighter ones. The paper does not reconcile the two.

**Literature.** Not needed.

**Alternatives.** A shifted level curve changes which states bit patterns map to and how far apart the higher states are; decision boundaries may differ between the two simulations. Run-to-run spread of the simulation does not explain a 22-point gain.

**Standard practice.** σ per state before and after cycling, and the boundary rule (P-2).

**Strongest reading.** The simulated class-vector accuracy is higher with the cycled 4 K statistics.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 8b, 9a, 9c
- **Would settle it:** Per-state means, σ and error matrix after cycling.
- **Summary:** The cited σ decrease is not shown.

### D-04: Accuracy figures after cycling, both stored

**Check.** Fig. 9c medians for 'both' are about 21 % and 70 %. These are software results (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the box plot.

### D-05: Read energy 0.37 pJ per device

**Claim (verbatim).** "reading a memory state consumes 𝐸 = 2 𝐶𝑉 2 ≈ 0.37 pJ/device" (p. 12)

**Internal evidence.** The arithmetic ½ × 3 pF × (0.5 V)² = 0.375 pJ is right, but the capacitance is not. Fig. 6b gives 28–33 fF/µm²; times 2500 µm² this is 70–83 pF. The 3 pF equals the zero-bias window, ΔC ≈ 1.2 fF/µm² × 2500 µm² = 3.0 pF. Charging the device to 0.5 V stores about ½ × 78 pF × 0.25 V² ≈ 10 pJ, about 26 times the quoted value.

**Literature.** The method paper's C–P relation gives a total near 22 fF/µm² for its stack, consistent in scale with Fig. 6b [C-001].

**Alternatives.** An energy defined only for the state-dependent part ΔC would give 0.37 pJ, but the source must charge the whole capacitance.

**Standard practice.** Total capacitance, and any charge-recovery assumption, stated (P-20).

**Strongest reading.** Read energy is of order 10 pJ per 50 × 50 µm² device at 0.5 V, before recovery and peripherals.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6b; paper: p. 12
- **Would settle it:** The measured device capacitance used in the estimate.
- **Summary:** 3 pF is the memory window, not the capacitance.

### D-06: Program energy 1 pJ per cell

**Claim (verbatim).** "The program energy is 𝐴 ∫ 𝑉 𝑑𝑃 = 1 pJ/cell at maximum program voltage." (p. 12)

**Internal evidence.** At 3 V, 2Pr ≈ 33 µC/cm² = 0.33 C/m² (Fig. 3c). With A = 2.5×10⁻⁹ m² the switched charge is 8.3×10⁻¹⁰ C. Switching occurs around 1–2 V (Fig. 3b), so A∫V dP ≈ 8.3×10⁻¹⁰ C × 1.5 V ≈ 1.2 nJ, about a thousand times 1 pJ. No choice of voltage in the loop brings it near 1 pJ.

**Literature.** The method paper reports about 200 nJ for a 40000 µm² device at ±5.7 V [C-001]; scaled by area this is about 12 nJ for 2500 µm², also in the nJ range.

**Alternatives.** Most likely the area was not applied: a full-loop integral of about 2Pr × 2Vc ≈ 1 J/m² is about 1 pJ per µm², so 2500 µm² gives nJ. A smaller device than stated is the other possibility.

**Standard practice.** Give the integral's limits and value (P-20).

**Strongest reading.** Program energy is of order 1 nJ per cell for this area.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3b, 3c; paper: p. 12; C-001
- **Would settle it:** The integrated loop energy with units.
- **Summary:** Switched charge times voltage is about 1 nJ.

### D-07: 1.1 TOPS/W

**Claim (verbatim).** "the power consumption is dominated by the ADCs, resulting in 1.1 TOPS/W for 2 × 2 multiplication" (p. 12–13)

**Internal evidence.** No ADC energy, clock rate, operation count or array model is given. Table I attaches the same 1.1 TOPS/W to '2×3-bit', the text to '2 × 2'.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** A stated peripheral model (P-20).

**Strongest reading.** No more than an asserted estimate.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12; paper: Table I
- **Would settle it:** The ADC energy per conversion and the operation count.
- **Summary:** No inputs given to check it.

### D-08: Ultra-low-energy platform

**Claim (verbatim).** "These results establish multibit FeCAPs as a highly reliable, ultra-low-energy, and accurate analog CIM platform" (Abstract)

**Internal evidence.** 'Ultra-low-energy' rests on a read energy that is about 26 times too low (D-05), a program energy about 1000 times too low (D-06) and a system figure of 1.1 TOPS/W, which is about 280–550 times below the digital cryogenic entries in Table I (308.5 and 603 TOPS/W). 'Highly reliable' and 'accurate' rest on unreplicated device data and a simulation (B-02, B-03, C-01).

**Literature.** Not needed for the comparison, which is internal to the paper.

**Alternatives.** The digital entries use other bit widths and architectures, so the ratio is indicative only. Smaller devices would scale device energy down with area; ADC energy would not.

**Standard practice.** Replicated reliability data and measured array energy (P-12, P-20).

**Strongest reading.** FeCAPs have very low static leakage at 4 K and store charge without a standing current, so they are a candidate for low-energy CIM; no ultra-low operating energy is shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 12; paper: Table I; paper: Fig. 4c
- **Would settle it:** Corrected energies and a full energy budget.
- **Summary:** Energy inputs are wrong and the system figure is modest.

### D-09: Strong candidate

**Check.** A hedged outlook: the device data (switching, low leakage, 4 K endurance at 2 V) justify further study, whatever the energy and simulation issues.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Candidacy is a modest, supported statement.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
