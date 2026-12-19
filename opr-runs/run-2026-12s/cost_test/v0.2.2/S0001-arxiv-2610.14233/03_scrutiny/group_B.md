# Group B: Resistivity and Hall transport

### B-01: Metallic, monotonic ρxx(T); RRR of 1.4, 1.25, 1.1

**Check.** Read from Fig. 2a at 400 dpi (±0.1 × 10⁻⁴ Ω cm): 100 °C 3.6 → 5.3 (RRR 1.48 ± 0.05); 150 °C 10.4 → 13.1 (1.26 ± 0.02); 200 °C 13.0 → 14.5 (1.12 ± 0.01). The stated 1.25 and 1.1 agree with the readings; the stated 1.4 for the 100 °C film is about 6 % below the 1.48 read from the plot and the 1.49 that ρ = 1/(neμ) gives from Fig. 2e–f (3.57 and 5.33 × 10⁻⁴ Ω cm; Phase 7 re-read). Metallic (dρ/dT > 0 at high temperature) holds for all three. "increasing monotonically with temperature" does not hold for the 200 °C film, whose Fig. 2b shows a local maximum near 30 K, a minimum near 115–120 K and a rise below about 8 K, as the paper itself describes a page later. A wording inconsistency; the conclusions do not depend on it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2b; paper: p. 6
- **Would settle it:** a corrected statement ("monotonic above about 120 K").
- **Summary:** RRR values agree with the plot; ρxx(T) of the 200 °C film is not monotonic, as Fig. 2b shows.

### B-02: Linear Hall resistivity of the 200 °C film

**Check.** Fig. 2d: ρxy at 9 T ≈ 20 μΩ cm for all temperatures, linear to the resolution of the plot, with positive slope. Recomputed: R_H = 2.0 × 10⁻⁷ Ω m / 9 T = 2.2 × 10⁻⁸ m³ C⁻¹, n = 1/(e R_H) = 2.8 × 10²⁰ cm⁻³, which agrees with Fig. 2e (3.0 → 2.5 × 10²⁰ cm⁻³) within the reading. Linearity is shown for this film only; the other two are in the supplement. A single-carrier analysis is justified by linearity only if no two-band compensation hides in a weak curvature; the paper uses this for the Hall carrier density and flags it as an effective single-carrier model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2d is linear and p-type; the slope reproduces the n3D of Fig. 2e.

### B-03: Carrier density of the 100 °C film

**Claim (verbatim).** "The carrier density is largest and most weakly temperature dependent in the 100 °C film (~5.5x1020 cm-3 at low temperature, decreasing to ~5x1020 cm-3 at 300 K)" (Sec. III, p. 6)

**Internal evidence.** Fig. 2e: 5.55 × 10²⁰ cm⁻³ at 2.5–20 K, 5.07 × 10²⁰ cm⁻³ at 300 K (±0.05); the other films at 3.6/3.3 and 3.0/2.5 × 10²⁰ cm⁻³. The values reproduce. The density is a volume density, n3D = B/(e R_xy t), and so depends on the thickness t, taken as the nominal 50 nm for all three films. The films were annealed after growth with some loss of material (A-03); by the paper's own EDS ratio the excess Te that distinguishes the 100 °C film from the others (A-10) would, if lost, amount to a thickness loss of about 35 %. The sheet density (n3D × t) would be thickness-independent and is not given. The mobility μ = R_H/ρ is independent of t and is robust (B-04). The ordering of n3D across the three films (5.55 > 3.6 > 3.0) would survive a 35 % thinning of the 200 °C film only partly (3.0 would become 4.6 × 10²⁰ cm⁻³, still below 5.55); a smaller thickness change also leaves ρ changed by the same factor. The values carry no uncertainty.

**Literature.** None needed.

**Alternatives.** Thickness differences between films; a contribution of the Bi2Te3 buffer to the Hall signal (n-type Bi2Te3 at 10²⁰ cm⁻³ in a parallel layer would reduce the apparent p).

**Standard practice.** Sheet quantities for films of uncertain thickness; thickness measured after the thermal step (P-3, P-4, P-30).

**Strongest reading.** The Hall densities read from Fig. 2e are reproduced; their absolute values depend on an unmeasured thickness.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e; paper: p. 3
- **Would settle it:** thickness of each annealed film (reflectivity or cross-section) and sheet carrier densities.
- **Summary:** Values reproduce from Fig. 2e; they rest on an unmeasured thickness after annealing.

### B-04: Mobility of the 100 °C film

**Check.** Fig. 2f: 31.5 ± 0.3 cm² V⁻¹ s⁻¹ at 2.5–20 K, 23.1 ± 0.3 at 300 K. μ = R_H/ρxx does not depend on thickness. Recomputed from n and ρ at 2.5 K: μ = 1/(n e ρ) = 1/(5.55 × 10²⁰ × 1.602 × 10⁻¹⁹ × 3.6 × 10⁻⁴) = 31.2 cm² V⁻¹ s⁻¹, agreeing with the plot. (This agreement is by construction, since μ is computed from the same two quantities.)

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values read from Fig. 2f and recomputed from n and ρ agree.

### B-05: Carrier density in agreement with the literature

**Check.** The values (2.5–5.5 × 10²⁰ cm⁻³) fall within the ranges the paper quotes (2 × 10¹⁷ to 1 × 10²¹ cm⁻³ in MBE films; 5.5 × 10²⁰ to 3.4 × 10²¹ cm⁻³ in sputtered films): a statement of inclusion in an interval spanning four orders of magnitude. Taskin et al. (C-007, opened) give bulk hole densities of 10²⁰–10²¹ cm⁻³ for SnTe films, in which the present values also lie. References [18], [49] and [22] were not opened for the quoted ranges. The statement is true as an inclusion and uninformative as an agreement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The densities fall within the quoted ranges, which are very wide; the ranges themselves were not checked in [18], [49] and [22].

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03 (A-10, E-02)
- Registry changes made in this phase: none
