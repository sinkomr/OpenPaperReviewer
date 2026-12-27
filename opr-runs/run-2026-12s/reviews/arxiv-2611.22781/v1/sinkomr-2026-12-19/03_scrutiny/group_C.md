# Group C: ac susceptibility and dynamic scaling

### C-01: Peak shifts with frequency

**Check.** Fig. 3(a): seven frequencies from 1 to 999 Hz, peak near 46.5 K; at 32 K χ′ falls from 5.9 to 4.9 ×10−6 emu/Oe between 1 and 999 Hz; the curves coincide above about 50 K. The peak moves to higher T with f, by about 1 K over three decades (Fig. 3c readings, 46.41 to 47.40 K, ± 0.03 K). The method for locating a peak on 1 K-spaced data is not given (P-24), but the shift is visible directly in the plot.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3(a) shows the χ′ peak moving up by about 1 K from 1 to 999 Hz.

### C-02: Peak shift indicates a spin glass

**Claim (verbatim).** "Such a frequency-dependent peak shift indicates the presence of a spin-glass state in Ni0.45 FGT." (Sec. III.C, p. 4)

**Internal evidence.** Fig. 3(a) only. A frequency-dependent peak of χ′ is shown by spin glasses, cluster glasses and blocked superparamagnets alike; the frequency dependence is the starting point of the classification, not its end.

**Literature.** Standard; the paper itself goes on to classify with the size of the shift (C-03, C-04).

**Alternatives.** Cluster glass, superspin glass, superparamagnetic blocking, domain-wall dynamics.

**Standard practice.** Frequency shift plus scaling and non-equilibrium tests (P-8, P-13, P-25). The paper adds these.

**Strongest reading.** The χ′ peak shows glassy slowing down, which is compatible with a spin-glass state and with a cluster glass.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Depends on:** C-01
- **Basis:** paper: Fig. 3(a)
- **Would settle it:** The classification tests treated in F-01.
- **Summary:** A frequency-dependent peak shows glassy freezing; it does not by itself separate spin glass from cluster glass.

### C-03: δTf = 0.0072

**Check.** From the Fig. 3(c) readings, δTf = (47.40 − 46.41)/(46.41 × log10 999) = 0.99/(46.41 × 2.9996) = 0.0071, against 0.0072 quoted: agrees. The value rests on two end points; if each Tf has ± 0.1 K (not stated), δTf = 0.0072 ± 0.0007. No uncertainty is given. Which Tf is used in the denominator (1 Hz, 46.4 K, or the dc 45.5 K) changes the value by 2% (0.0073 against 0.0071).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Depends on:** C-01
- **Basis:** paper: Fig. 3(a), Fig. 3(c), Eq. 1
- **Summary:** Recomputed 0.0071 from the plotted Tf values; uncertainty (about 10%) not stated.

### C-04: Comparison with canonical δTf values

**Check.** 0.0072 lies between the quoted 0.0045 to 0.01. The quoted literature values come from [40]–[42] and could not be opened (ref_40.md); no verdict rests on them. The comparison says "comparable"; it does not by itself exclude a cluster glass (the range cited for cluster glasses in the literature is above this, but I did not open a source for that range).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Depends on:** C-03
- **Summary:** 0.0072 lies within the quoted 0.0045 to 0.01; the literature values are unverified.

### C-05: τ0 = 2×10−13 s and zν = 8.1

**Claim (verbatim).** "the τ0 and zν are obtained to be 2×10−13 s and 8.1 respectively" (Abstract; Sec. III.C, p. 4; Fig. 3b)

**Internal evidence.** Fig. 3(b), read at 600 dpi: seven points; the drawn line has slope −8.5 ± 0.3 and passes through log τ = +0.02 ± 0.03 at log t = −1.683. (1) Extended to log t = 0 that line gives τ0 = 10^(0.02 − 8.5 × 1.683) = 5×10−15 s; with slope exactly 8.1 through the same point, 2.5×10−14 s. The printed τ0 = 2×10−13 s would need log τ = +0.9 at log t = −1.683, which the line does not show. (2) A least-squares line through the seven plotted points gives zν = 9.3 and τ0 = 3×10−16 s. (3) The fit has three free parameters (τ0, zν, TSG); TSG is not reported (the plotted t values imply 45.3 ± 0.1 K), and no uncertainties are given. The lever arm is short: log t covers only −1.68 to −1.34, and τ0 is extrapolated 1.3 to 1.7 decades beyond it, so a change of 1 in zν moves log τ0 by about 1.5. A grid over TSG (40 to 46.3 K) with Tf noise of ± 0.05 K leaves zν anywhere from 3 to 50 and τ0 over tens of decades at nearly equal fit quality: the pair is not constrained by these seven points. (4) τ = 1/f is used; the convention τ = 1/(2πf) shifts τ0 by a factor 0.16 (0.8 decade) with the same data.

**Literature.** The power law is the standard scaling form [43]. The stated ranges (zν 4 to 12; τ0 10−12 to 10−13 s) are claimed in C-06 and not opened.

**Alternatives.** The Vogel-Fulcher form fits equally well over three decades of frequency (C-08), which is a known ambiguity; the data cannot choose.

**Standard practice.** Parameters with uncertainties, TSG and fit range stated, ideally with a wider frequency range (P-3, P-9, P-11, P-24). None of these is given.

**Strongest reading.** The power-law fit gives zν of order 8 to 9 and a τ0 far below the 10−7 to 10−10 s quoted for cluster glasses; the printed 2×10−13 s is not reproduced by the plotted line and has no uncertainty.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-01
- **Basis:** paper: Fig. 3(b) (line slope and intercept read at 600 dpi); Sec. III.C p. 4
- **Would settle it:** The fit with TSG, uncertainties and covariance, and τ0 from the plotted line, over a wider frequency range.
- **Summary:** Plotted line implies τ0 ≈ 10−14 to 10−15 s, not 2×10−13 s; zν and τ0 are unconstrained without TSG or errors.

### C-06: Ranges for canonical and cluster glasses

**Check.** The paper states zν = 4 to 12 for spin glasses, τ0 = 10−12 to 10−13 s for canonical and 10−7 to 10−10 s for cluster glasses, citing five sources [19, 44–47], none opened here. The numbers match the commonly quoted values in this literature, from recollection; confidence is Low.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Ranges are the commonly quoted ones; the cited sources were not opened.

### C-07: Parameters "well within" the canonical range

**Claim (verbatim).** "The obtained values of these characteristic parameters lie well within the range associated with a canonical spin glass." (Abstract; Sec. III.C)

**Internal evidence.** Of the parameters: δTf = 0.0072 is inside 0.0045 to 0.01 (C-03, C-04). zν = 8.1 lies inside 4 to 12, but that range covers spin glasses generally, not canonical ones only (C-06). τ0 is inside 10−12 to 10−13 s as quoted, but see C-05. Ea/kBT0 = 1.88 is below the 2 to 3 quoted and is described in the text as "around" that range, not "well within" (C-09). α is fine (C-10). So the abstract's "well within" is not what the text says.

**Literature.** C-06.

**Alternatives.** The same values are compatible with a cluster glass at the edge of the canonical range.

**Standard practice.** Compare with ranges for both classes and show the quantity that separates them with an uncertainty (P-14, P-16, P-25).

**Strongest reading.** The parameters are compatible with canonical-spin-glass ranges, with δTf in the middle of the quoted 0.0045 to 0.01 (above three of the four listed alloys) and Ea/kBT0 slightly below the quoted range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.C p. 4, Abstract
- **Would settle it:** Uncertainties on all parameters.
- **Summary:** Values are compatible with the quoted ranges; "well within" is not what the text itself says for Ea/kBT0.

### C-08: Vogel-Fulcher parameters

**Claim (verbatim).** "yields Ea /kB = 81 K and T0 = 43 K" (Abstract; Sec. III.C, p. 4; Fig. 3c)

**Internal evidence.** Fig. 3(c), read at 600 dpi: Tf = 46.41, 46.60, 46.64, 46.70, 46.80, 47.00, 47.40 K (± 0.03 K) for 1 to 999 Hz. The x axis is 1/log10(f0/f); its values (0.0785 to 0.1033) imply log10 f0 = 12.7, i.e. f0 ≈ 5×1012 Hz, which the text never states. My refit of the read points with Eq. 4 (natural log) and f0 = 5×1012 Hz gives Ea/kB = 81 K and T0 = 43.6 K, so the printed values are reproduced once f0 is known. The result depends on f0 almost linearly: for log10 f0 = 9, 12, 14, 16 the fit gives Ea/kB = 36, 72, 102, 137 K and T0 = 44.7, 43.8, 43.2, 42.7 K with rms residual 0.078 to 0.091 K, i.e. equal fit quality. With Tf noise of ± 0.05 K and log10 f0 from 9 to 16, Ea/kB spans 39 to 132 K (5th to 95th percentile) and Ea/kBT0 spans 0.9 to 3.1. T0 is robust (42.7 to 44.6 K). The line in the figure is within the scatter of the points, whose residuals are about 0.09 K, larger than the ± 0.03 K reading error.

**Literature.** [48] is the source of the form; its use is standard. The strong coupling of Ea and f0 is a property of the form itself (derived above).

**Alternatives.** Power law (C-05) fits as well.

**Standard practice.** State f0 (or fix it by a physical argument), give uncertainties and show the sensitivity (P-3, P-4, P-11, P-24). Not done.

**Strongest reading.** T0 ≈ 43 to 44 K (about 1.5 to 3 K below Tf) is established; Ea/kB is 81 K only for f0 ≈ 5×1012 Hz, an unstated choice, and is otherwise undetermined by the data.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-01
- **Basis:** paper: Fig. 3(c) (values read at 600 dpi); Eqs. 3 and 4
- **Would settle it:** Stating f0 and the fit uncertainty, and showing Ea/kBT0 for a range of f0.
- **Summary:** T0 = 43 to 44 K is robust; Ea and Ea/kBT0 follow from an unstated f0 and span 39 to 132 K and 0.9 to 3.1.

### C-09: Ea/kBT0 = 1.88 "around" 2 to 3

**Claim (verbatim).** "Ea /kB T0 is estimated to be 1.88, which again lies around the range 2-3, expected for canonical spin glasses [51, 52]" (Sec. III.C, p. 4)

**Internal evidence.** 81/43 = 1.88: recomputed. 1.88 is below 2, so "around" is right and the abstract's "well within" (C-07) is not. As shown in C-08 the value follows from f0 and spans 0.9 to 3.1 over the f0 range at equal fit quality, so it cannot discriminate. The sources [51, 52] for the 2 to 3 range were not opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** C-08
- **Basis:** paper: p. 4; Fig. 3(c)
- **Would settle it:** Ea/kBT0 with uncertainty and the f0 used.
- **Summary:** 1.88 is arithmetically right and just below 2 to 3, but it follows from an unstated f0 and is not constrained.

### C-10: Tholence α = 0.055

**Check.** (45.5 − 43)/45.5 = 0.055: recomputed with the dc Tf. With the 1 Hz ac Tf = 46.4 K it is 0.073. Either value lies in the range typically quoted for spin glasses, from recollection ([49, 50] not opened); confidence Low. The use of the dc Tf in an expression about ac-derived T0 is a mild inconsistency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** α recomputes to 0.055 (0.073 with ac Tf); the cited range was not opened.

## Group C summary

- Verdicts: 5 Supported, 5 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-05, C-08, C-09 (F-01)
- Registry changes made in this phase: none
