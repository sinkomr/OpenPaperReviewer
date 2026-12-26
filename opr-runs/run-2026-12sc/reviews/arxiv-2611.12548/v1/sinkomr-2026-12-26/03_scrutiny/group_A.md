# Group A: Device, transport and imaging method

### A-01: Prior imaging is limited

**Check.** Vu et al. imaged large square arrays by scanning SQUID and report ordered regions with domain walls at 1/2, 1/3, 1/4 (abstract) [C-007]; Hallen et al. imaged 1/2 and 1/3 in a wire grid [C-008]. Direct imaging of large-unit-cell states is not reported in either, so 'limited' stands. Runge and Pannetier [C-009], also real-space imaging near low rational fillings, is not cited.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 1; C-007; C-008
- **Summary:** Earlier imaging exists at low-denominator fillings; 'limited' is accurate.

### A-02: Oscillation period

**Check.** Φ0/a² = 2.068e-15 Wb / (5e-6 m)² = 82.7 µT and / (4.75e-6 m)² = 91.6 µT, matching the quoted 83 and 92 µT (P-2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2, Fig. S3
- **Summary:** Recomputed period agrees for both devices.

### A-03: Minima turn into maxima with current

**Check.** Fig. 1f shows the 1/4 and 1/3 minima becoming maxima between 94 and 130 µA, and a broad maximum near 2/5. The same current-driven reversal is reported in [C-010], [C-011] and [C-012].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e, f; C-010; C-011; C-012
- **Summary:** Seen in Fig. 1f and known from the cited work.

### A-04: Flux trapping in islands negligible

**Check.** Stan et al. give an expulsion field of about Φ0/W² [C-013]. With strip arms of W ≈ 2 µm (my estimate from Fig. S2; W is not stated) Φ0/W² ≈ 5e-4 T, about five times the largest field of roughly 1e-4 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 2, Fig. S2; C-013
- **Summary:** Width estimate puts the expulsion field well above the fields used.

### A-05: Protocol reproducibly yields configurations

**Claim (verbatim).** "This protocol reproducibly yields the commensurate vortex configurations presented in the main text."

**Internal evidence.** Fig. S4 compares three protocols and shows why field cooling is preferred. Fig. S6 shows repeated cooling at 1/4, 2/5 and 3/7: the 2/5 images are equivalent up to stripe orientation; the 1/4 and 3/7 images differ from cycle to cycle.

**Literature.** No cited source is relied on.

**Alternatives.** Quenched disorder or cooling history can select the pattern; S6b and S6c share much of their disorder, which is consistent with pinning.

**Standard practice.** The number of cycles per filling is not given, and no repeats are shown for 1/8, 1/5, 3/10 or 3/8 (P-3, P-5). No statement tests tip disturbance at 0.2 K beyond the absence of streaks (P-12).

**Strongest reading.** Field cooling yields ordered states far better than field sweeping, and reproducibly does so at 2/5.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S4, Fig. S6
- **Would settle it:** Repeated cool-downs at every reported filling, with the count and an order parameter for each.
- **Summary:** Repeats are shown for three fillings only and vary at two of them.

### A-06: Individual vortices resolved

**Check.** Figs. 2 to 4 show isolated plaquette-sized flux maxima, and vortex counting on the Fig. 3a image gives a density of 0.127 against 1/8.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2-4
- **Summary:** Single-plaquette flux maxima are plainly resolved.

### A-07: Fig. 2 images are from S2 and reproducible in S1

**Claim (verbatim).** "The images shown here were acquired in device S2 and are reproducible in device S1."

**Internal evidence.** Fig. 2(d) and Fig. S6(b) show the same vortex pattern plaquette for plaquette, with the same pale patches, the same dark spots at lower left and the same short horizontal streak (embedded images compared at full resolution; correlation of per-plaquette values 0.998, against 0.86 for the next closest f = 1/4 pair and below 0.6 for the others). The Fig. 2 caption assigns it to device S2; the Fig. S6 caption assigns all its images to S1. Two devices with different lattice constants and junctions cannot give the same scan, so at least one label is wrong.

**Literature.** Not applicable.

**Alternatives.** A common quenched disorder cannot explain it, because the devices are different chips. No other ordinary explanation produces identical scan streaks.

**Standard practice.** Panels offered as separate measurements must show different data (P-6). No other pair of image panels I compared shows this across devices.

**Strongest reading.** S1 reproduces the kinds of order seen in Fig. 2; which device recorded Fig. 2(d), and so whether f = 1/4 was imaged in S2 at all, cannot be told from the paper.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2d, Fig. S6b, Fig. S6 caption, Sec. S8
- **Would settle it:** A statement of the device and scan for every panel, and, if Fig. 2(d) is from S1, an S2 image at f = 1/4 or removal of the cross-device statement for that filling.
- **Summary:** Fig. 2(d), labelled S2, is the same image as Fig. S6(b), labelled S1.

### A-08: Simulated field profiles

**Check.** The modulation trend follows from the model, but the colour bars of Fig. S5(g-i) read "Bz (mT)" with values of about 20-60. For f = 1/2 on a 5 µm cell the mean field is 0.5 Φ0/a² = 41 µT, so the unit is evidently µT. The statement about weakening modulation is unaffected.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. S5g-i
- **Would settle it:** Corrected units on the colour bars.
- **Summary:** The trend holds; the field unit is wrong by a factor of 1000.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: none
