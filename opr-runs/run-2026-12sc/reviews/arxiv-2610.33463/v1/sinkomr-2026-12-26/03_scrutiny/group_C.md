# Group C scrutiny

### C-01: Bulk transition near 4 K

**Check.** The specific-heat anomaly near 3.9 K (Fig. 3), the ZFC diamagnetism with onset 4.1 K (Fig. 4a,b) and zero resistance agree.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Three probes agree.

### C-02: No specific-heat anomaly at 8.1 K

**Claim (verbatim).** "The absence of a corresponding specific-heat anomaly at this temperature strongly suggests that the superconductivity emerging at 8.1 K does not represent a bulk superconducting transition." (Sec. 2.3, p.12; abstract)

**Internal evidence.** Fig. 3a plots Cp from 0 to 7 J/mol K with Cp ≈ 4 J/mol K at 8 K and no background subtraction or zoom there. A weak-coupling jump for a 100% bulk transition would be ΔC = 1.43 γ Tc = 1.43 × 3.6×10⁻³ × 8.1 = 0.042 J/mol K (1% of Cp), or 0.15 J/mol K (4%) with the parent γ = 12.7. The paper's own 0.04 J/mol K jump at 4 K is visible only in an inset.

**Literature.** Not needed.

**Alternatives.** An anomaly from even a fully bulk transition could be present and not visible at this scale.

**Standard practice.** Zoomed, background-subtracted Cp near 8 K with noise level and a volume-fraction bound (P-12).

**Strongest reading.** No jump of several percent of Cp is evident at 8 K. Non-bulk character rests on magnetization (C-03).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Sec. 2.3, p.12
- **Would settle it:** Plot Cp/T near 8 K with a smooth background removed and give the upper bound on ΔC. Headline flag: the abstract's non-bulk conclusion is carried by C-03, so this support is not itself headline.
- **Summary:** The figure cannot resolve the jump it claims is absent.

### C-03: Non-bulk character from magnetization

**Claim (verbatim).** "The absence of a corresponding magnetic anomaly near 8.1 K, despite the distinct resistive onset at this temperature, therefore indicates that the higher-temperature superconducting contribution is non-bulk in nature" (Sec. 2.4, p.13; abstract)

**Internal evidence.** Fig. 4a,b: ZFC moments of −0.079 and −0.139 emu/g below 4.1 K, and no visible signal from 4.5 to 12 K at 1 mT for both orientations. A bulk screening state at 8 K would be of the same size.

**Literature.** Consistent with ordinary practice.

**Alternatives.** Filamentary paths, a surface film and small inclusions all give this; the data exclude only bulk screening.

**Standard practice.** A high-gain M(T) near 8 K would give a volume bound (optional).

**Strongest reading.** The 8 K state does not screen a bulk fraction of the sample.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a,b
- **Summary:** No screening appears at 8 K on a scale set by the full 4 K shielding.

### C-04: Sommerfeld coefficient and normal-state fit

**Claim (verbatim).** "From the fit, shown by the solid green line in Fig. 3(b), we obtain γ = 3.6 mJ mol−1 K−2" (Sec. 2.3, p.12; Fig. 3b)

**Internal evidence.** In Fig. 3b the data lie on or above the green "normal-state" curve from about 2.2 K to 4 K. The inset (Cp minus the whole fit, over T) is positive, about 0.008 at 3.0 K and 0.026 J/mol K² at 3.9 K, and zero above 4.1 K. Integrating the inset from 3.0 to 4.1 K gives an excess entropy of about +0.017 J/mol K. For a second-order transition ∫(Cs − Cn)/T dT from 0 to Tc must vanish, so Cs must lie below Cn at low T. Nothing below 3 K compensates. The three-parameter fit over 4.0–5.0 K is therefore not the normal state.

**Literature.** The parent value 12.7 mJ/mol K² is quoted from [13]; not opened.

**Alternatives.** Too narrow a fit window lets γ, β and δ trade against each other.

**Standard practice.** Normal-state data under a field above Hc2 (available on the same PPMS), or an entropy-constrained fit (P-12).

**Strongest reading.** A bulk anomaly exists near 3.9 K; γ is not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3b and inset; Eqs. (1),(2)
- **Would settle it:** Measure Cp at about 3 T and refit with entropy balance checked.
- **Summary:** The fitted normal state violates entropy conservation, so γ is unreliable.

### C-05: Enhanced jump ratio

**Claim (verbatim).** "This enhanced specific-heat jump provides further evidence for the bulk superconducting nature of the transition near 4 K and may indicate deviations from the conventional weak-coupling BCS limit." (Sec. 2.3, p.12)

**Internal evidence.** ΔCp/γTc = 0.038/(0.0036 × 3.95) = 2.67 as stated, but γ comes from the fit of C-04.

**Literature.** BCS 1.43 is the textbook weak-coupling value.

**Alternatives.** With a correct (larger) γ the ratio falls; with γ = 12.7 it would be 0.76.

**Standard practice.** Depends on C-04 (P-12).

**Strongest reading.** A jump of ≈0.04 J/mol K exists; its normalisation is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Sec. 2.3, p.12; Fig. 3b
- **Would settle it:** γ from in-field data.
- **Summary:** The ratio inherits an invalid γ.

### C-06: Shielding fraction

**Check.** With density ≈10.9 g/cm³, perfect screening at 10 Oe is −10/(4π × 10.9) = −0.073 emu/g before demagnetization. The plotted −0.079 (H∥b) and −0.139 (H⊥b) correspond to full screening with N ≈ 0.07 and 0.47, as expected for a needle. The N determination and Fig. S1 are not available.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 4 values are consistent with full shielding.

## Group C summary

- Verdicts: 3 Supported, 0 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
