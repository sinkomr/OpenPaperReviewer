# Group F: Model

Re-read before judging: Sec. III.B (Eq. 3, Table I), Fig. 4 at 100 dpi, S6–S9.

### F-01: Single-mirror model accounts for the key observations

**Claim (verbatim).** "A single-mirror model combining Rashba spin mixing and directional symmetry breaking accounts for the key observations." (Abstract)

**Internal evidence.** What the model does account for: the field parities and χyxx(0) = 0 follow from the preserved mirror My (S7.B, Eq. S31). That is a symmetry statement any My-preserving mechanism shares, including the gate-capacitive one [C-001]. Fig. 4 is the only quantitative output. Simulated R2ω_xxx (Fig. 4a) is mostly positive, with sharp peaks near ±3.7 T of ≈ 1.0×10⁹ Ω/A and weak structure elsewhere. Measured R2ω_xxx (Fig. 1c) has peaks of ≈ 6×10⁸ near ±3.6 T but also large negative lobes of ≈ −4 to −4.7×10⁸ at ±4.1 and ±4.8 T, and alternating-sign oscillations at 1–3 T that the simulation shows only weakly. Simulated R2ω_yxx (Fig. 4b) reaches ≈ ±3×10⁹ near ±3.6 T, comparable to the measured ≈ ±2×10⁹ (Fig. 1d). No overlay, residual or goodness of fit is given; the caption calls the curves "Fitting", but no fitted parameter is identified. λ is "adopted" (S8), the source of α1–α3 and gz is not stated, and the supplementary calculation drops α1 and the main-text α3 (S9.B) although Table I lists them. The [110] data and the temperature dependence (Fig. 3) are not computed. The π/2 phase and the σxx² scaling are argued qualitatively, not computed.

**Literature.** The lateral-potential spin-orbit term is a legitimate ingredient [C-006]; theory for Ge 2DHGs with an in-plane field supports spin-texture sensitivity of nonlinear SdH in general [C-004]. Neither tests this model against these data.

**Alternatives.** A mechanism without spin texture (density-derivative response from gate coupling [C-001]) reproduces the same parities and phase relation; the paper does not compare.

**Standard practice.** Overlay of model and data with stated fitted and fixed parameters, and a sensitivity check (P-43, P-45; departs). Code not available (P-2).

**Strongest reading.** The model is consistent with the [100] field parities and B = 0 transverse zero by symmetry, and produces second-order oscillations of the right order of magnitude, with partial agreement in the positions of the strongest features near ±3.6 T.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4 vs Fig. 1(c,d); Table I; S8; S9.B; C-001
- **Would settle it:** a direct overlay of the computed and measured R2ω_xxx and R2ω_yxx with stated fitted parameters, and a computation for the [110] geometry and for the temperature series.

### F-02: C2z forbids all in-plane second-order components

**Check.** Under C2z, in-plane E and j both reverse while Bz is unchanged, so χijk = −χijk = 0 for in-plane indices. The paper's S7.A argument is correct and standard; it justifies needing a term that breaks C2z (λ).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-03: λkyσz arises from strain gradients and lateral potential gradients

**Claim (verbatim).** "The λkyσz term is an intrinsic in-plane directional asymmetry arising from strain gradients and static lateral potential gradients, which acts as a z-directed pseudospin field coupling the transverse momentum to the out-of-plane spin component." (Sec. III.B)

**Internal evidence.** S8 shows that both mechanisms can produce a term of this form, and that λ = 1 meV nm needs a shear-strain gradient of 2.59×10⁻⁵ nm⁻¹ (38.55 eV nm² × 2.59×10⁻⁵ nm⁻¹ = 1.0 meV nm, as stated). No strain gradient or lateral field is measured or estimated for the devices. A uniform term of this form needs a net polar asymmetry over the 200 µm × 35 µm channel, and no source of such asymmetry is identified. The cross-hatch that S8 invokes runs along ⟨110⟩ (S1.B), which does not match the assumed axis Y ∥ [010] (Q-11). The paper also calls λ a device-dependent "directional bias" (p. 6), at odds with "intrinsic".

**Literature.** The lateral-potential term exists in theory [C-006]; its direction follows the potential gradient. The strain-gradient source [18] was record-checked only and not opened, so it is not relied on here.

**Alternatives.** λ as a fitting stand-in for any Mx-breaking device asymmetry (contacts, gate edges, drive potential), which would make it extrinsic.

**Standard practice.** An independent determination of the asymmetry (e.g. devices with deliberate lateral gradients from split gates, or the sign of the effect under reversal of the device orientation) (P-49).

**Strongest reading.** Strain and lateral-potential gradients can in principle give a λkyσz term of the needed size; that they do so in these devices is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: S8; S1.B; Sec. III.B p. 6; C-006
- **Would settle it:** devices with a controlled lateral potential gradient (split gates) showing that the sign and size of the even longitudinal and B = 0 signals follow the gradient.

### F-04: Skew scattering, λ and RSOI all indispensable

**Check.** Table S1 shows zero second-order conductivity whenever λ, cubic RSOI or disorder is switched off (quasistatic, B ≠ 0), and S7.A gives the exact-zero arguments (C2z without λ; gauge removal of λ without α3). This is a property of the model as stated, and it is supported within the model. Whether skew scattering in particular (rather than any disorder term) is required is not separated, since Table S1 has a single Vdis switch.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01, F-03 (C-06, G-01)
- Registry changes made in this phase: none
