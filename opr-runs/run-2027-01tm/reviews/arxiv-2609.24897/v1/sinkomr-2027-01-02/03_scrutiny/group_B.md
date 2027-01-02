# Phase 3: Group B, Hall and anomalous Hall transport

### B-01: ρxy(H) and M(H) loops share shape and coercive field

**Claim (verbatim).** "Below TC , the Hall signal develops pronounced nonlinearity and hysteresis that closely follow the evolution of the magnetization" (p.5; Fig. 2)

**Check.** Fig. 2a,b show matching loop shapes and coercive fields of about 0.2 to 0.3 T at 20 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.5; Fig. 2
- **Summary:** ρxy(H) and M(H) loops share shape and coercive field.

### B-02: The broad R_H maximum exists; Fig. 1d places it near 90 K, not 80 K

**Claim (verbatim).** "reaches a broad maximum near 80 K, and decreases again at lower temperatures" (p.4; Fig. 1d)

**Check.** In Fig. 1d the maximum (≈9.2×10^-8 m^3/C) lies near 90 K; the broad top spans about 80 to 100 K (P-17). The curve is 9.08 at 80 K against 9.16 at 90 K, 1% apart, so the broad maximum stands and only its stated position is off.

**Strongest reading.** A broad maximum between about 80 and 100 K, peaking near 90 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p.4; Fig. 1d
- **Would settle it:** State the fitted maximum position.
- **Summary:** The broad maximum is real but peaks near 90 K, not 80 K.

### B-03: Non-monotonic ρA is shown, but its maximum is near 80-90 K, not 90-100

**Claim (verbatim).** "while the ordered moment increases monotonically on cooling, ρA,eff xy exhibits a broad maximum near 90-100 K before decreasing" (p.5; Fig. 3a)

**Internal evidence.** Fig. 3a markers: 70.5 (70 K), 71.9 (80 K), 69.4 µΩ cm (100 K); a smooth curve peaks near 85 K. The caption says 80-90 K, p.5 later says 90 K. The non-monotonicity itself is clear (P-15, P-17).

**Strongest reading.** ρA has a maximum near 80-90 K while Ms rises monotonically.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: p.5; Fig. 3a
- **Would settle it:** One consistent value with uncertainty.
- **Summary:** Non-monotonic ρA is shown, but its maximum is near 80-90 K, not 90-100 K.

### B-04: The response develops progressively, but not substantially more broadly than the magnetization

**Claim (verbatim).** "The Hall response develops progressively across the ferromagnetic transition and evolves over a substantially broader temperature range than the magnetic order parameter" (Abstract)

**Internal evidence.** The only magnetization plotted against the Hall response is M at high field, called Ms. It extends over a wider range than ρA: at 160 K, M is 0.316 (31% of its 20 K value) while ρA is 3.7 µΩ cm (5% of its maximum); at 225 K, 12% against 0.5% (Figs. 3a, 9). The spontaneous order parameter, zero above T_C, is never shown. The series called Ms is M at 8 T (it matches Fig. 2b at 8 T), whereas ρA is a 6 to 8 T intercept. Treated alike (intercept M0 of a 6 to 8 T line through Fig. 2b, read by this review), M0(T)/M0(20 K) is 0.77, 0.53 and 0.20 at 100, 120 and 140 K and ρA(T)/ρA(20 K) is 1.17, 0.84 and 0.29. So ρA is somewhat broader than M0, by the factor ρxx^2 (B-06), not through a separate electronic scale. R_H at 8 T rises from about 150 to 200 K, as M(8 T) does.

**Alternatives.** A Hall signal at 8 T above T_C is field-induced paramagnetic magnetization times a scattering-dependent coefficient, which Eq. 3 of the paper itself asserts. Nothing beyond that is needed. Near and above T_C, ρA is the intercept of a straight line fitted to a curved or nearly linear ρxy(H) at 6 to 8 T (Fig. 2a): at 225 K it is ≈0, while Eq. 3 with the quoted R0 and A_M assigns R_H − R0 ≈ 1.1×10^-8 m^3/C, about 9 µΩ cm at 8 T, to the magnetic (anomalous) term (P-22).

**Standard practice.** Compare a spontaneous (Arrott-plot) magnetization with a zero-field anomalous Hall term, or compare both at the same field (P-22).

**Strongest reading.** The Hall response develops progressively across T_C (Figs. 2a, 3a; the first half of the sentence), and ρA's temperature dependence differs somewhat from the magnetization's because ρxx varies. The "substantially broader" comparison is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2b, 3a, 9 and Eq. 3
- **Would settle it:** Zero-field σxy and spontaneous magnetization versus T from Arrott plots, on the same crystal.
- **Summary:** Progressive development is shown; no order parameter is compared, and ρA is not substantially broader than M treated the same way.

### B-05: Recomputes from ρA and ρxx; no uncertainty or sample count is given

**Claim (verbatim).** "The anomalous Hall conductivity reaches approximately 4.5 × 102 Ω−1 cm−1" (Abstract; p.5; Fig. 3b)

**Internal evidence.** Fig. 3b gives 441 to 458 Ω^-1 cm^-1 between 20 and 70 K. Recomputed at 20 K with ρA = 59.4 and ρxx ≈ 362 µΩ cm: σ = 59.4×10^-6/((362×10^-6)^2 + (59.4×10^-6)^2) ≈ 441 Ω^-1 cm^-1 (P-16).

**Alternatives.** Geometry errors in ρ would scale this value; one crystal, no uncertainty (P-3, P-19).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Abstract; p.5; Fig. 3b
- **Summary:** Recomputes from ρA and ρxx; no uncertainty or sample count is given.

### B-06: σA/M is constant within about ±4% by the paper's own data, through T_C when both are extracted alike

**Claim (verbatim).** "yet its temperature dependence does not simply follow the ordered magnetic moment" (Abstract)

**Internal evidence.** "Its" refers to the anomalous Hall conductivity. From the Fig. 3a,b markers, σA/Ms = 427, 448, 455, 452, 443, 420 Ω^-1 cm^-1 per µB at 20, 35, 50, 70, 80, 100 K: mean 441, range 420 to 455. It is 386 at 110 K (−12%) and 331 at 120 K (−25%). So in the ordered state up to 100 K the conductivity does follow the moment. The maximum of ρA, which the text uses instead, is ρA ≈ σA ρxx^2 with ρxx rising from 362 to 432 µΩ cm (P-22).

**Like-for-like check.** The departure above 100 K comes from comparing unlike quantities: ρA is the intercept of a 6 to 8 T line, but Ms in Fig. 3a is M at 8 T (1.03, 0.86, 0.71, 0.49 at 20, 100, 120, 140 K, as in Fig. 2b). This review applied the same 6 to 8 T fit to the Fig. 2a,b vector curves. The ρxy intercepts reproduce Fig. 3a (59.4, 70.5, 69.4, 49.8, 17.5 µΩ cm at 20, 70, 100, 120, 140 K). The M intercepts M0 are 1.015, 0.952, 0.783, 0.535, 0.201 µB, giving σA/M0 = 434, 465, 462, 435, 452 Ω^-1 cm^-1 per µB. This is flat within ±4% from 20 to 140 K while M0 changes fivefold. The 140 K value depends on the fit window (575 for 4 to 8 T), because M(H) is curved there; up to 120 K it does not (within 22 of the values above).

**Alternatives.** The fall of σA/M(8 T) above T_C (to 110 at 150 K) is the authors' strongest reply; it reflects the intercept extraction, which removes the field-linear paramagnetic response from ρxy but not from M(8 T). Hall and magnetization may come from different pieces (not stated), which would change the constant, not its temperature dependence if the material is uniform.

**Literature.** σxy proportional to M at weakly varying σxx is the ordinary expectation for a scattering-independent (intrinsic or side-jump) term [C-001]; Siddiquee et al. likewise scale by M [C-002].

**Standard practice.** Plot σxy/M against T before claiming a departure (P-22).

**Strongest reading.** ρA does not follow M; σA does.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 2a,b and 3a,b; C-001
- **Would settle it:** σA/M with uncertainties, using spontaneous M and zero-field Hall data.
- **Summary:** σA/M is flat within about ±4% (20-100 K with M(8 T); 20-140 K with M extracted like ρA).

### B-07: Follows arithmetically from Eq. 2

**Claim (verbatim).** "the corresponding anomalous Hall conductivity tends to saturate at low temperatures because the decrease in ρA,eff xy is largely compensated" (p.5; Fig. 3)

**Check.** Recomputing σ from ρA and Fig. 1c ρxx reproduces the flat σ below 70 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.5; Fig. 3
- **Summary:** Follows arithmetically from Eq. 2.

### B-08: Hedged; magnitude is of the intrinsic order, and the M-proportionality

**Claim (verbatim).** "The large magnitude of the anomalous Hall conductivity suggests a substantial intrinsic contribution" (p.5)

**Check.** For an interlayer spacing near 8 Å (assumed, not given), e^2/hc ≈ 480 Ω^-1 cm^-1, so the size fits an intrinsic term. Magnitude alone cannot exclude side jump. σxx ≈ 2.7×10^3 Ω^-1 cm^-1 lies below the 10^4 bound of the moderately clean regime [C-001], which the paper does not discuss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.5; C-001
- **Summary:** Hedged; magnitude is of the intrinsic order, and the M-proportionality in the paper's data supports it further.

### B-09: Similar to USbTe (560) but well below several UBiTe values (800 to 270

**Claim (verbatim).** "comparable to the values recently reported for the uranium magnetic semimetals USbTe and UBiTe" (p.5)

**Literature.** USbTe: 560 Ω^-1 cm^-1 at 2 K [C-002]. UBiTe preprint: sample-dependent, intrinsic parts 800 to 1970, total up to 2700 Ω^-1 cm^-1 [C-004].

**Strongest reading.** Same order of magnitude; closest to USbTe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-004
- **Would settle it:** Quote the literature values.
- **Summary:** Similar to USbTe (560) but well below several UBiTe values (800 to 2700).

## Group B summary

- Verdicts: 4 Supported, 4 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-06
- Registry changes made in this phase: splits or merges, or none: none
