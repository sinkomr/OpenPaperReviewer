# Phase 3: group C, magnitude, coefficient and extrinsic origins

### C-01: size of γ

**Check.** Recomputed at 10 K: γ = 2V2ω/(V1ω B I) = 2×0.265 µV/(0.29 mV×9 T×0.5 mA) = 0.41 T⁻¹A⁻¹ (antisymmetrised), against 0.47 in Fig. 3f; at 20 K, 0.46 (Fig. 3f there: 0.32 at 9 T; see C-02). "Up to 0.5" stands as a value of the measured ratio. No uncertainty and no rms/peak convention are given. Whether it is an eMChA coefficient depends on B-05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f, 2h, 2i
- **Summary:** The low-temperature maximum, 0.41-0.47, agrees between Fig. 3f and recomputation from Figs. 2h, 3d.

### C-02: γ against temperature

**Claim (verbatim).** "we measured the temperature-dependent eMChA coefficient γ, which is extracted from Supplementary Figs. S4(a) and S4(b) using the formula" (Main text p. 5-6; Fig. 3f)

**Internal evidence.** Calculation with γ = 2V2ω/(V1ω B I), B = 9 T, I = 500 µA, V2ω odd part (Figs. 2i, 3d), V1ω (Fig. 2h):

| T (K) | V2ω (µV) | V1ω (mV) | γ computed | γ, Fig. 3f | ratio |
|---|---|---|---|---|---|
| 10 | 0.265 | 0.29 | 0.41 | 0.45 | 0.91 |
| 20 | 0.435 | 0.42 | 0.46 | 0.32 | 1.4 |
| 30 | 0.29 | 0.69 | 0.19 | 0.105 | 1.8 |
| 40 | 0.16 | 1.07 | 0.066 | 0.031 | 2.1 |

Fig. 3f values are the 9 T curve. Reading errors are about 5-10% at 10-30 K and 20-40% for the ratio at 40 K. The temperature-dependent ratio cannot come from an rms or peak convention, which is a constant factor.

**Literature.** Definition as in [C-006].

**Reply from the paper.** p. 3 calls R1ω the normal magnetoresistance. Taking R1ω as R(9 T) − R(0) at 20 K (0.12 mV) gives 1.6, and R(0) (0.30 mV) gives 0.64; neither gives 0.32.

**Alternatives.** Fig. 3f may use data from a different run or contact pair (S4) than Fig. 2h; or a subtraction not described.

**Standard practice.** γ recomputable from shown data (P-3, P-10).

**Strongest reading.** γ is about 0.41-0.46 between 10 and 20 K and falls steeply above; the plotted curve between 20 and 40 K does not follow from the other panels.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; Fig. 2h; Fig. 2i; Fig. 3d
- **Would settle it:** The V1ω(T) and V2ω(T) arrays behind Fig. 3f.
- **Summary:** Between 20 and 40 K Fig. 3f lies 1.4 to 2.1 times below γ computed by the stated formula from Figs. 2h and 3d.

### C-03: comparison of γ

**Claim (verbatim).** "the eMChA coefficient γ is up to 0.5 T-1A-1, which is much higher than those observed in typical polar conductors, such as Bi helix (~10-3 T-1A-1) [35], chiral organic conductor (~10-2 T-1A-1) [23], and 2DEG in Si FET (~10-1 T-1A-1) [52]" (Main text p. 6)

**Internal evidence.** The paper's own ref. [34] is cited elsewhere for LaAlO3/SrTiO3 but not here.

**Literature.** Choe et al. (ref. [34]) report γ about 10² T⁻¹A⁻¹ in LaAlO3/SrTiO3 and quote about 1 for the polar BiTeBr [C-006]. Bi helices and the organic salt are chiral, not polar [C-005]. Ref. [35] reports magnetoelectric directional anisotropy of light in a garnet, with no Bi helix [C-003]; Pop et al. attribute the Bi-helix value to ref. [22] [C-005, C-004]. Choe et al. contain the same list of three values and also point the Bi-helix one to the optics paper [C-006]. γ scales as 1/area, so materials are compared with γ' = γA [C-009].

**Reply from the paper.** 0.5 does exceed the three values listed. It does not exceed other polar conductors in ref. [34].

**Alternatives.** Not applicable.

**Standard practice.** Compare γ' (P-15). Calculation: with t = 130 nm and an assumed width of 1-10 µm, γ' at 20 K is 4×10⁻¹⁴ to 4×10⁻¹³ m² T⁻¹A⁻¹, against up to 4×10⁻⁷ for ZrTe5 [C-009] and about 10⁻⁶ for WTe2 [C-010].

**Strongest reading.** The measured ratio exceeds three particular literature values of γ; it is not large among polar conductors.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-006; C-003; C-009; C-005
- **Would settle it:** Give flake width and compare γ' with polar systems.
- **Summary:** Polar systems reach about 1 and 100 T⁻¹A⁻¹; two examples are chiral, ref. [35] is an optics paper, and γ is not normalised by cross-section.

### C-04: extrinsic origins

**Claim (verbatim).** "Extrinsic origins of the measured eMChA are ruled out, such as different driving frequency (device #4, see Supplementary Fig. S10(a)), Joule heating (device #3, see Supplementary Fig. S10(b))" (Main text p. 6)

**Internal evidence.** Asserted with pointers only. The sentence concludes that intrinsic eMChA is "the only possibility", after listing frequency, heating and contacts ("such as").

**Literature.** A contact-heating thermoelectric artefact was diagnosed in FeSe by correlating V2ω with contact resistance [C-014].

**Alternatives.** Nernst voltage from heating (B-05); Seebeck voltage between unequal contacts (even in B; see D-05).

**Standard practice.** P-13, P-17. Frequency independence at low frequency does not test heating, since the temperature follows I² at these frequencies (speculation for a thin flake with sub-millisecond thermal response).

**Strongest reading.** Some checks were made; their content cannot be judged here.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** S10(b) and a quantitative bound on the Nernst voltage.
- **Summary:** All three exclusions are in supplementary figures not available; the main text does not say what was varied or mention a Nernst voltage.

## Group C summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
