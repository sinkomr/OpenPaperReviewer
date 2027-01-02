# 03 Scrutiny, group E: Models, simulations and supplementary checks

### E-01: Intrinsic dichroism is proportional to sigma_z

**Check.** Schüler et al. give the leading intrinsic dichroism proportional to the orbital pseudospin, with geometric factors, and note extrinsic final-state dichroism in graphene [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Eq. 6 of the cited work, for the intrinsic term only.

### E-02: Berry curvature falls faster than pseudospin

**Check.** With E = [(ħv k)² + m²]^½, σ_z = m/E → m/(ħvk) and |Ω| = (ħv)² m/(2E³) ∝ k⁻³.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the massive Dirac Hamiltonian.

### E-03: The grey band marks the experimental field strength

**Claim (verbatim).** "Gray areas in (c) and (d) highlight the experimental field strength." (Fig. 4 caption; Fig. 4f)

**Internal evidence.** Derivation. Incident fluence F = 35 J/m², τ = 135 fs: peak intensity 0.94F/τ = 2.4e14 W/m², so a linearly polarized peak field in vacuum E = (2I/cε0)^½ = 4300 kV/cm. This is the quoted 4000. For circular light each component is 4300/√2 = 3000 kV/cm. At 65° on ε = 6.7, the Fresnel in-plane factors are 0.39 (along incidence) and 0.30 (across), giving about 1180 and 900 kV/cm. Floquet gap 2m = 2(ħv_F/ħω)² E_x E_y/ħω with E in V/Å, ħv_F = 6.6 eV·Å, ħω = 1.2 eV: 5 meV; about 13 meV if the fluence is per sample area (field × 1.54). Fig. 4f shows about 67 meV at 4000 kV/cm, which needs about 4000 kV/cm per in-plane component. Fig. S6e, where ε = 6.7 and 65° cut the simulated signal about sevenfold from ε = 1, 0°, shows the ab initio runs do apply the reduction.

**Literature.** The Floquet mass scales as E²/ω³, that is A²/ω [C-012, C-001]. Wang et al. quote in-plane field for their graphene measurement [C-004].

**Alternatives.** Fig. 4 could intend an in-plane field, but then 4000 kV/cm is not the experimental one.

**Standard practice.** State incident and in-plane fields separately (P-15).

**Strongest reading.** Fig. 4 illustrates the model at 4000 kV/cm in-plane; at the sample the induced gap is of order 5-13 meV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; p. 11; Methods p. 19; Fig. S6e
- **Would settle it:** The authors' in-plane field components at the graphene and Fig. 4 recomputed with them.
- **Summary:** 4000 kV/cm is about the incident vacuum field; the paper's own Fresnel model leaves roughly a quarter of it at the sample.

### E-04: Extended pseudospin helps with small gaps

**Check.** Schüler et al. find the dichroism persists where dephasing removes a visible gap [C-001]. It is a theoretical statement; Fig. 4 itself has no scattering.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: Fig. 4
- **Summary:** Agrees with the cited dissipative calculation.

### E-05: Trivial gap need not vanish for the dichroic features

**Claim (verbatim).** "These results show that the dichroic features associated with the pseudospin and Berry curvature do not require the trivial equilibrium gap to vanish." (Supplementary Information, p. 38)

**Internal evidence.** The simulations show helicity-odd features with 60 and 240 meV trivial gaps, so the features survive. In a massive Dirac model the Chern number is nonzero only if the light-induced mass exceeds the sublattice mass (Floquet gap larger than E_gap). The paper says the pseudospin approaches 1 only 'As soon as the light-induced gap exceeds the trivial one'. With the ±Δ average used, a helicity-odd dichroism appears whether the driven bands are topological or not. The paper itself says the signal is suppressed once the trivial gap exceeds the Floquet gap (p. 38), which supports the narrower form; its conclusions do not check that condition for the sample. At the field of E-03 (5-13 meV) even a 30 meV trivial gap exceeds the Floquet gap.

**Literature.** Sentef et al. classify driven gaps by this competition [C-011].

**Alternatives.** Helicity-odd dichroism from a trivially gapped, driven state.

**Standard practice.** Compare the two gaps before naming the phase (P-16).

**Strongest reading.** Helicity-odd dichroic features can exist with or without a topological gap.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. S4, S5; p. 38; C-011
- **Would settle it:** Measured equilibrium gap compared with the in-plane Floquet gap.
- **Summary:** Features persist, but that does not mean the phase stays topological.

### E-06: Linear proxy pump gives practically no double dichroism

**Check.** Fig. S6a is about 4e-3 of I_max, against 0.04 for the circular case. It tests the model, not the apparatus.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown within the simulation.

### E-07: Simulated double dichroism scales quadratically with field

**Claim (verbatim).** "the extracted DD follows the field scaling expected for a second-order (helicity-odd) light–matter process, scaling quadratically with pump field at weak drive (Fig. S6f)." (Supplementary Information, p. 42)

**Internal evidence.** Fig. S6f plots the full simulation against E0 with a quadratic fit. The word 'extracted' can be read as measured data; only two experimental fluences exist, one of them a null (C-03).

**Literature.** None needed.

**Alternatives.** None for the simulation.

**Standard practice.** Say it is simulated (P-13).

**Strongest reading.** The simulated double dichroism scales as E0².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S6f
- **Would settle it:** Wording, or measured amplitudes at several fluences.
- **Summary:** The scaling is of simulated values; no measured scaling is shown.

### E-08: Full simulation reduces to a pure Floquet model

**Check.** The two maps in Fig. S7 look alike. The value compares calculations only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shown in Fig. S7; the correlation cannot be recomputed here.

### E-09: Checks establish the Berry-curvature fingerprint

**Claim (verbatim).** "Taken together, these checks rule out incidental geometric contributions and establish that the observed helicity-reversal dichroism is the direct spectroscopic fingerprint of the light-induced Berry curvature at the Dirac point." (Supplementary Information, p. 43)

**Internal evidence.** Figs. S6 and S7 show that, in the model, geometry does not create a helicity-odd signal and the Floquet term accounts for the calculated one. They say nothing about drift, space charge, normalisation or processing in the measurement, and the measured array differs from the calculated one (D-03, D-05).

**Literature.** None needed.

**Alternatives.** See F-01.

**Standard practice.** Experimental controls (P-3, P-4).

**Strongest reading.** Within the model, the calculated double dichroism comes from the helicity-odd Floquet term.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-03
- **Basis:** paper: Figs. S6, S7; Fig. 3
- **Would settle it:** Negative-delay and repeat controls on the measured double dichroism.
- **Summary:** Simulations cannot rule out experimental causes in the data.

## Group E summary

- Verdicts: 5 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
