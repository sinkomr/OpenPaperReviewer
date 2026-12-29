# Group C: Arch-size statistics

### C-01: Large arches for constrained grains

**Claim (verbatim).** "crosses, six-lobed, and high-µr grains exhibit a marked over-representation of large clogging arches (Fig. 3(b))." (Results, p. 3; Fig. 3b; Supplement S2, S3)

**Internal evidence.** Fig. 3c (high mu_r) and Fig. S2 (six-lobed) show large arches in simulation, and Fig. S3 shows a steeper <n>(w/d). Supplement S2 says experimental arch-size distributions are omitted for lack of data, so for crosses there is one snapshot.

**Literature.** Not applicable.

**Alternatives.** A snapshot chosen for illustration does not show a frequency.

**Standard practice.** P-16: how snapshots were chosen is not stated.

**Strongest reading.** Holds for simulated high-mu_r and six-lobed grains.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; Supplement S2, S3
- **Would settle it:** Arch-size histograms for the experimental crosses and disks.
- **Summary:** Quantified for simulations, only snapshots for experimental crosses.

### C-02: Arch-size distribution scalings

**Claim (verbatim).** "the data for varying w/d collapse onto two distinct scalings, with − ln(pn ) ∼ n2 for µr = 0, and − ln(pn ) ∼ n for µr = 1." (Results, p. 3; Fig. 3c)

**Internal evidence.** Read from Fig. 3c: mu_r = 0 points rise from about 3.3 at n = 6 to 9.7 at n = 10 (local slope about 2.1, a factor 1.7 in n), with small-n points departing. mu_r = 1 points from about 4.4 at n = 8 to 9.2 at n = 17 give slope about 1.0. Above n of about 7 the points follow the two guides. pn = p f(n) uses p = 1/(<s>+1), which at mu_r = 1 is set by the start-up transient (S1). A constant p only shifts -ln pn, so a linear tail in n does not depend on it, though the slope on log-log axes does.

**Literature.** Not applicable.

**Alternatives.** An offset in -ln pn changes the apparent exponent; no fit with free offset is given. The authors' reply is Fig. 3c itself and the cutoff explanation for small n (p. 3): both trends are visible where n exceeds w/d.

**Standard practice.** P-3, P-8: fitted exponents with uncertainties and a stated fit window.

**Strongest reading.** At large n the data follow n^2 and n, over a factor below about 2.2 in n and without fitted uncertainties.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Supplement S1
- **Would settle it:** Fits of -ln f(n) with free offset over stated windows, using steady-state p.
- **Summary:** The two trends appear above n about 7, over narrow unfitted ranges.

### C-03: Gear arch-size scalings

**Claim (verbatim).** "Analogous shape-dependent scalings are observed for three-lobed and six-lobed gears (Supplementary Fig. S2)." (Results, p. 3; Fig. S2)

**Internal evidence.** Three-lobed points cover n = 3 to 5 with scatter of a factor of about 3 at n = 3. Six-lobed points follow the linear guide at large n. The supplement itself says "closer to" and notes the smaller sample.

**Literature.** Not applicable.

**Alternatives.** Any power between 1 and 2 passes through the three-lobed points.

**Standard practice.** P-19.

**Strongest reading.** Six-lobed gears are compatible with -ln pn ~ n at large n; three-lobed gears are undetermined.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S2
- **Would settle it:** More three-lobed clogs at larger w/d.
- **Summary:** Three-lobed data span n = 3 to 5, too little to identify a power.

### C-04: Arch size linear in width

**Check.** Both series in Fig. S3 follow straight lines over w/d of about 1.5 to 10. The text gives the high value as mu_r = 1 while legend and markers give 10; a labelling slip noted under Cosmetic points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. S3 shows clear linear trends.

### C-05: Arch size as controlling variable

**Claim (verbatim).** "the probability of clog formation is primarily controlled by the arch size n rather than w/d itself" (Results, p. 3-4; Fig. 3c)

**Internal evidence.** At n = 3 to 6, points for different w/d differ by up to a factor near 2 in -ln pn (read), and three w/d values are shown. At larger n they approach each other.

**Literature.** The restriction of arch span by the opening is the explanation offered, citing [39] [C-010], whose abstract treats arches as restricted random walks.

**Alternatives.** Since <n> is linear in w/d (C-04), n and w/d are correlated, which limits what a collapse can separate.

**Standard practice.** P-6.

**Strongest reading.** Above the geometric cutoff, pn at given n depends weakly on w/d.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Would settle it:** Collapse over a wider set of w/d with uncertainties.
- **Summary:** Collapse holds only for n well above w/d; small n depends on w/d.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
