# Group A: Samples and thermodynamic properties

Passages re-read: II.A (p. 2), III.A (pp. 2-3), Fig. 1, Fig. S1.

### A-01: EDS composition

**Check.** Fig. S1(c) shows an EDS spectrum with Dy, Pt and Sb lines and an SEM image of the analysed area; 31.3:35:33.7 is within a few at.% of 1:1:1, which is the usual accuracy of standardless SEM-EDS. No uncertainty is given and Bi (from the flux) is not mentioned (P-13, P-24); these are notes, not reasons to doubt "close to nominal".

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-02: Laue orientation

**Check.** One Laue pattern along [001] with sharp spots is shown (Fig. S1(b)). That establishes orientation and single-crystal character of the probed region, which is what the transport geometry needs. It does not identify the phase (no powder XRD or lattice parameter is reported; P-24), which matters later for the calculations (Group E).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-03: Antiferromagnetic order at T_N ≈ 2.2 K

**Check.** Fig. 1(a) shows a cusp in χ(T) at about 2.25 K at 5 mT, and Fig. 1(d) and its inset show a λ-type peak in C(T) near 2 K that moves down and broadens in field. A cusp in χ together with a bulk heat-capacity peak suppressed by field is the standard evidence for antiferromagnetic order (CL-PHASE-TRANSITIONS 1, 3; P-23, P-32). No neutron data fix the magnetic structure, but the claim is only that AFM order sets in. The χ data reach only down to 2.0 K, close to T_N (P-33), but the heat-capacity inset extends to about 0.5 K and shows the full peak.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Effective moment compared with the Dy³⁺ free-ion value

**Claim (verbatim).** "yielding an effective magnetic moment µeff = 10.41 µB and a Curie-Weiss temperature θP = −14 K. The obtained effective moment is close to the free-ion value of Dy3+ (10.48 µB)" (III.A, pp. 2-3)

**Internal evidence.** Fig. 1(b) shows a straight χ⁻¹(T) from 100 to 300 K with a fit; μ_eff and θ_P are read from it without uncertainties (P-13). Recomputing the reference value: Dy³⁺ (4f⁹, ⁶H₁₅/₂) has g_J = 4/3 and J = 15/2, so g_J√(J(J+1)) = 1.333 × 7.984 = 10.65 μB, not 10.48 μB. The measured 10.41 μB is still within about 2 % of 10.65 μB, so the qualitative conclusion (trivalent Dy, no other moment) holds.

**Literature.** No source is cited for 10.48 μB. The value follows from Hund's rules; no outside source is needed to recompute it.

**Alternatives.** None relevant to the comparison itself. The fitting range (100-300 K) is above the CEF scale, as the paper notes.

**Standard practice.** A careful Curie-Weiss analysis gives the fit range (given), the field (given) and uncertainties on μ_eff and θ_P (missing; P-22).

**Strongest reading.** μ_eff = 10.41 μB is close to the Dy³⁺ free-ion value of about 10.65 μB, consistent with trivalent Dy.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: III.A, p. 3; Fig. 1(b)
- **Would settle it:** Correcting the reference value to g_J√(J(J+1)) = 10.65 μB and giving fit uncertainties.

### A-05: Metamagnetic transition near 0.8 T

**Check.** The dM/dB curve at 2 K in the inset of Fig. 1(c) has a clear maximum at about 0.8 T, which a paramagnetic Brillouin response (monotonically decreasing dM/dB) would not give; reading it as a field-induced (metamagnetic or spin-flop-like) transition in the AFM state is standard. The field is the applied field, not corrected for demagnetization (P-22, P-30), and only one temperature is shown; these are notes.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-06: Magnetization at 7 T and the CEF

**Claim (verbatim).** "reaching approximately 6 µB in 7 T. This value is considerably smaller than 10.48 µB free-ion moment of Dy3+ , indicating a strong influence of CEF on the magnetic ground state." (III.A, p. 3)

**Internal evidence.** Fig. 1(c) shows M ≈ 5.7-5.9 μB/f.u. at 7 T and 2 K, still rising (slope visibly non-zero at 7 T), so the moment is not saturated. The comparison uses the effective moment, 10.48 μB (itself mis-stated, see A-04), whereas the saturation moment that M should be compared with is g_J J = 4/3 × 15/2 = 10 μB.

**Literature.** None cited; the reference values follow from Hund's rules.

**Alternatives.** A magnetization below g_J J at 7 T can come from CEF splitting (the paper's reading), from magnetocrystalline anisotropy with [001] not the easy axis, from incomplete saturation at 7 T, or from demagnetization reducing the internal field. CEF is plausible and is supported qualitatively by the Schottky hump and the χ⁻¹ deviation below 100 K, but no CEF scheme is fitted and the other contributions are not separated.

**Standard practice.** M(B) along several axes, or a CEF fit, would be expected for a quantitative statement (P-22). For a qualitative statement, the comparison with the correct saturation value suffices.

**Strongest reading.** M(7 T, 2 K) ≈ 6 μB is well below the free-ion saturation moment g_J J = 10 μB, consistent with CEF effects and/or anisotropy; the comparison value in the paper is the wrong quantity.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: III.A, p. 3; Fig. 1(c)
- **Would settle it:** Comparing M with g_J J = 10 μB and measuring M(B) along [110] and [111] (or fitting a CEF scheme).

### A-07: λ anomaly confirms bulk order

**Check.** The heat-capacity peak at T_N reaches about 12 J mol⁻¹ K⁻¹ in zero field (Fig. 1(d) inset), a size consistent with bulk ordering of the Dy moments. No entropy balance is given (P-23), which would be good to have but is not needed for "bulk".

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### A-08: Schottky hump at 8 K from CEF

**Claim (verbatim).** "a broad hump centered around 8 K is visible, which can be attributed to a Schottky anomaly arising from the splitting of the Dy 4f levels by the CEF." (III.A, p. 3)

**Internal evidence.** Fig. 1(d) marks a broad feature at T_m = 8 K on the steep lattice background; no magnetic contribution is isolated and no Schottky fit is shown.

**Literature.** [6] is cited for similar behaviour in other half-Heuslers. In [6] (HoPdBi, opened in full in this run, C-009) the magnetic heat capacity is isolated and "CEF contribution, fitted with Schottky function", which is the standard that this paper does not reach.

**Alternatives.** With |θ_P|/T_N ≈ 14/2.2 ≈ 6, short-range magnetic correlations above T_N can also give a broad hump at a few T_N; nothing in the paper separates this from a CEF Schottky term (P-23).

**Standard practice.** Subtracting the lattice term with a non-magnetic analogue (e.g. LuPtSb or YPtSb) and fitting a CEF level scheme, as in [6] (T-SPECIFIC-HEAT 7).

**Strongest reading.** C(T) has a broad hump near 8 K; a CEF Schottky contribution is a plausible, untested attribution.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d); C-009
- **Would settle it:** Subtracting a non-magnetic reference and fitting the magnetic heat capacity with a CEF Schottky function.

### A-09: Field suppression of T_N

**Check.** The inset of Fig. 1(d) shows the λ peak moving from about 2 K (0 T) to lower temperature at 1 and 2 T, a weaker feature at 3 T and none at 5 T. "Suppressed above approximately 3 T" is a fair reading of five field values; the exact critical field is not pinned down.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

## Group A summary

- Verdicts: 6 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03 (F-01), A-09 (C-07: the AFM state is suppressed above about 3 T at 2 K)
- Registry changes made in this phase: none
