# Phase 3: Group D, Electromechanical coupling and quality factor

### D-01: Tenfold coupling increase

**Claim (verbatim).** "the effective electromechanical coupling rises by more than an order of magnitude (11–18% versus below 1.5%)" (Abstract; §2.6, p. 14–15; §3)

**Internal evidence.** kt² = (π²/8)·Cm/C0; the table values recompute (EB 60 µm: fs 2.4086, fp 2.5737 GHz give 17.5 %). kt²/C0 is 0.41–0.50 %/pF for EB and 0.18–0.26 %/pF for NEB, only about 2× apart: most of the tenfold change follows the 7–20× change in fitted C0, which geometry does not allow (C-04). fs, 165 MHz below fp, is not observed: the fitted circuit itself predicts only a 0.1 Ω change there, so fs and kt² rest on the model's C0.
Check (calculation): a |Z11| trace built from the paper's circuit type (C0 = 35 pF, kt² = 16 %, peak 106 Ω, baseline 13 Ω) is matched within 1.2 Ω by C0 = 5.3 pF plus 0.62 nH in series, with kt² = 2.2 %. Both give the same minimum |S11|, so the check in §2.7 does not separate them. NEB devices show the expected reactance (about 5.5 pF in Fig. 5) on the same design, so a layout inductance common to both sets is not enough; the cause would have to be specific to EB devices. The data as analysed do not fix kt²; the extra element is a hypothesis.

**Literature.** The paper puts AlN resonators at 6–7 % and cites ref. 44 [C-009] for about 14 % gain from stack design; 2–3 times the AlN value would need exceptional evidence.

**Alternatives.** Parasitic inductance, leakage or extra overlap in EB devices. A real 35 pF would need about seven times the disc area.

**Standard practice.** De-embedding, C0 from geometry, visible fs (P-23, P-14).

**Strongest reading.** The fitted circuit parameter differs between stacks. No increase of physical coupling is established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Tables S1, S2; Fig. 5; §4.1
- **Would settle it:** Wideband complex impedance of de-embedded devices showing fs and fp, with C0 matching geometry.
- **Summary:** kt² is proportional to a fitted C0 that for EB is 5–7 times the geometric value.

### D-02: Motional resistance

**Claim (verbatim).** "The lower Rm reflects a lower motional loss." (§2.6, p. 14)

**Internal evidence.** Rm is 100–1000× lower for EB (0.11–0.02 Ω vs 63–3 Ω), while Q differs by at most about 2×. The peak height fixes roughly 1/(ω²C0²Rm), so a 7–20× larger fitted C0 lowers Rm by 50–400× with the same data. The loss interpretation of this ratio therefore does not follow.

**Literature.** Not needed.

**Alternatives.** Parasitic-driven C0 (C-04).

**Standard practice.** P-23.

**Strongest reading.** At wide anchors EB devices have lower loss, as their Q shows (D-04).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-04
- **Basis:** paper: Fig. 7b, 8d; Tables S1, S2
- **Would settle it:** As for D-01.
- **Summary:** Rm scales with the assumed C0; Q, not Rm, measures the loss.

### D-03: Magnetoelastic enhancement of coupling

**Claim (verbatim).** "so the excess indicates a magnetoelastically enhanced effective coupling that includes a ∆E-effect contribution of the exchange-biased layers" (§2.6, p. 15)

**Internal evidence.** Inferred by elimination from D-01. No field-dependent resonance shift, ΔE estimate or model is given.

**Literature.** ΔE-effect in exchange-biased resonators is studied at low frequency (ref. 18 [C-010]), which does not show it at 2.5 GHz here.

**Alternatives.** Fit artefact (D-01); mass and stiffness differences.

**Standard practice.** Resonance frequency versus saturating field (P-7).

**Strongest reading.** None beyond a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: §2.6
- **Would settle it:** fs and fp versus applied field on EB devices.
- **Summary:** Rests on the unestablished coupling values; no ΔE measurement is made.

### D-04: Quality factor doubles at wide anchors

**Claim (verbatim).** "the mechanical quality factor doubles at wide anchors" (Abstract; §2.6, p. 16)

**Internal evidence.** EB 40/60 µm: (5 × 772.8 + 6 × 944.4)/11 = 866; NEB: (5 × 442.7 + 2 × 436.0)/7 = 441; ratio 1.96. Q is set mainly by the width of the measured peak and is little affected by the C0 problem (my alternative circuit gives 443 vs 427). The spread at 60 µm is large (error bar about ±500), n is small, and each stack appears to come from one deposition, so the unit of replication is the wafer for any statement about exchange bias.

**Literature.** Not needed.

**Alternatives.** Run-to-run differences in AlN or release; more metal in the EB stack.

**Standard practice.** Test named and reported (P-20); wafer-level replication would be good to have.

**Strongest reading.** For these two device sets, as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Tables S1, S2; §2.6
- **Summary:** Mean Q at 40 and 60 µm is 866 vs 441; Q follows from peak width.

### D-05: Anchor-width trend of Q

**Check.** NEB means are 392–456; ρ = 0.24 (n = 26, p = 0.24) and EB ρ = 0.73 (p = 2e-5) are self-consistent with the t approximation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table S2 values and the quoted statistics agree.

### D-06: Domain-wall loss removed

**Claim (verbatim).** "its suppression in the single-domain EB film leaves the anchor as the dominant loss" (§2.6, p. 16)

**Internal evidence.** The Q trend (D-04, D-05) is shown. The assignment to domain walls is not tested: no Q versus saturating field, no loss budget. In the NEB films, stress of about 380 Oe would pin magnetization strongly, and it is not shown that walls move under the RF strain.

**Literature.** EB is reported to reduce domain-wall noise in low-frequency sensors (ref. 19 [C-005]), a different regime.

**Alternatives.** Different intrinsic loss or interfaces in the two stacks, eddy currents, wafer-to-wafer differences.

**Standard practice.** Field sweep that removes walls in NEB devices (P-7).

**Strongest reading.** EB devices show anchor-dependent Q; NEB devices do not.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §2.6
- **Would settle it:** Q of NEB devices with and without a saturating field.
- **Summary:** No measurement separates domain-wall, eddy-current, material and anchor losses.

### D-07: Radiation peak at f_p

**Check.** EB radiation frequencies 2.565–2.584 GHz and fp 2.565–2.583 GHz by width; NEB 2.597–2.605 vs 2.594–2.616 GHz, within error bars.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Plotted means agree within their spreads.

## Group D summary

- Verdicts: 3 Supported, 0 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-04
- Registry changes made in this phase: none
