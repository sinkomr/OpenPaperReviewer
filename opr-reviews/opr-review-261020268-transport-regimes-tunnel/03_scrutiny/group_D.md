# Group D: Sample C (10-nm Nb interlayer)

Re-read: Sec. III pp.4–5, Fig. 3 (p.6, viewed as an image), Fig. 4 (p.7, viewed as an image), Table I, Sec. IV p.7, Fig. S7 (p.17, viewed as an image).

### D-01: suppression by factors of roughly 20–50

**Claim (verbatim).** "the strong suppression of both the critical current density and the characteristic voltage Ic RN , by factors of roughly 20–50 relative to the reference SIsS junction and Sample B" (Sec. III, p.4)

**Internal evidence.** Recomputed from Table I:
- IcRN: 1.6/0.05 = 32 (against the reference) and 1.1/0.05 = 22 (against B).
- jc: 160/3.5 = 46 (against the reference), but 30/3.5 = 8.6 against Sample B.

So three of the four ratios fall in 20–50, and the jc ratio to Sample B, about 9, does not. Table I is self-consistent for Sample C: 3.5 A/cm² × 1.3 kΩ µm² ≈ 0.046 mV. Fig. 3(b) shows 43 µV at 10 mK, which Table I rounds to 0.05 mV. The large suppression of IcRN itself is clear and well outside any plausible scatter.

**Alternatives.** The magnetic-flux alternative raised for C-02 applies here as well, since no Ic(H) is shown. A rough estimate for full in-plane magnetization of 3-nm Py across a 2-µm junction, with μ0Ms ≈ 1 T (a recollection, not verified in this run), is about 3 Φ0. Flux of that order can reduce Ic but is unlikely to produce a factor of 20–30 throughout, because a Fraunhofer minimum would have to coincide with zero field. The factor of 20–30 in IcRN is therefore unlikely to be a flux artefact as a whole, but part of it could be. Only one device is shown (P-27).

**Standard practice.** Reporting the ratios separately, with device spread, would avoid the range covering unlike quantities (P-4, P-16).

**Severity note (Phase 7).** First judged Major as a headline claim. The headline statement in the conclusions ("characteristic voltage reduced by more than an order of magnitude") is established, and only the specific 20–50 range for the jc ratio to Sample B fails, so the claim was re-marked as not headline and Minor.

**Strongest reading.** IcRN of Sample C is about 20–30 times lower than in Sample B and the Nb reference. jc is 46 times lower than in the reference and about 9 times lower than in Sample B.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Figs. 2(b), 3(b)
- **Would settle it:** a corrected statement of the ratios, with Ic(H) to confirm that Ic is the Fraunhofer maximum

### D-02: no critical current above about 4.5 K

**Check.** Fig. 3(a) shows that the 4.5-K I–V has no resolvable supercurrent branch, and in Fig. 3(b) IcRN falls to about 3 µV at 4 K (Ic ≈ 7 nA with RN = 1.3 kΩ µm²/3 µm² ≈ 0.43 kΩ). This is an observation about the measured I–V, and the data support it. Because EJ is far below kBT here (see D-06), "no observed Ic" reflects the measurement more than the absence of Josephson coupling. The claim is only an observation and does not say otherwise.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-03: gap voltage BCS fit, Vgap(0) = 1.94 mV, Tcgap = 7.70 K

**Check.** Fig. 3(c) shows Vgap points that follow the dashed BCS curve up to about 7.5 K and reach zero near 7.7 K. Table I lists 1.9 mV. No fit uncertainty is given (P-18). Vgap = 2Δ/e here is the sum of the two gaps across the tunnel barrier. A sum of 1.94 mV against the reference's 2.6 mV implies a sizeable spectral gap on the s side, which is relevant to E-05. The claim as written is supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-04: Vswitch below 2Δ/e

**Check.** In Fig. 3(c) Vswitch is about 1.2 mV at low T against Vgap ≈ 1.94 mV, and it falls to about 0.1 mV by 4 K. It lies below Vgap at every temperature shown.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-05: Ir/Ic rises much earlier in Sample C

**Check.** In Fig. 4, Sample C's Ir/Ic is about 0 up to 2 K, about 0.33 at 3 K and 1.0 at 4 K. Sample B reaches about 0.78 at 7 K, and the SIsS reference about 0.77 at 7.7 K and 1.0 at about 8 K. Sample C has only six points. The observation is as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### D-06: Vswitch and Ir/Ic as independent support for departure from the tunnel-dominated regime

**Claim (verbatim).** "The reduced switching voltage and the thermal evolution of the retrapping-to-critical-current ratio Ir /Ic nevertheless provide independent qualitative support for departure from the tunnel-dominated regime (Fig. 4)." (Sec. IV, p.7)

**Internal evidence.** Hysteresis and switching voltage depend on the Josephson energy EJ = ħIc/2e compared with kBT, and on the Stewart–McCumber damping. They do not depend only on where the phase drops. The numbers below are recomputed from Table I and Figs. 2–3, using RN = RNA/A.
- Sample C: RN ≈ 1.3 kΩ µm²/3 µm² ≈ 0.43 kΩ. Ic ≈ 115 nA at 10 mK, ≈ 21 nA at 3 K (IcRN ≈ 9 µV) and ≈ 7 nA at 4 K (≈ 3 µV).
- Converting with EJ/kB = (Φ0/2π)Ic/kB: about 2.7 K at 10 mK, 0.50 K at 3 K and 0.17 K at 4 K. So EJ/kBT ≈ 0.17 at 3 K and 0.04 at 4 K.
- Sample B: RN ≈ 36 Ω, Ic ≈ 31 µA at base temperature, EJ/kB ≈ 730 K. Even at 6 K (IcRN ≈ 0.2 mV) EJ/kB ≈ 130 K.

Any tunnel junction with EJ ≲ kBT is in the thermal phase-diffusion regime. Such a junction loses resolvable hysteresis and switches to a reduced voltage, whatever the state of its interlayer. Sample C's area (3 µm², against 100 µm² for B) also gives it a smaller capacitance and so a different damping. The early rise of Ir/Ic therefore follows from the small Ic. The low Vswitch at base temperature, where EJ ≫ kBT, follows from the small IcRN/Vgap ≈ 0.05/1.94 ≈ 3 % (against about 0.6 for the reference): a switching current far below the quasiparticle current at the gap lands on the subgap branch. Neither is independent of the small Ic. At base temperature Sample C is strongly hysteretic (Ir/Ic ≈ 0), as an underdamped tunnel junction is. The paper's own model treats Sample C with "perturbative tunnel coupling", the current evaluated at the tunnel boundary (Eq. (8)). In that model the phase drop stays at the barrier, which sits uneasily with "departure from the tunnel-dominated regime".

**Literature.** C-001 notes that in mode (2) (SInFS) "the weak is always located in the tunnel barrier and the CPR has sinusoidal shape". That fits a tunnel junction with a weak proximity electrode better than a change in junction dynamics.

**Alternatives.** Thermal phase diffusion and premature switching caused by small EJ, and a different βc caused by the different area. The paper excludes neither.

**Standard practice.** A comparison of hysteresis between devices needs matched EJ/kBT and βc, or a model of the dynamics (P-33).

**Strongest reading.** Sample C loses hysteresis and has a low Vswitch, as expected for its very small Ic. These observations are consistent with the suppressed-s picture but do not discriminate it from an ordinary tunnel junction with small EJ.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table I; Figs. 3(b), 3(c), 4; Eq. (8); C-001
- **Would settle it:** Ir/Ic and switching-current distributions compared at matched EJ/kBT (e.g. a small-area Sample-B-type device with similar Ic), or RCSJ/phase-diffusion modelling with the measured R and C

### D-07: ds/ξs ∼ 1 in Sample C

**Claim (verbatim).** "Here, the intermediate-layer thickness is comparable to the superconducting coherence length (ds /ξs ∼ 1), so proximity- and exchange-induced pair breaking act across essentially the entire interlayer." (Sec. III, pp.4–5)

**Internal evidence.** ξs = 10.7 nm is an effective model length chosen so that 30 nm gives 2.80 (Suppl. V). It is "close to, but not identified with" ξGL(0) ≈ 10 nm, which the authors measured on a 400-nm Nb electrode film by Hc2⊥. A 10-nm interlayer gives ds/ξs ≈ 0.93. A thinner, more disordered film could have a shorter ξ and so a larger ratio, but not by a factor large enough to change "∼ 1". The interlayer thickness is nominal; no thickness measurement is reported (P-19).

**Literature.** C-001 gives dsc = (π/2)ξS(T). With ξs ≈ 10.7 nm, dsc ≈ 17 nm > 10 nm, so in that theory Sample C is in the fully suppressed mode (2).

**Alternatives.** None that changes the order of magnitude.

**Strongest reading.** With ξ ≈ 10 nm measured on the electrode film, a nominal 10-nm interlayer has ds/ξs of order one, below the theoretical critical thickness.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (F-01, F-07), D-06 (F-01), D-07 (E-05)
- Registry changes made in this phase: D-06 changed from headline to not headline (and D-01 likewise in Phase 7). It appears in neither the abstract nor the conclusions, and the coverage row for Conclusions 6 was updated to D-01, D-02, E-05. In `00_extraction.md` it is listed as H11.
