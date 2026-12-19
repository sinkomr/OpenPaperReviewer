# Group E: Barrier interpretation and mechanism

Re-read before this group: Sec. III-A (plateau), Sec. III-B second column (p. 4), Figs. 3b and 4a–b, Sec. IV.

### E-01: Metal–insulator transition near 10 kΩ per square in two dimensions

**Claim (verbatim).** "In two dimensions this transition occurs near 10 kΩ per square. [11], [13]" (Sec. III-B, p. 4)

**Internal evidence.** None; the number is taken from [11] and [13]. The paper does not say how a two-dimensional sheet criterion applies to a barrier 40 nm thick (many CuO2 layers), which changes the resistance per square at which a three-dimensional film would cross over (Q-9).

**Literature.** Neither source could be read beyond its abstract; neither abstract gives a sheet resistance at the transition [C-005, C-006] (see 04_references/ref_11.md, ref_13.md).

**Alternatives.** Not applicable.

**Standard practice.** A key number of the argument is quoted with its source and its conditions (film thickness, definition of the transition).

**Strongest reading.** Not judged.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III-B; C-005; C-006
- **Would settle it:** the page and figure of [11] or [13] that give the transition sheet resistance, with the film thickness it applies to.

### E-02: 1 nm barrier, 2.5 × 10^−4 squares, transition at a few ohms

**Claim (verbatim).** "The barrier is about 1 nm long along the current and 4 µm wide, or 2.5 × 10−4 squares, which puts the transition at a few ohms." (Sec. III-B, p. 4)

**Internal evidence.** Arithmetic: 1 nm / 4 µm = 2.5 × 10^−4; × 10 kΩ = 2.5 Ω. Correct. The 1 nm length is not derived; the beam diameter (0.5 nm) is not the barrier length (A-03).

**Literature.** The same laboratory has taken the barrier length to be 3 nm from simulations [C-004] and states "< 3 nm" [C-003]. With 3 nm, the estimate becomes 7.5 Ω, still "a few ohms", so the conclusion is not very sensitive to the length. It does depend on E-01.

**Alternatives.** If the 10 kΩ criterion applies per conducting layer, the film's sheet criterion would be lower and the transition resistance smaller.

**Standard practice.** Give the source of the barrier length (simulation or microscopy).

**Strongest reading.** Given a 10 kΩ per square criterion and a 1–3 nm barrier, the transition falls at a few ohms; both inputs are unestablished here.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III-B; C-004; C-003
- **Would settle it:** a straggle simulation for this film giving the barrier length, with the source of the sheet criterion.

### E-03: The few-ohm plateau places the barrier at the metal–insulator transition

**Claim (verbatim).** "The few ohm plateau in Fig. 3(b) places the irradiated YBCO at the metal insulator transition." (Sec. III-B, p. 4)

**Internal evidence.** The plateau is 3.0–3.6 Ω and nearly flat (B-03, B-04), falling slightly on cooling. The estimate E-02 rests on E-01.

**Literature.** Independent support comes from the same laboratory's earlier junctions, which the paper does not invoke: a 4 µm He-FIB junction "in the middle of the superconductor insulator transition" had a temperature-independent RN ≈ 5.6 Ω [C-004]; in [C-003] SNS junctions had 0.5–0.8 Ω at 60 K and SIS junctions 6–12 Ω at 2 K. A few-ohm, flat barrier lies between these. The R(T)-sign criterion of [C-001] gives a slightly metallic reading for Fig. 3(b).

**Alternatives.** A metallic barrier close to, but on the metallic side of, the crossover.

**Standard practice.** Compare R(T) of junctions written at several doses on the same chip, so that the crossover dose is located (P-7, P-38). Only one dose is shown.

**Strongest reading.** The barrier is near the metal–insulator crossover, on the evidence of a nearly temperature-independent few-ohm resistance compared with earlier junctions; its exact side is not determined.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Sec. III-B; C-004; C-003; C-001
- **Would settle it:** R(T) of junctions written at a series of doses around 500 ions/nm on the same chip.

### E-04: Variable-range hopping through localized states

**Claim (verbatim).** "At finite temperature it conducts by variable range hopping through localized states in the barrier. [23]" (Sec. III-B, p. 4)

**Internal evidence.** No test of a hopping law is made: no R(T) fitted to exp[−(T0/T)^p], no nonlinear conductance analysis. The only normal-state R(T) of the barrier (Fig. 3b, 66–85 K) falls slowly on cooling, which is the opposite of what an activated or hopping channel gives; below 52 K the junction is superconducting and the barrier's normal-state R(T) cannot be measured directly. [23] is the general theory, not evidence for this barrier.

**Literature.** The same laboratory earlier speculated that a rising ρN(T) in insulating He-FIB barriers was "a form of hopping conduction" [C-004]; this is a hypothesis there too.

**Alternatives.** Temperature-dependent proximity coupling in a metallic barrier; inhomogeneous barrier with parallel transparent and opaque paths; d-wave subgap transport. None is excluded.

**Standard practice.** A mechanism claim needs a quantitative test against the proposed form (P-9, P-39).

**Strongest reading.** Hopping is a possible conduction channel; the paper gives no data that identify it.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III-B; Fig. 3b
- **Would settle it:** R(T) of the barrier over a wide temperature range (in field to suppress the supercurrent, or for a higher-dose barrier), fitted to hopping and to metallic forms.

### E-05: Barrier at the MIT with hopping that freezes out on cooling (headline)

**Claim (verbatim).** "We attribute this behavior to a barrier at the metal insulator transition, where hopping conduction through localized states is active at finite temperature and freezes out on cooling." (Abstract; Sec. III-B; Sec. IV)

**Internal evidence.** The behaviour to be explained is shown: steep, nearly linear IC(T) from 20 to 50 K and saturation below ~10 K (C-06), with R rising from 4.3 to 5.0 Ω on cooling (Fig. 4b). The two parts of the attribution have different support. "Barrier at the metal insulator transition" is supported in a narrow form (E-03). "Hopping … freezes out on cooling" rests on E-04 (no test of hopping) and E-06 (the R rise, whose cause is not isolated). No model is fitted to IC(T) or R(T) (P-39). The paper's own Fig. 3(b) normal-state slope is metallic.

**Literature.** The two-regime IC(T) is not specific to this picture: earlier He-FIB junctions with "a narrower and more resistive barrier" also showed "a low temperature saturation of the critical current" [C-007], and SNS-to-SIS behaviour with dose is long established [C-001]. Those works attribute the saturation to barrier resistance and width, not specifically to hopping freeze-out.

**Alternatives.** (1) A spatially inhomogeneous barrier: parallel weak-link (proximity) paths dominate near the junction transition and tunnel paths at low temperature, with no hopping. (2) Proximity-effect IC(T) of an SNS junction with a short barrier, which also saturates at low temperature when the barrier's own Tc′ is zero and the decay length saturates. (3) The R increase from quasiparticle subgap transport changing with temperature. Nothing in the paper excludes these.

**Standard practice.** Fit IC(T) with proximity (for example Likharev/KO-type) and tunnel (AB) forms, or a two-channel model, and test the hopping channel by its R(T) (P-9, P-39).

**Strongest reading.** The barrier resistance is near the metal–insulator crossover, and IC(T) crosses over from a steep proximity-like regime to a saturated regime on cooling; attributing the crossover to freeze-out of hopping is a hypothesis consistent with these data but not tested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-04, E-06
- **Basis:** paper: Fig. 3b; Fig. 4b; Sec. III-B; C-001; C-007
- **Would settle it:** IC(T) and R(T) for junctions at several doses across the crossover, fitted with a two-channel (hopping plus tunnel) model against a single-channel proximity model.

### E-06: R rise 4.3 → 5 Ω is the signature of hopping freeze-out

**Claim (verbatim).** "The weak increase of R on cooling in Fig. 4(b), from about 4.3 Ω at 50 K to 5 Ω at 1.6 K, is the expected signature of the hopping channel freezing out." (Sec. III-B, p. 4)

**Internal evidence.** The rise is real: the IV curves of Fig. 4(a) cross near 1 mV, so at higher bias the low-temperature curves carry less current, which a constant-R RSJ family would not do. But R is a slope over 1–2 mV with superconducting electrodes, a different quantity from the normal-state resistance; it is not shown to come from the barrier's intrinsic conduction rather than from how the IV approaches its ohmic asymptote as ICR grows from 75 to 930 µV, or from subgap quasiparticle transport. At 1.6 K the window starts at only 1.1 × ICR (C-04). Fig. 3(b) shows R ≈ 3.3 Ω at 65–85 K, below the 4.3 Ω of Fig. 4(b) at 50 K; the difference is not discussed (Q-6).

**Literature.** RCSJ-fit extraction of Rn, as in [C-002], would separate the asymptotic resistance from the IV shape.

**Alternatives.** Fit-window effect near the knee; subgap transport; temperature-dependent proximity correction. None excluded.

**Standard practice.** R from a window well above ICR at all temperatures, or from a model fit, with window sensitivity shown (P-16, P-37).

**Strongest reading.** The high-bias slope resistance rises by about 15% between 50 and 1.6 K.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b; Fig. 3b; Sec. III-B; C-002
- **Would settle it:** R(T) extracted over a window above ~3 × ICR (or by RCSJ fits) and compared with the normal-state barrier resistance above the junction transition.

### E-07: The hopping channel shunts the junction, so the IVs are non-hysteretic

**Claim (verbatim).** "The hopping channel also shunts the junction internally, which is why the IV characteristics are not hysteretic." (Sec. III-B, p. 4)

**Internal evidence.** Asserted. No capacitance or Stewart–McCumber parameter is estimated.

**Literature.** He-FIB junctions on low-permittivity substrates (MgO, LSAT) are non-hysteretic with βC < 1, and only those on STO show hysteresis (βC = 2.77), explained by capacitance without any hopping shunt [C-002]. Sapphire has low permittivity.

**Alternatives.** Small junction capacitance (βC < 1) on sapphire; thermal noise at the higher temperatures.

**Standard practice.** Estimate βC = 2πICR²C/Φ0 from a capacitance (from Fiske steps or the IV) (P-9).

**Strongest reading.** The IVs are non-hysteretic.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III-B; C-002
- **Would settle it:** an estimate of βC from a measured capacitance.

### E-08: A band-gap-insulator barrier would be ~10 kΩ and its supercurrent thermally suppressed

**Check.** He-FIB barriers written at high dose show jc = 0 and resistances of 10 kΩ to 1 GΩ [C-002], consistent with the order of magnitude. With R ~ 10 kΩ and ICR ≤ 1 mV, IC ≤ 0.1 µA; γ = ħIC/(e kB T) ≈ 1.2 at 4 K, so thermal fluctuations would suppress the supercurrent, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none outside group E (E-05 is the headline)
- Registry changes made in this phase: none
