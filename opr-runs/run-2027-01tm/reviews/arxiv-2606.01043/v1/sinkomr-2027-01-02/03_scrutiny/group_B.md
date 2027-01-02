# Phase 3: Group B, Resistivity and Hall effect

### B-01: Electron-phonon dominance
**Claim (verbatim).** "The comparatively small value of γ suggests that electron-phonon scattering dominates the transport behavior over the measured temperature range." (Sec. IV, Eq. 2; also Abstract)

**Internal evidence.** From the fitted values: at 240 K, β e^(−θ/T) = 1.2601 × 0.693 = 0.87 Ω and γT² = 3.006×10^-5 × 57600 = 1.73 Ω. At 100 K the two are 0.52 and 0.30 Ω; at 10 K they are 0.0002 and 0.003 Ω. The T² term is therefore two thirds of the temperature-dependent part at 240 K. The residual R0 = 6.69 Ω is at least 72 % of R at every temperature.

**Literature.** None cited for this step.

**Alternatives.** A T² term at high temperature need not be electron–electron scattering; a Bloch–Grüneisen form for phonons, which is linear above about θ, was not tried. γ (Ω K^-2) and β (Ω) have different units, so the smallness of γ says nothing about relative size.

**Standard practice.** Compare the terms in ohms over the fit range, try a Bloch–Grüneisen model, and give parameter uncertainties and correlations (P-11).

**Strongest reading.** In this parametrization the exponential term exceeds the T² term only between about 20 and 155 K, and disorder scattering (R0) is the largest contribution at all temperatures.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV, Eq. 2 parameters; Fig. 4a
- **Would settle it:** A Bloch–Grüneisen plus T² fit with uncertainties and a plot of each term.
- **Summary:** The paper's own fit gives a T² term larger than the exponential term above about 155 K and below about 20 K; the residual term dominates everywhere.

### B-02: Upturn temperature and anomaly
**Check.** An upturn of about 0.04 (axis units) is present, but the minimum read from the enlarged panel is at 13 ± 3 K. The same paragraph says no anomaly is seen, while the data (not the fit) show step-like departures near 48–64 K and 110–128 K that deserve a sentence or a repeat measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** State the minimum temperature and show a second cooling curve.
- **Summary:** The resistivity minimum in Fig. 4a is near 13 K, not 25 K.

### B-03: Origin of the upturn
**Claim (verbatim).** "may arise from enhanced surface-state contributions and quantum interference effects associated with WAL [35, 36]" (Sec. IV)

**Internal evidence.** No measurement isolates the cause.

**Literature.** Lu and Shen [C-003] attribute the low-temperature conductivity drop in topological insulators to electron–electron interaction, with antilocalization acting the other way. Ning et al. [C-004] report an upturn below about 25 K in Bi2Te3 nanowires; their paper concerns antilocalization in magnetoconductance. [36] was not opened.

**Alternatives.** Electron–electron interaction in a disordered metal; weak localization of bulk carriers.

**Standard practice.** A logarithmic or √T analysis at zero and finite field would separate these.

**Strongest reading.** The upturn exists; its origin is not determined. The wording is hedged ("may"), so no conclusion depends on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003; paper: Sec. IV
- **Would settle it:** ρ(T) below 30 K at several fields.
- **Summary:** Antilocalization raises conductivity on cooling, so it cannot produce the upturn; no test of the alternatives is made.

### B-04: Hall sign and linearity
**Check.** Fig. 4b (H∥c) is a standard Hall measurement and is linear with positive slope. The Hall geometry used for H∥ab (Fig. 4c) is not described; see G-07.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c
- **Summary:** Antisymmetrized Hall traces are linear with positive slope.

### B-05: Hole density
**Claim (verbatim).** "Hall measurements confirm hole-type carriers with carrier density of the order of 10^21 cm−3" (Abstract; Sec. IV, Fig. 4d)

**Internal evidence.** n = B/(e ρxy) = 9 T / (1.602×10^-19 C × 3.7×10^-8 Ω·m) = 1.52×10^27 m^-3, matching Fig. 4d (1.50–1.54).

**Literature.** Order of magnitude is ordinary for Sn-based tellurides; no source needed.

**Alternatives.** A single-band reading of a two-carrier system could bias the value; the linear ρxy and the order-of-magnitude wording make this harmless.

**Standard practice.** No uncertainty or sample count is given (P-10, P-11), which the order-of-magnitude wording tolerates.

**Strongest reading.** The claim as written, resting on the H∥c data.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4b,d
- **Summary:** For H∥c, 3.7 µΩ·cm at 9 T gives 1.5×10^21 cm^-3.

### B-06: Comparison of density
**Check.** [37] (= [45]) reports "bulk carrier concentrations of few 10^19 cm-3" and n-type carriers [C-001], against 1.5×10^21 holes here. [8] and [24] were not opened and may be comparable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001
- **Would settle it:** Quote the values being compared.
- **Summary:** The one cited work opened, [37], reports n-type Bi2Se3 at a few 10^19 cm^-3, some fifty times lower.

### B-07: Temperature trend of density
**Claim (verbatim).** "While nh decreases gradually with increasing temperature for H ∥ c, an opposite trend is observed for H ∥ ab, indicating anisotropic transport behavior" (Sec. IV, Fig. 4d)

**Internal evidence.** H∥ab values at 2, 3, 5, 10 K are 2.94, 3.83, 3.61, 3.67×10^21 cm^-3: not monotonic, with one 30 % jump between 2 and 3 K. The H∥c change is 3 % (1.542 to 1.497), comparable to the ripple on the ρxy traces of Fig. 4b.

**Literature.** None needed.

**Alternatives.** Contact or geometry effects in the H∥ab configuration; noise for H∥c.

**Standard practice.** Error bars and repeat sweeps (P-11).

**Strongest reading.** The two configurations give Hall-like slopes differing by about a factor of two. Between the end points H∥ab does rise (2.94 to 3.67) while H∥c falls, almost all of it in one step from 2 to 3 K; no gradual opposite trend is established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c,d
- **Would settle it:** Repeat sweeps with error bars and a drawing of the H∥ab contacts.
- **Summary:** H∥ab is higher at 10 K than at 2 K, opposite to H∥c, but through one jump and non-monotonically; no steady opposite trend is shown.

## Group B summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-05
- Registry changes made in this phase: none
