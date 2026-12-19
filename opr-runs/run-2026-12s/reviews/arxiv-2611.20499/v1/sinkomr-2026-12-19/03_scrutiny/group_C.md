# Group C: Thermal expansion

### C-01: Relatively small thermal expansion

**Check.** Table S1 gives ΔV/V = 0.84 % between 5.7 and 300 K (recomputed in A-04); Fig. 4(a) shows 0.86 ± 0.05 % at 300 K (read). The comparator for "relatively small" is not named, but the value is shown and its size is what the argument uses.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** ΔV/V is 0.84 % over 5.7-300 K from Table S1, and the argument uses that number.

### C-02: One-oscillator fit of the volume

**Check.** Recomputed from Eq. (A.1) with E_eff = 20.1 meV, C1 = 1.024 %, C0 = −0.512 %: at 300 K, 1/(exp(20.1/25.85) − 1) + 1/2 = 0.850 + 0.5 = 1.350; 1.024 % × 1.350 − 0.512 % = 0.871 %, against the data 0.84-0.86 ± 0.05 % (Table S1, Fig. 4a). At 100 K: kBT = 8.62 meV, 1/(exp(2.33) − 1) + 1/2 = 0.108 + 0.5 = 0.608; 0.623 % − 0.512 % = 0.11 %, against 0.12 ± 0.06 % in Fig. 4(a). The fit has two free parameters for 11 points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted E_eff and C1 give 0.87 % at 300 K and 0.11 % at 100 K, matching Fig. 4(a).

### C-03: Calculated gap at experimental lattice parameters

**Claim (verbatim).** "the band gap calculated using the experimental lattice parameters at each temperature hardly changes with temperature" (Sec. III D, p. 7)

**Internal evidence.** Fig. 3 (open circles, read ± 0.0007 eV): Eg^calc ≈ 1.2722 eV at 5.7 K, ≈ 1.2708 eV at 300 K, a net change of ≈ −1.4 meV, with point-to-point scatter of ≈ 1-2 meV between 5.7 and 50 K (one point at ≈ 1.2739 eV near 40 K). The scatter is consistent with the lattice-parameter uncertainties of Table S1 (σ_c ≈ 0.0015 Å, 0.8 % of the c expansion) entering a calculation. No uncertainty on Eg^calc is given (P-4). The implied sensitivities are small: −1.4 meV for ΔV/V = 0.84 % is dEg/dlnV ≈ −0.17 eV, and for the in-plane areal change of 0.2 % about −0.7 eV per unit strain, well below the several-eV deformation potentials typical of semiconductors (general knowledge, not checked in a source). The weak sensitivity is plausible for a quasi-2D band edge with little c-axis dispersion (Fig. 5), but it rests on PBE alone (P-30). The offset in Eq. (1) is explained and the 5.7 K versus 6 K difference is immaterial since the lattice is flat.

**Literature.** None opened for this point.

**Alternatives.** A larger deformation potential than PBE gives (for example from a different functional) would raise Eg^calc(T) change in proportion.

**Standard practice.** Gap versus strain computed with at least a check on the sensitivity to the functional; here the check is missing, which is optional for the conclusion below.

**Strongest reading.** With PBE and the measured lattice parameters, the gap changes by ≈ −1.4 ± 1 meV between 5.7 and 300 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** PBE gap at measured lattices changes by ≈ −1.4 meV (scatter ± 1-2 meV) over 5.7-300 K.

### C-04: Thermal expansion is negligible

**Claim (verbatim).** "we find that the contribution of thermal expansion is negligibly small compared with the observed band-gap variation" (Abstract; Sec. III B)

**Internal evidence.** Two independent arguments. (1) For the low-temperature decrease, the measured lattice does not change: ΔV/V0 = 0.00 ± 0.05 % below 40 K (Fig. 4a, Table S1), so no expansion mechanism can act there, whatever the deformation potential. (2) For the rise above 50 K, expansion contributes ≈ −1.4 meV by PBE against the observed +26 meV. Sensitivity: the sign of the expansion term is opposite to the observed rise, and the calculation would have to underestimate the sensitivity by a factor of ≈ 20 for expansion to account for the rise (26/1.4 ≈ 19) and by ≈ 5 to reach a quarter of it (≈ 7 meV). Underestimates this large are not typical for PBE strain dependence of band edges (general knowledge, unverified); the in-plane and out-of-plane contributions were not separated, and the test is limited to PBE (P-30). Nothing in the paper contradicts the conclusion, and the sign argument (expansion lowers the gap by the paper's own PBE result) already shows it would oppose the rise.

**Literature.** None opened.

**Alternatives.** None that bear on the claim as written: the claim is about the size of the expansion term.

**Standard practice.** Fits the usual separation of the quasi-harmonic term from the explicit electron-phonon term (the paper cites [13] for the GaAs case, not opened here).

**Strongest reading.** Thermal expansion cannot account for the fall below 40-50 K (no expansion there) and contributes of order −1 to −2 meV against the +26 meV rise, a few percent of it, on the PBE evidence.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No volume change below 40 K and ≈ −1.4 meV (PBE) against +26 meV above 50 K.

## Group C summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04 (F-01)
- Registry changes made in this phase: none
