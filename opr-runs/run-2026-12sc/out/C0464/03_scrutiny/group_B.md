# Group B: Spectroscopy

### B-01: Agreement of model and spectroscopy

**Claim (verbatim).** "Frequency-domain measurements show excellent agreement between experiment and the model for both mode-frequency dynamics and effective couplings." (Sec. I, p.1)

**Internal evidence.** Fig. 2 and Fig. 3a show points on or near the dashed curves over fU of about 4.242 to 4.397 GHz. Read from Fig. 3a at 300 dpi, the largest departures are a few tenths of a MHz, mostly in the Q-L points near the crossing. My own linear 3x3 model with the quoted couplings reproduces the plotted model curves to within about 0.2 MHz at most points checked.

**Literature.** Avoided-crossing spectroscopy compared with a circuit Hamiltonian is the usual method [C-002].

**Alternatives.** Agreement could reflect parameters fitted to the same data (see A-06); that limits what it verifies but not that the fit is good.

**Standard practice.** Residuals and uncertainties would be expected (P-3, P-17); their absence does not change what the plots show.

**Strongest reading.** A fitted model of the three-element system describes the measured mode frequencies and couplings well.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2, 3a
- **Summary:** The plotted data follow the model closely; no residuals are quoted.

### B-02: Coupling order above fUc

**Check.** Fig. 3a data show Q-U above Q-L for fU above the crossing near 4.251-4.253 GHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible directly in Fig. 3a.

### B-03: Q-U coupling at far detuning

**Check.** At 4.40 GHz the plotted value is about 7.85 MHz against gQ-C = 7.861 MHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches to plot precision.

### B-04: Q-L coupling at far detuning

**Claim (verbatim).** "and geffQ−L ≈ gQ−bus." (Sec. II, p.3-4)

**Internal evidence.** The dashed Q-L curve in Fig. 3a is about 0.45 MHz at fU = 4.40 GHz, about twice gQ-bus = 0.234 MHz. There are no Q-L data points above about 4.29 GHz, so 'we find' rests on the model. Calculation: at C-bus detuning about 161 MHz the mixing angle is gC-bus/161 = 0.091, so geff(Q-L) = |gQ-bus - gQ-C x 0.091| = |0.234 - 0.716| = 0.48 MHz, which agrees with the figure.

**Literature.** Coupler-mediated coupling adding to the direct coupling with opposite sign is the basis of tunable couplers [C-008].

**Alternatives.** A plot-reading error cannot account for a factor of two: the reading uncertainty is about 0.1 MHz.

**Standard practice.** P-12, P-13: the text should agree with its own curve.

**Strongest reading.** Q-L is small (below 0.5 MHz) at 4.40 GHz, but it is dominated by the coupler-mediated term, not the direct coupling.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a; Sec. II, p.2 (parameters)
- **Would settle it:** State the computed value of geff(Q-L) at 4.40 GHz.
- **Summary:** The paper's model gives about 0.47 MHz, twice gQ-bus.

### B-05: Couplings at the lower edge

**Claim (verbatim).** "At the lower edge of this region, the system reaches geffQ−L ≈ gQ−C and geffQ−U ≈ gQ−bus." (Sec. II, p.3)

**Internal evidence.** At fU = 4.240 GHz the Fig. 3a curves read Q-L about 7.4 MHz (gQ-C = 7.861) and Q-U about 1.0 MHz (gQ-bus = 0.234), a factor of about four for the second. The linear 3x3 model gives Q-U = 1.3 MHz there with one sign of gQ-bus and 0.8 MHz with the other. Data points stop near 4.242-4.244 GHz, where Q-U is about 2.7 MHz.

**Literature.** Same mediated-coupling picture as B-04 [C-008].

**Alternatives.** The approximation would become closer only at much larger detuning, outside the plotted region.

**Standard practice.** P-12, P-13.

**Strongest reading.** The hierarchy is inverted at the lower edge, with Q-L approaching gQ-C.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** Quote the model values at the stated frequency.
- **Summary:** Q-U is about 1 MHz at the lower edge, not gQ-bus = 0.234 MHz.

### B-06: Equal couplings at the critical point

**Check.** The Fig. 3a curves cross at 5.3 ± 0.2 MHz near fU = 4.251-4.253 GHz. A two-mode estimate gives sqrt((gQ-C^2 + gQ-bus^2)/2) = sqrt((61.79 + 0.055)/2) = 5.56 MHz, and the 3x3 model 5.3-5.6 MHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the figure and a simple estimate to within a few tenths of a MHz.

### B-07: Bus-mode shift from hybridisation

**Check.** For equal bare frequencies the lower normal mode is fbus - gC-bus = 4.238 - 0.0147 = 4.2233 GHz, as in the Fig. 2 inset (about 4.224 GHz).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Two-mode arithmetic matches the inset.

### B-08: Labelling of the critical frequency

**Check.** 4.238 + 0.0147 = 4.2527 GHz is the upper normal-mode frequency fU when the bare coupler is resonant with the bus. The bare coupler frequency fC at that point is 4.238 GHz. The symbol fCc should be fUc, as used elsewhere.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II, p.3
- **Would settle it:** Correct the symbol.
- **Summary:** The number is right for fU, not for the coupler frequency.

### B-09: Coincidence of critical dressing, inversion and equal couplings

**Claim (verbatim).** "Crucially, we find that the critical dressing coincides with an inversion of the spectral ordering and the equality of the effective couplings." (Sec. I, p.1; Sec. III, p.5)

**Internal evidence.** Fig. 4a puts the maximum of D at fU about 4.2525 GHz, the crossing in Fig. 3a is at 4.251-4.253 GHz, and Fig. 2 reaches fbus - gC-bus there. My 3x3 model puts D(full) = 48.5% at bare C-bus resonance (fU = 4.2527) and equal couplings within about 1 MHz below it.

**Literature.** Exchange of character at an avoided crossing is standard two-mode physics [C-003].

**Alternatives.** None needed: the coincidence is a property of the model that fits the data.

**Standard practice.** D is not measured; it is computed from the fitted model (P-10).

**Strongest reading.** Within about 1 MHz, the three features coincide at the C-bus resonance in the fitted model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3a, 4a
- **Summary:** The three features coincide to within about 1 MHz in the fitted model.

### B-10: Q-C coupling versus detuning

**Check.** Fig. 3a: the Q-U curve falls from about 7.85 MHz to the crossing value as the mode splitting closes to about 2 gC-bus = 29 MHz.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read directly from Fig. 3a.

### B-11: Q-bus coupling versus detuning

**Check.** The Q-L curve rises to the crossing value, but it starts near 0.47 MHz at 4.40 GHz, not at the direct coupling 0.234 MHz (B-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a
- **Would settle it:** Give the starting value.
- **Summary:** It rises to the crossing value from about 0.47 MHz, not from gQ-bus.

### B-12: Dominance of the local coupling

**Check.** In Fig. 3a the coupling to the C-like mode exceeds that to the bus-like mode on both sides of the crossing, given the exchange of labels below fUc.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with Fig. 3a on both sides of the crossing.

## Group B summary

- Verdicts: 8 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-04
- Registry changes made in this phase: none
