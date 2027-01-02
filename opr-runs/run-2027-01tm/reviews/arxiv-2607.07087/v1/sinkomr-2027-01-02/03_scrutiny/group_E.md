# Group E

### E-01: opposite fluence trends

**Claim (verbatim).** "The former indicates a small increase as the fluence increases from 3 to 100 µJ/cm2, whereas the latter largely decreases." (p. 5)

**Internal evidence.** Fig. 5(c,d): |ω_ph-e| is 0.74, 0.51, 0.60, 0.49, 0.42 with errors near ±0.11 to ±0.15, consistent with a constant (χ² ≈ 3 for 4 degrees of freedom, read from the plot). |ω3ph| rises 385 to 452×10⁻⁶ within errors. Γ_ph-e steps from about 1.4 (≤10 µJ/cm²) to 0.8 (≥50), outside errors. Γ3ph rises only at 100.

**Literature.** None needed.

**Alternatives.** Seven temperatures per fluence with correlated parameters. With free ω_a my refit of Fig. 5(b) points is degenerate at 50 and 100 µJ/cm²; the published values are reproduced when ω_a is held near 200 K (ħ). With hν and ω_a fixed the Γ_ph-e drop remains but shrinks (0.24 to 0.16).

**Standard practice.** Covariances and stability to fixing parameters (P-7).

**Strongest reading.** The decay-rate phonon-electron coefficient is smaller at 50 and 100 µJ/cm², if ω_a is held fixed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b-d)
- **Would settle it:** Refit with hν, report ω_a, Γ0 and covariances.
- **Summary:** Only the decay-rate phonon-electron coefficient shows a resolved drop.

### E-02: phonon-electron share falls

**Claim (verbatim).** "the contribution from phonon-electron scattering decreases with increasing excitation fluence" (Conclusion)

**Internal evidence.** Rests on E-01. The largest fluence effect in Fig. 5(b) is a nearly temperature-independent upward offset: Γ(100) − Γ(3) ≈ 0.027 to 0.038 ps⁻¹ at all temperatures, about three times the change in the phonon-electron term. It sits in Γ0, which is neither reported nor discussed.

**Literature.** He et al. [C-005] report stronger damping and frequency softening with fluence in WTe2.

**Alternatives.** Carrier-induced damping, cumulative heating at low T, and parameter trade-off between Γ0, ω_a and Γ_ph-e.

**Standard practice.** P-7, P-15.

**Strongest reading.** At fixed ω_a the fitted phonon-electron amplitude falls between 10 and 50 µJ/cm²; the total decay rate rises.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b,d); C-005
- **Would settle it:** Global fit over fluences with shared ω_a and reported Γ0(F).
- **Summary:** The fitted amplitude falls at fixed ω_a, while an unreported offset dominates the fluence effect.

### E-03: screening

**Claim (verbatim).** "which is interpreted to arise from the screening effect caused by the increase in carrier density." (Conclusion)

**Internal evidence.** No carrier density is estimated or measured, and screening is not calculated. Review estimate: at 100 µJ/cm² about 0.55×100 µJ/cm² / (1.49 eV × 30 nm) ≈ 8×10¹⁹ cm⁻³ photocarriers, so a carrier effect is not excluded on magnitude.

**Literature.** Sohier et al. [C-007] do not study photocarrier screening; Pan et al. [C-008] show it for bulk MoS2 above a Mott transition (E-05, E-06).

**Alternatives.** Heating, state filling by a hot carrier distribution (which changes f itself), and fit degeneracy.

**Standard practice.** A test that separates screening from these (P-5, P-15).

**Strongest reading.** Screening is a reasonable hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5-6; C-007, C-008
- **Would settle it:** Delay- or fluence-resolved carrier density with a computed screened linewidth.
- **Summary:** Offered by analogy; no measurement or calculation separates it from other causes.

### E-04: run-to-run differences

**Claim (verbatim).** "The slight deviations … are due to different measurement runs, however, they do not affect the conclusions in the present study." (p. 5)

**Internal evidence.** At 10 µJ/cm² decay rates in Figs. 3(f) and 5(b) agree to about 0.002 ps⁻¹. At 4.6 K the frequency is 2.416 THz in Fig. 3(e) and about 2.42 THz in Fig. 5(a), a difference near 0.005 THz, comparable with the 0.006 THz phonon-electron frequency component of Fig. 3(e).

**Literature.** None needed.

**Alternatives.** Alignment or heating differences between runs.

**Standard practice.** Repeat-run spread should be quoted with the effect sizes (P-10).

**Strongest reading.** The decay-rate conclusions are reproduced between runs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 3(e), 5(a)
- **Would settle it:** Report the run-to-run spread and include it in the error bars.
- **Summary:** Reproducible for decay rate; low-T frequency differs by about the fitted anomaly.

### E-05: Sohier citation

**Check.** Sohier et al. treat neutral (undoped) TMDs to avoid metallic screening; in bulk the Fröhlich coupling follows 1/|q| and diverges, and screening by free or photogenerated carriers is not studied [C-007] (arXiv version).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-007
- **Would settle it:** A source that computes carrier-screened coupling in bulk WTe2.
- **Summary:** The source does not report screening of bulk Fröhlich coupling by carriers.

### E-06: Pan citation

**Check.** Pan et al. show that screening suppresses some intravalley carrier-phonon coupling in bulk MoS2 after a photoinduced Mott transition [C-008] (arXiv version). "Bulk TMDs" generally and this fluence regime are broader than that.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-008
- **Would settle it:** Evidence for WTe2 at these carrier densities.
- **Summary:** Shown for MoS2 above a Mott transition, not for bulk TMDs generally.

## Group E summary

- Verdicts: 0 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
