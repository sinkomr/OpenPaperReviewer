# Group B: FMR parameters

### B-01: Reduced Meff

**Check.** All Meff values in Tables 1 and 2 (543 to 958 emu/cc) lie below 1400 emu/cc, and a Kittel recomputation of the 21 GHz points of Fig. 2A with γ = 1.98·10⁷ s⁻¹Oe⁻¹ gives about 980, 830, 675 and 550 emu/cc, also all below. The cause is not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 2A
- **Summary:** Every extracted Meff is well below the bulk value.

### B-02: Meff of the two references

**Claim (verbatim).** "value of Meff extracted from each dataset shown in Figure 2a are reported in Table 1" (Sec. 2, p. 4; Fig. 2A, Table 1)

**Internal evidence.** From Eq. 1, 4πMeff = (2πf/γ)²/H − H. At 21 GHz in Fig. 2A, green (legend Si/Au/Co/Au), H = 2.92 kOe, gives Meff ≈ 978 emu/cc; black (legend Si/Co/Au), H = 4.06 kOe, gives ≈ 548 emu/cc. Table 1 gives Si/Co/Au = 958 and Si/Au/Co/Au = 543, the reverse. Reading error is about ±15 emu/cc against a 415 emu/cc difference. Fig. 3A and Table 2 agree with Table 1 for Si/Au/Co/Au.

**Literature.** No outside source is needed.

**Alternatives.** Either the Fig. 2A legend is swapped, or Table 1 and Fig. 3A assign the wrong values.

**Standard practice.** Figures and tables must name the same samples (P-9).

**Strongest reading.** Both Meff values exist in the data; which reference has which is unclear.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2A, Fig. 3A, Table 1
- **Would settle it:** The raw resonance fields with sample names.
- **Summary:** Fig. 2A assigns the two reference Meff values opposite to Table 1.

### B-03: Linear linewidths

**Check.** Three of the four series are close to linear. The 10 nm Au-spacer series scatters by up to about 0.15 kOe about its line, many times its error bars. Linearity is expected of Gilbert-like damping from several origins, so it does not single out spin pumping (P-12).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2B
- **Would settle it:** Residuals of the fits, and a thickness dependence that separates pumping from other damping.
- **Summary:** Data are roughly linear, but this does not identify spin pumping, and one series scatters widely.

### B-04: Damping values and their uncertainties

**Claim (verbatim).** "The correspondent numerical values are listed in Table 1." (Sec. 2, p. 5; Table 1)

**Internal evidence.** Unweighted linear fits to the points of Fig. 3B (read to about ±0.02 kOe) give α = 16.9±0.4 (reference), 57±3 (6 nm), 110±12 (10 nm) and 91±1 (22 nm), in units of 10⁻³. Table 1 gives 99.8±1 for 10 nm and quotes ΔH0 = 115±106 Oe for the same fit: an intercept that uncertain over 7 to 21 GHz implies a slope uncertainty of several Oe/GHz, that is δα of order 10·10⁻³. The 6 nm film has the same mismatch (ΔH0 = 57±37 Oe with α = 56.7±0.1).

**Literature.** No outside source is needed.

**Alternatives.** A weighted fit could move the central value, but cannot reconcile δα of 0.1 to 1·10⁻³ with these intercept uncertainties.

**Standard practice.** Quote the covariance-based slope uncertainty and state the weighting (P-3, P-7).

**Strongest reading.** The central values for the reference, 6 nm and 10 nm are roughly right, with about 10% uncertainty for 10 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1, Table 2, Fig. 2B, Fig. 3B
- **Would settle it:** The fit covariance, weights and raw linewidths.
- **Summary:** Uncertainties on α are far too small for the scatter and the quoted intercept errors, about tenfold for the key 10 nm film.

### B-05: Large intercept from scatter

**Check.** Two points of the 10 nm series lie well off the line and the fitted intercept is 115±106 Oe, so the large value is not significant. The same scatter also limits α (B-04), which the paper does not carry forward, and no cause for the scatter is given.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2B, Table 1
- **Would settle it:** A repeat measurement of the 10 nm series.
- **Summary:** Scatter explains the uncertain intercept but also makes α uncertain.

### B-06: Damping of the 22 nm film

**Claim (verbatim).** "1T’-MoTe₂(22)/Au(5)/Co(5)/Au(5) 632 ± 20 99.8 ± 0.11" (Table 2, p. 7)

**Internal evidence.** Table 2 gives α = 99.8±0.11 for 22 nm, the same central value as the 10 nm row. Fig. 3C plots that film at about 91 (±1), and a fit to the Fig. 3B points gives 91±1. With Table 2's ΔH0 = 60 Oe, α = 99.8 would put ΔH at 21 GHz at 1.39 kOe; the plotted point is 1.28 kOe, and α = 91 gives 1.27 kOe.

**Literature.** No outside source is needed.

**Alternatives.** None: the figure and the linewidths agree with each other.

**Standard practice.** Tables must match figures (P-9).

**Strongest reading.** α of the 22 nm film is about 91·10⁻³.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2, Fig. 3B, Fig. 3C
- **Would settle it:** A corrected table.
- **Summary:** The tabulated 22 nm damping disagrees with the paper's own figure and linewidths.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04
- Registry changes made in this phase: none
