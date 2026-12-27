# Group E: Scaling, library, availability

### E-01: F1 versus catalog size

**Check.** Fig. 6a matches: 0.947 at 21 to 0.935 at 365 phases.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6a
- **Summary:** Matches Fig. 6a.

### E-02: Time versus catalog size

**Check.** Fig. 6b matches (862.4/24.5 = 35 times faster at 365). Hardware for timing is not stated, and the colours of the two methods swap between panels a and b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6b
- **Summary:** Matches Fig. 6b.

### E-03: Precision and recall ranges

**Check.** Fig. S11 (pixel read, +-0.003): CNN+DARA precision falls to 0.934 at 150-300 phases, below 0.941; recall runs 0.917-0.938, wider than 0.928-0.929. The quoted pairs look like endpoint values.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S11
- **Would settle it:** The plotted values as a table.
- **Summary:** Plotted values fall outside the stated ranges.

### E-04: Scaling to large catalogs established

**Claim (verbatim).** "Having established that GALAXI can scale to large reference catalogs without retraining existing models" (Public models, p. 16)

**Internal evidence.** Figs. 6, S11, S12 go to 365 phases in one chemical space. CNN precision falls 0.56 to 0.18 and mean candidates grow to about 20 (about 5 % of the catalog). With DARA the score holds. Nothing tests the 64,594-model library on experimental data.

**Literature.** COD is the structure source; no outside test exists.

**Alternatives.** If candidates keep growing near 5 % (assumption: linear extrapolation), a 5000-phase chemical space would send about 250 to DARA, where DARA-only already took 862 s at 365. The result depends on how false positives accumulate, which is unmeasured.

The paper states that the COD library goes beyond the systems used for benchmarking (p. 16), reports the CNN precision fall (p. 14) and says larger pools give more chances for wrong combinations (p. 18). Its conclusion on expansion without retraining (p. 17-18) does not rest on measured accuracy at COD size, so this is a stated limitation.

**Standard practice.** P-6: extrapolation beyond the tested range.

**Strongest reading.** Up to 365 phases in Fe-Mn-Ti-Li-P-C-O, CNN prescreening keeps accuracy and time nearly stable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 6; Fig. S11; Fig. S12; p. 16
- **Would settle it:** Test on experimental patterns with candidate pools of thousands, including other chemistries.
- **Summary:** Scaling is shown to 365 phases only.

### E-05: 64,594 classifiers trained

**Claim (verbatim).** "This modular architecture enables us to train classifiers for 64,594 structures from the Crystallography Open Database" (Abstract)

**Internal evidence.** Fig. 7 gives element and symmetry statistics; Fig. S13 gives training-time distributions; p. 17 gives mean times. No accuracy statistics for these models are reported.

**Literature.** None needed.

**Alternatives.** None for the statement that training was run; quality is not claimed by this sentence.

**Standard practice.** P-1: the models could not be fetched here.

**Strongest reading.** The library was built as described; its accuracy is not reported.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 7, S13
- **Summary:** Statistics of the trained library are shown.

### E-06: Public web interface

**Claim (verbatim).** "deploy them through a public web interface at https://galaxi-xrd.com" (Abstract)

**Internal evidence.** Only the URL is given.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-1: the host was refused by this review's network policy, so it was not visited.

**Strongest reading.** Not judged.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: abstract
- **Would settle it:** A visit to the site with a test pattern.
- **Summary:** The site could not be reached in this review.

### E-07: Code and test data available

**Check.** The repository and figshare records were not opened (outside this session's access). Nothing in the PDF contradicts the statement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 19
- **Would settle it:** Open the repository and check it holds code, test patterns and truth labels.
- **Summary:** Repositories not accessible in this review.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
