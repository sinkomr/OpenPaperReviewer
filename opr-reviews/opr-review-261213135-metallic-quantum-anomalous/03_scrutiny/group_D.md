# Group D: Multiterminal transport

Passages re-read: Sec. IV pp. 5–6, Eqs. (10)–(14), Figs. 3, 4 (viewed at 300 dpi), App. B (Fig. 5), App. D (Fig. 7). The transport calculations were not re-run by the reviewer (05_methods.md).

### D-01: ΔT removes the reciprocal background and counts net chiral channels

**Claim (verbatim).** "We measure the hinge chirality through the adjacent-lead transmission asymmetry [36] ∆T = TI→II − TII→I , (12) which removes the reciprocal metallic background and counts the net chiral channels." (Sec. IV, p. 5)

**Internal evidence.** For a sector that is reciprocal, TI→II = TII→I, so it drops out of ΔT; a chiral channel running from lead I to lead II contributes +1. The device as a whole breaks T (top mass), so exact reciprocity of the bottom sector is not guaranteed; the control configurations in Fig. 3(b) — (+m, −m) giving 0 and (−m, 0) giving −1 — show that in practice ΔT tracks the net chirality.

**Literature.** The abstract of [36] confirms that ΔT was used there as a quantized chirality measure [C-006]; the derivation could not be read.

**Alternatives.** A non-reciprocal contribution from the metallic bottom induced by its coupling to the T-broken top: would shift ΔT from integers; the plateaus are flat at integer values (Fig. 3(b)).

**Standard practice.** Adequate as a model diagnostic.

**Strongest reading.** As written, for this device.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (12), Fig. 3(b); C-006

### D-02: ΔT = 1 throughout the gap for (+m, 0)

**Claim (verbatim).** "Figure 3(b) shows that, for the single-surface time-reversal-breaking configuration (+m, 0), ∆T (E) is quantized to unity throughout the gap. The result identifies one chiral hinge channel superimposed on reciprocal metallic transmission." (Sec. IV, p. 5)

**Internal evidence.** Fig. 3(b): 12 red points at ΔT = 1.0 from E ≈ −0.48 to +0.48, i.e. across the top-surface gap (|E| ≲ 0.5), with deviations only outside it. "The gap" here is the top-facet gap, which extends beyond the common gap (|E| ≲ 0.1) to which Eq. (9) is restricted (Q-7). The paper does not explain the plateau in the side-metal window, but the claim as written is an observation and the figure shows it. Thickness robustness: Fig. 5(a).

**Literature.** As D-01.

**Alternatives.** A plateau produced by reciprocal transport alone is impossible (ΔT = 0 for reciprocal transport). Accidental near-unity values would not be flat over 12 energies.

**Standard practice.** Controls with opposite sign and with both surfaces gapped are shown (P-5). Numerical deviations from 1 are not stated (P-3); visually below 0.01.

**Strongest reading.** As written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b), Fig. 5(a)

### D-03: ΔT = 2, 1, 0, −1 match the net surface Chern contribution

**Check.** Fig. 3(b) shows the four plateaus. The reviewer's independent Kubo totals for the same four (mtop, mbottom) configurations are 2, 1, 0, −1 (group B table), matching the net surface-Chern numbers.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: σxy approaches e²/h with increasing Γφ

**Claim (verbatim).** "Figure 4(b) shows σxy for six Fermi energies within the top-surface gap. At weak dephasing, the curves depend strongly on energy and deviate substantially from e2 /h, especially at higher energies. As Γϕ increases, all six curves approach e2 /h." (Sec. IV, p. 6)

**Internal evidence.** Fig. 4(b): at Γφ = 0.02 σxy ranges from ≈ 1.3 (E = 0.01) to > 12.5 (E = 0.30); by Γφ ≈ 0.6–1.0 all curves lie close to the dashed line at 1, within roughly 0.1 by eye. No numerical value at the largest Γφ is given (P-3). Fig. 5(b) gives σxy ≈ 1.0 at EF = 0.2, Γφ = 0.8 for five thicknesses. The values depend on the conversion through Weff = Ly + 2(Lz − 1) − 1 (P-26). With σxx ~ σxy ~ 1 e²/h, a 20 % change in Weff would move σxy by roughly 15 % (reviewer's arithmetic with Eq. (13)); the paper does not test this.

**Literature.** The procedure, including this Weff, is that of [C-003], which showed σxy → td with corrections that vanish as the width grows, in a geometry whose side surfaces are gapless; here the sides are gapped for |E| ≲ 0.1. The criterion is that of [C-005].

**Alternatives.** (i) An artefact of the Weff choice: not excluded by a test, but the established procedure [C-003] supports this convention. (ii) A result specific to strong dephasing: the claim is stated only as the large-Γφ trend.

**Standard practice.** Sensitivity to Weff and the deviation from 1 would normally be shown (P-4, P-26); these are useful additions, not conditions for the trend claimed.

**Strongest reading.** As written: in this model and protocol, σxy tends to ≈ e²/h at Γφ ≈ 1 for all six energies.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), Fig. 5(b), Eq. (13); C-003; C-005

### D-05: σxx remains finite

**Check.** Fig. 4(c): σxx at Γφ = 1 is ≈ 0.8–1.4 e²/h for all six energies; high-energy curves fall with Γφ, low-energy curves rise from ≈ 0.25–0.6 and saturate near 0.8–0.9. The description matches the figure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-06: dephasing suppresses the T-symmetric facets' coherent contribution without adding a counter-propagating channel

**Check.** An argument, consistent with the probes being placed only on facets with no T-breaking term and with σxy tending to 1 rather than 0 or 2. The same mechanism is described in [C-005] for a metal with negligible Berry curvature.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: σxy → e²/h with finite σxx identifies the metallic QAH regime

**Claim (verbatim).** "The simultaneous convergence of σxy to e2 /h and persistence of finite σxx identifies the metallic QAH transport regime [20]." (Sec. IV, p. 6)

**Internal evidence.** D-04 and D-05 hold. The metallic sector is intrinsic (gapless bottom QBT, Fig. 1(d), Fig. 2(b)), not only a product of the probes.

**Literature.** The criterion and the interpretation (chiral channels plus a Hall-neutral metal under dephasing) are those of [C-005]; the half-integer analogue is [C-003].

**Alternatives.** (i) Probe-induced conduction: with Γφ up to 1, the probe broadening (Γφ/2) exceeds the side-facet gap (≈ 0.2) and the distance of the lowest energies from the bottom QBT; part of σxx at low E may be probe-assisted (see D-13). This affects the size of σxx, not the presence of an intrinsic metallic sector. (ii) Weff artefact (D-04).

**Standard practice.** A control with the bottom also gapped, (+m, +m), in the six-terminal device under the same probes would show what σxx the probes alone produce; useful, not required for the regime identification as defined in [C-005].

**Strongest reading.** As written, within the dephasing-probe model.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), (c), Fig. 1(d); C-005; C-003

### D-08: thickness robustness

**Check.** Fig. 5(a): ΔT plateaus for Lz = 11, 15, 20 overlap within the gap; Fig. 5(b, c): σxy ≈ 1.0 and σxx ≈ 1.2 flat for Lz = 11–19 at EF = 0.2, Γφ = 0.8. Matches the text. The tested range reaches only about 2.7ξ (Lz = 20), as the text acknowledges (P-27).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-09: probe-density robustness of σxy

**Check.** Fig. 5(d): the three bottom-probe spacings at EF = 0.30 and the bottom-only case at EF = 0.05 all reach σxy ≈ 1 at Γφ ≳ 0.6, from different weak-dephasing values; the needed Γφ differs between spacings as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-10: detuning robustness

**Check.** Fig. 7(a, b): for δV = ±0.05, ±0.10 at EF = 0.05 and 0.30, σxy at Γφ = 1 is ≈ 1 and close to the δV = 0 curves.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-11: disorder robustness of σxy

**Check.** Fig. 7(c, d): means over 10 realizations with sample standard deviations; at Γφ = 1 all four W values are ≈ 1 with small error bars, matching the text. Number of realizations stated (P-15).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-12: σxx remains finite in the robustness tests

**Claim (verbatim).** "At the strongest dephasing studied, σxy is nearly unchanged from the corresponding zero-detuning value and remains close to e2 /h, while σxx remains finite." (App. D, p. 10)

**Internal evidence.** Figs. 5(d) and 7(a)–(d) plot σxy only. The statement that σxx remains finite is made three times (probe density, detuning, disorder) without a figure or number. It is plausible from Fig. 4(c), but not shown for these configurations.

**Literature.** Not applicable.

**Alternatives.** None needed; the issue is missing evidence.

**Standard practice.** P-13: a figure should show what the text says.

**Strongest reading.** σxy robustness is shown (D-09–D-11); the σxx part is asserted.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 5(d), 7 (σxy only)
- **Would settle it:** σxx versus Γφ for the probe-density, detuning and disorder runs.

### D-13: finite σxx set by the metallic carrier density

**Claim (verbatim).** "with an energy-dependent finite σxx set by the metallic carrier density." (Sec. IV, p. 6)

**Internal evidence.** For E = 0.15–0.30, σxx is ordered by energy and falls with Γφ (Fig. 4(c)), as for a metal whose ballistic conductance is reduced by dephasing; this fits carrier-density control. For E = 0.01 and 0.05, σxx instead rises with Γφ (from ≈ 0.25 and 0.6) and saturates near 0.8–0.9, close to the high-energy values at Γφ = 1. At these energies the bottom carrier density is small (the bottom QBT lies near E ≈ 0; the reviewer's calculation places it at −0.015), and the probe broadening Γφ/2 up to 0.5 is many times EF − EQBT. A rise of σxx with dephasing at low density is what probe-assisted conduction would give.

**Literature.** In [C-005] and [C-003] σxx likewise depends on Γ; neither separates probe-induced from intrinsic conduction.

**Alternatives.** Probe-induced conduction through broadened states on the bottom and on the gapped side facets: not excluded at low E.

**Standard practice.** P-6, P-25: a control without intrinsic carriers under the same probes.

**Strongest reading.** At E ≳ 0.15 σxx behaves as an intrinsic metallic conductivity controlled by carrier density; at E ≤ 0.05 its size at Γφ ~ 1 is not shown to be set by carrier density rather than by the probes.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c), Fig. 1(d)
- **Would settle it:** the six-terminal σxx under the same probes for (+m, +m), where the bottom is gapped and any remaining σxx is probe-induced.

## Group D summary

- Verdicts: 11 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-05, D-07
- Registry changes made in this phase: the "σxx remains finite" parts of D-09 and D-11 were split off into the new claim D-12; D-13 was added (σxx attributed to carrier density, a sentence the abstract's coverage depends on).
