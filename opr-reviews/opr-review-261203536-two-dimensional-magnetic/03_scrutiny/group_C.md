# Group C: Muon spin relaxation

Re-read before writing: pp. 4–6, Fig. 4 (panel b rendered at 250 dpi), Eqs. 1–2, Methods (µSR).

Values read from Fig. 4(b): Vmag ≈ 1–2% at 7, 8, 9 and 10 K; ≈ 6% at 6.5 K; ≈ 20% at 6.25 K; ≈ 59% at 6.0 K; ≈ 84% at 5.75 K; ≈ 91% at 5.5 K; ≈ 93% at 5 K. BTF ≈ 30.6 G at 8–10 K, ≈ 30.55 G at 7 K, ≈ 30.47 G at 6.5 K, falling to ≈ 29.4 G at 5 K (error bars visible only at 5–5.75 K). From Fig. 4(d,e): B1, B2 are non-zero at 6.0 K and below and zero at 6.1 K and above; σ2 ≈ 0.13 µs⁻¹ at 6.1 K and 0.07–0.1 µs⁻¹ at 6.25–10 K.

### C-01: Loss of wTF amplitude near 6 K

**Check.** Fig. 4(a) shows the 30 G precession amplitude collapsing between 6.25 and 5.75 K with fast early-time depolarisation, the standard signature of internal fields larger than the applied field. The 0.41 MHz frequency at 10 K matches γ/2π × 30 G = 13.55 kHz/G × 30 G = 0.407 MHz.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: Vmag rises and BTF shifts below ~7 K

**Claim (verbatim).** "Upon cooling below Th,1 ∼ 7 K, Vmag starts to increase, accompanied by a deviation of BTF from its high-temperature value." (p. 5)

**Internal evidence.** Read literally, it holds: the first point above baseline is at 6.5 K, which is below 7 K, and BTF has moved by about 0.05–0.1 G at 7–6.5 K. The 7 K point itself is at the baseline for Vmag, and the BTF error bars at 6.5–7 K are not visible, so the size of the shift against its uncertainty cannot be judged (P-18, P-21). The onset is therefore between 7 and 6.5 K, closer to 6.5 K.

**Alternatives.** Discussed under C-03.

**Standard practice.** Error bars for BTF at every temperature, and points between 6.5 and 7 K, would fix the onset.

**Strongest reading.** As written, with the onset between 6.5 and 7 K.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b)

### C-03: Magnetic correlations above TN from µSR

**Claim (verbatim).** "These changes suggest the development of magnetic correlations above TN." (p. 5)

**Internal evidence.** Within the µSR data set, a fraction of the sample (about 6% at 6.5 K and 20% at 6.25 K) shows fast relaxation 0.2–0.4 K above the point where coherent ZF oscillations appear (between 6.0 and 6.1 K) and above the fitted midpoint Ts = 6.07(1) K. Compared with TN = 6.2 K from Cp, these points are 0.05–0.3 K above it. The µSR sample is ground crystals in a closed-cycle refrigerator; Cp was measured on a single crystal in a PPMS. No cross-calibration of the two temperature scales is described (P-53), so a 0.1–0.3 K offset between them cannot be excluded.

**Literature.** The concurrent study reports TN = 6.6 K for its sample [C-003], showing that the ordering temperature varies by several tenths of a kelvin between preparations; a spread of this size within one powder is plausible.

**Alternatives.** (i) A distribution of ordering temperatures across the powder, so that parts of the sample order at 6.2–6.5 K: this gives exactly a partial magnetic fraction rising over a few tenths of a kelvin above the midpoint, and nothing in the paper excludes it; (ii) slowing fluctuations of short-range correlations, as proposed; (iii) thermometry offset relative to the Cp data. A longitudinal-field decoupling scan or a ZF line shape at 6.25–6.5 K (static vs dynamic) would separate (i) and (ii); neither is shown (P-34).

**Standard practice.** LF data and the background fraction (Vmag saturates near 93%) are not reported (P-34, P-35).

**Strongest reading.** µSR shows a narrow precursor region (about 0.4 K wide) in which part of the sample relaxes fast before the bulk orders; whether this is short-range correlation or a spread of TN is not determined, and nothing is seen at 7 K.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b,d,e), Methods; C-003
- **Would settle it:** LF-µSR at 6.25–6.5 K (static vs dynamic) and a ZF temperature scan with thermometry cross-checked against Cp on the same powder.

### C-04: Vmag ≈ 50% near 6 K, saturating below

**Check.** Fig. 4(b): about 59% at 6.0 K with a fitted midpoint Ts = 6.07(1) K, rising to about 93% at 5 K. "Approximately 50% at approximately 6 K" matches. The quoted ±0.01 K on Ts is a fit uncertainty and excludes thermometry (P-21).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-05: ZF oscillations show static order below TN

**Check.** Coherent early-time ZF oscillations at 5–6 K (Fig. 4c) with two well-defined fields (Fig. 4d) are direct evidence of quasi-static, ordered local fields in most of the sample (Vmag ≈ 90%). Static versus slow-dynamic is not checked by LF (P-34), but coherent oscillations are not produced by fast fluctuations, so the claim holds. µSR does not distinguish 2D from 3D order.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-06: B1 and B2 at 5 K

**Check.** Two oscillating components with B1 = 187(3) G and B2 = 881(16) G from Eq. 2 fits; visible as two frequencies in Fig. 4(c) early-time data. No muon sites are proposed and the fields are not converted to a moment, so P-36 does not apply.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-07: Slow exponential relaxation reflects fluctuations

**Check.** In a powder with static order, the longitudinal ("1/3") component does not relax from static fields, so its relaxation λ = 0.71(3) µs⁻¹ at 5 K reflects field fluctuations within the µSR window. Standard reasoning; an LF scan would confirm it but is optional.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-08: µSR independently supports the separation of temperature scales (abstract)

**Claim (verbatim).** "Muon spin relaxation (µSR) experiments independently support this separation of temperature scales, revealing the development of spontaneous quasi-static internal fields below TN and magnetic correlations above the ordering transition." (Abstract)

**Internal evidence.** The first half holds firmly: static fields with ZF oscillations below about 6.0 K in about 90% of the sample (C-05). The second half rests on C-03: a partial fast-relaxing fraction at 6.25–6.5 K, while Vmag at 7 K is at the baseline. The thermodynamic "separation of temperature scales" is 6.2 K vs 7.1 K (B-01); µSR sees nothing at 7.1 K and its precursor region ends about 0.4 K above its own ordering point. So µSR supports a precursor just above ordering, not specifically the 7 K scale.

**Literature.** [C-003] (TN varies by 0.4 K between preparations) bears on whether a precursor of 0.2–0.4 K could be a TN spread.

**Alternatives.** As in C-03: TN distribution in the powder and thermometry offset between instruments are not excluded.

**Standard practice.** As in C-03 (P-34, P-35, P-53).

**Strongest reading.** µSR confirms quasi-static magnetic order below about 6.0–6.1 K in nearly the whole sample and shows a narrow precursor region up to about 6.5 K; it does not independently confirm a correlation scale at 7 K.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-03
- **Basis:** paper: Fig. 4(b–e); C-003
- **Would settle it:** LF-µSR and a fine ZF/wTF temperature scan from 6.0 to 7.5 K on the same powder with cross-calibrated thermometry.

## Group C summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-05 (E-01), C-08 (E-03)
- Registry changes made in this phase: none
