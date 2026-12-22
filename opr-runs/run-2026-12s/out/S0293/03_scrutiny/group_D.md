# Group D: Non-linearity and memory window

### D-01: b as non-linearity measure

**Check.** From Eq. S2 the relative term is sinh(bV)/(bV) - 1 = (bV)^2/6 + ..., increasing in b for b > 0.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. S2
- **Summary:** Mathematically correct.

### D-02: Recipe medians of b

**Claim (verbatim).** "log10 (b) differs systematically across recipes, with medians of 0.405 for HfOx Ny , −0.068 for TiOx /AlOy , and −0.742 for TiOx" (S5.2, p. 32; Fig. 4(d))

**Internal evidence.** Figs. 4(d), S14(c): below log10 b = -0.68 the histograms are narrow discrete spikes ending abruptly. There b < 0.21 and at 0.5 V bV < 0.105, so the non-linear term is below (bV)^2/6 = 0.2%. 45.5% and 60.7% of TiOx/AlOy and TiOx branches are there, including the TiOx median.

**Literature.** Sinh forms are used for memristor I-V [20], [22] (not opened).

**Alternatives.** For nearly ohmic data a and b are nearly degenerate (mainly ab is fixed), so b is likely to reflect quantisation, noise, optimiser bounds or starting values. The spikes are consistent with that; the fit settings are not given.

**Standard practice.** Parameter uncertainty or identifiability (P-17).

**Defence (Phase 7).** Page 32 says lower-b branches are "more nearly linear", which keeps the ordering of stacks but does not make the TiOx median a measured curvature.

**Strongest reading.** The fraction of branches that are essentially linear differs strongly between stacks, as does b where it is above the split.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(d), S14; Eq. S2
- **Would settle it:** Fit uncertainties on b, optimiser settings, and a fit to reference resistors.
- **Summary:** Linear-regime b values look like fit artefacts, so medians there are not curvature values.

### D-03: Electroformed population

**Claim (verbatim).** "Distributions of fitted log10 (b) for electroformed memristors without compliance current hit." (Fig. 4 caption, p. 7)

**Internal evidence.** The red-region examples (Fig. S14b) are straight lines up to 4 mA at 0.5 V (about 120 Ohm). The lower-b subset has Roff/Ron of 1.0004-1.013 even at 3 V (S5.3).

**Literature.** None needed.

**Alternatives.** Shorted or hard-broken devices (the second block has no compliance limit) would look like this; so would a metallic low-resistance state. No screen separates them.

**Standard practice.** Flag and count failed devices (P-15).

**Defence (Phase 7).** The paper splits at log10 b = -0.677, calls the lower-b branches nearly linear and reports them separately (p. 32; Fig. S16b), and draws the memory-window trend from the higher-b subset (p. 7, Fig. 4e). The effect on the medians is judged in D-02.

**Strongest reading.** Branches coded as conducting without a compliance hit; many show no measurable switching.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S14(b), S16(b); S5.3
- **Would settle it:** Counts and a database flag for devices that are linear, low-resistance and non-switching across all sweeps.
- **Summary:** The "electroformed" set includes nearly ohmic, non-switching branches that are not screened for shorts.

### D-04: Voltage dependence of Roff/Ron

**Claim (verbatim).** "the higher-b subset shows clearer recipe and |Vmax | dependence in Roff /Ron , whereas the lower-b subset in Figure S16(b) remains near unity." (p. 7, Fig. 4(e))

**Internal evidence.** Figs. 4(e), S16 show the trend, with medians 1.01-1.07 at 0.5 V rising to 1.4-3.15 at 3 V for higher b. Roff is defined as the larger of two values, so the ratio is at least 1 by construction; the typical window is small (pooled median log10 ratio 0.0386).

**Literature.** Read at 0.2 V matches [C-001].

**Alternatives.** Noise raises a max/min ratio, but not with this steady voltage trend. Selecting on b selects curved branches.

**Standard practice.** Spread is shown as IQR (P-9).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(e), S16; C-001
- **Summary:** The plotted medians show the stated contrast.

### D-05: Memory window interpretation

**Claim (verbatim).** "These trends reinforce the interpretation of Roff /Ron as a memory window governed by both applied voltage and resistance state" (p. 7)

**Internal evidence.** Voltage dependence is shown. Resistance state is not a variable in Fig. 4(e) or S16; the split is on b. The ratio is between branches of one sweep, with no retention or repeat-cycle test.

**Literature.** [38], [39] not opened.

**Alternatives.** Volatile hysteresis or drift within a sweep gives the same ratio.

**Standard practice.** Retention or cycling for a memory window.

**Strongest reading.** Sweep hysteresis at 0.2 V grows with sweep amplitude.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; S5.3
- **Would settle it:** Ratio binned by initial resistance, with a retention read.
- **Summary:** Resistance-state dependence and memory are not tested.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: none