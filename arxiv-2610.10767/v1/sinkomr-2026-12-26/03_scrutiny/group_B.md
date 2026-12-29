# Group B: Measurement and analysis

### B-01: loss from TLS fit

**Claim (verbatim).** "We measure the dielectric loss tangent of these films at ∼ 4 − 7 GHz using superconducting niobium microstrip resonators and extract the loss by fitting the temperature-dependent resonant frequency to a two-level-system model." (Abstract)

**Internal evidence.** Eq. 1 and one fit (Fig. 2) are shown. This review evaluated Eq. 1 at f0 = 5.50 GHz, tan δ = 4.64e-4, F = 1: minimum -0.31e-4 at 0.12 K and 2.57e-4 at 1.7 K, against about -0.30e-4 and 2.58e-4 read from the green curve. The figure, equation and quoted fit value agree, and the fit evidently took F = 1.

**Literature.** Sun et al. use the same expression [C-002].

**Alternatives.** A temperature-dependent shift from quasiparticles is excluded by a cut at high temperature; see B-03.

**Standard practice.** Fits for the other five recipes are not shown, so the low-loss fits, where the signal is smallest, cannot be inspected (P-4).

**Strongest reading.** The stated method was applied and the example fit is self-consistent. Resonator frequencies span 4.5 to 6.5 GHz inside a 4 to 7 GHz sweep.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 1, Fig. 2; C-002
- **Summary:** Eq. 1 reproduces the plotted fit and quoted value.

### B-02: TLS dominance

**Claim (verbatim).** "The dominant loss mechanism at the frequencies and temperatures used in these measurements is resonant absorption by two-level systems (TLS), as described in Section III." (Sec. IV, p. 3)

**Internal evidence.** Fig. 2 shows the frequency minimum and logarithmic rise expected of TLS. No quality factor, readout power or power dependence is reported, so the TLS part is never compared with the total loss.

**Literature.** TLS dominance in amorphous dielectrics at millikelvin temperatures is widely found [C-001].

**Alternatives.** Power-independent loss (conductor, radiation, non-TLS dielectric) does not show in the frequency shift and would not be seen.

**Standard practice.** Qi against power and temperature normally accompanies such a statement.

**Strongest reading.** The reported tan δ is the TLS contribution inferred from the frequency shift. That it is the dominant total loss is likely but not shown here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, Fig. 2
- **Would settle it:** Internal quality factor against readout power for each recipe.
- **Summary:** The frequency shift isolates TLS loss; total loss is not reported.

### B-03: temperature window

**Claim (verbatim).** "Measurement temperatures were bounded at ∼ 0.1 K by the base temperature of our ADR and ∼ 1.5 K where frequency shifting becomes dominated by kinetic inductance changes induced by Cooper-pair-breaking." (Sec. III.A, p. 3)

**Internal evidence.** In Fig. 2 points are excluded from about 1.25 K, not 1.5 K, and no rule for the cut is given. Read from the figure (±0.05e-4), data minus fit is 0 at 1.25 K, about -0.14e-4 at 1.5 K and -0.55e-4 at 1.7 K.

**Alternatives.** Residual quasiparticle shift inside the window would lower fitted tan δ. Extrapolating the 1.7 K deviation with exp(-Δ/kT), Δ/k = 16 K (bulk Nb, assumed; the Tc of the e-beam top layer is not given), gives about 2e-6 at 1.25 K. The TLS rise from 0.5 to 1.25 K is 1.7e-5 for tan δ = 6e-5 and 2.8e-5 for 1.0e-4. So the bias at the window edge is at most about 11% of that rise for the best films, and less in a full fit. It cannot account for the differences of 2.5 and 4.5 times between biased and unbiased films. A lower Tc would raise it.

**Standard practice.** State the cut rule and show the fit is stable when it is varied (P-4).

**Strongest reading.** A window was used that removes the visible downturn; its upper end in the example is near 1.25 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2, Sec. III.A
- **Would settle it:** Refit every resonator with the upper cut moved from 0.9 to 1.3 K, or add a Mattis-Bardeen term with a measured Tc.
- **Summary:** Exclusion starts near 1.25 K in Fig. 2 and no cut rule is stated.

### B-04: sweep-rate effect

**Claim (verbatim).** "We found, however, the impact on tan δ measurements between our standard 15-minute sweeps and those of ∼ 1 hour to be < 3%, so long as upward and downward temperature sweeps were included in the fits." (Sec. III.A, p. 3; Fig. 2 caption)

**Internal evidence.** No slow-sweep data or numbers are shown. Fig. 2 shows up and down sweeps separated by up to about 0.3e-4 near 0.2 to 0.3 K, roughly a tenth of the total shift. The quoted σ for four recipes (1.0 to 1.4%) is smaller than the 3% bound, and the sweep-rate effect is not in σ.

**Alternatives.** Thermometer lag; averaging both directions cancels it to first order, as the authors do.

**Strongest reading.** A test was made with the stated outcome; it is not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III.A, Fig. 2
- **Would settle it:** Show fitted tan δ from 15 min and 1 h sweeps of the same resonators.
- **Summary:** The comparison data are not shown.

### B-05: resonators as independent measurements

**Claim (verbatim).** "Each resonator on a sample provides an independent measurement of tan δ." (Sec. III.B, p. 3)

**Internal evidence.** Resonators on one chip share the deposition, the chip and the cooldown. They are independent reads of one film, not of one recipe. The paper says some recipes used more than one sample but not which, nor how many depositions, nor whether each value used three or four resonators. σ is therefore mostly on-chip scatter (1.0 to 8%), without run-to-run, thermometry, F or cut-off contributions.

**Alternatives.** Run-to-run drift of the deposition tool.

**Standard practice.** State chips and depositions per recipe (P-7). Paik and Osborn repeated one recipe months apart [C-001].

**Strongest reading.** The quoted σ describes resonator-to-resonator scatter, as the Table I note says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.B, Table I note
- **Would settle it:** Chips, depositions and resonator count per recipe, and one repeated deposition.
- **Summary:** Independent within a chip only; recipe replication is not stated.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
