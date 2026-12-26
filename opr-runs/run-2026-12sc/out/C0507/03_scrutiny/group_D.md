# Group D: Design metrics

### D-01: Larger alpha gives larger temperature shift

**Claim (verbatim).** "Larger α gives greater temperature sensitivity, although all measured shifts remain below 1%." (Fig. 5a caption)

**Internal evidence.** Fig. 5a: 0.59–0.89 % for α 0.051–0.085. From Fig. 8, extrapolating 7.6 to 8 K, D1, D2, D3 give 0.63, 0.70, 0.61 %, as plotted. First order (α/2)×26 % predicts 0.66–1.10 %; measured values are 0.80–0.89 of that, a consistent factor. D4–D6 temperature curves are not shown.

**Literature.** Standard scaling.

**Alternatives.** The trend is expected from Eq. 7 unless films differ.

**Standard practice.** One device per design (P-9); D4–D6 raw data should be shown.

**Strongest reading.** As written, with the trend resting on a narrow α range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a caption
- **Summary:** The six points follow the expected trend; Fig. 8 reproduces D1 to D3.

### D-02: Sheet kinetic inductance rise to 8 K

**Check.** Recomputed with Δ0 = 2.2 meV, Tc = 13.4 K: Δ(8 K) = 1.962 meV, coth(Δ/2kBT) = 1.123, Lk(8)/Lk(2) = 1.259.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed ratio is 1.259.

### D-03: Field robustness is set by track width

**Claim (verbatim).** "The measured decrease of BQ with increasing track width demonstrates that the magnetic-field robustness of superconducting spiral inductors can be deliberately engineered through geometry." (Sec. V, Fig. 5b)

**Internal evidence.** Session A: D1 (6 µm) 319, D2 380, D3 391 mT (4 µm). Session B: D5 (3 µm) 391, D2† (4 µm) 353, D4 304, D6 300 mT (6 µm). Recomputed thresholds from Fig. 8 agree (C-06).

**Literature.** Consistent with narrow-strip results [C-005, C-006].

**Alternatives.** Gap equals width in every design, so width and gap are not separated; both are geometry. Alignment differs between sessions but the trend holds within each.

**Standard practice.** Three widths, one device per design.

**Strongest reading.** As written: among these designs, narrower-track, narrower-gap spirals keep Qi to higher field.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Fig. 5b
- **Summary:** BQ is lower at wider tracks in both sessions, and re-analysis of Fig. 8 gives the same ordering.

### D-04: BQ scales as inverse width

**Claim (verbatim).** "They are also expected to improve field resilience through the approximate BQ ∝ 1/w scaling." (Sec. V)

**Internal evidence.** Same session: D5 (3 µm) 391 mT, D6 (6 µm) 300 mT, ratio 1.30; D4 304 mT, ratio 1.29. The paper's own fitted curves are a/w + b with a large offset (b = 222 and 203 mT), giving B(3)/B(6) = 1.32. The local exponent is about −0.4.

**Literature.** Φ0/(2πξw) is the form of the entry term only; the total in Eq. G1 includes C.

**Alternatives.** None: the statement is about the plotted values.

**Standard practice.** P-8.

**Strongest reading.** BQ decreases with w, more weakly than 1/w. Narrowing tracks gains less than the stated scaling predicts.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5b, Table I, Eq. G1
- **Would settle it:** Measure widths spanning at least a factor of four on one chip with one alignment.
- **Summary:** Doubling w from 3 to 6 µm lowers BQ by a factor of 1.3, not 2.

### D-05: Misalignment angles from the fit

**Claim (verbatim).** "The fitted curves differ by an effective alignment change of approximately θA − θB ≈ 0.5◦ around a nominal misalignment of ≃ 5◦" (Sec. V, Fig. 5b)

**Internal evidence.** Eq. G1 is a proportionality: BQ = k(Φ0/(2πξw) + C)/sin θj. The data fix a_j = kΦ0/(2πξ sin θj) and b_j = kC/sin θj. With k, ξ, C, θA, θB free, only a_A, b_A and sin θA/sin θB are determined. The digitised curves give sin θB/sin θA = 1.093 for both coefficients. Any θA can be chosen with the same fit. No independent angle measurement, ξ or k is reported.

**Literature.** Not needed.

**Alternatives.** θA = 1° with a difference of 0.09° fits identically.

**Standard practice.** Measure the angle (Hall sensor, angle sweep) (P-15).

**Defence.** The authors could have read Eq. G1 as an equality with ξeff fixed: ξeff near 6 nm turns the solid curve's a = 638 mT·µm into θ = 5°. The paper states no such value or choice (it writes a proportionality and an 'effective coherence length'), so the angle is not shown. No abstract or Sec. VI conclusion uses its value, and the ordering of BQ with width within each session (Fig. 5b) holds for any angle.

**Strongest reading.** The two sessions' BQ differ by a factor of about 1.09, which would correspond to 0.5° if θ were 5°. Both the 5° here and in Sec. IV are assumptions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. G1, Fig. 5b, Sec. IV
- **Would settle it:** Measure the sample angle independently, or state which parameters were fixed and why.
- **Summary:** Eq. G1 with a free prefactor, ξ_eff and C fixes only the ratio of the two sines, not either angle.

### D-06: Sign of the offset C

**Claim (verbatim).** "C is a phenomenological offset accounting for static perpendicular-field offsets and bond-pad contributions to vortex nucleation (assumed to be roughly constant across designs), lowering BQ" (App. G)

**Internal evidence.** C enters as (Bv + C). The digitised fit curves a/w + b have b = +222 and +203 mT, hence C > 0, which raises BQ.

**Literature.** Not needed.

**Alternatives.** A negative C with a different functional form would not give the plotted curves.

**Standard practice.** Report fitted values (P-6).

**Strongest reading.** C is a positive phenomenological offset whose physical origin is not established.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. G1, Fig. 5b
- **Would settle it:** Report C and reconcile its sign with the stated origin.
- **Summary:** The fitted curves have a positive offset, so C raises BQ in Eq. G1.

### D-07: BQ as a figure of merit

**Claim (verbatim).** "BQ therefore provides a practical figure of merit for field robustness under realistic experimental conditions." (Sec. IV)

**Internal evidence.** BQ differs between D2 (380) and D2† (353 mT), attributed to alignment.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** Quote with the angle or as a perpendicular-equivalent field.

**Strongest reading.** A within-session comparative metric. The paper itself notes the sensitivity to alignment.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b
- **Would settle it:** As D-05.
- **Summary:** BQ ranks devices mounted together, but its value depends on an uncontrolled angle.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-04, D-05
- Registry changes made in this phase: none
