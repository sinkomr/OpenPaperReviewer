# Group B: Composition (SEM-EDS, XPS)

### B-01: More K at lower potential

**Claim (verbatim).** "EDS indicated greater K incorporation in lower-potential deposits" (Abstract)

**Internal evidence.** Fig. 3h gives Fe/K of 3.09 and 5.43 at +0.3 and +0.4 V against 1.25–1.41 at ≤+0.2 V. Table 2 (K/Fe 0.53 vs 0.85) and archived XPS (0.59 and 0.26 vs about 1.3) agree in direction. Within ≤+0.2 V there is no trend (Fe/K is 1.41 at −0.2 and 1.25 at +0.2 V).

**Literature.** Consistent with PB-to-PW reduction with K uptake reported for this bath [C-001].

**Alternatives.** Residual KCl could add K, but the films are rinsed and the step appears in three measurements.

**Standard practice.** One analysis per potential and standardless quantification (P-21, P-15); adequate for a step of this size.

**Strongest reading.** Deposits at ≤+0.2 V contain more K per Fe than those at ≥+0.3 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3h; paper: Table 2; paper: Table S2
- **Summary:** A clear step between ≥+0.3 V and ≤+0.2 V, corroborated by STEM-EDS and archived XPS.

### B-02: SEM-EDS ratio values

**Claim (verbatim).** "The EDS Fe/K ratio decreases from approximately 5.4 at 0.40 V to approximately 1.4 at −0.20 V (Figure 3h)" (Sec. 3.1)

**Internal evidence.** End values match Fig. 3h. From the pies, N/Fe is 39.4/8.6 = 4.6 at −0.2 V and 42.7/4.1 = 10.4 at −0.1 V, whereas hexacyanoferrates have N/Fe of at most 3. The +0.4 V pie (Fe 4.9, K 1.0) gives 4.6–5.2 within rounding, not 5.43 (which needs K = 0.90).

**Literature.** Not needed.

**Alternatives.** 10 kV standardless light-element quantification bias, or adventitious C and N; the substrate contribution is not discussed.

**Standard practice.** A check on a known compound (P-21).

**Strongest reading.** Fe/K falls steeply between +0.4 and +0.2 V; absolute values are semi-quantitative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–h
- **Would settle it:** EDS of a reference hexacyanoferrate under the same settings.
- **Summary:** Values match the figure, but the same quantification gives N/Fe of 4.6–10, so accuracy is doubtful.

### B-03: Surface K/Fe range across the series

**Claim (verbatim).** "Surface K/Fe ratios varied nonmonotonically from 1.129 to 1.322 across the series, corresponding to 52.95–56.94% K within the detected K+Fe population." (Abstract; Table 1)

**Internal evidence.** Table S2: +0.30 V has K 3.5, Fe 5.9 at.% (K/Fe 0.593, 37.2 % K); +0.40 V has K 1.2, Fe 4.6 (0.261, 20.7 % K). Table 1 gives 1.248 and 1.184. Section 3.2 itself states 0.593 and 0.261, and the survey discussion notes weaker K above +0.20 V. Recomputing all columns from the CSV reproduces Table 1 exactly at −0.20 and −0.10 V, and reproduces its N/Fe, C/Fe, O/Fe and element sums at the other five potentials from the single analysis there; only the K-derived columns at those five disagree (1.271, 1.129, 1.211, 1.248, 1.184 tabulated; 1.329, 1.292, 1.267, 0.593, 0.261 from the data).

**Literature.** Not needed.

**Alternatives.** The supplement calls the export earlier than the "updated four-analysis means". But the same export reproduces every other column, Sec. 3.2 says only 13 analyses are present, and SEM-EDS (Fig. 3h) and STEM-EDS show the K drop. No data supporting the tabulated high-potential K values are supplied. Table 1's N/Fe, C/Fe and O/Fe at +0.30 V (4.695, 8.390, 1.847) equal the single archived analysis exactly, which four new analyses would be very unlikely to do.

**Standard practice.** Values recomputable from supplied data (P-12, P-11).

**Strongest reading.** Surface K/Fe is about 1.26–1.33 from −0.20 to +0.20 V and falls to 0.59 and 0.26 at +0.30 and +0.40 V (single analyses).

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Sec. 3.2; paper: Table S2; paper: ancillary atomic_concentrations.csv
- **Would settle it:** The raw analyses behind Table 1, or a table corrected to the archived values.
- **Summary:** The archived analyses and the Sec. 3.2 text give K/Fe 0.59 at +0.3 V and 0.26 at +0.4 V; the series spans 0.26–1.33.

### B-04: K/Fe falls at high potential

**Claim (verbatim).** "K/Fe is approximately 1.26–1.33 between −0.20 and +0.20 V, then falls to 0.593 at +0.30 V and 0.261 at +0.40 V." (Sec. 3.2)

**Internal evidence.** Recomputed: means 1.262 and 1.322 (four analyses), single values 1.329, 1.292, 1.267, 0.593, 0.261. It conflicts with Table 1 (B-03), and the archived data side with this sentence.

**Literature.** Not needed.

**Alternatives.** Single-analysis scatter (about 0.1) is far smaller than the step.

**Standard practice.** Replication is thin above −0.10 V (P-15).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S2
- **Summary:** Recomputed exactly from the archived analyses.

### B-05: Four analyses per potential

**Claim (verbatim).** "Updated K/Fe ratios and K–Fe fractions are reported as mean ± sample standard deviation from four analyses per potential (n = 4)." (Table 1 caption)

**Internal evidence.** Table S2 and the CSV list 13 analyses (4, 4, 1, 1, 1, 1, 1). Section 3.2 says only 13 are present despite the reported count. Single analyses cannot yield the sample SDs tabulated for N/Fe, C/Fe, O/Fe at those potentials.

**Literature.** Not needed.

**Alternatives.** Unsupplied later analyses; none are provided, and the single-analysis values coincide with the Table 1 means for N/Fe, C/Fe and O/Fe.

**Standard practice.** n and SD traceable to data (P-15, P-18).

**Severity reason.** Sec. 3.2 itself states that only 13 analyses are present and that the tabulated uncertainties cannot support claims of significance; the effect of the wrong values is carried by B-03.

**Strongest reading.** n = 4 holds at −0.20 and −0.10 V only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.2; paper: Table S2
- **Would settle it:** The missing analyses, or removal of n and SDs where n = 1.
- **Summary:** Only 13 analyses exist in the supplied data: four at two potentials, one at each of five.

### B-06: Ratios above 1 are not a bulk formula

**Check.** With two Fe per formula unit, K2Fe[Fe(CN)6] gives K/Fe = 1. The alternatives listed are ordinary ones and are not claimed as established.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 3.2
- **Summary:** Ideal K2Fe[Fe(CN)6] has K/Fe = 1, so larger ratios need another explanation.

## Group B summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03
- Registry changes made in this phase: none
