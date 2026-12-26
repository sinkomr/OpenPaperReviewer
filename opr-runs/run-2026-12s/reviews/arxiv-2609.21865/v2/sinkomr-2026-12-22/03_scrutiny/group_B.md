# Group B: Method

### B-01: PCT probes the as-oxidized surface

**Check.** Using the native oxide as the tunnel barrier is an established PCT practice.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-005
- **Summary:** Using the native oxide as the tunnel barrier is an established PCT practice.

### B-02: Coupons match the cavities

**Claim (verbatim).** "We characterized the surface superconducting properties of cavity grade bulk niobium coupons processed under conditions identical to those of the corresponding cavities by means of PCT" (Sec. II, p.2)

**Internal evidence.** p.7 states the PCT samples are held at 85 K for about 2-3 hours, and p.7 also says hydrides form at 75-130 K. No cavity cooldown is described. p.8 itself says a slow cooldown protocol was used and that the conditions "could be analogous" to Q-disease; the Abstract and Conclusion still carry coupon statistics to cavity performance without that caveat. The EP cavity shows Q0 of 4-5×10^10 at low field (Fig. 1a), with none of the low-field loss of Q-disease, while the paper itself likens the coupons' cooldown to the Q-disease case (p.8). EP depth of the cavities is not given, although the paper says EP depth changes the minigap fraction.

**Literature.** A 2-3 h hold near 90-100 K is a known route to large hydrides; [C-005] used 90 K for 3 h to look for them.

**Alternatives.** The minigap population may be produced by the PCT cooldown itself and be absent from the tested cavity surface.

**Standard practice.** Matched thermal history, or a coupon measured after a fast cooldown (P-9).

**Strongest reading.** Coupons received matching chemical and bake recipes; their cryogenic history was not shown to match.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II; p.7 (85 K hold); Fig. 1a
- **Would settle it:** Repeat PCT on one EP coupon with a fast cooldown, and state the cavity cooldown rate through 75-130 K.
- **Summary:** Surface chemistry and bakes may match, but coupons were held 2-3 h at 85 K, inside the hydride-forming range, and no cavity cooldown is given.

### B-03: Minigap equation

**Claim (verbatim).** "the gap induced in the normal metal layer, often referred to as the minigap Δ [17], is given by the equation:" (Sec. II, p.3, Eqs. (3)-(4))

**Internal evidence.** Eq. (4) sets Δ (an energy) equal to a dimensionless function of Δ/ΔD.

**Literature.** Eq. (57) of [C-001] has this right-hand side equal to β, with ε0 the minigap in units of the gap; Eq. (12) there is β = (4e²/ħ) RB Nn Δ d, while the paper prints 4e/ħ.

**Alternatives.** Typesetting errors: Fig. 6 behaves as the correct relation would.

**Standard practice.** Equations used for fits should be reproducible as printed (P-8); [C-001] derives the relation for α much smaller than 1.

**Strongest reading.** The model intended is that of [17]; the printed equations are wrong.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (3)-(4); C-001
- **Would settle it:** Correct Eqs. (3) and (4).
- **Summary:** As printed, Eq. (4) has the minigap where the cited source has β, and Eq. (3) lacks a factor e.

### B-04: Most junctions follow Dynes

**Check.** The selected spectra are mostly fitted well, with small systematic misfit inside the gap.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 7, 9, 11
- **Summary:** The selected spectra are mostly fitted well, with small systematic misfit inside the gap.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
