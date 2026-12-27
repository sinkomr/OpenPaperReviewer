# Group E: Critical current, gap and derived parameters

Re-read for this group: §2.3 pp. 6–7, Fig. 3c,d (viewed), Fig. S24 (viewed), SI §1 pp. S3–S4 (eqs. S1–S4), Table S3; reference [32] (ref_32.md).

### E-01: "record-high pulsed current of 380 mA"

**Claim (verbatim).** "Using a record-high pulsed current of 380 mA" (Abstract)

**Internal evidence.** The paper gives no comparison with currents used in earlier DAC critical-current measurements, and no reference for the record. The current source is described (S3).

**Literature.** None cited.

**Alternatives.** Not applicable.

**Standard practice.** A "record" normally names the previous best value (P-14).

**Strongest reading.** Pulsed currents up to ~0.385 A were passed through the sample.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Abstract, SI S3
- **Would settle it:** a citation to the highest current previously used in DAC hydride Ic measurements.

### E-02: Current limited by XH9 bridges with Tc(offset) = 175 K

**Claim (verbatim).** "which allows suppressing the superconducting Tc down to 10 K in the hexagonal (La,Th)H9 bridges with Tc(offset) = 175 ± 2 K at 173 GPa" (p. 6)

**Internal evidence.** Fig. 3c shows I–V curves 10–90 K with jumps at 0.28–0.385 A; S24 extends to 178 K. That the limiting path is hcp XH9 is labelled a "proposed trajectory" in the Fig. 3d inset; no mapping places XH9 between the contacts. Fig. S24d shows the sample degraded during the Ic runs (resistance and onset changed). The ±2 K on Tc(offset) has no stated origin (P-3).

**Literature.** Not needed.

**Alternatives.** The weakest link could be a grain boundary, an XH6 region or a degraded region; the Tc(offset) of ~175 K could be that of the whole inhomogeneous transition rather than of a distinct phase.

**Standard practice.** P-29, P-35, P-59.

**Strongest reading.** The critical current of DAC S3 is limited by a path with zero-resistance onset near 175 K; that it is hcp XH9 is a proposal.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-09
- **Basis:** paper: Fig. 3c,d inset, Fig. S24
- **Would settle it:** XRD mapping of the region between the current and voltage contacts.

### E-03: Single s-wave gap Δ(0) = 37 ± 4.5 meV, 2Δ/kTc = 4.9 ± 0.6

**Claim (verbatim).** "which allowed for the experimental determination of a single superconducting gap within s-wave model: Δ(0) = 37 ± 4.5 meV and 2Δ(0)/kTc = 4.9 ± 0.6" (Abstract)

**Internal evidence.** Fig. 3d fits Jc(T) with the self-field model (eqs. S1–S4). Recomputed: 2 × 37 meV / (4.9 × 0.08617 meV/K) = 175 K, so Tc in the fit is the offset value (E-02). Which parameters were free (Tc, Δ, λ(0), a), how ±4.5 meV was obtained, and the residuals are not stated (P-44–P-47). The cross section is given as 2×7 µm² (main text, Fig. 3d) and as "less than 1.5×7 µm²" (SI S3). From Fig. 3c, Ic(20 K) ≈ 0.36 A; with 2×7 µm² this gives 2.6×10¹⁰ A/m², not the ≈1.95×10¹⁰ A/m² plotted in Fig. 3d and listed in Table S3 (the plotted value implies ~18 µm²) (P-16, P-34). The absolute Jc affects λL, not the gap shape. The paper states that intergranular barriers reduce Jc (p. 6) and that the two-gap model fits better (E-07); Fig. S24d shows degradation during the measurement.

**Literature.** The cited method requires "weak-link-free thin films" with thickness b ≤ λ [C-004]; here the sample is polycrystalline with intergranular barriers and b ≈ 1.5–2 µm ≫ λL ≤ 220 nm. Outside those conditions, the T dependence of Jc is not shown by the source to follow the superfluid density. The value agrees with the Carbotte estimate (E-06) and with H3S (~30 meV) [C-010], which makes it plausible, not measured.

**Alternatives.** In a granular sample Jc(T) is set by intergranular Josephson coupling, whose T dependence (Ambegaokar–Baratoff-like) also follows the gap but with different shape and amplitude; pinning-controlled Jc gives yet other shapes. Degradation during the T sweep (S24d) distorts the curve. None is excluded.

**Standard practice.** Gap values are normally taken from tunnelling, optical or thermodynamic probes, or from λ(T) measured directly; a Jc-based gap requires the model's conditions to be met and parameter correlations reported (P-43–P-47, P-58, P-59).

**Strongest reading.** The self-field Jc(T) of the bridge in DAC S3 is well described by a single-gap s-wave self-field model with fitted Δ(0) ≈ 37 meV and 2Δ/kTc ≈ 4.9, consistent with strong-coupling estimates; this is a model parameter, not a determination of the gap, and the model's validity conditions are not met.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c,d, p. 6, SI S3, Table S3, Fig. S24d; C-004
- **Would settle it:** a direct gap measurement (tunnelling, as for H3S) on the same phase, or Jc(T) from a single-phase bridge whose thickness is comparable to λ.

### E-04: ΔC/C = 0.8, λL(0) ≤ 220 nm, κ ≤ 80

**Claim (verbatim).** "the heat capacity jump ΔC/C = 0.8 ± 0.1, and the London penetration depth λL(0) ≤ 220 ± 20 nm (upper estimate, Figure 3d). Corresponding Ginzburg-Landau parameter κ(0) = λL(0)/ξ(0) ≤ 80" (p. 6)

**Internal evidence.** ΔC/C is not a heat-capacity measurement; it is the parameter of the gap's temperature dependence in eq. S4, fitted to Jc(T) (P-26). λL ≤ 220 nm as an upper bound follows the paper's logic that weak links lower Jc, which [C-004] also states inflates the inferred λ; but the cross section is uncertain (E-03), and a "± 20 nm" on an upper bound has no stated meaning. κ ≤ 80 follows arithmetically from 220/2.73.

**Literature.** C-004 supports λ as an upper bound in weak-linked samples.

**Alternatives.** Not needed beyond E-03.

**Standard practice.** P-26, P-34, P-46.

**Strongest reading.** λL(0) of the bridge is at most of order 200 nm and κ at most ~80; ΔC/C = 0.8 is a fit parameter of the Jc model, not a measured specific-heat jump.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 3d, SI eq. S4, Table S3; C-004
- **Would settle it:** a calorimetric (e.g., AC calorimetry) measurement in the DAC for ΔC/C.

### E-05: VF = 4.8×10⁵ m/s, typical for superhydrides

**Claim (verbatim).** "leads to a reasonable value of the Fermi velocity VF = πΔ(0)ξ(0)/ℏ = 4.8×105 m/s, typical for superhydrides [33]" (p. 6)

**Internal evidence.** Recomputed: π × 37 meV × 2.73 nm / ℏ = 4.8×10⁵ m/s. Correct arithmetic, inheriting the issues of E-03 and C-07.

**Literature.** The cited source reports a universal Fermi velocity for compressed hydrides of 2.5×10⁵ to 3.8×10⁵ m/s [C-009, abstract]; 4.8×10⁵ m/s lies ~25% above that range.

**Alternatives.** Not applicable.

**Standard practice.** P-17.

**Strongest reading.** VF ≈ 4.8×10⁵ m/s from the paper's own Δ and ξ, somewhat above the range the cited source gives as universal for hydrides.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6; C-009
- **Would settle it:** a comparison with the values tabulated in [33].

### E-06: Carbotte estimate agrees with the fitted gap

**Check.** Recomputed eq. 1 with Tc = 175 K: ωlog = 1075 K gives 2Δ/kTc = 4.84, Δ = 36.5 meV; ωlog = 707 K gives 5.43, Δ = 40.9 meV, matching "36–41 meV". The H3S comparison (≈30 meV) matches the tunnelling result, 2Δ ≈ 60 meV [C-010]. This is a consistency check, not independent confirmation, as the claim's wording ("acceptable agreement") implies.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-07: Two-gap fits somewhat better; deviation may be degradation

**Check.** In Fig. 3d the red two-gap curve follows the 60–120 K data more closely than the dashed single-gap curve; Fig. S24d shows resistance changes before and after the Ic runs, so the alternative the paper offers is grounded in its own data. The statement is appropriately hedged. No criterion for preferring a model is given (P-45).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-08: λL comparable to grain size excludes the Meissner effect

**Claim (verbatim).** "the penetration depth λL(0) is comparable with the size of superconducting grains … which can smaller than 20‒30 nm [36]. This excludes the possibility of complete displacement of the magnetic field from the volume of a microscopic hydride sample (the Meissner effect)." (p. 7)

**Internal evidence.** λL(0) = 220 nm is an upper bound for the XH9 bridge (E-04), and Table S3 gives 17–31 nm for XH10. An upper bound cannot show that λ is comparable to grain size; with λ ≈ 20 nm and grains of 20–30 nm the argument weakens. Grain size in these samples is not measured (only for XH4, 5–6 nm, in a different cell). The source [36] was not opened in this run.

**Literature.** [36] unverified (incomplete citation; see Phase 1).

**Alternatives.** Grains larger than λ, or a connected superconducting matrix, would allow substantial flux exclusion.

**Standard practice.** A statement about flux expulsion normally rests on a magnetic measurement (P-25).

**Strongest reading.** If grains are as small as ~20–30 nm and λ is ~100–200 nm, flux exclusion would be incomplete; neither quantity is measured for these samples.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: p. 7, Table S3
- **Would settle it:** grain size of XH9/XH10 from XRD line widths of the transport sample, together with a lower bound on λL.

### E-09: Bc1(0) = 166 G > Bp(0)

**Claim (verbatim).** "which gives the lower estimate of Bc1(0) = 166 Gauss > Bp(0)" (p. 7)

**Internal evidence.** Recomputed eq. 2: Φ0/(4πλ²) × (0.497 + ln 80) with λ = 220 nm gives 34 G × 4.88 = 166 G, matching. But the paper's own estimate of Bp(0) is 0.18–0.25 T = 1800–2500 G (p. 9, D-06). 166 G is smaller than Bp(0), not larger. Also, λ = 220 nm is an upper bound, so 166 G is a lower bound on Bc1, as the text says.

**Literature.** Not needed.

**Alternatives.** A misprinted inequality or units; either way the statement as written disagrees with p. 9.

**Standard practice.** P-16.

**Strongest reading.** Bc1(0) ≥ ~166 G, which is below the paper's Bp(0) estimate of 0.18–0.25 T.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7, eq. 2; p. 9 (Bp(0) ≈ 0.18–0.25 T)
- **Would settle it:** the authors' corrected inequality and the Bp value it refers to.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
