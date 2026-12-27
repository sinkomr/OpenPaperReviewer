# Group D: Absolute quantities

Passages re-read: p. 5; p. 4 (NDP value).

### D-01: 2.06 × 10^15 Li/cm² redistributed

**Claim (verbatim).** "Based on the lithium areal density calibrated by the NDP method, this fraction represents 2.06 × 10^15 Li atoms per cm−2." (p. 5)

**Internal evidence.** Arithmetic: 0.093 × 2.21 × 10^16 cm−2 = 2.055 × 10^15 cm−2, as stated (P-17). The units read "per cm−2" (cosmetic). The input is the NDP inventory, which the paper's own ERDA profiles contradict by a factor 15–23 (A-03). Using the ERDA inventory of the same Fig. 3 data instead, the Li lost from the LCO range is ≈ 4.4 × 10^16 cm−2 (8.7% of 5.1 × 10^17), about 21 times the stated value. No uncertainty is propagated (P-4): with 9.3% given without error, the ±3.6% of the NDP value is the only component the paper supplies.

**Alternatives.** If NDP probes the whole cell area and the ERDA spot is atypical, the two could differ somewhat, but not by > 10× for a uniform sputtered film; the paper treats them as equivalent (p. 7).

**Strongest reading.** 9.3% of the stated NDP value is 2.06 × 10^15 cm−2; as the areal density of redistributed Li it is not established, and the paper's own ERDA data give ≈ 4–5 × 10^16 cm−2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-03
- **Basis:** paper: p. 5 (arithmetic); paper: Figs. 2–3 vs p. 4 (inventory)
- **Would settle it:** A resolved inventory (A-03) applied to a redistributed fraction with uncertainty (C-06).
- **Summary:** Arithmetic is right, but it scales an NDP inventory that the paper's ERDA data put 15–23× higher.

### D-02: ≈ 1 × 10^14 atoms and 1.7 × 10^−5 C over 5 mm²

**Claim (verbatim).** "For the 5 mm2 area analyzed by ToF-ERDA, this corresponds to approximately 1 × 10^14 lithium atoms, equivalent to a reversible ionic charge of 1.7 ×10−5 C." (p. 5)

**Internal evidence.** Arithmetic: 2.055 × 10^15 cm−2 × 0.05 cm² = 1.03 × 10^14 atoms; × 1.602 × 10^−19 C = 1.65 × 10^−5 C, as stated. It inherits the inventory problem (D-01): from the ERDA inventory the figure would be ≈ 2.2 × 10^15 atoms, ≈ 3.5 × 10^−4 C. "Reversible ionic charge" implies a charge that moves through the circuit or sits as space charge; no current or charge was measured (P-28). As a charge density it is 330 µC/cm² (NDP-based) or ≈ 7000 µC/cm² (ERDA-based), which E-03 compares with what 1 V can store electrostatically (P-15, P-29). Scaling to the beam spot rather than the cell area has no physical meaning for the device; the cell area is not given.

**Strongest reading.** The arithmetic from D-01 is correct; the charge value inherits D-01's unestablished input and was not measured electrically.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-01, A-03
- **Basis:** paper: p. 5; paper: p. 4
- **Would settle it:** The current integrated over each bias step, compared with the Li displacement measured by ERDA.
- **Summary:** Correct arithmetic on an unestablished inventory; the charge was never measured electrically.

## Group D summary

- Verdicts: 0 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (E-03 uses its charge density)
- Registry changes made in this phase: none
