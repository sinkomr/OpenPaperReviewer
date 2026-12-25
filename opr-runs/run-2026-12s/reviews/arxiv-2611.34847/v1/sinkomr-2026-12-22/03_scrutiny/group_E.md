# Group E: Three inversions on the data

### E-01: size of Re shift

**Check.** From Fig. 8(a) the median |two-layer - exact|/exact is 4.9 %. The 60 nm curve is not shown. The sign of the shift is treated under E-02.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** 90 nm value reproduced (4.9 %); 60 nm not shown.

### E-02: direction of the shift

**Claim (verbatim).** "in the direction the criterion predicts" (Sec. VII; Fig. 8(a))

**Internal evidence.** With the measured witness term, Eq. (12) gives Re Gs(two-layer) - Re Gs(exact) = Re sigma_c delta, which in Fig. 6(a) is negative above about 0.55 THz (-0.5 mS at 1 THz, -1.1 mS at 1.2 THz). Fig. 8(a) shows the two-layer curve above the exact one at all frequencies. The blue curve equals the bare-referenced, no-cap inversion rebuilt from Figs. 4 and 6 (rms 0.08 mS); the black curve equals blue minus |Re sigma_c delta| (rms 0.03 mS), not blue minus Re sigma_c delta (rms 1.3 mS). At 1.2 THz the exact value should be about 14.8 mS, not 12.8. Eq. (13) is a modulus and predicts no direction. The Fig. 8 exact curve also differs from the Fig. 6(a) curve of the same film by up to about 5 mS.

**Literature.** Not applicable.

**Alternatives.** The exact curve may use a cap index fitted to the witness and forced passive (κ ≥ 0, Sec. II A). That gives |Re sigma_c delta|, matches both Fig. 8 curves of the reviewer's reconstruction, and puts two-layer above exact as a passive cap would. It is then not the measured admittance Sec. VII describes. Sec. VII also calls the shift size |Re sigma_c delta|, and that size, the conclusion drawn, is unaffected.

**Standard practice.** P-10, P-11.

**Strongest reading.** The two curves differ in size by |Re sigma_c delta|; the direction is that of a passive cap, not of the measured witness value.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (12), Figs. 6(a), 8(a)
- **Would settle it:** Release the Fig. 8 inversion code and cap admittance; re-plot.
- **Summary:** Above about 0.5 THz the 'exact' curve lies on the wrong side of the two-layer curve.

### E-03: shift within bound

**Claim (verbatim).** "Ignoring the cap costs a few percent and stays below the bound" (Fig. 8 caption)

**Internal evidence.** Fig. 8(b) labels the quantity |dGs|/|Gs|, but the dips to below 0.1 % show only Re is compared. By Eq. (12) the complex difference is sigma_c delta, so its relative size is the gray curve itself.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** P-11.

**Strongest reading.** The Re part changes by at most about 9 %, below the modulus bound.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (12), Fig. 8(b)
- **Would settle it:** Label the panel as Re and add the complex deviation.
- **Summary:** True for the Re part only; the complex error equals the bound, up to 18 %.

### E-04: cascaded result on data

**Claim (verbatim).** "the cascaded Fabry–Pérot construction returns essentially zero conductance" (Sec. VII; VIII; Fig. 8)

**Internal evidence.** Sec. VII says this result depends on the assumed eta and delta but gives neither. The reviewer inverted Eq. (9) for A639 with delta = 25 nm: real eta = 3, 5, 6 gives Re Gs peaks of about 39, 34, 32 mS (exact 43), and about 5-6, 2-3, 1.5-2 mS at 1 THz (exact about 9-11). Near-zero output follows from |eta| of about 32, fitted to the witness admittance with delta = 25 nm and κ ≥ 0; this reproduces the Fig. 8 cascaded curve to 0.06 mS rms.

**Literature.** Te indices near 5-6 are the reviewer's assumption (no source opened); the sweep covers 3-6.

**Alternatives.** The authors may hold that the witness-derived index is the measured cap; then the plotted result is correct for it. That admittance is probably not the cap's (C-01, B-03). Sec. VII states the dependence on eta and delta, but the conclusions drop it.

**Standard practice.** P-6, P-7.

**Strongest reading.** With a physical cap index the cascaded inversion underestimates Re Gs by about 5-12 mS at the peak, a large error for this film.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. VII, Eq. (9), Fig. 8
- **Would settle it:** State eta and delta, and show Fig. 8 for a range of physical cap indices.
- **Summary:** Zero results from a witness-fitted cap index (|eta| near 32); a Te-like index gives a 32-39 mS peak.

### E-05: witness admittance suffices

**Check.** Eq. (12) involves only the product. This says nothing about whether the witness product is the cap's (C-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Thin-film inversion contains only sigma_c delta.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
