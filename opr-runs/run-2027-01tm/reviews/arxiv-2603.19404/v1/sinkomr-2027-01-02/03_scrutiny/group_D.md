# Phase 3: Group D, Superlattice identification and model

### D-01: Spontaneous superlattice emerges on cooling

**Claim (verbatim).** "we observe, upon cooling from room temperature, the spontaneous emergence of a superlattice in monolayer TaIrTe4" (pp. 2–3; abstract)

**Internal evidence.** The main text and Extended Data infer the superlattice from a response at nh = −ne, its memory, a new Raman feature B′ and, in Device 2, extra resistance peaks. No diffraction, imaging or STM data are in the material supplied; STM is called preliminary and placed in SI Sections 10–11.

**Literature.** Ref. [7] proposed a density-wave superlattice at ne theoretically and named STM as the tool to detect it [C-003].

**Alternatives.** A lattice or electronic order with a different wavevector, a change of stacking or registry with hBN, or domain reconfiguration would also give history dependence and changed phonons. The symmetric densities ±ne favour a periodic potential but rest on one pair of values.

**Standard practice.** A superlattice claim normally shows the periodicity directly (P-16). The claim needs it; transport cannot give the wavevector. (P-5, P-7, P-16)

**Strongest reading.** A bistable state whose features are consistent with translational symmetry breaking at a density scale of 6.5 ×10^12 cm^-2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2–6; p. 9; C-003
- **Would settle it:** STM, electron or X-ray diffraction of a programmed ON and OFF flake showing superlattice reflections present and absent.
- **Summary:** A history-dependent state with transport and phonon signatures is shown; no supplied measurement detects a new spatial periodicity.

### D-02: Supercell of about 62 nm²

**Claim (verbatim).** "toggling the system between an atomic lattice (unit cell area ∼0.47 nm2 ) and a superlattice (supercell area ∼62 nm2 )." (p. 3; p. 9; abstract)

**Internal evidence.** 62 nm² equals 4/ne for ne = 6.5 ×10^12 cm^-2 (4/6.5×10^12 cm^-2 = 6.15×10^-13 cm²), so the transport part assumes four carriers per supercell, which is not stated. With two it would be 31 nm². The ratio to 0.47 nm² is about 130, which is more than "nearly two orders".

**Literature.** Refs. [7] and [66] propose a 15×1 cell, about 5.6 nm long [C-003, C-002]; its area is 15 × 0.47 ≈ 7 nm², holding about 0.46 carriers at ne (ref. [66] speaks of two electrons per supercell, which we could not reconcile with that area and ne). The paper does not mention or reconcile this.

**Alternatives.** Other cells consistent with the same density under other degeneracies.

**Standard practice.** P-16: period and cell shape from a structural probe. (P-3, P-16)

**Strongest reading.** A density scale of 6.5 ×10^12 cm^-2; no area follows from it without a degeneracy.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-002; C-003
- **Would settle it:** STM topographs and Fourier transforms of the ON state, with the degeneracy per cell stated and the difference from the 15×1 proposal explained.
- **Summary:** The area rests on unsupplied STM and an unstated fourfold filling, and differs about ninefold from the 15×1 cell of refs. [7] and [66].

### D-03: hBN moiré excluded

**Claim (verbatim).** "in such a case, the value of ne (nh ) would be sample-dependent, varying with the rotational alignment angle. In contrast, our devices consistently exhibit nh ≈ −ne" (p. 6)

**Internal evidence.** Arrows in ED Fig. 3e put nh near −6 ×10^12 cm^-2 in Devices 2 and 3, as in Device 1.

**Literature.** None needed.

**Alternatives.** A rectangular monolayer on hexagonal BN is strongly mismatched, which also disfavours a long moiré; the paper does not use this argument.

**Standard practice.** Per-device ne and nh with uncertainties, and hBN twist angles, would strengthen it. (P-5)

**Strongest reading.** The alternative is disfavoured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6; ED Fig. 3e
- **Summary:** Memory and a sharp transition are not expected of a static moiré, and Devices 1–3 show features near the same densities.

### D-04: Charge trapping excluded

**Check.** The step at 76.5 K, the sharp ncool threshold and, most directly, the overlapping Rxx(n) of ON and OFF states (ED Figs. 5c,f), which a trapped-charge density shift would separate, support the rejection.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2f, 3g; ED Figs. 5c,f
- **Summary:** The sharp step and the identical Rxx(n) in both states argue against gate-charge trapping.

### D-05: Single charge order cannot explain it

**Claim (verbatim).** "this scenario is inconsistent with Observation 4. Specifically, the correlated QSH state at ne is always ON" (p. 6)

**Internal evidence.** V2ω between about 3 and 7 ×10^12 cm^-2 differs between states (Fig. 4b; ED Figs. 5b,e), while Rxx is unchanged.

**Literature.** None needed.

**Alternatives.** One order that changes wavevector or domain state, rather than vanishing, would also satisfy this; the paper does not claim to exhaust possibilities.

**Standard practice.** None further.

**Strongest reading.** The simplest single on/off order is excluded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4b,e,f; ED Figs. 5b,e
- **Summary:** The feature at ne in V2ω switches with the nh feature while electron-side Rxx does not change, so one order with one on/off variable does not fit.

### D-06: Two independent coupled order parameters

**Claim (verbatim).** "this memory effect likely arises from two coupled but independently evolving order parameters—one in the lattice and the other in the QSH electronic sector." (p. 3; abstract; pp. 7–10)

**Internal evidence.** Independence is inferred from electron-side Rxx being the same while the nh state is on or off. No measurement follows the electronic order parameter, its wavevector or its transition; Tφ ≈ 200 K comes from an unsupplied analysis (SI Section 12).

**Literature.** Ref. [7] proposes a density wave at ne as a theoretical reading [C-003]. A later µARPES study reports that electron gating renormalizes the bands rather than raising the Fermi level rigidly, and agrees with a ground state without strong correlations [C-007]; it did not probe ne.

**Alternatives.** A single lattice order whose stability depends on density, with an ordinary band or VHS feature at ne; paper gives nothing that excludes it.

**Standard practice.** Direct detection of both orders (P-16). (P-5, P-7)

**Strongest reading.** One bistable degree of freedom controlled by carrier density; a second, independent order is a plausible model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 3, 7; ED Fig. 5; C-003; C-007
- **Would settle it:** A probe of the electronic order at ne in both lattice states, for example gated STM/STS.
- **Summary:** A bistable, density-controlled state is shown; the separate electronic order and its translational symmetry breaking are assumed, not measured.

### D-07: Free-energy model reproduces the control diagram

**Claim (verbatim).** "The full analysis of this model and its ability to reproduce the rich control diagram in Fig. 6a is presented in the Methods and SI Section 5." (p. 8; Methods; ED Figs. 7–9)

**Internal evidence.** Eqs. 6–9 give the functional form; c1–c8 and λ are not given. ED Fig. 7f is a schematic without axes values. The form can in principle move an erase boundary with n, through the coupling-induced shift −λ²/a(T,n) of the quadratic X coefficient where the bare lattice is near its bistability limit; whether it matches Fig. 6a cannot be checked.

**Literature.** None needed.

**Alternatives.** Many polynomial models with six or more free constants give such diagrams.

**Standard practice.** Parameter values and an overlay of computed and measured boundaries. (P-2)

**Strongest reading.** A qualitative scenario for bistability and hysteresis.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 20–22; ED Fig. 7f
- **Would settle it:** The parameter values and a computed boundary plotted over Fig. 6a.
- **Summary:** No coefficient values or computed boundaries to compare with Fig. 6a are supplied.

### D-08: Electronic order may be CDW, SDW or other, coupled linearly

**Claim (verbatim).** "This order, potentially a charge density wave, spin density wave, or another instability that breaks translational symmetry" (p. 7; Eq. 1)

**Internal evidence.** The model couples a scalar φ to X by λφX.

**Literature.** None needed: symmetry.

**Alternatives.** A spin density wave is odd under time reversal and a lattice distortion even, so the lowest coupling is of the form φ²X, which changes the analysis.

**Standard practice.** State the symmetry required of φ.

**Strongest reading.** The model applies to a non-magnetic order with the wavevector of X.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1, p. 7
- **Would settle it:** Restrict φ to a time-reversal-even order, or give the SDW coupling.
- **Summary:** A coupling linear in φ and in the lattice distortion X is forbidden by time reversal if φ is a spin density wave.

### D-09: Electron-side features switch with the hole-side state

**Check.** Fig. 4b: forward and backward curves differ by up to about 35 µV near 4–6 ×10^12 cm^-2, reproducibly over two cycles. The largest difference lies somewhat below ne.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b; ED Figs. 5b,e
- **Summary:** Fig. 4b and ED Figs. 5b,e show the electron-side curves differing with the same history.

## Group D summary

- Verdicts: 4 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
