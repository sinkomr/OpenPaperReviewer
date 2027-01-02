# Group E: decay analysis

Method used here: the two beam-off traces were digitized from Fig. 3b (one median point per image column) and refitted with relative-error weighting. Decay 1 is 916–2112 s; decay 2 is 2402–3345 s. Digitizing loses the 0.1 s sampling, so values are good to perhaps 10–20%.

### E-01: two components from exponential fits

**Claim (verbatim).** "Single-exponential fitting revealed distinct fast and slow components, while a double-exponential model provided a more comprehensive description of the full decay behavior." (Abstract)

**Internal evidence.** Fig. 4 shows that one exponential fails and that two, with fixed times, follow the data. Refit of decay 1 with free times gives 43 and 195 s (paper 33.5 and 190.35), with rms relative residual 0.082 (one exponential: 0.18). A stretched exponential with offset, exp[−(t/τ)^β] with β = 0.50 and τ = 22 s, fits equally well (0.083) with one parameter fewer. Fit windows, goodness of fit and uncertainties are not reported.

**Literature.** The cited works use exponential forms for photocurrent decay [C-008, C-010, C-011]; persistent currents are also analysed with stretched exponentials [C-012].

**Alternatives.** A continuum of time constants (distributed traps) gives the same curve; nothing excludes it.

**Standard practice.** Compare decay laws, fit freely, give uncertainties (P-7, P-18).

**Strongest reading.** The decays are non-exponential and a two-exponential sum is a good empirical description; two distinct processes are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4; C-012
- **Would settle it:** decays at several temperatures showing two separately activated rates.
- **Summary:** Two exponentials fit, but so does a single stretched exponential.

### E-02: longer time constants after the second exposure

**Claim (verbatim).** "the fast and slow characteristic time constants increased from 33.50 to 40.64 s and from 190.35 to 282.29 s, respectively, indicating prolonged recovery dynamics under repeated irradiation." (Abstract)

**Internal evidence.** The values agree between abstract, text and Fig. 4. Decay 2 starts when the current leaves the compliance limit, runs about 940 s and sits on a large offset (about 8 nA), so offset and slow time are strongly correlated. Free two-exponential refits on equal windows from the start of each decay give (fast/slow, s): first 500 s, 40/226 then 37/226; 700 s, 35/169 then 30/147; 900 s, 37/182 then 46/301; full record, 43/195 then 50/373. The sign and size of the change depend on the window. On the second decay the paper's fixed pair fits about as well as the free pair. Stretched-exponential parameters change much less (τ 22 → 25 s, β 0.50 → 0.45). One device, one decay per condition, no uncertainties.

**Literature.** Not needed.

**Alternatives.** The different start (from a clipped current), shorter record and offset can change fitted times without any change in trap kinetics.

**Standard practice.** Window-sensitivity test and uncertainties (P-3, P-7).

**Strongest reading.** Recovery after the second exposure was plainly incomplete, and fits to the full records return larger times; an increase of the time constants is not robust.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 3, 4
- **Would settle it:** repeated exposures on several diodes, each decay recorded for the same long duration, with fit uncertainties.
- **Summary:** Fitted increase depends on the fit window; only incomplete recovery is clear.

## Group E summary

- Verdicts: 0 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
