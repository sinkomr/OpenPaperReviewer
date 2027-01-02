# Group D: AMR and domain analysis

### D-01: c axis easy at 20–90 K

**Check.** In Fig. 4b |MRc| ≤ 0.9 % and |MRab| ≥ 2.7 % from 20 to 90 K, as expected if the zero-field state is already mostly magnetized along c. This agrees with Keff at 10–50 K and [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The MR anisotropy is consistent with c-axis easy.

### D-02: in-plane alignment above 90 K

**Claim (verbatim).** "above ∼ 90 K, |M Rab| becomes smaller than |M Rc|, consistent with preferential spin and domain alignment within the ab plane" (Sec. III D)

**Internal evidence.** Fig. 4b: true at 100 and 110 K only (1.1 vs 4.45; 2.1 vs 4.15). At 120, 130 and 200 K |MRab| exceeds |MRc| (1.9 vs 0.9; 1.5 vs 1.1; 0.5 vs 0.2), and at 150 K they are equal.

**Literature.** In-plane easy axis above TSR is reported [C-005].

**Alternatives.** Not applicable.

**Standard practice.** P-13.

**Strongest reading.** At 100–110 K |MRab| < |MRc|.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** A restated criterion that holds over the temperature range claimed.
- **Summary:** Fig. 4b reverses the stated inequality at 120 K and above.

### D-03: domain fraction x(T)

**Claim (verbatim).** "Analysis of the zero-field anisotropic resistivities within an effective-medium framework reveals a rapid change in the in-plane domain fraction near TSRT" (Conclusion)

**Internal evidence.** Eq. (8), (1−x)ρc + xρab = ρ0, with ρx = ρ0(1+MRx) from Eq. (7), gives x = −MRc/(MRab − MRc). Using Fig. 4b:

| T (K) | 20 | 50 | 70 | 90 | 95 | 100 | 110 | 120 | 130 | 150 | 200 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| x from Eq. 8 | −0.13 | −0.35 | −0.27 | −0.14 | −2.7 | 0.80 | 0.66 | 0.32 | −2.6 | undefined (≈28) | −0.67 |
| x in Fig. 4c | 0.62 | 0.54 | 0.57 | 0.62 | 0.61 | 0.99 | 0.95 | 0.81 | 0.31 | 0.22 | 0.08 |

A volume fraction must lie between 0 and 1. That needs MRab and MRc of opposite sign, which holds only at 100–120 K; at other temperatures both have the same sign, so ρ0 is not between ρab and ρc, contrary to the text. The plotted values do not follow from the stated equations and data at any temperature (P-12).

**Literature.** The approach is cited to [36]; no cited result can rescue the arithmetic.

**Alternatives.** Another formula or other ρx values may have been used; neither is stated.

**Standard practice.** Show the inputs and check bounds.

**Strongest reading.** MRx(T) changes sharply between 90 and 130 K; no domain fraction follows.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eqs. 7, 8; Fig. 4b, 4c
- **Would settle it:** The tabulated ρab, ρc, ρ0 and the formula actually used.
- **Summary:** Eq. 8 applied to Fig. 4b gives values outside 0–1 and unlike Fig. 4c.

### D-04: AMR maximum near 100 K

**Check.** AMR = MRab − MRc recomputed from Fig. 4b matches Fig. 4c (−3.4 % at 20 K, +6.3 % at 110 K); the maximum is at 100–110 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputation agrees.

### D-05: MRx sign change near 100 K in both

**Claim (verbatim).** "The sign change of M Rx observed near ∼ 100 K in both configurations" (Sec. III D)

**Check.** Fig. 4b: MRab crosses zero near 97 K; MRc crosses near 125 K (it is −4.4 % at 100 K and −0.9 % at 120 K).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b
- **Would settle it:** Corrected wording.
- **Summary:** Only the H∥ab curve changes sign near 100 K.

### D-06: Hmax trend

**Claim (verbatim).** "Below TSRT, Hmax for H ∥ ab is slightly larger than for H ∥ c, consistent with an out-of-plane easy axis in this temperature range. Above TSRT, the trend reverses" (Sec. III D)

**Internal evidence.** Fig. 4f shows Hmax(ab) ≈ 0.65–0.95 T against 0.3–0.35 T below 90 K (more than twice, not slightly), and the reverse above 100 K. Hmax is called the field of the derivative "maximum" although the derivative is negative over much of the range; the extraction rule is not given.

**Literature.** The model framework is from work on polycrystalline Gd [C-008].

**Alternatives.** Demagnetizing fields set different saturation fields for the two directions.

**Standard practice.** P-2.

**Strongest reading.** The characteristic MR field for the two directions swaps order near 95 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f; C-008
- **Would settle it:** The definition of Hmax and comparison with M–H saturation fields.
- **Summary:** The order swaps, but the definition is unclear and shape effects are not separated.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
