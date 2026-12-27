# Group B: Square TES, transport and diamagnetic response

Re-read for this group: p2–3; Figs. 1b, 2a–d, S3, S9. Fig. 1b was rendered at 300 dpi and ITES read from the plotted down-sweep curve by pixel position (axis calibration from the tick marks; reading uncertainty about ±0.01 mA). Sources: C-001, C-002, C-005.

### B-01: Switching to the "normal branch" at ∼3.7 mA, return at ∼1.3 mA

**Claim (verbatim).** "The TES switches from the superconducting to the normal branch at Ibias,DC ∼ 3.7 mA as the bias current increases and returns to the superconducting state at Ibias,DC ∼ 1.3 mA as it decreases." (p2)

**Internal evidence.** The switching currents match Fig. 1b: the up-sweep jumps at about 3.7 mA, the down-sweep drops at about 1.3 mA. "Normal branch" does not match the paper's own numbers. With Rs = 180 µΩ and R = Rs(Ibias/ITES − 1), the curve just above the jump at 3.75 mA has ITES ≈ 0.20–0.25 mA, so R ≈ 2.5–3.2 mΩ, 28–36 % of Rn = 8.9 mΩ. Even at the end of the sweep, 7.0 mA, ITES ≈ 0.25 mA gives R ≈ 4.8 mΩ (54 %Rn). On the normal branch ITES would be Ibias·Rs/(Rs + Rn) = 7.0 × 180/9080 ≈ 0.14 mA. The paper's own 45 %Rn label at 5.0 mA (B-03) confirms that the upper branch is inside the transition.

**Literature.** Not needed.

**Alternatives.** "Normal branch" may be used loosely for the resistive branch. If Rn were much smaller than 8.9 mΩ, the label would fit, but then all %Rn labels would change.

**Standard practice.** Consistency between text and figure (P-3). The imaging is not affected.

**Strongest reading.** The device switches from the superconducting branch to a resistive state inside the transition (about 30 %Rn) at ∼3.7 mA and returns to zero resistance at ∼1.3 mA. Within the plotted range it never reaches the normal state.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1b; p2 col 2 (Rs, Rn)
- **Would settle it:** an ITES–Ibias curve extended until ITES/Ibias reaches Rs/(Rs + Rn), or a statement of how Rn was measured.

### B-02: Hysteresis caused by the SiNx membrane

**Claim (verbatim).** "This large hysteresis arises primarily from the thermal decoupling of the device from the bath by the SiNx membrane." (p2)

**Internal evidence.** No comparison device is shown. The size of the hysteresis follows from the self-heating picture: once resistive, the device dissipates I²R (about 0.1–0.2 nW on the upper branch, F-05) into a weak thermal link and stays hot until the bias drops well below the switching current.

**Literature.** C-006, on membrane-isolated AlMn TESs measured the same way, describes switching "after reaching the temperature-dependent critical current Ic" on the up-sweep and the downward sweep "similar to typical TES voltage-biased operation", consistent with self-heating hysteresis.

**Alternatives.** Hysteresis from phase-slip or hot-spot physics within the film can contribute; "primarily" is a judgement.

**Standard practice.** A routine interpretation, consistent with how voltage-biased TESs behave.

**Strongest reading.** As written, as an interpretation consistent with standard TES behaviour; not tested directly.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b; C-006

### B-03: Bias points at ∼5, 13 and 45 %Rn

**Check.** Recomputed from Fig. 1b with R = Rs(Ibias/ITES − 1), Rs = 180 µΩ, Rn = 8.9 mΩ: at 1.45 mA, ITES ≈ 0.40 mA → 5 %; at 1.95–2.05 mA, ITES ≈ 0.28–0.29 mA → 12–13 %; at 5.0 mA, ITES ≈ 0.22 mA → 44 %. The labels agree with the figure. How Rn was determined is not stated (Q-1), and no uncertainties are given (P-17). The labels are therefore internally consistent but rest on an Rn the paper does not show. Fig. S7's caption gives different labels for the same currents (10, 7, 5, 0 %Rn; Q-8), which looks like a captioning error.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-04: Superconducting throughout at 0 %Rn

**Check.** Figs. 2a and S3a show strong, nearly uniform DR over the whole bilayer, including the banks, consistent with C-005's low-temperature images of the same design.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-05: DR concentrated near the Mo leads in the transition

**Check.** Figs. 2b–d and S3b–d show DR in the Mo leads at all bias points and in bilayer lobes next to the upper and lower leads, shrinking as %Rn rises. Seen directly in the data.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-06: At 45 %Rn, DR near the leads exceeds the bare-Mo-lead DR

**Claim (verbatim).** "At 45%Rn, the current largely suppresses the DR except near the upper and lower leads, where it remains enhanced relative to the DR of the Mo leads alone (see 211 mK image in Fig. S9)." (p2)

**Internal evidence.** On the linear scale (Fig. S3d), the bilayer bands along the upper and lower leads at 45 %Rn reach δM ≈ −100 Φ0/A and are wider than the leads. In Fig. S9a (211.9 mK, bilayer normal) only the Mo leads respond, at about −60 Φ0/A on a similar linear scale. The comparison holds. The reference image was taken with a 1 mA AC bias, but at 211.9 mK almost all of it flows through the shunt (TES fraction ≈ Rs/(Rs + Rn) ≈ 2 %, about 20 µA), so the Mo leads in the reference carry little current.

**Literature.** C-005 reports the same enhancement at low temperature: "the DR of the MoAu bilayer at low temperature… is stronger than that of the bare Mo leads".

**Alternatives.** Different scan heights between the two images would change δM magnitudes; heights are not stated. The difference here (wider and deeper bands) is larger than a modest height change would explain. The attribution "the current largely suppresses" is judged under F-05.

**Standard practice.** A same-scale comparison image is provided, which is the needed control (P-7).

**Strongest reading.** The DR observation as written. Whether the suppression elsewhere is due to "the current" is assessed in F-05.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. S3d, S9a, 2d; C-005

### B-07: Structure reflects competing direct and inverse proximity effects

**Claim (verbatim).** "This spatial structure reflects the competing direct proximity effect from the superconducting Mo leads and the inverse proximity effect from the Au banks, studied in detail in26." (p2)

**Internal evidence.** The hourglass-shaped DR (Fig. 2b–c), strongest near the leads and suppressed along the Au-banked edges, has the pattern C-005 reports in the temperature-dependent DR of the same design.

**Literature.** C-005 shows the same hourglass contours versus temperature at zero bias and reproduces them with Ginzburg–Landau modelling including leads and banks. C-001 and C-002 established longitudinal (lead) and lateral inverse (Au-structure) proximity effects in Mo/Au TESs.

**Alternatives.** Under bias, a current-density pattern (current crowding at edges) and local Joule heating also shape where superconductivity survives. The edges carry the most current at low bias (C-03), so edge suppression could partly come from current crowding. The paper does not separate these contributions. The pattern's match to the zero-bias temperature series (C-005) argues that proximity is the main factor.

**Standard practice.** Supported by an independent, opened source on the same device design; separating proximity from current crowding would need a model including both.

**Strongest reading.** As written. Current crowding may add to the edge suppression.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b–d; C-005; C-002

### B-08: Apparent continuous superconducting path with finite resistance at 5 %Rn

**Check.** Fig. 2b (log scale) shows DR connecting the upper and lower lobes through the hourglass waist, and Fig. 1b gives about 5 %Rn at this bias (B-03). The claim is hedged ("suggests") and the paper names the resolution limit. The observation stands as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### B-09: Dissipation from flux flow or a sub-resolution normal region

**Claim (verbatim).** See registry. (p3; repeated p5)

**Internal evidence.** Offered as two possibilities, explicitly unresolved ("requires further investigation").

**Literature.** Refs. 32–35 are vortex and phase-slip mechanisms; records checked (Phase 1), not opened. C-001 frames TESs as weak links, where phase-slip dissipation is the natural mechanism.

**Alternatives.** A third possibility the paper does not list is that the DR measurement itself, by its own field (A-02), locally changes the state. Also, a weak but non-zero DR on the log scale does not prove superconducting continuity at the current density carried there.

**Standard practice.** Presenting open possibilities is appropriate; no verdict-relevant control is missing.

**Strongest reading.** As written: two possibilities, neither tested.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p3, p5; C-001

## Group B summary

- Verdicts: 8 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03, B-05, B-06, B-08
- Registry changes made in this phase: none
