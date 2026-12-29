# Group C: Band selectivity and frozen-phonon calculation

Values below were read from the embedded figure images (±0.01 meV²/THz for PSD markers; ±1 px for band offsets).

### C-01: no γ peak near 3.1 THz

**Check.** In Fig. 3b the γ points from 2.75 to 3.5 THz are about 0.07, 0.03, 0.00 and 0.05 meV²/THz, within the scatter of that spectrum above 2 THz (up to 0.16). The β point at 3.25 THz is 0.28 (P-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The γ spectrum shows nothing above its own scatter near 3.1 THz.

### C-02: β/γ ratio 2.3 ± 0.5

**Claim (verbatim).** "a root sum squared (RSS) oscillation magnitude over 2 times larger for the β band compared to the γ band (2.3 ± 0.5)" (p. 3)

**Internal evidence.** RSS = sqrt(Σ PSD Δf). Over 2.75–3.5 THz (Δf = 0.25 THz) the digitised points give β 0.41 meV and γ 0.19 meV, ratio 2.1, consistent with the quoted value. Over 3.0–3.5 or 3.25–3.5 THz the ratio is 2.6 or 3.0. No noise floor is subtracted: with the mean off-peak level removed (β 0.046, γ 0.063 meV²/THz), β is 0.35 meV and γ is zero, so the denominator is consistent with noise alone.

**Literature.** Not applicable.

**Alternatives.** The measured γ "magnitude" is what noise gives, so the ratio is set by the γ noise level of this run as much as by coupling.

**Standard practice.** An uncertainty with a stated origin, a noise estimate, and repeat runs (P-3, P-10, P-12). None is given; the origin of ±0.5 is not stated.

**Strongest reading.** β responds near 3.2 THz and γ does not above its noise. Because the γ value is at the noise level it acts as an upper limit on γ, which favours the authors' "over 2" as a rough lower bound (β with its noise floor removed, 0.35 meV, over γ as measured, 0.19 meV, is 1.8). So "about 2 or more, from one run per band" stands; the value and error bar 2.3 ± 0.5 are not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; p. 3
- **Would settle it:** repeated β and γ runs with a noise-floor estimate, quoting γ as an upper limit.
- **Summary:** The denominator is consistent with noise and the error bar has no stated basis.

### C-03: β/α ratio 3.2 ± 0.2

**Claim (verbatim).** "a stronger amplitude-mode response for the β than the α band [Fig. 3(c)], with an over 3 times larger RSS oscillation magnitude (3.2 ± 0.2)" (p. 3)

**Internal evidence.** The low-fluence spectra have Δf = 0.333 THz, so 3.0–3.5 THz holds two points: β 0.01 and 0.44, α 0.02 and 0.01. These give ratio about 3.5 (a trapezoidal integral over 3.0–3.67 THz gives 2.8; the paper does not say how it integrates). Adding the next point at 3.67 THz (β 0.05, α 0.07) gives 2.1; taking 2.67–3.67 THz gives 2.0; the 3.33 THz point alone gives 5.8. The β signal is essentially one point. α is at its noise level throughout.

**Literature.** Not applicable.

**Alternatives.** Window choice: the window differs from the one used for β/γ (2.7–3.5 THz), without explanation (P-11). Noise in α sets the denominator.

**Standard practice.** As C-02. An uncertainty of ±0.2 (6 %) is much smaller than the change produced by moving the window by one bin.

**Strongest reading.** β shows a peak near 3.3 THz at low fluence and α shows none above noise. The number 3.2 ± 0.2 is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; p. 3
- **Would settle it:** the ratio for several windows with noise floor and repeat-run scatter.
- **Summary:** The ratio moves from about 2 to 6 with the window, far more than the quoted ±0.2.

### C-04: highly band-selective coupling, factor over 2

**Claim (verbatim).** "We find this coupling to be highly band-selective, differing by a factor of over 2 even between bands with dominant V-3d character." (abstract)

**Internal evidence.** In CsV3Sb5 the contrast is visible by eye: β has a peak at 3.25–3.33 THz and γ and α do not (Figs. 3b,c). The β/γ pair, the only V-3d pair measured, rests on one high-fluence data set per band, taken with different probe polarizations. In KV3Sb5, β and γ show comparable power near 3.3 THz (E-03).

**Literature.** Band-dependent coupling in CsV3Sb5 is reported from static ARPES [C-001].

**Alternatives.** Different signal-to-noise per polarization; run-to-run differences in pump overlap or spot. No repeat or common internal reference is shown. The 1.3 THz peak appears in both bands, which argues against a gross excitation mismatch.

**Standard practice.** Repeats and an uncertainty on the ratio (P-10, P-15).

**Strongest reading.** In CsV3Sb5 at these fluences, the β band oscillates near 3.2 THz more strongly than γ (and α); the data suggest, but do not quantify firmly, a factor of 2 or more.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b,c, 4b,d
- **Would settle it:** repeated, interleaved LH and LV runs giving β and γ amplitudes with uncertainties.
- **Summary:** The CsV3Sb5 contrast is visible but the factor lacks noise treatment and replication.

### C-05: frozen-phonon DFT reproduces the results

**Claim (verbatim).** "We reproduce these results with frozen-phonon density functional theory calculations" (abstract)

**Internal evidence.** The inset offsets, after the axis correction in C-06, are about 2.1 (α), 6.8 (β), 2.6 (γ) and 2.0 meV (δ), giving β/α = 3.2, β/γ = 2.6, β/δ = 3.4, which reproduces the text's 3.18, 2.56 and 3.38. β/γ agrees with 2.3 ± 0.5 and β/α with 3.2 ± 0.2. However, β and α are evaluated at E_F, γ and δ at about −0.28 eV (the highlighted boxes), while the β band was measured by a linear fit over about −0.18 to −0.09 eV (Fig. 2b) (P-17). The fit window for γ and α is not stated. The paper says the shifts are read "for regions where we can identify the calculated bands with those observed by our ARPES measurements" (p. 3), but does not say why β can be identified at E_F rather than in its measured window. The main panel shows that CDW-to-CDW+A1g shifts change strongly with energy near the gaps.

**Literature.** The mode is matched to the displacement pattern of [30] [C-002]. CDW stacking changes the calculated mode spectrum in these compounds [C-005]; the structure used is in the unsupplied SM.

**Alternatives.** Agreement could depend on the chosen energies; nothing in the main text excludes this.

**Standard practice.** Shifts evaluated in the measured window, with the frozen amplitude and settings stated (P-17, P-18). The amplitude is not stated, so only ratios can be compared.

**Strongest reading.** At the momenta and energies chosen, the calculation gives a larger β shift than α, γ or δ, with ratios close to the measured ones. It is not shown that this holds where the bands were measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2b, 3d; p. 3
- **Would settle it:** shift versus energy for each band over the fitted windows.
- **Summary:** Ratios agree, but theory is sampled at E_F and −0.28 eV, not where the β band was measured.

### C-06: energy scale of the frozen-phonon insets

**Claim (verbatim).** "the resulting band shifts in the highlighted regions are shown in the panels to the right." (caption of Fig. 3d)

**Internal evidence.** The α and β insets are labelled −0.15, −0.05, 0.05 eV; measured against these labels the offsets are 21 and 68 meV. The γ and δ insets are labelled −0.29 to −0.27 eV and give 2.6 and 2.0 meV. With these labels β/γ would be about 26 and β/δ about 34, against 2.56 and 3.38 in the text. In the main panel the β pair near E_F is separated by only about 10 meV or less, and the highlighted boxes are about 30 meV tall, matching an inset range of about 30 meV, not 300 meV. The α and β tick labels are therefore too large by a factor of 10 (likely −0.015, −0.005, 0.005 eV) (P-8, P-19).

**Literature.** Not applicable.

**Alternatives.** Wrong γ/δ labels instead: excluded by the main panel.

**Standard practice.** One consistent, correct energy scale.

**Strongest reading.** The offsets and quoted ratios are consistent once the α and β labels are divided by 10.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3d main panel and insets; p. 3 ratios
- **Would settle it:** corrected tick labels.
- **Summary:** α and β inset energy labels appear ten times too large.

## Group C summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Contradicted
- Claims that other groups depend on: C-04
- Registry changes made in this phase: C-06 added for the inset labelling
