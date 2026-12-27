# Group E: Temperature and current dependence and mechanism

Re-read before this group: Results pp. 8–9, Eq. (1), Eq. (2), Fig. 4 (viewed at 300 dpi for panels c–d).

### E-01: R2ω peaks near 12 K and vanishes above Tc

**Check.** Fig. 4(b) shows peak |R2ω| rising from ~15 mΩ at 10 K to ~68 mΩ at 12 K and dropping to ~5 mΩ at 12.5–12.7 K; Fig. 4(a) traces agree. Shown as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: γ enhancement near the transition reflects superconducting fluctuations

**Claim (verbatim).** "The pronounced enhancement of γ near the superconducting transition highlights the critical role of superconducting fluctuations in amplifying the nonreciprocal response." (Results, p. 9)

**Internal evidence.** In Fig. 4(b) γ peaks at ~11.6 K (T/Tc ≈ 0.93), where Rω is a small fraction of RN, and drops to near zero by 12.3–12.5 K, i.e. at and above Tc. Fig. 4(e) shows the same: γ is largest in the region the figure itself labels "Vortex motion" and falls through the region labelled "Paraconductivity". γ = 2R2ω/(R0BI) is a ratio, so it grows wherever Rω is small, which also favours the low-temperature tail.

**Literature.** In the theory and experiments the paper builds on, fluctuation (paraconductivity) enhancement is a feature of the fluctuation region around and above Tc, with a crossover to a vortex origin below it [C-002, C-003, abstracts].

**Alternatives.** Vortex-flow ratchet (or any vortex-borne signal, including a Nernst-type thermal one) peaking in the flux-flow tail produces the same γ maximum without any fluctuation contribution.

**Standard practice.** Attributing a γ enhancement to fluctuations normally rests on its behaviour above Tc and a comparison with the fluctuation-theory form (P-51).

**Strongest reading.** γ is largest in the resistive tail just below Tc; the data do not single out superconducting fluctuations as the cause.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b, e); C-002; C-003
- **Would settle it:** γ(T) at several fields compared quantitatively with the paraconductivity prediction above Tc.

### E-03: R2ω linear below 100 µA, saturating and then decreasing

**Claim (verbatim).** "In the low-current regime (<100 μA), R2ω scales approximately linearly with current. At higher currents, the response saturates and eventually decreases, which can be attributed to the weakening of vortex pinning [41,42]." (Results, p. 9)

**Internal evidence.** Fig. 4(d): |R2ω| = 9, ~11.5 and ~14.3 mΩ at 50, 70 and 100 µA; then ~14.8, ~14.8, ~15.6 and ~14.9 mΩ at 120–250 µA. Doubling the current from 50 to 100 µA raises R2ω by 1.6×, so it is not proportional to I in this range, though it rises monotonically. Saturation above ~120 µA is shown; "eventually decreases" rests on the single last point, within the scatter of the preceding ones. The pinning interpretation is offered with citations not opened in this run.

**Alternatives.** Saturation can also come from heating at high current or from the peak field moving (Fig. 4c), which the analysis does not separate.

**Standard practice.** The bilinear regime is normally shown by V2ω ∝ I² from small currents (P-26); Fig. 1(g) does this only up to 47 µA, at a magnitude inconsistent with Fig. 4 (C-01).

**Strongest reading.** R2ω rises sublinearly from 50 to ~120 µA and then saturates; the decrease and its cause are not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c, d)
- **Would settle it:** R2ω(I) from ~5 µA to 250 µA in one data set, with heating checked by sweeping frequency.

### E-04: γ versus current (Fig. 4d)

**Claim (verbatim).** "(d) Extracted peak values of |R2ω| (Peak1) and the corresponding γ as a function of current amplitude." (Fig. 4 caption, p. 10)

**Internal evidence.** Eq. (1) gives γ = 2R2ω/(R0BI0). From Fig. 4(d), R2ω/I falls from 9 mΩ/50 µA = 180 Ω/A to 15 mΩ/250 µA = 60 Ω/A, a factor of 3. In Fig. 4(c), Rω at a given field rises with current (e.g. ~1.0 Ω to ~2 Ω at −3 T), and the Peak1 field moves from about −3 T to −4 T. Whichever resistance is taken as R0 (Rω at the peak field, the zero-field value, which also rises, or a constant RN), γ must therefore fall by more than a factor of 3 between 50 and 250 µA. The plotted γ falls only from ~20.5 to ~15.8 T⁻¹A⁻¹ (×0.77). Recomputed in absolute terms at 50 µA with Rω ≈ 1 Ω and |B| ≈ 3 T: γ ≈ 2 × 0.009 / (1 × 3 × 5×10⁻⁵) ≈ 120 T⁻¹A⁻¹, not 20. The paper states neither R0 nor whether I0 is an amplitude or rms value (P-30, P-50); the authors' earlier work uses a 1/√2 prefactor in place of 1/2 [C-004], but a constant prefactor cannot change the ratio.

**Alternatives.** A definition of R0 that decreases with current would reconcile the trend; none is stated, and none of the natural ones does.

**Standard practice.** Derived quantities should be recomputable from the values shown (P-4).

**Strongest reading.** The plotted γ(I) is not consistent with Eq. (1) applied to the R2ω, Rω, B and I shown in Fig. 4(c, d).

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (1) p. 4; Fig. 4(c, d)
- **Would settle it:** the exact formula, R0 and current definition used for every γ in the paper, with one worked example.

### E-05: R2ω follows Rω, peak at 12.15 K, vortex ratchet contribution

**Claim (verbatim).** "In this regime, R2ω follows the evolution of Rω and reaches a maximum near 12.15 K, suggesting a substantial contribution from vortex ratchet motion." (Results, p. 9)

**Internal evidence.** Fig. 4(e) (1.5 T, 50 µA) shows R2ω rising with Rω in the flux-flow part of the transition and peaking near T/Tc ≈ 0.97, then collapsing as Rω approaches RN. That the signal lives where vortices move is shown. A ratchet, as opposed to another vortex-borne second harmonic, is not distinguished.

**Literature.** A vortex origin of the nonreciprocal signal below Tc is the established reading in polar superconductors [C-003, abstract].

**Alternatives.** Vortex Nernst voltage from a current-induced temperature gradient (odd in B, ∝ I², largest in the flux-flow regime); asymmetric edge barriers [C-006]. Not excluded.

**Standard practice.** Frequency and phase of V2ω, and dependence on current density, would separate a ratchet from thermal signals (P-29, P-48).

**Strongest reading.** The nonreciprocal signal is vortex-related, concentrated in the flux-flow regime below Tc.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e); C-003; C-006
- **Would settle it:** frequency-independence and in-phase character of V2ω across the transition.

### E-06: Kinked feature indicates paraconductivity

**Claim (verbatim).** "Notably, a kinked feature appears slightly below Tc, where superconducting amplitude fluctuation is most pronounced, suggesting an additional contribution from paraconductivity [8]." (Results, p. 9)

**Internal evidence.** Fig. 4(e) shows a shoulder in γ near T/Tc ≈ 0.95–0.97 as Rω rises steeply. It is shown at one field and current only; its position, size and field dependence are not analysed.

**Literature.** In gated SrTiO3, "kink and sharp peak structures" near Tc were read as the crossover from paraconductivity to vortex origin [C-003, abstract], so the analogy is reasonable. [8] was not opened.

**Alternatives.** Because γ divides R2ω by Rω, a shoulder can appear wherever R2ω and Rω peak at slightly different temperatures, with no second mechanism.

**Standard practice.** A second mechanism is normally identified by a distinct field or current scaling (P-51).

**Strongest reading.** γ(T) has a shoulder just below Tc, resembling the crossover feature in the literature; a paraconductivity contribution is a suggestion, not a finding.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e); C-003
- **Would settle it:** the shoulder tracked versus field and current, with its scaling compared with paraconductivity theory.

### E-07: Eq. (2) fit separates paraconductivity from vortex rectification

**Claim (verbatim).** "The deviation between the fitted curve and the experimental data below 12.4 K is attributed to the additional contribution from vortex rectification." (Results, p. 9)

**Internal evidence.** Eq. (2), γ = γs(1 − R/RN)², with R(T) measured, leaves only γs free. Any such form goes to zero as R → RN, so agreement above 12.4 K, where γ is already near zero, is close to automatic. The text calls γs "the saturation value of γ at T = 12 K", but the fitted γs in Fig. 4(f) is ~48 T⁻¹A⁻¹ while the measured γ at 12 K is ~80, so γs is evidently fitted. Fit window, residuals and uncertainties are not given (P-35 to P-37). The data deviate from the fit everywhere below 12.4 K, so the "paraconductivity" share is whatever the chosen window leaves.

**Literature.** The form is taken from [39]; its abstract describes a crossover from paraconductivity to vortex origin [C-003], but the full text, and hence the form and its regime of validity, could not be reached.

**Alternatives.** A single vortex mechanism whose γ falls as the vortex lattice melts and R → RN would fit the same tail.

**Standard practice.** A decomposition into two mechanisms needs a model with independent predictions (field or current scaling) and a robustness check of the fit window (P-36, P-51).

**Strongest reading.** Above ~12.4 K, γ(T) falls as (1 − R/RN)² with one fitted amplitude; this does not separate two mechanisms.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eq. (2) p. 9; Fig. 4(f); C-003
- **Would settle it:** a fit at several fields in which γs and its field dependence are compared with paraconductivity theory, with the fit window varied.

### E-08: Combined vortex dynamics and paraconductivity

**Claim (verbatim).** "These results indicate that the observed nonreciprocal response in the kink boundary FTS nanosheet arises from the combined effects of vortex dynamics and superconducting fluctuation-induced paraconductivity." (Results, p. 9; Conclusions, p. 10)

**Internal evidence.** The vortex part is supported in the sense of E-05: the signal is confined to the flux-flow part of the transition (Fig. 4a, b, e). The paraconductivity part rests on E-02 (γ peak, which lies in the vortex regime), E-06 (a shoulder at one field) and E-07 (a one-parameter fit to the tail). None of these isolates a fluctuation contribution; R2ω and γ are near zero above Tc (E-01), where paraconductivity should be most visible.

**Literature.** The two-mechanism picture follows [C-002, C-003]; in those works the fluctuation enhancement is identified around and above Tc, which is where this paper's signal is absent.

**Alternatives.** A purely vortex-borne mechanism (ratchet, edge-barrier or thermal) explains all of Fig. 4.

**Standard practice.** As E-07.

**Strongest reading.** The nonreciprocal response is vortex-related and concentrated just below Tc; an additional paraconductivity contribution is not demonstrated.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a, b, e, f); C-002; C-003
- **Would settle it:** measurements of R2ω above Tc with enough sensitivity to compare with paraconductivity theory, at several fields.

## Group E summary

- Verdicts: 1 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-08
- Registry changes made in this phase: none
