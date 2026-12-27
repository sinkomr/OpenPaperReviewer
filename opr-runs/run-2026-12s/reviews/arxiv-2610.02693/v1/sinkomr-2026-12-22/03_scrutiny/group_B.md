# Scrutiny, group B: Raman observables and processing

### B-01: representative spectrum features

**Check.** Fig. 2(b) shows a band from about 755 to 827 cm−1. The main-peak height is about 14 700 in panel (a) and 19 500 in panel (c); the paper does not say whether these are different spectra or pixels, which should be stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2
- **Summary:** Both features are visible in the plotted spectrum.

### B-02: hBN contribution is minor

**Claim (verbatim).** "Such a localized hBN contribution is therefore expected to contribute only modestly to A750−835 and is unlikely to account for the broad low-frequency responses observed here." (Sec. III B)

**Internal evidence.** One example band (Fig. 2b) is broad and flat-topped. No band shapes are shown for the other 43 specimens, including weak ones where a narrow 800 cm−1 line could be the whole integral.

**Literature.** Desrat et al. report the same 760–825 cm−1 broad band on rBN crystallites [C-001], which supports the shape argument. The claim that the hBN feature is weak rests on ref. 15, whose abstract (all that was read) does not mention it [C-005].

**Alternatives.** Narrow hBN-related or surface-activated mode: not excluded for weak specimens. Baseline-subtraction residue: the baseline algorithm is unstated (P-6). Another boron-containing phase on the source surface: not tested.

**Standard practice.** A reference spectrum of hBN on the same instrument and pipeline (P-4) is the ordinary control.

**Strongest reading.** For the specimen in Fig. 2, the low-frequency signal is a broad band like that reported for rBN, not a single narrow line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-001; C-005
- **Would settle it:** An AA′ hBN reference measured and processed identically, and A750−835 band shapes from weak- and strong-response specimens.
- **Summary:** The broad shape argues against a narrow hBN mode, but no hBN reference or other band shapes are shown.

### B-03: A750-835 as rBN-related measure

**Claim (verbatim).** "A750−835 is used as an absolute measure of rBN-related low-frequency Raman response, while allowing for a possible minor contribution from symmetry-activated hBN modes." (Sec. III B)

**Internal evidence.** The integration window brackets the observed band (Fig. 2b). The paper states that orientation, thickness, disorder and sampling affect the magnitude and that it is not a phase fraction.

**Literature.** Desrat et al. (preprint read) report a broad 760–825 cm−1 band and a high-energy tail on rBN crystallites, and leave the band's width and shape unexplained [C-001].

**Alternatives.** hBN modes (see B-02), baseline residue, and non-BN phases are possible contributors; none is measured. The wording 'rBN-related' and the stated allowance cover a minor hBN part.

**Standard practice.** Mapping one rBN and one hBN reference would fix the zero and the scale (P-3, P-4); useful, not required for the wording used.

**Strongest reading.** An operational descriptor tied by literature to a feature seen in rBN.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-001
- **Summary:** The window brackets the broad band reported for rBN, and the wording claims no phase fraction.

### B-04: tail and band as complementary observables

**Claim (verbatim).** "The independently defined A750−835 and Tfar high responses exhibit a strong correspondence across the full dataset, supporting their use as complementary rBN-related Raman observables." (Abstract)

**Internal evidence.** The two integrals use disjoint spectral regions. The paper says the tail is not uniquely rBN-specific. Digitizing Figs. 4 and 5 (by this review) gives a partial correlation of 0.82 between them at fixed A1367total, so common scaling does not explain the association.

**Literature.** Desrat et al. report both features on rBN crystallites and tentatively link each to a polar-mode frequency range, to be investigated further [C-001].

**Alternatives.** A shared baseline-subtraction error could move both together; the algorithm is not given (P-6). The low-side mirror window, a simple null for the residual integral, is not reported.

**Standard practice.** Report the same integral on the low-wavenumber side as a null, and state the baseline method.

**Strongest reading.** The two spectral features co-vary across this data set, consistent with a common structural origin, which the paper does not claim to identify.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5; C-001
- **Summary:** The two integrals use separate spectral regions and stay correlated after removing total-signal scaling.

### B-05: aggregation gives robust values

**Claim (verbatim).** "the hierarchical map-median/specimen-mean procedure provides a robust specimen-level representation of the Raman responses associated with each growth condition." (Sec. III G)

**Internal evidence.** r = 0.993–0.996 between mean and median of the same map values. The paper reports median map-to-map coefficients of variation of 0.47 and 0.41 and says the maps are not independent growth replicates.

**Literature.** Not applicable.

**Alternatives.** High mean–median agreement is expected when values span more than a decade across specimens, whatever the within-specimen scatter.

**Standard practice.** With nine locations and CV about 0.45, the standard error of a specimen mean is about 0.45/√9 = 15 %, if locations are independent. No figure shows it (P-2).

**Strongest reading.** Specimen rankings do not depend on whether mean or median of map values is used.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III G
- **Would settle it:** Error bars from the nine map medians on Figs. 3–6, and repeat growths of a few conditions.
- **Summary:** Mean and median of the same nine maps agreeing shows insensitivity to the estimator, not precision or reproducibility.

### B-06: large spatial heterogeneity

**Check.** The formula is given in Sec. III G. The values cannot be recomputed without the map data.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. III G
- **Summary:** A reported statistic consistent with the heterogeneous surfaces in Fig. 1; underlying values not available.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-05
- Registry changes made in this phase: none
