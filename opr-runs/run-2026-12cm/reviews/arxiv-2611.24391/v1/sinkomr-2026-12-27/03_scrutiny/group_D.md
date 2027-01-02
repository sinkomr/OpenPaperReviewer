# Phase 3: Group D, Multichannel fits

### D-01: one term is not enough

**Check.** Refit of the digitized data with one Arrhenius term plus a free constant gives rms residuals of about 4.5–8 %, above the ±2 % reproducibility.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced by refit.

### D-02: second and third channel

**Claim (verbatim).** "Including a second channel extends the description to 300 K for GO-0.25 and approximately 120 K for GO-3, while a third channel is required to describe the GO-3 data up to 300 K." (Sec. 3.3.3, p. 12)

**Internal evidence.** The stated temperature limits describe partial sums of the Table 4 parameters. They do not test whether two channels refitted would do. A refit of digitized GO-3 data with κpl plus two terms (κpl = 0.096; 0.147 exp(−32/T); 0.423 exp(−410/T)) covers 4.5–300 K with rms 2.1 % and largest residual 4.1 % (above 250 K: 2.6 %), against rms 2.0 %, largest 4.4 % (above 250 K: 3.4 %) for the three-channel Table 4 set. An unweighted least-squares two-term fit gives rms 1.8 % but misses the highest points by about 5 %; the weighted set above removes that. Only about nine digitized points lie above 250 K. Re-optimizing all three terms with the same plateau lowers the rms only to 1.6–1.7 % (two terms: 1.7–1.85 %, independent re-digitization), all within the ±2 % reproducibility.

**Literature.** [41] uses the same three-channel form (C-002); it does not show necessity for these samples.

**Alternatives.** Three terms are one of several adequate forms.

**Standard practice.** Refit at each channel count and compare residuals against noise (P-17).

**Strongest reading.** A third term is needed only if the first two are held at the Table 4 values.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6, Table 4 (digitized and refitted; figures/refit_go3_go6.png)
- **Would settle it:** Refit the raw data with two and three terms and report residuals and parameter covariance.
- **Summary:** The paper's own GO-3 data are fitted to 300 K by two channels as well as by three.

### D-03: three channels reproduce the data

**Check.** Table 4 sets give rms residuals of 1.4 % (GO-6) and 1.8 % (GO-10) on digitized data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The fits reproduce the data.

### D-04: plateau term set to zero

**Check.** Correctly stated; the refit confirms a nonzero constant is equally compatible (D-06).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** An accurate statement of what the fit cannot show.

### D-05: the parametrization

**Claim (verbatim).** "The experimental data are described by a phenomenological multichannel model comprising a temperature-independent plateau term and two or three effective Arrhenius-type contributions" (Abstract)

**Internal evidence.** With Table 4 values the model tracks the digitized data with rms 1.4–2.0 % for GO-3, GO-6, GO-10 and about 1.6 % for GO-0.25. Sec. 3.3.1 says parameters were initialized from Arrhenius segments and refined over the full range; weighting and uncertainties are not given.

**Literature.** [41] uses this form on carbons (C-002); [38] not accessible (C-005).

**Alternatives.** Other forms fit as well (D-06).

**Standard practice.** Uncertainties and residual plots (P-17, P-3).

**Strongest reading.** The data can be represented by this form.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 6, 7, Table 4
- **Summary:** The model does describe the data, as a parametrization.

### D-06: characteristic temperature scales

**Claim (verbatim).** "characterized by distinct temperature scales ranging from a few to several hundred kelvin." (Abstract; Secs. 3.3.4, 5)

**Internal evidence.** Table 4 gives no uncertainties and is not the least-squares optimum of its own form: with κpl = 0, re-fitted three-term sets give rms 0.9 % (Table 4: 1.4–1.9 %), with E = 2, 37, 245 K (GO-6) and 2.2, 41, 460 K (GO-10). Refits of the digitized data: GO-6 with κpl = 0.074 and two terms (E = 17, 177 K) has rms 1.6 %; a power law plus one term (0.045 T^0.335 + 0.053 exp(−310/T)) has 0.95 %, better than the six-parameter Table 4 set (1.4 %). GO-10: three terms plus free κpl = 0.049 (E = 5, 44, 494 K) give 1.0 % against 1.8 %. Within fits of comparable quality (rms ≤ 1.25 × best or 2 %) the highest E ranges over roughly 100–2000 K (grid limit). E1 ≈ 2–3 K lies below the 4.5 K minimum, and E3 = 600–675 K above the 300 K maximum.

**Literature.** [41] reports near-universal E1 ≈ 23 K and ratios for carbons (C-002); the composite values do not follow them, which the paper does not discuss.

**Alternatives.** A weak power law, or a constant plus fewer terms, accounts for the same smooth monotonic curves.

**Standard practice.** Identifiability analysis (P-17). The paper says E should not be read as vibrational frequencies, but still reports distinct scales and their redistribution.

**Strongest reading.** Within the chosen form a few-, tens- and hundreds-of-kelvin spread does recur. Table 4 is one adequate set of effective parameters; the data do not single out its number of scales or their values.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 4, Figs. 6, 7 (digitized and refitted; figures/refit_go3_go6.png)
- **Would settle it:** Profile-likelihood or covariance analysis of the raw data for two, three and alternative forms.
- **Summary:** The scales are one non-unique choice of fit parameters; several are poorly constrained.

### D-07: low-energy term in GO-6 and GO-10

**Claim (verbatim).** "For GO-6 and GO-10, the low-temperature plateau is no longer resolved, and the fitted description includes a low-characteristic-energy contribution (E1 ≈ 2–3 K)." (Sec. 5, p. 17)

**Internal evidence.** Table 4 has E1 = 2.25, 2.6 K with κpl fixed at 0. The refit shows that a constant of about 0.05–0.07 W m⁻¹ K⁻¹ plus other terms fits as well, so this term is a choice of parametrization. The paper says E1 has limited constraint.

**Literature.** None.

**Alternatives.** A constant term, or a power law.

**Standard practice.** P-17.

**Strongest reading.** The Table 4 description includes such a term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.3.4, Table 4 (refit)
- **Would settle it:** Measurements to about 1 K.
- **Summary:** True of the chosen fit only; the limitation is partly stated.

### D-08: a third channel accompanying the increase

**Claim (verbatim).** "the moderate increase in κ from GO-0.25 to GO-3 (12–21%) is accompanied by the appearance of a third, high-energy channel (E3 = 600 K)" (Sec. 4.1, p. 15)

**Internal evidence.** GO-3 data are fitted by two channels plus the plateau (D-02), like GO-0.25. The appearance of a third channel is therefore produced by the choice of model, not required by the data.

**Literature.** None.

**Alternatives.** Two-channel GO-3 fit with rescaled amplitudes and energies (32 and 410 K vs 44 and 600 K for GO-0.25 with free plateau).

**Standard practice.** P-17.

**Strongest reading.** The Table 4 description of GO-3 has three terms, as the sentence says ("in the phenomenological description", Sec. 4.1); since two suffice, this does not show that anything appears in the material. The data do not contradict a three-term description, so the verdict is Unsupported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-02
- **Basis:** paper: Fig. 6, Table 4 (digitized and refitted)
- **Would settle it:** Joint refit of GO-0.25 and GO-3 with the same number of terms.
- **Summary:** Two channels suffice for GO-3, so a third channel is a model choice, not shown to appear.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-05, D-06
- Registry changes made in this phase: none
