# Group A

### A-01: Collision-yield formula

**Claim (verbatim).** "The yield of the array P0 is given as [22]" (Sec. II A, Eq. (1), p.2)

**Internal evidence.** σ is defined on p.2 as the standard deviation of each FM[n] about FD[n], as a fraction of FD[n]. The difference of two independent resonators then has standard deviation √2·σ, so the probability that neighbours n spacings apart fall within λmin is [erf((nλD+λmin)/(2σ)) − erf((nλD−λmin)/(2σ))]/2. Eq. (1) has √2·σ in place of 2σ. Recomputed here: with √2·σ the curves of Fig. 1 are reproduced (95 % at 3.5e-4, 1.4e-4, 4.8e-5). A Monte Carlo draw of independent Gaussian frequencies at those σ gives 90 %, 86 % and 83 % of resonators free of collisions, not 95 %; with 2σ the required values (2.4e-4, 9.7e-5, 3.4e-5) give 95 % in the Monte Carlo.

**Literature.** [22] writes the same algebraic form [C-001], but applies it with a σ that its Fig. 4 fits to the distribution of neighbour spacings (σ = 3.5 × 10−4). The paper uses the form with σ defined as the scatter of single resonators.

**Alternatives.** The formula would be right if σ meant the standard deviation of a spacing difference; the text excludes that reading ("normally distributed around their designed values ... with a standard deviation of σ × FD[n]"). Correlated errors between neighbours would change the result, but the paper assumes none.

**Standard practice.** A yield model should be checked against its own definition of σ (P-11).

**Strongest reading.** The formula holds with σ replaced by the pair-difference scatter divided by 1 (or with 2σ in the arguments).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II A, definition of σ and Eq. (1); C-001
- **Would settle it:** Replace √2σ by 2σ in Eq. (1) and redraw Fig. 1, or redefine σ.
- **Summary:** Eq. (1) uses √2σ where the paper's own definition of σ requires 2σ.

### A-02: Required scatter for 95 % yield

**Claim (verbatim).** "we need σ < 3.5 × 10−4 for N = 1000 (blue), σ < 1.4 × 10−4 for N = 2000 (orange) and σ < 0.5 × 10−4 for N = 4000" (Sec. II A, p.2; Fig. 1)

**Internal evidence.** Read from Fig. 1. Because of A-01 each limit is too loose by a factor √2: the corrected values are 2.4e-4 (N = 1000), 9.7e-5 (N = 2000) and 3.4e-5 (N = 4000), for λD = ln2/N, λmin = 8e-5 and independent Gaussian errors (recomputed here).

**Literature.** No outside value needed.

**Alternatives.** Correlated neighbour errors would relax the limits; the paper's model assumes independent ones.

**Standard practice.** Same check as A-01 (P-11).

**Strongest reading.** The qualitative statement that the allowed scatter falls steeply with N stands.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-01
- **Basis:** paper: Sec. II A, definition of σ; Fig. 1
- **Would settle it:** Recompute Fig. 1 with 2σ.
- **Summary:** Limits follow from the mis-scaled Eq. (1); correct values are √2 tighter.

### A-03: Literature range of scatter

**Check.** [15] reports 1.6e-3 for its electron-beam arrays and 1e-2 for contact lithography [C-005], so 1e-3 is a rounding down. [19] is consistent with about 1e-2 before trimming [C-003]. [21], in the copy read, reports a spread of about 20 % between measured and designed frequencies before trimming, a different measure that may include systematic shifts and is not 1e-2 [C-009]; [20] was not opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-005; C-003; C-009
- **Would settle it:** Cite the table or figure in each source that gives the value.
- **Summary:** Order of magnitude holds; lower end is 1.6e-3 in [15], and [21] reports a spread of about 20 %, not 1e-2.

### A-04: Lowest scatter without trimming

**Check.** [17] reports σ = 4.7 × 10−4 obtained without trimming, for NbTiN/Al KIDs of a sub-millimetre filterbank [C-004]. That it is the lowest reported anywhere cannot be checked from the source, and the paper gives no survey.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-004
- **Would settle it:** A tabulated survey, or "to our knowledge".
- **Summary:** The value is in [17]; the priority ("lowest reported") is not shown.

### A-05: Literature values after trimming

**Check.** [23] reports 1.8 × 10−4 [C-002]. [22]'s 3.5 × 10−4 is the Gaussian width of the spacing distribution, not the scatter of single resonators (about 2.5 × 10−4 if independent) [C-001]. [19] reports 3.1 and 3.4 × 10−4 within each of two groups with different means, and 1.13 × 10−3 for the whole array [C-003].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-002; C-003
- **Would settle it:** Quote each value with what it is the width of.
- **Summary:** One value is a spacing width and another is a within-group width; only 1.8e-4 is a plain array scatter.

### A-06: Why laser or contact trimming cannot be used

**Check.** No resolution requirement or comparison is given. [24] is a pixel-mapping instrument, not a trimming method [C-008]; [22] trims with a maskless aligner and does not say that it is laser-based [C-001]. [23] estimates 0.5 µm length accuracy for contact lithography [C-002], which by itself does not show it cannot work with 3 µm fingers.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-008
- **Would settle it:** State the alignment and line-width tolerance needed and what each tool delivers.
- **Summary:** Asserted without a resolution budget, and [24] is the wrong reference for laser trimming.

### A-07: Multiplexing factor of 4000 in development

**Check.** [18] describes about 38,000 detectors in three arrays, each split into 12 networks with more than 1,000 detectors per network, over two octaves [C-006]. No factor of 4000 was found in it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-006
- **Would settle it:** Cite the source of the 4000 figure or correct it.
- **Summary:** The cited source gives more than 1,000 per network, not 4000.

## Group A summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-02
- Registry changes made in this phase: none
