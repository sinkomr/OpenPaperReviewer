# Group E: In-plane field and large-bias regime

### E-01: Insulating nonlinear behaviour under in-plane field

**Check.** Fig. 3(b): at 60 mK the zero-bias minimum of dV/dI fills in with B∥ and a zero-bias peak appears at 6-7 T, similar in shape to Fig. 3(a). The 4.6 T threshold itself is not shown in the main text (SM). B∥ ≈ 4.6 T exceeds the weak-coupling Pauli estimate 1.86 T/K × 1.2 K ≈ 2.2 T; Pauli-limit violation is known in moiré graphene ([17], not opened), so this is not out of line (P-13). Observation holds.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-02: In-plane FTS gives the same Rc and zνB = 2.3

**Claim (verbatim).** "In addition, FTS analysis reveals the identical quantum phase transition for both in-plane and out-of-plane magnetic fields, evidenced by the same critical resistance Rc and the same critical exponent 𝑧𝜈𝐵 = 2.3 (Supplemental Material Note 7 [47])" (p. 7)

**Internal evidence.** Only in SM Note 7, not supplied. The abstract's "driven by both out-of-plane and in-plane magnetic fields" rests on it.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7 (SM Note 7 not supplied)
- **Would settle it:** SM Note 7 with isotherms, crossing and collapse for B∥

### E-03: Both field directions flow to the same phase-fluctuation regime

**Claim (verbatim).** "The identical scaling and nonlinear evolution indicate that both field directions flow to the same low-energy phase-fluctuation regime." (p. 7)

**Internal evidence.** The "identical scaling" part rests on E-02 (not supplied). The nonlinear evolution (Fig. 3a vs 3b) is qualitatively similar. If Rc equals the field-independent normal-state resistance (C-02), equal Rc for both orientations is expected for any mechanism, so it does not identify a common phase-fluctuation regime.

**Literature.** In TTG [64] (C-007) the in-plane and out-of-plane transitions differ (sharp vs Griffiths-broadened), so similarity is not automatic; not opposite, as the systems differ.

**Alternatives.** Common normal state reached by two different pair-breaking routes.

**Standard practice.** n/a.

**Strongest reading.** Both orientations produce a superconductor-to-weak-insulator change with similar zero-bias features; a shared phase-fluctuation regime is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 3(a)-(b); Fig. 2(a)
- **Would settle it:** SM Note 7 together with Rc measured at a filling where ρN differs

### E-04: High-bias dV/dI ≈ 0.62RQ for both branches up to ~6 K

**Check.** Fig. 3(e): the 200 nA traces (red and purple) sit at (dV/dI)/Rc ≈ 1 from 60 mK to ~6 K and rise above; Fig. 3(c)-(d) show the high-bias tails at ≈4 kΩ for all fields. Observation holds. Note: this value is the normal-state resistance of Fig. 2(a) at 3-6 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-05: Convergence shows shared paired degrees of freedom

**Claim (verbatim).** "The convergence of the superconducting and insulating branches at large bias indicates that the two sides share the same paired microscopic degrees of freedom." (p. 7)

**Internal evidence.** At 200 nA both branches are far above Ic (≈85 nA at B = 0), so superconductivity is destroyed on both. The common value ≈ 4 kΩ is the normal-state resistance, which Fig. 2(a) shows is independent of B⊥ up to 1 T for T ≳ 3 K. Convergence to ρN is therefore expected whether or not pairs survive. In addition, Joule power at 200 nA is I²R ≈ 160 pW and the probe voltage ≈ 0.8 mV; for Wiedemann-Franz cooling to the leads this gives an electron temperature of order (√3/2π)eV/kB ≈ 2.6 K (an order-of-magnitude estimate; the full channel voltage is larger), i.e. in the 2-6 K plateau where all curves coincide. The paper gives no electron-temperature estimate (P-36, P-43). The abstract's "same critical quantum fluctuation regime" names this normal-state plateau "quantum critical regime" (Fig. 3e) because its resistance equals Rc (C-02).

**Literature.** none bears directly.

**Alternatives.** Normal state restored by current; electron heating into the 2-6 K plateau. Neither excluded.

**Standard practice.** Separate heating from intrinsic nonlinearity (T-TRANSPORT 6; P-36).

**Strongest reading.** At large bias both branches show the same differential resistance, equal to the field-independent normal-state resistance; this does not show shared paired carriers.

- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Fig. 3(c)-(e)
- **Would settle it:** an electron-temperature calibration under bias (e.g. matching dV/dI(Idc) to R(T)) and a pair-sensitive probe at large bias

## Group E summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-02 (D-12), E-05 (F-04)
- Registry changes made in this phase: none
