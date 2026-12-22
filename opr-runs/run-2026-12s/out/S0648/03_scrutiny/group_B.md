# Group B: Landau-level spectroscopy

### B-01: Symmetry-broken spectrum

**Claim (verbatim).** "We resolve symmetry-broken states up to |νLL | = 14 and cyclotron gap up to at least |νLL | = 42" (p. 3; Fig. 1d,e; abstract)

**Internal evidence.** Fig. 1d shows a dense fan with incompressible lines, and Fig. 1e draws them with labels out to 46 and -42. The central region resolves consecutive integers (Fig. 2a shows each integer from -2 to 10 somewhere in 4.4-8 T). The labels in Fig. 1e are sparse, so the exact limit of 14 for symmetry-broken states was checked only approximately.

**Literature.** Interaction-split Landau levels at crossings are reported in thinner Bernal multilayers [C-003, C-005].

**Alternatives.** Spurious lines from the SET tip are not expected to follow integer slopes.

**Standard practice.** One device for this figure; D2 gives a partial second example (Fig. S2).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 1e, 2a
- **Summary:** Incompressible lines in the map and Wannier diagram support it; full degeneracy lifting is not tabulated.

### B-02: Sample quality and interactions

**Check.** Resolving broken-symmetry gaps beyond the single-particle degeneracy indicates low disorder and exchange effects. "Exceptional" is qualitative and no conclusion rests on it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Reasonable qualitative inference.

### B-03: Peaks interrupted at crossings

**Check.** Interruptions are visible in Fig. 1d,e, and crossings of sub-band levels producing them are reported in trilayer and tetralayer graphene [C-005, C-006].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the data and the cited multiband literature.

### B-04: Reconstructed chemical potential

**Claim (verbatim).** "the resulting values remain comparable to those obtained from d.c. chemical potential measurements." (p. 7 Methods; Fig. 1f)

**Internal evidence.** No d.c. chemical-potential data appear. Estimate from the figures: Fig. 1b averages roughly 1.5-1.7 x 10^-11 mV cm^2, so from n = -3 to 3 x 10^12 cm^-2 mu changes by about 90-100 meV. Fig. 1f spans about 225 meV. This uses an extrapolation of Fig. 1b beyond |n| = 1.4, so it is approximate, but the constant shifts added to negative traces would enlarge the span.

**Literature.** None needed.

**Alternatives.** A larger inverse compressibility at high field in gaps could account for part of the difference; magnetic field redistributes dmu/dn but should not double its integral.

**Standard practice.** The comparison should be plotted (P-15).

**Strongest reading.** Fig. 1f is a qualitative visualisation with an energy axis of unknown accuracy.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 1f, p. 7
- **Would settle it:** Plot integrated mu(n) from the unshifted data against the d.c. signal at one field.
- **Summary:** No d.c. data are shown, and the energy span looks about twice what the zero-field curve integrates to.

### B-05: Level assignment at crossings

**Claim (verbatim).** "This assignment enables us to determine, for each crossing in the measured spectrum, which two levels are brought into coincidence, and hence which states compete at the transitions." (p. 3; Fig. 1f)

**Internal evidence.** Fig. 1f is built by integrating dmu/dn, shifting some traces by a constant and setting negative regions to zero, precisely where the transitions are. Coloured bands and labels are drawn by hand. No B-dependent spectrum is calculated from the band model to test the labels. Around the crossing region (lower-field part, E near 0) red and blue bands overlap heavily.

**Literature.** Ref. [19] computes five-layer Landau spectra with a related model [C-001]; the paper does not overlay its own.

**Alternatives.** Another assignment of (b,0), (b,-1) and (B,1) splittings could fit; the mean-field parameters were chosen for best agreement.

**Standard practice.** Assignments are normally tested against a calculated spectrum (as in [C-005], [C-006]).

**Strongest reading.** The slopes separate dispersing (B,1)-like from nearly flat zeroth b-like levels.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, p. 7; C-005
- **Would settle it:** A calculated Landau spectrum from the fitted band model overlaid on Fig. 1d or 1f.
- **Summary:** The labels on a processed spectrum are not checked against any calculated Landau-level spectrum.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
