# Group D: Vortex bound states

### D-01: Dispersive X-shaped branch

**Check.** Fig. 3B shows two branches that move apart in energy with distance, 10–20 nm from the centre. Fig. 3F plots the fitted peak positions, which move from about ±1 meV to about ±1.8 meV over 10 nm in a roughly linear way, with error bars. The observation is direct in one linecut. A second direction (Figs. 3D–E) shows similar structure.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-02: BdG parameters place the X branch in Bi2Te3

**Claim (verbatim).** "The extracted parameters ( 𝑘𝐹 ~0.3 nm-1, 𝐸𝐹 ~300 meV) are consistent with previous Angle-resolved photoemission spectroscopy (ARPES) results and our QPI pattern on 1QL-Bi2Te3(48) (Fig. S10), suggesting that the dispersing high energy states originate from the vortex in the superconducting Bi2Te3 layer." (p. 6)

**Internal evidence.** The BdG fit (Fig. S8A) and the QPI comparison (Fig. S10) were not supplied. One internal check is possible. kF = 0.3 nm⁻¹ = 0.03 Å⁻¹ and EF = 300 meV imply ħvF = EF/kF = 10 eV·Å (vF ≈ 1.5×10⁶ m/s). For a parabolic band they imply m* ≈ 0.011 me. Both are unusual for Bi2Te3: from recall, not verified in this run, the surface Dirac velocity is a few eV·Å. The numbers may contain a unit slip (0.3 Å⁻¹ would give ħvF ≈ 1 eV·Å). Fig. 3H–I use EF = 20 meV, which is not reconciled with 300 meV. The text also explains the dispersion by "the large EF of the Dirac surface states" (p. 6), while p. 8 states that 1QL Bi2Te3 has no gapless Dirac surface states (E-03).

**Literature.** Ref. 48 is the ARPES comparison. Its abstract says the Dirac surface state "develops at a thickness of two quintuple layers" [C-006], so 1QL should not have one.

**Alternatives.** A dispersive, NbSe2-like branch only needs a small Δ/EF. It does not show which layer the states belong to. The interfacial superconducting layer could host it whichever layer the band comes from.

**Standard practice.** P-4, P-13, P-41.

**Strongest reading.** A small-Δ/EF branch exists (D-01). The assignment to the Bi2Te3 layer rests on a fit that was not supplied and on parameters that are internally questionable.

- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, Figs. S8A and S10 not supplied; p. 8; C-006
- **Would settle it:** The BdG fit with its parameters, units and uncertainties, compared with a measured band of 1QL Bi2Te3 on FeTe.

### D-03: Level spacing ~0.03 meV versus resolution ~0.37 meV

**Claim (verbatim).** "The corresponding level spacing (~0.03 meV) is far below the instrumental energy resolution (~0.37 meV at 0.4 K), consistent with the observed quasi-continuous X-shaped dispersion." (p. 6)

**Internal evidence.** Δ²/EF = (2.92 meV)²/300 meV = 0.028 meV. With the inner gap, (1.85)²/300 = 0.011 meV. Either value is far below 0.37 meV. The paper does not say how the 0.37 meV resolution was determined. 3.5 kBT at 0.4 K is 0.12 meV, so 0.37 meV implies a higher effective temperature or a larger modulation broadening, which is plausible.

**Literature.** Not needed.

**Alternatives.** None that changes the conclusion. The spacing is at least ten times below any plausible resolution.

**Standard practice.** P-23, P-28: the resolution should be determined, for example from a fit to a known superconducting gap.

**Strongest reading.** Given EF ~300 meV, the spacing is unresolvable, as stated. The EF itself is judged in D-02.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6

### D-04: ZBCP width ~0.5 meV, amplitude about twice the outside-gap conductance

**Claim (verbatim).** "the second set manifests as a pronounced zero bias conductance peak (ZBCP) with a full width at half maximum of about 0.5 meV and an amplitude approximately twice that of the conductance outside the gap region (Fig. 2I)." (p. 7)

**Internal evidence.** Reading Fig. 2I (black curve): the ZBCP peaks at about 1.1–1.15 arb. units. The conductance at −10 mV is about 0.67 and at +10 mV about 0.80, giving ratios of about 1.4–1.7, not about 2. The width at half height above the in-gap background is roughly 0.5–0.6 meV, consistent with the text. That width is close to the stated 0.37 meV resolution, so the peak is near resolution-limited.

**Alternatives.** Normalisation at a 10 mV setpoint sets the outside-gap level, so the ratio depends on the setpoint.

**Standard practice.** P-3, P-5, P-28.

**Strongest reading.** A ZBCP with FWHM ~0.5 meV is present at the vortex centre. Its height is about 1.4–1.7 times the conductance at ±10 mV.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2I
- **Would settle it:** The numerical peak height, the normalisation used, and the reference bias defining "outside the gap".

### D-05: Two pairs of side peaks with spacing about 0.7 meV

**Claim (verbatim).** "Besides the ZBCP, two pairs of low-energy symmetric peaks appear near the zero energy, with an energy spacing of about 0.7 meV, suggestive of integer quantized CdGM states(50, 51)." (p. 7)

**Internal evidence.** Two pairs of side peaks are visible in Figs. 3C and 3E and are plotted in Fig. 3G. The spacing quoted, about 0.7 meV, does not match the values extracted a few lines later: L1 = 0.79 meV, L-1 = −0.93 meV, L2 − L1 = 1.17 meV and L-1 − L-2 = 1.17 meV. The smallest of these spacings is 0.79 meV; the larger ones are about 1.2 meV.

**Literature.** Ref. 51 gives the integer criterion [C-001]. Ref. 50, also cited for "integer quantized CdGM states", reports half-odd-integer levels (ratio 1:2.7:4.2, identified with 1:3:5) and no peak at zero bias in Fe(Te,Se) [C-009], so it supports discrete quantum-limit states but not integer quantization. The criterion is applied in D-07.

**Alternatives.** None for the observation of side peaks.

**Standard practice.** P-3.

**Strongest reading.** Two pairs of side peaks exist. Their spacing is about 0.8–1.2 meV, not about 0.7 meV.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7, the two passages
- **Would settle it:** One consistent statement of the spacing, with the fit values.

### D-06: Side peaks fade by ~10 nm; ZBCP unsplit

**Check.** Figs. 3B–E show the zero-bias feature staying at zero energy across the core in both directions, without the splitting that NbSe2-type vortices show. The side peaks weaken away from the centre. The observation is direct in the two linecuts shown, from one vortex.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-07: Five levels following an integer sequence

**Claim (verbatim).** "we extract five discrete states at −2.1 ± 0.13 meV (L-2), −0.93 ± 0.14 meV (L-1), 0.003 ± 0.11 meV (L0), 0.79 ± 0.17 meV (L1), and 1.96 ± 0.22 meV (L2) from the spectra by multi-peak fitting, which approximately follow an integer quantized sequence (Fig. 3G)." (p. 7)

**Internal evidence.** Ratios computed from the quoted values: L2/L1 = 1.96/0.79 = 2.48 ± 0.60, and |L-2/L-1| = 2.1/0.93 = 2.26 ± 0.37. The inverse-variance mean is 2.32 ± 0.32. An integer sequence (0:1:2) predicts 2, which is 1.0σ away. The half-odd alternative, in which the "L0" peak is an unresolved ±½δ pair and L±1, L±2 are ±3/2δ and ±5/2δ, predicts 5/3 = 1.67, 2.0σ away. The data favour the integer sequence, but only mildly. The particle-hole asymmetry (0.79 against 0.93 meV) is within the errors. Reading Fig. 3G: the L-2 markers lie at roughly −2.3 to −2.5 meV, on the left edge of the axis (−2.5 meV), and the dashed L-2 guide sits near −2.4 meV. That does not match −2.1 meV. Points may also be cut off by the axis limit. With L-2 ≈ −2.4 meV the negative-side ratio becomes about 2.6. The paper does not say how the ± values were obtained (P-45). It does not say whether the fit was convolved with the resolution, although ±0.3–0.5 meV features are close to the 0.37 meV resolution (P-46). Only one vortex is analysed.

**Literature.** Kong et al. [C-001] base the integer criterion on histograms over seven vortices that show a ZBCP, and contrast them with trivial vortices showing 0.5:1.5:2.5. The paper applies the criterion to one vortex without a trivial-vortex comparison. The spacing implied by Fig. 3H's parameters, Δ²/EF = 4.4²/20 = 0.97 meV, matches L±1. But Δ = 4.4 meV is the dip energy in B-02, not a coherence peak. Ref. 56 reports Δ ≈ 4.4 meV for stoichiometric FeTe [C-004].

**Alternatives.** A half-odd sequence with an unresolved lowest pair is disfavoured at about 2σ in one vortex. It is not excluded.

**Standard practice.** AH-1, P-18, P-20, P-43, P-45, P-46.

**Strongest reading.** Five discrete, non-dispersing levels are resolved in one vortex. Their ratios favour integer over half-odd spacing at about the 2σ level, and the plotted L-2 value disagrees with the quoted one.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7 values; Fig. 3G; C-001
- **Would settle it:** Level ratios with fitted uncertainties from several vortices, compared with vortices without a ZBCP, as in Kong et al.

### D-08: "Compelling spectroscopic evidence" for MZMs

**Claim (verbatim).** "These observations provide compelling spectroscopic evidence for the presence of Majorana zero modes." (p. 7; Abs-2, Abs-4)

**Internal evidence.** The evidence is one vortex with:

- a ZBCP of width ~0.5 meV, close to the 0.37 meV resolution (D-04);
- no splitting of the ZBCP over ~10 nm (D-06);
- side levels whose ratios favour integer spacing at about 2σ (D-07).

Nothing in the main text shows how the ZBCP depends on temperature, field, tip height or setpoint. No other vortex has spectra. The paper states that the measured region is defect-free, but shows no topography of the vortex area.

**Literature.** The established STM case for vortex MZMs in iron-based superconductors adds tests beyond the peak:

- integer level ratios across many vortices, contrasted with trivial ones [C-001];
- the fraction of vortices with a ZBCP at each field (about 80% at 1 T and 40% at 3 T in Fe(Se,Te)) [C-007];
- conductance plateaus as a function of tunnel coupling [C-008].

None of these tests is reported here. In the closely related 1QL Bi2Te3/FeTe0.55Se0.45, ref. 42 found a vortex-centre zero-bias peak that splits with distance. It called the 1QL vortex "topologically trivial" [C-002].

**Alternatives.**

1. A zero-bias peak from unresolved low-lying CdGM states when Δ/EF is small. In such superconductors the vortex centre shows "a symmetric peak which appears at zero bias" [C-009]. The X branch here has a spacing of about 0.03 meV (D-03). The non-splitting ZBCP over ~10 nm (D-06) argues against this, because in NbSe2-type cores the peak splits away from the centre [C-002]. That argument is qualitative and comes from one vortex.
2. Trivial quantum-limit CdGM states with an unresolved ±½δ pair. These are disfavoured at about 2σ (D-07).
3. Tip or setpoint artefacts. These are not tested (P-25, P-27, AH-3).
4. A defect bound state at a pinned vortex. This is argued away ("defect-free region") but not shown.

**Standard practice.** P-10, P-11, P-31, P-34, AH-1 to AH-4. Statistics over vortices and tunnel-coupling or temperature dependence are what a careful demonstration normally includes. They are needed for "compelling", not optional.

**Strongest reading.** One vortex shows spectroscopic features consistent with a vortex MZM: a non-splitting ZBCP with discrete side levels mildly favouring integer spacing. That is evidence of the kind the field reports, but from one vortex and without the standard discriminating tests, so it is not compelling.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2I, 3B–G; C-001; C-007; C-008; C-009; C-002
- **Would settle it:** Spectra of many vortices with their ZBCP fraction and level ratios, plus the ZBCP followed against tunnel coupling and temperature.

### D-09: ZBCP decay length nearly identical along two directions

**Check.** Figs. 3H–I give ξ = 10.68 nm and 11.32 nm along the white and orange arrows of Fig. 3A, a 6% difference. Two directions were measured. The model is only partly specified: Δ and EF were fixed and only ξ0 was fitted (P-44). With that caveat, the observation that the decay lengths are similar along these two cuts is supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### D-10: Second set has a different microscopic origin

**Claim (verbatim).** "This distinct spatial symmetry, together with the shorter characteristic decay length, indicates that the second set of vortex bound states has a different microscopic origin." (p. 7)

**Internal evidence.** The two sets differ in energy (quasi-continuous versus discrete) and in spatial extent (rays to ~40 nm versus an ~11 nm decay). They are compared along only two directions. In a single vortex, energy-dependent spatial structure is normal. In ref. 42's 1QL vortices, rays split and change with energy [C-002]. So the near-isotropy of the zero-energy state is not by itself evidence of a separate origin.

**Literature.** Refs. 52 and 53 (multiple cores in proximity-coupled layers) were not opened. They are cited as theory and examples, and are not needed for this verdict.

**Alternatives.** A single vortex in a two-gap interfacial superconductor, with bound states from two bands of the same layer, or from one band at different energies, would also give two sets with different spatial scales. Nothing shown separates "different band" from "different layer".

**Standard practice.** P-9.

**Strongest reading.** The vortex has two families of bound states with different energy spectra and spatial extents. A different microscopic origin is possible but not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3A–I; C-002
- **Would settle it:** Zero-energy and finite-energy maps of the same vortex over full angles, compared with a single-layer two-band model.

### D-11: Refs. 34 and 35 cited for "consistent with MZMs"

**Claim (verbatim).** "These spectroscopic signatures are consistent with Majorana zero modes(34, 35)." (p. 3)

**Internal evidence.** Citation only.

**Literature.** Ref. 35 (opened, full text) studies "quantum-limit aspects of the single vortex in s-wave superconductors" and does not mention Majorana modes [C-005]. Ref. 34 (1964) is the original CdGM paper. It was not opened [C-012], and it predates the MZM concept in superconductors. These references support the CdGM part of the sentence that precedes them, not the MZM statement.

**Alternatives.** Not applicable.

**Strongest reading.** The cited works support quantum-limit CdGM states, not consistency with MZMs. Refs. 50 and 51 would be the appropriate citations.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005
- **Would settle it:** Citing a source that tests MZM signatures in vortices, for example ref. 51.

## Group D summary

- Verdicts: 4 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02, D-08, D-10 (E-01, E-02, F-01, F-03)
- Registry changes made in this phase: none
