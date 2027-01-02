# Group A: Material, band structure and carriers

### A-01: Weyl points in the Te valence band

**Check.** Fig. 1D shows the crossings near -0.2 and -0.36 eV. Published GW calculations also find multiple Weyl nodes in Te [C-001], though on lines and points described differently. The paper computes no monopole charge; that gap bears on B-07 and D-04, not on the existence of crossings.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1D; C-001
- **Summary:** The calculation shows the crossings; no chirality or Chern number is computed.

### A-02: Hole densities of the batches

**Check.** Source data for Fig. 1E give 2.22e18 (B1-2) and 3.20e17 cm^-3 (B2-17) at 2 K, matching the text. The Hall traces (Fig. S2) were not available.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1E
- **Summary:** Source data of Fig. 1E give 2.22e18 and 3.20e17 cm^-3 at 2 K.

### A-03: Fermi levels of the three batches

**Claim (verbatim).** "are approximately -35 meV, -9 meV, and -2.4 meV, respectively." (Results, pp. 3-4)

**Internal evidence.** Recomputed: n = 2.3e18, 3.1e17, 4e16 cm^-3 give 35.3, 9.3 and 2.4 meV. The text's own SdH density for B2 (7.8e17 cm^-3) gives 17 meV, not 9.

**Literature.** m* = 0.18 m0 appears in the cited group's work [C-009]. The Te valence band is not an isotropic parabola: it has a camel-back form with splitting from k_z [C-002].

**Alternatives.** SdH and Hall densities differ by 2.5 for B2, described as comparable.

**Standard practice.** A band-model fit or a stated uncertainty would be normal (P-3, P-16).

**Strongest reading.** The ordering B1 deeper than B2 deeper than B3, with E_F tens of meV or less below the valence-band top.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 3-4; C-009; C-002
- **Would settle it:** E_F from the Te k.p dispersion fitted to the measured SdH frequencies, with uncertainties.
- **Summary:** The arithmetic is right; the isotropic parabolic model and SdH densities put absolute values in doubt.

### A-04: Two SdH frequencies from a dumbbell Fermi surface

**Claim (verbatim).** "reveals two frequencies for each sample when B // I // c-axis, consistent with the dumbbell-shaped hole Fermi surface of tellurium" (Results, p. 5; Fig. 2D)

**Internal evidence.** Fig. 2D shows 8.3/12.5 T (B2-14) and 21.5/27.6 T (B1-4). The FFT insets show closely spaced, barely resolved peaks.

**Literature.** With the k.p parameters quoted in [C-002] the saddle depth is about 1 meV, so at E_F of 9 to 35 meV neck and belly areas differ by roughly 15 % or less (this review's estimate). The measured ratios are 1.5 and 1.28.

**Alternatives.** Beating, spin splitting, or window effects in the FFT.

**Standard practice.** Angle dependence of both frequencies and a window test would fix the assignment.

**Strongest reading.** Two FFT components appear; their assignment to neck and belly is plausible, not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 2D; C-002
- **Would settle it:** Angle-dependent SdH frequencies compared with the k.p Fermi surface.
- **Summary:** Split FFT peaks are shown, but the published k.p model predicts a smaller neck-belly split.

### A-05: Nontrivial Berry phase and Weyl fermions from SdH

**Check.** Fig. S3 was not available and ref. [33] (which carries a correction notice) was not read. A Berry phase in SdH would not by itself place a Weyl node inside the Fermi surface.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 4, Fig. S3 not available
- **Would settle it:** The missing supplementary item named above.
- **Summary:** The phase analysis is only in the supplement and in a cited work not read.

### A-06: Log-periodic oscillations in B3

**Check.** Fig. 1H shows peak and dip positions of B3-27 linear on a log B scale over about three periods. The same phenomenon in Te is reported by the cited work (abstract only read) [C-010]. Background subtraction is not described.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 1F-H; C-010
- **Summary:** Fig. 1H shows extrema spaced evenly in log B over a few periods, as reported before in Te.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03, A-04
- Registry changes made in this phase: splits or merges: none
