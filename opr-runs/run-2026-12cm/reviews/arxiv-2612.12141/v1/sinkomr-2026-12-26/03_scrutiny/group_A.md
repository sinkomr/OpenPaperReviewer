# Phase 3: Group A, Computational screening

### A-01: new screening result by standard methods

**Claim (verbatim).** "we predict 46 new AMM′P2 quaternaries with good computed thermodynamic stability, many of which exhibit large bandgaps." (Abstract)

**Internal evidence.** Recounting Table S1 over the lowest-energy structure of each of 64 compositions gives 32 negative, 1 zero and 13 between 0 and 35 meV/atom, 46 in all. Fig. 2e gaps run 0.86–2.24 eV; 32 of 46 exceed 1.5 eV.

**Literature.** Searches of the web in this run found no earlier report; this is not a database search, so novelty carries medium confidence.

**Alternatives.** Finite-temperature entropy and competing phases absent from the Materials Project could move marginal compounds; the paper says the hull analysis is at 0 K.

**Standard practice.** Hull screening against a public database with HSE gaps is the usual practice; no phonon stability is reported, which the word 'thermodynamic' does not promise.

**Strongest reading.** The claim as written, as a 0 K computed statement over the structure models considered.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; Tables S1, S3
- **Summary:** Table S1 gives 46 compositions at or below 35 meV/atom and 32 of them have gaps above 1.5 eV.

### A-02: novelty statement

**Check.** Stated as the authors' knowledge.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Sec. 2
- **Summary:** No earlier report surfaced in two web searches; no structural database was queried.

### A-03: count from a table

**Check.** Recount: 32 negative, RbMgScP2 printed 0.0, 13 above.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1
- **Summary:** The recount matches, with one of the 33 (RbMgScP2) printed as 0.0 and not as negative.

### A-04: structural trend

**Claim (verbatim).** "alkali-based AMM′ P2 phosphides preferentially adopt the octet-rule-satisfying P 2/m structure" (Sec. 2, p. 7)

**Internal evidence.** Exceptions are NaZnInP2, KZnInP2, RbZnInP2, CsZnInP2 (P3m1) and a set of Sc, Cs compounds (I-4m2).

**Literature.** No outside source is needed for this claim.

**Alternatives.** None that changes the reading.

**Standard practice.** Checklist items P-4.

**Strongest reading.** P2/m is the lowest of the computed models for most, not all, compositions, as 'generally' states.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S1
- **Summary:** P2/m is the lowest of the computed models for most, not all, compositions, as 'generally' states.

### A-05: inference about synthesis

**Claim (verbatim).** "cation disorder is probable during synthesis at typical solid-state reaction temperatures (500 to 1000°C), as the orderings in P 3m1 are only slightly higher in energy" (Sec. 2, p. 7)

**Internal evidence.** From Table S1, for the 33 compounds where P2/m lies below P3m1 and within the 35 meV screen: median P3m1 − P2/m = 26 meV/atom; 17 exceed 25; NaCdAlP2 76, KCdAlP2 68, RbCdAlP2 67, RbCaInP2 425. NaZnAlP2: 10.

**Literature.** No outside source is needed for this claim.

**Alternatives.** Disorder also depends on entropy, which is not computed. Ideal mixing of two cations on 2 of 5 sites gives TΔS = 0.4 × kT ln2 ≈ 24 meV/atom at 1000 K (estimate).

**Standard practice.** A cluster-expansion or Monte Carlo estimate would be needed for a compound-by-compound statement.

**Strongest reading.** Disorder is plausible for NaZnAlP2 and other compounds with penalties near or below 25 meV/atom.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S1
- **Would settle it:** Order–disorder temperatures from a cluster expansion, or diffraction on quenched and slow-cooled samples.
- **Summary:** The P3m1 penalty is about 10 meV/atom for NaZnAlP2 but has a median of 26 and reaches 40–80 meV/atom for several Al and Cd compounds.

### A-06: causal design rule

**Claim (verbatim).** "These results corroborate our hypothesis that a large bandgap is statistically promoted by the presence of an alkali at the A site." (Sec. 2, p. 7)

**Internal evidence.** The paper shows gaps of alkali compounds only. Every one also has a trivalent M′ replacing part of M, so the A-site effect is not isolated.

**Literature.** The ternary phosphide gaps in the cited map [C-004] (preprint, Table S2) for Ba, Ca, Sr, Yb, Mg with Zn, Cd, Mg have median fundamental gap 1.50 eV (6 of 13 above 1.5 eV), against 1.66 eV (32 of 46 above 1.5 eV) here. They are HSE+SOC values, and the sets differ in the M elements (Al, Ga, In, Sc are absent in the ternaries), so this is not a matched test.

**Defence.** Many alkali compounds exceed 1.5 eV and the ternary median is lower, which points the paper's way, but no passage compares matched compositions.

**Alternatives.** The trivalent cation (Al, Sc) or the cation ordering could produce the larger gaps.

**Standard practice.** A matched comparison at fixed framework cations is needed (P-7).

**Strongest reading.** Many of the quaternaries have gaps above 1.5 eV, and the gap tends to rise with electronegativity contrast within the matrices of Fig. 2e.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2e, no alkaline-earth comparison set; C-004
- **Would settle it:** A matched set, for example AE Zn2P2 against alkali ZnM′P2 with a statistical comparison, or a decomposition of the gap change into A-site and M-site parts.
- **Summary:** No comparison with alkaline-earth compounds is made, and the A-site and M-site substitutions change together.

### A-07: list from a table

**Claim (verbatim).** "The following ten compounds show direct bandgaps greater than 1.5 eV" (Sec. 2, p. 7)

**Internal evidence.** Table S3 ground-state direct gaps also above 1.5 eV and not listed: NaMgGaP2 1.65, NaMgInP2 1.75, KMgGaP2 1.61, KMgInP2 1.75, RbMgGaP2 1.56, RbMgInP2 1.69, CsMgInP2 1.67. NaMgInP2 is one of the four compounds synthesized.

**Literature.** No outside source is needed for this claim.

**Alternatives.** None that changes the reading.

**Standard practice.** Checklist items P-4.

**Strongest reading.** At least these ten.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table S3; Fig. 2e
- **Would settle it:** Completing the list or stating the further criterion used.
- **Summary:** All ten qualify, but seven further Mg compounds with direct gaps of 1.56–1.75 eV are left out.

### A-08: computed result

**Claim (verbatim).** "Our calculations reveal a broad range of stable alkali-based quaternaries with bandgaps extending to approximately 2.3 eV." (Introduction, p. 4)

**Internal evidence.** Table S3 maximum fundamental gap 2.24 eV (CsMgScP2).

**Literature.** No outside source is needed for this claim.

**Alternatives.** None that changes the reading.

**Standard practice.** Checklist items P-4.

**Strongest reading.** Highest lowest-transition gap is 2.24 eV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table S3
- **Summary:** Highest lowest-transition gap is 2.24 eV.

### A-09: background from cited work

**Check.** The cited works opened here report these properties for several ternaries. BaCd2P2 powder: lifetime up to 30 ns, stable in air and water [C-001]; CaZn2P2 films about 30 ns [C-002]; BaCd2P2 crystal at least 300 ns [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-002; C-003
- **Summary:** The cited works opened here report these properties for several ternaries.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01
- Registry changes made in this phase: none
