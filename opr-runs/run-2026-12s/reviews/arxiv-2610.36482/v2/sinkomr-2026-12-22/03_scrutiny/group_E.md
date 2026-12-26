# Group E: Oscillations and model

### E-01: the 24 Oe oscillations

**Claim (verbatim).** "small oscillations of period ΔH≈24 Oe" (Abstract)

**Internal evidence.** The paper contains no plot or table of I_c against H. The text points to 'Ref. [XX]' (a placeholder) and 'figure 26' (absent). The V(I) families do not show it either: in Fig. 18 the current at 1e-7 V falls from 0.163 A (0 Oe) to 0.095 A (14-16 Oe), then reads about 0.25 at 22 Oe, above the zero-field value, on a separately scaled panel; Fig. 17 curves at 0-20 Oe take off between about 40 and 30 mA, in order of field. Fig. 16 (2 K, V(I) every 5 Oe, several points per claimed period) shifts monotonically with field up to about 45 Oe at 0.6 µV and above, with no visible 24 Oe recurrence; higher-field curves overlap, so small oscillations there cannot be excluded.

**Literature.** Oscillatory I_c(H) is expected in single junctions and regular arrays; a random 3D array averages many areas (recalled).

**Alternatives.** Field-step artefacts, flux trapping, remanent field, heating, or different measurement runs could give non-monotonic V(I) thresholds.

**Standard practice.** Plot I_c(H) with both polarities and steps much smaller than 24 Oe, repeated (P-18, P-24).

**Strongest reading.** The V(I) data could yield I_c(H): Fig. 18 is not monotonic (a rise between 16 and 22 Oe). One step between two panels, with 18 and 20 Oe missing and nothing beyond 42 Oe, is not a periodicity.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Abstract; Sec. III p. 30-33; Figs. 16-18
- **Would settle it:** The I_c(H) data, both field directions, at least several periods, reproduced on a second run.
- **Summary:** The oscillations are not shown in any figure or table.

### E-10: central maximum and tail

**Claim (verbatim).** "The critical current I c(H,T) shows a central maximum at low fields, followed by a long tail" (Abstract)

**Internal evidence.** In Fig. 16 (Cu20, 2 K, 0-200 Oe) the current at 1e-7 V is largest at 0 Oe (about 0.17 A), falls with field and stays small but non-zero at higher fields (read by eye). No I_c(H) is compiled, no negative fields are shown, and at 4 K (Fig. 18) the 22 Oe threshold reads above the zero-field one.

**Literature.** None needed.

**Alternatives.** Trapped flux or remanence could shift the maximum away from zero; a central peak needs both field polarities.

**Standard practice.** Plot I_c(H) for both polarities (P-18, P-24).

**Strongest reading.** At 2 K the V(I) threshold is highest at zero applied field and decays with positive field, with a long low tail.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 16, 18
- **Would settle it:** I_c(H) from the V(I) data for both field signs, at 2 and 4 K.
- **Summary:** Threshold current falls from zero field at 2 K; no I_c(H) curve or negative fields are shown.

### E-02: origin of the 24 Oe period

**Claim (verbatim).** "From this curve (dashed line for the exponent 2), we can estimate a period of oscillation in" (Sec. III, p. 33, Eqs. 48, 55-56)

**Internal evidence.** The period is read from a model curve ('dashed line for the exponent 2'), after changing the exponent from 1/2 to 2 to enlarge the oscillations. With the stated ζ ≈ 0.065 per Oe, sin(ζH) has period 2π/0.065 = 97 Oe, not 24 Oe. ζ = 2.7 × 1.5/H1 would need H1 ≈ 62 Oe; with the stated H1 = 15 Oe it would be 0.27 (period 23 Oe), which is not the quoted ζ. The curve itself is absent.

**Literature.** The model source [23] was not opened in full.

**Alternatives.** A period fixed by the choice of H1 is an input of the model, not a measurement.

**Standard practice.** Read the period from data, e.g. by Fourier analysis, with uncertainty (P-10, P-19, P-24).

**Strongest reading.** 0.065 may be a misprint: the paper's R/λ = 1.5 and H_cJ = 15 Oe (p. 31), used as H1, give ζ = 0.27 and a period of 23 Oe. The period would then still be fixed by model inputs, not read from measured points.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. 48, 55, 56; p. 32-33
- **Would settle it:** Extract the period from measured I_c(H).
- **Summary:** The period comes from a curve and the quoted ζ gives 97 Oe.

### E-03: model expression

**Claim (verbatim).** "we can get when … the following equation for the … critical current, modulated by the applied magnetic field" (Sec. III, Eqs. 45, 53-55)

**Internal evidence.** Eqs. 45, 53-55 multiply [1 − sin(x)/x]ⁿ by H/H1. As H → 0 this goes to zero, so the expression has no central maximum at H = 0; it rises with field. The bracket 1 − sin(x)/x itself also vanishes as x → 0, so removing the factor would not restore a central maximum. The left-hand sides also read I_c(H) = I_c(0) = 0.82(...), and λ_c (Eq. 44) is blank.

**Literature.** [23] not opened in full, so whether it contains H/H1 or H1/H is not checked.

**Alternatives.** A transcription error (inverted ratio) is possible.

**Standard practice.** Write the fitted function, parameters and data together (P-2, P-10).

**Strongest reading.** A Rosenblatt-type expression is quoted.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 45, 53-55
- **Would settle it:** The corrected equation and the fit.
- **Summary:** As printed the model gives zero current at zero field.

### E-04: damping at H_c2J

**Check.** No I_c(H) data are shown. Fig. 16 has V(I) up to 200 Oe at 2 K, but no oscillation is extracted from it and its higher-field curves overlap, so no damping at 199.25 Oe is demonstrated; 'exactly' compares a field with no uncertainty (P-6, P-18).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: p. 33; Fig. 16
- **Would settle it:** I_c(H) up to 300 Oe.
- **Summary:** The observation is not shown.

### E-05: effective-medium description

**Claim (verbatim).** "Magnetic and transport results are correlated and described by an effective-medium theory for superconducting grains in a normal matrix under magnetic field and current" (Abstract)

**Internal evidence.** No overlay of model and data is in the paper. No effective-medium calculation beyond the Maxwell resistivity estimate appears, which itself disagrees with the data. The model parameters are chosen (R/λ, H1) rather than fitted with uncertainties, and its printed form is inconsistent (E-02, E-03).

**Literature.** [23] is the source of the model; only related abstracts were opened [C-005, C-006].

**Alternatives.** Any decreasing I_c(H) could be matched by several models.

**Standard practice.** Show fit, residuals and parameters on the data (P-14, P-19).

**Strongest reading.** The qualitative picture of weakly coupled grains is compatible with the data.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-01, E-03
- **Basis:** paper: Sec. III; Eqs. 38-55
- **Would settle it:** Measured I_c(H) overlaid with the model and independently fixed parameters.
- **Summary:** The claimed description is never compared with data in the paper.

### E-06: quantum interference

**Claim (verbatim).** "attributed to quantum interference between coupled grains" (Abstract)

**Internal evidence.** Attribution rests on E-01, which is not shown. The paper gives no estimate of the period expected from junction areas independent of the period itself.

**Literature.** Interference in Josephson-coupled granular superconductors is discussed in [23] [C-006]; this does not show it here.

**Alternatives.** Instrumental periodicity, flux jumps, remanent-field hysteresis, or a few filamentary loops; none is tested.

**Standard practice.** Junction area with penetration depth compared with the period; temperature dependence; control sample (P-3, P-5, P-27).

**Strongest reading.** A mechanism that could produce field modulation in such a system.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** E-01
- **Basis:** paper: Abstract; Sec. III; C-006
- **Would settle it:** Reproducible oscillations whose period scales with independently measured geometry.
- **Summary:** An effect that is not shown cannot be attributed.

### E-07: flux gradients and phase

**Claim (verbatim).** "At higher fields, magnetic flux gradients destroy phase coherence and randomize the phase θ of the order parameter" (Abstract)

**Internal evidence.** Figs. 14-15 show zero resistance at 2 K lost somewhere between 100 and 500 Oe. No flux profile or gradient is measured, and suppression of oscillations is not shown.

**Literature.** Field suppression of intergranular coupling is standard (recalled).

**Alternatives.** Weakening of proximity coupling by field, or vortex motion in a connected Nb network [C-002], suppresses zero resistance without the stated gradients.

**Standard practice.** Local field imaging or hysteresis in I_c would test a gradient mechanism (P-5).

**Strongest reading.** Applied field destroys the zero-resistance state well below the grain H_c2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 14-15; C-002
- **Would settle it:** I_c hysteresis and local field measurement.
- **Summary:** Suppression is shown; the mechanism is not.

### E-08: R/λ = 1.5 typical

**Check.** R/λ_c ≈ 1.5 is asserted and then used to derive λ_j ≈ 0.06 cm with L = 0.1 cm (0.1/1.5 = 0.067); no literature range is given and λ is never measured (P-10).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. 46-52
- **Would settle it:** A sourced range and measured λ_J.
- **Summary:** No source for the typical range; circular use.

### E-09: agreement with SEM

**Claim (verbatim).** "it's at excellent agreement with the results measured for this distance in the scanning electron microscopy experiments" (Sec. III, p. 34, Eqs. 57-62)

**Headline note.** Marked not headline: the abstract does not rest on the SEM comparison.

**Internal evidence.** The 1.0475 µm follows from the model-read period (E-02) via a flux-quantum area with no penetration depth or effective length, and unit slips in Eqs. 61-62. It is called the joint diameter and compared with the SEM grain spacing d_m = 1.2 µm, a different quantity; the conclusion calls it grain size D_m.

**Literature.** [16] [C-001] already lists ⟨Dm⟩ ≈ 1.0475 µm as a precipitate size, the same five digits, so the two are not shown to be independent.

**Alternatives.** Any area of order 1 µm² would match something in a micrometre-scale microstructure.

**Standard practice.** Define the junction area including 2λ and measure it on images (P-27).

**Strongest reading.** Φ0/24 Oe corresponds to about 0.9 µm².

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** E-01, A-03
- **Basis:** paper: Eqs. 57-62; Sec. IV; C-001
- **Would settle it:** A measured period and an independently measured junction geometry.
- **Summary:** Unlike quantities are compared and the input period is not from data.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 6 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-03
- Registry changes made in this phase: none
