# Group C: [110] orientation and anisotropy

Re-read before judging: Sec. II.C, III.D, Fig. 2, S10, S1.B, S8.

### C-01: Parity crossover along [110]

**Claim (verbatim).** "V2ω_xxx shows a magnetic-field driven parity crossover. At low magnetic fields, before quantum oscillations appear, the signal is dominated by an even component under magnetic-field reversal" (Sec. II.C)

**Internal evidence.** Fig. 2(a): a broad negative background ≈ −0.4 to −0.6 µV on both sides at |B| ≈ 0.5–1 T (even); at ∓1.8 T the extrema are ≈ +0.95 and −1.15 µV, at ∓1.45 T ≈ +0.5 and −0.85 µV (odd-dominant with an even remainder), as S10 says. The current for Fig. 2 is not stated, so magnitudes cannot be compared with Fig. 1. One [110] device, one sweep shown; the number of devices is not stated (P-20, P-47).

**Literature.** No outside source needed for the observation.

**Alternatives.** A field offset or hysteresis between sweep halves can mimic odd components in sharp oscillations; the extrema shift and the sign reversal here are too large for a plausible offset, though sweep direction is not stated (P-51).

**Standard practice.** Even/odd decomposition vs B and a second device would be usual; optional for the observation as stated.

**Strongest reading.** In the one [110] device shown, the longitudinal 2ω signal is even at low field and odd-dominant once oscillations appear.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: Transverse signal stays odd along [110]

**Check.** Fig. 2(b) is clearly antisymmetric (e.g. ≈ +2 µV at −2.9 T, −2.2 µV at +2.9 T). Shown directly.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-03: Linear transport shows no orientation-sensitive parity transition

**Claim (verbatim).** "Linear SdH oscillations and quantized Hall plateaus, by comparison, do not exhibit any type of field-induced parity transition that is sensitive to the crystal orientation." (Sec. II.C)

**Internal evidence.** Linear magnetotransport is shown only for the [100] device (Fig. 1b, S3). No linear ρxx or Rxy for the [110] device appears anywhere, nor even/odd fractions for it. The claim is plausible (Onsager reciprocity makes linear ρxx even and ρxy odd in any orientation, S2.B) but unshown for the device it concerns.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Show the [110] linear data measured simultaneously (P-11, P-18).

**Strongest reading.** Expected from Onsager reciprocity; not demonstrated for the [110] device.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II.C; Figs. 1(b), 2 (no [110] linear data)
- **Would settle it:** the linear ρxx and Rxy of the [110] device with their even/odd fractions.

### C-04: Nonlinear response governed by in-plane symmetry of the hole system

**Claim (verbatim).** "which demonstrates that the nonlinear response is governed not only by Landau quantization but also by the in-plane symmetry of the hole system." (Conclusion)

**Internal evidence.** The evidence is a comparison of one [100] and one [110] Hall bar (Figs. 1, 2). The paper's own model attributes the symmetry breaking to λ, "a 'directional bias' written into the device by its electrostatic and strain environment" (Sec. III.B), i.e. a device-specific quantity. With one device per orientation, a difference in λ (magnitude and direction) between two devices would produce the same contrast without any role for crystal orientation. Different currents and different plotted quantities (R2ω in Fig. 1, V2ω in Fig. 2) also prevent a like-for-like comparison. Whether the devices come from the same chip, and how many were measured, is not stated (P-47, P-48).

**Literature.** The lateral-potential spin-orbit term the paper invokes has an isotropic coefficient and follows the potential gradient [C-006], so it carries no crystal-axis preference of its own.

**Alternatives.** Device-to-device variation of the electrostatic or strain environment (gate edges, contacts, cross-hatch, which S1.B places along ⟨110⟩); different drive asymmetry. Nothing excludes them.

**Standard practice.** Several devices of each orientation from the same chip, or a single device with arms along both directions (e.g. an L-shaped or rotating-contact geometry), to separate orientation from device (P-47–P-49).

**Strongest reading.** The [100] and [110] devices measured show different longitudinal parity behaviour.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1–2; Sec. III.B ("directional bias written into the device"); C-006
- **Would settle it:** repeating the measurements on several devices per orientation from one chip, or on one device with channels along both [100] and [110].

### C-05: RMS ratio 0.35 → field ratio 0.06

**Check.** L/W = 200/35 = 5.71; 0.35/5.71 = 0.061, as stated. The RMS comes from digitizing Fig. 2 over 1.2–3.5 T, though Fig. 2 extends only to ≈ 3.1 T; the digitization and the odd-part extraction are not shown (P-13), and no uncertainty is given. The arithmetic is right and the order of magnitude can be read from Fig. 2 (odd Vxxx ~1 µV vs Vyxx ~2 µV).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-06: Tensor rotation explains the [110] parity crossover

**Claim (verbatim).** "Rotation of the nonlinear conductivity tensor further explains the parity crossover observed for the [110] crystal direction." (Abstract)

**Internal evidence.** S10, Eqs. (S45)–(S47), correctly shows that if the preserved mirror is fixed to the crystal axis Y ∥ [010], a [110] drive is not mapped onto itself, so the [110] longitudinal response may contain both parities. This shows the crossover is allowed. It does not show that it is predicted: the even and odd combinations contain independent coefficients (ρXXX, ρXYY, ρYXY, ρYXX, ρXXY, ρYYY) that are not computed; the "substantial mixed contribution" is inferred from the data (C-05) rather than calculated, and no curve from the model is compared with Fig. 2. The argument also needs the symmetry breaking to stay aligned with crystal [100] in the [110] device. The paper's proposed sources of λ are lateral electrostatic gradients of the device and strain gradients near cross-hatch features (S8), and S1.B places the cross-hatch along ⟨110⟩. Neither picks out crystal [100] in a [110]-oriented bar (Q-11).

**Literature.** The electrostatic term follows ∇U with an isotropic coefficient [C-006], so a device-defined gradient in the [110] bar would preserve a mirror tied to that bar. That would give the [100]-type parities, not a crossover.

**Alternatives.** Device-specific asymmetry (C-04), whose direction relative to the [110] channel is unknown.

**Standard practice.** A quantitative prediction of the [110] response from coefficients fixed by the [100] device, or the model calculation (Fig. 4 type) for the [110] geometry (P-43).

**Strongest reading.** Within a model whose symmetry axis is fixed to crystal [100], the [110] longitudinal response is not parity-constrained, so the observed crossover is consistent with that model. That the model explains it is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S10 Eqs. (S45)–(S49); S1.B; S8; C-006
- **Would settle it:** a model calculation of the [110] longitudinal and transverse responses with parameters fixed by the [100] device, compared with Fig. 2, plus evidence that the symmetry-breaking axis is the crystal [100] in both devices.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-06 (G-01)
- Registry changes made in this phase: none
