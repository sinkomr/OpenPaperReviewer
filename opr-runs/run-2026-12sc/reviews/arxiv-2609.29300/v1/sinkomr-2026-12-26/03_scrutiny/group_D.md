# Phase 3: Group D, Extraction and NIST testing

### D-01: Extraction proves raw entropy

**Claim (verbatim).** "The success of the extraction is therefore direct evidence that the raw entropy is genuine." (Sec. II B, p. 4)

**Internal evidence.** Table II shows P(1) and ρ near ideal after SHA-256. Review test: SHA-256 applied to 512-bit blocks holding a plain counter (no physical randomness), three sequences of 10^6 bits, passed all five SP 800-22-type tests tried (frequency, block frequency, runs, approximate entropy, cumulative sums; all P > 0.01).

**Literature.** An extractor's output can be close to uniform only if the input already has enough min-entropy; that must be established on the input [C-001].

**Alternatives.** A deterministic input gives the same appearance.

**Standard practice.** Assess the raw source (P-12).

**Strongest reading.** The hashed output is statistically unremarkable; the raw entropy has to be shown from the raw data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** C-001; paper: Sec. IV F; review test below
- **Would settle it:** Raw-source min-entropy estimates.
- **Summary:** Hashed output looks random whatever the input, so it says nothing about the input's entropy.

### D-02: Post-extraction statistics

**Check.** Largest |P̃−0.5| is 0.0005; largest |ρ̃| is 0.0013. Both are of the size expected from counting noise (and would be for hashed non-random input, D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II
- **Summary:** All 14 rows satisfy the bounds to rounding.

### D-03: Four-order reduction of correlation

**Claim (verbatim).** "a four-order-of-magnitude reduction in correlation." (Sec. II B, p. 4)

**Internal evidence.** 0.3195/0.001 = 320; 0.3195/0.0003 = 1100; no row approaches 10^4.

**Literature.** None.

**Alternatives.** None.

**Standard practice.** Correct the factor.

**Strongest reading.** Correlation falls by two to three orders.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table II
- **Would settle it:** Corrected factor.
- **Summary:** 0.3195 to about 0.001 is a factor of a few hundred.

### D-04: Hashed output passes all 15 tests

**Claim (verbatim).** "After SHA-256 post-processing, the bitstreams pass all 15 NIST SP 800-22 tests" (Abstract; Sec. II B, Table III)

**Internal evidence.** Table III lists 'All Pass' for the seven 1 kHz conditions. No 0.5 kHz result is tabulated (the text says all sequences passed all applicable tests) and no P-value is shown, although the text says P-values were 'comfortably above α'. Random Excursions preconditions were met by one sequence only (the text does not say at which condition). Table III's 3,599,872 bits matches the hashed length of a 7.2 million-bit record.

**Literature.** [28] was not opened in full (C-013: abstract).

**Alternatives.** Hashed output passes regardless of the source (D-01).

**Standard practice.** A table of P-values and proportions (P-13).

**Strongest reading.** Hashed 1 kHz output was reported to pass the applicable tests.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table III, Sec. II B
- **Would settle it:** P-values per test, sequence and condition, and the sequences themselves.
- **Summary:** Passes are tabulated for 1 kHz only, without P-values, and two test families ran on a single sequence.

### D-05: Certification over the whole temperature range

**Claim (verbatim).** "this certification holds across the entire 100-700 mK operating window of a dilution refrigerator." (Abstract)

**Internal evidence.** Seven temperatures at 1 kHz; none at 0.5 kHz.

**Literature.** Statistical tests of output cannot establish how much entropy the source has [C-001], and see D-01.

**Alternatives.** See D-01.

**Standard practice.** Source-entropy validation (P-12).

**Strongest reading.** Hashed outputs at 1 kHz passed from 100 to 700 mK.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table III; C-001
- **Would settle it:** Source-level entropy assessment at each temperature.
- **Summary:** What holds is that hashed 1 kHz output passed at seven temperatures; a test-suite pass is not a certification of the source.

### D-06: m = 3 is stricter than standard

**Claim (verbatim).** "under a conservative m = 3 criterion that is more demanding than the standard recommendation" (Abstract; Sec. II B, IV G)

**Internal evidence.** Review calculation: if a defective source fails a test on a fraction q of sequences, the chance it passes is (1−q)^3 for m = 3, against P(at most 3 failures in 100) for 100 sequences (the paper says 100 allows 'a few failures'). For q = 0.1: 0.73 against 0.008; for q = 0.05: 0.86 against 0.26. The paper itself says m = 3 is below the 100 sequences recommended and too few for the P-value uniformity test.

**Literature.** SP 800-22 could not be opened in full.

**Alternatives.** Not applicable.

**Standard practice.** At least 55 to 100 sequences (P-13; recollection of SP 800-22, not verified here).

**Strongest reading.** Zero failures in three sequences is a weak screen.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II B, p. 4, and Sec. IV G
- **Would settle it:** 100 or more sequences with proportion and uniformity reported.
- **Summary:** It allows no failure, but three sequences detect a defective source far less often than 100 sequences with a few failures allowed.

### D-07: Cryptographic-grade generator

**Claim (verbatim).** "can serve as a cryptographic-grade true random number generator." (Abstract)

**Internal evidence.** The evidence is marginal-probability entropy, hashed-output tests and m = 3. The raw record has strong dependence (C-01) and the switching probability drifted (B-03).

**Literature.** Min-entropy of the raw source bounds extractable bits [C-001].

**Alternatives.** A biased or predictable source behind a hash would pass the same tests.

**Standard practice.** A validated source-entropy estimate, stationarity and health tests, then conditioning with margin (P-12, P-14).

**Strongest reading.** The junction yields a raw bit stream with appreciable entropy whose hashed output passed limited NIST tests.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table II, Table III; C-001
- **Would settle it:** A source-entropy assessment to a recognised entropy-source standard.
- **Summary:** A raw entropy source with limited output tests is shown; a cryptographic grade is not.

### D-08: Extremes remain usable for post-processing

**Claim (verbatim).** "Even at the parameter extremes, where optimal biasing becomes more difficult, the entropy remained well above the level that would compromise post-processing." (Sec. II B, p. 4)

**Internal evidence.** 500 mK 1 kHz: at the paper's own Hmin of 0.4834 per bit, which treats bits as independent, 512 bits carry 247.5 bits, below 256. With first-order dependence: 243. At 100 mK 1 kHz the Markov estimate gives 288 bits, little margin above 256. The hashed output at 500 mK 1 kHz still passed (Table III).

**Literature.** An extractor cannot give more near-uniform bits than the input min-entropy [C-001].

**Alternatives.** Not applicable.

**Standard practice.** Set the compression from the lowest measured min-entropy with a safety margin (P-14).

**Strongest reading.** Most conditions have more than 256 bits of estimated min-entropy per block.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II, 500 mK 1 kHz; Sec. IV F; C-001
- **Would settle it:** Min-entropy per block at each condition and a compression ratio derived from it.
- **Summary:** At the paper's own Hmin for 500 mK, 1 kHz, a 512-bit block holds about 248 bits of min-entropy, fewer than the 256 output bits.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04, D-05, D-07
- Registry changes made in this phase: none
