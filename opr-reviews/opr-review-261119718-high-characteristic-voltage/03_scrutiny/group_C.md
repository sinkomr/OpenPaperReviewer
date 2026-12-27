# Group C: Current-voltage characteristics and the characteristic voltage

Re-read before this group: Sec. I (definitions), Sec. III-B (pp. 3–4), Figs. 4a–c (200 dpi), Eq. (2).

Values read from Fig. 4(b): IC ≈ 186, 175, 157, 135, 108, 84, 64, 45, 29, 17 µA at 1.6, 10, 15, 20, 25, 30, 35, 40, 45, 50 K; R ≈ 5.0 Ω (1.6–15 K), 4.9 (20 K), 4.7 (25 K), 4.55 (30 K), 4.45 (35 K), 4.4 (40 K), 4.35 (45 K), 4.3 Ω (50 K). Fig. 4(c): ICR ≈ 930, 870, 775, 645, 500, 380, 280, 195, 125, 75 µV.

### C-01: Zero-voltage state and sharp switching

**Check.** Fig. 4(a) shows a zero-voltage branch and an abrupt switch at every temperature from 1.6 to 50 K, with no visible hysteresis.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Iexc = 5 µA, Iexc/IC = 0.03 at 1.6 K

**Check.** In Fig. 4(a) the 1.6 K curve joins the ohmic line at about 0.98 mV, 200 µA, and reaches 500 µA at about 2.47 mV: slope ≈ 200 µA/mV (5.0 Ω), intercept ≈ 200 − 196 ≈ 4 µA, consistent with 5 µA. 5/186 = 0.027 ≈ 0.03. No uncertainty is given (P-18, P-21), and a single 5 µA "at all temperatures" means Iexc/IC rises to 5/64 ≈ 0.08 at 35 K and 5/17 ≈ 0.3 at 50 K; the claim as written is about 1.6 K and holds there.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-03: Negligible excess current, tunnel-like barrier

**Claim (verbatim).** "The excess current is therefore negligible, and the IV characteristic is that of a tunnel-like barrier." (Sec. III-B, p. 4)

**Internal evidence.** Small excess current at 1.6 K (C-02). The IV is non-hysteretic with a resistance of 5 Ω; no gap structure is shown (the bias range ends at 2.5 mV, far below a YBCO gap voltage of tens of mV).

**Literature.** He-FIB junctions with RCSJ-type (metallic-barrier) IVs also show no excess current for Vc ≲ 1 mV [C-002]; SNS He-FIB junctions are RSJ-like over a wide temperature range [C-001]. So small excess current does not single out a tunnel barrier.

**Alternatives.** A metallic or intermediate barrier with strong suppression of Andreev transport; nothing in the paper excludes it.

**Standard practice.** A tunnel barrier is usually shown by gap structure at high bias, an insulating R(T) or a hysteretic underdamped IV (P-37, P-38); none is shown.

**Strongest reading.** Excess current is small at low temperature (about 3% of IC at 1.6 K); the IV does not by itself identify the barrier as tunnel-like.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, 4b; C-002; C-001
- **Would settle it:** IV and dI/dV to bias well beyond 2Δ/e, showing or not showing gap structure.

### C-04: ICR = 929 µV at 1.6 K from a single 500 ions/nm line (headline)

**Claim (verbatim).** "A single line irradiation with a dose of 500 ions/nm across a 4 µm wide electrode produced a junction with IC R of 929 µV at 1.6 K" (Abstract; Sec. III-B; Fig. 4c)

**Internal evidence.** Fig. 4(b) gives IC ≈ 186 µA and R ≈ 5.0 Ω at 1.6 K; 186 µA × 5.0 Ω = 930 µV, matching Fig. 4(c) and the stated 929 µV. The definitions (5 µV criterion; slope over 1–2 mV) are stated (Sec. I, III-B, III-E) and applied consistently. The IV curves themselves are shown (Fig. 4a), and the zero-voltage switch is sharp, so the 5 µV criterion and a fit-based IC would not differ much. The values IC and R carry no uncertainties (P-21) and the device is one junction (P-32).

Fit window: at 1.6 K the window starts at about 1.1 × ICR. For an RSJ-shaped IV with constant R = 4.3 Ω and IC = 186 µA, a linear fit over 1–2 mV would give a slope resistance of 4.9 Ω but also a zero-voltage intercept of about 90 µA (computed in this review). Fig. 4(a) shows an intercept of only a few µA: the measured IV is not RSJ-shaped but nearly flat in current up to ~1 mV and then ohmic, so this artefact does not apply to the data as plotted. The sensitivity of R to the window (P-16) is still not reported.

**Literature.** He-FIB YBCO junctions with Vc of 0.55–0.74 mV at 4.2 K, from RCSJ fits with noise, are reported [C-002]; 929 µV at 1.6 K is consistent in scale and needs no exceptional evidence (P-13).

**Alternatives.** Heating at high bias (P ≈ 0.5 mA × 2.5 mV ≈ 1 µW) is small. The 1.6 K thermometry is not described (P-36) but the ICR changes only by ~7% between 1.6 and 10 K, so a temperature offset does not matter.

**Standard practice.** Uncertainties on IC, R and ICR; window sensitivity of R; number of junctions measured (P-21, P-16, P-32). These are gaps in reporting; they do not undermine the value as defined.

**Strongest reading.** One junction has ICR ≈ 930 µV at 1.6 K with the stated definitions.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-05: Higher than the 200–400 µV typical of earlier lab junctions (headline)

**Claim (verbatim).** "which is higher than the 200 to 400 µV typical of junctions fabricated previously in our laboratory." (Abstract; Sec. III-B; Sec. IV)

**Internal evidence.** The earlier range is stated without data, number of devices, definitions or citation (Q-2). The new value comes from one junction (P-32), so device-to-device spread in either process is unknown.

**Literature.** The same laboratory's recent published junctions have ICR ≈ 150 µV (SIS, 1.6 K) and ≈ 54 µV (SNS, 30 K), from fc ≈ 72 and 26 GHz [C-003]. These are consistent with the new value being higher, though they lie below the stated "typical" range; the definitions there are RCSJ fits.

**Alternatives.** Device-to-device variation: a single good device from a process whose spread overlaps the old one would give the same observation. Different extraction definitions between old and new values (the paper notes definitions vary, Sec. III-E).

**Standard practice.** A comparison with earlier devices normally shows both distributions with the same definitions, or at least cites them (P-32, P-35).

**Strongest reading.** This junction's 929 µV at 1.6 K is higher than the stated earlier range and than the published earlier junction of [C-003]; whether the new process gives higher ICR in general is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Abstract; Sec. III-B; Fig. 4c; C-003
- **Would settle it:** ICR at 1.6 K for all junctions written with the old and the new process, extracted with the same definitions.

### C-06: IC falls steeply near the junction transition and saturates at low temperature (headline)

**Check.** Fig. 4(b): IC falls nearly linearly from 135 µA at 20 K to 17 µA at 50 K (slope ≈ 3.9 µA/K, extrapolating to zero at ≈ 54 K, as stated "near 53 K"), and changes only from 175 to 186 µA between 10 and 1.6 K. "Saturates" is a fair reading of the flattening below about 10–15 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: Falloff far steeper than Ambegaokar–Baratoff

**Check.** Eq. (2) with a BCS gap stays within a few percent of its zero-temperature value up to about half the gap-closing temperature. With T* ≈ 53 K, at 25 K (T/T* ≈ 0.47) the measured ICR is 500/930 ≈ 0.54 of its 1.6 K value. The measured falloff is much steeper, as stated; no fit is shown (P-39), but the difference is large enough that none is needed. The resemblance to SNS proximity behaviour is a qualitative comparison, consistent with the near-linear IC(T) of He-FIB SNS junctions [C-001].

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-08: γ = 20 at 50 K and 90 at 35 K

**Check.** γ = ħIC/(e kB T). With IC = 64 µA at 35 K: 6.58 × 10^−16 × 64 × 10^−6 / (1.381 × 10^−23 × 35) ≈ 87. With IC = 17 µA at 50 K: ≈ 16. Both are close to the stated 20 and 90 and large enough that thermal rounding is modest, as stated.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group C summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (D-02), C-04 (C-05, D-10, F-01 to F-04), C-06 (E-05)
- Registry changes made in this phase: none
