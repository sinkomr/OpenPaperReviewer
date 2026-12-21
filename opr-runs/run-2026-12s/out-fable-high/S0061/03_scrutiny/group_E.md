# Group E: ac susceptibility and spin dynamics

Passages re-read: p. 7; Fig. 6 cropped at 500 dpi (panels (a), (b), (e)–(h)); Fig. 4(c) and Fig. 5(a) for comparison.

### E-01: An additional magnetic state below T_N

**Claim (verbatim).** "These features suggest the presence of an additional magnetic state, below TN, which may be associated with spin canting or short-range correlations." (p. 7; Fig. 6(a)–(c))

**Internal evidence.** At 1000 Oe, χ′ peaks at ≈ 19 K with a hump near 18 K, where χ″ has a sharp peak (Fig. 6(a)); at 3000 and 5000 Oe the hump becomes the main peak in both. The feature is clear. The field direction for the ac data is not stated; the shape (χ′ → 0 at low temperature) matches H ∥ c.

**Literature.** None cited.

**Alternatives.** The dc data place the c-axis metamagnetic boundary at 0.1–0.5 T just below T_N (Fig. 4(c), 15 and 18 K; Fig. 5(a)). A temperature sweep at a dc field of 1000–5000 Oe crosses that boundary one to two kelvin below T_N, and it moves down in temperature as the field rises, as the hump does. A first-order boundary with coexisting domains gives exactly a dissipative χ″ peak. This needs no additional state, canting or short-range order, and the paper does not test it (P-7, P-22).

**Standard practice.** Overlay of the ac feature on an H–T phase diagram from the dc data; ac data in zero dc field as a baseline, which is not shown.

**Strongest reading.** In a dc field of 0.1–0.5 T a dissipative feature occurs one to two kelvin below T_N. The simplest reading is the crossing of the metamagnetic boundary seen in the dc data.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(a)–(c); Fig. 4(c); Fig. 5(a)
- **Would settle it:** the ac anomaly temperatures plotted on the H–T diagram of the dc metamagnetic transition, plus ac data at zero dc field.
- **Summary:** The hump and χ″ peak are real, but they sit where the known metamagnetic boundary is crossed, and nothing shows a separate state.

### E-02: Peak height falls and peak shifts with frequency

**Check.** Fig. 6(e) shows the χ′ peak at 3000 Oe falling from ≈ 1.62 (1 Hz) to ≈ 0.76 emu Oe⁻¹ mol⁻¹ (273 Hz), and Fig. 6(f) the χ″ peak moving from ≈ 17.5 K (1 Hz) to ≈ 17.8 K (273 Hz). The 93 Hz curves agree in height with Fig. 6(b), a separate temperature sweep (χ′ ≈ 0.9, χ″ ≈ 0.34). Above ≈ 18.7 K all frequencies coincide.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The frequency dependence of height and position is plain in Fig. 6(e), (f) and consistent with Fig. 6(b).

### E-03: Slow relaxation, possibly glassy

**Claim (verbatim).** "The frequency-dependent shift in the peak suggests the presence of slow-relaxation dynamics in the system, possibly glassy behaviour." (p. 7)

**Internal evidence.** The dynamics are slow: the response changes by a factor of two between 1 and 273 Hz (E-02). From Fig. 6(g) the shift is 0.25 K between 1 and 29 Hz, so the relative shift per decade is 0.25/(17.51 × 1.46) ≈ 0.010.

**Literature.** [C-004] gives the usual reading of this number: about 0.005 for canonical spin glasses, 0.01–0.05 for cluster glasses, and "≈ 0 is often reported" for long-range ordering. A value of 0.010 is at the boundary and does not by itself indicate a glass.

**Alternatives.** Domain-wall or phase-front motion in the coexistence region of a first-order metamagnetic transition gives a strongly frequency-dependent, dissipative response with a small temperature shift (see E-01). The system has no chemical disorder that the paper identifies, orders with a sharp specific-heat peak, and shows the feature only in an applied dc field. No zero-dc-field frequency scan, ageing or memory measurement is reported.

**Standard practice.** Frequency dependence in zero dc field, a comparison of the shift with the reference ranges, and time-dependent measurements (P-26, P-7).

**Strongest reading.** Slow (sub-second) magnetic dynamics exist at 3000 Oe just below T_N. "Possibly glassy" is a hedge that the data neither support nor exclude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6(e)–(g); C-004
- **Would settle it:** frequency scans at zero dc field and an ageing or memory test.
- **Summary:** Slow dynamics are shown; the relative peak shift of about 0.010 per decade is borderline and domain dynamics at the metamagnetic boundary explain it equally.

### E-04: Relaxation time from the critical-slowing-down fit

**Claim (verbatim).** "corresponds to the spin relaxation time" (p. 7; the sentence continues "τ0 ∼ 4.82 × 10−9 s"; Fig. 6(g), (h) print Tg = 17.26 ± 0.01 K and zν = 4.497)

**Internal evidence.** The five points of Fig. 6(g), read as (17.51 K, 1 s), (17.57, 0.33), (17.64, 0.14), (17.72, 0.075), (17.76, 0.03), reproduce the paper's line: a straight-line fit of log f against log(Tf/Tg − 1) with Tg = 17.26 K gives zν = 4.55 and τ0 = 4.2 × 10⁻⁹ s. So the arithmetic is right. Three problems remain. (1) The fit does not constrain τ0. Repeating it with other Tg values gives, with the residual sum of squares in brackets: Tg = 17.0 K, zν = 7.9, τ0 = 9 × 10⁻¹³ s (0.020); 17.2 K, 5.3, 5 × 10⁻¹⁰ s (0.019); 17.26 K, 4.55, 4 × 10⁻⁹ s (0.019); 17.4 K, 2.7, 1.4 × 10⁻⁶ s (0.024). Fits of equal quality span six orders of magnitude in τ0, so "± 0.01 K" on Tg and three or four significant figures on τ0 and zν do not describe the uncertainty (P-3, P-4, P-10). (2) The fitted frequencies are not the ones in the legend. The points in Fig. 6(h) have log f ≈ 0, 0.48, 0.85, 1.11, 1.46, that is 1, 3, 7, 13 and 29 Hz; the legend of Fig. 6(e), (f) lists 1, 3, 13, 29, 93 and 273 Hz. A 7 Hz point appears that is not in the legend, and 93 and 273 Hz are left out without comment (P-15, P-20). (3) τ is taken as 1/f, not 1/(2πf) as in [C-004], which changes τ0 by a factor of 6.

**Literature.** [C-004] gives the power law with "τ =1/2πf" and typical ranges.

**Alternatives.** Not applicable: the question is whether the number is determined.

**Standard practice.** A fit with all three parameters free and their joint uncertainty, over at least three to four decades of frequency (P-26).

**Strongest reading.** The χ″ peak moves by 0.25 K between 1 and 29 Hz. No value of τ0 or zν follows from that.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6(e)–(h); C-004
- **Would settle it:** peak temperatures at all measured frequencies, a joint three-parameter fit with confidence intervals, and data over a wider frequency range.
- **Summary:** Refitting the five plotted points shows equally good fits for τ0 from about 1e-12 s to 1e-6 s as Tg is varied by 0.4 K, and the fitted frequencies do not match the legend.

### E-05: Nanosecond relaxation and cluster-like dynamics

**Claim (verbatim).** "The nanosecond-scale relaxation time is consistent with the slow collective magnetic dynamics in the system. This supports the possibility of cluster-like dynamics under the applied field, in close proximity to the AFM transition." (p. 7)

**Internal evidence.** The inference rests entirely on τ0 from E-04.

**Literature.** [C-004] puts cluster-glass τ0 in "the range 10−7 to 10−10 s" and canonical spin glasses at 10⁻¹²–10⁻¹³ s, and adds that the consensus on such ranges "is often contradictory". A τ0 of 5 × 10⁻⁹ s would fall in the cluster range, but the data allow values on both sides of it (E-04).

**Alternatives.** As in E-03: dynamics of domains at a first-order boundary.

**Standard practice.** As E-04 (P-26).

**Strongest reading.** None beyond E-03: slow dynamics exist; their microscopic time scale and nature are not determined.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-04
- **Basis:** paper: p. 7, Fig. 6(g), (h); C-004
- **Would settle it:** a τ0 with a defensible uncertainty (see E-04), and frequency scans at zero dc field.
- **Summary:** The inference depends on a τ0 that the fit does not determine.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
