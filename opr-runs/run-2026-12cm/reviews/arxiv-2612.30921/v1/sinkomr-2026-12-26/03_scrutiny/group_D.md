# Group D: comparison with the data

Reviewer's recomputation used for D-01 to D-05: measured points and calculated curves read from the vector graphics of Fig. 2, nearest calculated state at each of the 58 points, cut at 0.5 MHz/G.

| k (C6iso) | 0.5 (2250) | 0.625 | 0.95 | 8.1 (2003) | 8.65 | 8.95 |
|---|---|---|---|---|---|---|
| RMS, MHz | 0.423 | 0.120 | 0.382 | 0.742 | 0.236 | 0.787 |
| N | 55 | 56 | 53 | 45 | 41 | 17 |

These agree with Fig. 3 within reading precision.

### D-01: minimum at k = 0.625

**Claim (verbatim).** "the RMS deviation reaches its minimum, 0.120(18) MHz, at 𝑘 = 0.625" (p. 4)

**Internal evidence.** Recomputed 0.120 MHz with N = 56.

**Literature.** Not applicable.

**Alternatives.** Point selection: on the 36 points kept by both k = 0.625 and 8.65, the RMS values are 0.120 and 0.245 MHz, so the preference is not from the cuts.

**Standard practice.** No per-point energy uncertainty is stated, so whether 0.12 MHz is a fit within errors cannot be judged (P-21). The bootstrap has only eight blocks.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced from the figure.

### D-02: k = 1 fits worse, at low field

**Claim (verbatim).** "In contrast, 𝑘 = 1, the value of Ref. [30], yields 0.44(16) MHz, the difference arising mainly from the low-field data below 3.3 G." (p. 4)

**Internal evidence.** Fig. 3a shows 0.44 at k = 1. At the neighbouring k = 0.95, the recomputed low-field mean residual is +0.67 MHz (maximum 0.87), and without those points the RMS is 0.19 MHz.

**Literature.** Ref. [30] takes k = 1 as its reference value [C-001].

**Alternatives.** Anchor choice moves the low-field offset (C-01).

**Standard practice.** P-15.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Consistent with Figs. 2c and 3a and the recomputation.

### D-03: second-family minimum uses fewer points

**Check.** Recomputed N = 41 at k = 8.65 against 56 at k = 0.625, and 17 at k = 8.95.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced.

### D-04: a calculated state follows the branch at k = 0.625

**Check.** Fig. 2b shows it, with diabatic continuation through narrow avoided crossings; residuals stay below 0.24 MHz. The sentence that follows, that k = 0.5 agrees "only partly with our measurements above ∼ 14 G", reads oddly: in Fig. 2a the large deviations are below about 11 G.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 2b, "qualitatively" as worded.

### D-05: the families are not discriminated

**Check.** The paper's own wording is cautious. On common points the small family is favoured (0.12 against 0.245 MHz), but C6iso differs between the families and the second was not tested for convergence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A suitably cautious statement.

### D-06: "small anisotropy, consistent with recent predictions"

**Claim (verbatim).** "Our coupled-channel calculations show that a small anisotropy, consistent with recent atomic-structure predictions, is sufficient to reproduce its binding energy over the full field range." (abstract)

**Internal evidence.** The agreement is at k = 0.625, chosen from the scan: 0.12 MHz RMS, 0.23 MHz maximum. The authors' own current value, k = 1 (|C6ani| = 5.2 a.u., "3 conf"), gives 0.44 MHz and does worse than the large anisotropy k = 8.65 (0.236 MHz; different C6iso and point set). Already at k = 0.95 the calculated state is about 0.9 MHz off at 0.9 G (p. 3).

**Literature.** k = 0.63 is Ref. [30]'s older "2 conf" method [C-001]; its attribution to [24] is not borne out by the preprint (C-04). Ref. [30] itself concludes the small anisotropy "allows for reproducing bound-level energy measurements" [C-001].

**Authors' strongest reply.** The claim is one of sufficiency, k = 0.625 matches a published value (the companion's "2 conf"), and the k ≈ 1 misfit comes mainly from fields below 3.3 G (p. 4; at k = 0.95 the other points give 0.19 MHz). This supports "a small anisotropy can reproduce the energy", but not agreement with the headline values of both cited predictions, [24] and [30].

**Alternatives.** C6iso, the short-range form and the C12 branch are held fixed; C6iso and k are never varied independently.

**Standard practice.** Fit k (with C6iso) and state which predictions agree (P-7, P-12, P-25).

**Strongest reading.** With C6iso = 2250 a.u. and |C6ani| tuned to about 3.3 a.u., the model follows the branch to about 0.1 MHz RMS. A value of 5.2 a.u. does not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 4, Figs. 2c, 3; C-001
- **Would settle it:** a joint fit of C6iso, C6ani and C12 to all 43 points with intervals.
- **Summary:** A tuned k ≈ 0.63 fits; the authors' current prediction k = 1 does not.

### D-07: large anisotropy not required

**Check.** A small-anisotropy solution with the lower RMS exists (Fig. 3, D-01), which is enough for "not required by our data". It is not excluded, as D-05 says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows from the existence of the k ≈ 0.63 solution.

## Group D summary

- Verdicts: 6 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
