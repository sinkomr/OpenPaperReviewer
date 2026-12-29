# Group B: Hahn echo and surface noise

### B-01: T2 of the S1 flakes

**Check.** The marker positions and error bars were read from the PDF's vector graphics and refitted with C + A·exp[−(τ/T2)^n]. Thick: T2 = 194 ± 11 ns, n = 1.52 ± 0.17. Few-layer: 181 ± 19 ns, n = 1.50 ± 0.32 (reduced χ² 3.7). Both agree with the quoted values; the exponent is not stated in the paper (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** An independent refit reproduces both values.

### B-02: electron spins negligible in S1

**Claim (verbatim).** Registry B-02 (p. 3).

**Internal evidence.** With Γ2,n = (220 ns)^-1 = 4.5 µs^-1, the thick-flake rate 1/194 ns = 5.2 µs^-1 leaves 0.6 µs^-1 (13% of Γ2,n); the few-layer value leaves 1.0 µs^-1.

**Literature.** The computed low-field nuclear limit is about 200–220 ns [C-003]. The same group's lowest-dose 20 nm flake gives 173(25) ns [C-002].

**Alternatives.** A residual electron-spin rate of up to about 1 µs^-1 is allowed; the data do not separate it from uncertainty in Γ2,n (P-10).

**Standard practice.** Adequate for "small compared with the nuclear rate".

**Strongest reading.** Electron spins add at most of order 0.2 of the nuclear rate in the S1 thick flake.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** T2 sits close to the computed nuclear limit.

### B-03: thinning does not compromise spin coherence

**Claim (verbatim).** "reducing the hBN thickness to the few-layer regime does not compromise spin coherence" (abstract)

**Internal evidence.** Hahn echo: S1 180(20) against 194(11) ns, a difference of −14 ± 23 ns; S2 177(9) against 92(7) ns. So the echo T2 is not measurably shortened in these two pairs. The same paper reports T1 = 1.27 µs in a few-layer S2 flake, "much shorter" than in bulk-like flakes, and that this T1 caps the coherence reached by CPMG (p. 5). No CPMG or T1 data are shown for a thick flake.

**Literature.** T1 falls from about 13 µs to about 1 µs on thinning [C-001]. The authors' dose study gives T1 about 7.4 µs for a 20 nm flake at the S2 dose, about six times the few-layer value (different flakes and run) [C-002]. Bulk-like flakes reach about 4 µs under CPMG [C-005].

**Alternatives.** The echo at weak field is limited by the nuclear bath near 200 ns, which hides any thickness-dependent rate well below 5 µs^-1.

**Standard practice.** A statement about "spin coherence" in general needs the same sequences on thick and thin flakes, including decoupling (P-5), and more than one flake of each (P-7).

**Authors' reply.** Coherence is defined as the echo T2 (pp. 1–2), and the short T1 is reported openly (p. 5; the conclusion mentions it only for high-field operation). This keeps the echo statement, but the conclusion's "is preserved" is not restricted to it.

**Strongest reading.** The weak-field Hahn-echo T2 is not shortened by thinning, in one flake pair per crystal. Coherence under dynamical decoupling is limited to about 1.3 µs in the thin flake by a T1 that the paper itself says is much shorter than in thick flakes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,b; p. 5; C-001; C-002
- **Would settle it:** T1 and CPMG on thick and few-layer flakes of the same crystal, several flakes each.
- **Summary:** Holds for weak-field Hahn echo only; T1, and with it the decoupled coherence limit, is much shorter in thin flakes.

### B-04: surface proximity has negligible impact

**Claim (verbatim).** "surface proximity has a negligible impact on the decoherence of VB− centers" (abstract)

**Internal evidence.** From Fig. 3a, Γ2(few) − Γ2(thick) = 1/180 − 1/194 ns = 0.4 ± 0.7 µs^-1. The one-sided 95% bound is about 1.5 µs^-1, and 2σ about 1.8 µs^-1, that is up to 0.3–0.4 of Γ2,n = 4.5 µs^-1. The paper writes Γ2,s ≪ Γ2,n without a bound. The S2 pair difference cannot isolate Γ2,s, because its electron-spin rate changes too, but the S2 thin flake alone gives a model-dependent bound: Γ2,s ≤ 1/177 − 1/220 ns = 1.1 ± 0.3 µs^-1 (about 1.7 µs^-1 at 2σ; 2.1 µs^-1 with Γ2,n = (240 ns)^-1).

**Literature.** Surface-related noise limits shallow NV centres in diamond [C-009]. For V_B^-, thin flakes show a much shorter T1 whose origin is open, surface noise being one candidate [C-001]; p. 5 of the paper itself lists surface magnetic noise (GHz range) as one possible cause; a T1 of 1.27 µs can by itself add up to about 1/(2 T1) = 0.4 µs^-1 to the echo decay, and Eq. (1) has no such term (P-8).

**Alternatives.** A surface rate of order 1 µs^-1 would be compatible with the data and would matter wherever the nuclear floor is lifted, for example the high-field regime the conclusion proposes [C-003].

**Standard practice.** An upper limit with its confidence level, and a thickness series.

**Strongest reading.** In the thin flakes measured, any surface-induced echo dephasing is smaller than roughly 2 µs^-1 (about 0.4 of the nuclear-bath rate).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a; Eq. (1); p. 5
- **Would settle it:** A thickness series on low-dose material, or the thick/thin comparison where the nuclear rate is suppressed.
- **Summary:** The data show surface dephasing is below the nuclear floor, not that it is negligible.

### B-05: why the surface is benign

**Check.** Offered as a possibility ("may be related"). Ref. [40] says h-BN is expected to be free of dangling bonds and charge traps and reports an atomically flat surface [C-010]; it does not test spin noise. The wording is appropriately tentative.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A tentative explanation consistent with the cited source.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
