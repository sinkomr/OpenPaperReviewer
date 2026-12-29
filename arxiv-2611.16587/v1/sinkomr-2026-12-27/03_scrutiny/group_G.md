# Phase 3: Group G, Conclusions and significance

### G-01: Resolves two sizes below 10%

**Claim (verbatim).** "they can sensitively resolve two distinct particle sizes even when a small fraction (< 10%) of larger particles is mixed with smaller particles." (Abstract, p. 1)

**Internal evidence.** One controlled test, at 10% by volume and one radius ratio, with K = 2 imposed; nothing below 10% on a known sample. The 'few percent' case is the unverified salt sample (B-04).

**Literature.** Hayashi et al. show that recovery depends on fraction, radius ratio and noise, and fails at some settings [C-002].

**Alternatives.** S(q), background and pre-existing large species can mimic a minor component.

**Standard practice.** A detection limit needs blind recovery against a null at several fractions.

**Strongest reading.** 10% by volume of 110 Å silica measurably changes the low-q SAXS of 70 Å silica.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b-d; C-002
- **Would settle it:** Recovery tests at 1, 3 and 10% with a pure NP1 null and model selection.
- **Summary:** Only a signal at 10% is shown; no detection below 10% on known samples.

### G-02: Model selection gives accuracy

**Claim (verbatim).** "We construct multimodal particle-size distribution models within a Bayesian framework and demonstrate the importance of model selection for accurately estimating heterogeneous particle-size distributions." (Abstract, p. 1)

**Internal evidence.** Selection is used once, on the 100 mM sample, where the truth is unknown; it is not used on the mixture, where the truth is known. All candidates omit S(q), and the selected kind of model misses known data by large margins (Fig. 3). Evidence ranks the candidates; it does not show the winner is accurate.

**Literature.** Hayashi et al. demonstrate selection on synthetic data where the true model is among the candidates [C-002].

**Standard practice.** Goodness of fit before evidences (P-9).

**Strongest reading.** Model selection ranks candidate size distributions; on the salt data it rejects a single Gaussian.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. 3; C-002
- **Would settle it:** Show on known mixtures that selection picks the right K and returns the right fractions.
- **Summary:** Accuracy from model selection is not tested against any known sample.

### G-03: Advantage over DLS

**Claim (verbatim).** "A key advantage of Bayesian analysis of SANS and SAXS intensity profiles over conventional DLS analysis is its ability to resolve heterogeneous particle-size distributions." (Discussion, p. 6)

**Internal evidence.** DLS gives one peak where the parametric SAS fit gives two. But the SAS fit imposes two components while CONTIN does not, so the comparison mixes technique and prior, and the SAS fraction is off (D-05).

**Alternatives.** A two-component fit of the DLS correlation function was not tried.

**Standard practice.** Same priors on both data sets.

**Strongest reading.** SAXS shows a q-dependent change on adding large particles that CONTIN does not separate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Would settle it:** Apply a two-population model to the DLS data too, and compare recovered fractions.
- **Summary:** The comparison is not like for like and the SAS fraction is wrong.

### G-04: SasView could not reproduce the data

**Claim (verbatim).** "the scattering data obtained at 100 mM NaCl could not be fully reproduced by the selected fitting model." (Discussion, p. 7)

**Internal evidence.** The only evidence is Fig. S5, which is not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Discussion, p. 7
- **Would settle it:** Supply Fig. S5 with the model and parameters.
- **Summary:** Supplementary figure not available.

### G-05: Broad applicability

**Claim (verbatim).** "This approach should be broadly applicable to nanoparticle characterization across a wide range of applications." (Abstract, p. 1)

**Internal evidence.** Tested only on dilute silica spheres. Marked not headline: a forward-looking 'should', on which no result depends.

**Strongest reading.** The method is a candidate for other dilute spherical systems, untested there.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract; Discussion, p. 6
- **Would settle it:** A demonstration on a second material, e.g. vesicles.
- **Summary:** An outlook statement with no test beyond silica.

## Group G summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
